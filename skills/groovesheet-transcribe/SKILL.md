---
name: groovesheet-transcribe
description: Turn a recording into sheet music with GrooveSheet. Use when someone wants an MP3, a voice memo, a video or a YouTube, Spotify, TikTok or bilibili link written out as drum, piano, guitar (with TAB) or bass sheet music, a chord chart, isolated stems or MIDI.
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

2. Call `create_upload_link` with that `task` and give them the `url`. They upload the file or paste the link there.
3. Tell them what happens next: GrooveSheet makes a free preview of part of the song first. The full song uses minutes from their plan and only they can start it, on groovesheet.net. You never spend minutes or buy anything.
4. Call `get_upload_status` with the `code` when they say they have uploaded. Repeat until it is `preview_ready` or `completed`, then give them the result link.
5. For earlier work use `list_my_jobs` and `get_job`. For their plan and minutes left use `get_account`.

Before they rely on the result, say once that AI transcription can contain wrong notes or rhythms and that they should listen and check it.

If the song is famous, try skill `groovesheet-find-sheet-music` first: it may already be in the library, ready to read for free.
