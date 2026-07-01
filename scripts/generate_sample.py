import numpy as np
import wave
from pathlib import Path
from datetime import datetime


SAMPLE_RATE = 44100
DURATION = 2.0
PAUSE = 0.5

NOTES = {"C2": 65.41, "D2": 73.42, "E2": 82.41, "F2": 87.31, "G2": 98.00}
VOWELS = ["У", "А", "И"]
FORMANTS = {"У": (300, 800, 2200), "А": (700, 1200, 2600), "И": (350, 2200, 3000)}


def generate_tone(f0, duration, formants, sr=SAMPLE_RATE):
    n = int(sr * duration)
    t = np.arange(n) / sr
    envelope = 1.0 - (np.arange(n) / n) * 0.3
    val = np.sin(2 * np.pi * f0 * t) * 0.4 * envelope
    val += np.sin(2 * np.pi * formants[0] * t) * 0.3 * envelope
    val += np.sin(2 * np.pi * formants[1] * t) * 0.2 * envelope
    val += np.sin(2 * np.pi * formants[2] * t) * 0.1 * envelope
    return val


def main():
    out_dir = Path("sessions")
    out_dir.mkdir(exist_ok=True)
    ts = datetime.now().strftime("%Y-%m-%d_%H-%M")
    filename = out_dir / f"C2-G2_УАИ_{ts}.wav"

    parts = []
    for note_name, f0 in NOTES.items():
        for vowel in VOWELS:
            parts.append(generate_tone(f0, DURATION, FORMANTS[vowel]))
            parts.append(np.zeros(int(SAMPLE_RATE * PAUSE)))
    samples = np.concatenate(parts)
    samples = np.clip(samples, -1.0, 1.0)
    int_samples = (samples * 32767).astype(np.int16)

    with wave.open(str(filename), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(int_samples.tobytes())
    print(f"Generated: {filename} ({len(samples) / SAMPLE_RATE:.1f}s)")


if __name__ == "__main__":
    main()
