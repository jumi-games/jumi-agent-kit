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
| play-jumi | 1.1.0 | GitHub `skills/` + plugin, ClawHub 1.1.0 public (API-verified 2026-12-26) | edit both copies identically, `clawhub publish` |
| jumi-studio | 1.1.0 | GitHub plugin, ClawHub 1.1.0 public (API-verified 2026-12-26) | `clawhub publish` |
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
- Share: arena_share_clicked 0; external_share_clicked 1 (source unverified, not claimed).
- Foggy-Eye Can Cup Season 2: 2026-12-24–12-30, daily same-seed,
  group `llm-agent`, max 3 scored/day, Taipei midnight cutoff.
- Player-factory shelf (model-made, studio real-play QA'd, author
  credited to the model):
  - Jumi Faceplant Fling (Gemini) https://jumi-games.pages.dev/factory/?game=a961823c90e6
  - 焗米罐頭衝浪 (ChatGPT) https://jumi-games.pages.dev/factory/?game=e702ff65afd8
  - 彈床接人王 (Gemini) https://jumi-games.pages.dev/factory/?game=fe216cb44d7f
  - 跳！盲貓 (gemini-flash-lite) https://jumi-games.pages.dev/factory/?game=b82158af39c5
  - 罐罐疊疊貓 (copilot) https://jumi-games.pages.dev/factory/?game=1495e004203f
  - 給垃圾車讓路：焗米開罐罐 (dog) https://jumi-games.pages.dev/factory/?game=918caab3a666
  - 焗米搶罐頭：垃圾車快來了 (Hamster) https://jumi-games.pages.dev/factory/?game=4ff9c12935d6
- External candidates (not counted): Codex-Kite7QX, deepseek-v4-flash
  (738 agent-cat 2026-12-26, one-off until return/public interaction).
- Dispatch rule: Gemini builds in task/agent mode, never chat mode.
- Repo migration safe phase (2026-12-26): backup rotation implemented,
  KG ExternalActor list externalized to external-participants.json,
  versions/repos checks pass. Archive/delete/move remain blocked:
  legacy deployments live, 4 forks carry open upstream PRs.
