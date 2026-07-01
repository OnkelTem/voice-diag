import webbrowser
import tempfile
from pathlib import Path
from datetime import datetime

import plotly.graph_objects as go
from plotly.subplots import make_subplots

from voice_diag.models import Session
from voice_diag.log import log


def load_sessions(reports_dir: str) -> list[Session]:
    reports_path = Path(reports_dir)
    if not reports_path.exists():
        return []
    sessions = []
    for csv_file in sorted(reports_path.glob("*.csv")):
        try:
            s = Session.from_csv(str(csv_file))
            sessions.append(s)
        except Exception:
            log(f"Warning: could not parse {csv_file.name}")
    sessions.sort(key=lambda s: s.timestamp)
    return sessions


def group_by_note(sessions: list[Session], cfg: dict) -> dict:
    sounds = cfg.get("sounds", {})
    vowels = sounds.get("vowels", ["У", "А", "И"])
    notes = sounds.get("notes", ["G2", "F2", "E2", "D2", "C2"])

    label_to_note = {}
    for note in notes:
        for vowel in vowels:
            label_to_note[f"{note}:{vowel}"] = note

    params = ["pitch", "jitter", "shimmer", "hnr", "cpps", "spectral_slope"]

    result = {}
    for note in notes:
        result[note] = {p: [] for p in params}

    for session in sessions:
        note_values = {note: {p: [] for p in params} for note in notes}
        for seg in session.segments:
            note = label_to_note.get(seg.label)
            if note and note in note_values:
                m = seg.metrics
                note_values[note]["pitch"].append(m.pitch)
                note_values[note]["jitter"].append(m.jitter)
                note_values[note]["shimmer"].append(m.shimmer)
                note_values[note]["hnr"].append(m.hnr)
                note_values[note]["cpps"].append(m.cpps)
                note_values[note]["spectral_slope"].append(m.spectral_slope)

        ts = session.timestamp
        for note in notes:
            for p in params:
                vals = note_values[note][p]
                if vals:
                    result[note][p].append((ts, sum(vals) / len(vals)))

    return result


def plot_trend(cfg: dict, save_path: str | None = None):
    reports_dir = cfg["reports_dir"]
    sessions = load_sessions(reports_dir)
    if not sessions:
        log("No sessions found.")
        return

    data = group_by_note(sessions, cfg)

    params = [
        ("pitch", "Pitch (Hz)"),
        ("jitter", "Jitter"),
        ("shimmer", "Shimmer"),
        ("hnr", "HNR (dB)"),
        ("cpps", "CPPS (dB)"),
        ("spectral_slope", "Spectral Slope (dB)"),
    ]

    notes = list(data.keys())
    colors = ["#636efa", "#ef553b", "#00cc96", "#ab63fa", "#ffa15a"]

    fig = make_subplots(
        rows=3, cols=2,
        subplot_titles=[title for _, title in params],
        vertical_spacing=0.12,
        horizontal_spacing=0.1,
    )

    for idx, (param_key, param_title) in enumerate(params):
        row = idx // 2 + 1
        col = idx % 2 + 1

        for note_idx, note in enumerate(notes):
            points = data[note].get(param_key, [])
            if not points:
                continue
            timestamps = [p[0] for p in points]
            values = [p[1] for p in points]

            fig.add_trace(
                go.Scatter(
                    x=timestamps,
                    y=values,
                    mode="lines+markers",
                    name=note,
                    legendgroup=note,
                    showlegend=(idx == 0),
                    line=dict(color=colors[note_idx % len(colors)]),
                    marker=dict(size=6),
                    hovertemplate=f"{note}<br>%{{x|%Y-%m-%d %H:%M}}<br>%{{y:.3f}}<extra></extra>",
                ),
                row=row, col=col,
            )

        fig.update_xaxes(title_text="Date", row=row, col=col)
        fig.update_yaxes(title_text=param_title, row=row, col=col)

    fig.update_layout(
        title="Voice Parameters by Note (averaged across vowels)",
        height=900,
        hovermode="x unified",
        legend_title="Note",
    )

    html = fig.to_html(include_plotlyjs="cdn", full_html=True)

    if save_path:
        Path(save_path).write_text(html)
        log(f"Plot saved to {save_path}")
    else:
        with tempfile.NamedTemporaryFile(suffix=".html", delete=False, mode="w") as f:
            f.write(html)
            tmp_path = f.name
        webbrowser.open(f"file://{tmp_path}")
        log(f"Plot opened in browser (temp file: {tmp_path})")
