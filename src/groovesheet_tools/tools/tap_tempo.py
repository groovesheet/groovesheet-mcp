"""Tempo from tap times."""
from __future__ import annotations

from statistics import median


def tap_tempo(tap_times_seconds: list[float]) -> dict:
    """Work out the tempo from the times of taps, in seconds.

    tap_times_seconds: at least four increasing times, for example [0.0, 0.52, 1.01, 1.50].
    Uses the median gap so one late tap does not move the answer.
    """
    if len(tap_times_seconds) < 4:
        raise ValueError("Give at least four tap times.")
    gaps = [b - a for a, b in zip(tap_times_seconds, tap_times_seconds[1:])]
    if any(g <= 0 for g in gaps):
        raise ValueError("Tap times must increase.")
    mid = median(gaps)
    mean = sum(gaps) / len(gaps)
    spread = max(abs(g - mid) for g in gaps) / mid
    return {
        "bpm": round(60 / mid, 1),
        "bpm_from_mean": round(60 / mean, 1),
        "taps": len(tap_times_seconds),
        "steadiness": "steady" if spread < 0.08 else "uneven",
    }
