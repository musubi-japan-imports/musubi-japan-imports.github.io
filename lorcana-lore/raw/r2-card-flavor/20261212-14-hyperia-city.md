---
stream: r2-card-flavor
topic: card-flavor-14-hyperia-city
collected: 2026-12-12
method: Lorcast API の月次スナップショット（GitHub bertcafecito/disney-lorcana-datahub, MIT, commit 6c1fa48, data/raw/lorcast/2026-12-01）からフレーバーテキストを抽出 → 手動選別・日本語要約（公式アプリカタログのミラー great-illuminary/lorcana-data にこのセットが未収録のため）
queries: ["git clone bertcafecito/disney-lorcana-datahub"]
source: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets
---

# Hyperia City （[[set:14-hyperia-city]]）— カードのフレーバーテキストに見る物語

- カード数: 242（うちフレーバーテキストあり 112）
- 分類: Storyborn 118 / Dreamborn 68 / **Floodborn 0**（フラッドボーンが1枚も無いのはこのセットの特徴）
- 信頼度: `official`（カード本文。Lorcast API のスナップショット経由）
- 舞台: **Hyperia City**（ロルカナの都市。水路、Port Authority、Central Station、Khan Stadium、Khan Industries、Institute of Technology、Merlin's Shop and Smithy、The Beanstalk、Land of the Dead – Marigold Bridge）
- 中心テーマ（フレーバーから）: **インクドロップ（ink drops）**／ジオード。マーリンが鍛造し、シア・カーンの企業が流通させ、ビッグ・ヒーロー6の面々が研究する。新イルミニア **Cordelia** が登場。

## 物語的に重要なフレーバーテキスト

- **[A] Gazelle – Pop Diva** （#4）
  - 原文: "'A very special shout-out to Martin the Illumineer over on rhythm guitar!'"
  - 要約: ガゼル「リズムギターの『イルミニアのマーティン』に特別な声援を！」。セット5の歌『Martin and the Flood』やセット7のコイル装着者として登場したマーティンが、明示的に**イルミニア**と書かれる（Venturo・Shanzay と同じくコイルを着けるイルミニアであることの裏付け）。
  - エンティティ: [[set:14-hyperia-city]] [[character:martin]] [[concept:illumineer]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Yax – Concert Goer** （#8）
  - 原文: "'Oh, wow, man. The stage is lit up like the Great Illuminary. Wait . . . 'Illuminary' . . . Is that why they call it that? Whoa . . .'"
  - 要約: ヤックス「ステージが大イルミナみたいに光ってる…だから『イルミナ』って呼ぶのか？」。大イルミナの名の由来を示唆するジョーク。
  - エンティティ: [[set:14-hyperia-city]] [[location:great-illuminary]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Elisa Maza – Hardworking Detective** （#16）
  - 原文: "'Where are these geodes coming from?'"
  - 要約: エリサ「このジオード（晶洞石）はどこから来ているの？」。セット14の謎＝ジオード/インクドロップの出所。
  - エンティティ: [[set:14-hyperia-city]] [[concept:ink-drops]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Scuttle – Directing Traffic** （#36）
  - 原文: "'When he showed me that whistle, I thought, 'It's fine. What's the worst that could happen?' Big mistake.' - Cordelia, an Illumineer"
  - 要約: イルミニアの**コーデリア**（新オリジナルキャラ）の初出級。
  - エンティティ: [[set:14-hyperia-city]] [[character:cordelia]] [[concept:illumineer]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] David Xanatos – Arcane Industrialist** （#37）
  - 原文: "'It would seem that our fair city is hiding a few secrets after all.'"
  - 要約: ザナトス「この美しい街（ハイペリア・シティ）にもいくつか秘密が隠れているようだ」。
  - エンティティ: [[set:14-hyperia-city]] [[location:hyperia-city]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[B] Merlin – Bauble Expert / Madam Mim – Bauble Chaser** （#39/46）
  - 原文: "'Ah, you finally found them, have you?' / 'Aha! A lovely little drop of power to fuel my wickedness.'"
  - 要約: マーリンとマダム・ミムが「力のしずく」（インクドロップ）を巡って対立。
  - エンティティ: [[set:14-hyperia-city]] [[concept:ink-drops]] [[character:merlin]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Fox Xanatos – Charismatic Outlaw** （#49）
  - 原文: "'Watch closely, Cordelia, and I'll show you how a star handles things.'"
  - 要約: フォックスがコーデリアに語りかける（グリマーとイルミニアの関係）。
  - エンティティ: [[set:14-hyperia-city]] [[character:cordelia]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Creative Inspiration** （#65）
  - 原文: "'I love this city. Just me, my inkcaster, and some murals to paint.' - Cordelia, an Illumineer"
  - 要約: コーデリア「この街が大好き。私とインクキャスターと壁画があればいい」。コーデリアは芸術家肌のイルミニア。
  - エンティティ: [[set:14-hyperia-city]] [[character:cordelia]] [[concept:inkcaster]] [[location:hyperia-city]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Inkcaster Skates** （#67）
  - 原文: "'Part inkcaster. Part skates. All awesome.' / —Cordelia, an Illumineer"
  - 要約: インクキャスター兼スケート。インクキャスターは所有者ごとに形が異なる。
  - エンティティ: [[set:14-hyperia-city]] [[concept:inkcaster]] [[character:cordelia]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Go Go Tomago – Extreme Tester** （#72）
  - 原文: "'If I go 6% faster with one ink drop, what happens when I have two?'"
  - 要約: 「インクドロップ1つで6%速くなるなら2つなら？」。**インクドロップ（ink drops）**＝セット14の中心アイテム。
  - エンティティ: [[set:14-hyperia-city]] [[concept:ink-drops]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[B] Kit Cloudkicker – Irrepressible Bear** （#74）
  - 原文: "'Louie's got ink drops? You think he'll mind sharing some with us?'"
  - 要約: キット「ルーイがインクドロップを持ってる？」。インクドロップが街で流通している。
  - エンティティ: [[set:14-hyperia-city]] [[concept:ink-drops]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Jock – Enjoying the Sights** （#78）
  - 原文: "'Ach, the city is so busy! Look, a whole crowd o' new Illumineers just arrived at the Port Authority!'"
  - 要約: ジョック「新しいイルミニアの一団がポート・オーソリティに着いたぞ！」。ハイペリア・シティはイルミニアの玄関口（Port Authority – Center Hub）。
  - エンティティ: [[set:14-hyperia-city]] [[location:hyperia-city]] [[location:port-authority]] [[concept:illumineer]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Lady – Relaxed and Rested** （#79）
  - 原文: "'This glimmer makes me feel so safe. Anytime I inkcast her, I know things will be okay.' - Cordelia, an Illumineer"
  - 要約: コーデリア「このグリマーをインクキャストするたび安心できる」。グリマーをインクキャスト（召喚）するという動詞の用例。
  - エンティティ: [[set:14-hyperia-city]] [[concept:glimmer]] [[concept:inkcaster]] [[character:cordelia]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[B] Baymax – Lab Assistant** （#85）
  - 原文: "'My analysis concludes that ink drops can improve operational outcomes by 80%.'"
  - 要約: ベイマックス「インクドロップは作業成果を80%改善する」。
  - エンティティ: [[set:14-hyperia-city]] [[concept:ink-drops]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[B] Minnie Mouse – Busy Go-Getter** （#92）
  - 原文: "You can always spot her zipping along the waterways of Hyperia City."
  - 要約: ハイペリア・シティには水路がある。
  - エンティティ: [[set:14-hyperia-city]] [[location:hyperia-city]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Belle's City Guide** （#100）
  - 原文: "'It also has book recommendations and a recipe for something called 'the gray stuff'?' / —Cordelia, an Illumineer"
  - 要約: ベルの街ガイド（コーデリアが読む）。
  - エンティティ: [[set:14-hyperia-city]] [[character:cordelia]] [[location:hyperia-city]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Abigail Callaghan – Seasoned Test Pilot** （#108）
  - 原文: "'Ever wonder what's out in the Inklands? My Illumineer and I have seen so many things you wouldn't believe.'"
  - 要約: アビゲイル「インクランドの外に何があるか？私と私のイルミニアは信じられないものを見てきた」。グリマーは特定のイルミニアと組む。
  - エンティティ: [[set:14-hyperia-city]] [[location:inklands]] [[concept:illumineer]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Tadashi Hamada – Making Waves** （#112）
  - 原文: "'I've got to get these ink drops to Hiro and Honey Lemon before the lab closes!'"
  - 要約: タダシがインクドロップをヒロとハニー・レモンの研究室へ運ぶ。
  - エンティティ: [[set:14-hyperia-city]] [[concept:ink-drops]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Intimidation Tactics** （#128）
  - 原文: "'What were the ink drops doing here at Khan Stadium? We want answers, and you're going to give them to us.'"
  - 要約: 「なぜインクドロップがカーン・スタジアムに？」。シア・カーンの企業とインクドロップの関係を追う捜査。
  - エンティティ: [[set:14-hyperia-city]] [[concept:ink-drops]] [[character:shere-khan]] [[location:khan-stadium]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Abigail & Amelia – Gossiping Geese** （#143）
  - 原文: "'I say, did you see that inkcaster, Abigail?' / 'Simply marvelous, Amelia. I do enjoy how each one matches its Illumineer's interests.'"
  - 要約: 「インクキャスターはそれぞれ持ち主のイルミニアの趣味に合わせた形をしている」。インクキャスター設定の明示。
  - エンティティ: [[set:14-hyperia-city]] [[concept:inkcaster]] [[concept:illumineer]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Go Go Tomago – Working Late** （#145）
  - 原文: "'The numbers on these ink drops are unreal. I wonder if there's a way to use them to juice up an inkcaster.'"
  - 要約: 「インクドロップでインクキャスターを強化できないか」。
  - エンティティ: [[set:14-hyperia-city]] [[concept:ink-drops]] [[concept:inkcaster]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Hiro Hamada – Pioneering Inventor** （#150）
  - 原文: "'What Tadashi did with Baymax is incredible. But my brother never had access to ink drops.'"
  - 要約: ヒロ「兄はインクドロップを使えなかった」。
  - エンティティ: [[set:14-hyperia-city]] [[concept:ink-drops]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Honey Lemon – Endlessly Curious** （#151）
  - 原文: "'These geodes have really supercharged my research!'"
  - 要約: ハニー・レモン「このジオードで研究が飛躍した」。ジオード＝インクドロップの原料か。
  - エンティティ: [[set:14-hyperia-city]] [[concept:ink-drops]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[B] A Dark Age No More** （#162）
  - 原文: "'What strange rocks! I'd better take one to Merlin.'"
  - 要約: 「奇妙な石！マーリンに持っていこう」。
  - エンティティ: [[set:14-hyperia-city]] [[concept:ink-drops]] [[character:merlin]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[B] Raya – Determined Explorer** （#177）
  - 原文: "'There's still so much of Lorcana to explore.'"
  - 要約: ラーヤ「ロルカナにはまだ探検すべき場所がたくさん」。
  - エンティティ: [[set:14-hyperia-city]] [[location:lorcana]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[B] Napoleon – Patient Watchdog** （#179）
  - 原文: "'Sonny, I was asked to guard this door by my Illumineer, and that's just what I'm gonna do.'"
  - 要約: グリマーが自分のイルミニアの依頼で扉を守る。
  - エンティティ: [[set:14-hyperia-city]] [[concept:illumineer]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Arthur – Novice Blacksmith** （#185）
  - 原文: "'You need a strong arm and a strong mind to craft these ink drops.' / —Merlin"
  - 要約: マーリン「インクドロップを鍛造するには強い腕と強い心が必要」。インクドロップは鍛冶（Merlin's Shop and Smithy）で作られる。
  - エンティティ: [[set:14-hyperia-city]] [[concept:ink-drops]] [[character:merlin]] [[location:merlins-shop-and-smithy]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[B] Sir Ector – Blustery Knight** （#190）
  - 原文: "'I tell you, I won't have any of Marvin's ink drop nonsense, and that's final!'"
  - 要約: エクター卿「マーヴィン（マーリン）のインクドロップの戯言はごめんだ」。
  - エンティティ: [[set:14-hyperia-city]] [[concept:ink-drops]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Ink Explosion** （#198）
  - 原文: "'I prefer the term 'unanticipated rapid deconstruction.'' / —Honey Lemon"
  - 要約: インクの爆発（研究事故）。
  - エンティティ: [[set:14-hyperia-city]] [[concept:ink-drops]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Khan Transport Delivery / Khan Industries – Greenway Landmark** （#199/204）
  - 原文: "'What we sell is power. The power of convenience.' —Shere Khan / Shere Khan's business headquarters, home to an ink drop empire."
  - 要約: シア・カーンの企業カーン・インダストリーズは「インクドロップ帝国」の本拠地。
  - エンティティ: [[set:14-hyperia-city]] [[character:shere-khan]] [[location:khan-industries]] [[concept:ink-drops]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]

## ストーリー性のあるカード名
**ロケーション**: Port Authority – Center Hub; Merlin's Shop and Smithy – Magical Market; The Beanstalk – Onward and Upward; Land of the Dead – Marigold Bridge; Khan Stadium – State of the Art; Institute of Technology – Honey Lemon's Lab; Central Station – Transportation Hub; Khan Industries – Greenway Landmark

**アイテム**: Inkcaster Skates; Hyperia City Express; The Torn Corner; Belle's City Guide; Ancestral Guitar ほか

## 未確認・追加調査候補
- Martin＝イルミニア（set14 #4 で明示）。set5 の歌『Martin and the Flood』の内容（フラッド時の活躍？）は公式ストーリーで確認
- Cordelia（イルミニア）の公式プロフィール
- 「The Torn Corner」（破れた角）がセット10の破れたロアブックと関係するか

## 使えた/使えなかった情報源
- 使えた: GitHub `bertcafecito/disney-lorcana-datahub`（Lorcast API 月次スナップショット、2026-12-01 版で set14 と Q3 を収録）
- 使えなかった: api.lorcast.com 直接（proxy 403）
