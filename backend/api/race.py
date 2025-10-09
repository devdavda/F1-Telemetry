from fastapi import APIRouter, HTTPException
import fastf1
import os

router = APIRouter()

@router.get("/race/{year}/{race}/{session}")
def get_race_results(year: int, race: str, session: str):
    """
    Returns race results (position, driver, team, time, etc.)
    Example: /api/race/2024/Bahrain%20Grand%20Prix/R
    """
    try:
        os.makedirs("f1_cache", exist_ok=True)
        fastf1.Cache.enable_cache("f1_cache")

        session_obj = fastf1.get_session(year, race, session)
        session_obj.load()

        results = session_obj.results
        if results is None:
            raise HTTPException(status_code=404, detail="No results found for this session.")

        df = results.reset_index()
        return df.to_dict(orient="records")

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to load race results: {e}")
