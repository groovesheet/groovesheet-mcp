# AGENTS.md

This repository packages GrooveSheet, the AI sheet music assistant, for AI apps and coding agents.

- MCP server (OAuth 2.1, full assistant): `https://api.groovesheet.net/mcp`
- MCP server (no sign-in, library only): `https://api.groovesheet.net/mcp/public`
- Skills: `skills/*/SKILL.md`. Load the one that matches the request.
- Score editing runs locally: `skills/groovesheet-score-editor/scripts/score_tools.py` (needs the music21 Python library).
- Tests: `pytest -q` with music21 and pytest installed. CI runs them on every push.

Ground rules for any agent using GrooveSheet:

1. Only parts marked `sheet_music` have a score. Never call a `midi_only` part sheet music.
2. You never spend a user's minutes or buy anything. A full transcription starts only when the user starts it on groovesheet.net.
3. Always give the song page link.
4. AI transcription can contain errors. Ask the user to listen and check.
