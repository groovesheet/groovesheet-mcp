"""Spell scales and chords with the right letters (E-flat, not D-sharp)."""
from __future__ import annotations

from .pitch import LETTER_PC, LETTERS, parse_note


def accidental_text(shift: int) -> str:
    """"#" per sharp or "b" per flat."""
    return "#" * shift if shift > 0 else "b" * -shift


def spell(root: str, parts: list[tuple[int, int]]) -> list[str]:
    """Names of the notes above `root`.

    `parts` holds (semitones above the root, scale degree 1 to 14). The degree picks the
    letter, the semitones pick the accidental, so a minor third above E is G and above C is Eb.
    """
    letter, shift, _ = parse_note(root)
    root_pc = LETTER_PC[letter] + shift
    start = LETTERS.index(letter)
    names = []
    for semitones, degree in parts:
        target = (root_pc + semitones) % 12
        name = LETTERS[(start + degree - 1) % 7]
        diff = ((target - LETTER_PC[name] + 6) % 12) - 6
        names.append(name + accidental_text(diff))
    return names
