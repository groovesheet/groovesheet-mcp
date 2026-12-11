# GrooveSheet in Codex

```
codex mcp add groovesheet --url https://api.groovesheet.net/mcp
codex mcp login groovesheet
```

Or add it to `~/.codex/config.toml`:

```toml
[mcp_servers.groovesheet]
url = "https://api.groovesheet.net/mcp"
```

For score editing, copy `skills/` from this repo into `~/.codex/skills/`. The score tools need the music21 Python library.

To skip sign-in and only search the song library, use `https://api.groovesheet.net/mcp/public`.
