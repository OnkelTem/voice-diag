import csv
import subprocess
import tempfile
from datetime import datetime
from pathlib import Path

from voice_diag.log import log
from voice_diag.models import Metrics, Segment, Session


def analyze(wav_path: str, cfg: dict) -> list[Segment]:
    praat_path = cfg["praat_path"]
    script_path = Path(__file__).resolve().parent.parent / "voice_analyzer.praat"
    if not script_path.exists():
        raise FileNotFoundError(f"Praat script not found: {script_path}")

    try:
        result = subprocess.run(
            [praat_path, "--run", str(script_path), wav_path],
            capture_output=True,
            text=True,
            timeout=120,
        )
    except FileNotFoundError:
        raise FileNotFoundError(
            f"Praat executable '{praat_path}' not found.\n"
            f"Install Praat from https://praat.org or set 'praat_path' in\n"
            f"~/.config/voice-diag/config.toml to your standalone Praat path."
        )
    if result.returncode != 0:
        raise RuntimeError(
            f"Praat failed (exit code {result.returncode}):\n"
            f"stderr: {result.stderr}"
        )

    segments = []
    lines = result.stdout.strip().splitlines()
    if len(lines) < 2:
        raise ValueError(f"No segments found in {wav_path}")
    reader = csv.DictReader(lines)
    for row in reader:
        seg = Segment(
            label=row["label"],
            start=float(row["start"]),
            end=float(row["end"]),
            metrics=Metrics(
                pitch=float(row["pitch"]),
                jitter=float(row["jitter"]),
                shimmer=float(row["shimmer"]),
                hnr=float(row["hnr"]),
                cpps=float(row["cpps"]),
                spectral_slope=float(row["spectral_slope"]),
            ),
        )
        segments.append(seg)
    sounds = cfg.get("sounds_flat", [])
    if sounds:
        count = min(len(segments), len(sounds))
        if len(segments) != len(sounds):
            log(f"Warning: {len(segments)} segments detected but {len(sounds)} sounds configured. Using first {count}.")
        segments = segments[:count]
        for i, seg in enumerate(segments):
            seg.label = sounds[i]
    return segments


def analyze_file(wav_path: str, cfg: dict) -> Session:
    segments = analyze(wav_path, cfg)
    ts = datetime.now()
    reports_dir = Path(cfg["reports_dir"])
    reports_dir.mkdir(parents=True, exist_ok=True)
    csv_name = f"session_{ts.strftime('%Y-%m-%d_%H-%M')}.csv"
    csv_path = reports_dir / csv_name
    session = Session(wav_path=wav_path, timestamp=ts, segments=segments)
    _save_csv(session, csv_path)
    log(f"Session saved to {csv_path}")
    return session


def _save_csv(session: Session, csv_path: Path):
    with open(csv_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "wav_path", "timestamp", "label", "start", "end",
            "pitch", "jitter", "shimmer", "hnr", "cpps", "spectral_slope"
        ])
        for seg in session.segments:
            writer.writerow([
                session.wav_path,
                session.timestamp.isoformat(),
                seg.label, f"{seg.start:.3f}", f"{seg.end:.3f}",
                f"{seg.metrics.pitch:.3f}",
                f"{seg.metrics.jitter:.6f}",
                f"{seg.metrics.shimmer:.6f}",
                f"{seg.metrics.hnr:.3f}",
                f"{seg.metrics.cpps:.3f}",
                f"{seg.metrics.spectral_slope:.3f}",
            ])
