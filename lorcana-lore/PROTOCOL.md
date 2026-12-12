# データ規約（全セッション共通）

## 原則
- **出典のない事実は書かない。** すべての記述に URL（取得日つき）を付ける。
- **信頼度を必ず付ける：**
  - `official` — Ravensburger / Disney の公式（disneylorcana.com、公式 SNS、公式動画、製品本体のテキスト・カード・ルールブック、公式小説・コミック）
  - `secondary` — 報道・大手メディア・ファン wiki が公式を引用しているもの
  - `community` — ファン考察・掲示板・推測
- 原文が英語なら **英語原文の短い引用 ＋ 日本語要約** を書く。日本語版の公式訳がわかれば併記する。
- 長い文章をそのまま転載しない（引用は短く、要約が基本）。
- 矛盾を見つけたら消さずに両方書き、`conflict:` に記録する。
- 推測は `community` として分けて書き、事実と混ぜない。

## raw ファイル（調査セッションが書く）
`raw/<stream>/<YYYYMMDD>-<topic-slug>.md`

```markdown
---
stream: r1-official-story
topic: rise-of-the-floodborn-story
collected: 2026-12-12
method: 公式サイト story ページを章ごとに巡回
queries: ["site:disneylorcana.com story", "..."]
---
## 事実
- [official] 洪水によってインクが大図書館から流れ出し、フラッドボーンが生まれた。
  - 原文: "..."
  - 出典: https://... (2026-12-12 取得)
  - エンティティ: [[concept:floodborn]] [[location:great-illuminary]] [[set:02-rise-of-the-floodborn]]
## 未確認・追加調査候補
- ...
## 使えた/使えなかった情報源・検索のコツ
- ...（統制が次の手法を考える材料にする）
```

## エンティティ ID
`set:NN-slug`（例 `set:01-the-first-chapter`） / `character:slug`（グリマーは `character:mickey-mouse`、オリジナルキャラは同様） / `location:slug` / `concept:slug`（インク、フラッドボーン、グリマー、イルミニア 等） / `faction:slug` / `media:slug`（小説、コミック、動画、Illumineer's Quest 等） / `event:slug`

## kb ファイル（保管セッションが書く）
`kb/<type>/<slug>.md` 1 エンティティ 1 ファイル。

```markdown
---
id: concept:floodborn
names: {en: Floodborn, ja: フラッドボーン}
type: concept
first_appearance: set:02-rise-of-the-floodborn
related: [concept:ink, location:great-illuminary]
sources: [https://..., https://...]
confidence: official
updated: 2026-12-12
---
## 概要
## 時系列での登場
## 関連
## 矛盾・未解決
```
加えて `kb/timeline.md`（ストーリー年表：セット順・出来事順）と `kb/sources.md`（出典一覧と信頼度）を保守する。

## map ファイル（マップセッションが書く）
- `map/graph.json` — `{nodes:[{id,label,type}], edges:[{from,to,relation,source}]}`
- `map/overview.md` — Mermaid の関係図・年表
- `map/coverage.md` — セット × 情報種別 の網羅率表
- `map/gaps.md` — 穴、矛盾、次に調べるべきこと（統制への入力）
- `map/index.html` — graph.json を読むビューア（任意）

## 連絡
- push 後、`send_message` で関係セッションに「ブランチ名・追加したファイル・要点 3 行・次の候補」を送る。
- 統制セッション ID は `control/sessions.md` に書いてある。
