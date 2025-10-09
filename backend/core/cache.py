import os
import fastf1

def init_cache(path: str = 'f1_cache'):
    os.makedirs(path, exist_ok=True)
    fastf1.Cache.enable_cache(path)
