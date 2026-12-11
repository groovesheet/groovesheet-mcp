# AGENTS.md

This repository packages GrooveSheet, the AI sheet music assistant, for AI apps and coding agents, and holds the free local music tools.

- MCP server (OAuth 2.1, full assistant): `https://api.groovesheet.net/mcp`
- MCP server (no sign-in, library only): `https://api.groovesheet.net/mcp/public`
- Local MCP server (no account, no network): `groovesheet-tools`, see "Free local tools" below
- Skills: `skills/*/SKILL.md`. Load the one that matches the request.
- Score editing runs locally: `skills/groovesheet-score-editor/scripts/score_tools.py` (needs the music21 Python library).
- Score checks run locally: `skills/groovesheet-score-review/scripts/` (`compare_scores.py` with music21, `audit_musicxml.py` with the standard library, `probe_passage.py` with librosa). All read-only; tests in `tests/test_score_review.py`.

Ground rules for any agent using GrooveSheet:

1. Only parts marked `sheet_music` have a score. Never call a `midi_only` part sheet music.
2. You never spend a user's minutes or buy anything. A full transcription starts only when the user starts it on groovesheet.net.
3. Always give the song page link.
4. AI transcription can contain errors. Ask the user to listen and check.
5. `detect_bpm`, `detect_key` and `detect_pitch` are estimates. Say so.

## Free local tools

17 tools in `src/groovesheet_tools/tools/`, one module per tool, each a typed function whose docstring is its MCP description. No tool calls the network.

### Install

- As a local MCP server, from this repo: `uvx --from git+https://github.com/groovesheet/groovesheet-plugins@release groovesheet-tools` (stdio).
- Claude Code: `claude mcp add groovesheet-tools -- uvx --from git+https://github.com/groovesheet/groovesheet-plugins@release groovesheet-tools`
- Cursor or Claude Desktop: put this in `.cursor/mcp.json` or the Claude Desktop config:

  ```json
  {"mcpServers": {"groovesheet-tools": {"command": "uvx", "args": ["--from", "git+https://github.com/groovesheet/groovesheet-plugins@release", "groovesheet-tools"]}}}
  ```

- Without uv, from a checkout: install the package with `python -m pip install -e .` (Python 3.10+; dependencies are `mcp`, `numpy`, `mido`).

### Run

- MCP: `groovesheet-tools` (no arguments) serves over stdio.
- Command line: `groovesheet-tools list`, then `groovesheet-tools run <tool> '<json args>'`, for example `groovesheet-tools run chord_shapes '{"chord": "Am7"}'`. Each run prints one JSON object with `ok`.
- Without installing: `python skills/groovesheet-free-tools/scripts/run_tool.py run <tool> '<json args>'`.
- Python: `from groovesheet_tools.tools.scale_notes import scale_notes`.

### Test

`bash scripts/ci.sh` creates a virtual environment, installs the package with `pytest` and `music21`, and runs every test. On Edward's laptop run it through michael: `kelin-build groovesheet/groovesheet-plugins <branch> --install none -- bash scripts/ci.sh`. The audio tests build their own WAV files, so no recordings are needed.

### Rebuild

The package is plain Python. To recreate a tool, read its module and its test:

| Tool | Module | How it works |
| --- | --- | --- |
| `tune_frequency`, `note_frequency` | `tools/tune_frequency.py`, `tools/note_frequency.py` | Equal temperament: `midi = 69 + 12 * log2(f / a4)` |
| `instrument_tuning` | `tools/instrument_tuning.py` | A table of open strings |
| `detect_pitch` | `tools/detect_pitch.py` | Autocorrelation of one window, first peak within 90% of the highest, parabolic refinement |
| `scale_notes`, `chord_notes` | `tools/scale_notes.py`, `tools/chord_notes.py`, `spelling.py`, `chord_symbols.py` | Interval tables plus letter spelling so Eb is not D# |
| `interval_between` | `tools/interval_between.py` | Semitone distance named from a 12-entry table |
| `find_chord` | `tools/find_chord.py` | Exact match of the note set against every chord quality at every root |
| `analyze_progression` | `tools/analyze_progression.py` | Root distance from the tonic to a Roman numeral, case from the chord quality |
| `transpose_chords` | `tools/transpose_chords.py` | A line is a chord line when every word parses as a chord; inline `[C]` is also moved |
| `chord_shapes` | `tools/chord_shapes.py` | Searches fret combinations in a 4-fret window and ranks by open strings and low frets |
| `bpm_to_ms`, `tap_tempo` | `tools/bpm_to_ms.py`, `tools/tap_tempo.py` | `60000 / bpm`, and the median gap between taps |
| `detect_bpm` | `tools/detect_bpm.py` | Log spectral flux, autocorrelation of the onset envelope, a prior around 120 BPM |
| `detect_key` | `tools/detect_key.py` | Pitch class energy from an FFT matched to the Krumhansl and Kessler key profiles |
| `make_click_track` | `tools/make_click_track.py` | Decaying sine clicks placed at exact sample positions |
| `midi_info` | `tools/midi_info.py` | Reads tracks with `mido` |

To add a tool: write `src/groovesheet_tools/tools/<name>.py` with one typed function and a docstring whose first line says what it does, add it to `registry.py`, add a test in `tests/tools/`, add a row to the README table and to `skills/groovesheet-free-tools/SKILL.md`. `tests/tools/test_midi_and_server.py` fails if a tool is undocumented or missing from the server.

### Rules for this code

- No network calls and no GrooveSheet backend, model or transcription code. The tools are written from music theory and published algorithms, see `THIRD_PARTY_NOTICES.md`.
- Code under GPL, AGPL or LGPL, or with no licence, is never copied in. MIT, Apache, BSD and ISC code may be adapted with its notice.
- No long dash characters anywhere. Tests build them with `chr(0x2014)` and `chr(0x2013)`.

## Release

Bump the version in `pyproject.toml`, `src/groovesheet_tools/__init__.py`, `plugin.json`, `.claude-plugin/plugin.json` and `gemini-extension.json` together (`tests/test_manifests.py` checks they match), merge to `main`, tag `vX.Y.Z`, create the GitHub release, then move the `release` branch to the tag.
