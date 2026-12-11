---
name: groovesheet-score-review
description: Check a score before handing it over. Use when someone asks whether a transcription or an edited score is right, wants to know what an edit changed, wants a MusicXML file checked for engraving problems, or wants a few seconds of a recording checked against the written notes (a chord, a bass note, an onset).
---

# Check a score

Three local scripts, all read-only. They never change their inputs. Run them wherever the assistant can run code (Claude Code, Codex, Gemini CLI, Cursor, Cline, Claude with code execution).

| They ask | Run |
| --- | --- |
| "What did that edit change?" / "Did transposing break anything?" | `scripts/compare_scores.py BEFORE AFTER` |
| "Is this MusicXML clean?" / before a file goes to a print or notation app | `scripts/audit_musicxml.py FILE` |
| "Is that chord in bar 12 right?" / "what is the bass playing at 0:42?" | `scripts/probe_passage.py AUDIO --start S --end E --out DIR` |

Needs: Python 3.9+; `music21` for compare_scores; `numpy` and `librosa` for probe_passage (`matplotlib` for its pictures, optional). audit_musicxml uses only the standard library.

## compare_scores.py

Compares two versions bar by bar, part by part: notes added and removed (as `beat:pitch`), key and time signature changes, bars added or removed, and bars in the new version whose notes do not fill the time signature. Reads MusicXML, MXL, MIDI and ABC.

Use it after every `score_tools.py` edit or hosted `edit_score` result you downloaded:
- A transpose should change every bar's pitches and the key, and nothing else.
- A simplify should only remove notes, never add bars.
- A correction to one bar should show one changed bar.

`--part 2` limits it to one part. `--limit 30` lists more. `bad_bar_lengths_after` is the list to fix first: an overfull or underfull bar plays wrong in every app. A pickup bar at the start is underfull on purpose.

## audit_musicxml.py

Checks an uncompressed MusicXML file (unzip an `.mxl` first) for problems notation apps choke on.
- Exit 1 (unsafe): duplicate note IDs, notes without a valid duration, chord notes with no base note, directions inside a chord.
- Warnings: cross-staff beams without stems, mid-bar clefs that break a beam, hidden pitched notes, runs of 16ths or shorter with no beam.

`--before ORIGINAL` also says which note IDs were kept, added or removed and which changed pitch, position, length, staff or voice. That works on files that carry note IDs, such as GrooveSheet's own exports.

## probe_passage.py

Listens to at most 15 seconds of a recording: onsets, the notes struck at each onset, the pitch classes, and with `--melody` one melody line. It writes `probe.json` and pictures to `--out`. Use it to settle one doubt (a chord, a bass note, whether a note is there at all), never to transcribe a song: send whole songs to the hosted transcription (skill `groovesheet-transcribe`).

Read the results as leads, not proof. Overtones show up as extra notes, and a loud note can hide a quiet one. For a clearer answer, run it on the isolated stem (skill `groovesheet-stems-and-midi`) instead of the full mix.

## How to report

Say what you checked and what you found, in plain words: "Bars 1 to 32 moved up a whole step, nothing else changed", "Bar 14 has five beats in 4/4". Never say a score is correct because the scripts found nothing. They check the file, not the music: listen to it or compare it with the recording too.
