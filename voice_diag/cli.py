import argparse
import os
import subprocess
import tempfile
import wave
import sys
from datetime import datetime
from importlib.resources import files as _pkg_files
from pathlib import Path

from voice_diag.analyze import analyze_file
from voice_diag.compare import compare_files
from voice_diag.config import load_config
from voice_diag.log import log
from voice_diag.plot import plot_trend

CFG = {}


def build_config(args) -> dict:
    config_path = args.config or os.path.expanduser("~/.config/voice-diag/config.toml")
    return load_config(config_path)


def ensure_user_config():
    config_dir = os.path.expanduser("~/.config/voice-diag")
    config_path = os.path.join(config_dir, "config.toml")
    os.makedirs(config_dir, exist_ok=True)
    if not os.path.exists(config_path):
        log(f"Config file not found, creating: {config_path}")
        template = (_pkg_files("voice_diag") / "templates" / "config.toml").read_text()
        with open(config_path, "w") as f:
            f.write(template)
        log(f"Config file created: {config_path}")


def cmd_record(args):
    cfg = CFG
    sessions_dir = Path(cfg["sessions_dir"])
    sessions_dir.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y-%m-%d_%H-%M")
    wav_name = f"session_{ts}.wav"
    wav_path = sessions_dir / wav_name
    log(f"Recording to {wav_path}...")

    raw_fd, raw_path = tempfile.mkstemp(suffix=".raw")
    os.close(raw_fd)
    proc = subprocess.Popen(
        ["arecord", "-r", "44100", "-f", "S16_LE", "-c", "1", "-t", "raw", raw_path],
        stderr=subprocess.DEVNULL,
    )
    log("Now recording... Sing your sequence. Press Enter when done.")
    try:
        input()
    except (EOFError, KeyboardInterrupt):
        pass
    proc.terminate()
    proc.wait()

    with open(raw_path, "rb") as f:
        raw_data = f.read()
    os.unlink(raw_path)

    with wave.open(str(wav_path), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(44100)
        wf.writeframes(raw_data)

    log(f"Recorded {len(raw_data) / 44100 / 2:.1f} seconds.")
    if len(raw_data) < 44100 * 2 * 5:
        log("Warning: recording is very short (< 5 seconds). Did you sing the full sequence?")
    log("Analyzing...")
    session = analyze_file(str(wav_path), cfg)
    log(f"Session saved. {len(session.segments)} segments detected.")


def cmd_analyze(args):
    session = analyze_file(args.wav, CFG)
    log(f"Analyzed: {len(session.segments)} segments found.")


def cmd_compare(args):
    compare_files(args.csv1, args.csv2)


def cmd_plot_trend(args):
    plot_trend(CFG, save_path=args.save)


def cmd_list(args):
    reports_dir = Path(CFG["reports_dir"])
    if not reports_dir.exists():
        log("No reports directory found.")
        return
    csv_files = sorted(reports_dir.glob("*.csv"))
    if not csv_files:
        log("No sessions found.")
        return
    print(f"{'#':>3}  {'Session':<25}  {'Segments':>8}")
    print("-" * 42)
    for i, p in enumerate(csv_files, 1):
        try:
            from voice_diag.models import Session as S
            s = S.from_csv(str(p))
            print(f"{i:>3}  {p.name:<25}  {len(s.segments):>8}")
        except Exception:
            print(f"{i:>3}  {p.name:<25}  {'?':>8}")


def main():
    global CFG
    parser = argparse.ArgumentParser(description="Voice Diagnostics Tool")
    parser.add_argument("--config", type=str, default=None, help="Config file path")
    subparsers = parser.add_subparsers(dest="command", required=False)

    p_record = subparsers.add_parser("record", help="Record and analyze voice")
    p_record.set_defaults(func=cmd_record)

    p_analyze = subparsers.add_parser("analyze", help="Analyze a WAV file")
    p_analyze.add_argument("wav", help="Path to WAV file")
    p_analyze.set_defaults(func=cmd_analyze)

    p_compare = subparsers.add_parser("compare", help="Compare two session CSVs")
    p_compare.add_argument("csv1", help="First CSV (earlier session)")
    p_compare.add_argument("csv2", help="Second CSV (later session)")
    p_compare.set_defaults(func=cmd_compare)

    p_plot = subparsers.add_parser("plot", help="Visualize sessions")
    p_plot_sub = p_plot.add_subparsers(dest="plot_cmd", required=True)

    p_trend = p_plot_sub.add_parser("trend", help="Trend over time (averaged across vowels, by note)")
    p_trend.add_argument("--save", type=str, default=None, help="Save HTML to file")
    p_trend.set_defaults(func=cmd_plot_trend)

    p_list = subparsers.add_parser("list", help="List all sessions")
    p_list.set_defaults(func=cmd_list)

    ensure_user_config()
    args = parser.parse_args()
    CFG = build_config(args)
    from voice_diag.praat_check import check_praat
    check_praat(CFG)
    if not args.command:
        parser.print_help()
        sys.exit(1)
    args.func(args)


if __name__ == "__main__":
    main()
