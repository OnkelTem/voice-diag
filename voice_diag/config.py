import os
import tomllib


def load_config(config_path: str) -> dict:
    defaults = {
        "praat_path": "praat",
        "pitch_floor": 50,
        "pitch_ceiling": 150,
        "silence_threshold": -25,
        "min_silent_interval": 0.3,
        "min_sounding_interval": 0.5,
        "sessions_dir": os.path.expanduser("~/.voice-diag/sessions"),
        "reports_dir": os.path.expanduser("~/.voice-diag/reports"),
        "sounds": [],
    }
    try:
        with open(config_path, "rb") as f:
            data = tomllib.load(f)
        for k in defaults:
            if k in data:
                defaults[k] = data[k]
    except (FileNotFoundError, tomllib.TOMLDecodeError):
        pass
    return defaults
