# GrooveSheet for Gemini CLI

GrooveSheet is an AI sheet music assistant. This extension connects the GrooveSheet MCP server and its skills.

- Find sheet music for a song: `search_songs`, then `get_song`, then `get_download_links`. Always give the song page link.
- Transcribe a recording: `create_upload_link` with a `task` (drums, piano, guitar, bass, chords, stems, drums_midi, piano_midi), then `get_upload_status`.
- Edit a score (transpose, simplify, chords, jianpu, extract, convert): `skills/groovesheet-score-editor/scripts/score_tools.py`, which needs the music21 Python library.

Rules:

1. Only parts marked `sheet_music` have a score. Never call a `midi_only` part sheet music.
2. You never spend a user's minutes or buy anything. A full transcription starts only when the user starts it on groovesheet.net.
3. AI transcription can contain errors. Ask the user to listen and check.
