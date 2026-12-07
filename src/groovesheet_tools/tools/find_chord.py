"""Name the chord a set of notes makes."""
from __future__ import annotations

from ..chord_symbols import QUALITIES
from ..pitch import pc_name, pitch_class, parse_note


def find_chord(notes: list[str]) -> dict:
    """Name the chord that a list of notes spells, including inversions.

    notes: note names, lowest first, for example ["E", "G", "C"] or ["A2", "C4", "E4", "G4"].
    The first note is taken as the bass. Returns every exact match, best first.
    """
    if len(notes) < 2:
        raise ValueError("Give at least two notes.")
    for n in notes:
        parse_note(n)
    pcs = [pitch_class(n) for n in notes]
    pc_set = set(pcs)
    bass = pcs[0]
    flats = any(parse_note(n)[1] < 0 for n in notes)
    matches = []
    for root in sorted(pc_set, key=lambda r: (r != bass, r)):
        for suffix, parts in QUALITIES.items():
            if {(root + s) % 12 for s, _ in parts} != pc_set:
                continue
            name = pc_name(root, flats) + suffix
            if root != bass:
                name += "/" + pc_name(bass, flats)
            matches.append({"chord": name, "root": pc_name(root, flats), "inversion": root != bass})
    matches.sort(key=lambda m: (m["inversion"], len(m["chord"])))
    return {"notes": notes, "matches": matches}
