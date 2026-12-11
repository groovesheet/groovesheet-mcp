"""The list of tools, in one place. The MCP server and the command line both read it."""
from __future__ import annotations

from .tools.analyze_progression import analyze_progression
from .tools.bpm_to_ms import bpm_to_ms
from .tools.chord_notes import chord_notes
from .tools.chord_shapes import chord_shapes
from .tools.detect_bpm import detect_bpm
from .tools.detect_key import detect_key
from .tools.detect_pitch import detect_pitch
from .tools.find_chord import find_chord
from .tools.instrument_tuning import instrument_tuning
from .tools.interval_between import interval_between
from .tools.make_click_track import make_click_track
from .tools.midi_info import midi_info
from .tools.note_frequency import note_frequency
from .tools.scale_notes import scale_notes
from .tools.tap_tempo import tap_tempo
from .tools.transpose_chords import transpose_chords
from .tools.tune_frequency import tune_frequency

TOOLS = [
    tune_frequency, note_frequency, instrument_tuning, detect_pitch,
    scale_notes, chord_notes, interval_between, find_chord, analyze_progression, transpose_chords,
    chord_shapes, bpm_to_ms, tap_tempo, detect_bpm, detect_key, make_click_track, midi_info,
]
BY_NAME = {fn.__name__: fn for fn in TOOLS}
