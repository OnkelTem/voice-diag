# ADR 003: Silence detection for segmentation

**Status:** Accepted

**Context:** Voice analysis by segments (notes/phrases) requires automatic splitting of the recording into individual sounds. Considered options: fixed windows, manual labeling, VAD detector, silence detection via Praat.

**Decision:** Use `To TextGrid (silences)` in Praat. The command accepts a silence threshold, minimum silent interval, and minimum sounding interval. The result is a TextGrid with a tier where intervals are labeled as "silent" or "sounding". The Python script selects only "sounding" intervals.

**Consequences:**
- No manual labeling **REQUIRED**
- Parameters (threshold, min duration) need tuning for the signal type
- In Praat 6.4.67 the command creates 1 tier (not 2, as in older versions)
- Short pauses between notes **MAY NOT** be detected with a high `min_silent_interval`
