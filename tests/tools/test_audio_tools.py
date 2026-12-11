import pytest

from groovesheet_tools.audio_io import read_wav
from groovesheet_tools.tools.detect_bpm import detect_bpm
from groovesheet_tools.tools.detect_key import detect_key
from groovesheet_tools.tools.detect_pitch import detect_pitch
from groovesheet_tools.tools.make_click_track import make_click_track

from conftest import tone


def test_click_track_length_and_clicks(tmp_path):
    out = make_click_track(str(tmp_path / "c.wav"), bpm=120, bars=2, beats_per_bar=4)
    assert out["clicks"] == 8 and out["duration_seconds"] == pytest.approx(4.03, abs=0.02)
    samples, rate = read_wav(out["path"])
    assert rate == 44100 and abs(samples).max() > 0.5


def test_click_track_rejects_bad_input(tmp_path):
    with pytest.raises(ValueError):
        make_click_track(str(tmp_path / "c.mp3"), bpm=120)
    with pytest.raises(ValueError):
        make_click_track(str(tmp_path / "c.wav"), bpm=5)


@pytest.mark.parametrize("bpm", [90, 120, 140])
def test_detect_bpm_finds_click_track_tempo(tmp_path, bpm):
    path = make_click_track(str(tmp_path / f"{bpm}.wav"), bpm=bpm, bars=16)["path"]
    out = detect_bpm(path)
    assert out["estimate"] is True
    assert out["bpm"] == pytest.approx(bpm, abs=1.5)


def test_detect_bpm_rejects_missing_and_non_wav(tmp_path):
    with pytest.raises(ValueError):
        detect_bpm(str(tmp_path / "nope.wav"))
    fake = tmp_path / "x.wav"
    fake.write_bytes(b"not audio")
    with pytest.raises(ValueError):
        detect_bpm(str(fake))


def test_detect_key_c_major(write_tone):
    parts = []
    for freqs in ((261.63, 329.63, 392.0), (349.23, 440.0, 523.25), (392.0, 493.88, 587.33), (261.63, 329.63, 392.0)):
        chord = sum(tone(f, 2.0, (1.0, 0.4)) for f in freqs)
        parts.append(chord)
    out = detect_key(write_tone("c.wav", parts))
    assert out["key"] == "C major" and out["estimate"] is True


def test_detect_key_a_minor(write_tone):
    parts = []
    for freqs in ((220.0, 261.63, 329.63), (293.66, 349.23, 440.0), (329.63, 415.3, 493.88), (220.0, 261.63, 329.63)):
        parts.append(sum(tone(f, 2.0, (1.0, 0.4)) for f in freqs))
    assert detect_key(write_tone("a.wav", parts))["key"] == "A minor"


def test_detect_pitch_a440_and_slightly_flat(write_tone):
    out = detect_pitch(write_tone("a.wav", [tone(440.0, 1.0, (1.0, 0.5, 0.3))]))
    assert out["note"] == "A4" and abs(out["cents"]) < 3
    flat = detect_pitch(write_tone("f.wav", [tone(430.0, 1.0)]))
    assert flat["note"] == "A4" and flat["status"] == "flat"
    low = detect_pitch(write_tone("e.wav", [tone(82.41, 1.0, (1.0, 0.6, 0.3))]))
    assert low["note"] == "E2"
