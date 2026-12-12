# 穴・矛盾・次に調べること

_自動生成: `map/build.py` / kb スナップショット ba94278 2026-12-12_

優先度: **P1** すぐ調べる（骨格・正史・矛盾） / **P2** 次のラウンド / **P3** 余裕があれば

## 考察と具体的な問い（手書き: map/gaps-notes.md）

_Mapper の手書き分析（kb スナップショット: archive 37fe5a7。r1 初回（Set1〜4）・r2・r3・r4 を取り込んだ後。エンティティ 148 件）。下の「自動検出」の一覧と合わせて読む。_

### 全体の所見
- **r1（公式ストーリー）が初めて入った。** Set1〜4 の公式の筋が partial になり、Set1〜4 と Set14 の英語版発売日が入った。official_story はまだ full が 1 つも無い。Set5 以降の公式ストーリー本文は手つかず。
- **情報源の地図が変わった:** disneylorcana.com は 2026-08 頃に WordPress へ移行し、旧 `/story/*` 章ページはすべて 404 になっている。r1 によると WP REST API（`/wp-json/wp/v2/posts`、`/pages`）で投稿を一覧できる。kb の旧 URL（`/en-US/...`）はリンク切れの可能性がある。**次の調査は WP API の投稿一覧から narrative 記事をセット別に洗い出すのが最も効率がよい。**
- **決着したこと:** Pegasus のプロモ名、Great Hunny Rescue の発売日（10-02）、Collector's Guide 9–13 の収録内容、Quest of Wonders の形式。Martin は Illumineer。セット番号。
- **物語の骨格**（kb/timeline.md の B 表 0〜13）: Curator → 洪水 → インクランド → Ursula と王冠 → Chromicons → アズライト海 → Archazia の島 → Jafar → Whispers → Vine（Set11〜13）→ Hyperia City。Set1〜4 は r1 で公式に裏付けられつつある。Set5〜14 はカード断片と二次情報に頼っている。

### 優先度つきの問い（上位 10）
| # | 優先 | 問い | 当たる情報源 | 検索クエリ・手順案 |
|---|---|---|---|---|
| 1 | P1 | Set5〜14 の公式 narrative 記事の本文（r1 の続き）。official_story を full にできるか | disneylorcana.com の WP REST API（`/wp-json/wp/v2/posts?search=narrative`、`?search=<セット名>`）、Player's Guide PDF | `/wp-json/wp/v2/posts?search=Shimmering%20Skies` / `site:disneylorcana.com/en/ narrative` |
| 2 | P1 | 英語版の発売日が無いセット（Set5〜13・Gateway）。日本語版の日付は入っている | 公式 WP の news 投稿、Ravensburger のプレスリリース、ICv2 | `/wp-json/wp/v2/posts?search=release` / `site:icv2.com "Disney Lorcana" "Azurite Sea" release` |
| 3 | P1 | Ursula 敗北後の王冠片の行方。公式エピローグ（検索要約）では Illumineers が回収して Hall of Lorcana で保護、wiki では Archazia。Set6 の「フクロウが王冠片を運んだ」とどうつながるか | r1 が見つけた公式エピローグの本文、Set5〜6 の narrative 記事 | `Lorcana Ursula's Return epilogue crown Hall of Lorcana` |
| 4 | P1 | Archazia の正体（公式カードでは巨大なフクロウ、wiki では第一世代 Illumineer、砂時計に閉じ込められる）。短編「Encountering Archazia」の内容 | Collector's Guide 5–8 の短編、Set7 の narrative 記事 | `"Encountering Archazia"` / WP API `?search=Archazia` |
| 5 | P1 | the Council（悪役の評議会、Set12 初出）の正体・構成員と、Set14 の Prophetic Vision の伏線 | Set12〜14 の narrative 記事、カード全文 | `Lorcana "the Council" villains` / WP API `?search=council` |
| 6 | P1 | Curator と最初の Illumineers の正体・過去・失踪理由 | ルールマニュアル、Lorecast の物語回、Set10 の研究室関連 | `Lorecast Curator` / WP API `?search=Curator` |
| 7 | P1 | Set3 で三叉槍を奪った「謎の影」の正体、Ursula が大イルミナから解き放たれた経緯（どちらも公式の記述が無い） | Set3〜4 の公式ストーリー（r1 の続き）、Deep Trouble の物語 | `Lorcana Into the Inklands trident shadow` |
| 8 | P2 | the Vine の初出は Set10 か Set11 か | Set10〜11 の narrative 記事 | WP API `?search=Vine` |
| 9 | P2 | 日本語の公式表記を確定する（日本語名が無いもの 105 件。map/missing-ja.md を R4 に渡し済み）。大イルミナ／グレート・イルミナリー、シャンザイ／シャンサイ、ヴェンチュロ／ヴェンチューロ | takaratomy.co.jp、ショップの単品ページ | missing-ja.md を参照 |
| 10 | P2 | Collector's Guide の短編 5 本のあらすじと対応セット（うち 2 本は掲載媒体が矛盾）。Guide 9–13 の発売日（2026-11-01 か、2027-02-01 に延期か） | 公式 WP の投稿、版元の商品ページ | WP API `?search=short%20story` / `"Collector's Guide" "Sets 9-13" delay` |

### P2〜P3（そのほか）
- P2 悪役のルールの欠番 3・7・10・11 番。Set10 のアリエルの異変。行方不明の人魚（Set3）の結末。
- P2 Palace Heist の王冠は Reforged Crown か Hexwell Crown か（再鍛造版と推定）。
- P2 Martin・Shanzay・Venturo の役割。Quest of Wonders の語り手と陰謀の中身。Inkcaster が物語上で何を指すか。
- P3 動機の記述があるキャラはごく一部。Beast's Castle の花の伏線。日本語版独自のフレーバー（Lantern）。孤立しているエンティティ（Elsa、Maleficent、Mickey、Queen of Hearts 等）。「Illumineer Tales」は実在するか。
- 運用: kb の出典にある旧 `/en-US/` URL を、WP 移行後の `/en/` URL に置き換える（保管向け）。

## 自動検出

1. **P1** [出典なし] `character:mr-smee` に出典 URL が無い（PROTOCOL 違反）。
2. **P1** [本文未確認] 66 件のエンティティに注記「注: r3-media は検索要約経由で収集（ページ本文未確認）。本文確認が済むまで記述は暫定。」 — 一次ページ本文での確認が必要: `character:archazia`, `character:jafar`, `character:martin`, `character:mulan`, `character:pegasus`, `character:peter-pan`, `character:piglet`, `character:rayyan`, `character:shanzay`, `character:the-curator`, `character:ursula`, `character:venturo` …
3. **P1** [本文未確認] 21 件のエンティティに注記「注: r4-community-ja は検索抜粋経由（ページ本文未確認）。」 — 一次ページ本文での確認が必要: `character:belle`, `character:elsa`, `character:hana`, `character:merlin`, `character:minnie-mouse`, `character:mr-smee`, `concept:chromicon`, `concept:coil`, `concept:dreamborn`, `concept:hexwell`, `concept:ink-colors`, `concept:ink` …
4. **P1** [矛盾・未解決] `character:archazia`: 正体: 公式カード=巨大なフクロウ（she）/ 二次（mushureport）=第一世代 Illumineer。両立する可能性あり（Illumineer がフクロウの姿）だが未確認 ／ r2 の索引ラベル「巨大フクロウの創造者」は不正確の可能性（カードは Archazia 自身を giant owl と書く）
5. **P1** [矛盾・未解決] `character:shanzay`: 日本語表記: タカラトミー「シャンザイ」/ disneylorcana.jp「シャンサイ」/ r2 の独自音写「シャンゼイ」（公式訳ではない） ／ 英語綴り: Shanzay / Shayzan（community 報告）
6. **P1** [矛盾・未解決] `character:the-curator`: 性格付け: mushureport「物語の断片に最初に手を伸ばした者」/ thegamer「ほとんど何もわかっていない謎の魔術師」 ／ 正体・過去・失踪理由は未解決（r4 open mysteries #1, #2）
7. **P1** [矛盾・未解決] `character:ursula`: Ursula が「大イルミナから解き放たれた」経緯（洪水との関係）は公式に記述なし
8. **P1** [矛盾・未解決] `character:venturo`: 日本語表記: タカラトミー「ヴェンチュロ」/ disneylorcana.jp「ヴェンチューロ」
9. **P1** [矛盾・未解決] `concept:floodborn`: 起源: 公式は大イルミナの洪水 / ファン説「製図板にインクがこぼれて生まれた」[community]（公式と矛盾）
10. **P1** [矛盾・未解決] `concept:hexwell-crown`: Ursula 敗北後の王冠片の行方: r1（公式エピローグの検索要約）= Illumineers が回収し Hall of Lorcana で保護 / r4（mushureport, secondary）= Archazia が片割れを持ち帰った。両方の片割れの話で両立する可能性
11. **P1** [矛盾・未解決] `concept:ink-drops`: ジオード＝インクドロップの原料は r2 の推定（カードは両者を並べて語るのみ）
12. **P1** [矛盾・未解決] `concept:lorebook`: Judy Hopps のフレーバー: set2 "that locked lorebook" / set9 再録 "the locked lorebook"（意味差なし）
13. **P1** [矛盾・未解決] `concept:reforged-crown`: 名称: カード="The Reforged Crown" / 報道="Hexwell Crown"（Palace Heist の争奪対象）。同一物の再鍛造版と推定（未確認）
14. **P1** [矛盾・未解決] `concept:triton-trident`: Set3 で三叉槍を奪った「謎の影」の正体（報道のみ）。Q1 では Ursula が所持
15. **P1** [矛盾・未解決] `concept:villain-council`: 「the Council」の正体・構成員は未解決
16. **P1** [矛盾・未解決] `event:missing-mermaid`: 行方不明の人魚の正体・結末は未確認
17. **P1** [矛盾・未解決] `faction:the-vine`: 初出: r4 の二次情報は Whispers in the Well（Set10）で露見とするが、r2 のカード言及は Set11 から（Set10 カードには vine 語なし）
18. **P1** [矛盾・未解決] `location:great-illuminary`: 日本語表記: タカラトミー公式「大イルミナ」/ disneylorcana.jp（運営者未確認）「グレート・イルミナリー」 ／ Set2 リーク記事の "Great Illusionary" は誤記
19. **P1** [矛盾・未解決] `location:heart-of-the-vine`: 「The Heart of the Vine」「The Search for Piglet」が報酬パック名かシナリオ名か未確認
20. **P1** [矛盾・未解決] `location:vine-entrance`: Set13 の Vine Entrance – Ominous Passageway と同一かは推定
21. **P1** [矛盾・未解決] `media:collectors-guide-sets-5-8`: 発売日: 正確な日付未確認（小売の 2026-02 表記のみ）
22. **P1** [矛盾・未解決] `media:collectors-guide-sets-9-13`: 発売日: 公式告知 2026-11-01 / wiki は 2027-02-01 に延期と記載
23. **P1** [矛盾・未解決] `media:illumineer-tales`: 実在未確認（独立した裏付けなし）
24. **P1** [矛盾・未解決] `media:iq-great-hunny-rescue`: r3 は「全 37 枚」を "Rescued from the X" 系と読める記述をしたが、r2 によれば該当は 4 枚（37 はセット全体）
25. **P1** [矛盾・未解決] `media:iq-palace-heist`: プレイ人数: 1–2 人（小売）/ 最大 4 人（wiki） ／ 争奪対象の名称: カード "The Reforged Crown" / 報道 "Hexwell Crown"
26. **P1** [矛盾・未解決] `media:official-short-stories`: "A Fantastic Discovery" と "Adventures on the Horizon" が公式サイト掲載か Collector's Guide 書き下ろしか不一致 ／ /story/magic の日付: en-GB 2024-07-08 / en-US 2024-09-03 ／ /story/shimmering は en-US と en-GB で本文が食い違うという検索要約（未確認） ／ 2026-04〜06 の公式記事（Wilds Unknown press release, books-announcement, D23）が新サイトから欠落
27. **P1** [矛盾・未解決] `media:quest-of-wonders`: 語り手: 検索要約の一つは Shanzay 視点、wiki は Rayyan 視点。本文=Rayyan、余白注=Shanzay で両立と解釈可能（未確認） ／ 陰謀・裏切りの具体内容は未収集
28. **P1** [矛盾・未解決] `media:short-story-a-fantastic-discovery`: 掲載媒体: 公式サイト掲載の短編（wiki の Storylore 一覧、r3 先行ファイル）か Collector's Guide Sets 1–4 の書き下ろし（wiki の Guide ページ）か不一致
29. **P1** [矛盾・未解決] `media:short-story-adventures-on-the-horizon`: 掲載媒体: 公式サイト掲載の短編（wiki の Storylore 一覧、r3 先行ファイル）か Collector's Guide Sets 1–4 の書き下ろし（wiki の Guide ページ）か不一致
30. **P1** [矛盾・未解決] `set:01-the-first-chapter`: Lantern（set1 #33 / Gateway 再録）: 英語フレーバー "Lanterns fill the sky on one special night…" に対し日本語版はラプンツェルの台詞『この光は…毎年私の誕生日に現れるのよ…』。日本語版独自フレーバーの可能性（要現物確認）
31. **P1** [矛盾・未解決] `set:13-attack-of-the-vine`: 日本語版発売日: 2026-07-17（複数の二次情報）/ タカラトミーモール一覧の「2026年11月24日から順次お届け」（再販配送日と推定）
32. **P1** [矛盾・未解決] `set:14-hyperia-city`: 和名: 一部販売ページで「ハイベリアシティ」と誤記。公式は「ハイペリアシティ」
33. **P2** [community のみ] `media:illumineer-tales` の根拠が community だけ。公式（disneylorcana.com の story/news、カード本文）で裏取りが必要。
34. **P2** [日本語名称] 日本語名が未確定: 105 件 — `character:amazu`, `character:basil`, `character:belle`, `character:cordelia`, `character:elsa`, `character:hades`, `character:hana`, `character:judy-hopps`, `character:maleficent`, `character:merlin`, `character:mickey-mouse`, `character:minnie-mouse`, `character:mirabel-madrigal`, `character:mr-smee`, `character:pegasus` …
35. **P2** [発売日] 英語版の発売日が無いセット 10/15: `set:05-shimmering-skies`, `set:06-azurite-sea`, `set:07-archazias-island`, `set:08-reign-of-jafar`, `set:09-fabled`, `set:10-whispers-in-the-well`, `set:11-winterspell`, `set:12-wilds-unknown`, `set:13-attack-of-the-vine`, `set:g1-gateway`
36. **P2** [網羅率] 日本語名称 が未収集のセット 1/15: `set:g1-gateway`
37. **P3** [キャラ動機] 動機の記述が無いキャラ: 25 件 — `character:amazu`, `character:archazia`, `character:basil`, `character:belle`, `character:cordelia`, `character:elsa`, `character:hades`, `character:hana`, `character:judy-hopps`, `character:maleficent`, `character:merlin`, `character:mickey-mouse`, `character:minnie-mouse`, `character:mirabel-madrigal`, `character:mr-smee` …
38. **P3** [出典の経路] 42 件のエンティティに注記「注: r2-card-flavor は公式アプリのカードカタログ（GitHub ミラー, 2026-07-12 スナップショット）から取得。」 — 一次ページ本文での確認が必要: `character:amazu`, `character:basil`, `character:cordelia`, `character:hades`, `character:judy-hopps`, `character:maleficent`, `character:mirabel-madrigal`, `character:queen-of-hearts`, `character:shere-khan`, `concept:ink-amplifier`, `concept:inkrunner`, `concept:ley-lines` …
39. **P3** [出典の経路] 24 件のエンティティに注記「注: r1-official-story: 製品ページ・ニュースは WP REST API で本文取得（official）。旧 /story/* 章ページは削除」 — 一次ページ本文での確認が必要: `character:belle`, `character:martin`, `character:shanzay`, `character:ursula`, `character:venturo`, `concept:dreamborn`, `concept:floodborn`, `concept:hexwell-crown`, `concept:illumineer`, `concept:ink-colors`, `concept:story-star`, `concept:storyborn` …
40. **P3** [出典の経路] 1 件のエンティティに注記「注: 解決済み: r2 は当初 Martin を Floodborn と分類したが、set14 #4 "Martin the Illumineer" により r」 — 一次ページ本文での確認が必要: `character:martin`
41. **P3** [出典の経路] 2 件のエンティティに注記「注: 解決: Quest of Wonders のプロモは "Pegasus - Searching High and Low"（Promo #15）。」 — 一次ページ本文での確認が必要: `character:pegasus`, `character:rayyan`
42. **P3** [出典の経路] 1 件のエンティティに注記「注: r2-card-flavor（公式カードカタログ全件精読）由来。」 — 一次ページ本文での確認が必要: `concept:hunnymancy`
43. **P3** [出典の経路] 1 件のエンティティに注記「注: 「爆発」と「lorebook を開けた」は矛盾ではなく同じ事件の別の面（開封 → 爆発 → 洪水）として扱う。Chief Bogo（set2）の「爆発」証」 — 一次ページ本文での確認が必要: `event:the-flood`
44. **P3** [出典の経路] 1 件のエンティティに注記「注: 解決: 収録は Fabled / Whispers in the Well / Winterspell / Wilds Unknown / Attack 」 — 一次ページ本文での確認が必要: `media:collectors-guide-sets-9-13`
45. **P3** [出典の経路] 1 件のエンティティに注記「注: 解決: 発売日は 2026-10-02（Lorcast released_at、r2/r3 一致）。10-03 は Gen Con 先行後の表記揺れ、10」 — 一次ページ本文での確認が必要: `media:iq-great-hunny-rescue`
46. **P3** [出典の経路] 1 件のエンティティに注記「注: 解決: プロモ名は "Searching High and Low"（wiki の "Searching Far and Wide" は誤り）。形式は作中」 — 一次ページ本文での確認が必要: `media:quest-of-wonders`
47. **P3** [初登場セット] first_appearance 未設定: 14 件 — `character:elsa`, `character:hades`, `character:maleficent`, `character:mickey-mouse`, `character:mulan`, `character:pegasus`, `character:peter-pan`, `character:piglet`, `character:queen-of-hearts`, `character:winnie-the-pooh`, `character:yen-sid`, `concept:glimmer`, `event:d23-2026-lorcana-panel`, `event:epcot-festival-of-the-arts`
48. **P3** [孤立] どこにもつながっていないエンティティ: `character:mickey-mouse`, `event:epcot-festival-of-the-arts`, `media:companion-app`, `media:illumineer-tales`, `media:lorecast`, `media:quick-start-books`, `set:g1-gateway`
49. **P3** [網羅率] 関連メディア が未収集のセット 1/15: `set:g1-gateway`
50. **P3** [網羅率] キャラ動機 が未収集のセット 10/15: `set:03-into-the-inklands`, `set:05-shimmering-skies`, `set:06-azurite-sea`, `set:07-archazias-island`, `set:09-fabled`, `set:11-winterspell`, `set:12-wilds-unknown`, `set:13-attack-of-the-vine`, `set:14-hyperia-city`, `set:g1-gateway`
