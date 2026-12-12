---
stream: r2-card-flavor
topic: card-flavor-12-wilds-unknown
collected: 2026-12-12
method: Ravensburger 公式アプリのカードカタログ JSON（GitHub 上のミラー great-illuminary/lorcana-data, commit 8e7f301, 2026-07-12）からフレーバーテキストを機械抽出し、物語キーワード（Lorcana/Illumineer/Inklands/Illuminary/ink/flood/lore/glimmer/vine/crown/chromicon 等）で一次選別 → 手動で重要度付け・日本語要約
queries: ["gh search/repositories lorcana", "git clone great-illuminary/lorcana-data"]
source_en: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json
source_ja: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/ja/full.json
---

# Wilds Unknown （[[set:12-wilds-unknown]]）— カードのフレーバーテキストに見る物語

- カード数: 255（うちフレーバーテキストあり 137）
- 分類: Storyborn 130 / Dreamborn 55 / Floodborn 18
- 信頼度: すべて `official`（製品本体のカードテキスト。Ravensburger 公式アプリのデータを第三者が GitHub にミラーしたもの）。日本語公式訳はタカラトミー版データ（セット1〜4・Gateway・Deep Trouble の一部のみ）。
- 重要度: **A**=ロルカナ独自の設定・事件・固有名詞に直接触れる / **B**=世界観の補強 / **C**=背景描写のみ

## 物語的に重要なフレーバーテキスト

- **[A] Woody – Waiting for a Friend** （3/204 EN 12）
  - 原文: "'Starin’ over the jungle from this huge vine / I think back to when I was laughin’ and feelin’ fine / My friends were all around to welcome me back home / But now I’m lost in Lorcana and oh so alone'"
  - 要約: ウッディ（歌）「巨大なヴァインからジャングルを見下ろし…今はロルカナで迷子でひとりぼっち」。
  - 再録: set12#205
  - エンティティ: [[set:12-wilds-unknown]] [[concept:the-vine]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Alan-a-Dale – Loyal Bard** （7/204 EN 12）
  - 原文: "'When the vine was loomin' large / And had us all feelin' down / Ol' Martin stood up, took charge / And now we're Illuminary bound'"
  - 要約: アラン・ア・デイル（歌）「ヴァインがのしかかり皆落ち込んだ時、マーティンが立ち上がり、今やイルミナへ向かう」。
  - エンティティ: [[set:12-wilds-unknown]] [[concept:the-vine]] [[character:martin]] [[location:great-illuminary]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Dolores Madrigal – Hears Everything** （9/204 EN 12）
  - 原文: "'Amazu says he'll be back this way in a few weeks. He's stuck in the desert right now.'"
  - 要約: ドロレス「アマズは数週間後に戻ると言ってる。今は砂漠で足止め」。オリジナルキャラ Amazu の言及。
  - エンティティ: [[set:12-wilds-unknown]] [[character:amazu]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Metamorphosis** （31/204 EN 12）
  - 原文: "'The vine is full of flood ink. You won't believe what it can do with a little encouragement!' / —Isabela Madrigal"
  - 要約: イザベラ「ヴァインはフラッドのインクに満ちている。ちょっと後押しすると驚くことができる」。
  - エンティティ: [[set:12-wilds-unknown]] [[concept:the-vine]] [[event:the-flood]] [[concept:ink]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Lord MacGuffin – Clever Swordsman** （78/204 EN 12）
  - 原文: "'We'll find our way back to the Illuminary if we have to fight through every plant in Lorcana.'"
  - 要約: マクガフィン卿「ロルカナ中の植物と戦ってでもイルミナへの帰り道を見つける」。
  - エンティティ: [[set:12-wilds-unknown]] [[location:great-illuminary]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Pegasus – Searching High and Low** （106/204 EN 12）
  - 原文: "Lorcana had changed. It felt bigger somehow. But no matter how big it got, he was determined to find his friend."
  - 要約: ロルカナは変わった。なぜか「大きく」なったように感じる。それでもペガサスは友を探し続ける。ロルカナ拡大（Wilds Unknown）の示唆。
  - エンティティ: [[set:12-wilds-unknown]] [[location:lorcana]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Milo Thatch – Courageous Explorer** （108/204 EN 12）
  - 原文: "“Just think, Amazu—without the vine, we might never have discovered these ruins!'"
  - 要約: マイロ「アマズ、ヴァインがなければこの遺跡は発見できなかった！」
  - エンティティ: [[set:12-wilds-unknown]] [[character:amazu]] [[concept:the-vine]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Amazu's Inkcaster** （134/204 EN 12）
  - 原文: "'It always points the way to new adventures.' / —Amazu, an Illumineer"
  - 要約: イルミニアのアマズ「（このインクキャスターは）いつも新しい冒険への道を示す」。
  - エンティティ: [[set:12-wilds-unknown]] [[character:amazu]] [[concept:inkcaster]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Maleficent – Imperious Traveler** （44/P3 EN 12）
  - 原文: "“Bind this glimmer, fiendish flowers!'"
  - 要約: マレフィセント「このグリマーを縛れ、邪悪な花々よ！」
  - 再録: set12#55
  - エンティティ: [[set:12-wilds-unknown]] [[concept:glimmer]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Merida – Defiant Daughter** （69/204 EN 12）
  - 原文: "''Stay in camp, Merida.' 'Be an example, Merida.' What could it hurt to go out and explore? I'll stay on the vine and they'll never even know.'"
  - 要約: メリダ「キャンプにいろ、手本になれ…ヴァインの上にいればバレない」。
  - エンティティ: [[set:12-wilds-unknown]] [[concept:the-vine]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Donald Duck – Distracted Traveler** （84/204 EN 12）
  - 原文: "In the wilderness of Lorcana, a little luck goes a long way."
  - 要約: ロルカナの荒野では、少しの幸運が大いに役立つ。
  - 再録: set12#212
  - エンティティ: [[set:12-wilds-unknown]] [[location:lorcana]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Lyle Tiberius Rourke – Looking for His Moment** （105/204 EN 12）
  - 原文: "'You have to be ready to take advantage of any opportunity. And this vine? Looks like a pretty big opportunity.'"
  - 要約: ロークス「機会を逃すな。このヴァイン？大きなチャンスに見える」。
  - エンティティ: [[set:12-wilds-unknown]] [[concept:the-vine]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Robin Hood – Desert Wanderer** （137/204 EN 12）
  - 原文: "'I say, those glowing symbols look interesting. I think it's time to go in for a closer look!'"
  - 要約: ロビン・フッド「あの光る記号は面白そうだ」（砂漠の遺跡）。
  - エンティティ: [[set:12-wilds-unknown]] [[location:remote-inklands]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Card Advantage** （198/204 EN 12）
  - 原文: "'I didn't plant the vine! It was the Nine, the Nine!' / —Three of Spades"
  - 要約: スペードの3「ヴァインを植えたのは私じゃない！9だ、9だ！」（ジョーク）。
  - エンティティ: [[set:12-wilds-unknown]] [[concept:the-vine]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[C] Sneezy – Startlingly Loud** （42/204 EN 12）
  - 原文: "'Why did the vine have to have such big flo—ah-AH-CHOO!'"
  - 要約: スニージー「なんでヴァインの花はこんなに大き…ハクション！」
  - エンティティ: [[set:12-wilds-unknown]] [[concept:the-vine]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[C] Happy – Joyful Adventurer** （43/204 EN 12）
  - 原文: "'This vine looks mighty peculiar! You fellas think it'd be okay to touch it?'"
  - 要約: ハッピー「このヴァイン妙だぞ！触っても大丈夫かな？」
  - エンティティ: [[set:12-wilds-unknown]] [[concept:the-vine]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[C] Sleepy – Deep Sleeper** （44/204 EN 12）
  - 原文: "A warm breeze, fragrant smells, and a gently swinging vine . . . Who wouldn't fall asleep?"
  - 要約: 暖かい風、香り、揺れるヴァイン…眠くならないわけがない。
  - エンティティ: [[set:12-wilds-unknown]] [[concept:the-vine]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[C] The Witch – Wily Woodcarver** （74/204 EN 12）
  - 原文: "'This is the perfect place to set up shop! That vine adds just the right rustic feel.'"
  - 要約: 魔女「ここで店を開こう！ヴァインがいい素朴さを出してる」。
  - エンティティ: [[set:12-wilds-unknown]] [[concept:the-vine]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[C] Copper – Big Dog** （116/204 EN 12）
  - 原文: "'I'll clear this ol' vine out, if I have to do it one root at a time.'"
  - 要約: コッパー「根っこ一本ずつでもこのヴァインを片付けてやる」。
  - エンティティ: [[set:12-wilds-unknown]] [[concept:the-vine]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[C] Young Macintosh – Proud Son** （180/204 EN 12）
  - 原文: "'We've got the strength and we've got the swords. What vine could stand against all of that, right Da?'"
  - 要約: ヤング・マッキントッシュ「力も剣もある。どんなヴァインも敵じゃない」。
  - エンティティ: [[set:12-wilds-unknown]] [[concept:the-vine]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[C] Lord Macintosh – Wiry and High-Strung** （181/204 EN 12）
  - 原文: "'Clan Macintosh fears no flower, vine, or tree. We dinnae mess with shrubs, though.'"
  - 要約: マッキントッシュ卿「花もヴァインも木も恐れぬ。低木は別だが」。
  - エンティティ: [[set:12-wilds-unknown]] [[concept:the-vine]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]

## ストーリー性のあるカード名・サブタイトル（ロケーション／アイテム／Floodborn・Dreamborn）

**ロケーション**: Andy's Room – Home Base; Casa Madrigal – Courtyard; Fat Cat's Club – Seedy Headquarters; Leviathan's Lair – Dangerous Ground; Pizza Planet – Spaceport; Remote Inklands – Desert Ruins; Ring of Stones – Place of Legends; The Island of Nomanisan – Syndrome's Headquarters

**ロルカナ独自要素を含むアイテム/アクション名**: Amazu's Inkcaster

**Floodborn / Dreamborn 版（サブタイトルに物語上の変容が表れる）**: Agustin Madrigal – Exceptionally Kind (D); Alma Madrigal – Keeper of the Flame (F); Ariel – Curious Traveler (D); Bruno Madrigal – Oasis Oracle (D); Buzz Lightyear – Jungle Ranger (F); Chip – Team Player (D); Cinderella – Resourceful Traveler (D); Cruella De Vil – Judgmental Traveler (D); Daisy Duck – Trendy Traveler (D); Dale – Ready for His Shot (D); Diablo – Stone Servant (D); Donald Duck – Distracted Traveler (D); Edna Mode – Super Suit Designer (D); Fat Cat – Criminal Businessman (D); Fergus – Outpost Builder (D); Gadget Hackwrench – Resourceful Mechanic (D); Gizmoduck – Duckburg Defender (D); Goofy – Determined Traveler (D); Gosalyn Mallard – The Quiverwing Quack (D); Helga Sinclair – Prepared for Anything (D); Isabela Madrigal – Caring Cultivator (F); Isabela Madrigal – Perfectly in Control (D); Jebidiah Farnsworth – Cookie (D); Julieta Madrigal – Caring Baker (D); Kida – Crystal Scion (F); Luisa Madrigal – Confident Climber (F); Luisa Madrigal – No Pressure (D); Lyle Tiberius Rourke – Crystallized Commander (F); Maleficent – Imperious Traveler (D); Merida – Gifted Archer (F); Mickey Mouse – Expedition Leader (D); Mickey Mouse – Experienced Traveler (D); Milo Thatch – Courageous Explorer (D); Milo Thatch – Getting His Hands Dirty (D); Minnie Mouse – Practical Traveler (D); Pegasus – Searching High and Low (D); Pepa Madrigal – Calm Before the Storm (D); Peter Pan – Searching Far and Wide (D); Pluto – Vigilant Traveler (D); Pocahontas – Steadfast Traveler (D); Prince Eric – Noble Swordsman (D); Queen of Hearts – Impatient Traveler (D); Robin Hood – Desert Wanderer (D); Snow White – Merry as the Morning (D); Syndrome – Out for Revenge (D); The Leviathan – Guardian of Atlantis (D); Ursula – Deal Maker (D); Vincenzo Santorini – On the Run (D); Woody – Jungle Guide (F); Zipper – Big Helper (F)


## 未確認・追加調査候補
- セットのテーマ説明文（製品パッケージ・公式サイト）はこのデータに含まれない → r1 の公式サイト調査と突き合わせ
- 日本語公式訳はセット5以降データ未収録（タカラトミー版の発売状況要確認）

## 使えた/使えなかった情報源
- 使えた: GitHub `great-illuminary/lorcana-data` の `data_existing/catalog/{en,ja}/full.json`（Ravensburger 公式アプリ API `api.lorcana.ravensburger.com` のスナップショット）
- 使えなかった: api.lorcast.com / lorcanajson.org / api.lorcana-api.com（プロキシで 403）

