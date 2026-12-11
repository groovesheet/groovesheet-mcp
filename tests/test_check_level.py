"""check_level.py lists its profiles and grades a simple score."""
import subprocess
import sys
from pathlib import Path

from test_score_tools import score_file  # noqa: F401  (pytest fixture)

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "skills" / "groovesheet-arrange-for-level" / "scripts" / "check_level.py"


def run(*args):
    return subprocess.run([sys.executable, str(TOOL), *map(str, args)], capture_output=True, text=True)


def test_lists_profiles():
    out = run("--list")
    assert out.returncode == 0, out.stderr
    assert "piano" in out.stdout and "violin" in out.stdout


def test_estimates_a_grade(score_file):  # noqa: F811
    out = run(score_file, "--instrument", "piano", "--estimate")
    assert out.returncode in (0, 1), out.stderr
    assert out.stdout.strip()
