#!/usr/bin/env python3
"""Run a GrooveSheet free tool from a checkout, without installing the package.

    python run_tool.py list
    python run_tool.py run scale_notes '{"root": "D", "scale": "dorian"}'

Needs Python 3.10+ with numpy and mido.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "src"))

from groovesheet_tools.cli import main  # noqa: E402

sys.exit(main())
