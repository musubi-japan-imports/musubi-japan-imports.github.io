---
stream: r2-card-flavor
topic: card-flavor-07-archazias-island
collected: 2026-12-12
method: Ravensburger 公式アプリのカードカタログ JSON（GitHub 上のミラー great-illuminary/lorcana-data, commit 8e7f301, 2026-07-12）からフレーバーテキストを機械抽出し、物語キーワード（Lorcana/Illumineer/Inklands/Illuminary/ink/flood/lore/glimmer/vine/crown/chromicon 等）で一次選別 → 手動で重要度付け・日本語要約
queries: ["gh search/repositories lorcana", "git clone great-illuminary/lorcana-data"]
source_en: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json
source_ja: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/ja/full.json
---

# Archazia’s Island （[[set:07-archazias-island]]）— カードのフレーバーテキストに見る物語

- カード数: 220（うちフレーバーテキストあり 124）
- 分類: Storyborn 140 / Dreamborn 23 / Floodborn 24
- 信頼度: すべて `official`（製品本体のカードテキスト。Ravensburger 公式アプリのデータを第三者が GitHub にミラーしたもの）。日本語公式訳はタカラトミー版データ（セット1〜4・Gateway・Deep Trouble の一部のみ）。
- 重要度: **A**=ロルカナ独自の設定・事件・固有名詞に直接触れる / **B**=世界観の補強 / **C**=背景描写のみ

## 物語的に重要なフレーバーテキスト

- **[A] Amber Coil** （41/204 EN 7）
  - 原文: "Martin smiled as the coil snapped into place and he felt a surge of healing energy."
  - 要約: マーティンにコイルが嵌まると癒しのエネルギーが湧いた。コイル（インク色別の装具）とイルミニアのマーティン（set14 #4 で 'Martin the Illumineer'）。
  - エンティティ: [[set:07-archazias-island]] [[concept:coil]] [[character:martin]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Jafar – Newly Crowned** （51/204 EN 7）
  - 原文: "'Now that the Hexwell Crown is finally mine, no force in Lorcana can stand against me!'"
  - 要約: ジャファー「ヘックスウェル・クラウンがついに我が物に。ロルカナのいかなる力も我に抗えぬ！」（セット7の結末→セット8『Reign of Jafar』）。
  - エンティティ: [[set:07-archazias-island]] [[character:jafar]] [[concept:hexwell-crown]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Archimedes – Exceptional Owl** （76/204 EN 7）
  - 原文: "Archazia’s library was a treasure trove of knowledge even for such an educated owl."
  - 要約: アーケイジアの図書館は博識なフクロウ（アルキメデス）にとっても知識の宝庫だった。
  - エンティティ: [[set:07-archazias-island]] [[character:archazia]] [[location:archazias-island]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Restoring the Crown** （83/204 EN 7）
  - 原文: "The Hexwell surged with pure creative energy, fusing the crown’s pieces in a final burst of power."
  - 要約: ヘックスウェルが純粋な創造エネルギーで脈動し、王冠の破片が最後の力の奔流で融合した。「Hexwell」は王冠と別の力の源泉として登場。
  - エンティティ: [[set:07-archazias-island]] [[concept:hexwell-crown]] [[concept:hexwell]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Amethyst Coil** （84/204 EN 7）
  - 原文: "Shanzay's coil flared, sending a tendril of mystical energy toward the damaged glimmer."
  - 要約: シャンゼイのコイルが輝き、傷ついたグリマーへ神秘のエネルギーを送った。オリジナルキャラ Shanzay。
  - エンティティ: [[set:07-archazias-island]] [[character:shanzay]] [[concept:coil]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Baymax – Low Battery** （87/204 EN 7）
  - 原文: "“Processing data from Archazia's thought scrolls is taking a great deal of power. Extreme battery saver protocol engaged.”"
  - 要約: ベイマックス「アーケイジアの思考の巻物（thought scrolls）のデータ処理で電力を大量消費」。
  - エンティティ: [[set:07-archazias-island]] [[character:archazia]] [[concept:thought-scrolls]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Hiro Hamada – Future Champion** （90/204 EN 7）
  - 原文: "Even with a mind as brilliant as his, the mixed ink was a unique puzzle to solve."
  - 要約: ヒロの頭脳でも、ミックスインクは独特なパズルだった。
  - エンティティ: [[set:07-archazias-island]] [[concept:mixed-ink]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Basil – Secret Informer** （93/204 EN 7）
  - 原文: "'The final part of the crown! Jafar will be pleased.'"
  - 要約: バジル「王冠の最後の欠片！ジャファーが喜ぶ」。
  - エンティティ: [[set:07-archazias-island]] [[character:basil]] [[concept:hexwell-crown]] [[character:jafar]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Emerald Coil** （120/204 EN 7）
  - 原文: "The coil Martin wore lifted his spirits as well as his body."
  - 要約: マーティンのコイルは体だけでなく心も軽くした。
  - エンティティ: [[set:07-archazias-island]] [[concept:coil]] [[character:martin]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Ruby Coil** （149/204 EN 7）
  - 原文: "Venturo felt a spark from his arm coil, and energy flooded his strained muscles."
  - 要約: ヴェンチュロの腕のコイルが火花を放ち、緊張した筋肉にエネルギーが満ちた。
  - エンティティ: [[set:07-archazias-island]] [[character:venturo]] [[concept:coil]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Gaetan Moliere – The Mole** （158/204 EN 7）
  - 原文: "'Fascinating. This shouldn't exist, yet it does. It may be older than the Great Illuminary itself.'"
  - 要約: ガエタン「ありえないものが存在する。大イルミナよりも古いかもしれない」（アーケイジアの島の古代性）。
  - エンティティ: [[set:07-archazias-island]] [[location:great-illuminary]] [[location:archazias-island]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Jasmine – Inspired Researcher** （173/204 EN 7）
  - 原文: "'Oh, this is wonderful! I knew Archazia's thought scrolls would be worth a little extra effort!'"
  - 要約: ジャスミン「アーケイジアの思考の巻物は手間をかける価値があると思ってた！」
  - エンティティ: [[set:07-archazias-island]] [[character:archazia]] [[concept:thought-scrolls]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Jafar – Aspiring Ruler** （190/204 EN 7）
  - 原文: "“At last, both halves of the crown belong to me!”"
  - 要約: ジャファー「ついに王冠の両半分が我が手に！」
  - エンティティ: [[set:07-archazias-island]] [[character:jafar]] [[concept:hexwell-crown]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Steel Coil** （203/204 EN 7）
  - 原文: "As the coil clicked onto Shanzay's arm, she felt a strengthened sense of clarity."
  - 要約: コイルがシャンゼイの腕にはまると、明晰さが増した。
  - エンティティ: [[set:07-archazias-island]] [[character:shanzay]] [[concept:coil]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Suzy – Master Seamstress** （8/204 EN 7）
  - 原文: "The devoted mice were excited to surprise Cinderella with a new dress. Smiling, Archazia gave them a spool of magic thread. “This will make it perfect,” she said."
  - 要約: アーケイジアがネズミたちに魔法の糸を渡し、シンデレラのドレス作りを手伝う。
  - エンティティ: [[set:07-archazias-island]] [[character:archazia]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Mariano Guzman – Handsome Suitor** （16/204 EN 7）
  - 原文: "The puzzles of the heart are trickier than anything Archazia could come up with."
  - 要約: 心のパズルはアーケイジアの仕掛けより難しい（アーケイジアは仕掛け・謎の作り手）。
  - エンティティ: [[set:07-archazias-island]] [[character:archazia]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Pascal – Garden Chameleon** （19/204 EN 7）
  - 原文: "Once Pascal got into Archazia’s flowerbeds, there was no getting him out."
  - 要約: パスカルはアーケイジアの花壇に入り込んで出てこない。
  - エンティティ: [[set:07-archazias-island]] [[character:archazia]] [[location:archazias-island]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Pepa Madrigal – Sensitive Sister** （37/204 EN 7）
  - 原文: "Archazia’s calming presence helped Pepa dispel her dark mood."
  - 要約: アーケイジアの穏やかな存在がペパの暗い気分を晴らした。
  - エンティティ: [[set:07-archazias-island]] [[character:archazia]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Magical Maneuvers** （80/204 EN 7）
  - 原文: "“Oh, I’m sure it’s fine if we move these traps around. Archazia won't mind a little magic.” / —Flora"
  - 要約: フローラ「罠を動かしてもアーケイジアは気にしないわ」（島には罠がある）。
  - エンティティ: [[set:07-archazias-island]] [[character:archazia]] [[location:archazias-island]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Cheshire Cat – Perplexing Feline** （91/204 EN 7）
  - 原文: "'He's not your average cat, after all. Then again, what cat is?' / —Archazia"
  - 要約: アーケイジア「（チェシャ猫は）普通の猫じゃない。でも普通の猫って何？」
  - エンティティ: [[set:07-archazias-island]] [[character:archazia]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Queen of Hearts – Losing Her Temper** （122/204 EN 7）
  - 原文: "Something told the Illumineers she'd had enough of the obstacles."
  - 要約: イルミニアたちは、女王が障害にうんざりしたと察した。
  - エンティティ: [[set:07-archazias-island]] [[concept:illumineer]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Toulouse – Artistic Kitten** （165/204 EN 7）
  - 原文: "He squeezed more paint from the tube and wiggled in delight. Archazia was fun, even if she was a giant owl. She had so many new colors to paint with!"
  - 要約: トゥルーズ「アーケイジアは巨大なフクロウでも楽しい」。アーケイジア＝巨大なフクロウ。
  - エンティティ: [[set:07-archazias-island]] [[character:archazia]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Marie – Favored Kitten** （166/204 EN 7）
  - 原文: "'Find yourself another Illumineer. This one's taken.'"
  - 要約: マリー「別のイルミニアを探して。この人は私のものよ」（グリマーとイルミニアの絆）。
  - エンティティ: [[set:07-archazias-island]] [[concept:illumineer]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Heihei – Rambling Rooster** （185/204 EN 7）
  - 原文: "Archazia: “Why is he wearing a coconut?” / Shanzay: “It’s probably better not to ask.”"
  - 要約: アーケイジア「なぜ（ヘイヘイは）ココナッツを被ってるの？」シャンゼイ「聞かない方がいいわ」。
  - エンティティ: [[set:07-archazias-island]] [[character:archazia]] [[character:shanzay]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[C] Restoring the Heart** （39/204 EN 7）
  - 原文: "The moment her heart was returned, greenery burst to life and restored Te Fiti to her rightful form."
  - 要約: 心が戻るとテ・フィティが本来の姿に戻った（映画の再現）。
  - エンティティ: [[set:07-archazias-island]] 
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]

## ストーリー性のあるカード名・サブタイトル（ロケーション／アイテム／Floodborn・Dreamborn）

**ロルカナ独自要素を含むアイテム/アクション名**: Amber Coil; Amethyst Coil; Emerald Coil; Ink Geyser; Ruby Coil; Steel Coil

**Floodborn / Dreamborn 版（サブタイトルに物語上の変容が表れる）**: Anna – Ice Breaker (D); Basil – Secret Informer (D); Baymax – Giant Robot (F); Beast – Frustrated Designer (D); Belle – Mechanic Extraordinaire (F); Bolt – Superdog (F); Bucky – Nutty Rascal (D); Calhoun – Battle-Tested (D); Calhoun – Courageous Rescuer (F); Daisy Duck – Multitalented Pirate (D); Donald Duck – Flustered Sorcerer (D); Donald Duck – Lively Pirate (D); Elsa – Ice Maker (F); Giant Cobra – Ghostly Serpent (D); Heihei – Expanded Consciousness (F); Heihei – Rambling Rooster (D); Hiro Hamada – Armor Designer (F); Iago – Giant Spectral Parrot (D); Jafar – Aspiring Ruler (D); Jafar – Newly Crowned (D); Lady – Miss Park Avenue (F); Maid Marian – Badminton Ace (D); Mickey Mouse – Inspirational Warrior (D); Mirabel Madrigal – Musically Talented (F); Miss Bianca – Unwavering Agent (D); Mr. Smee – Efficient Captain (D); Mufasa – Among the Stars (F); Mulan – Imperial General (F); Pete – Space Pirate (F); Queen of Hearts – Unpredictable Bully (F); Rajah – Ghostly Tiger (D); Razoul – Menacing Guard (D); Te Kā – Elemental Terror (F); Thunderbolt – Wonder Dog (F); Wendy Darling – Pirate Queen (D); Yzma – Above It All (F)


## 未確認・追加調査候補
- セットのテーマ説明文（製品パッケージ・公式サイト）はこのデータに含まれない → r1 の公式サイト調査と突き合わせ
- 日本語公式訳はセット5以降データ未収録（タカラトミー版の発売状況要確認）

## 使えた/使えなかった情報源
- 使えた: GitHub `great-illuminary/lorcana-data` の `data_existing/catalog/{en,ja}/full.json`（Ravensburger 公式アプリ API `api.lorcana.ravensburger.com` のスナップショット）
- 使えなかった: api.lorcast.com / lorcanajson.org / api.lorcana-api.com（プロキシで 403）

