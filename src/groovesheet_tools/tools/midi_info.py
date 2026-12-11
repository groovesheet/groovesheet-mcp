"""Read facts about a MIDI file."""
from __future__ import annotations

import mido

from ..pitch import midi_to_note


def midi_info(path: str) -> dict:
    """Describe a MIDI file: tempo, time signature, length, and the note range of each track.

    path: a .mid or .midi file. The file is only read, never changed.
    """
    try:
        mid = mido.MidiFile(path)
    except (OSError, ValueError, EOFError) as exc:
        raise ValueError(f"Could not read {path} as MIDI ({exc}).") from exc
    tempos, signatures, keys, tracks = [], [], [], []
    for number, track in enumerate(mid.tracks):
        name, pitches, ticks, drums = None, [], 0, False
        for msg in track:
            ticks += msg.time
            if msg.type == "track_name" and name is None:
                name = msg.name
            elif msg.type == "set_tempo":
                tempos.append({"tick": ticks, "bpm": round(mido.tempo2bpm(msg.tempo), 2)})
            elif msg.type == "time_signature":
                signatures.append(f"{msg.numerator}/{msg.denominator}")
            elif msg.type == "key_signature":
                keys.append(msg.key)
            elif msg.type == "note_on" and msg.velocity > 0:
                pitches.append(msg.note)
                drums = drums or msg.channel == 9
        entry = {"track": number, "name": name, "notes": len(pitches), "drums": drums}
        if pitches and not drums:
            entry["lowest"], entry["highest"] = midi_to_note(min(pitches)), midi_to_note(max(pitches))
        tracks.append(entry)
    try:
        seconds = round(mid.length, 2)
    except (ValueError, TypeError):
        seconds = None
    return {"type": mid.type, "ticks_per_beat": mid.ticks_per_beat, "length_seconds": seconds,
            "tempos": tempos or [{"tick": 0, "bpm": 120.0, "default": True}],
            "time_signatures": list(dict.fromkeys(signatures)) or ["4/4 (default)"],
            "key_signatures": list(dict.fromkeys(keys)), "tracks": tracks}
