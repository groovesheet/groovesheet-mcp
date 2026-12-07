"""Tuner helper: which note is this frequency, and how many cents off."""
from __future__ import annotations

from ..pitch import frequency_to_midi, midi_to_frequency, midi_to_note


def tune_frequency(frequency_hz: float, a4_hz: float = 440.0, tolerance_cents: float = 5.0) -> dict:
    """Name the nearest note for a frequency and say if it is sharp, flat or in tune.

    frequency_hz: the measured pitch in Hz, for example 436.
    a4_hz: the reference pitch of A4. Default 440.
    tolerance_cents: how far off still counts as in tune. Default 5.
    """
    midi = frequency_to_midi(frequency_hz, a4_hz)
    nearest = round(midi)
    cents = round((midi - nearest) * 100, 1)
    status = "in tune" if abs(cents) <= tolerance_cents else ("sharp" if cents > 0 else "flat")
    return {
        "frequency_hz": frequency_hz,
        "note": midi_to_note(nearest),
        "note_frequency_hz": round(midi_to_frequency(nearest, a4_hz), 2),
        "cents": cents,
        "status": status,
    }
