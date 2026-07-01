# ADR 005: TOML config with default merge

**Status:** Accepted

**Context:** The tool requires configuration: Praat path, session and report directories, recording parameters. Need to support user settings with sensible defaults.

**Decision:** Use TOML format. Config file — `~/.config/voice-diag/config.toml`. On first run, a template is copied from `voice_diag/templates/config.toml`. The user can override any parameter. The `--config` flag is supported for specifying an alternative path. Loading: defaults → user file (merge).

**Consequences:**
- TOML is human-readable, standard for Python tools
- Merge approach: the user only specifies what they want to change
- The template automatically explains all options
- Dependency on `tomllib` (Python 3.11+)
