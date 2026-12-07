"""Command line: `groovesheet-tools` starts the MCP server, `list` and `run` use a tool directly."""
from __future__ import annotations

import inspect
import json
import sys

USAGE = """groovesheet-tools                          start the MCP server (stdio)
groovesheet-tools list                     list the tools
groovesheet-tools run <tool> '<json args>'  run one tool and print JSON, e.g.
  groovesheet-tools run scale_notes '{"root": "D", "scale": "dorian"}'
"""


def describe(fn) -> dict:
    """Name, first line of the docstring and parameters of a tool."""
    params = {name: str(p.annotation) for name, p in inspect.signature(fn).parameters.items()}
    return {"tool": fn.__name__, "does": inspect.getdoc(fn).splitlines()[0], "parameters": params}


def main(argv: list[str] | None = None) -> int:
    """Entry point. Returns the exit code."""
    args = sys.argv[1:] if argv is None else argv
    if not args or args[0] == "serve":
        from .server import main as serve

        serve()
        return 0
    from .registry import BY_NAME, TOOLS

    if args[0] == "list":
        print(json.dumps([describe(fn) for fn in TOOLS], indent=2))
        return 0
    if args[0] == "run" and len(args) >= 2:
        fn = BY_NAME.get(args[1])
        if fn is None:
            print(json.dumps({"ok": False, "error": f"Unknown tool {args[1]!r}. Run `list`."}))
            return 2
        try:
            kwargs = json.loads(args[2]) if len(args) > 2 else {}
            print(json.dumps({"ok": True, **fn(**kwargs)}, indent=2))
            return 0
        except (ValueError, TypeError, json.JSONDecodeError) as exc:
            print(json.dumps({"ok": False, "error": str(exc)}))
            return 1
    print(USAGE)
    return 2
