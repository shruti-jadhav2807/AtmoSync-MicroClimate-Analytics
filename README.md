# AtmoSync — Micro-Climate Analytics & Spoilage-Risk Monitoring
**Individual internship project | Developer: Shruti Jadhav**

Python sensor simulator → Apache Kafka → Python consumer/validation → PostgreSQL → Streamlit dashboard.

**Scope note:** Included sensor readings are synthetic. No physical IoT sensor or live weather API is connected. The risk score is an illustrative heuristic, not a scientifically validated spoilage, shelf-life, or food-safety model. Run and verify locally before claiming the system is tested or deployed.

## Run on Windows
1. Install Docker Desktop and wait for Docker Engine to start.
2. Extract this folder and open PowerShell inside it.
3. Run `docker compose up --build -d`
4. Check `docker compose ps`
5. Open http://localhost:8501
6. Logs: `docker compose logs -f producer consumer`
Stop: `docker compose down`. Delete demo database data: `docker compose down -v`.

## Components
- Kafka: event streaming, port 9092
- PostgreSQL 16: persistent storage, port 5432
- Streamlit: dashboard, port 8501
- dbt starter model and SQL analytics
- Unit tests for the risk calculation

Demo credentials are in docker-compose.yml for local learning only. Change before any shared deployment.

## GitHub upload
Create a new empty repository, then run:
```powershell
git init
git add .
git commit -m "Initial AtmoSync internship submission"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/AtmoSync-MicroClimate-Analytics.git
git push -u origin main
```
Replace the URL with your actual repository. Never commit real secrets.
