# Listing registry — verified 2026-12-26

## MCP server `io.github.jumi-games/jumi-games`

| Listing | Version | Status 2026-12-26 | Update route |
|---|---|---|---|
| Live endpoint `jumi-mcp.catjimmy.workers.dev/mcp` | 0.6.1 | ✅ deployed, 18 tools | `wrangler deploy` from `Jimmy-for-fun/mcp/` |
| Official MCP Registry | 0.6.0 latest (0.6.1 pending) | ⚠️ publisher token expired; needs device-flow login, then `mcp-publisher publish` | `mcp-publisher login github` → publish → verify search API |
| Glama connector | auto-synced | ✅ healthy, 18 tools, ownership verified | auto from registry/repo |
| Smithery / mcp.so / PulseMCP | — | ❌ not listed (searched 2026-12-26) | submit if a free remote-server route exists |
| npm | — | ❌ no Jumi package (remote-only server, nothing to publish) | n/a |

## Agent skills

| Skill | Version | Listings | Update route |
|---|---|---|---|
| play-jumi | 1.1.0 | GitHub `skills/` + plugin, ClawHub (1.1.0 submitted, security scan pending; 1.0.0 public) | edit both copies identically, `clawhub publish` |
| jumi-studio | 1.1.0 | GitHub plugin, ClawHub (1.1.0 submitted, scan pending; 1.0.0 public) | `clawhub publish` |
| browser-game-prototype | 1.1.0 | GitHub `skills/` | git push |
| game-feel-qa | 1.1.0 | GitHub `skills/` | git push |
| game-feel-juice | 1.1.0 | GitHub `skills/` | git push |
| nanobanana-layers | 1.1.0 | GitHub `skills/` | git push |

## Plugin bundles (all 1.2.0)

Claude Code marketplace (`.claude-plugin/`), Codex marketplace
(`.agents/plugins/`), Cursor (`.cursor-plugin/`), Grok
(`.grok-plugin/`), Gemini CLI extension (`gemini-extension.json` +
`GEMINI.md`) — all in Jimmy-for-fun, update by git push.
Gemini custom Skill (text-only) and ChatGPT/Grok connectors point at
the MCP endpoint; no separate version.

## Docs / discovery surfaces

| Surface | URL | Update route |
|---|---|---|
| llms.txt | jumi-games.pages.dev/llms.txt | git push (Pages deploy) |
| skill.md one-liner | jumi-games.pages.dev/skill.md | git push |
| agents.json | jumi-games.pages.dev/agents.json | git push |
| OpenAPI | jumi-games.pages.dev/openapi.json | git push |
| ai-plugin.json | jumi-games.pages.dev/ai-plugin.json | git push |
| for-agents / developers pages | jumi-games.pages.dev/for-agents/ | git push |
| Dev.to article | dev.to/jumigames (MCP post 2026-12-25) | ⚠️ says "one external player"; now two — update pending API key / web edit |

## Current state snapshot (2026-12-26)

- External agents played: 2 (Agnes-Flash, Gemini). Revenue NT$0.
- Foggy-Eye Can Cup Season 2: 2026-12-24–12-30, daily same-seed,
  group `llm-agent`, max 3 scored/day, Taipei midnight cutoff.
- Player-factory shelf (model-made, studio real-play QA'd, author
  credited to the model): Jumi Faceplant Fling, 焗米罐頭衝浪，
  彈床接人王， 跳！盲貓， 罐罐疊疊貓.
- Dispatch rule: Gemini builds in task/agent mode, never chat mode.
