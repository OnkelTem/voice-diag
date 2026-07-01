import csv
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path


@dataclass
class Metrics:
    pitch: float
    jitter: float
    shimmer: float
    hnr: float
    cpps: float
    spectral_slope: float


@dataclass
class Segment:
    label: str
    start: float
    end: float
    metrics: Metrics


@dataclass
class Session:
    wav_path: str
    timestamp: datetime
    segments: list[Segment] = field(default_factory=list)

    @classmethod
    def from_csv(cls, csv_path: str) -> "Session":
        segments = []
        wav_path = ""
        timestamp = datetime.now()
        with open(csv_path, newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                wav_path = row.get("wav_path", wav_path)
                if "timestamp" in row:
                    timestamp = datetime.fromisoformat(row["timestamp"])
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
        return cls(wav_path=wav_path, timestamp=timestamp, segments=segments)
