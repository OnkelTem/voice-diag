# AGENTS.md — for AI assistants

## Project: voice-diag

CLI tool for acoustic voice analysis via Praat.

## Architecture

voice-diag/
├── voice_analyzer.praat    # Praat analysis script (only .praat file)
├── voice_diag/
│   ├── cli.py              # Entry point, argparse, recording
│   ├── analyze.py          # Run Praat, parse CSV, save
│   ├── compare.py          # Compare two sessions, color diff
│   ├── plot.py             # Plotly trend visualization
│   ├── config.py           # TOML config with default merge
│   ├── models.py           # Dataclasses: Metrics, Segment, Session
│   └── templates/
│       └── config.toml     # Config template (copied on first run)
├── docs/
│   └── adr/                # Architecture Decision Records
├── pyproject.toml
└── README.md

## Key conventions

- **Praat** — analysis engine only, called as a subprocess
- **Python** — CLI orchestrator, recording, saving, comparison, plotting
- **CSV** — session result storage format
- **Plotly** — interactive HTML plots for trend visualization
- **TOML** — config format (~/.config/voice-diag/config.toml)
- **Sessions** — WAV in ~/.voice-diag/sessions/, reports in ~/.voice-diag/reports/
- **Segment labels** — from config `sounds` (e.g. G2:У, G2:А, ...)

## Praat 6.4.67 — known quirks

- `To TextGrid (silences)` creates 1 tier (not 2)
- `To PointProcess (cc)` — two-object command (Sound + Pitch)
- `Get shimmer (local)` — two-object command (PointProcess + Sound)
- `Get jitter (local)` — single-object (PointProcess)
- `string$(val, prec)` does not work — use `fixed$(val, prec)`
- `To PowerCepstrogram` requires 4 arguments, pre-emphasis > 0
- `Get CPPS` requires 11 arguments
- `To Ltas` — 1 argument (bandwidth)
- `Get slope` — 5 arguments (lowFrom, lowTo, highFrom, highTo, method)

## Silence detection parameters (for vocals)

- silence_threshold = -35 dB
- min_silent_interval = 0.1 s
- min_sounding_interval = 0.5 s

## ADRs

| # | Decision |
|---|----------|
| 001 | CLI orchestrator instead of top-level Praat script |
| 002 | Raw → WAV recording via Python `wave` |
| 003 | Silence detection for segmentation |
| 004 | Segment relabeling in Python (reverted) |
| 005 | TOML config with default merge |
| 006 | Two-object `To PointProcess (cc)` command |
| 007 | Silence detection parameters for vocals |
| 008 | Plotly visualization for trend analysis |

Full text: `docs/adr/NN-title.md`
