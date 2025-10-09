from fastapi import FastAPI
from api import telemetry, race, comparison, drivers

app = FastAPI(title="F1 Telemetry Comparison API")

app.include_router(telemetry.router, prefix="/api", tags=["Telemetry"])
app.include_router(race.router, prefix="/api", tags=["Race"])
app.include_router(comparison.router, prefix="/api", tags=["Comparison"])
app.include_router(drivers.router, prefix="/api")

@app.get("/")
def root():
    return {"message": "F1 Telemetry Comparison API"}
