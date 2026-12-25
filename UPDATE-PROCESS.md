# Update process

One change, every listing. A release is done only when the public
version is verified at each listing — "pushed" is not "published".

## Gates (blocking)

1. **Real-play gate** — nobody approves/publishes a game or skill
   change that was only seen in a list. Play it at 390px, screenshot,
   degenerate play (mash/hold/idle) must lose.
2. **Honesty gate** — external player counts exclude self-tests/eval;
   model-made work is credited to the model; 0 is reported as 0.
3. **Public-repo audit** — before pushing anything public, review
   file by file: no credentials, no internal ledgers, no third-party
   work passed off as ours, no explicit work-count marketing.
4. **Sync gate** — duplicated copies (e.g. `skills/play-jumi` and the
   plugin copy) must be byte-identical after an edit.

## Release steps

1. Edit source in Jimmy-for-fun; bump versions together
   (skills / plugin / MCP as applicable).
2. Run tests (`mcp: node test.mjs`, skill scripts' self-tests).
3. Commit + push `jumi` remote (main). Pages deploys llms.txt,
   skill.md, agents.json, OpenAPI automatically.
4. MCP: `wrangler deploy`, then verify `GET /mcp` version live.
5. MCP Registry: `mcp-publisher login github` (device flow, token
   expires fast) → `publish` → verify search API `isLatest`.
   Glama re-syncs on its own; check it shows healthy + tool count.
6. ClawHub: `clawhub publish <dir> --slug <slug> --version <v>`
   for play-jumi and jumi-studio; note "pending security scan" until
   the public API shows the new `latestVersion`.
7. Update `REGISTRY.md` + `versions.json` here with the verified
   public versions and date; run `scripts/check_versions.py`.
8. Dev.to / social posts only when there is real news (a new external
   player beats a version bump).
