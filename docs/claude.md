# GrooveSheet in Claude

1. In Claude open Settings > Connectors and choose Add custom connector.
2. Name: GrooveSheet. Remote MCP server URL: `https://api.groovesheet.net/mcp`.
3. Choose Connect and sign in to GrooveSheet.
4. Ask: "Which parts of Easy On Me by Adele have sheet music?"

For score editing (transpose, simplify, chords, jianpu) in Claude, turn on code execution and upload the skill folder `skills/groovesheet-score-editor` from this repo as a skill.

To skip sign-in and only search the song library, use `https://api.groovesheet.net/mcp/public`.
