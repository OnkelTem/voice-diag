import os
import shutil
import sys


def check_praat(cfg: dict) -> None:
    praat_path = cfg.get("praat_path", "praat")

    # If it's already a full path, check directly
    if praat_path.startswith("/"):
        if os.path.exists(praat_path) and os.access(praat_path, os.X_OK):
            cfg["praat_path"] = praat_path
            return
    else:
        # Search in PATH
        found = shutil.which(praat_path)
        if found:
            cfg["praat_path"] = found
            return

    # Search in typical locations
    typical_paths = [
        "/usr/bin/praat",
        "/usr/local/bin/praat",
        os.path.expanduser("~/bin/praat"),
    ]
    for p in typical_paths:
        if os.path.exists(p) and os.access(p, os.X_OK):
            cfg["praat_path"] = p
            return

    print(
        "Praat executable not found.\n"
        "Install Praat from https://praat.org or set 'praat_path' in\n"
        "~/.config/voice-diag/config.toml to your standalone Praat path.",
        file=sys.stderr,
    )
    sys.exit(1)
