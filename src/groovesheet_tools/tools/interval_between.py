"""Interval between two notes."""
from __future__ import annotations

from ..pitch import note_to_midi, pitch_class

NAMES = ("P1", "m2", "M2", "m3", "M3", "P4", "TT", "P5", "m6", "M6", "m7", "M7")
LONG = {
    "P1": "perfect unison", "m2": "minor second", "M2": "major second", "m3": "minor third",
    "M3": "major third", "P4": "perfect fourth", "TT": "tritone", "P5": "perfect fifth",
    "m6": "minor sixth", "M6": "major sixth", "m7": "minor seventh", "M7": "major seventh",
}


def interval_between(note_a: str, note_b: str) -> dict:
    """Name the interval from note_a up to note_b.

    With octaves (C4, G5) the answer counts the real distance. Without octaves (C, G) it is the
    distance going up, within one octave.
    """
    try:
        semitones = note_to_midi(note_b) - note_to_midi(note_a)
        has_octave = True
    except ValueError:
        semitones = (pitch_class(note_b) - pitch_class(note_a)) % 12
        has_octave = False
    direction = "up" if semitones >= 0 else "down"
    size = abs(semitones)
    octaves, rest = divmod(size, 12)
    short = "P8" if size and rest == 0 else NAMES[rest]
    name = "perfect octave" if short == "P8" else LONG[short]
    if octaves and short != "P8":
        name = f"{name} plus {octaves} octave{'s' if octaves > 1 else ''}"
    return {"from": note_a, "to": note_b, "semitones": semitones if has_octave else size,
            "direction": direction, "short": short, "name": name}
