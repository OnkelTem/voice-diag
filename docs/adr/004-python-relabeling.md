# ADR 004: Segment relabeling in Python (and its removal)

**Status:** Superseded by removal

**Context:** After segmentation, Praat returns labels `segment_1, segment_2, ...`. For easier interpretation, segments were renamed to note labels like `C2_У, C2_А, ..., G2_И` — 5 notes × 3 vowels = 15 segments.

**Decision (initial):** Hardcode the sequence `NOTES = ["C2", "D2", "E2", "F2", "G2"]` and `VOWELS = ["У", "А", "И"]` in `voice_diag/analyze.py`. When exactly 15 segments are found, assign labels in order.

**Decision (revised):** Remove relabeling entirely. Labels `segment_N` are neutral and do not mislead. Note detection by actual frequency is a task for a future version.

**Consequences:**
- Labels are **ALWAYS** honest, independent of singing order
- Lost the ability to quickly visually identify the note
- In the future, note detection by pitch frequency can be added
