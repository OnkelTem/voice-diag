#!/usr/bin/env bash
set -euo pipefail

if ! command -v praat &>/dev/null; then
    echo "WARNING: praat not found in PATH."
    echo "Install Praat from https://praat.org or set praat_path in config."
fi

pipx install --editable .
echo "Done. Run 'voice-diag --help' to get started."
