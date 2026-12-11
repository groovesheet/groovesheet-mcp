"""The plugin manifests agree with each other and every referenced file exists."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ACCOUNT_URL = "https://api.groovesheet.net/mcp"
LONG_DASHES = (chr(0x2014), chr(0x2013))


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def test_versions_match():
    versions = {
        "plugin.json": load("plugin.json")["version"],
        ".claude-plugin/plugin.json": load(".claude-plugin/plugin.json")["version"],
        "gemini-extension.json": load("gemini-extension.json")["version"],
        ".cursor-plugin/plugin.json": load(".cursor-plugin/plugin.json")["version"],
        "package.json": load("package.json")["version"],
    }
    assert len(set(versions.values())) == 1, versions


def test_server_urls_match():
    assert load(".mcp.json")["mcpServers"]["groovesheet"]["url"] == ACCOUNT_URL
    assert load("mcp.json")["mcpServers"]["groovesheet"]["url"] == ACCOUNT_URL
    assert load("gemini-extension.json")["mcpServers"]["groovesheet"]["httpUrl"] == ACCOUNT_URL


def test_marketplace_points_at_plugin():
    market = load(".claude-plugin/marketplace.json")
    names = [p["name"] for p in market["plugins"]]
    assert names == [load(".claude-plugin/plugin.json")["name"]]


def test_openai_assets_exist():
    ui = load("plugin.json")["extensions"]["com.openai"]["interface"]
    for field in ("composerIcon", "composerIconDark", "logo", "logoDark"):
        assert (ROOT / ui[field]).exists(), ui[field]
    for shot in ui.get("screenshots", []):
        assert (ROOT / shot).exists(), shot


def test_every_skill_has_frontmatter():
    skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
    assert skills
    for path in skills:
        text = path.read_text(encoding="utf-8")
        m = re.match(r"^---\nname: (.+)\ndescription: (.+)\n---\n", text)
        assert m, f"{path} has no frontmatter"
        assert m.group(1) == path.parent.name, path
        assert len(m.group(2)) <= 1024, path
    listed = load("skills.sh.json")["groupings"][0]["skills"]
    assert listed == sorted(p.parent.name for p in skills)


def test_no_long_dashes():
    for path in list(ROOT.rglob("*.md")) + list(ROOT.rglob("*.json")) + list(ROOT.rglob("*.py")):
        if {".git", ".venv", "node_modules"} & set(path.parts) or any(p.endswith(".egg-info") for p in path.parts):
            continue
        text = path.read_text(encoding="utf-8")
        assert not any(d in text for d in LONG_DASHES), path
