"""Open-string tunings for common instruments."""
from __future__ import annotations

from ..pitch import midi_to_frequency, note_to_midi

TUNINGS: dict[str, list[str]] = {
    "guitar": ["E2", "A2", "D3", "G3", "B3", "E4"],
    "guitar_drop_d": ["D2", "A2", "D3", "G3", "B3", "E4"],
    "guitar_dadgad": ["D2", "A2", "D3", "G3", "A3", "D4"],
    "guitar_half_step_down": ["Eb2", "Ab2", "Db3", "Gb3", "Bb3", "Eb4"],
    "bass": ["E1", "A1", "D2", "G2"],
    "bass_5_string": ["B0", "E1", "A1", "D2", "G2"],
    "ukulele": ["G4", "C4", "E4", "A4"],
    "violin": ["G3", "D4", "A4", "E5"],
    "viola": ["C3", "G3", "D4", "A4"],
    "cello": ["C2", "G2", "D3", "A3"],
    "mandolin": ["G3", "D4", "A4", "E5"],
}


def instrument_tuning(instrument: str, a4_hz: float = 440.0) -> dict:
    """List the open strings of an instrument, lowest string first, with their frequencies.

    instrument: guitar, guitar_drop_d, guitar_dadgad, guitar_half_step_down, bass, bass_5_string,
        ukulele (high G), violin, viola, cello or mandolin.
    a4_hz: the reference pitch of A4. Default 440.
    """
    key = instrument.strip().lower().replace(" ", "_")
    if key not in TUNINGS:
        raise ValueError(f"Unknown instrument {instrument!r}. Choose from: {', '.join(TUNINGS)}.")
    strings = [
        {"note": n, "frequency_hz": round(midi_to_frequency(note_to_midi(n), a4_hz), 2)}
        for n in TUNINGS[key]
    ]
    result = {"instrument": key, "strings": strings}
    if key == "ukulele":
        result["note"] = "Ukulele is listed in re-entrant order (G4 first)."
    return result
