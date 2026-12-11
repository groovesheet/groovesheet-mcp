"""Notes of a scale."""
from __future__ import annotations

from ..pitch import parse_note
from ..spelling import spell

# name -> (semitones above the root, scale degree)
SCALES: dict[str, list[tuple[int, int]]] = {
    "major": [(0, 1), (2, 2), (4, 3), (5, 4), (7, 5), (9, 6), (11, 7)],
    "natural_minor": [(0, 1), (2, 2), (3, 3), (5, 4), (7, 5), (8, 6), (10, 7)],
    "harmonic_minor": [(0, 1), (2, 2), (3, 3), (5, 4), (7, 5), (8, 6), (11, 7)],
    "melodic_minor": [(0, 1), (2, 2), (3, 3), (5, 4), (7, 5), (9, 6), (11, 7)],
    "dorian": [(0, 1), (2, 2), (3, 3), (5, 4), (7, 5), (9, 6), (10, 7)],
    "phrygian": [(0, 1), (1, 2), (3, 3), (5, 4), (7, 5), (8, 6), (10, 7)],
    "lydian": [(0, 1), (2, 2), (4, 3), (6, 4), (7, 5), (9, 6), (11, 7)],
    "mixolydian": [(0, 1), (2, 2), (4, 3), (5, 4), (7, 5), (9, 6), (10, 7)],
    "locrian": [(0, 1), (1, 2), (3, 3), (5, 4), (6, 5), (8, 6), (10, 7)],
    "major_pentatonic": [(0, 1), (2, 2), (4, 3), (7, 5), (9, 6)],
    "minor_pentatonic": [(0, 1), (3, 3), (5, 4), (7, 5), (10, 7)],
    "blues": [(0, 1), (3, 3), (5, 4), (6, 5), (7, 5), (10, 7)],
}


def scale_notes(root: str, scale: str = "major") -> dict:
    """List the notes of a scale, spelled with the right letters.

    root: note name such as C, F# or Bb.
    scale: major, natural_minor, harmonic_minor, melodic_minor, dorian, phrygian, lydian,
        mixolydian, locrian, major_pentatonic, minor_pentatonic or blues.
    """
    parse_note(root)
    key = scale.strip().lower().replace(" ", "_")
    key = {"minor": "natural_minor"}.get(key, key)
    if key not in SCALES:
        raise ValueError(f"Unknown scale {scale!r}. Choose from: {', '.join(SCALES)}.")
    return {"root": root, "scale": key, "notes": spell(root, SCALES[key]), "semitones": [s for s, _ in SCALES[key]]}
