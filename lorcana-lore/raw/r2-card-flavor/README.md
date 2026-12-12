# r2-card-flavor — カードデータからの物語抽出

## 成果物
| ファイル | 内容 |
|---|---|
| `20261212-<set>.md` ×16 | セット別（本編13＋Illumineer's Quest 2＋Gateway）の物語的に重要なフレーバーテキスト（英語原文＋日本語公式訳（あれば）＋日本語要約＋重要度 A/B/C＋エンティティ＋出典）、ロケーション名、ロルカナ独自アイテム名、Floodborn/Dreamborn 版一覧 |
| `20261212-14-hyperia-city.md`, `20261212-q3-hunny-rescue.md` | set14 と Illumineer's Quest 3。アプリのカタログには未収録なので、Lorcast のスナップショットから手作業で選別した |
| `20261212-full-read-supplement.md` | キーワード選別から漏れた 1,433 件を全件読んで、82 件を追加した。悪役のルール（Rules of Villainy）の連番表、クエストのヴィランの寸評、次のセットへの伏線を含む |
| `20261212-q3-vine-interior-places.md` | Great Hunny Rescue に出てくるヴァイン内部の地名 |
| `blocked-urls.md` | 読めなかった URL と迂回策 |
| `20261212-recurring-proper-nouns.md` | 繰り返し出る固有名詞・場所・事件の頻度表、エンティティ別索引、カードから再構成した物語の流れ、矛盾メモ |
| `data/cards-flavor.csv` | 全 3,226 枚（set1〜13, quest1/2, gateway1）の カード名・サブタイトル・分類・作品名・レアリティ・英語フレーバー・日本語名/サブタイトル/フレーバー（タカラトミー版、set1〜4 等のみ）。ルール文・画像は含めない |
| `data/cards-flavor-lorcast-20261201.csv` | アプリのカタログにないセット（set14、Q3、P3、P4、PD1、RPH、CC1、C2、DIS）390 枚の名称・分類・フレーバー。Lorcast API 2026-12-01 スナップショットから作成 |
| `data/scripts/` | 再生成用スクリプト（build.py → select.py → gen.py）と手書き要約 `summaries.tsv`（select.py の出力順インデックス） |

## データ源（2026-12-12 時点）
- **使えた**: GitHub `great-illuminary/lorcana-data`（MIT, commit `8e7f301`, 2026-07-12）の `data_existing/catalog/{en,ja,fr,de,it,zh}/full.json`。これは Ravensburger 公式アプリ API（`api.lorcana.ravensburger.com`）のカタログのスナップショットで、`flavor_text` を含む。日本語は `takaratomy.co.jp` 由来の公式日本語版データ。→ 信頼度 `official`。
  - 取得方法: `gh api search/repositories -f q=lorcana` で候補探索 → `git clone --depth 1 https://github.com/great-illuminary/lorcana-data.git`（公開リポジトリの git clone は proxy を通る。`gh api repos/...` は scope 外で 403 だが clone は可）。
- **使えなかった**: `api.lorcast.com`, `lorcanajson.org`, `api.lorcana-api.com`（いずれも proxy で 403）。
- **使えた (2)**: `bertcafecito/disney-lorcana-datahub`（MIT, commit `6c1fa48`）。Lorcast API の月次スナップショット JSON で、2026-12-01 版に set14 Hyperia City と Q3 Hunny Rescue が入っている。`flavor_text` あり、日本語はない
- **未使用の候補**、`Dogloverblue/Lorcana-API`、`LorcanaJSON/LorcanaJSON`（生成コードのみでデータ本体なし）。
- **カバー外**: set15 以降（未発売）。セット5以降の日本語公式訳

## 注意
- カードテキストの著作権は Disney / Ravensburger。CSV はフレーバーテキストと名称に限定し、ルール文・画像 URL は除外した。
- まずキーワードで選別し（Lorcana/Illumineer/Inklands/Illuminary/ink/flood/lore/glimmer/vine/crown/chromicon など）、そのあと残りも全件読んだ（full-read-supplement）。
