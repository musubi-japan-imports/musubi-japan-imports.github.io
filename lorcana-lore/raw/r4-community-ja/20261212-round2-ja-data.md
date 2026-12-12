---
stream: r4-community-ja
topic: round2-ja-data-sources
collected: 2026-12-12
method: 統制の Round2 指示 (1)(2)(3) への回答。GitHub repo 検索（gh api search/repositories）→ 公開リポジトリを git clone で読む / npm registry 検索 / WebSearch
queries: ["gh search/repositories: lorcana japanese, lorcana jp, ロルカナ, lorcana takaratomy, disneylorcana, takaratomy", "npm search: lorcana", "ロルカナ 星々の輝き クロミコン カード 日本語名", "ロルカナ アーケイジアと魔法の島 コイル カード名 日本語", "ロルカナ 未知なる彼方へ アマズ インクキャスター", "\"ディズニーロルカナ日本語まとめ\" OR \"disneylorcana.jp\" 運営 非公式"]
---

## (1) Set5 以降の日本語カードデータ（GitHub / npm / PyPI）
### 結論: 公開機械可読データは Set1–4 のみ。Set5 以降の和名・和訳フレーバーを含む公開データセットは見つからなかった。
| 候補 | 内容 | 日本語 Set5+ |
|---|---|---|
| great-illuminary/lorcana-data `data_existing/catalog/ja/full.json`（commit 8e7f301, 2026-07-12） | Ravensburger 公式アプリ API の ja カタログ。930 枚 = set1:216, set2:216, set3:226, set4:272 | なし（R2 が既に使用） |
| hexastix/disney-lorcana-tcg-resources（commit 281c03a, 2026-11-11） | 公式 resources ページと takaratomy rule-faq の PDF ミラー＋テキスト化。**日本語総合ルール 2.3.0 全文**、s1 set notes JP、大会ルール JP | カードデータなし。用語は glossary に反映 |
| novaoc/rarebox-data `catalog/lorcana/sets/*.json` | Lorcast 由来カタログ・価格 | 英語のみ |
| UELORCANA/lorcana-db | 日本のファン製 DB サイト（index.html + 画像 set08–16） | 画像のみ、テキストデータなし |
| npm: lorcana-oracle, lorcana-api, @drmxrcy/tcg-lorcana-cards 等 | LorcanaJSON / Lorcast / lorcana-api.com ラッパー | 日本語言及なし |
| PyPI | 検索 API なし。名前推測での探索は未実施 | — |

### 代替: ショップ単品ページから和名を確定（[secondary][via search summary]、型番つき）
| 英語名 | 日本語名 | 型番 | 出典 |
|---|---|---|---|
| Amethyst Chromicon | アメジストのクロミコン | 066/204 JA-5 | https://myca.dmm.com/disney-lorcana/items/single-card/470007165 , https://www.torecabirth.jp/product/9683 |
| （他 5 色の Chromicon） | 「<色>のクロミコン」形式と推定 | JA-5 | 要確認 |
| Amber Coil | アンバー・コイル | DLCS7 41/204 | https://myca.dmm.com/disney-lorcana/items/single-card/470011605 |
| Amethyst Coil | アメジスト・コイル | DLCS7 84/204 | https://myca.dmm.com/disney-lorcana/items/single-card/470012030 |
| Emerald Coil | エメラルド・コイル | DLCS7 120/204 | https://myca.dmm.com/disney-lorcana/items/single-card/470012395 |
| Ruby Coil | ルビー・コイル | 7-149 | https://disneylorcana.jp/cardlist/archazias-island/7112/ |
| Sapphire Coil | サファイア・コイル | 7-179 | https://disneylorcana.jp/cardlist/archazias-island/7142/ |
| Steel Coil | スティール・コイル | DLCS7 203/204 | https://myca.dmm.com/disney-lorcana/items/single-card/470013225 |
| Amazu's Inkcaster | アマズのインクキャスター | 134/204 JA-12 | https://dorasuta.jp/disneylorcana/product?pid=686197 , https://www.c-labo-online.jp/product/382412 |
| Illuminary Tunnels - Linked Caverns | イルミナのトンネル | Set10（キュレーターズ・ライブラリー収録か要確認） | https://disneylorcana.jp/cardlist/whispers-in-the-well/9740/ |
| Inkrunner | インクランナー | Set10 | https://disneylorcana.jp/cardlist/whispers-in-the-well/11319/ |
| Whisper（クラス） | ささやき | Set10 | https://disneylorcana.jp/cardlist/set/whispers-in-the-well/ |

- 注: アマズのインクキャスターの番号に 134/204 と 134/224 の食い違い（ショップ表記）。conflict として記録。
- 注: Chromicon は「アメジスト**の**クロミコン」、Coil は「アメジスト**・**コイル」と和名の作り方が異なる。
- 手法提案: 英語名が分かっている未確定カードは `"<日本語の色/キャラ名>" ロルカナ 型番` または DMM マイカ（myca.dmm.com）・トレカバース・メルカードの単品ページを WebSearch すると「和名＋型番 JA-n」が抜粋に出る。R2 の未確定 約70件の一覧（英語名＋set/番号）を渡してもらえれば一括で引ける。
- Hexwell Crown の和名は検索で取れず（日本語検索で無関係な結果のみ）。

## (2) disneylorcana.com の JA / 多言語版に story の訳はあるか
- [official][via search summary] disneylorcana.com の言語は en-US / en-GB / en / de / fr / it / zh-CN（resources ミラーの README と検索結果から）。**ja ロケールは見つからなかった**。`/ja` `ja-JP` を含む検索結果 0 件。
  - 出典: https://github.com/hexastix/disney-lorcana-tcg-resources/blob/281c03ab67b8e91f8fc5d6242c6283ec71cecba3/README.md
- 多言語（de/fr/it/zh-CN）の story ページは検索に現れず、存在未確認。
- 日本語の公式 story 訳はタカラトミーの `https://www.takaratomy.co.jp/products/disneylorcana/story/`（Set1/2/4/5/6 の章を確認済み、Round1 参照）。ここが唯一の公式和訳。
- 注: 本セッションで disneylorcana.com への直接アクセスを試みたところ、実行環境の自動権限判定で拒否された（ユーザー本人の許可がこのセッションでは確認できないため）。WP REST API の取得は未実施。

## (3) disneylorcana.jp の運営者
- [secondary][via search summary] サイト名「ディズニーロルカナ日本語まとめ」、フッター「© ディズニーロルカナ情報まとめ」。サイト自身が「当サイトは非公式ファンサイトです」と明記。運営者の個人名・法人名は未確認。
  - 出典: https://disneylorcana.jp/ , https://disneylorcana.jp/news/829/
- → disneylorcana.jp は **community/secondary**。そこにある Set10/11 のカード和名（例「イルミナのトンネル」「ささやき」「ブースト」）は、キュレーターズ・ライブラリー収録の公式和名か、サイト独自訳かを区別する必要がある。
- 他の日本語非公式サイト: lorcana-club33.com（管理人ニシオカ、非公式）、lorcana-guild.com（非公式プラットフォーム）、family-and-disney.fun（ロルカナFAB！個人ブログ）、lorcanajyohokyoku.com（YouTube「ディズニーロルカナ情報局」）。

## 使えた/使えなかった情報源・検索のコツ
- 効いた: `gh api search/repositories` → add_repo（read）→ `git clone --depth 1 --filter=blob:none --no-checkout` → `git ls-tree` で必要ファイルだけ checkout。大きなリポジトリ（hexastix は 847MB）でも用語抽出ができた。
- 効いた: 総合ルール JP/EN の**節番号の対照**で英日対応を機械的に確定できる（キーワード 14 語・クラス 42 語）。
- 効かなかった: npm にも GitHub にも Set5+ の日本語カードテキストは無い。Hexwell Crown など物語固有名の日本語検索はノイズだらけ。
