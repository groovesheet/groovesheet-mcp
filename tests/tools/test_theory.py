import pytest

from groovesheet_tools.chord_symbols import parse_chord
from groovesheet_tools.pitch import midi_to_note, note_to_midi, pitch_class
from groovesheet_tools.tools.analyze_progression import analyze_progression
from groovesheet_tools.tools.chord_notes import chord_notes
from groovesheet_tools.tools.find_chord import find_chord
from groovesheet_tools.tools.interval_between import interval_between
from groovesheet_tools.tools.scale_notes import scale_notes


def test_pitch_helpers():
    assert note_to_midi("C4") == 60 and note_to_midi("A4") == 69
    assert midi_to_note(61) == "C#4" and midi_to_note(61, flats=True) == "Db4"
    assert pitch_class("Bb") == 10 and pitch_class("E#") == 5
    with pytest.raises(ValueError):
        note_to_midi("C")
    with pytest.raises(ValueError):
        pitch_class("H")


def test_scales_use_the_right_letters():
    assert scale_notes("C")["notes"] == ["C", "D", "E", "F", "G", "A", "B"]
    assert scale_notes("F")["notes"] == ["F", "G", "A", "Bb", "C", "D", "E"]
    assert scale_notes("A", "minor")["notes"] == ["A", "B", "C", "D", "E", "F", "G"]
    assert scale_notes("D", "dorian")["notes"] == ["D", "E", "F", "G", "A", "B", "C"]
    assert scale_notes("C", "minor pentatonic")["notes"] == ["C", "Eb", "F", "G", "Bb"]
    assert scale_notes("F#")["notes"][-1] == "E#"
    with pytest.raises(ValueError):
        scale_notes("C", "nonsense")


def test_chord_notes():
    assert chord_notes("C")["notes"] == ["C", "E", "G"]
    assert chord_notes("Ebm7")["notes"] == ["Eb", "Gb", "Bb", "Db"]
    assert chord_notes("Bm7b5")["notes"] == ["B", "D", "F", "A"]
    assert chord_notes("G/B")["bass"] == "B"
    assert chord_notes("Cmaj7")["chord"] == "Cmaj7" and chord_notes("CM7")["chord"] == "Cmaj7"
    with pytest.raises(ValueError):
        chord_notes("Cxyz")
    with pytest.raises(ValueError):
        parse_chord("hello")


def test_interval_between():
    assert interval_between("C4", "G4")["short"] == "P5"
    assert interval_between("C4", "E5")["name"] == "major third plus 1 octave"
    assert interval_between("C", "E")["semitones"] == 4
    down = interval_between("G4", "C4")
    assert down["direction"] == "down" and down["semitones"] == -7
    assert interval_between("C4", "C5")["short"] == "P8"


def test_find_chord():
    names = [m["chord"] for m in find_chord(["C", "E", "G"])["matches"]]
    assert names[0] == "C"
    inversion = find_chord(["E", "G", "C"])["matches"][0]
    assert inversion["chord"] == "C/E" and inversion["inversion"]
    assert find_chord(["A", "C", "E", "G"])["matches"][0]["chord"] == "Am7"
    assert find_chord(["C", "Eb", "Gb"])["matches"][0]["chord"] == "Cdim"
    assert find_chord(["C", "D"])["matches"] == []


def test_progression_numerals():
    out = analyze_progression(["C", "G", "Am", "F"], "C major")
    assert out["numerals"] == "I V vi IV" and all(c["in_key"] for c in out["progression"])
    minor = analyze_progression(["Am", "G", "F", "E7"], "Am")
    assert minor["key"] == "A minor" and minor["numerals"] == "i bVII bVI V7"
    assert [c["in_key"] for c in minor["progression"]] == [True, True, True, False]
    seven = analyze_progression(["Dm7", "G7", "Cmaj7"], "C")
    assert seven["numerals"] == "ii7 V7 Imaj7"
    assert analyze_progression(["Bdim"], "C")["numerals"] == "vii°"
