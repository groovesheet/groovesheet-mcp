"""Frequency of a note."""
from __future__ import annotations

from ..pitch import midi_to_frequency, note_to_midi


def note_frequency(note: str, a4_hz: float = 440.0) -> dict:
    """Give the frequency in Hz and the MIDI number of a note with an octave, such as A4 or F#3.

    a4_hz: the reference pitch of A4. Default 440.
    """
    midi = note_to_midi(note)
    return {"note": note, "midi": midi, "frequency_hz": round(midi_to_frequency(midi, a4_hz), 3)}
