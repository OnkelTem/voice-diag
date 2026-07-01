import os
import tomllib


def expand_sounds(cfg: dict) -> list[str]:
    sounds = cfg.get("sounds", {})
    if isinstance(sounds, list):
        return sounds
    vowels = sounds.get("vowels", ["У", "А", "И"])
    notes = sounds.get("notes", ["G2", "F2", "E2", "D2", "C2"])
    return [f"{note}:{vowel}" for note in notes for vowel in vowels]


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
        "sounds": {"vowels": ["У", "А", "И"], "notes": ["G2", "F2", "E2", "D2", "C2"]},
    }
    try:
        with open(config_path, "rb") as f:
            data = tomllib.load(f)
        for k in defaults:
            if k in data:
                defaults[k] = data[k]
    except (FileNotFoundError, tomllib.TOMLDecodeError):
        pass
    defaults["sounds_flat"] = expand_sounds(defaults)
    return defaults
