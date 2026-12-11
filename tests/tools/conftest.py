"""Shared helpers: synthetic audio so the tests need no recordings."""
import numpy as np
import pytest

from groovesheet_tools.audio_io import write_wav

RATE = 44100


def tone(freq, seconds, harmonics=(1.0, 0.5)):
    t = np.arange(int(seconds * RATE)) / RATE
    wave = sum(a * np.sin(2 * np.pi * freq * (i + 1) * t) for i, a in enumerate(harmonics))
    return (0.2 * wave).astype(np.float32)


@pytest.fixture
def write_tone(tmp_path):
    def make(name, parts):
        path = tmp_path / name
        write_wav(str(path), np.concatenate(parts), RATE)
        return str(path)

    return make
