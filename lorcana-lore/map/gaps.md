# 穴・矛盾・次に調べること

_自動生成: `map/build.py` / kb スナップショット ba94278 2026-12-12_

優先度: **P1** すぐ調べる（骨格・正史・矛盾） / **P2** 次のラウンド / **P3** 余裕があれば

## 考察と具体的な問い（手書き: map/gaps-notes.md）

_Mapper の手書き分析（kb スナップショット: archive bedb70b、r2（全件精読の補遺）・r3・r4 を取り込んだ後。エンティティ 148 件）。下の「自動検出」の一覧と合わせて読む。_

### 全体の所見
- **前回から解決したこと:** セット番号（Wilds Unknown=12 / Attack of the Vine!=13）。フレーバーテキストが Set1〜14 で揃った（r2、公式カードカタログ由来で本文確認済み）。物語内の出来事順（timeline B 表 0〜13）。Martin は Illumineer で確定（r2 が自ら訂正）。Set14 は Port Authority・Cordelia・Khan Industries などで物語の要点が入った。
- **物語の骨格（kb/timeline.md B 表）:** Curator が大イルミナを建てる → Illumineer の召喚（Set1）→ Martin が lorebook を開けて洪水と Floodborn（Set2）→ インクランド探索（Set3）→ Ursula と Hexwell Crown（Set4）→ Chromicons で修復（Set5）→ アズライト海（Set6）→ Archazia の島と Coils（Set7）→ Jafar の治世（Set8）→ Whispers と研究室（Set10）→ Vine と凍結（Set11）→ Vine の拡大と Amazu（Set12）→ Vine アーク完結（Set13）→ Hyperia City（Set14）。
- **B 表で抜けている所:** Set9（Fabled）の物語上の出来事が無い。
- **一番大きな穴は公式ストーリー本文**（r1 がまだ届いていない）。official_story は全セット partial で、full が 1 つも無い。カードの断片はそろったが、公式 story ページ・narrative 記事の本文による骨格の裏付けが無い。
- **検索要約経由で本文が未確認のもの:** r3 由来 66 件、r4 由来 19 件。

### 優先度つきの問い（上位 10）
| # | 優先 | 問い | 当たる情報源 | 検索クエリ案 |
|---|---|---|---|---|
| 1 | P1 | 公式 story 章と narrative 記事の本文で、timeline B 表 0〜13 の骨格を裏付ける。official_story を full にできるセットはどれか | disneylorcana.com/en-US/story（magic / roar / shimmering 等の章）、/news の narrative 記事、Player's Guide PDF（files.disneylorcana.com） | `site:disneylorcana.com/en-US/story` / `site:disneylorcana.com news narrative 2024` / `site:files.disneylorcana.com players guide` |
| 2 | P2 | Set9 Fabled は再録が中心（timeline A 表）。新しい物語要素があるのか、まったく無いのかを確かめる | Fabled の公式発表記事、新規カード一覧 | `site:disneylorcana.com Fabled reprint new cards story` |
| 3 | P1 | Archazia の正体。公式カードでは巨大なフクロウ、wiki では第一世代 Illumineer で「砂時計に閉じ込められる」（secondary）。両立するのか。短編「Encountering Archazia」に答えがあるか | Set6・7 のカード本文、Quest of Wonders の公式説明、Set7 の narrative 記事 | `Archazia owl Illumineer Lorcana` / `site:disneylorcana.com Archazia` |
| 4 | P1 | Curator と最初の Illumineers の正体・過去・失踪理由（r4 open mysteries #1, #2）。建設と失踪は secondary にとどまる | ルールマニュアル（official）、Lorecast の物語回、Set10 の研究室関連カード | `Lorcana Curator disappeared first Illumineers` / `Lorecast Curator story` |
| 5 | P1 | 英語版の各セット発売日（ほぼ全部が未収集） | 公式 news、Ravensburger のプレスリリース、ICv2 | `site:icv2.com "Disney Lorcana" release date` / `site:ravensburger.us Lorcana release` |
| 6 | P1 | the Vine の初出は Set10（二次情報）か Set11（カード）か。Whispers in the Well の時点で Vine は示唆されているか | Set10 の narrative 記事・公式動画、Set10 カード全文 | `"Whispers in the Well" Lorcana Vine story` |
| 7 | P2 | Martin・Shanzay・Venturo の 3 人の役割と、Venturo の公式な扱い（Martin が Illumineer であることは確定済み） | 公式 story、Set7 の Coils 関連カード、ルールブック | `Lorcana Martin Shanzay Venturo Illumineers` / `"Venturo" site:disneylorcana.com` |
| 8 | P2 | 日本語の公式表記を確定する。大イルミナ／グレート・イルミナリー、シャンザイ／シャンサイ、ヴェンチュロ／ヴェンチューロ、Chromicon・Hexwell Crown のカタカナ、Hana・Amazu の和名。日本語名が無いエンティティは約 70 件 | takaratomy.co.jp の公式サイト（disneylorcana.jp は運営者が未確認）、日本語版のカードテキスト | `site:takaratomy.co.jp ロルカナ 大イルミナ` / `ロルカナ クロミコン` / `ロルカナ ヘックスウェル` |
| 9 | P2 | Quest of Wonders の形式・語り手・陰謀の中身。Inkcaster が物語上で何を指すか | 版元の商品ページ、レビュー、ルールブックの用語集 | `"Quest of Wonders" review Rayyan` / `Lorcana inkcaster lore meaning` |
| 10 | P2 | Set14 Hyperia City の公式ストーリー本文（カード断片だけで、関連メディアは 0 件）、Gateway（g1）の位置づけ | Set14 の narrative 記事、D23 2026 パネルの記事 | `"Hyperia City" Lorcana narrative Port Authority` / `Lorcana Gateway set story` |

### 新しく入った問い（archive bedb70b）
- P1 the Council（悪役の評議会、Set12 初出）の正体と構成員。Set14 の Prophetic Vision の伏線とどうつながるか。クエリ案: `Lorcana "the Council" villains Wilds Unknown` / `Lorcana villain council lore`
- P2 悪役のルール（Rules of Villainy）の欠番 3・7・10・11 番。全カードの精読で番号を埋める。クエリ案: `Lorcana "Rule #3" villain flavor text`
- P2 Set10 でのアリエルの異変は何か。行方不明の人魚（Set3）の結末。
- P3 Beast's Castle の花の伏線の回収先。

### 前回入った問い（archive 946a5dc）
- P2 Collector's Guide の短編 5 本（A Fantastic Discovery、Adventures on the Horizon、Encountering Archazia、The Mole and the Street Rat、The Vanishing Act）のあらすじと、どのセットの物語に当たるか。2 本は掲載媒体（公式サイトか Collector's Guide か）が矛盾している。クエリ案: `site:disneylorcana.com "The Vanishing Act"` / `Lorcana short story "A Fantastic Discovery"`
- P2 Palace Heist の王冠は Reforged Crown か Hexwell Crown か（同じ物の別名か、Set7 で復元された王冠か）。

### P3（余裕があれば）
- 動機の記述があるキャラは Ursula・Jafar・Rayyan・Curator の 4 件だけ。ほかの 24 件は空。
- 日本語版と英語版でフレーバーが異なる例（Lantern）がある。ほかにも日本語版独自のフレーバーがないか調べる。
- 孤立しているエンティティ（Elsa、Maleficent、Mickey、Queen of Hearts、Lorecast、Companion App など）がどのセットとつながるか（first_appearance を埋める）。
- 「Illumineer Tales」動画シリーズは実在するか（根拠は community だけ）。

## 自動検出

1. **P1** [出典なし] `character:mr-smee` に出典 URL が無い（PROTOCOL 違反）。
2. **P1** [本文未確認] 66 件のエンティティに注記「注: r3-media は検索要約経由で収集（ページ本文未確認）。本文確認が済むまで記述は暫定。」 — 一次ページ本文での確認が必要: `character:archazia`, `character:jafar`, `character:martin`, `character:mulan`, `character:pegasus`, `character:peter-pan`, `character:piglet`, `character:rayyan`, `character:shanzay`, `character:the-curator`, `character:ursula`, `character:venturo` …
3. **P1** [本文未確認] 21 件のエンティティに注記「注: r4-community-ja は検索抜粋経由（ページ本文未確認）。」 — 一次ページ本文での確認が必要: `character:belle`, `character:elsa`, `character:hana`, `character:merlin`, `character:minnie-mouse`, `character:mr-smee`, `concept:chromicon`, `concept:coil`, `concept:dreamborn`, `concept:hexwell`, `concept:ink-colors`, `concept:ink` …
4. **P1** [矛盾・未解決] `character:archazia`: 正体: 公式カード=巨大なフクロウ（she）/ 二次（mushureport）=第一世代 Illumineer。両立する可能性あり（Illumineer がフクロウの姿）だが未確認 ／ r2 の索引ラベル「巨大フクロウの創造者」は不正確の可能性（カードは Archazia 自身を giant owl と書く）
5. **P1** [矛盾・未解決] `character:pegasus`: プロモカード名: 「Searching High and Low」（小売）/「Searching Far and Wide」（wiki）
6. **P1** [矛盾・未解決] `character:rayyan`: Pegasus カードのバージョン名が資料で食い違う（Searching High and Low / Searching Far and Wide）
7. **P1** [矛盾・未解決] `character:shanzay`: 日本語表記: タカラトミー「シャンザイ」/ disneylorcana.jp「シャンサイ」/ r2 の独自音写「シャンゼイ」（公式訳ではない） ／ 英語綴り: Shanzay / Shayzan（community 報告）
8. **P1** [矛盾・未解決] `character:the-curator`: 性格付け: mushureport「物語の断片に最初に手を伸ばした者」/ thegamer「ほとんど何もわかっていない謎の魔術師」 ／ 正体・過去・失踪理由は未解決（r4 open mysteries #1, #2）
9. **P1** [矛盾・未解決] `character:venturo`: 日本語表記: タカラトミー「ヴェンチュロ」/ disneylorcana.jp「ヴェンチューロ」
10. **P1** [矛盾・未解決] `concept:floodborn`: 起源: 公式は大イルミナの洪水 / ファン説「製図板にインクがこぼれて生まれた」[community]（公式と矛盾）
11. **P1** [矛盾・未解決] `concept:ink-drops`: ジオード＝インクドロップの原料は r2 の推定（カードは両者を並べて語るのみ）
12. **P1** [矛盾・未解決] `concept:lorebook`: Judy Hopps のフレーバー: set2 "that locked lorebook" / set9 再録 "the locked lorebook"（意味差なし）
13. **P1** [矛盾・未解決] `concept:reforged-crown`: 名称: カード="The Reforged Crown" / 報道="Hexwell Crown"（Palace Heist の争奪対象）。同一物の再鍛造版と推定（未確認）
14. **P1** [矛盾・未解決] `concept:villain-council`: 「the Council」の正体・構成員は未解決
15. **P1** [矛盾・未解決] `event:missing-mermaid`: 行方不明の人魚の正体・結末は未確認
16. **P1** [矛盾・未解決] `faction:the-vine`: 初出: r4 の二次情報は Whispers in the Well（Set10）で露見とするが、r2 のカード言及は Set11 から（Set10 カードには vine 語なし）
17. **P1** [矛盾・未解決] `location:great-illuminary`: 日本語表記: タカラトミー公式「大イルミナ」/ disneylorcana.jp（運営者未確認）「グレート・イルミナリー」 ／ Set2 リーク記事の "Great Illusionary" は誤記
18. **P1** [矛盾・未解決] `location:heart-of-the-vine`: 「The Heart of the Vine」「The Search for Piglet」が報酬パック名かシナリオ名か未確認
19. **P1** [矛盾・未解決] `location:vine-entrance`: Set13 の Vine Entrance – Ominous Passageway と同一かは推定
20. **P1** [矛盾・未解決] `media:collectors-guide-sets-5-8`: 発売日: 正確な日付未確認（小売の 2026-02 表記のみ）
21. **P1** [矛盾・未解決] `media:collectors-guide-sets-9-13`: 収録セット: 公式/Asmodee は Fabled・Whispers in the Well・Winterspell・Attack of the Vine! を挙げ、Miniature Market は Attack of the Vine! の代わりに「Wilds Kingdom」（Wilds Unknown の誤記か）を挙げる。9–13 は 5 セットなので両方収録の可能性 [r3-media] ／ 収録 Illumineer's Quest が Great Hunny Rescue かは推定
22. **P1** [矛盾・未解決] `media:illumineer-tales`: 実在未確認（独立した裏付けなし）
23. **P1** [矛盾・未解決] `media:iq-great-hunny-rescue`: 発売日: 2026-10-02（多数説、Lorcast の released_at も 10-02）/ 10-03 / 10-13 / 10-23 ／ r3 は「全 37 枚」を "Rescued from the X" 系と読める記述をしたが、r2 によれば該当は 4 枚（37 はセット全体）
24. **P1** [矛盾・未解決] `media:iq-palace-heist`: プレイ人数: 1–2 人（小売）/ 最大 4 人（wiki） ／ 争奪対象の名称: カード "The Reforged Crown" / 報道 "Hexwell Crown"
25. **P1** [矛盾・未解決] `media:official-short-stories`: "A Fantastic Discovery" と "Adventures on the Horizon" が公式サイト掲載か Collector's Guide 書き下ろしか不一致
26. **P1** [矛盾・未解決] `media:quest-of-wonders`: 形式: 版元=日記形式の物語本 / Fandom wiki=graphic novel / GameSpot=art book ／ プロモカード名: 小売「Pegasus – Searching High and Low」/ wiki「Pegasus - Searching Far and Wide」 ／ 語り手: 検索要約の一つは Shanzay 視点、wiki は Rayyan 視点。本文=Rayyan、余白注=Shanzay で両立と解釈可能（未確認） ／ 陰謀・裏切りの具体内容は未収集
27. **P1** [矛盾・未解決] `media:short-story-a-fantastic-discovery`: 掲載媒体: 公式サイト掲載の短編（wiki の Storylore 一覧、r3 先行ファイル）か Collector's Guide Sets 1–4 の書き下ろし（wiki の Guide ページ）か不一致
28. **P1** [矛盾・未解決] `media:short-story-adventures-on-the-horizon`: 掲載媒体: 公式サイト掲載の短編（wiki の Storylore 一覧、r3 先行ファイル）か Collector's Guide Sets 1–4 の書き下ろし（wiki の Guide ページ）か不一致
29. **P1** [矛盾・未解決] `set:01-the-first-chapter`: Lantern（set1 #33 / Gateway 再録）: 英語フレーバー "Lanterns fill the sky on one special night…" に対し日本語版はラプンツェルの台詞『この光は…毎年私の誕生日に現れるのよ…』。日本語版独自フレーバーの可能性（要現物確認）
30. **P1** [矛盾・未解決] `set:13-attack-of-the-vine`: 日本語版発売日: 2026-07-17（複数の二次情報）/ タカラトミーモール一覧の「2026年11月24日から順次お届け」（再販配送日と推定）
31. **P1** [矛盾・未解決] `set:14-hyperia-city`: 和名: 一部販売ページで「ハイベリアシティ」と誤記。公式は「ハイペリアシティ」
32. **P2** [community のみ] `media:illumineer-tales` の根拠が community だけ。公式（disneylorcana.com の story/news、カード本文）で裏取りが必要。
33. **P2** [日本語名称] 日本語名が未確定: 105 件 — `character:amazu`, `character:basil`, `character:belle`, `character:cordelia`, `character:elsa`, `character:hades`, `character:hana`, `character:judy-hopps`, `character:maleficent`, `character:merlin`, `character:mickey-mouse`, `character:minnie-mouse`, `character:mirabel-madrigal`, `character:mr-smee`, `character:pegasus` …
34. **P2** [網羅率] 日本語名称 が未収集のセット 1/15: `set:g1-gateway`
35. **P3** [キャラ動機] 動機の記述が無いキャラ: 26 件 — `character:amazu`, `character:archazia`, `character:basil`, `character:belle`, `character:cordelia`, `character:elsa`, `character:hades`, `character:hana`, `character:judy-hopps`, `character:maleficent`, `character:martin`, `character:merlin`, `character:mickey-mouse`, `character:minnie-mouse`, `character:mirabel-madrigal` …
36. **P3** [出典の経路] 44 件のエンティティに注記「注: r2-card-flavor は公式アプリのカードカタログ（GitHub ミラー, 2026-07-12 スナップショット）から取得。」 — 一次ページ本文での確認が必要: `character:amazu`, `character:basil`, `character:cordelia`, `character:hades`, `character:judy-hopps`, `character:maleficent`, `character:mirabel-madrigal`, `character:queen-of-hearts`, `character:shere-khan`, `concept:hunnymancy`, `concept:ink-amplifier`, `concept:inkrunner` …
37. **P3** [出典の経路] 1 件のエンティティに注記「注: 解決済み: r2 は当初 Martin を Floodborn と分類したが、set14 #4 "Martin the Illumineer" により r」 — 一次ページ本文での確認が必要: `character:martin`
38. **P3** [初登場セット] first_appearance 未設定: 14 件 — `character:elsa`, `character:hades`, `character:maleficent`, `character:mickey-mouse`, `character:mulan`, `character:pegasus`, `character:peter-pan`, `character:piglet`, `character:queen-of-hearts`, `character:winnie-the-pooh`, `character:yen-sid`, `concept:glimmer`, `event:d23-2026-lorcana-panel`, `event:epcot-festival-of-the-arts`
39. **P3** [孤立] どこにもつながっていないエンティティ: `character:mickey-mouse`, `event:epcot-festival-of-the-arts`, `media:companion-app`, `media:illumineer-tales`, `media:lorecast`, `media:quick-start-books`, `set:g1-gateway`
40. **P3** [網羅率] 関連メディア が未収集のセット 1/15: `set:g1-gateway`
41. **P3** [網羅率] キャラ動機 が未収集のセット 11/15: `set:02-rise-of-the-floodborn`, `set:03-into-the-inklands`, `set:05-shimmering-skies`, `set:06-azurite-sea`, `set:07-archazias-island`, `set:09-fabled`, `set:11-winterspell`, `set:12-wilds-unknown`, `set:13-attack-of-the-vine`, `set:14-hyperia-city`, `set:g1-gateway`
