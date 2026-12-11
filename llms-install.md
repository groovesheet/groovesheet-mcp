# Installing GrooveSheet (for AI agents)

GrooveSheet is a hosted MCP server. There is nothing to build or run locally for the hosted tools.

1. Add this server to the client's MCP settings:

   ```json
   {
     "mcpServers": {
       "groovesheet": {
         "type": "streamable-http",
         "url": "https://api.groovesheet.net/mcp"
       }
     }
   }
   ```

   The client opens a browser to sign in to GrooveSheet (OAuth 2.1, free account). To skip sign-in and only search the song library, use `https://api.groovesheet.net/mcp/public` instead.

2. Optional, free local tools (no account, no network): add this second server. It needs uv.

   ```json
   {
     "mcpServers": {
       "groovesheet-tools": {
         "command": "uvx",
         "args": ["--from", "git+https://github.com/groovesheet/groovesheet-plugins@release", "groovesheet-tools"]
       }
     }
   }
   ```

3. Optional, for score editing: install the music21 Python library, then copy `skills/` from this repository into the client's skills folder.

4. Check it works by asking: "Find drum sheet music for Dynamite by BTS."

No API key is needed. Support: support@groovesheet.net
