# ADR 008: Plotly visualization for trend analysis

**Status:** Accepted

**Context:** The tool collects acoustic parameters (pitch, jitter, shimmer, HNR, CPPS, spectral slope) across sessions. To track changes over time, a visual trend plot is needed.

**Decision:** Use Plotly for interactive HTML plots. The `plot trend` command generates 6 subplots (one per parameter), each with 5 lines (one per note, averaged across vowels). The HTML opens in the browser automatically.

**Consequences:**
- Interactive plots with hover, zoom, and toggle
- No persistent storage of plots (regenerated from CSV on demand)
- New dependency: `plotly`
- Config `sounds` restructured from flat list to grouped dict with `vowels` and `notes`
