import os, time
import psycopg2
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://atmosync:atmosync_demo_password@localhost:5432/atmosync")
def connect_with_retry():
    error = None
    for _ in range(30):
        try: return psycopg2.connect(DATABASE_URL)
        except psycopg2.OperationalError as exc:
            error = exc
            time.sleep(2)
    raise RuntimeError(f"PostgreSQL connection failed: {error}")
def insert_reading(conn, item):
    query = "INSERT INTO microclimate_readings (event_id,sensor_id,zone,temperature_c,humidity_pct,recorded_at,risk_score,risk_level) VALUES (%s,%s,%s,%s,%s,%s,%s,%s) ON CONFLICT(event_id) DO NOTHING"
    with conn.cursor() as cur:
        cur.execute(query, (item["event_id"],item["sensor_id"],item["zone"],item["temperature_c"],item["humidity_pct"],item["recorded_at"],item["risk_score"],item["risk_level"]))
    conn.commit()
