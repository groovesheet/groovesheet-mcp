"""Read and write PCM WAV files with the standard library."""
from __future__ import annotations

import wave
from pathlib import Path

import numpy as np


def read_wav(path: str, start_seconds: float = 0.0, max_seconds: float = 60.0) -> tuple[np.ndarray, int]:
    """Read a PCM WAV file as mono float32 in the range -1 to 1.

    Returns (samples, sample_rate). Only `max_seconds` from `start_seconds` are read.
    """
    p = Path(path).expanduser()
    if not p.exists():
        raise ValueError(f"File not found: {path}")
    try:
        with wave.open(str(p), "rb") as w:
            rate, channels, width = w.getframerate(), w.getnchannels(), w.getsampwidth()
            w.setpos(min(int(start_seconds * rate), w.getnframes()))
            raw = w.readframes(int(max_seconds * rate))
    except (wave.Error, EOFError) as exc:
        raise ValueError(f"{path} is not a PCM WAV file ({exc}). Convert it to WAV first, for example with ffmpeg.") from exc
    if width == 3:
        b = np.frombuffer(raw, dtype=np.uint8).reshape(-1, 3)
        ints = (b[:, 0].astype(np.int32) | (b[:, 1].astype(np.int32) << 8) | (b[:, 2].astype(np.int32) << 16))
        data = np.where(ints & 0x800000, ints - 0x1000000, ints) / 8388608.0
    elif width in (1, 2, 4):
        dtype = {1: np.uint8, 2: "<i2", 4: "<i4"}[width]
        data = np.frombuffer(raw, dtype=dtype).astype(np.float64)
        data = (data - 128) / 128 if width == 1 else data / float(2 ** (8 * width - 1))
    else:
        raise ValueError(f"Unsupported sample width: {width} bytes.")
    frames = len(data) // channels
    mono = data[: frames * channels].reshape(frames, channels).mean(axis=1)
    if mono.size < rate // 2:
        raise ValueError("The audio is too short to analyse (under half a second).")
    return mono.astype(np.float32), rate


def write_wav(path: str, samples: np.ndarray, sample_rate: int) -> str:
    """Write mono float samples (-1 to 1) as a 16-bit WAV file and return the path."""
    p = Path(path).expanduser()
    p.parent.mkdir(parents=True, exist_ok=True)
    pcm = (np.clip(samples, -1, 1) * 32767).astype("<i2")
    with wave.open(str(p), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sample_rate)
        w.writeframes(pcm.tobytes())
    return str(p)
