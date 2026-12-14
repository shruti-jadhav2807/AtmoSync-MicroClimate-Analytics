# AtmoSync: Micro-Climate Analytics & Spoilage-Risk Monitoring
**Internship Project | Individual | Developer: Shruti Jadhav**

## Abstract
AtmoSync demonstrates an end-to-end data pipeline for monitoring temperature and relative humidity across zones. A Python simulator generates readings, Apache Kafka streams events, a Python consumer validates and enriches them, PostgreSQL stores them, and Streamlit visualizes trends and risk categories.

## Problem statement
Environmental conditions can change across storage and growing areas. Reviewing readings manually can make trends and unusual conditions difficult to identify. AtmoSync demonstrates centralized event collection, storage and visualization.

## Objectives
Generate sensor-like events; stream through Kafka; validate records; calculate an explainable demonstration indicator; persist in PostgreSQL; display KPIs, trends and risk distribution.

## Methodology
The producer creates JSON events containing event ID, sensor ID, zone, temperature, humidity and timestamp. Kafka transports events to the consumer. The consumer validates fields and plausible ranges, calculates the risk indicator, and writes to PostgreSQL. The dashboard queries PostgreSQL.

## Risk indicator
Temperature points start above 25°C and humidity points above 65°C. Their sum is capped at 100. LOW is below 30, MODERATE is 30–59, HIGH is 60 or above. These are demonstration thresholds only, not validated spoilage, shelf-life or food-safety criteria.

## Technology stack
Python, Apache Kafka, PostgreSQL 16, SQL, Streamlit, Plotly and Docker Compose.

## Testing plan
Unit-test score categories; verify Kafka connectivity; confirm PostgreSQL inserts; test duplicate IDs and invalid records; inspect dashboard metrics and charts. Mark tests passed only after running them.

## Limitations
Data is synthetic; no physical IoT sensor or live weather API is connected. The score is not a predictive ML model. Production use requires calibrated thresholds, domain validation, security, monitoring and reliability engineering.

## Future scope
Connect IoT sensors or a verified API; add a Kafka dead-letter topic, dbt quality tests, alerts, authentication, monitoring and predictive modeling using labeled historical data.

## Conclusion
AtmoSync demonstrates event streaming, data validation, persistence, analytics and visualization in a reproducible project structure.

**Execution status:** This is a prepared implementation and report. Runtime verification must be completed on a computer with Docker Engine before claiming successful execution or deployment.
