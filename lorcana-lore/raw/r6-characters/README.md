---
stream: r6-characters
topic: readme
collected: 2026-12-12
method: 人物中心の再構成（Wave 2）
---
# r6-characters：人物を軸にした縦断整理

Wave 1 はセットや情報源ごとに集めた。R6 は**人物**を軸に、セット1〜14 と Illumineer's Quest を縦に貫いて並べ直す。

## 対象とファイル
| 区分 | ファイル |
|---|---|
| オリジナル：初代組の Illumineer | `martin.md` `shanzay.md` `venturo.md` |
| オリジナル：Wave 2 以降の Illumineer | `hana.md` `amazu.md` `cordelia.md` |
| オリジナル：過去の人物 | `the-curator.md` `archazia.md` `rayyan.md`（Barnaby も同じファイルに記載） |
| オリジナル：勢力 | `the-vine.md`（人物ではないがセット11〜13 と Q3 の主敵なので入れた） |
| Disney グリマー（主筋の軸） | `ursula.md` `jafar.md` `basil.md` `merlin.md` `hades.md` `shere-khan.md` |
| 相関 | `relationships.md`（相関表・Mermaid 図・セット×人物の表） |
| 手法の記録 | `method-notes.md` |

## 出典キー（各ファイルの [C] [L] [WP:…] はこの URL を指す。取得日はすべて 2026-12-12）
- **[C]** 公式アプリのカードカタログ（GitHub ミラー）: https://github.com/great-illuminary/lorcana-data/tree/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog （R2 が `raw/r2-card-flavor/data/cards-flavor.csv` に抽出したもの。set1〜13、Q1 Deep Trouble、Q2 Palace Heist、Gateway。日本語はタカラトミー版のデータで、set1〜4 と Gateway のみ）→ `official`
- **[L]** Lorcast API の 2026-12-01 スナップショット: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （R2 抽出 `cards-flavor-lorcast-20261201.csv`。set14 Hyperia City、Q3 Great Hunny Rescue）→ カード本文なので `official`。ただし経路は第三者 API
- **[WP:id]** disneylorcana.com の WordPress REST API（`/wp-json/wp/v2/posts` 176 件、`/pages` 58 件、全件取得）。各ファイルに記事 URL も直接書いた → `official`
- **[kb]** archive ブランチの `kb/characters/<slug>.md`（Wave 1 の統合結果）。そこに出典がある記述だけを引き継いだ
- **[WS]** WebSearch の要約（`[via search summary]`）。ページ本文は読めていない

## 記号
- セット番号: set1 The First Chapter / set2 Rise of the Floodborn / set3 Into the Inklands / set4 Ursula's Return / set5 Shimmering Skies / set6 Azurite Sea / set7 Archazia's Island / set8 Reign of Jafar / set9 Fabled（再録中心）/ set10 Whispers in the Well / set11 Winterspell / set12 Wilds Unknown / set13 Attack of the Vine! / set14 Hyperia City / Q1 Deep Trouble / Q2 Palace Heist / Q3 Great Hunny Rescue / G1 Gateway / 2027: Into the Inkdark, Cosmic Quest
- カード表記は「名前 – サブタイトル（セット 番号）」。番号は [C] の card_identifier、[L] は collector number

## 日本語名の扱い
- `official`: タカラトミー版カードデータ（[C] の ja 列）、タカラトミーのルールマニュアル、日本語版セット名
- `official [via r4]`: r4 がタカラトミー story ページの検索要約から拾ったもの。本文は未確認
- `非公式（仮）`: 公式の日本語表記が見つからない。R6 の仮のカタカナ表記で、確定させないこと
