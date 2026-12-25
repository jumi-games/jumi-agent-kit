# 全盤清冊 — GitHub + 本地逐一分類（2026-12-26 實查）

> ⚠️ **草案 DRAFT（2026-12-26 修訂）**：本設計未經確認，不算定案，禁止照此封存/刪除/遷移。
> 實查更正：6 個 fork 中 4 個有 open 上游 PR（刪 fork 會關 PR）；jumi-brain-backup 是每日備份機制本體，
> 無替代備份＋還原演練前不可遷出/封存；legacy repo 有 wrangler/Pages 部署綁定未查清前不可封存；
> Jimmy-for-fun 原地不搬（URL 是合約）。執行順序：凍結→備份還原演練→fork 等 PR 結案→
> legacy 逐一查部署/引用→機密全掃後才議 private ops。


判定詞：**留**（active）／**維**（maintenance）／**併**（併入他處後封存）／
**封**（archive 唯讀）／**刪**（可刪）／**遷**（搬進 jumi-ops 或外部儲存）／
**系統**（Muse runtime 管理，不碰）。

## A. GitHub jumi-games — 自有 14

| Repo | 私有 | 大小 | 最後 push | 星/叉/issue | 判定 | 理由 |
|---|---|---|---|---|---|---|
| Jimmy-for-fun | 否 | 172MB | 12-25 | 0/0/5 | **留** | 主站 monorepo，URL/上架連結是合約 |
| jumi-city | 否 | 4.1MB | 12-25 | 0/0/0 | **留** | 貓城獨立產品 |
| jumi-agent-kit | 否 | ~0 | 12-26 | 0/0/0 | **留** | 登錄表（本 repo） |
| jumi-brain-backup | **是** | 513MB | 12-24 | 0/0/0 | **遷→封** | 備份不進 git；遷外部儲存後封存 |
| jumi-company-os | 否 | 38KB | 12-16 | 0/0/0 | **併→封** | 與 agent-kit/ops 重疊；本地還有 2 個未提交變更，先處理 |
| agent-arena | 否 | 24KB | 12-15 | 0/0/7 | **封** | 已被主站 /arena 取代；7 issue 關閉或移轉後封 |
| jumi-cat-city | 否 | 773KB | 12-14 | 0/0/0 | **封** | 被 jumi-city 取代 |
| jumi-open-world | 否 | 2.8MB | 12-13 | 0/0/0 | **封** | 舊單品，無外部消費者 |
| jumi-saas | 否 | 38KB | 12-13 | 0/0/0 | **封** | 同上 |
| jumi-chat | 否 | 169KB | 12-12 | 0/0/0 | **封** | 同上，無描述 |
| jumi-quiz | 否 | 203KB | 12-12 | 0/0/0 | **封** | 同上 |
| jumi-pet | 否 | 356KB | 12-12 | 0/0/0 | **封** | 同上 |
| jumi-street | 否 | 742KB | 12-11 | 0/0/0 | **封** | 同上；本地 1 個未提交變更先處理 |
| jumi-meme | 否 | 367KB | 12-11 | 0/0/0 | **封** | 同上 |

全體星數 0、fork 0——封存不會傷到外部消費者。封存前 README 頂部寫
封存原因與接替者（多數接替者是主站對應路由）。

## B. GitHub fork 6（皆無 jumi-games 的 PR，實查）

| Fork | 上游 | 判定 |
|---|---|---|
| Awesome-llms-txt | SecretiveShell | **刪**（無 PR；要投稿時再 fork） |
| plugin-marketplace | xai-org | **刪** |
| awesome-muse-skills | aicodedecode | **刪**（28MB 純佔位） |
| awesome-skills | Sagargupta16 | **刪**（awesome-skills PR#85 若還活著，先確認再刪） |
| awesome-remote-mcp-servers | punkpeye | **刪** |
| awesome-vibe-coding | filipecalegario | **刪**（2026-04 後未動） |

## C. 本地 git 目錄 19（頂層 13 + 巢狀 6）

頂層 13 與 A 對應（jumi-games=Jimmy-for-fun，origin 是舊帳號陷阱、push 用 `jumi`；
jumi-company-os 無 origin、只有 `jumi` remote，2 個未提交）。
巢狀 6：

| 路徑 | remote | 判定 |
|---|---|---|
| backups/brain | jumi-brain-backup | **遷→刪本地**（隨 A 遷移） |
| backups/jumi-company-os-pre-rewrite-20261216 | jumi-company-os | **刪**（舊版備份，封存後無意義） |
| custom-skills/ffmpeg-skill | kajisho5/ffmpeg-skill（第三方） | **留**（工具，標明第三方） |
| jobs/job-agent | uttarashekar/ai_job_application_agent（第三方） | **刪候選**（與焗米無關） |
| tmp-aurelia/aurelia | ammosu/aurelia-isle-of-light（第三方） | **刪**（tmp 名義） |
| tools/demolab | google-gemini/demolab（第三方） | **留**（工具，4 skills 已複製出來） |

## D. 本地非 git 目錄 165 項分類

**遷進 jumi-ops（private，真相）**：`jobs/`（71,941 檔，含 jumi-company 560 md
與 KG 來源）、`brain/`（只匯出快照）、`custom-skills/`（51，公開/內部分流）、
`distribution/`、`jumi-film-evolution/`（文件入 git、影音外部）、
`jumi-character/`、`jumi-sprite-actions/`、`llm-pool-games/`、`audit/`、
`research/`、`reports/`、`roles/`、`web3-probe/`、`video-projects/`、`voices/`。

**永不入 git**：`private/`、`secrets/`（只分類不看內容）、`backup/`、`backups/`
（遷外部儲存）、`user/`（使用者檔案）。

**系統（Muse runtime，不碰）**：`goals/`、`cron.d/`、`system-cron.d/`、`feed/`、
`spaces/`、`space_data/`、`space-versions/`、`ts-spaces/`、`custom-connectors/`、
`memory/`、`objectives/`、`proactivity/`、`self_improvement/`、`scheduler/`、
`system/`、`file-versions/`、`onboarding_tour/`、`visual_grounding/`、
`your_files/`、`agents/`、`.hatch-browser/`、`.jarvis/`、`.skill-staging/`。

**歸檔後刪本地（證據類，壓縮進 ops/qa-archive）**：`qa*` 共 83 目錄+散圖、
`city-shots-*`、`city-review-shots/`、`fridge-door-shots/`、`nm-shots/`、
`jumi-ow-p1-shots/`、`cat-frames-2/`、`browser_downloads/`、`browser_flights/`、
`browser-test/`、`tmp-aurelia/`、根目錄散圖（facebook-qr*、threads-gamefloor 等）。

**留本地工具**：`tools/`（142,889 檔，含 moli/demolab；第三方工具不入自有 repo，
只在 ops 記錄版本與來源）、`avatars/`（資產，manifest 化）、`travel/`、
`archive/`（既有封存，併入 ops 後刪）、`jumi-company/`（24 檔，與 jobs 內同名
目錄並存——併入 ops 時消歧）、`jumi-games-test/`（563 檔，併入 monorepo tests
或刪）、`jumi-film-java/`（併入 film 目錄）。

目標：workspace 頂層 165 → <60（系統目錄約 25 + 產品 3 + 工具/資產少數）。

## E. 執行順序

1. 處理未提交變更（company-os 2、street 1）→ 封存 A 的 9 個 legacy + agent-arena。
2. 刪 B 的 6 fork（awesome-skills 先確認 PR#85 狀態）。
3. 建 private jumi-ops，遷 D 第一類（先掃機密）。
4. qa 證據壓縮歸檔、刪本地；第三方巢狀 git 清理。
5. brain-backup 遷外部儲存 → 封存；workspace 頂層驗收 <60。
