from fastapi import APIRouter, HTTPException
import fastf1
import os

router = APIRouter()

@router.get("/drivers/{year}/{race}/{session}")
def get_drivers(year: int, race: str, session: str):
    """
    Returns all driver abbreviations for the selected session.
    Example: /api/drivers/2024/Bahrain%20Grand%20Prix/R
    """
    try:
        os.makedirs("f1_cache", exist_ok=True)
        fastf1.Cache.enable_cache("f1_cache")

        session_obj = fastf1.get_session(year, race, session)
        session_obj.load()

        drivers = [session_obj.get_driver(d)["Abbreviation"] for d in session_obj.drivers]

        if not drivers:
            raise HTTPException(status_code=404, detail="No drivers found for this session.")

        return sorted(drivers)

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to load drivers: {e}")
