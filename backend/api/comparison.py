from fastapi import APIRouter, HTTPException, Query
import fastf1
import pandas as pd
import os

router = APIRouter()

@router.get("/compare")
def compare_drivers(
    year: int = Query(...),
    race: str = Query(...),
    session: str = Query(...),
    driver1: str = Query(...),
    driver2: str = Query(...),
):
    """
    Compares telemetry between two drivers, grouped by lap number.
    Example:
    /api/compare?year=2024&race=Bahrain%20Grand%20Prix&session=R&driver1=VER&driver2=LEC
    """
    try:
        os.makedirs("f1_cache", exist_ok=True)
        fastf1.Cache.enable_cache("f1_cache")

        sess = fastf1.get_session(year, race, session)
        sess.load()

        # Pick all laps for both drivers
        laps1 = sess.laps.pick_driver(driver1)
        laps2 = sess.laps.pick_driver(driver2)

        if laps1.empty or laps2.empty:
            raise HTTPException(status_code=404, detail="Could not find laps for one or both drivers.")

        # Compute average telemetry per lap
        data_rows = []
        for driver, laps in [(driver1, laps1), (driver2, laps2)]:
            for _, lap in laps.iterlaps():
                tel = lap.get_car_data()
                if tel is None or tel.empty:
                    continue
                avg = {
                    "Driver": driver,
                    "LapNumber": lap["LapNumber"],
                    "Speed": tel["Speed"].mean(),
                    "Throttle": tel["Throttle"].mean(),
                    "Brake": tel["Brake"].mean(),
                    "RPM": tel["RPM"].mean(),
                    "nGear": tel["nGear"].mean(),
                    "DRS": tel["DRS"].mean(),
                }
                data_rows.append(avg)

        df = pd.DataFrame(data_rows)
        return df.to_dict(orient="records")

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to compare drivers: {e}")
