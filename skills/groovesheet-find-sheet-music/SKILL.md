---
name: groovesheet-find-sheet-music
description: Find sheet music, guitar TAB, a chord chart, MIDI or stems for a song in GrooveSheet's library. Use when someone asks for the drum, piano, guitar or bass part of a named song or artist, asks which parts of a song have sheet music, or wants the PDF or Guitar Pro file.
---

# Find sheet music for a song

GrooveSheet holds a library of songs already transcribed by AI into sheet music, MIDI and isolated stems.

1. Call `search_songs` with the title and artist. Add `instrument` (drums, piano, guitar, bass) or `format` (`sheet`, `midi`, `stems`) when the person named one.
2. Call `get_song` on the best match. Each part is labelled `sheet_music`, `midi_only` or `audio_only`. Which parts are scored differs from song to song, so always check.
3. Call `get_download_links` for the part they want.

Reply with:

- the song page link (always), where every separated part plays in the browser;
- the sheet music page for each scored part;
- one line saying that reading and playing are free and that downloads (PDF, Guitar Pro, MusicXML, MIDI, stems) need a free GrooveSheet account on the song page.

Rules:

- Never call a `midi_only` part sheet music. Say it has a MIDI transcription and no score.
- Vocals, strings, brass and woodwind are separated as audio stems. Do not promise notation for them.
- If the song is not in the library, offer to transcribe it (skill `groovesheet-transcribe`).
- If the person wants the score in another key, easier, or with chords, finish here first, then use skill `groovesheet-score-editor`.

If they then want it in another key, easier, in jianpu, with fingerings, or want its grade, use `edit_score`, `check_grade` or `get_jianpu` on the same song (skill `groovesheet-score-editor`).
