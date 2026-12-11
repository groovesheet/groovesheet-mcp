"""Chord symbols: the qualities we know, parsing "Am7/G" and spelling the notes."""
from __future__ import annotations

import re
from dataclasses import dataclass

from .pitch import pitch_class
from .spelling import spell

# canonical suffix -> list of (semitones above the root, scale degree)
QUALITIES: dict[str, list[tuple[int, int]]] = {
    "": [(0, 1), (4, 3), (7, 5)],
    "m": [(0, 1), (3, 3), (7, 5)],
    "dim": [(0, 1), (3, 3), (6, 5)],
    "aug": [(0, 1), (4, 3), (8, 5)],
    "sus2": [(0, 1), (2, 2), (7, 5)],
    "sus4": [(0, 1), (5, 4), (7, 5)],
    "5": [(0, 1), (7, 5)],
    "6": [(0, 1), (4, 3), (7, 5), (9, 6)],
    "m6": [(0, 1), (3, 3), (7, 5), (9, 6)],
    "7": [(0, 1), (4, 3), (7, 5), (10, 7)],
    "maj7": [(0, 1), (4, 3), (7, 5), (11, 7)],
    "m7": [(0, 1), (3, 3), (7, 5), (10, 7)],
    "mMaj7": [(0, 1), (3, 3), (7, 5), (11, 7)],
    "m7b5": [(0, 1), (3, 3), (6, 5), (10, 7)],
    "dim7": [(0, 1), (3, 3), (6, 5), (9, 7)],
    "7sus4": [(0, 1), (5, 4), (7, 5), (10, 7)],
    "add9": [(0, 1), (4, 3), (7, 5), (14, 9)],
    "9": [(0, 1), (4, 3), (7, 5), (10, 7), (14, 9)],
    "maj9": [(0, 1), (4, 3), (7, 5), (11, 7), (14, 9)],
    "m9": [(0, 1), (3, 3), (7, 5), (10, 7), (14, 9)],
}

ALIASES = {
    "M": "", "maj": "", "min": "m", "-": "m", "mi": "m",
    "o": "dim", "°": "dim", "+": "aug",
    "sus": "sus4", "M7": "maj7", "Δ": "maj7", "Δ7": "maj7", "min7": "m7", "-7": "m7",
    "m(maj7)": "mMaj7", "minMaj7": "mMaj7", "ø": "m7b5", "ø7": "m7b5", "min7b5": "m7b5",
    "°7": "dim7", "o7": "dim7", "min6": "m6", "-6": "m6", "M9": "maj9", "min9": "m9", "-9": "m9",
    "2": "sus2", "4": "sus4", "dom7": "7",
}

CHORD_RE = re.compile(
    r"^(?P<root>[A-G][#b]?)(?P<suffix>[A-Za-z0-9#+\-°øΔ()]*)(?:/(?P<bass>[A-G][#b]?))?$"
)


@dataclass(frozen=True)
class Chord:
    """A parsed chord symbol. `suffix` is the canonical quality (see QUALITIES)."""

    root: str
    suffix: str
    bass: str | None = None

    @property
    def symbol(self) -> str:
        """The chord written in canonical form, for example "Am7/G"."""
        return f"{self.root}{self.suffix}" + (f"/{self.bass}" if self.bass else "")

    def notes(self) -> list[str]:
        """Note names, root first, spelled by letter."""
        return spell(self.root, QUALITIES[self.suffix])

    def pitch_classes(self) -> list[int]:
        """Pitch classes 0 to 11 of the chord notes, root first."""
        return [pitch_class(n) for n in self.notes()]


def canonical_suffix(suffix: str) -> str | None:
    """The canonical quality for a written suffix, or None when we do not know it."""
    if suffix in QUALITIES:
        return suffix
    return ALIASES.get(suffix)


def parse_chord(symbol: str) -> Chord:
    """Parse a chord symbol such as C, F#m7, Bbmaj7 or D/F#."""
    m = CHORD_RE.match(symbol.strip())
    if not m:
        raise ValueError(f"Not a chord symbol: {symbol!r}.")
    suffix = canonical_suffix(m.group("suffix"))
    if suffix is None:
        raise ValueError(f"Unsupported chord quality {m.group('suffix')!r} in {symbol!r}.")
    return Chord(m.group("root"), suffix, m.group("bass"))
