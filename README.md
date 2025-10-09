# F1 Telemetry Comparison MVP

Minimal MVP for comparing two drivers' telemetry using FastF1, FastAPI, and Streamlit.

## Structure
```
f1-telemetry-comparison/
├── backend/
│   ├── main.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── telemetry.py
│   │   ├── race.py
│   │   └── comparison.py
│   ├── core/
│   │   └── cache.py
│   ├── services/
│   │   └── fastf1_service.py
│   └── requirements.txt
├── frontend/
│   └── app.py
└── .gitignore
```

## Quickstart (local)

1. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate     # mac/linux
venv\Scripts\activate      # Windows PowerShell/CMD
```
2. Install dependencies:
```bash
pip install -r backend/requirements.txt
```
3. Run the FastAPI backend:
```bash
cd backend
uvicorn main:app --reload
```
4. In a new terminal, run the Streamlit frontend:
```bash
cd frontend
streamlit run app.py
```

5. Use the Streamlit UI to enter Year, Race, Session, Load drivers, and compare any two drivers.

## Notes
- The backend will auto-create `f1_cache/` if missing.
- The drivers list is fetched dynamically from the session; nothing is hardcoded.
- The compare endpoint aligns telemetry by Distance using pandas `merge_asof`.
