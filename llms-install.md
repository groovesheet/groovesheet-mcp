# GrooveSheet MCP: install for Cline and other agents

GrooveSheet is a remote MCP server. There is nothing to clone, build or install, and no API key.

Add this to the Cline MCP settings (`cline_mcp_settings.json`):

```json
{
  "mcpServers": {
    "groovesheet": {
      "url": "https://api.groovesheet.net/mcp/public",
      "type": "streamableHttp"
    }
  }
}
```

Tools: `search_songs`, `get_song`, `get_download_links` (read-only), and the score editor: `edit_score`, `check_grade`, `get_jianpu`, `create_practice_link` (each returns groovesheet.net links).

Optional account endpoint with OAuth 2.1 (dynamic client registration): `https://api.groovesheet.net/mcp`.
It adds `get_account`, `create_upload_link`, `get_upload_status`, `list_my_jobs` and `get_job`.

Check it works: ask "Find drum sheet music for Dynamite by BTS."
