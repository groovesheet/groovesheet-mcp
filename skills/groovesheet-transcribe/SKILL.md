---
name: groovesheet-transcribe
description: Turn a recording, a PDF or photo of printed sheet music, or a score file into sheet music, MIDI and playback with GrooveSheet. Use when someone wants an MP3, a voice memo, a video or a YouTube, Spotify, TikTok or bilibili link written out as drum, piano, guitar (with TAB) or bass sheet music, the melody of a voice memo, violin or flute, the sung melody of a song, a chord chart, isolated stems or MIDI; or wants a PDF or photo of sheet music read into MusicXML and MIDI; or a MIDI, MusicXML or ABC file turned into a score page.
---

# Transcribe a recording

AI apps cannot pass audio files to tools, so the upload happens on groovesheet.net. This needs the signed-in GrooveSheet server (`https://api.groovesheet.net/mcp`).

1. Pick the `task` from what the person wants:

   | They want | `task` |
   | --- | --- |
   | Drum sheet music | `drums` |
   | Piano sheet music | `piano` |
   | Guitar sheet music with TAB | `guitar` |
   | Bass sheet music | `bass` |
   | The chords of the song | `chords` |
   | Every part as separate audio | `stems` |
   | Drum MIDI only | `drums_midi` |
   | Piano MIDI only | `piano_midi` |
   | The melody of a solo recording (voice memo, violin, flute, one note at a time) | `melody` |
   | The sung melody of a full song | `vocal_melody` |
   | A PDF or photo of printed sheet music read into a score, MIDI and playback | `read_sheet_music` |
   | A MIDI, MusicXML, MXL or ABC file turned into a score page | `import_score` |

2. Call `create_upload_link` with that `task` and give them the `url`. They upload the file or paste the link there.
3. Tell them what happens next: GrooveSheet makes a free preview first (part of the song, or page 1 of printed sheet music). The full song uses minutes from their plan and only they can start it, on groovesheet.net. You never spend minutes or buy anything. Sheet music costs 1 minute per page for the full file. A score file import is free for signed-in users, up to 20 a day.
4. Call `get_upload_status` with the `code` when they say they have uploaded. Repeat until it is `preview_ready` or `completed`, then give them the result link.
5. For earlier work use `list_my_jobs` and `get_job`. For their plan and minutes left use `get_account`.

Before they rely on the result, say once that AI transcription and AI sheet music reading can contain wrong notes or rhythms and that they should listen and check it. For printed sheet music, a clean PDF or a flat, well lit photo reads best.

Every result is MusicXML, so it opens in MuseScore, Sibelius, Dorico and Finale, and in skill `groovesheet-score-editor`.

If the song is famous, try skill `groovesheet-find-sheet-music` first: it may already be in the library, ready to read for free.
