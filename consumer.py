import json, os
from datetime import datetime
from kafka import KafkaConsumer
from analytics import calculate_risk
from db import connect_with_retry, insert_reading
def valid(x):
    required=["event_id","sensor_id","zone","temperature_c","humidity_pct","recorded_at"]
    if not isinstance(x,dict) or not all(k in x for k in required): return False
    try:
        t,h=float(x["temperature_c"]),float(x["humidity_pct"])
        datetime.fromisoformat(x["recorded_at"].replace("Z","+00:00"))
        return -50<=t<=80 and 0<=h<=100
    except (ValueError,TypeError,AttributeError): return False
if __name__ == "__main__":
    conn=connect_with_retry()
    c=KafkaConsumer(os.getenv("KAFKA_TOPIC","microclimate-readings"),
      bootstrap_servers=os.getenv("KAFKA_BOOTSTRAP_SERVERS","localhost:9092"),
      auto_offset_reset="earliest",enable_auto_commit=False,group_id="atmosync-postgres-writer",
      value_deserializer=lambda b:json.loads(b.decode("utf-8")))
    try:
        for msg in c:
            x=msg.value
            if not valid(x):
                print("Rejected invalid event",x); c.commit(); continue
            x["temperature_c"]=float(x["temperature_c"]); x["humidity_pct"]=float(x["humidity_pct"])
            x["risk_score"],x["risk_level"]=calculate_risk(x["temperature_c"],x["humidity_pct"])
            insert_reading(conn,x); c.commit(); print("Stored",x["event_id"],x["risk_level"])
    except KeyboardInterrupt: pass
    finally: c.close(); conn.close()
