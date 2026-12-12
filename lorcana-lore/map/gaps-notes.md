_Mapper の手書き分析（kb スナップショット 2026-12-12、r3-media を取り込んだ後。エンティティ 66 件）。下の「自動検出」の一覧と合わせて読む。_

### 全体の所見
- kb の全 66 件が r3-media 由来で、検索要約経由（ページ本文は未確認）。**official と付いていても、まだ本文で確かめていない。** 最初にやるべきは一次ページの本文を確認すること。
- 網羅が厚いのは「関連メディア」だけ。公式ストーリー本文・フレーバーテキスト・日本語名称はほぼ空（r1 / r2 / r4 待ち）。
- 物語の骨格はこう読める: Curator と Great Illuminary（Set1）→ Martin が lorebook を開けてインクの洪水と Floodborn（Set2）→ Ursula と entangled glimmers（Set4、1 年目の山場）→ Archazia の島（Set7）→ Jafar と Hexwell Crown（Set8）→ the Vine のアーク（Attack of the Vine!）→ Hyperia City（Set14）。**Set3・5・6・9・10・11 と Wilds Unknown は、物語上の要点が空。**
- kb/timeline.md の A 表は、先頭 9 行が B（物語内の出来事順）の列構成になっている（列数が合わない）。保管セッションに整形を依頼する。

### 優先度つきの問い（上位 10）
| # | 優先 | 問い | 当たる情報源 | 検索クエリ案 |
|---|---|---|---|---|
| 1 | P1 | Set3・5・6・9・10・11・Wilds Unknown の公式ストーリー（narrative 記事・story 章）は何か | disneylorcana.com/en-US/story の各章、/news の narrative 記事、files.disneylorcana.com の Player's Guide PDF | `site:disneylorcana.com narrative "Into the Inklands"` / `site:disneylorcana.com "Shimmering Skies" story` / `site:disneylorcana.com news "Whispers in the Well"` / `"Fabled" Lorcana narrative` |
| 2 | P1 | Set9〜14 の正式な番号。Wilds Unknown と Attack of the Vine! はどちらが Set12 でどちらが Set13 か。Set12・13 の kb エントリが無い | 公式のリリース告知、Collector's Guide Sets 9–13 の商品ページ、Ravensburger のプレスリリース | `"Set 12" Lorcana "Wilds Unknown"` / `"Set 13" Lorcana "Attack of the Vine"` / `site:ravensburger.us Lorcana set 12` |
| 3 | P1 | 英語版の各セットの発売日（kb にはほぼ無い） | 公式 news、Ravensburger のプレスリリース、ICv2 | `site:icv2.com "Disney Lorcana" release date set` / `site:disneylorcana.com "available" "Rise of the Floodborn"` |
| 4 | P1 | Quest of Wonders の形式（物語本／graphic novel／art book）、語り手（Rayyan か Shanzay か）、「陰謀と裏切り」の中身 | 版元の商品ページ、Amazon の内容紹介、公式 news、レビュー記事 | `"Quest of Wonders" "Illumineer's Lorebook" review` / `"Quest of Wonders" Rayyan Shanzay` / `"Quest of Wonders" Lorcana betrayal` |
| 5 | P1 | Venturo（根拠は community だけ）と Shanzay／「Shayzan」の表記ゆれの確定 | 公式カード DB、公式 news、Quest of Wonders の公式説明 | `"Venturo" site:disneylorcana.com` / `"Shanzay" OR "Shayzan" Lorcana Illumineer` |
| 6 | P1 | Inkcaster は何か（kb には名前しかない） | 公式 news、デジタル版／D23 2026 の告知 | `"Inkcaster" Lorcana` / `site:disneylorcana.com Inkcaster` |
| 7 | P2 | Pegasus のプロモカード名（Searching High and Low か Searching Far and Wide か） | 公式カード DB（カード本体の画像）、Lorcast／dreamborn 等のカード DB | `"Pegasus" "Searching High and Low" Lorcana` / `"Pegasus" "Searching Far and Wide"` |
| 8 | P2 | 各セットの日本語公式名と主要キャラ・概念の日本語表記（59 件が未確定） | takaratomy.co.jp の公式日本語サイト、日本語版のカードリスト、電撃オンライン | `site:takaratomy.co.jp ロルカナ` / `ロルカナ 日本語版 第2弾 セット名` / `ロルカナ フラッドボーン イルミニア 用語` |
| 9 | P2 | ストーリー性のあるカードのフレーバーテキスト（全セットで 0 件） | 公式カード DB、dreamborn.ink、lorcana.gg、Mushu Report wiki のカードページ | `site:wiki.mushureport.com flavor text <カード名>` / `Lorcana "flavor text" Rise of the Floodborn lore` |
| 10 | P2 | Great Hunny Rescue の発売日（10/02・03・13・23 の 4 説）と、Collector's Guide 9–13 が収録する Illumineer's Quest | 公式 news、Ravensburger の商品ページ | `"Great Hunny Rescue" release date site:disneylorcana.com` / `"Collector's Guide" "Sets 9-13" contents` |

### P3（余裕があれば）
- 「Illumineer Tales」動画シリーズは実在するか（根拠は community だけ）。公式 YouTube の再生リストを確認する。
- 動機の記述が無いキャラ 11 件（Archazia、Jafar、Martin、Mulan、Pegasus、Peter Pan、Piglet、Shanzay、Venturo、Winnie the Pooh、Yen Sid）。first_appearance が未設定のエンティティ 10 件。
- 孤立しているエンティティ（Lorecast、Companion App、Quick Start Books、EPCOT Festival of the Arts、Illumineer Tales）が、どのセットやキャラとつながるか。
- Lorecast（公式ポッドキャスト、shows.acast.com）の物語回の一覧は、ストーリーの一次情報になりうる。
