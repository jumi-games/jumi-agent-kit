# Jumi Repo Architecture — 設計與遷移方案

> ⚠️ **草案 DRAFT（2026-12-26 修訂）**：本設計未經確認，不算定案，禁止照此封存/刪除/遷移。
> 實查更正：6 個 fork 中 4 個有 open 上游 PR（刪 fork 會關 PR）；jumi-brain-backup 是每日備份機制本體，
> 無替代備份＋還原演練前不可遷出/封存；legacy repo 有 wrangler/Pages 部署綁定未查清前不可封存；
> Jimmy-for-fun 原地不搬（URL 是合約）。執行順序：凍結→備份還原演練→fork 等 PR 結案→
> legacy 逐一查部署/引用→機密全掃後才議 private ops。


2026-12-26 盤點後草案（未定案）。原則：**少建 repo、多建 package；repo 是發布/信任邊界，不是資料夾。**

## 1. 盤點現況（實查 2026-12-26）

GitHub `jumi-games`：20 個 repo = 14 自有 + 6 fork。

| Repo | 大小 | 最後 push | 判定 |
|---|---|---|---|
| Jimmy-for-fun | 172 MB | 12-25 | 主站 monorepo（事實上已是），保留 |
| jumi-city | 4.1 MB | 12-25 | 獨立產品，保留 |
| jumi-agent-kit | ~0 | 12-26 | 本 repo：agent 發布登錄表，保留 |
| jumi-brain-backup（private） | 513 MB | 12-24 | 備份不該進 git，遷出後封存 |
| jumi-company-os | 38 KB | 12-16 | 通用模板，與 agent-kit 重疊，併入後封存 |
| agent-arena | 24 KB | 12-15 | 內容已進主站 /arena，封存唯讀 |
| jumi-cat-city / open-world / saas / chat / quiz / pet / street / meme | <3 MB | 12-11~14 | 舊單品，封存（archive），不刪 |
| 6 個 fork（awesome-* 等） | — | 12-16~19 | 只留有 open PR 的，其餘刪 fork |

本地 `~/workspace`：165 個頂層項目，其中 `qa*` 83 個。**真正的亂源**：
`jobs/jumi-company`（560 份 md）、`brain`、`custom-skills`（51 個）、
`distribution`、`jumi-film-evolution` **全部不在任何 git repo 裡**——
沒有版本、沒有備份、換機就消失。KG 閘門 9/9 紅、孤島 995/2770（35.9%）
是同一個病的症狀：東西散落、無單一真相來源。

## 2. 目標架構：4 個 repo + 1 個 private ops

參考成熟做法：modelcontextprotocol/servers（monorepo + packages/ 各自發版）、
anthropics/skills（skills 同 repo、目錄即 package）、Vercel AI SDK / Turborepo
（pnpm workspace + changesets 版號）、Cloudflare workers-sdk（apps/packages 分層）。

```
jumi-games/Jimmy-for-fun     ← 產品 monorepo（不改名，URL/上架連結是合約）
  apps/site/        主站（現根目錄，漸進搬，不大爆炸）
  apps/mcp/         MCP server（現 mcp/）
  packages/         共用模組：share-card、game-kit、api-client、music、cloth
  games/            每款遊戲一目錄（現 games/ + 各路由目錄）
  skills/           對外 skills（目錄即 package，各自 SKILL.md + 版號）
  plugins/          Claude/Cursor/Gemini plugin 包裝（薄殼，指向 skills/mcp）
jumi-games/jumi-city         ← 獨立產品（不同 runtime/部署/生命週期）
jumi-games/jumi-agent-kit    ← 登錄表 only：REGISTRY + versions.json + repos.json
                               不放程式碼副本，避免第二份真相
jumi-games/jumi-ops (private)← 營運真相：company 文件、KG 原始資料、資產登錄、
                               排程輸出、決策紀錄。brain 只放匯出快照，不放 DB 本體
（其餘舊 repo 全 archive；fork 無 PR 者刪除）
```

為什麼不是全部塞一個 monorepo：city 是 3D 大世界、部署與節奏不同；
ops 含內部帳本與未公開資訊，信任邊界不同，必須 private 分開；
agent-kit 是給外部 agent 讀的索引，越小越可信。
為什麼不是每款遊戲/skill 一個 repo：版號、CI、README 成本乘 N，
且跨遊戲共用資產（share-card、music）會複製到爛——這正是現在的病。

## 3. 建新 repo 的條件（全過才建，否則 package/目錄）

1. **獨立發布**：有自己的版號節奏與外部消費者（npm/ClawHub/商店/客戶）。
2. **獨立部署**：不同 runtime、部署目標或上線節奏，且無法用 monorepo 路徑部署。
3. **信任邊界**：private/public、授權（GPL 隔離）、或含機密，必須物理分開。
4. **外部要求**：平台投稿/市集強制獨立 repo。
5. **規模**：預估 >3 個月持續開發且有專屬維護者。

不過關 → monorepo 內 `packages/<name>` 或 `games/<name>` 或 `skills/<name>`。
新 repo 必備：README（是什麼/怎麼跑/狀態）、LICENSE、CI（lint+test）、
topics、AGENTS.md（給 agent 的維護說明）、在 `repos.json` 登錄一行。
命名：`jumi-<名>`，小寫連字號；產品名與 repo 名一致。

## 4. Monorepo 內部規則（Jimmy-for-fun）

- **路由是合約**：已公開 URL 不搬家；新結構只對新東西生效，舊目錄原地標記歸屬。
- **packages 抽取條件**：同一份程式被 ≥2 處複製，或對外發布。抽了就要有
  README + 版號 + 測試；沒人用的 package 刪掉，不留殭屍。
- **版號**：對外物（MCP、skills、plugin）各自 semver，變更寫進
  `versions.json`（agent-kit）並跑 `check_versions.py`；站內遊戲不版號，用日期。
- **CI 閘門**：lint + 型別 + 既有 test-* + 連結/路由檢查；紅燈不 push main。
- **資產**：大檔（>5 MB 影音/模型）不進 git，用外部儲存 + manifest 記錄 URL/hash。
  Jimmy-for-fun 已 172 MB、brain-backup 513 MB——禁止再長。
- **remote 陷阱**：Jimmy-for-fun 的 `origin` 是舊帳號，push 用 `jumi`。
  遷移期在 AGENTS.md 釘死，長期把 origin 改正確、舊的改名 `legacy`。

## 5. Repo 管理流程

- **單一登錄表**：`repos.json`（本 repo）是所有 repo 的真相：tier、狀態、
  本地路徑、remote、負責人、最後驗證日。`scripts/check_repos.py` 驗證
  本地 remote 與登錄一致、標出未登錄的本地 git 目錄與不在 git 的重要目錄。
- **生命週期**：active → maintenance（只修 bug）→ archived（GitHub archive，
  README 頂部寫封存原因與接替者）。90 天無 push 且無外部消費者 → 提案封存。
- **fork 政策**：fork 只為提 PR；PR 合併/關閉後 30 天刪 fork。
- **公開前審查**：新 public repo 逐檔審（無內部帳本、無機密、無第三方作品冒名），
  審查清單進 PR 描述。
- **每週巡檢**（接既有 organ-gate 週三）：check_repos + check_versions +
  KG gate，三份輸出同一張表，紅項有 owner 與期限。

## 6. KG 組織整理

現況：兩套 KG 互不相通。
- **brain**（個人記憶）：61 節點、38 邊、只有 `ABOUT` 一種關係——太扁，
  查得到「提過」查不到「為什麼/取代誰/何時失效」。
- **company KG**（kg2/Graphiti）：2770 節點、1833 邊、孤島 35.9%、閘門 9/9 紅。
  來源是 ASSET-REGISTRY + 560 份 md 掃描，節點缺 provenance 所以假綠/掛名抓不完。

整理原則：**KG 是索引，不是真相。真相是 git 裡的結構化檔案，KG 可隨時重建。**

1. **來源收斂**：company KG 只吃三種來源——`ASSET-REGISTRY.json`（資產）、
   `repos.json`/`versions.json`（發布）、ops repo 的決策紀錄（front-matter
   結構化）。560 份 md 不再全掃進圖，改為文件庫 + 全文搜尋，圖只收結論。
2. **schema 白名單**：節點類型固定（Asset/Game/Skill/Repo/Account/Person/
   Decision/Episode/ExternalAgent），關係固定（USES/PUBLISHED_AT/DECIDED/
   SUPERSEDES/PLAYED/OWNS/DEPENDS_ON）。新類型要改 schema 文件，不隨手加。
3. **provenance 必填**：每節點帶 `source_path`、`updated_at`、`owner`；
   缺一不入圖（入圖前驗證擋下，不事後抓）。
4. **孤島預算**：孤島率目標 <10%；新節點入圖必須連 ≥1 邊，否則留在來源檔不入圖。
5. **brain 升級**：關係加 `SUPERSEDES`、`ABOUT` 之外至少 `DECIDED`/`PREFERS`；
   episode 設 TTL（90 天未強化自動降權）；與 company KG 只用 ID 互引，不合併
   （隱私邊界不同）。
6. **重建確定性**：build 輸入全在 git，同一 commit 重建結果一致；
   gate-history 繼續記錄，紅項清零前不宣稱 KG 健康。

## 7. 遷移方案（分期，每期可驗證、可回滾）

| 期 | 做什麼 | 驗證 |
|---|---|---|
| 0（本次） | 本文件 + `repos.json` + `check_repos.py`，跑出基線報告 | script exit 0/報告存檔 |
| 1 | 建 private `jumi-ops`：company 文件、ASSET-REGISTRY、KG 來源、排程輸出入 git（先掃機密） | clone 乾淨、無機密掃描通過 |
| 2 | custom-skills 入 git（ops 或 monorepo skills/，對外/對內分開）；qa* 83 目錄歸檔到 ops/qa-archive 或刪 | workspace 頂層 <60 項 |
| 3 | 舊 repo 全 archive、無 PR fork 刪除、brain-backup 遷外部儲存後封存 | repos.json 狀態全對齊 GitHub |
| 4 | Jimmy-for-fun 內 packages/ 抽取（share-card 先）、origin remote 修正、資產 manifest 化 | CI 綠、公開 URL 全 200 |
| 5 | KG schema/provenance/孤島預算上線，brain 關係升級 | gate 紅項逐週下降、孤島 <10% |

不做：改 Jimmy-for-fun repo 名（斷上架連結）、大爆炸搬目錄（斷路由）、
把 DB 本體/備份塞 git、為每款遊戲建 repo。
