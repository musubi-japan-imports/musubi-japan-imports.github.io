# 穴・矛盾・次に調べること

_自動生成: `map/build.py` / kb スナップショット dda47bd 2026-12-12_

優先度: **P1** すぐ調べる（骨格・正史・矛盾） / **P2** 次のラウンド / **P3** 余裕があれば

## 考察と具体的な問い（手書き: map/gaps-notes.md）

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

## 自動検出

1. **P1** [本文未確認] 66 件のエンティティに注記「注: r3-media は検索要約経由で収集（ページ本文未確認）。本文確認が済むまで記述は暫定。」 — 一次ページ本文での確認が必要: `character:archazia`, `character:jafar`, `character:martin`, `character:mulan`, `character:pegasus`, `character:peter-pan`, `character:piglet`, `character:rayyan`, `character:shanzay`, `character:the-curator`, `character:ursula`, `character:venturo` …
2. **P1** [矛盾・未解決] `character:pegasus`: プロモカード名: 「Searching High and Low」（小売）/「Searching Far and Wide」（wiki）
3. **P1** [矛盾・未解決] `character:rayyan`: Pegasus カードのバージョン名が資料で食い違う（Searching High and Low / Searching Far and Wide）
4. **P1** [矛盾・未解決] `character:shanzay`: ファン記事の「Shayzan」（主要 Illumineer 3 人の 1 人）と同一人物の表記ゆれか未確認
5. **P1** [矛盾・未解決] `character:venturo`: 公式での確認なし
6. **P1** [矛盾・未解決] `concept:inkcaster`: 内容未収集（名称のみ）
7. **P1** [矛盾・未解決] `media:collectors-guide-sets-5-8`: 発売日: 正確な日付未確認（小売の 2026-02 表記のみ）
8. **P1** [矛盾・未解決] `media:collectors-guide-sets-9-13`: 収録セット: 公式/Asmodee は Fabled・Whispers in the Well・Winterspell・Attack of the Vine! を挙げ、Miniature Market は Attack of the Vine! の代わりに「Wilds Kingdom」（Wilds Unknown の誤記か）を挙げる。9–13 は 5 セットなので両方収録の可能性 [r3-media] ／ 収録 Illumineer's Quest が Great Hunny Rescue かは推定
9. **P1** [矛盾・未解決] `media:illumineer-tales`: 実在未確認（独立した裏付けなし）
10. **P1** [矛盾・未解決] `media:iq-great-hunny-rescue`: 発売日: 2026-10-02（多数説）/ 10-03 / 10-13 / 10-23
11. **P1** [矛盾・未解決] `media:iq-palace-heist`: プレイ人数: 1–2 人（小売）/ 最大 4 人（wiki）
12. **P1** [矛盾・未解決] `media:quest-of-wonders`: 形式: 版元=日記形式の物語本 / Fandom wiki=graphic novel / GameSpot=art book ／ プロモカード名: 小売「Pegasus – Searching High and Low」/ wiki「Pegasus - Searching Far and Wide」 ／ 語り手: 検索要約の一つは Shanzay 視点、wiki は Rayyan 視点。本文=Rayyan、余白注=Shanzay で両立と解釈可能（未確認） ／ 陰謀・裏切りの具体内容は未収集
13. **P1** [矛盾・未解決] `set:09-fabled`: セット番号は Collector's Guide Sets 9–13 の列挙順から付与（raw に番号の明示なし、要確認）
14. **P1** [矛盾・未解決] `set:10-whispers-in-the-well`: セット番号は Collector's Guide Sets 9–13 の列挙順から付与（raw に番号の明示なし、要確認）
15. **P1** [矛盾・未解決] `set:11-winterspell`: セット番号は Collector's Guide Sets 9–13 の列挙順から付与（raw に番号の明示なし、要確認）
16. **P1** [矛盾・未解決] `set:attack-of-the-vine`: セット番号未確定: r3-media は Attack of the Vine! を「Set12?」とし、Wilds Unknown の番号は不明。両者が Set12/13 のどちらかは要確認（ID は番号なしで暫定）
17. **P1** [矛盾・未解決] `set:wilds-unknown`: セット番号未確定: r3-media は Attack of the Vine! を「Set12?」とし、Wilds Unknown の番号は不明。両者が Set12/13 のどちらかは要確認（ID は番号なしで暫定）
18. **P2** [community のみ] `character:venturo` の根拠が community だけ。公式（disneylorcana.com の story/news、カード本文）で裏取りが必要。
19. **P2** [community のみ] `media:illumineer-tales` の根拠が community だけ。公式（disneylorcana.com の story/news、カード本文）で裏取りが必要。
20. **P2** [日本語名称] 日本語名が未確定: 59 件 — `character:archazia`, `character:jafar`, `character:martin`, `character:mulan`, `character:pegasus`, `character:peter-pan`, `character:piglet`, `character:rayyan`, `character:shanzay`, `character:the-curator`, `character:ursula`, `character:venturo`, `character:winnie-the-pooh`, `character:yen-sid`, `concept:entangled-glimmer` …
21. **P2** [網羅率] フレーバーテキスト が未収集のセット 14/14: `set:01-the-first-chapter`, `set:02-rise-of-the-floodborn`, `set:03-into-the-inklands`, `set:04-ursulas-return`, `set:05-shimmering-skies`, `set:06-azurite-sea`, `set:07-archazias-island`, `set:08-reign-of-jafar`, `set:09-fabled`, `set:10-whispers-in-the-well`, `set:11-winterspell`, `set:14-hyperia-city`, `set:attack-of-the-vine`, `set:wilds-unknown`
22. **P2** [網羅率] 日本語名称 が未収集のセット 11/14: `set:02-rise-of-the-floodborn`, `set:03-into-the-inklands`, `set:04-ursulas-return`, `set:05-shimmering-skies`, `set:07-archazias-island`, `set:08-reign-of-jafar`, `set:09-fabled`, `set:10-whispers-in-the-well`, `set:11-winterspell`, `set:14-hyperia-city`, `set:attack-of-the-vine`
23. **P3** [キャラ動機] 動機の記述が無いキャラ: 11 件 — `character:archazia`, `character:jafar`, `character:martin`, `character:mulan`, `character:pegasus`, `character:peter-pan`, `character:piglet`, `character:shanzay`, `character:venturo`, `character:winnie-the-pooh`, `character:yen-sid`
24. **P3** [初登場セット] first_appearance 未設定: 10 件 — `character:mulan`, `character:pegasus`, `character:peter-pan`, `character:piglet`, `character:venturo`, `character:winnie-the-pooh`, `character:yen-sid`, `concept:glimmer`, `event:d23-2026-lorcana-panel`, `event:epcot-festival-of-the-arts`
25. **P3** [孤立] どこにもつながっていないエンティティ: `event:epcot-festival-of-the-arts`, `media:companion-app`, `media:illumineer-tales`, `media:lorecast`, `media:quick-start-books`
26. **P3** [網羅率] キャラ動機 が未収集のセット 12/14: `set:02-rise-of-the-floodborn`, `set:03-into-the-inklands`, `set:05-shimmering-skies`, `set:06-azurite-sea`, `set:07-archazias-island`, `set:08-reign-of-jafar`, `set:09-fabled`, `set:10-whispers-in-the-well`, `set:11-winterspell`, `set:14-hyperia-city`, `set:attack-of-the-vine`, `set:wilds-unknown`
