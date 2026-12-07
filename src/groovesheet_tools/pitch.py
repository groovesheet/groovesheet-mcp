"""Note names, MIDI numbers, frequencies and pitch classes."""
from __future__ import annotations

import math
import re

SHARP_NAMES = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")
FLAT_NAMES = ("C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B")
LETTERS = ("C", "D", "E", "F", "G", "A", "B")
LETTER_PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}

_NOTE_RE = re.compile(r"^([A-Ga-g])([#b]*)(-?\d+)?$")


def parse_note(name: str) -> tuple[str, int, int | None]:
    """Split a note name like "F#3" or "Bb" into (letter, accidental, octave).

    The accidental is +1 per sharp and -1 per flat. The octave is None when absent.
    """
    m = _NOTE_RE.match(name.strip())
    if not m:
        raise ValueError(f"Not a note name: {name!r}. Use names like C, F#, Bb or A4.")
    letter, accidentals, octave = m.groups()
    shift = accidentals.count("#") - accidentals.count("b")
    return letter.upper(), shift, int(octave) if octave is not None else None


def pitch_class(name: str) -> int:
    """Pitch class 0 to 11 of a note name (C is 0). The octave is ignored."""
    letter, shift, _ = parse_note(name)
    return (LETTER_PC[letter] + shift) % 12


def note_to_midi(name: str) -> int:
    """MIDI number of a note name with an octave. C4 is 60, A4 is 69."""
    letter, shift, octave = parse_note(name)
    if octave is None:
        raise ValueError(f"{name!r} needs an octave, for example {name}4.")
    return 12 * (octave + 1) + LETTER_PC[letter] + shift


def midi_to_note(midi: int, flats: bool = False) -> str:
    """Note name with octave for a MIDI number. 60 is C4."""
    names = FLAT_NAMES if flats else SHARP_NAMES
    return f"{names[midi % 12]}{midi // 12 - 1}"


def pc_name(pc: int, flats: bool = False) -> str:
    """Note name without octave for a pitch class."""
    return (FLAT_NAMES if flats else SHARP_NAMES)[pc % 12]


def midi_to_frequency(midi: float, a4: float = 440.0) -> float:
    """Frequency in Hz of a MIDI number (may be fractional)."""
    return a4 * 2 ** ((midi - 69) / 12)


def frequency_to_midi(frequency: float, a4: float = 440.0) -> float:
    """Fractional MIDI number of a frequency in Hz."""
    if frequency <= 0:
        raise ValueError("Frequency must be above 0 Hz.")
    return 69 + 12 * math.log2(frequency / a4)
