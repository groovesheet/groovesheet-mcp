from pathlib import Path

import pytest

from groovesheet_tools.tools.bpm_to_ms import bpm_to_ms
from groovesheet_tools.tools.chord_shapes import chord_shapes
from groovesheet_tools.tools.instrument_tuning import instrument_tuning
from groovesheet_tools.tools.note_frequency import note_frequency
from groovesheet_tools.tools.tap_tempo import tap_tempo
from groovesheet_tools.tools.transpose_chords import transpose_chords
from groovesheet_tools.tools.tune_frequency import tune_frequency

CHART = (Path(__file__).parent / "fixtures" / "chart.txt").read_text(encoding="utf-8")


def test_tuner():
    a = tune_frequency(440)
    assert a["note"] == "A4" and a["cents"] == 0 and a["status"] == "in tune"
    flat = tune_frequency(436)
    assert flat["note"] == "A4" and flat["status"] == "flat" and -16 < flat["cents"] < -14
    assert tune_frequency(82.41)["note"] == "E2"
    assert tune_frequency(442, a4_hz=442)["status"] == "in tune"
    with pytest.raises(ValueError):
        tune_frequency(0)


def test_note_frequency_and_tunings():
    assert note_frequency("A4")["frequency_hz"] == 440
    assert note_frequency("C4")["frequency_hz"] == pytest.approx(261.626, abs=0.01)
    guitar = instrument_tuning("guitar")["strings"]
    assert [s["note"] for s in guitar] == ["E2", "A2", "D3", "G3", "B3", "E4"]
    assert guitar[0]["frequency_hz"] == pytest.approx(82.41, abs=0.01)
    assert len(instrument_tuning("bass")["strings"]) == 4
    with pytest.raises(ValueError):
        instrument_tuning("kazoo")


def test_bpm_to_ms():
    out = bpm_to_ms(120)
    assert out["beat_ms"] == 500 and out["notes"]["eighth"]["ms"] == 250
    assert out["notes"]["quarter"]["dotted_ms"] == 750 and out["notes"]["quarter"]["triplet_ms"] == pytest.approx(333.333)
    with pytest.raises(ValueError):
        bpm_to_ms(0)


def test_tap_tempo():
    taps = [0, 0.5, 1.0, 1.5, 2.0, 2.52]
    out = tap_tempo(taps)
    assert out["bpm"] == 120 and out["steadiness"] == "steady"
    assert tap_tempo([0, 0.5, 1.2, 1.5, 2.3])["steadiness"] == "uneven"
    with pytest.raises(ValueError):
        tap_tempo([0, 1, 2])
    with pytest.raises(ValueError):
        tap_tempo([0, 1, 1, 2])


def test_transpose_chart_up_a_tone():
    out = transpose_chords(CHART, semitones=2)["chart"].split("\n")
    assert out[0] == "Verse"
    assert out[1] == "D        Bm       G        A7"
    assert out[2] == "Hello from the other side"
    assert out[3] == "Em7   A/C#   |  Dmaj7"
    assert out[4] == "Inline [D]words and [G#m7]chords"


def test_transpose_by_key_picks_flats():
    out = transpose_chords("C  F  G7", from_key="C", to_key="Eb")
    assert out["semitones"] == 3 and out["chart"] == "Eb  Ab  Bb7"
    assert transpose_chords("Bb  Eb", semitones=-2)["chart"] == "Ab  Db"
    with pytest.raises(ValueError):
        transpose_chords("C")


def test_chord_shapes_open_c_and_am():
    c = chord_shapes("C")
    assert "x32010" in [s["frets"] for s in c["shapes"]]
    assert c["shapes"][0]["tab"][0].startswith("e|")
    assert chord_shapes("Am")["shapes"][0]["frets"] == "x02210"
    assert chord_shapes("G")["shapes"][0]["frets"].startswith("3")
    uke = chord_shapes("C", instrument="ukulele")
    assert uke["shapes"][0]["frets"] == "0003"
    with pytest.raises(ValueError):
        chord_shapes("C", instrument="banjo")
