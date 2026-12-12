# r2-card-flavor — カードデータからの物語抽出

## 成果物
| ファイル | 内容 |
|---|---|
| `20261212-<set>.md` ×16 | セット別（本編13＋Illumineer's Quest 2＋Gateway）の物語的に重要なフレーバーテキスト（英語原文＋日本語公式訳（あれば）＋日本語要約＋重要度 A/B/C＋エンティティ＋出典）、ロケーション名、ロルカナ独自アイテム名、Floodborn/Dreamborn 版一覧 |
| `20261212-recurring-proper-nouns.md` | 繰り返し出る固有名詞・場所・事件の頻度表、エンティティ別索引、カードから再構成した物語の流れ、矛盾メモ |
| `data/cards-flavor.csv` | 全 3,226 枚（set1〜13, quest1/2, gateway1）の カード名・サブタイトル・分類・作品名・レアリティ・英語フレーバー・日本語名/サブタイトル/フレーバー（タカラトミー版、set1〜4 等のみ）。ルール文・画像は含めない |
| `data/scripts/` | 再生成用スクリプト（build.py → select.py → gen.py）と手書き要約 `summaries.tsv`（select.py の出力順インデックス） |

## データ源（2026-12-12 時点）
- **使えた**: GitHub `great-illuminary/lorcana-data`（MIT, commit `8e7f301`, 2026-07-12）の `data_existing/catalog/{en,ja,fr,de,it,zh}/full.json`。これは Ravensburger 公式アプリ API（`api.lorcana.ravensburger.com`）のカタログのスナップショットで、`flavor_text` を含む。日本語は `takaratomy.co.jp` 由来の公式日本語版データ。→ 信頼度 `official`。
  - 取得方法: `gh api search/repositories -f q=lorcana` で候補探索 → `git clone --depth 1 https://github.com/great-illuminary/lorcana-data.git`（公開リポジトリの git clone は proxy を通る。`gh api repos/...` は scope 外で 403 だが clone は可）。
- **使えなかった**: `api.lorcast.com`, `lorcanajson.org`, `api.lorcana-api.com`（いずれも proxy で 403）。
- **未使用の候補**: `bertcafecito/disney-lorcana-datahub`（Lorcast API の月次スナップショット JSON。2026-06 時点まで、clone 済み・未解析）、`Dogloverblue/Lorcana-API`、`LorcanaJSON/LorcanaJSON`（生成コードのみでデータ本体なし）。
- **カバー外**: set14 以降（Hyperia City 等、2026-07 以降に出たもの）はこのスナップショットに未収録 → datahub の新しいスナップショットか別ミラーが必要。

## 注意
- カードテキストの著作権は Disney / Ravensburger。CSV はフレーバーテキストと名称に限定し、ルール文・画像 URL は除外した。
- キーワード一次選別（Lorcana/Illumineer/Inklands/Illuminary/ink/flood/lore/glimmer/vine/crown/chromicon 等）なので、キーワードを含まない物語的フレーバーは漏れうる。全件は CSV で確認可能。
