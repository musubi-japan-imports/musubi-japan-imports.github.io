---
stream: r6-characters
topic: method-notes
collected: 2026-12-12
method: 手法の振り返り（統制向け）
---
## 使えた情報源
- **disneylorcana.com の WordPress REST API**（`https://disneylorcana.com/wp-json/wp/v2/posts?per_page=100&page=N` と `/pages`）。curl で直接読めた。en は posts 176 件と pages 58 件。`/de/` `/fr/` `/it/` にも同じ API がある（中身はほぼ英語版の翻訳で、新しい人物情報はなかった）。`/ja/` `/es/` は無い。
  - 物語の本文があるのは次の 4 種: narrative 記事（`2025-2-10_archazias-island-narrative`, `2025-5_narrative`, `flood-ink-evolved`）、製品ページの冒頭（`/en/product/<set>/`）、Books ページ（Collector's Guide のあらすじ）、プレスリリース。
  - 旧サイトの story 章（`/en-US/story/magic` `/story/merlin` など）は WP に移されていない。`/en/story/` は 404。旧 URL はすべて `/en/news/` にリダイレクトされる。
- **R2 のカード CSV**: 人物名で全件を抽出するスクリプトは `name` と `flavor_text` の単語一致で動く（`\bName\b`）。オリジナル人物の行動は、ほぼすべてカードのフレーバーで追える。
- **WebSearch**: Rayyan と Barnaby の情報は Fandom/mushureport の要約経由でしか得られなかった（`secondary` 扱い）。

## 使えなかった情報源
- takaratomy.co.jp、wiki.mushureport.com、lorcana.fandom.com、cdn.ravensburger.com、web.archive.org はすべて proxy の 403。日本語公式名の確定（Hana、Amazu、Cordelia、Rayyan）とセット5以降の日本語フレーバーが穴として残る。

## 次の候補
1. takaratomy.co.jp を許可して、story ページと第5弾以降のカードリストから日本語公式名を確定する。
2. Quest of Wonders の本文（Rayyan、Barnaby、Archazia、「裏切り」の内容）。現状は wiki の要約だけ。
3. 旧 story 章ページ（`/en-US/story/*`）の本文。archive.org が使えれば回収できる。
4. Collector's Guide 1〜4 と 5〜8 の短編。人物の内面（動機）がいちばん書かれていそうな情報源。

## 再配布の方針（統制の訂正 2026-12-12 に従う）
- WP API から取った本文はスクラッチ領域で検索に使っただけで、リポジトリには入れていない。人物ファイルに書いたのは短い引用と要約だけ。
