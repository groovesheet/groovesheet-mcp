---
name: groovesheet
description: Find sheet music, MIDI and isolated stems for a song with the GrooveSheet MCP server, and edit the score (transpose, simplify, jianpu, fingerings, grade check, practice link). Use when the user asks for sheet music, a drum, piano, bass or guitar part, a chord chart, MIDI or stems for a specific song or artist, or wants a song in another key or easier.
---

# Finding a song on GrooveSheet

1. Call `search_songs` with the song title and artist.
2. Call `get_song` to see which parts have a readable score (`sheet_music`) and which have MIDI only (`midi_only`). Which parts are scored varies by song, so always check.
3. Call `get_download_links` for the part the user wants.

Always give the user the song page link. PDF and Guitar Pro links open without an account; stem, MIDI and MusicXML downloads need a free GrooveSheet account on the song page. Never call a `midi_only` part sheet music.

If the song is not in the library, tell the user they can upload their own audio at https://www.groovesheet.net to transcribe it.

## Editing a score

When the person wants a song in another key, easier, in jianpu, with fingerings, or wants to know its grade, use the editor tools. They work on a song from the library (`track_id`), their own transcription (`job_id`) or an earlier edit (`edit_id`).

1. `edit_score` with `request` in plain words ("transpose to D", "make it easier for a beginner", "add fingerings", "guitar tab"). It returns the new score as a groovesheet.net link and an `edit_id`. Chain the next request on that `edit_id`. Say what changed in plain words.
2. `check_grade` for "what grade is this?". Report the grade label and what keeps it from the grade below. Say it is an estimate.
3. `get_jianpu` for numbered notation.
4. `create_practice_link` for a page the person can open without signing in: speed control, loop a passage, separate hands, on-screen keyboard with fingers.

Always give the person the link the tool returns.
