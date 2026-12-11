"""Tempo in beats per minute to milliseconds per note value."""
from __future__ import annotations

# name -> length in quarter notes
NOTE_VALUES = {
    "whole": 4.0, "half": 2.0, "quarter": 1.0, "eighth": 0.5, "sixteenth": 0.25, "thirty_second": 0.125,
}


def bpm_to_ms(bpm: float) -> dict:
    """Convert a tempo to milliseconds for each note value, plus dotted and triplet versions.

    Useful for delay and echo times, LFO sync and click timing.
    bpm: beats (quarter notes) per minute, between 1 and 999.
    """
    if not 1 <= bpm <= 999:
        raise ValueError("bpm must be between 1 and 999.")
    quarter_ms = 60000 / bpm
    table = {}
    for name, quarters in NOTE_VALUES.items():
        ms = quarter_ms * quarters
        table[name] = {
            "ms": round(ms, 3),
            "dotted_ms": round(ms * 1.5, 3),
            "triplet_ms": round(ms * 2 / 3, 3),
            "hz": round(1000 / ms, 4),
        }
    return {"bpm": bpm, "beat_ms": round(quarter_ms, 3), "bar_ms_4_4": round(quarter_ms * 4, 3), "notes": table}
