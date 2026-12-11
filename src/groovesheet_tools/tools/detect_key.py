"""Estimate the musical key of a WAV recording."""
from __future__ import annotations

import numpy as np

from ..audio_io import read_wav

# Krumhansl and Kessler key profiles (published perception data), tonic first.
MAJOR = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
MINOR = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
MAJOR_NAMES = ("C", "Db", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B")
MINOR_NAMES = ("C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B")
N_FFT = 8192
MIN_HZ, MAX_HZ = 100.0, 5000.0


def chroma(x: np.ndarray, rate: int) -> np.ndarray:
    """Total energy per pitch class (C=0 to B=11), each frame scaled so loud parts do not dominate."""
    freqs = np.fft.rfftfreq(N_FFT, 1 / rate)
    keep = (freqs >= MIN_HZ) & (freqs <= MAX_HZ)
    classes = (np.round(12 * np.log2(freqs[keep] / 440.0)).astype(int) + 9) % 12
    window = np.hanning(N_FFT)
    floor = 0.05 * float(np.sqrt(np.mean(x**2)))
    total = np.zeros(12)
    for start in range(0, len(x) - N_FFT, N_FFT // 2):
        frame = x[start : start + N_FFT]
        if np.sqrt(np.mean(frame**2)) < floor:
            continue
        mag = np.abs(np.fft.rfft(frame * window))[keep]
        total += np.bincount(classes, weights=mag / (mag.max() + 1e-9), minlength=12)
    return total


def detect_key(path: str, start_seconds: float = 0.0, max_seconds: float = 60.0) -> dict:
    """Estimate the key of a WAV file. This is an estimate: check it against the score or by ear.

    path: a PCM WAV file. Other formats need converting to WAV first.
    start_seconds: where to start listening. Default 0.
    max_seconds: how much audio to use. Default 60.
    Returns the best key and the next two, with a match score from -1 to 1. A relative major or
    minor (C major and A minor) is the usual confusion.
    """
    x, rate = read_wav(path, start_seconds, max_seconds)
    pcs = chroma(x, rate)
    if pcs.sum() == 0:
        raise ValueError("No pitched sound found in the audio.")
    scored = []
    for tonic in range(12):
        for mode, profile, names in (("major", MAJOR, MAJOR_NAMES), ("minor", MINOR, MINOR_NAMES)):
            score = float(np.corrcoef(pcs, np.roll(profile, tonic))[0, 1])
            scored.append((score, f"{names[tonic]} {mode}"))
    scored.sort(reverse=True)
    return {"key": scored[0][1], "score": round(scored[0][0], 2),
            "runners_up": [{"key": k, "score": round(s, 2)} for s, k in scored[1:3]],
            "estimate": True, "analysed_seconds": round(len(x) / rate, 1)}
