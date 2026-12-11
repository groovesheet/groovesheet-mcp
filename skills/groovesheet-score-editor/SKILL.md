---
name: groovesheet-score-editor
description: Edit a score in the chat. Use when someone wants sheet music transposed to another key, made easier for a beginner, given chord symbols, written as numbered notation (jianpu), split into one part, or converted between MusicXML and MIDI. Works on MusicXML, MXL, MIDI or ABC files, including files downloaded from GrooveSheet.
---

# Edit a score

## Hosted tools: a song from GrooveSheet, or the user's transcription

When the score is a GrooveSheet song (`track_id`), one of the user's transcriptions (`job_id`) or an earlier edit (`edit_id`), use the hosted tools instead of downloading a file. They return groovesheet.net links the person can open.

| They ask | Call |
| --- | --- |
| "Put it in D" / "a tone lower" / "easier for a beginner" / "add fingerings" / "guitar tab" | `edit_score` with `request` in plain words. Chain the next request on the returned `edit_id`. |
| "What grade is this?" | `check_grade`. Say it is an estimate and name what keeps it from the grade below. |
| "Write it in jianpu" | `get_jianpu` |
| "Give me a link to practise with" | `create_practice_link`: speed control, loop a passage, separate hands, keyboard with fingers, no sign-in. |

Always give the person the link the tool returns, and say what changed in plain words.

## Local script: a file the person attached

`scripts/score_tools.py` changes a score file and writes a new file next to it. The original is never changed. It needs Python 3.9+ and the music21 library (`pip install music21`). It runs wherever the assistant can run code: Claude Code, Codex, Gemini CLI, Cursor, Cline, or Claude with code execution.

Get the file first: the person attaches it, or downloads MusicXML or MIDI from the GrooveSheet song page (skill `groovesheet-find-sheet-music`).

| They ask | Run |
| --- | --- |
| "What key is this in? How high does it go?" | `python scripts/score_tools.py info song.musicxml` |
| "Put it in Bb" / "a tone lower for my singer" | `transpose song.musicxml --to Bb` or `--semitones -2` |
| "Make it easier for a beginner" | `simplify song.musicxml --level easy` (one note at a time, no grace notes or ornaments) |
| "A little easier" | `simplify song.musicxml --level medium` (chords cut to three notes) |
| "Keep the right hand between C4 and C6" | `simplify song.musicxml --part 1 --range C4-C6` |
| "Add chords" / "What are the chords?" | `chords song.musicxml` (add `--per half` for two chords a bar) |
| "Write it in jianpu / numbered notation" | `jianpu song.musicxml --part 1` |
| "Just the bass part" | `extract song.musicxml --part bass` |
| "Write this tune out" (music typed in the chat) | Write ABC following [references/abc.md](references/abc.md), save it as `tune.abc`, then `convert tune.abc --to musicxml` |
| "Give me MIDI" / "MusicXML for MuseScore" | `convert song.mid --to musicxml` or `convert song.musicxml --to midi` |

Every command prints JSON. Report what changed in plain words, give the path of the new file, and show `chart` or `jianpu` text as it is.

Rules:

- Say what you did, not what you hoped to do. If a command fails, show the error and stop.
- Transposing keeps the mode. If they ask for a minor key and the song is major, say so (the JSON carries a `note`).
- Chords are read from the written notes. Say they should check them by ear.
- Drum parts are skipped by transpose and simplify.
- Open the result in MuseScore (free) or in https://www.groovesheet.net/tools/sheet-music-viewer to see and hear it.
