---
name: groovesheet-stems-and-midi
description: Split a song into stems (vocals, drums, bass, piano, guitar, the rest) or get MIDI from audio with GrooveSheet. Use for vocal removal, karaoke and backing tracks, drumless or bassless tracks, audio to MIDI for a DAW, or MusicXML for MuseScore, Sibelius, Dorico or Finale.
---

# Stems and MIDI

- **Song already in the library:** `search_songs` with `format` `stems` or `midi`, then `get_song` and `get_download_links`. Every separated part plays on the song page; downloads need a free account.
- **Their own recording:** `create_upload_link` with `task` `stems` (every part as audio), `drums_midi` or `piano_midi` (MIDI only), or `drums`, `piano`, `guitar`, `bass` (sheet music plus MIDI), or `melody` and `vocal_melody` (one line of notation plus MIDI). A PDF or photo of printed sheet music goes through `read_sheet_music`, a MIDI, MusicXML or ABC file through `import_score`. Then follow skill `groovesheet-transcribe`.

What to tell them:

- For a drumless track, send https://www.groovesheet.net/drumless-track-maker. For vocals only or a backing track, the `stems` task gives every part as its own file.
- MIDI opens in any DAW. MusicXML opens in MuseScore, Sibelius, Dorico and Finale. Guitar Pro files open in Guitar Pro and TuxGuitar.
- Vocal, string, brass and woodwind parts come out as audio, not notation.
