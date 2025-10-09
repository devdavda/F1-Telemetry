from fastapi import APIRouter, HTTPException
from services.fastf1_service import get_driver_telemetry

router = APIRouter()

@router.get("/telemetry/{year}/{race}/{session}/{driver}")
def telemetry(year: int, race: str, session: str, driver: str):
    try:
        data = get_driver_telemetry(year, race, session, driver)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    return {"year": year, "race": race, "session": session, "driver": driver, "telemetry": data}
