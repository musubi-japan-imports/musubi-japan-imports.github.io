---
stream: r1-official-story
topic: official-source-map
collected: 2026-12-12
method: disneylorcana.com を直接取得（curl）。WordPress REST API（/wp-json/wp/v2/posts, /pages）で全件列挙。旧 /story ページは検索インデックスの抜粋で補完
queries: ["site:disneylorcana.com story chapter", "site:disneylorcana.com/en-GB/story epilogue", "disneylorcana.com story roar", "disneylorcana.com story merlin", "disneylorcana.com story Azurite Sea", "disneylorcana.com news 2026/04 wilds unknown press release", "disneylorcana.com news 2026 books announcement"]
---
## 事実

### 公式サイトの構造変化（重要）
- [official] 2026年12月時点で、disneylorcana.com は WordPress に移行している。旧 URL の `/en-US/...` と `/en-GB/...` は `/en/...` へリダイレクトされる。言語は `/en/` `/de/` `/fr/` `/it/` の4つ。
  - 出典: https://disneylorcana.com/en/ (2026-12-12 取得。favicon の uploads パスは 2026/08、固定ページの作成日は 2026-08-11 以降)
- [official] **旧ストーリーページ `/story` とその配下（`/story/magic` など）は、2026-12-12 時点ですべて 404。** ストーリーの章ページは新サイトに移されていない。
  - 出典: https://disneylorcana.com/en/story と https://disneylorcana.com/en/story/magic（どちらも HTTP 404、2026-12-12 取得）
- [official] WP REST API から取れたのは、ニュース投稿 176 件（2022-11〜2026-12）と固定ページ 58 件（製品ページ 18 セット分を含む）。一覧は `data/wp-index.json` にある。
  - 出典: https://disneylorcana.com/wp-json/wp/v2/posts?per_page=100 （x-wp-total: 176）
- [official] 移行で抜け落ちた記事がある。2026-04-02 から 2026-06-23 の間の投稿は新サイトに 1 件もない。例: `news/2026/04/wilds-unknown-press-release`、`news/2026/04/books-announcement`、`news/2026/06/d23`。どれも検索インデックスには旧 URL で残っている。
  - conflict: 旧 `/en-US/news/2026/04/books-announcement` は検索結果に出るが、新サイトの API にはない。
- [official] `/de/news/` のトップ一覧は英語版と同じスラッグの記事（2026-03 以降）を並べている。新サイトでは言語版ごとに独自の物語記事はないとみられる（一覧は 1 ページ目だけ確認）。

### 旧ストーリーページ（すでに削除済み）のスラッグ一覧（検索インデックスで確認できたもの）
| スラッグ | タイトル | 対応セット | 備考 |
|---|---|---|---|
| /en-US/story | ストーリーのトップ（Illuminary の画像） | — | |
| /story/magic | "The First Chapter: The Story Begins"（en-US 版は "1. The First Chapter: The Story Begins"） | set:01 | en-GB 版は 2024-07-08、en-US 版は 2024-09-03 の日付 |
| /story/roar | "Rise Of The Floodborn: The Roar of Rushing Ink" | set:02 | 2024-09-03 |
| /story/ursula | "Ursula's Return"（en-GB） | set:04 | en-GB 版に小見出し "When Hope Rose Transformed" と "How Belle Became a Powerful Mystic" |
| /story/missing-piece-an-epilogue | "The Missing Piece - An Epilogue"（it-IT 版 "Il Pezzo Mancante - Epilogo" もある） | set:04 のエピローグ | en-GB 版は 2024-08-30 |
| /story/shimmering | "Shimmering Skies" | set:05 | en-US と en-GB で本文が食い違うという検索要約がある（未確認） |
| /story/mine | "Days and Knights of Peace" | set:05 | 2024-09-03 |
| /story/merlin | "A Vision of Discovery" | set:05 | 2024-09-03 |
| /story/basil | "The After Party – An Epilogue" | set:05 のエピローグ | |
| /story/azurite | （タイトル未確認）Mr. Smee の企みの予告、署名 "Disney Lorcana Narrative Team" | set:06 | 2024-09-26 |

- 出典: Web 検索の結果（2026-12-12）。本文は直接読めていない（web.archive.org は環境の許可がなく、到達できない）。

### 物語を含む公式記事（新サイトに現存するもの）
| 日付 | URL | 内容 |
|---|---|---|
| 2023-09-12 | /en/news/2023/09/s2-announcement/ | フラッドボーンの起源と、トリトンの三叉槍の流出 |
| 2023-12-05 | /en/news/2023/12/s3-announcement-1/ | インクランドの探索とロケーションカード |
| 2024-03-19 | /en/news/2024/03/announcement-march-20-2024/ | Ursula's Return と Deep Trouble |
| 2024-06-27 | /en/news/2024/06/s5-announcement/ | 祝祭 |
| 2024-11-13 | /en/news/2024/11/s6-announcement/ | 航海 |
| 2025-02-06 | /en/news/2025/02/2025-2-10_archazias-island-narrative/ | アーカジアと鍛冶場、二色インク |
| 2025-05-06 | /en/news/2025/05/2025-5_narrative/ | ジャファーによる王冠の再鍛造 |
| 2025-05-06 | /en/news/2025/05/2025-5_next-chapter/ | ジャファー編の完結の予告と Fabled |
| 2025-10-14〜23 | /en/news/2025/10/2025-10-gargoyles/ ほか Case File #1〜4 | Whispers の謎 |
| 2026-01-20 | /en/news/2026/01/2026-01-winterspell-press-release/ | エルサが蔓を凍らせる |
| 2026-02-17 | /en/news/2026/02/winterspell-whats-in-a-set/ | Winterspell の物語の要約 |
| 2026-06-23 | /en/news/2026/06/flood-ink-evolved/ | 蔓が洪水のインクを吸い、Vineling が生まれる |
| 2026-09-22 | /en/news/2026/09/disney-lorcana-trading-card-game-heads-to-hyperia-city/ | Hyperia City、Into the Inkdark、Cosmic Quest |
| 2026-09-24 | /en/news/2026/09/get-ready-for-some-city-living/ | Hyperia City の街 |
| 製品ページ | /en/product/<set>/ | 全セットの紹介文。Into the Inkdark と Cosmic Quest も含む |
| 製品ページ | /en/product/books/ | Collector's Guide 1–4 と 5–8 の物語あらすじ |

## 未確認・追加調査候補
- 旧 `/story/*` の本文全体。web.archive.org の許可が要る。代わりに wiki.mushureport.com の転載ページ（The_Missing_Piece_-_An_Epilogue など）を R4 に回すとよい。
- `/story/inklands` に相当する Into the Inklands の章ページは検索で見つからなかった。存在するかどうかも未確認。
- 2026-04〜06 の消えた記事（Wilds Unknown の物語、books-announcement、D23 のパネル情報）。
- `/fr/` `/it/` 版に独自の記事があるか（今回は `/de/` のトップ一覧だけ確認）。

## 使えた/使えなかった情報源・検索のコツ
- ◎ **WP REST API**（`/wp-json/wp/v2/posts?per_page=100&page=N&_fields=...`）。1 回で全文と日付を取れる。連続アクセスで 429 が返るので、数秒の間隔を空ける。
- ○ Web 検索の要約は旧 `/story/*` の存在確認とタイトル取得には効く。本文の細部は要約がまぜこぜになることがあり、当てにならない。
- × `site:disneylorcana.com/en-US/story` のようにパス付きで site 指定すると、ほぼ 0 件になる。`disneylorcana.com story <slug or title>` の形の方が当たる。
- × web.archive.org はこの環境の許可がないため、使えない。
