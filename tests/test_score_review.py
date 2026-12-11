"""The score review scripts: MusicXML audit, bar-by-bar compare, and the ABC writing guide."""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

from test_score_tools import score_file  # noqa: F401  (pytest fixture)

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "groovesheet-score-review" / "scripts"
EDITOR = ROOT / "skills" / "groovesheet-score-editor" / "scripts" / "score_tools.py"


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


audit = load("audit_musicxml")


def xml(notes):
    return ('<score-partwise><part id="P1"><measure number="1"><attributes><divisions>8</divisions>'
            f'</attributes>{notes}</measure></part></score-partwise>')


def note(ident, step="C", extra=""):
    return (f'<note id="{ident}">{extra}<pitch><step>{step}</step><octave>4</octave></pitch><duration>2</duration>'
            '<voice>1</voice><type>16th</type><staff>1</staff></note>')


def test_audit_flags_unbeamed_runs_without_failing(tmp_path):
    path = tmp_path / "run.musicxml"
    body = xml("".join(note(f"n{i}") for i in range(4)))
    path.write_text(body)
    report, _ = audit.inspect(path)
    assert report["unbeamed_short_runs"]["examples"][0]["notes"] == 4
    assert report["unsafe"]["count"] == 0
    out = subprocess.run([sys.executable, str(SCRIPTS / "audit_musicxml.py"), str(path)], capture_output=True,
                         text=True)
    assert out.returncode == 0, out.stderr
    assert path.read_text() == body


def test_audit_fails_on_duplicate_ids_and_split_chords(tmp_path):
    dup = tmp_path / "dup.musicxml"
    dup.write_text(xml(note("a") + note("a", "E")))
    assert audit.inspect(dup)[0]["unsafe"]["examples"][0]["kind"] == "duplicate_note_id"
    split = tmp_path / "split.musicxml"
    clef = "<attributes><clef><sign>G</sign><line>2</line></clef></attributes>"
    split.write_text(xml(note("base") + clef + note("member", "E", "<chord/>")))
    assert audit.inspect(split)[0]["unsafe"]["examples"][0]["kind"] == "direction_inside_chord"
    out = subprocess.run([sys.executable, str(SCRIPTS / "audit_musicxml.py"), str(split)], capture_output=True,
                         text=True)
    assert out.returncode == 1


def test_audit_compares_note_ids(tmp_path):
    before, after = tmp_path / "a.musicxml", tmp_path / "b.musicxml"
    before.write_text(xml(note("x") + note("y")))
    after.write_text(xml(note("x", "D") + note("z")))
    changes = audit.compare(audit.inspect(before)[1], audit.inspect(after)[1])
    assert changes["removed_attack_ids"]["examples"] == ["y"]
    assert changes["added_attack_ids"]["examples"] == ["z"]
    assert changes["pitch_changed"]["examples"] == ["x"]


def test_audit_refuses_entities(tmp_path):
    path = tmp_path / "evil.musicxml"
    path.write_text('<!DOCTYPE x [<!ENTITY a "b">]>' + xml(note("a")))
    with pytest.raises(ValueError):
        audit.inspect(path)


def compare_cli(a, b, *extra):
    out = subprocess.run([sys.executable, str(SCRIPTS / "compare_scores.py"), str(a), str(b), *extra],
                         capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    return json.loads(out.stdout)


def test_compare_same_file_is_identical(score_file):  # noqa: F811
    result = compare_cli(score_file, score_file)
    assert result["identical_notes"] is True
    assert all(p["bad_bar_lengths_after"] == [] for p in result["parts"])


def test_compare_sees_a_transpose_in_every_bar(score_file, tmp_path):  # noqa: F811
    out = subprocess.run([sys.executable, str(EDITOR), "transpose", str(score_file), "--to", "D",
                          "--output", str(tmp_path / "d.musicxml")], capture_output=True, text=True)
    assert out.returncode == 0, out.stdout + out.stderr
    result = compare_cli(score_file, tmp_path / "d.musicxml", "--part", "1")
    melody = result["parts"][0]
    assert result["identical_notes"] is False
    assert melody["bars_changed"] == melody["bars_before"] == 4
    assert "1:C4" in melody["changes"][0]["removed"] and "1:D4" in melody["changes"][0]["added"]


def test_compare_finds_an_overfull_bar(score_file, tmp_path):  # noqa: F811
    from music21 import converter, note as m21note

    s = converter.parse(str(score_file))
    s.parts[0].getElementsByClass("Measure")[1].append(m21note.Note("C5"))
    broken = tmp_path / "broken.musicxml"
    s.write("musicxml", fp=str(broken))
    result = compare_cli(score_file, broken, "--part", "1")
    bad = result["parts"][0]["bad_bar_lengths_after"]
    assert bad and bad[0]["bar"] == 2 and bad[0]["problem"] == "overfull"


def test_abc_guide_header_converts(tmp_path):
    guide = (ROOT / "skills" / "groovesheet-score-editor" / "references" / "abc.md").read_text()
    assert "music21" in guide
    abc = tmp_path / "tune.abc"
    abc.write_text("X:1\nT:Test\nM:4/4\nL:1/4\nK:C\nC D E F | G A B c |]\n")
    out = subprocess.run([sys.executable, str(EDITOR), "convert", str(abc), "--to", "musicxml",
                          "--output", str(tmp_path / "tune.musicxml")], capture_output=True, text=True)
    assert out.returncode == 0, out.stdout + out.stderr
    assert (tmp_path / "tune.musicxml").exists()


def test_probe_rejects_long_windows(tmp_path):
    probe = load("probe_passage")
    with pytest.raises(SystemExit):
        probe.probe(tmp_path / "x.wav", 0, 30, tmp_path / "out")
