"""Transpose the chords in a chord chart written as text."""
from __future__ import annotations

import re

from ..chord_symbols import CHORD_RE, canonical_suffix
from ..pitch import pc_name, pitch_class

_BRACKET_RE = re.compile(r"\[([^\]\s]+)\]")
_BAR = {"|", "||", "/", "-", "x2", "x3", "x4", "%"}
FLAT_KEYS = {"F", "Bb", "Eb", "Ab", "Db", "Gb", "Dm", "Gm", "Cm", "Fm", "Bbm", "Ebm"}


def _chord_parts(token: str):
    """(root, suffix, bass) of a chord token, or None if the token is not a chord."""
    m = CHORD_RE.match(token)
    if not m or canonical_suffix(m.group("suffix")) is None:
        return None
    return m.group("root"), m.group("suffix"), m.group("bass")


def _move(token: str, semitones: int, flats: bool) -> str | None:
    parts = _chord_parts(token)
    if parts is None:
        return None
    root, suffix, bass = parts
    out = pc_name(pitch_class(root) + semitones, flats) + suffix
    if bass:
        out += "/" + pc_name(pitch_class(bass) + semitones, flats)
    return out


def _is_chord_line(line: str) -> bool:
    tokens = [t for t in line.split() if t not in _BAR]
    return bool(tokens) and all(_chord_parts(t) for t in tokens)


def transpose_chords(chart: str, semitones: int | None = None, to_key: str | None = None, from_key: str | None = None) -> dict:
    """Transpose every chord in a chord chart and keep the layout.

    chart: text with chords, either on their own lines above the lyrics or inline as [C] [Am].
    semitones: how far to move, positive is up. Use this or from_key with to_key.
    from_key, to_key: for example from_key "C" and to_key "Eb" moves up three semitones.
    Lines with ordinary words are left alone. Spacing between chords is kept as written.
    """
    if semitones is None:
        if not (from_key and to_key):
            raise ValueError("Give semitones, or both from_key and to_key.")
        semitones = (pitch_class(to_key) - pitch_class(from_key)) % 12
    semitones = int(semitones)
    flats = _prefers_flats(chart, to_key)

    def swap(match: re.Match) -> str:
        token = match.group(0)
        return _move(token, semitones, flats) or token

    def shift_line(line: str) -> str:
        if _is_chord_line(line):
            return re.sub(r"\S+", swap, line)
        return _BRACKET_RE.sub(lambda m: "[" + (_move(m.group(1), semitones, flats) or m.group(1)) + "]", line)

    lines = [shift_line(line) for line in chart.split("\n")]
    return {"semitones": semitones, "uses_flats": flats, "chart": "\n".join(lines)}


def _prefers_flats(chart: str, to_key: str | None) -> bool:
    """Flats when the target key is a flat key, otherwise when the chart already uses more flats than sharps."""
    if to_key:
        return to_key.strip() in FLAT_KEYS
    flats = sharps = 0
    for token in re.findall(r"[^\s\[\]|]+", chart):
        parts = _chord_parts(token)
        if parts:
            for note in (parts[0], parts[2]):
                flats += bool(note and note.endswith("b"))
                sharps += bool(note and note.endswith("#"))
    return flats > sharps
