import json, os, random, time, uuid
from datetime import datetime, timezone
from kafka import KafkaProducer
TOPIC = os.getenv("KAFKA_TOPIC", "microclimate-readings")
def make_reading():
    zone = random.choice(["Cold Storage A","Warehouse B","Greenhouse C"])
    ranges = {"Cold Storage A":((2,10),(45,85)),"Warehouse B":((20,38),(35,90)),"Greenhouse C":((18,34),(50,95))}
    tr,hr = ranges[zone]
    return {"event_id":str(uuid.uuid4()),"sensor_id":f"SENSOR-{random.randint(1,5):02d}","zone":zone,
      "temperature_c":round(random.uniform(*tr),2),"humidity_pct":round(random.uniform(*hr),2),
      "recorded_at":datetime.now(timezone.utc).isoformat()}
if __name__ == "__main__":
    p = KafkaProducer(bootstrap_servers=os.getenv("KAFKA_BOOTSTRAP_SERVERS","localhost:9092"),
      value_serializer=lambda x:json.dumps(x).encode("utf-8"),acks="all",retries=10)
    try:
        while True:
            event=make_reading(); p.send(TOPIC,event).get(timeout=15); print("Published",event)
            time.sleep(float(os.getenv("PRODUCER_INTERVAL_SECONDS","5")))
    finally:
        p.flush(); p.close()
