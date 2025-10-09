import fastf1
from core.cache import init_cache
import pandas as pd

# Initialize cache directory automatically
init_cache('f1_cache')

def get_session_object(year: int, race: str, session: str = 'R'):
    s = fastf1.get_session(year, race, session)
    s.load()
    return s

def get_driver_telemetry(year: int, race: str, session: str, driver_code: str):
    s = get_session_object(year, race, session)
    laps = s.laps
    driver_laps = laps.pick_driver(driver_code)
    if driver_laps.empty:
        return []
    lap = driver_laps.pick_fastest()
    tel = lap.get_telemetry().add_distance()
    df = tel.reset_index()
    return df.to_dict(orient='records')

def get_race_results(year: int, race: str, session: str = 'R'):
    s = get_session_object(year, race, session)
    results = s.results.reset_index()
    return results.to_dict(orient='records')
