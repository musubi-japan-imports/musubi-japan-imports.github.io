# 穴・矛盾・次に調べること

_自動生成: `map/build.py` / kb スナップショット 34229e1 2026-12-12_

優先度: **P1** すぐ調べる（骨格・正史・矛盾） / **P2** 次のラウンド / **P3** 余裕があれば

## 考察と具体的な問い（手書き: map/gaps-notes.md）

_Mapper の手書き分析（kb スナップショット: archive 62045a4。r1 Set5–16・r2〜r5（Q18 まで）、r6 の人物相関表を取り込んだ後。エンティティ 176 件）。下の「自動検出」の一覧と合わせて読む。_

### 全体の所見
- **公式ストーリーが大きく進んだ。** official_story が done になったのは Set2・3・4・7・8・9・10・11・13 の 9 セット（r5 Q08 準拠）。partial のまま残るのは **Set1・5・6・12・14・15・16・Gateway**。英語版の発売日は Gateway 以外すべて入った。網羅率は 58% から 63% に上がった。
- **範囲が広がった:** Set15 Into the Inkdark（2027-02、悪役は Hades、地下の Inkdark が舞台）と Set16 Cosmic Quest（2027 Q2、宇宙で story stars を救う）が加わった。Hyperia City には地区が 6 つ増えた。
- **決着したこと:** Archazia は古代の Illumineer で、フクロウは装束・称号。Vine の初出は Set11。Reforged Crown は再鍛造された Hexwell Crown。Pegasus と Peter Pan の版名。Guide 5–8 の発売日。Set15 の悪役は Hades。和名の大イルミナ・ヴェンチュロ。
- **新しく揺らいだ骨格:** 「Martin が lorebook を開けた」は公式本文に無い。公式は "one of them accidentally unleashes a flood" とだけ書いている。Martin が洪水の当人だという裏付けはカードの歌の題名だけ。timeline B 表 2 番の書き方を見直す必要がある。
- **残る本文未確認:** r3 由来 66 件、r4 由来 21 件は検索要約経由のまま。r1 が使う WP REST API で再確認できるはず。

### 優先度つきの問い（上位 10）
| # | 優先 | 問い | 当たる情報源 | 検索クエリ・手順案 |
|---|---|---|---|---|
| 1 | P1 | official_story が partial のまま残るセット（Set1・5・6・12・14・15・16）の公式 narrative 本文 | 公式 WP REST API の投稿・製品ページ、Player's Guide PDF、D23 2026 のページ | `/wp-json/wp/v2/posts?search=Shimmering` / `?search=Azurite` / `?search=Wilds%20Unknown` / `?search=Hyperia` |
| 2 | P1 | 洪水を起こしたのは誰か。公式は「Illumineers の 1 人」とだけ書き、Martin の名は出さない。Martin 説の根拠はカードの歌題だけ | Collector's Guide 1–4 の本文、Set2 のロア動画、Set14 "Martin the Illumineer" のカード本文 | `Lorcana Martin flood lorebook official` / WP API `?search=Martin` |
| 3 | P1 | 王冠の行方。Ursula の敗北後は「Illumineers が回収」（公式エピローグの検索要約）か「Archazia」（wiki）か。Jafar の敗北後の行方は公式の記述が無い | Set4・Set8 の公式エピローグ、Palace Heist の物語、Set9 以降の記事 | `Lorcana crown after Jafar defeat` / WP API `?search=crown` |
| 4 | P1 | the Council（悪役の評議会、Set12）の正体・構成員。Set15 で Hades が企む計画、Hyperia の「裏路地と水路の何か」とのつながり | Set14・15 の公式記事、Set15 の公開カード | `Lorcana "the Council" Hades Inkdark` / WP API `?search=council` |
| 5 | P1 | Inkdark（Set15）と Inkwell Caverns（Set10）は同じ地下世界か | Set15 の製品ページ・D23 の記事、Set10 のロケーションカード | `"Inkdark" "Inkwell Caverns" Lorcana` |
| 6 | P1 | Curator と最初の Illumineers の正体・失踪理由。Hidden Inkcaster（Set4）と Enigmatic Inkcaster（Set10）の持ち主 | Set10 の公式記事（研究室）、ルールマニュアル、Lorecast | WP API `?search=Curator` / `Lorcana Enigmatic Inkcaster owner` |
| 7 | P1 | Vine の発生源（なぜ Inklands に生えたか）と最終決着 | Great Hunny Rescue の物語、Collector's Guide 9–13、Set13 の公式記事 | `"Great Hunny Rescue" story Vine ending` |
| 8 | P1 | Set3 で三叉槍を奪った「謎の影」、Ursula が大イルミナから解き放たれた経緯（どちらも公式の記述が無い） | Set3・4 の公式記事本文（done になったセットの本文をもう一度読む） | WP API `?search=trident` / `?search=Ursula` |
| 9 | P2 | r3 由来 66 件・r4 由来 21 件を一次本文で確かめ直す（WP API で公式本文を取得できるようになった） | 公式 WP REST API、公式カードカタログ | 保管の「注: r3-media は検索要約経由…」が付いた ID を順に照合 |
| 10 | P2 | 残る和名 83 件（missing-ja.md）。訳語のゆれ: vine（つる／ヴァインズ）、Whisper（「ささやき」は公式訳か） | takaratomy.co.jp、キュレーターズ・ライブラリー収録カード、ショップの単品ページ | missing-ja.md を参照 |

### 新しく入った問い（r5 Q12・Q14–Q18 から）
- 一部解決: Set10 の Ariel の異変は Whisper 化（Set10 #17）。三叉槍の経路は「洪水 → 影 → Jetsam → Ursula」。悪役のルールの欠番は未公開と確認できた（調査は打ち切りでよい）。
- P1 the Council は「The Queen のグリマーたちの評議会」とする推論が出た（カードからの推論）。公式本文で確かめる。上位 10 の #4 が具体的になった。
- P1 三叉槍を回収した「影」の正体（上位 10 の #8 は経路がわかり、残るのは「影」が誰かだけ）。
- P2 Case Files（media:case-files）の D/O/S/B と正解 Sleepy Hollow の対応が未解読。
- P2 Ursula の解放が Martin の lorebook によるものかは推論の段階。行方不明の人魚の結末（Cursed Merfolk 説は community）。

### 前回入った問い（r6 の人物相関表から）
- r6 の相関表 41 行が、graph.json と overview.md の関係図で名前つきの関係（「絡め取った」「催眠して操った」など）として出るようになった。
- P1 Winterspell の凍結呪文をかけたのは Elsa か Shanzay か。終わらない冬（event:endless-winter）の原因として骨格に関わる。
- P1 Martin と lorebook の根拠: 保管によると、公式ロア動画のキャプションが根拠として挙がった。上位 10 の #2 は、動画本文を確認すれば決着できる見込み。
- P2 Jafar が王冠片を手に入れた順番。Ursula を裏切った女性グリマーは誰か。Khan（Set14）と Hades（Set15）の関係。Basil の催眠が解けた時期。
- P2 Curator が世界を創造したという記述は日本語ルールマニュアルにしか無い。英語版のルールマニュアルにも同じ記述があるか。
- 保管向け: 相関表に kb に無い ID が出ている（character:illumineers → concept:illumineer に寄せる？ そのほか milo-thatch、tinker-bell、alan-a-dale、arthur、the-sultan、hans）。

### P2〜P3（そのほか）
- P2 Archazia に残る謎（翼は本物か装束か、師として失踪した時期）。Quest of Wonders の語り手と陰謀の中身。
- P2 ink drops の出所（Merlin が作る／Inkdark で採れる）。島の鍛冶場と Hexwell は同じものか。
- P2 Sulley のデビュー時期。Winterspell が Q1 か Q2 か（記事内で表記が混在）。Cinemagic／Cinemayhem。
- P2 Set16 Cosmic Quest のフレーバー・物語（予定段階）。Gateway の位置づけ。
- P2 短編 5 本の掲載媒体（公式 books ページにタイトルが無く、wiki だけが根拠）。行方不明の人魚の結末。悪役のルールの欠番。
- P3 動機の記述が無いキャラ 27 件、first_appearance が未設定 14 件、孤立 6 件（Mickey、Lorecast、Companion App など）。
- P3 発売日の細かな食い違い（Azurite Sea 11-27/11-25、Reign of Jafar 06-06/06-05、Wilds Unknown の日本語版「同時発売」）。

## 自動検出

1. **P1** [出典なし] `character:ariel` に出典 URL が無い（PROTOCOL 違反）。
2. **P1** [出典なし] `character:lionheart` に出典 URL が無い（PROTOCOL 違反）。
3. **P1** [出典なし] `character:madam-mim` に出典 URL が無い（PROTOCOL 違反）。
4. **P1** [出典なし] `character:the-queen` に出典 URL が無い（PROTOCOL 違反）。
5. **P1** [本文未確認] 66 件のエンティティに注記「注: r3-media は検索要約経由で収集（ページ本文未確認）。本文確認が済むまで記述は暫定。」 — 一次ページ本文での確認が必要: `character:archazia`, `character:jafar`, `character:martin`, `character:mulan`, `character:pegasus`, `character:peter-pan`, `character:piglet`, `character:rayyan`, `character:shanzay`, `character:the-curator`, `character:ursula`, `character:venturo` …
6. **P1** [本文未確認] 21 件のエンティティに注記「注: r4-community-ja は検索抜粋経由（ページ本文未確認）。」 — 一次ページ本文での確認が必要: `character:belle`, `character:elsa`, `character:hana`, `character:merlin`, `character:minnie-mouse`, `character:mr-smee`, `concept:chromicon`, `concept:coil`, `concept:dreamborn`, `concept:hexwell`, `concept:ink-colors`, `concept:ink` …
7. **P1** [矛盾・未解決] `character:amazu`: アマズのインクキャスターの番号: 134/204 / 134/224（ショップ表記の食い違い）
8. **P1** [矛盾・未解決] `character:basil`: 催眠がいつ解けたか未記載（set8 Undercover Detective は解けて潜入中か、まだ Jafar 側か曖昧）
9. **P1** [矛盾・未解決] `character:cordelia`: 表記ゆれ: Lady のカードに "Cordellia"（誤植と見る）
10. **P1** [矛盾・未解決] `character:hades`: Set4 の「俺の計画」の中身は未回収。Set15 Inkdark へ直接つながるかは未確認
11. **P1** [矛盾・未解決] `character:jafar`: 王冠の片割れ入手の順序: 公式記事は「一方を奪ってから Basil に残りを探させた」/ カードは set5 で既に Basil に探させ、set6 で片割れを手にしている。set7 Treasure Guardian の「何年も探し続けて」は長期の探索を示す
12. **P1** [矛盾・未解決] `character:martin`: 洪水の起点の根拠: 公式ロア動画（2023-11、キャプション "Martin finds a mysterious, locked lorebook hidden in the Great Illuminary…"、wdwnt 経由）とカードの歌題「Martin and the Flood」は Martin を示す / 公式記事・Collector's Guide のあらすじは名前を伏せる（"one of them accidentally"）。動画本体は未視聴
13. **P1** [矛盾・未解決] `character:merlin`: Vision of the Future（set5）の話者は書かれていない（Merlin とするのは章ページとの組合せによる推定）
14. **P1** [矛盾・未解決] `character:shanzay`: 日本語表記: タカラトミー「シャンザイ」/ disneylorcana.jp「シャンサイ」/ r2 の独自音写「シャンゼイ」（公式訳ではない） ／ 英語綴り: Shanzay / Shayzan（community 報告）
15. **P1** [矛盾・未解決] `character:shere-khan`: Set15 の Hades の "corrupt cohort" と Khan Industries のつながりは公式に記述なし（地下の鉱山 ⇔ ジオードの仮説は community）
16. **P1** [矛盾・未解決] `character:the-curator`: 性格付け: mushureport「物語の断片に最初に手を伸ばした者」/ thegamer「ほとんど何もわかっていない謎の魔術師」 ／ 正体・過去・失踪理由は未解決（r4 open mysteries #1, #2） ／ 「Curator と最初の Illumineers が消えた」（wiki）は、最初の Illumineer の一人 Archazia の生存（公式）と部分的に矛盾。失踪は「大イルミナから去った」の意味と読むのが妥当（r5 の判断） ／ 世界との関係: 日本語ルールマニュアル「キュレーターが世界を作った」/ 英語 Player's Guide は「ロアを収集・保存した」のみ
17. **P1** [矛盾・未解決] `character:ursula`: Ursula's Trickery の「もう一人のグリマー」（Ursula を裏切った女性グリマー）は誰か未記載（set4 Ursula – Mad Sea Witch "After her"） ／ Ursula が「Martin の開けた lorebook」から解き放たれたというのは推論（公式は "unleashed from the Great Illuminary" のみ）
18. **P1** [矛盾・未解決] `concept:floodborn`: 起源: 公式は大イルミナの洪水 / ファン説「製図板にインクがこぼれて生まれた」[community]（公式と矛盾）
19. **P1** [矛盾・未解決] `concept:hexwell-crown`: Ursula 敗北後の王冠片の行方: r1（公式エピローグの検索要約）= Illumineers が回収し Hall of Lorcana で保護 / r4（mushureport, secondary）= Archazia が片割れを持ち帰った。両方の片割れの話で両立する可能性
20. **P1** [矛盾・未解決] `concept:ink-drops`: ジオード＝インクドロップの原料は r2 の推定（カードは両者を並べて語るのみ） ／ ink drops の出所（Merlin が作る / Inkdark で採れる / Vine 後のインクの行方と関係?）は未解決
21. **P1** [矛盾・未解決] `concept:inkcaster`: Hidden Inkcaster（Set4）と Enigmatic Inkcaster（Set10）の持ち主は不明（最初の Illumineers / Curator の遺品?）
22. **P1** [矛盾・未解決] `concept:lorebook`: Judy Hopps のフレーバー: set2 "that locked lorebook" / set9 再録 "the locked lorebook"（意味差なし）
23. **P1** [矛盾・未解決] `concept:rules-of-villainy`: 欠番 3・7・10・11（と 14 以降）は未公開
24. **P1** [矛盾・未解決] `concept:triton-trident`: 「影」の正体: 公式未公開。候補 Hades（Hotheaded Ruler / Meticulous Plotter）・Jafar（Double-Crossing Vizier）はいずれも推測
25. **P1** [矛盾・未解決] `concept:villain-council`: Council が The Queen のグリマーたちの評議会であることはカードからの推論（公式明言なし）。Hyperia City / Inkdark との関わりは公式記述なし
26. **P1** [矛盾・未解決] `concept:whisper`: 和名「ささやき」が公式（キュレーターズ・ライブラリー収録時の訳）か非公式サイト独自訳か未確認
27. **P1** [矛盾・未解決] `event:endless-winter`: 凍結呪文を唱えたのは誰か: 公式製品ページ・プレスリリース = Elsa のグリマー / カード Winterspell（"Well, that backfired." —Shanzay）は Shanzay の関与を示す。Shanzay が Elsa を inkcast した、で両立する可能性 [community]
28. **P1** [矛盾・未解決] `event:jafars-reign`: Jafar 敗北後の王冠の行方は公式に記述なし
29. **P1** [矛盾・未解決] `event:missing-mermaid`: 行方不明の人魚の正体・結末は未確認
30. **P1** [矛盾・未解決] `faction:the-vine`: Vine の発生源（なぜ Inklands に生えたか）と最終決着は公式に未記述（Hunny Rescue・Collector's Guide 9–13 待ち） ／ 和訳のゆれ: vine = 「つる」（11-68 凍りついたつる）/「ヴァインズ」（Set13 以降）
31. **P1** [矛盾・未解決] `location:archazias-palace`: 島の鍛冶場（forge）と Hexwell（Set7 カードの力の源、r4 の wiki は「魔法の炉」）が同じものかは公式に明記なし
32. **P1** [矛盾・未解決] `location:great-illuminary`: Set2 リーク記事の "Great Illusionary" は誤記
33. **P1** [矛盾・未解決] `location:heart-of-the-vine`: 「The Heart of the Vine」「The Search for Piglet」が報酬パック名かシナリオ名か未確認
34. **P1** [矛盾・未解決] `location:hyperia-city`: Hyperia City の「裏路地と水路の何か」の正体、Set15 Inkdark（Hades）との関係は未確認
35. **P1** [矛盾・未解決] `location:inkdark`: Inkwell Caverns（Set10）と同じ地下世界か別の場所か未確認
36. **P1** [矛盾・未解決] `location:inkwell-caverns`: Inkdark（Set15）と Inkwell Caverns（Set10）が同じ地下世界かは未確認
37. **P1** [矛盾・未解決] `location:vine-entrance`: Set13 の Vine Entrance – Ominous Passageway と同一かは推定
38. **P1** [矛盾・未解決] `media:case-files`: 隠し文字 D/O/S/B と正解（Sleepy Hollow）の対応が未解読
39. **P1** [矛盾・未解決] `media:collectors-guide-sets-9-13`: 発売日: 公式告知 2026-11-01 / wiki は 2027-02-01 に延期と記載
40. **P1** [矛盾・未解決] `media:illumineer-tales`: 実在未確認（独立した裏付けなし）
41. **P1** [矛盾・未解決] `media:iq-great-hunny-rescue`: r3 は「全 37 枚」を "Rescued from the X" 系と読める記述をしたが、r2 によれば該当は 4 枚（37 はセット全体）
42. **P1** [矛盾・未解決] `media:iq-palace-heist`: プレイ人数: 1–2 人（小売）/ 最大 4 人（wiki）
43. **P1** [矛盾・未解決] `media:official-short-stories`: "A Fantastic Discovery" と "Adventures on the Horizon" が公式サイト掲載か Collector's Guide 書き下ろしか不一致 ／ /story/magic の日付: en-GB 2024-07-08 / en-US 2024-09-03 ／ /story/shimmering は en-US と en-GB で本文が食い違うという検索要約（未確認） ／ 2026-04〜06 の公式記事（Wilds Unknown press release, books-announcement, D23）が新サイトから欠落
44. **P1** [矛盾・未解決] `media:quest-of-wonders`: 語り手: 検索要約の一つは Shanzay 視点、wiki は Rayyan 視点。本文=Rayyan、余白注=Shanzay で両立と解釈可能（未確認） ／ 陰謀・裏切りの具体内容は未収集 ／ 発売日: 2026-09-01 / 米国版 09-03 とする表記あり ／ 裏切りの当事者は未公開（Curator / 最初の Illumineers / Rayyan 自身?）
45. **P1** [矛盾・未解決] `media:short-story-a-fantastic-discovery`: 掲載媒体: 公式サイト掲載の短編（wiki の Storylore 一覧、r3 先行ファイル）か Collector's Guide Sets 1–4 の書き下ろし（wiki の Guide ページ）か不一致
46. **P1** [矛盾・未解決] `media:short-story-adventures-on-the-horizon`: 掲載媒体: 公式サイト掲載の短編（wiki の Storylore 一覧、r3 先行ファイル）か Collector's Guide Sets 1–4 の書き下ろし（wiki の Guide ページ）か不一致
47. **P1** [矛盾・未解決] `set:01-the-first-chapter`: Lantern（set1 #33 / Gateway 再録）: 英語フレーバー "Lanterns fill the sky on one special night…" に対し日本語版はラプンツェルの台詞『この光は…毎年私の誕生日に現れるのよ…』。日本語版独自フレーバーの可能性（要現物確認） ／ 英語版の先行日（一般に 2023-08-18 とされる）は公式 WP 本文に無い
48. **P1** [矛盾・未解決] `set:06-azurite-sea`: 英語版一般発売日: 告知記事 2024-11-27 / product-archive 11-25
49. **P1** [矛盾・未解決] `set:08-reign-of-jafar`: 英語版一般発売日: 告知記事 2025-06-06 / product-archive 06-05
50. **P1** [矛盾・未解決] `set:11-winterspell`: 発売時期: 2025-08-01 の記事本文で "coming in Q2 2026" と "coming Q1 2026" が混在（実際は 2026-02-20）
51. **P1** [矛盾・未解決] `set:12-wilds-unknown`: 日本語版は「英語版と同時」2026-05-08 とされるが、英語版の 05-08 は先行（プレリリース）日で一般は 05-15 ／ Sulley（Monsters, Inc.）のデビュー: Wilds Unknown プレスリリース（欠落、検索要約）は言及 / 公式 2026-07 記事は Attack of the Vine! で導入 ／ Illumineers が「なぜ」遠い場所にいたか（帰り道の出発点）は欠落したプレスリリースにあるはずで未確認
52. **P1** [矛盾・未解決] `set:13-attack-of-the-vine`: 日本語版発売日: 2026-07-17（複数の二次情報）/ タカラトミーモール一覧の「2026年11月24日から順次お届け」（再販配送日と推定） ／ Enchanted のアート様式名: "Cinemagic"（Creative Spotlight）/ "Cinemayhem"（What's New 記事）。参考年代も '50s〜'70s / '60s〜'80s で食い違う
53. **P1** [矛盾・未解決] `set:14-hyperia-city`: 和名: 一部販売ページで「ハイベリアシティ」と誤記。公式は「ハイペリアシティ」
54. **P2** [community のみ] `media:illumineer-tales` の根拠が community だけ。公式（disneylorcana.com の story/news、カード本文）で裏取りが必要。
55. **P2** [日本語名称] 日本語名が未確定: 88 件 — `character:ariel`, `character:barnaby`, `character:boo`, `character:cordelia`, `character:hana`, `character:kanga`, `character:lionheart`, `character:madam-mim`, `character:rayyan`, `character:the-horned-king`, `character:the-queen`, `character:violet-parr`, `concept:hunnymancy`, `concept:ink-amplifier`, `concept:ley-lines` …
56. **P2** [未作成エンティティ] `character:milo-thatch` が 1 件参照されているが kb にファイルが無い。
57. **P2** [未作成エンティティ] `character:tinker-bell` が 1 件参照されているが kb にファイルが無い。
58. **P2** [未作成エンティティ] `character:illumineers` が 1 件参照されているが kb にファイルが無い。
59. **P2** [未作成エンティティ] `character:alan-a-dale` が 1 件参照されているが kb にファイルが無い。
60. **P2** [未作成エンティティ] `character:arthur` が 1 件参照されているが kb にファイルが無い。
61. **P2** [未作成エンティティ] `character:the-sultan` が 1 件参照されているが kb にファイルが無い。
62. **P2** [未作成エンティティ] `character:hans` が 1 件参照されているが kb にファイルが無い。
63. **P2** [本文未確認] 1 件のエンティティに注記「注: 和名未確認（日本語版なしと推定）。」 — 一次ページ本文での確認が必要: `character:barnaby`
64. **P2** [本文未確認] 1 件のエンティティに注記「注: 和名未確認: Hana / Hana's Herborium 関連カードはキュレーターズ・ライブラリー未収録と推定（日本語版に存在しない見込み）[r4]。」 — 一次ページ本文での確認が必要: `character:hana`
65. **P2** [発売日] 英語版の発売日が無いセット 1/17: `set:g1-gateway`
66. **P2** [網羅率] フレーバーテキスト が未収集のセット 1/17: `set:16-cosmic-quest`
67. **P2** [網羅率] 日本語名称 が未収集のセット 1/17: `set:g1-gateway`
68. **P3** [キャラ動機] 動機の記述が無いキャラ: 31 件 — `character:amazu`, `character:ariel`, `character:barnaby`, `character:basil`, `character:belle`, `character:boo`, `character:cordelia`, `character:elsa`, `character:hana`, `character:judy-hopps`, `character:kanga`, `character:lionheart`, `character:madam-mim`, `character:maleficent`, `character:merlin` …
69. **P3** [出典の経路] 17 件のエンティティに注記「注: r6-characters: 人物ごとの再構成（カード全件 [C][L]、公式 WP、検索要約）。詳細は raw/r6-characters/<slug>」 — 一次ページ本文での確認が必要: `character:amazu`, `character:archazia`, `character:barnaby`, `character:basil`, `character:hades`, `character:hana`, `character:jafar`, `character:madam-mim`, `character:martin`, `character:merlin`, `character:rayyan`, `character:shanzay` …
70. **P3** [出典の経路] 22 件のエンティティに注記「注: r1-official-story: 公式 WP 本文（製品ページ・ニュース）。旧 /story/* 由来は検索要約。」 — 一次ページ本文での確認が必要: `character:basil`, `character:merlin`, `concept:chromicon`, `concept:mixed-ink`, `concept:vine-replica`, `concept:vineling`, `concept:whisper`, `faction:the-vine`, `location:inkwell-caverns`, `location:jafars-palace`, `media:collectors-guide-sets-5-8`, `media:iq-great-hunny-rescue` …
71. **P3** [出典の経路] 24 件のエンティティに注記「注: r1-official-story: 製品ページ・ニュースは WP REST API で本文取得（official）。旧 /story/* 章ページは削除」 — 一次ページ本文での確認が必要: `character:belle`, `character:martin`, `character:shanzay`, `character:ursula`, `character:venturo`, `concept:dreamborn`, `concept:floodborn`, `concept:hexwell-crown`, `concept:illumineer`, `concept:ink-colors`, `concept:story-star`, `concept:storyborn` …
72. **P3** [出典の経路] 1 件のエンティティに注記「注: r1: 公式 WP 本文。和名は r4（検索要約）。」 — 一次ページ本文での確認が必要: `concept:the-black-cauldron`
73. **P3** [出典の経路] 1 件のエンティティに注記「注: r3: 公式製品ページ。r1: 削除済み章の検索要約。」 — 一次ページ本文での確認が必要: `location:ursulas-lair`
74. **P3** [出典の経路] 1 件のエンティティに注記「注: 和名なし（日本語版未収録と推定）[r4]。」 — 一次ページ本文での確認が必要: `media:hanas-herborium`
75. **P3** [初登場セット] first_appearance 未設定: 16 件 — `character:ariel`, `character:elsa`, `character:madam-mim`, `character:maleficent`, `character:mickey-mouse`, `character:mulan`, `character:pegasus`, `character:peter-pan`, `character:piglet`, `character:queen-of-hearts`, `character:the-queen`, `character:winnie-the-pooh`, `character:yen-sid`, `concept:glimmer`, `event:d23-2026-lorcana-panel`
76. **P3** [孤立] どこにもつながっていないエンティティ: `character:mickey-mouse`, `event:epcot-festival-of-the-arts`, `media:companion-app`, `media:illumineer-tales`, `media:lorecast`, `media:quick-start-books`, `set:g1-gateway`
77. **P3** [網羅率] 関連メディア が未収集のセット 3/17: `set:15-into-the-inkdark`, `set:16-cosmic-quest`, `set:g1-gateway`
78. **P3** [網羅率] キャラ動機 が未収集のセット 10/17: `set:03-into-the-inklands`, `set:05-shimmering-skies`, `set:06-azurite-sea`, `set:09-fabled`, `set:11-winterspell`, `set:12-wilds-unknown`, `set:13-attack-of-the-vine`, `set:14-hyperia-city`, `set:16-cosmic-quest`, `set:g1-gateway`
