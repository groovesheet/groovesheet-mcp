---
name: groovesheet-free-tools
description: Free local music tools that need no account and no internet. Use for tuning a note or an instrument, scales, chord notes, naming a chord from notes, Roman numeral analysis, transposing a chord chart, guitar or ukulele chord shapes as tab, BPM and ms conversion, tap tempo, estimating the BPM, key or pitch of a WAV file, click tracks, and reading a MIDI file.
---

# Free local music tools

Everything runs on this machine. Nothing is uploaded and no GrooveSheet account is needed. The same tools are also available as a local MCP server (`uvx groovesheet-tools`), see the README.

Run a tool from this folder with Python 3.10+ and the two small libraries numpy and mido (listed in `pyproject.toml`):

```
python scripts/run_tool.py list
python scripts/run_tool.py run <tool> '<json arguments>'
```

Every run prints one JSON object with `"ok": true` or `"ok": false` and an `error`.

| They ask | Run |
| --- | --- |
| "Is 436 Hz sharp or flat for A?" | `run tune_frequency '{"frequency_hz": 436}'` |
| "How do I tune a ukulele?" | `run instrument_tuning '{"instrument": "ukulele"}'` |
| "What note is this recording?" (one note, WAV) | `run detect_pitch '{"path": "note.wav"}'` |
| "Notes of D dorian" | `run scale_notes '{"root": "D", "scale": "dorian"}'` |
| "What notes are in Bbmaj7?" | `run chord_notes '{"chord": "Bbmaj7"}'` |
| "What chord is E G C?" | `run find_chord '{"notes": ["E", "G", "C"]}'` |
| "What interval is C to G?" | `run interval_between '{"note_a": "C4", "note_b": "G4"}'` |
| "Roman numerals for C Am F G7 in C" | `run analyze_progression '{"chords": ["C","Am","F","G7"], "key": "C"}'` |
| "Move this chord chart to Eb" | `run transpose_chords '{"chart": "...", "from_key": "C", "to_key": "Eb"}'` |
| "How do I play F#m on guitar?" | `run chord_shapes '{"chord": "F#m"}'` |
| "Delay time for 96 BPM" | `run bpm_to_ms '{"bpm": 96}'` |
| "What tempo am I tapping?" | `run tap_tempo '{"tap_times_seconds": [0, 0.5, 1.0, 1.5]}'` |
| "What BPM is this song?" (WAV) | `run detect_bpm '{"path": "song.wav"}'` |
| "What key is this song in?" (WAV) | `run detect_key '{"path": "song.wav"}'` |
| "Make a 100 BPM click track" | `run make_click_track '{"path": "click.wav", "bpm": 100, "bars": 8}'` |
| "What is in this MIDI file?" | `run midi_info '{"path": "song.mid"}'` |

Rules:

- `detect_bpm`, `detect_key` and `detect_pitch` give estimates. Say so, give the alternatives the result lists (half or double tempo, the relative major or minor), and suggest checking by ear.
- The detectors read PCM WAV only. For MP3 or other formats, convert to WAV first (for example with ffmpeg).
- `chord_shapes` finds fingerings by search. They are playable, not a licensed chord book.
- For a score file (transpose, simplify, jianpu), use the skill `groovesheet-score-editor`.
