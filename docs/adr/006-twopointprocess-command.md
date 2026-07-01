# ADR 006: Two-object `To PointProcess (cc)` command

**Status:** Accepted

**Context:** Computing jitter and shimmer requires a PointProcess — an object containing glottal pulse times. In Praat documentation, `To PointProcess (cc)` is mentioned as a Sound method. However, in Praat 6.4.67 this command does not work when only a Sound is selected.

**Decision:** Use the two-object form: select Sound + Pitch together, then call `To PointProcess (cc)`. Alternative — `To PointProcess (periodic, cc): 75, 600` (single-object, creates Pitch internally). The first option was chosen since Pitch is already created for F0 measurement.

**Consequences:**
- `selectObject: segment, pitch` before calling `To PointProcess (cc)`
- `Get jitter (local)` — single-object command (PointProcess)
- `Get shimmer (local)` — two-object command (PointProcess + Sound)
- All `To PointProcess` variants without a pre-existing Pitch do not work in this version
