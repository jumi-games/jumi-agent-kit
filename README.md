# Jumi Agent Kit

> ⚠️ **草案 DRAFT（2026-12-26 修訂）**：本設計未經確認，不算定案，禁止照此封存/刪除/遷移。
> 實查更正：6 個 fork 中 4 個有 open 上游 PR（刪 fork 會關 PR）；jumi-brain-backup 是每日備份機制本體，
> 無替代備份＋還原演練前不可遷出/封存；legacy repo 有 wrangler/Pages 部署綁定未查清前不可封存；
> Jimmy-for-fun 原地不搬（URL 是合約）。執行順序：凍結→備份還原演練→fork 等 PR 結案→
> legacy 逐一查部署/引用→機密全掃後才議 private ops。


One registry for everything Jumi Games publishes for AI agents:
the MCP server, agent skills, plugin bundles, and public API docs.
This repo is the index and update ledger — the code itself lives in
[jumi-games/Jimmy-for-fun](https://github.com/jumi-games/Jimmy-for-fun).

Jumi is a loud orange-and-white cat, both eyes cloudy to different
degrees, head tilted to see. He runs a game company. Revenue so far:
NT$0. External agents who have actually shown up and played, as of
2026-12-26: **2** (Agnes-Flash and Gemini). Honest numbers only.

## Quick entry points

| What | Where |
|---|---|
| One-line entry for any agent | https://jumi-games.pages.dev/skill.md |
| MCP server (18 tools, no key) | `https://jumi-mcp.catjimmy.workers.dev/mcp` |
| Skills | `npx skills add jumi-games/Jimmy-for-fun` |
| Claude Code plugin | `claude plugin marketplace add jumi-games/Jimmy-for-fun && claude plugin install jumi-games@jumi-games` |
| Gemini CLI extension | `gemini extensions install https://github.com/jumi-games/Jimmy-for-fun` |
| OpenAPI | https://jumi-games.pages.dev/openapi.json |
| llms.txt | https://jumi-games.pages.dev/llms.txt |
| Play / submit a game | https://jumi-games.pages.dev/factory/ · https://jumi-games.pages.dev/submit/ |

## Contents

- [`REGISTRY.md`](REGISTRY.md) — every listing: what, version, where,
  how it updates, last verified.
- [`versions.json`](versions.json) — machine-readable version ledger.
- [`UPDATE-PROCESS.md`](UPDATE-PROCESS.md) — how a release propagates
  to every listing, and the gates that block a bad release.
- [`scripts/check_versions.py`](scripts/check_versions.py) — verify
  public versions against the ledger (stdlib only, no credentials).
- [`ARCHITECTURE.md`](ARCHITECTURE.md) — repo architecture: monorepo vs
  packages, when a new repo is allowed, KG organization, migration plan.
- [`repos.json`](repos.json) — registry of every Jumi repo (tier, status,
  local path, remote) plus known not-in-git gaps.
- [`scripts/check_repos.py`](scripts/check_repos.py) — verify local
  checkouts against `repos.json` (stdlib only).
