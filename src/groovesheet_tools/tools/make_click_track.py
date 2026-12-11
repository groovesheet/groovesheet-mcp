"""Write a metronome click track as a WAV file."""
from __future__ import annotations

import numpy as np

from ..audio_io import write_wav

CLICK_SECONDS = 0.03


def _click(freq: float, amp: float, rate: int) -> np.ndarray:
    t = np.arange(int(CLICK_SECONDS * rate)) / rate
    return (amp * np.sin(2 * np.pi * freq * t) * np.exp(-t * 150)).astype(np.float32)


def make_click_track(path: str, bpm: float, bars: int = 4, beats_per_bar: int = 4, subdivision: int = 1, sample_rate: int = 44100) -> dict:
    """Write a metronome click track to a mono 16-bit WAV file.

    path: where to write, ending in .wav.
    bpm: tempo in beats per minute, 20 to 400.
    bars: how many bars, 1 to 512.
    beats_per_bar: 1 to 16. The first beat of each bar has a higher click.
    subdivision: clicks per beat, 1 to 4. The extra clicks are quieter.
    """
    if not path.lower().endswith(".wav"):
        raise ValueError("path must end in .wav")
    if not 20 <= bpm <= 400:
        raise ValueError("bpm must be between 20 and 400.")
    if not 1 <= bars <= 512 or not 1 <= beats_per_bar <= 16 or not 1 <= subdivision <= 4:
        raise ValueError("bars must be 1 to 512, beats_per_bar 1 to 16 and subdivision 1 to 4.")
    step = 60.0 / bpm / subdivision
    per_bar = beats_per_bar * subdivision
    total = bars * per_bar
    clicks = {"bar": _click(1600, 0.9, sample_rate), "beat": _click(1000, 0.7, sample_rate), "sub": _click(800, 0.4, sample_rate)}
    out = np.zeros(int(total * step * sample_rate) + len(clicks["bar"]), dtype=np.float32)
    for i in range(total):
        kind = "bar" if i % per_bar == 0 else ("beat" if i % subdivision == 0 else "sub")
        start = round(i * step * sample_rate)
        out[start : start + len(clicks[kind])] += clicks[kind]
    written = write_wav(path, out, sample_rate)
    return {"path": written, "bpm": bpm, "bars": bars, "beats_per_bar": beats_per_bar,
            "clicks": total, "duration_seconds": round(len(out) / sample_rate, 2)}
