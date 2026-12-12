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
