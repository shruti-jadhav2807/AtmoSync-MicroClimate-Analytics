import os
import pandas as pd
import plotly.express as px
import psycopg2
import streamlit as st
st.set_page_config(page_title="AtmoSync",page_icon="🌦️",layout="wide")
st.title("🌦️ AtmoSync — Micro-Climate Analytics")
st.caption("Synthetic sensor readings | illustrative risk indicator")
db=os.getenv("DATABASE_URL","postgresql://atmosync:atmosync_demo_password@localhost:5432/atmosync")
try:
    with psycopg2.connect(db) as conn:
        df=pd.read_sql_query("SELECT * FROM microclimate_readings ORDER BY recorded_at DESC LIMIT 2000",conn)
except Exception as e:
    st.error(f"Database connection issue: {e}"); st.stop()
if df.empty: st.warning("No readings yet. Wait for producer and refresh."); st.stop()
df["recorded_at"]=pd.to_datetime(df["recorded_at"],utc=True); latest=df.iloc[0]
a,b,c,d=st.columns(4)
a.metric("Readings",len(df)); b.metric("Latest temperature",f"{latest.temperature_c:.1f} °C")
c.metric("Latest humidity",f"{latest.humidity_pct:.1f}%"); d.metric("Latest risk",latest.risk_level,f"Score {latest.risk_score}")
zone=st.selectbox("Filter zone",["All zones"]+sorted(df.zone.unique()))
v=df if zone=="All zones" else df[df.zone==zone]
l,r=st.columns(2)
with l: st.plotly_chart(px.line(v.sort_values("recorded_at"),x="recorded_at",y="temperature_c",color="zone",title="Temperature trend"),use_container_width=True)
with r: st.plotly_chart(px.line(v.sort_values("recorded_at"),x="recorded_at",y="humidity_pct",color="zone",title="Humidity trend"),use_container_width=True)
counts=v.risk_level.value_counts().rename_axis("risk_level").reset_index(name="readings")
st.plotly_chart(px.bar(counts,x="risk_level",y="readings",color="risk_level",title="Risk distribution"),use_container_width=True)
st.dataframe(v[["recorded_at","sensor_id","zone","temperature_c","humidity_pct","risk_score","risk_level"]].head(100),use_container_width=True,hide_index=True)
if st.button("Refresh"): st.rerun()
