# ADR 002: Raw → WAV recording via Python `wave`

**Status:** Accepted

**Context:** When recording via `arecord -t wav` followed by `terminate()`, the WAV header was incorrect — `arecord` did not finish writing the data size in the RIFF header on forced termination. This made the file unreadable for Praat and other analyzers.

**Decision:** Write raw data via `arecord` (no header), then open the raw data in Python via the `wave` module and write a correct WAV file with a proper header.

**Consequences:**
- WAV header is **ALWAYS** correct (verified with `ffprobe` and `xxd`)
- Extra raw → WAV conversion step
- Opportunity for preprocessing (normalization, silence trimming) between recording and saving
- Dependency on `arecord` (Linux only)
