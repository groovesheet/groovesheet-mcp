#!/usr/bin/env bash
# Install the package with its test dependencies in a throwaway venv and run every test.
# Works on Linux, macOS and Git bash on Windows. Used by CI and by `kelin-build`.
set -euo pipefail
export PYTHONUTF8=1
python -m venv .venv
if [ -f .venv/Scripts/activate ]; then . .venv/Scripts/activate; else . .venv/bin/activate; fi
python -m pip install --quiet -e ".[dev]" music21 librosa
python -m pytest -q
