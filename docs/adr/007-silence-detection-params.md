# ADR 007: Silence detection parameters for vocals

**Status:** Accepted

**Context:** Silence detection via `To TextGrid (silences)` requires tuning three key parameters: silence threshold (`silence_threshold`), minimum silent interval (`min_silent_interval`), and minimum sounding interval (`min_sounding_interval`). With default values (-25 dB, 0.3 s), short pauses between notes were not detected, and multiple notes merged into a single segment.

**Decision:** Set:
- `silence_threshold = -35` dB (instead of -25) — to more accurately detect quiet phrase endings as silence
- `min_silent_interval = 0.1` s (instead of 0.3) — to catch short pauses between notes
- `min_sounding_interval = 0.5` s (unchanged) — to filter out random short noises

**Consequences:**
- 15 segments instead of 11 on the test recording
- More accurate note separation
- Risk of false silence detection inside a long note (not observed)
- Parameters **MAY** need adjustment for a different voice type or tempo
