"""score_tools.py on a small two-part score built here."""
import json
import subprocess
import sys
from pathlib import Path

import pytest
from music21 import chord, converter, expressions, key, meter, note, stream, tempo

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "skills" / "groovesheet-score-editor" / "scripts" / "score_tools.py"


@pytest.fixture()
def score_file(tmp_path):
    s = stream.Score()
    melody = stream.Part()
    melody.partName = "Melody"
    bass = stream.Part()
    bass.partName = "Bass"
    bars = [
        ["C4", "D4", "E4", "F4"],
        ["G4", "G4", "A4", "G4"],
        ["F4", "F4", "A4", "C5"],
        ["G4", "B4", "D5", "G4"],
    ]
    roots = ["C3", "C3", "F2", "G2"]
    for i, (pitches, root) in enumerate(zip(bars, roots)):
        m = stream.Measure(number=i + 1)
        b = stream.Measure(number=i + 1)
        if i == 0:
            for target in (m, b):
                target.insert(0, key.KeySignature(0))
                target.insert(0, meter.TimeSignature("4/4"))
            m.insert(0, tempo.MetronomeMark(number=96))
        for j, p in enumerate(pitches):
            n = note.Note(p, quarterLength=1)
            if i == 1 and j == 0:
                n.expressions.append(expressions.Trill())
            m.append(n)
        if i == 0:
            grace = note.Note("B3").getGrace()
            m.insert(0, grace)
        b.append(chord.Chord([root, root[:-1] + str(int(root[-1]) + 1)], quarterLength=4))
        melody.append(m)
        bass.append(b)
    s.insert(0, melody)
    s.insert(0, bass)
    path = tmp_path / "little-song.musicxml"
    s.write("musicxml", fp=str(path))
    return path


def run(*args):
    out = subprocess.run([sys.executable, str(TOOL), *map(str, args)], capture_output=True, text=True)
    assert out.returncode == 0, out.stdout + out.stderr
    return json.loads(out.stdout)


def test_info(score_file):
    r = run("info", score_file)
    assert r["key"] == "C major"
    assert r["time_signature"] == "4/4"
    assert r["tempo_bpm"] == 96
    assert [p["name"] for p in r["parts"]] == ["Melody", "Bass"]


def test_transpose_by_semitones(score_file):
    r = run("transpose", score_file, "--semitones", "2")
    assert r["to_key"] == "D major"
    out = converter.parse(r["output"])
    first = next(n for n in out.parts[0].recurse().notes if not n.duration.isGrace)
    assert first.pitch.name == "D"


def test_transpose_to_named_key_uses_flats(score_file):
    r = run("transpose", score_file, "--to", "Bb")
    assert r["to_key"] == "Bb major"
    assert r["semitones"] == -2


def test_transpose_mode_note(score_file):
    r = run("transpose", score_file, "--to", "Am")
    assert "note" in r


def test_simplify_easy(score_file):
    r = run("simplify", score_file, "--level", "easy")
    assert r["grace_notes_removed"] >= 1
    assert r["ornaments_removed"] >= 1
    assert r["chords_thinned"] == 4
    out = converter.parse(r["output"])
    assert not list(out.recurse().getElementsByClass("Chord"))


def test_chords(score_file):
    r = run("chords", score_file)
    first = r["chart"].split("|")[1].strip()
    assert first == "C"
    assert r["bars"] == 4
    out = converter.parse(r["output"])
    assert list(out.recurse().getElementsByClass("ChordSymbol"))


def test_jianpu(score_file):
    r = run("jianpu", score_file, "--part", "1")
    assert r["jianpu"].startswith("1=C 4/4")
    assert "| 1 2 3 4 |" in r["jianpu"]


def test_extract_and_convert(score_file):
    r = run("extract", score_file, "--part", "bass")
    assert r["part"] == "Bass"
    assert len(converter.parse(r["output"]).parts) == 1
    r = run("convert", score_file, "--to", "midi")
    assert Path(r["output"]).suffix == ".mid"
    assert Path(r["output"]).stat().st_size > 0


def test_missing_file_is_reported(tmp_path):
    out = subprocess.run([sys.executable, str(TOOL), "info", str(tmp_path / "nope.xml")], capture_output=True, text=True)
    assert out.returncode == 1
    assert json.loads(out.stdout)["ok"] is False
