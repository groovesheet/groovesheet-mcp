"""Find the pitch of a single sustained note in a WAV recording."""
from __future__ import annotations

import numpy as np

from ..audio_io import read_wav
from .tune_frequency import tune_frequency

FRAME = 8192
MIN_HZ, MAX_HZ = 50.0, 2000.0


def detect_pitch(path: str, start_seconds: float = 0.0, a4_hz: float = 440.0) -> dict:
    """Find the pitch of one sustained note (voice, string or whistle) in a WAV file, like a tuner.

    path: a PCM WAV file with a single note, no chords.
    start_seconds: where the note starts. One short window after that point is analysed.
    a4_hz: the reference pitch of A4. Default 440.
    This is an estimate and works for one note at a time.
    """
    x, rate = read_wav(path, start_seconds, 1.0)
    frame = x[:FRAME].astype(np.float64)
    if len(frame) < FRAME // 2:
        raise ValueError("Not enough audio after start_seconds.")
    frame = frame - frame.mean()
    n = len(frame)
    spec = np.fft.rfft(frame, 2 * n)
    ac = np.fft.irfft(spec * np.conj(spec))[:n]
    if ac[0] <= 0:
        raise ValueError("The audio is silent.")
    ac = ac / np.arange(n, 0, -1)
    ac = ac / ac[0]
    lo, hi = int(rate / MAX_HZ), min(int(rate / MIN_HZ), n // 2)
    window = ac[lo : hi + 1]
    peak_value = float(window.max())
    inner = (window[1:-1] > window[:-2]) & (window[1:-1] >= window[2:]) & (window[1:-1] >= 0.9 * peak_value)
    candidates = np.nonzero(inner)[0]
    if candidates.size == 0 or peak_value < 0.3:
        raise ValueError("No clear single pitch found. Try a cleaner recording of one note.")
    lag = lo + 1 + int(candidates[0])
    a, b, c = ac[lag - 1], ac[lag], ac[lag + 1]
    denom = a - 2 * b + c
    lag_f = lag + (0.5 * (a - c) / denom if denom != 0 else 0.0)
    result = tune_frequency(round(rate / lag_f, 2), a4_hz)
    result["confidence"] = round(float(b), 2)
    result["estimate"] = True
    return result
