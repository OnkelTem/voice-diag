import sys

from voice_diag.log import log
from voice_diag.models import Session


def compare(session1: Session, session2: Session) -> list[dict]:
    deltas = []
    for s1, s2 in zip(session1.segments, session2.segments):
        delta = {
            "label": s1.label,
            "pitch": s2.metrics.pitch - s1.metrics.pitch,
            "jitter": s2.metrics.jitter - s1.metrics.jitter,
            "shimmer": s2.metrics.shimmer - s1.metrics.shimmer,
            "hnr": s2.metrics.hnr - s1.metrics.hnr,
            "cpps": s2.metrics.cpps - s1.metrics.cpps,
            "spectral_slope": s2.metrics.spectral_slope - s1.metrics.spectral_slope,
        }
        deltas.append(delta)
    return deltas


def _worsened(delta: dict, param: str) -> bool:
    val = delta[param]
    if param in ("jitter", "shimmer"):
        return val > 0 and val / (delta[param] - val + 1e-9) > 0.1
    return val < 0 and abs(val) / (abs(val) + 1e-9) > 0.1


def print_delta_table(session1: Session, session2: Session):
    deltas = compare(session1, session2)
    header = f"{'Segment':<12} {'Pitch':>8} {'Jitter':>8} {'Shimmer':>8} {'HNR':>8} {'CPPS':>8} {'Slope':>8}"
    print(header)
    print("-" * len(header))
    for d in deltas:
        parts = [f"{d['label']:<12}"]
        for param in ("pitch", "jitter", "shimmer", "hnr", "cpps", "spectral_slope"):
            val = d[param]
            if _worsened(d, param):
                parts.append(f"\033[91m{val:>+8.3f}\033[0m")
            else:
                parts.append(f"{val:>+8.3f}")
        print(" ".join(parts))


def compare_files(csv1: str, csv2: str):
    s1 = Session.from_csv(csv1)
    s2 = Session.from_csv(csv2)
    log(f"Session 1: {csv1}")
    log(f"Session 2: {csv2}")
    log(f"Timestamp 1: {s1.timestamp}")
    log(f"Timestamp 2: {s2.timestamp}")
    print()
    print_delta_table(s1, s2)
