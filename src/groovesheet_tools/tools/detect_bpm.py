"""Estimate the tempo of a WAV recording."""
from __future__ import annotations

import numpy as np

from ..audio_io import read_wav

N_FFT = 1024
MIN_BPM, MAX_BPM = 40.0, 240.0


def onset_envelope(x: np.ndarray, hop: int) -> np.ndarray:
    """How much new sound starts in each frame (log spectral flux, local mean removed)."""
    window = np.hanning(N_FFT).astype(np.float32)
    n_frames = 1 + (len(x) - N_FFT) // hop
    if n_frames < 20:
        raise ValueError("The audio is too short to estimate a tempo (need a few seconds).")
    mags = np.empty((n_frames, N_FFT // 2 + 1), dtype=np.float32)
    for start in range(0, n_frames, 2000):
        stop = min(start + 2000, n_frames)
        idx = np.arange(N_FFT)[None, :] + hop * np.arange(start, stop)[:, None]
        mags[start:stop] = np.abs(np.fft.rfft(x[idx] * window, axis=1))
    logmag = np.log1p(100 * mags)
    flux = np.maximum(np.diff(logmag, axis=0), 0).sum(axis=1)
    smooth = np.convolve(flux, np.ones(100) / 100, mode="same")
    return np.maximum(flux - smooth, 0)


def detect_bpm(path: str, start_seconds: float = 0.0, max_seconds: float = 60.0) -> dict:
    """Estimate the tempo of a WAV file. This is an estimate: check it by tapping along.

    path: a PCM WAV file. Other formats need converting to WAV first.
    start_seconds: where to start listening. Default 0.
    max_seconds: how much audio to use. Default 60.
    Works best on music with a clear beat. Half or double the true tempo is a common mistake,
    so the result lists those as alternatives.
    """
    x, rate = read_wav(path, start_seconds, max_seconds)
    hop = max(1, rate // 200)
    env = onset_envelope(x, hop)
    fps = rate / hop
    env = env - env.mean()
    n = len(env)
    spectrum = np.fft.rfft(env, 2 * n)
    ac = np.fft.irfft(spectrum * np.conj(spectrum))[:n]
    ac = ac / np.arange(n, 0, -1)
    lo, hi = int(fps * 60 / MAX_BPM), min(int(fps * 60 / MIN_BPM), n - 2)
    lags = np.arange(lo, hi + 1)
    bpms = 60 * fps / lags
    prior = np.exp(-0.5 * (np.log2(bpms / 120) / 0.9) ** 2)
    best = int(lags[np.argmax(ac[lo : hi + 1] * prior)])
    a, b, c = ac[best - 1], ac[best], ac[best + 1]
    denom = a - 2 * b + c
    lag = best + (0.5 * (a - c) / denom if denom != 0 else 0.0)
    bpm = 60 * fps / lag
    confidence = float(np.clip(b / ac[0], 0, 1)) if ac[0] > 0 else 0.0
    alternatives = [round(v, 1) for v in (bpm / 2, bpm * 2) if MIN_BPM <= v <= MAX_BPM]
    return {"bpm": round(bpm, 1), "alternatives": alternatives, "confidence": round(confidence, 2),
            "estimate": True, "analysed_seconds": round(len(x) / rate, 1)}
