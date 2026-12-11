"""Notes of a chord symbol."""
from __future__ import annotations

from ..chord_symbols import parse_chord


def chord_notes(chord: str) -> dict:
    """List the notes in a chord symbol, spelled with the right letters.

    chord: a symbol such as C, Am7, F#m7b5, Bbmaj7, Dsus4, G/B or Cadd9.
    """
    c = parse_chord(chord)
    notes = c.notes()
    return {"chord": c.symbol, "root": c.root, "notes": notes, "bass": c.bass or c.root}
