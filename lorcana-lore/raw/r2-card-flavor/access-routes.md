---
stream: r2-card-flavor (R7「迂回データ源探索」を引き継ぎ)
topic: access-routes
collected: 2026-12-12
method: gh api search/repositories（GitHub 検索）→ 公開リポジトリを `git clone --depth 1 --filter=blob:none --no-checkout` で取得し、ファイル一覧だけを見て必要なファイルだけ checkout。npm は `npm pack` で tarball の中身を確認。PyPI は JSON API で存在を確認。
---
# 迂回データ源の一覧（proxy 下で使える経路）

> 基本の手口: **外部サイトや API が 403 でも、GitHub 上のミラーなら `git clone` で取れる**。`gh api repos/...` はセッションの scope 外だと 403 になるが、公開リポジトリの git clone は通る。巨大なリポジトリは `--filter=blob:none --no-checkout` → `git ls-tree -r --name-only HEAD` → `git checkout HEAD -- <path>` の順で、必要なファイルだけ取る（`ls-tree -l` はサイズ取得のために blob を取りに行くので遅い。使わない）。

## 1. Set12〜14 と Great Hunny Rescue の全文 — ✅ 開通
| 経路 | 中身 | 鮮度 | 評価 |
|---|---|---|---|
| **github.com/bertcafecito/disney-lorcana-datahub** `data/raw/lorcast/<YYYY-MM-01>/sets/*.json`（MIT） | Lorcast API の月次スナップショット。全セットとプロモ。**名前、バージョン、ルール文 `text`、`flavor_text`、分類、レアリティ、イラストレーター**を含む | 2026-12-01 版に set14 Hyperia City（242 枚）と Q3 Hunny Rescue（37 枚）が入っている。毎月更新されている | **最良**。R3 から報告のあった lorcana-oracle（Set11 まで）の不足を埋める |
| github.com/great-illuminary/lorcana-data `data_existing/catalog/{en,ja,fr,de,it,zh}/full.json`（MIT） | Ravensburger 公式アプリのカタログ。flavor_text を含み、多言語 | 2026-07 版（set13 まで） | 公式の原データ。多言語の比較に向く |
| npm `@drmxrcy/tcg-lorcana-cards`（canonical-cards.json 1.8MB） | カード定義 | 2026-02（set11 程度まで） | 予備 |
| npm `lorcana-oracle`（dist/data/lorcana.sqlite） | SQLite | 2026-04（Set11 まで、R3 による） | 予備 |
| npm `lorcana-deck` | データは同梱されていない | — | 使えない |
| PyPI `lorcana` / `lorcana-api` / `lorcanajson` / `pylorcana` / `lorcast` | いずれも 404（存在しない） | — | 使えない |

## 2. 日本語の公式カードデータ（Set5 以降の和名とフレーバー） — △ 一部のみ
| 経路 | 結果 |
|---|---|
| great-illuminary/lorcana-data `catalog/ja/full.json`, `ja/raw.json` | **タカラトミー版の日本語データだが set1〜4 のみ**（930 枚、画像 URL は takaratomy.co.jp）。R2 の CSV で取り込み済み |
| UELORCANA/lorcana-db（「日本向けファン DB」） | 中身は英語版のカード画像（set08 だけ 55 枚）と空のページ。**日本語データは無い** |
| **hexastix/disney-lorcana-tcg-resources** `text/comprehensive-rules-jp.txt`（タカラトミー公式の総合ルール v2.3.0、2026-10-16 施行） | **公式の日本語用語が取れる**: クラスの和名一覧（ストーリーボーン、ドリームボーン、フラッドボーン、ハニー、イリュージョン、ヴァインリング、ヴィランズ、マドリガル家、導き手、銃士 など）、セットの和名（「THE FIRST CHAPTER 物語のはじまり」「フラッドボーンの渾沌」「インクランド探訪」「ヴァインズ・アタック！」「ハイぺリアシティ」）、冒頭の「ようこそロルカナへ！」。日本語版にはクラス Entangled / Whisper / Boss / Colossus が載っていない（クエスト製品が未発売のためか） |
| 同 `takaratomy_co_jp/.../s1_set_notes.pdf`, `text/s1-set-notes-jp.txt` | 第1弾のセットノート（日本語） |
| 未解決 | Set5 以降の和名とフレーバーの機械可読データは GitHub、npm、PyPI に見つからない。→ R4 に任せる（タカラトミーのカードリストの検索抜粋から）。R2 は用語集の原典として上記の総合ルール JP を提供する |

## 3. ガイド、ルールブック、PDF のミラー — ✅ 開通（ストーリーの価値は低め）
| 経路 | 中身 |
|---|---|
| **github.com/hexastix/disney-lorcana-tcg-resources**（disneylorcana.com/resources の PDF を全部ミラー。2026-11-11 更新、約 890MB） | 各セットの **Set Release Notes**（Whispers〜Hyperia、EN/DE/FR/IT）、総合ルール（EN/DE/FR/IT/**JP**/ZH のテキスト化済みファイルあり）、トーナメントルール、OP キットの説明書、**Collection Quest Paris のブックレット**（27MB）、Format Coconut など |
| 中身の評価 | Release Notes（Wilds Unknown / Winterspell / Whispers を pdftotext で確認した）は**ルールの Q&A が中心で、物語の記述はほとんど無い**。Player's Guide、Collector's Guide、Illumineer's Quest のルールブックはこのミラーに**入っていない** |
| *.googleapis.com / *.amazonaws.com | Fandom の XML ダンプ（s3.amazonaws.com/wikia_xml_dumps/...）は 403。それ以上は試していない |

## 4. 悪役のルール 3/7/10/11 番 — ❌ カード上には存在しない（確定）
- Lorcast の全セット（set1〜14、Q1〜3、全プロモ）で `flavor_text` と `text`（ルール文）を検索した結果、存在するのは 1/2/4/5/6/8/9/12/13 番のみ。公式アプリのカタログの DE（"Regel des Schurken-Daseins"）と IT（"Regola del Cattivo"）でも同じ番号しかない。
- → 3/7/10/11 番はカード以外の媒体（小説、コミック、公式記事、SNS）にあるか、まだ存在しないと考えられる。R3 / R1 で "Rule of Villainy" を検索してほしい。

## 5. ファン wiki のダンプやミラー — ❌ 見つからない
- GitHub 検索（"lorcana fandom", "mushureport", "lorcana lore/story"）では、wiki 本文のミラーは見つからなかった。BernardoFuret/Mushu-Report-Wiki-tasks は wiki 編集用のスクリプトだけでデータは無い。HamstroDev/indie-wiki-buddy-data に lorcana.toml（wiki のメタ情報）がある程度。
- EricColeGame/disney-lorcana-hyperia-city_wiki は SEO 向けの記事サイト（mdx、多言語）で、ストーリーの原典ではない（community 扱い）。

## 次の候補
- Collection Quest Paris のブックレット（27MB）を pdftotext で読み、物語要素があるか確認する（R3 向け）
- hexastix の `sync.py` は公式 resources ページを定期同期している。新しい PDF（Player's Guide など）が公開されれば、ここから取れる
