# GrooveSheet MCP server

<img src="assets/logo.png" width="72" alt="GrooveSheet logo" align="right">

Sheet music, MIDI and isolated stems for songs, inside your AI app. Ask Claude, ChatGPT, Cursor or any MCP client for a song and [GrooveSheet](https://www.groovesheet.net) finds it in its library of AI transcriptions, says which parts have a readable score, and hands you the song page, a printable PDF and a Guitar Pro file. It can also edit a score for you (transpose, simplify, jianpu, fingerings, grade check) and give you a practice link. No sign-in needed.

Want the full toolkit, including 17 free music tools that run on your own machine? See [groovesheet-plugins](https://github.com/groovesheet/groovesheet-plugins).

[![Install in Cursor](https://img.shields.io/badge/Cursor-Install_server-000000?style=for-the-badge&logo=cursor&logoColor=white)](https://cursor.com/install-mcp?name=groovesheet&config=eyJ1cmwiOiJodHRwczovL2FwaS5ncm9vdmVzaGVldC5uZXQvbWNwL3B1YmxpYyJ9)
[![Install in VS Code](https://img.shields.io/badge/VS_Code-Install_server-0098FF?style=for-the-badge&logo=visualstudiocode&logoColor=white)](https://insiders.vscode.dev/redirect/mcp/install?name=groovesheet&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A//api.groovesheet.net/mcp/public%22%7D)
[![Add to Claude](https://img.shields.io/badge/Claude-Add_connector-D97757?style=for-the-badge&logo=anthropic&logoColor=white)](#install)

[![GrooveSheet MCP server on Glama](https://glama.ai/mcp/servers/groovesheet/groovesheet-mcp/badge)](https://glama.ai/mcp/servers/groovesheet/groovesheet-mcp)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Latest release](https://img.shields.io/github/v/release/groovesheet/groovesheet-mcp)](https://github.com/groovesheet/groovesheet-mcp/releases)
[![Official MCP Registry](https://img.shields.io/badge/MCP_Registry-net.groovesheet%2Fmcp-informational)](https://registry.modelcontextprotocol.io/v0/servers?search=net.groovesheet/mcp)

![GrooveSheet finding drum sheet music inside Claude](assets/demo.gif)

Cline and other agents: see [llms-install.md](llms-install.md).

## Install

The server address, no sign-in:

```
https://api.groovesheet.net/mcp/public
```

| App | How |
| --- | --- |
| ChatGPT | Settings > Apps > Advanced > **Developer mode**, create an app with the address, **No authentication** |
| Claude | Settings > Connectors > **Add custom connector**, paste the address |
| Claude Code | The two commands below, or `claude mcp add --transport http groovesheet https://api.groovesheet.net/mcp/public` |
| Codex | `codex mcp add groovesheet --url https://api.groovesheet.net/mcp/public` |
| Gemini CLI | The command below |
| Cursor | The button above, or the server from `.mcp.json` in this repo |
| VS Code | The button above, or `.vscode/mcp.json`: `{"servers":{"groovesheet":{"type":"http","url":"https://api.groovesheet.net/mcp/public"}}}` |
| Cline and other MCP apps | Remote server URL `https://api.groovesheet.net/mcp/public`. [llms-install.md](llms-install.md) |
| Any Agent Plugins client | This repo is an [Agent Plugins](https://agent-plugins.org) package: `plugin.json` + `mcp.json` + `skills/` |

Claude Code:

```
/plugin marketplace add groovesheet/groovesheet-mcp#release
/plugin install groovesheet@groovesheet
```

Gemini CLI:

```
gemini extensions install https://github.com/groovesheet/groovesheet-mcp --ref release
```

Want to transcribe your own songs too? Use `https://api.groovesheet.net/mcp` instead: it signs in to your GrooveSheet account (OAuth 2.1) and adds upload links, your jobs and your account. No tool ever spends minutes or buys anything.

## Try it

- "Find drum sheet music for Dynamite by BTS."
- "Which parts of Easy On Me by Adele have sheet music?"
- "What Bruno Mars songs are on GrooveSheet?"
- "Give me the PDF and Guitar Pro file for the piano part of Someone Like You."
- "Transpose the piano part of Easy On Me to D and give me the link."
- "Make it easier for a beginner, then tell me what grade it is."
- "Write it in jianpu."
- "Make me a practice link at half speed with the right hand only."

## Free tools (run locally, no account)

These live in [groovesheet-plugins](https://github.com/groovesheet/groovesheet-plugins) and run on your own computer. They never call GrooveSheet.

| Tool | What it does |
| --- | --- |
| `tune_frequency`, `note_frequency`, `instrument_tuning`, `detect_pitch` | Tuner helpers: note and cents for a frequency, open strings for guitar, bass, ukulele and more, pitch of a WAV note |
| `scale_notes`, `chord_notes`, `interval_between`, `find_chord`, `analyze_progression` | Music theory lookups |
| `transpose_chords`, `chord_shapes` | Transpose a chord chart, guitar and ukulele chord shapes as tab |
| `bpm_to_ms`, `tap_tempo`, `detect_bpm`, `detect_key` | Tempo math, and BPM and key estimates for WAV files |
| `make_click_track`, `midi_info` | Metronome click track WAV, facts about a MIDI file |

Add them with `claude mcp add groovesheet-tools -- uvx --from git+https://github.com/groovesheet/groovesheet-plugins@release groovesheet-tools`.

## Hosted tools

| Tool | Sign-in | What it does |
| --- | --- | --- |
| `search_songs` | no | Search the library by song or artist, filter by instrument or format |
| `get_song` | no | Every part of one song and its notation level: sheet music, MIDI only or audio only |
| `get_download_links` | no | Song page, PDF and Guitar Pro links for one part |
| `edit_score` | no | Change a score in plain words: transpose, simplify (beginner, intermediate, keep a range), chord symbols, piano fingerings, jianpu, guitar TAB, arrange for another instrument, extract a part. Every edit is a new version with undo, and comes back as a groovesheet.net link |
| `check_grade` | no | The syllabus grade of a score (ABRSM style), with the exact things that keep it from the grade below |
| `get_jianpu` | no | A score in jianpu (numbered notation) |
| `create_practice_link` | no | A shareable practice page that needs no sign-in: speed control, loop a passage, separate hands, on-screen keyboard with fingers |
| `get_account` | yes | Your plan and minutes left |
| `create_upload_link` | yes | A one-time link to upload your own song (drums, piano, guitar, bass, chords, stems or MIDI), a melody (a solo line, or the sung line of a song), a PDF or photo of printed sheet music, or a MIDI, MusicXML or ABC file |
| `get_upload_status` | yes | Where an upload stands, with a link to the result |
| `list_my_jobs` | yes | Your recent transcriptions |
| `get_job` | yes | One transcription and its result links |

`edit_score`, `check_grade`, `get_jianpu` and `create_practice_link` take a song (`track_id`), a transcription (`job_id`) or an earlier edit (`edit_id`). All tools are read-only except `create_upload_link`, which creates the link, and `edit_score` and `create_practice_link`, which store the edited score as a new version and nothing else.

## Pricing

Searching the library is free and needs no account. Downloads (PDF, Guitar Pro, MusicXML, MIDI, stems) need a free account. Transcribing your own song starts with a free preview; the full song uses minutes from your plan, and only you can start it, on groovesheet.net. The assistant never spends minutes or buys anything. [Plans](https://www.groovesheet.net/pricing)

## Privacy

The no-sign-in server only searches the public song library. Your questions are sent to GrooveSheet to run the search. The signed-in server can also read your plan and jobs and create upload links. [Privacy policy](https://www.groovesheet.net/privacy-policy)

## Versions and development

`main` is where work happens. `release` always points at the latest tagged release, and the install commands above use it. Nothing here builds or runs a server: the files are client configuration, skills and plugin manifests. Keep the tool lists in the manifests in step with the server's `tools/list`.

## Links

- Docs: https://www.groovesheet.net/developers/docs
- REST API, SDK and CLI: https://www.groovesheet.net/developers/docs/api, `npm i @groovesheet/sdk` ([source](https://github.com/groovesheet/groovesheet-sdk)), sandbox `https://api.groovesheet.net/sandbox`
- ChatGPT plugin package (the ZIP uploaded to the plugin directory): [`chatgpt-plugin/`](chatgpt-plugin/), built release at the Releases tab
- For coding agents: [AGENTS.md](AGENTS.md), https://www.groovesheet.net/llms.txt, https://www.groovesheet.net/agents.md
- Official MCP Registry: `net.groovesheet/mcp`
- Support: support@groovesheet.net
- Privacy: https://www.groovesheet.net/privacy-policy

This repo holds the client configuration, two skills (`npx skills add groovesheet/groovesheet-mcp`: `groovesheet` for chat apps, `groovesheet-api` for code), an Agent Plugins manifest and the plugin manifests for Cursor, Claude Code and LobeHub. The server itself is hosted by GrooveSheet. The files are MIT licensed; the licence does not cover the hosted service, its models or customer audio and scores.
