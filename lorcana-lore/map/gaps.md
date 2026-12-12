# 穴・矛盾・次に調べること

_自動生成: `map/build.py` / kb スナップショット 71fc046 2026-12-12_

優先度: **P1** すぐ調べる（骨格・正史・矛盾） / **P2** 次のラウンド / **P3** 余裕があれば

## 考察と具体的な問い（手書き: map/gaps-notes.md）

_Mapper の手書き分析（kb スナップショット: archive bb10f22、r2・r3・r4 を取り込んだ後。エンティティ 109 件）。下の「自動検出」の一覧と合わせて読む。_

### 全体の所見
- **前回から解決したこと:** セット番号（Wilds Unknown=12 / Attack of the Vine!=13）。フレーバーテキストが Set1〜13 で揃った（r2、公式カードカタログ由来で本文確認済み）。物語内の出来事順（timeline B 表 0〜13）。
- **物語の骨格（kb/timeline.md B 表）:** Curator が大イルミナを建てる → Illumineer の召喚（Set1）→ Martin が lorebook を開けて洪水と Floodborn（Set2）→ インクランド探索（Set3）→ Ursula と Hexwell Crown（Set4）→ Chromicons で修復（Set5）→ アズライト海（Set6）→ Archazia の島と Coils（Set7）→ Jafar の治世（Set8）→ Whispers と研究室（Set10）→ Vine と凍結（Set11）→ Vine の拡大と Amazu（Set12）→ Vine アーク完結（Set13）→ Hyperia City（Set14）。
- **B 表で抜けている所:** Set9（Fabled）の物語上の出来事が無い。Set14 は「新たな謎の開始（予想）」だけで community 扱い。
- **一番大きな穴は公式ストーリー本文**（r1 がまだ届いていない）。official_story は全セット partial で、full が 1 つも無い。カードの断片はそろったが、公式 story ページ・narrative 記事の本文による骨格の裏付けが無い。
- **検索要約経由で本文が未確認のもの:** r3 由来 66 件、r4 由来 19 件。

### 優先度つきの問い（上位 10）
| # | 優先 | 問い | 当たる情報源 | 検索クエリ案 |
|---|---|---|---|---|
| 1 | P1 | 公式 story 章と narrative 記事の本文で、timeline B 表 0〜13 の骨格を裏付ける。official_story を full にできるセットはどれか | disneylorcana.com/en-US/story（magic / roar / shimmering 等の章）、/news の narrative 記事、Player's Guide PDF（files.disneylorcana.com） | `site:disneylorcana.com/en-US/story` / `site:disneylorcana.com news narrative 2024` / `site:files.disneylorcana.com players guide` |
| 2 | P1 | Set9 Fabled の物語上の出来事は何か（B 表に行が無く、紐づくエンティティも 1 件） | Fabled の narrative 記事、Fabled カードのフレーバー（r2 の追加抽出） | `site:disneylorcana.com Fabled narrative` / `Lorcana Fabled story Illumineers` |
| 3 | P1 | Archazia の正体。公式カードでは巨大なフクロウ、wiki では第一世代 Illumineer。両立するのか | Set6・7 のカード本文、Quest of Wonders の公式説明、Set7 の narrative 記事 | `Archazia owl Illumineer Lorcana` / `site:disneylorcana.com Archazia` |
| 4 | P1 | Curator と最初の Illumineers の正体・過去・失踪理由（r4 open mysteries #1, #2）。建設と失踪は secondary にとどまる | ルールマニュアル（official）、Lorecast の物語回、Set10 の研究室関連カード | `Lorcana Curator disappeared first Illumineers` / `Lorecast Curator story` |
| 5 | P1 | 英語版の各セット発売日（ほぼ全部が未収集） | 公式 news、Ravensburger のプレスリリース、ICv2 | `site:icv2.com "Disney Lorcana" release date` / `site:ravensburger.us Lorcana release` |
| 6 | P1 | the Vine の初出は Set10（二次情報）か Set11（カード）か。Whispers in the Well の時点で Vine は示唆されているか | Set10 の narrative 記事・公式動画、Set10 カード全文 | `"Whispers in the Well" Lorcana Vine story` |
| 7 | P1 | Martin の位置づけ（r2 は Floodborn と分類し、公式資料では lorebook を開けた Illumineer）。Martin・Shanzay・Venturo の 3 人の役割と、Venturo の公式な扱い | 公式 story、Set7 の Coils 関連カード、ルールブック | `Lorcana Martin Shanzay Venturo Illumineers` / `"Venturo" site:disneylorcana.com` |
| 8 | P2 | 日本語の公式表記を確定する。大イルミナ／グレート・イルミナリー、シャンザイ／シャンサイ、ヴェンチュロ／ヴェンチューロ、Chromicon・Hexwell Crown のカタカナ、Hana・Amazu の和名。日本語名が無いエンティティは約 70 件 | takaratomy.co.jp の公式サイト（disneylorcana.jp は運営者が未確認）、日本語版のカードテキスト | `site:takaratomy.co.jp ロルカナ 大イルミナ` / `ロルカナ クロミコン` / `ロルカナ ヘックスウェル` |
| 9 | P2 | Quest of Wonders の形式・語り手・陰謀の中身。Inkcaster が物語上で何を指すか | 版元の商品ページ、レビュー、ルールブックの用語集 | `"Quest of Wonders" review Rayyan` / `Lorcana inkcaster lore meaning` |
| 10 | P2 | Set14 Hyperia City のフレーバーと物語（「新たな謎」は予想の段階）、Gateway（g1）の位置づけ | 公式カードカタログの次のスナップショット、D23 2026 パネルの記事 | `"Hyperia City" Lorcana story` / `Lorcana Gateway set story` |

### P3（余裕があれば）
- 動機の記述があるキャラは Ursula・Jafar・Rayyan・Curator の 4 件だけ。ほかの 24 件は空。
- 日本語版と英語版でフレーバーが異なる例（Lantern）がある。ほかにも日本語版独自のフレーバーがないか調べる。
- 孤立しているエンティティ（Elsa、Maleficent、Mickey、Queen of Hearts、Lorecast、Companion App など）がどのセットとつながるか（first_appearance を埋める）。
- 「Illumineer Tales」動画シリーズは実在するか（根拠は community だけ）。

## 自動検出

1. **P1** [出典なし] `character:merlin` に出典 URL が無い（PROTOCOL 違反）。
2. **P1** [出典なし] `character:mr-smee` に出典 URL が無い（PROTOCOL 違反）。
3. **P1** [出典なし] `concept:story-star` に出典 URL が無い（PROTOCOL 違反）。
4. **P1** [本文未確認] 66 件のエンティティに注記「注: r3-media は検索要約経由で収集（ページ本文未確認）。本文確認が済むまで記述は暫定。」 — 一次ページ本文での確認が必要: `character:archazia`, `character:jafar`, `character:martin`, `character:mulan`, `character:pegasus`, `character:peter-pan`, `character:piglet`, `character:rayyan`, `character:shanzay`, `character:the-curator`, `character:ursula`, `character:venturo` …
5. **P1** [本文未確認] 19 件のエンティティに注記「注: r4-community-ja は検索抜粋経由（ページ本文未確認）。」 — 一次ページ本文での確認が必要: `character:belle`, `character:elsa`, `character:hana`, `character:merlin`, `character:minnie-mouse`, `character:mr-smee`, `concept:chromicon`, `concept:coil`, `concept:hexwell`, `concept:ink-colors`, `concept:ink`, `concept:mixed-ink` …
6. **P1** [矛盾・未解決] `character:archazia`: 正体: 公式カード=巨大なフクロウ（she）/ 二次（mushureport）=第一世代 Illumineer。両立する可能性あり（Illumineer がフクロウの姿）だが未確認 ／ r2 の索引ラベル「巨大フクロウの創造者」は不正確の可能性（カードは Archazia 自身を giant owl と書く）
7. **P1** [矛盾・未解決] `character:martin`: r2 は Martin を「フラッドボーン」と分類したが、根拠は Alan-a-Dale のフレーバー（Floodborn の友に贈る歌の題名）のみ。r3/r4 の公式資料では Martin は lorebook を開けた Illumineer。保管側は Illumineer として扱い、r2 の分類は解釈ゆれとして記録
8. **P1** [矛盾・未解決] `character:pegasus`: プロモカード名: 「Searching High and Low」（小売）/「Searching Far and Wide」（wiki）
9. **P1** [矛盾・未解決] `character:rayyan`: Pegasus カードのバージョン名が資料で食い違う（Searching High and Low / Searching Far and Wide）
10. **P1** [矛盾・未解決] `character:shanzay`: 日本語表記: タカラトミー「シャンザイ」/ disneylorcana.jp「シャンサイ」/ r2 の独自音写「シャンゼイ」（公式訳ではない） ／ 英語綴り: Shanzay / Shayzan（community 報告）
11. **P1** [矛盾・未解決] `character:the-curator`: 性格付け: mushureport「物語の断片に最初に手を伸ばした者」/ thegamer「ほとんど何もわかっていない謎の魔術師」 ／ 正体・過去・失踪理由は未解決（r4 open mysteries #1, #2）
12. **P1** [矛盾・未解決] `character:venturo`: 日本語表記: タカラトミー「ヴェンチュロ」/ disneylorcana.jp「ヴェンチューロ」
13. **P1** [矛盾・未解決] `concept:floodborn`: 起源: 公式は大イルミナの洪水 / ファン説「製図板にインクがこぼれて生まれた」[community]（公式と矛盾）
14. **P1** [矛盾・未解決] `concept:lorebook`: Judy Hopps のフレーバー: set2 "that locked lorebook" / set9 再録 "the locked lorebook"（意味差なし）
15. **P1** [矛盾・未解決] `faction:the-vine`: 初出: r4 の二次情報は Whispers in the Well（Set10）で露見とするが、r2 のカード言及は Set11 から（Set10 カードには vine 語なし）
16. **P1** [矛盾・未解決] `location:great-illuminary`: 日本語表記: タカラトミー公式「大イルミナ」/ disneylorcana.jp（運営者未確認）「グレート・イルミナリー」 ／ Set2 リーク記事の "Great Illusionary" は誤記
17. **P1** [矛盾・未解決] `media:collectors-guide-sets-5-8`: 発売日: 正確な日付未確認（小売の 2026-02 表記のみ）
18. **P1** [矛盾・未解決] `media:collectors-guide-sets-9-13`: 収録セット: 公式/Asmodee は Fabled・Whispers in the Well・Winterspell・Attack of the Vine! を挙げ、Miniature Market は Attack of the Vine! の代わりに「Wilds Kingdom」（Wilds Unknown の誤記か）を挙げる。9–13 は 5 セットなので両方収録の可能性 [r3-media] ／ 収録 Illumineer's Quest が Great Hunny Rescue かは推定
19. **P1** [矛盾・未解決] `media:illumineer-tales`: 実在未確認（独立した裏付けなし）
20. **P1** [矛盾・未解決] `media:iq-great-hunny-rescue`: 発売日: 2026-10-02（多数説）/ 10-03 / 10-13 / 10-23
21. **P1** [矛盾・未解決] `media:iq-palace-heist`: プレイ人数: 1–2 人（小売）/ 最大 4 人（wiki）
22. **P1** [矛盾・未解決] `media:quest-of-wonders`: 形式: 版元=日記形式の物語本 / Fandom wiki=graphic novel / GameSpot=art book ／ プロモカード名: 小売「Pegasus – Searching High and Low」/ wiki「Pegasus - Searching Far and Wide」 ／ 語り手: 検索要約の一つは Shanzay 視点、wiki は Rayyan 視点。本文=Rayyan、余白注=Shanzay で両立と解釈可能（未確認） ／ 陰謀・裏切りの具体内容は未収集
23. **P1** [矛盾・未解決] `set:01-the-first-chapter`: Lantern（set1 #33 / Gateway 再録）: 英語フレーバー "Lanterns fill the sky on one special night…" に対し日本語版はラプンツェルの台詞『この光は…毎年私の誕生日に現れるのよ…』。日本語版独自フレーバーの可能性（要現物確認）
24. **P1** [矛盾・未解決] `set:12-wilds-unknown`: 解決済み: r3-media は Attack of the Vine! を「Set12?」としたが、公式カードカタログ（r2）と日本語版カード番号（r4）で Wilds Unknown=12 / Attack of the Vine!=13 と確定
25. **P1** [矛盾・未解決] `set:13-attack-of-the-vine`: 解決済み: r3-media は Attack of the Vine! を「Set12?」としたが、公式カードカタログ（r2）と日本語版カード番号（r4）で Wilds Unknown=12 / Attack of the Vine!=13 と確定 ／ 日本語版発売日: 2026-07-17（複数の二次情報）/ タカラトミーモール一覧の「2026年11月24日から順次お届け」（再販配送日と推定）
26. **P1** [矛盾・未解決] `set:14-hyperia-city`: 和名: 一部販売ページで「ハイベリアシティ」と誤記。公式は「ハイペリアシティ」
27. **P2** [community のみ] `media:illumineer-tales` の根拠が community だけ。公式（disneylorcana.com の story/news、カード本文）で裏取りが必要。
28. **P2** [日本語名称] 日本語名が未確定: 70 件 — `character:amazu`, `character:basil`, `character:belle`, `character:elsa`, `character:hades`, `character:hana`, `character:judy-hopps`, `character:maleficent`, `character:merlin`, `character:mickey-mouse`, `character:minnie-mouse`, `character:mirabel-madrigal`, `character:mr-smee`, `character:pegasus`, `character:queen-of-hearts` …
29. **P2** [網羅率] フレーバーテキスト が未収集のセット 1/15: `set:14-hyperia-city`
30. **P2** [網羅率] 日本語名称 が未収集のセット 1/15: `set:g1-gateway`
31. **P3** [キャラ動機] 動機の記述が無いキャラ: 24 件 — `character:amazu`, `character:archazia`, `character:basil`, `character:belle`, `character:elsa`, `character:hades`, `character:hana`, `character:judy-hopps`, `character:maleficent`, `character:martin`, `character:merlin`, `character:mickey-mouse`, `character:minnie-mouse`, `character:mirabel-madrigal`, `character:mr-smee` …
32. **P3** [出典の経路] 23 件のエンティティに注記「注: r2-card-flavor は公式アプリのカードカタログ（GitHub ミラー, 2026-07-12 スナップショット）から取得。」 — 一次ページ本文での確認が必要: `character:amazu`, `character:basil`, `character:hades`, `character:judy-hopps`, `character:maleficent`, `character:mirabel-madrigal`, `character:queen-of-hearts`, `concept:ink-amplifier`, `concept:inkrunner`, `concept:prophecy`, `concept:sorcerers-spellbook`, `concept:thought-scrolls` …
33. **P3** [初登場セット] first_appearance 未設定: 14 件 — `character:elsa`, `character:hades`, `character:maleficent`, `character:mickey-mouse`, `character:mulan`, `character:pegasus`, `character:peter-pan`, `character:piglet`, `character:queen-of-hearts`, `character:winnie-the-pooh`, `character:yen-sid`, `concept:glimmer`, `event:d23-2026-lorcana-panel`, `event:epcot-festival-of-the-arts`
34. **P3** [孤立] どこにもつながっていないエンティティ: `character:elsa`, `character:maleficent`, `character:mickey-mouse`, `character:queen-of-hearts`, `event:epcot-festival-of-the-arts`, `media:companion-app`, `media:illumineer-tales`, `media:lorecast`, `media:quick-start-books`, `set:g1-gateway`
35. **P3** [網羅率] 関連メディア が未収集のセット 1/15: `set:g1-gateway`
36. **P3** [網羅率] キャラ動機 が未収集のセット 11/15: `set:02-rise-of-the-floodborn`, `set:03-into-the-inklands`, `set:05-shimmering-skies`, `set:06-azurite-sea`, `set:07-archazias-island`, `set:09-fabled`, `set:11-winterspell`, `set:12-wilds-unknown`, `set:13-attack-of-the-vine`, `set:14-hyperia-city`, `set:g1-gateway`
