# Voice Diagnostics — Usage

## Quick Start

1. Install Praat from https://praat.org
2. Install voice-diag:
   ```bash
   pipx install .
   ```
3. Record or generate a test sample:
   ```bash
   # Generate synthetic test sample (no microphone needed)
   python3 scripts/generate_sample.py
   ```
4. Analyze:
   ```bash
   voice-diag analyze sessions/C2-G2_УАИ_*.wav
   ```
5. Compare two sessions:
   ```bash
   voice-diag compare reports/session_1.csv reports/session_2.csv
   ```

## Configuration

Config file: `~/.config/voice-diag/config.toml`

Options (all commented out by default):
- `praat_path` — path to Praat executable (default: `praat`)
- `pitch_floor` / `pitch_ceiling` — pitch analysis range in Hz
- `silence_threshold` — silence detection threshold in dB
- `min_silent_interval` / `min_sounding_interval` — silence/sound duration in seconds
- `sessions_dir` / `reports_dir` — output directories

## CLI Commands

| Command | Description |
|---------|-------------|
| `voice-diag record` | Record 40s WAV via arecord + analyze |
| `voice-diag analyze <wav>` | Analyze existing WAV file |
| `voice-diag compare <csv1> <csv2>` | Compare two sessions |
| `voice-diag list` | List all saved sessions |

All commands accept `--config <path>` for custom config file.

## Measured Parameters

| Parameter | Meaning | Worsens when |
|-----------|---------|--------------|
| Pitch (F0) | Fundamental frequency (Hz) | decreases |
| Jitter | Frequency stability (%) | increases |
| Shimmer | Amplitude stability (%) | increases |
| HNR | Harmonics-to-Noise ratio (dB) | decreases |
| CPPS | Cepstral Peak Prominence (dB) | decreases |
| Spectral slope | Voice depth (dB/Hz) | decreases |

## Recording Format

5 notes (C2-G2, 65-98 Hz) × 3 vowels (У, А, И) = 15 segments, ~40s total.
