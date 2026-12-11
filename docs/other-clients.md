# GrooveSheet in Cline, Windsurf, Zed and other MCP apps

GrooveSheet is a remote MCP server over Streamable HTTP with OAuth 2.1.

| Setting | Value |
| --- | --- |
| Name | groovesheet |
| URL | `https://api.groovesheet.net/mcp` |
| Transport | Streamable HTTP |
| Auth | OAuth 2.1 (dynamic client registration) |
| No sign-in URL | `https://api.groovesheet.net/mcp/public` |

Cline: MCP Servers > Remote Servers, enter the name and URL.

VS Code: add `{"servers":{"groovesheet":{"type":"http","url":"https://api.groovesheet.net/mcp"}}}` to `.vscode/mcp.json`.

OAuth metadata: `https://api.groovesheet.net/.well-known/oauth-protected-resource`.
