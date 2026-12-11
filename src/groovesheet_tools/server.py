"""Local MCP server over stdio. No account and no network calls."""
from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from .registry import TOOLS


def build_server() -> FastMCP:
    """Create the server with every tool registered."""
    server = FastMCP("groovesheet-tools")
    for fn in TOOLS:
        server.tool()(fn)
    return server


def main() -> None:
    """Run over stdio."""
    build_server().run()
