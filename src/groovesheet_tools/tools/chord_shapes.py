"""Guitar and ukulele fingerings for a chord, with ASCII tab."""
from __future__ import annotations

from itertools import product

from ..chord_symbols import QUALITIES, parse_chord
from ..pitch import note_to_midi, pitch_class
from .instrument_tuning import TUNINGS

SUPPORTED = ("guitar", "guitar_drop_d", "guitar_dadgad", "guitar_half_step_down", "ukulele")
SPAN = 4  # frets one hand can cover


def _tab(tuning: list[str], frets: tuple[int | None, ...]) -> list[str]:
    """ASCII tab, highest string first."""
    labels = [n.rstrip("0123456789") for n in tuning]
    if len(labels) > 4 and labels[-1] == labels[0]:
        labels[-1] = labels[-1].lower()
    rows = []
    for label, fret in reversed(list(zip(labels, frets))):
        rows.append(f"{label}|-{'x' if fret is None else fret}-|")
    return rows


def chord_shapes(chord: str, instrument: str = "guitar", limit: int = 3, max_fret: int = 9) -> dict:
    """Find playable fingerings for a chord and draw them as tab.

    chord: a symbol such as C, Am7, F#m, Bbmaj7, D/F# or Gsus4.
    instrument: guitar, guitar_drop_d, guitar_dadgad, guitar_half_step_down or ukulele.
    limit: how many shapes to return, easiest first (1 to 8).
    max_fret: the highest fret to search, 3 to 15.
    Shapes are found by search, not copied from a chord book: open strings and low frets rank first.
    """
    if instrument not in SUPPORTED:
        raise ValueError(f"instrument must be one of: {', '.join(SUPPORTED)}.")
    if not 1 <= limit <= 8 or not 3 <= max_fret <= 15:
        raise ValueError("limit must be 1 to 8 and max_fret 3 to 15.")
    parsed = parse_chord(chord)
    parts = QUALITIES[parsed.suffix]
    pcs = set(parsed.pitch_classes())
    required = set(pcs)
    if len(parts) >= 4 and (7, 5) in parts:
        required.discard((pitch_class(parsed.root) + 7) % 12)
    bass_pc = pitch_class(parsed.bass or parsed.root)
    tuning = TUNINGS[instrument]
    open_midi = [note_to_midi(n) for n in tuning]
    guitar = instrument != "ukulele"
    min_sounded = 4 if guitar and len(parts) > 2 else 3
    found: dict[tuple, float] = {}
    for low in range(1, max_fret - SPAN + 2):
        options = [None, 0, *range(low, low + SPAN)]
        for frets in product(options, repeat=len(tuning)):
            sounded = [(i, f) for i, f in enumerate(frets) if f is not None]
            if len(sounded) < min_sounded:
                continue
            if guitar and sounded[-1][0] - sounded[0][0] + 1 != len(sounded):
                continue
            notes = [(open_midi[i] + f) % 12 for i, f in sounded]
            if guitar and notes[0] != bass_pc:
                continue
            if not required <= set(notes) or not set(notes) <= pcs:
                continue
            fretted = [f for f in frets if f]
            cost = 2 * (len(tuning) - len(sounded)) + 0.5 * sum(fretted) + 0.5 * max(0, len(fretted) - 4)
            found[frets] = cost
    ranked = sorted(found.items(), key=lambda kv: (kv[1], kv[0].count(None)))[:limit]
    if not ranked:
        raise ValueError(f"No playable {instrument} shape found for {chord} up to fret {max_fret}.")
    shapes = [
        {"frets": "".join("x" if f is None else (str(f) if f < 10 else f"({f})") for f in frets),
         "tab": _tab(tuning, frets)}
        for frets, _ in ranked
    ]
    return {"chord": parsed.symbol, "notes": parsed.notes(), "instrument": instrument,
            "strings_low_to_high": tuning, "shapes": shapes}
