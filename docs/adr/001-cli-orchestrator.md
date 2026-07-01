# ADR 001: CLI orchestrator instead of top-level Praat script

**Status:** Accepted

**Context:** Initially, the Praat script was considered as the single entry point — the user runs `praat --run script.praat` directly. This caused issues with recording control, error handling, result parsing, and filesystem integration.

**Decision:** Use Python CLI (`voice_diag/cli.py`) as the orchestrator. The Praat script (`voice_analyzer.praat`) is called as a subprocess via `subprocess.run`, receives the WAV path as a command-line argument, outputs CSV to stdout. The Python wrapper parses CSV, saves the report, and manages sessions.

**Consequences:**
- Python handles recording, validation, saving, comparison
- Praat handles only acoustic analysis
- Easy to replace Praat with another engine (e.g., librosa) without changing the CLI
- Additional dependency on Python and subprocess
