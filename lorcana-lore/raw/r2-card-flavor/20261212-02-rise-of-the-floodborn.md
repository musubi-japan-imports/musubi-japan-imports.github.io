---
stream: r2-card-flavor
topic: card-flavor-02-rise-of-the-floodborn
collected: 2026-12-12
method: Ravensburger 公式アプリのカードカタログ JSON（GitHub 上のミラー great-illuminary/lorcana-data, commit 8e7f301, 2026-07-12）からフレーバーテキストを機械抽出し、物語キーワード（Lorcana/Illumineer/Inklands/Illuminary/ink/flood/lore/glimmer/vine/crown/chromicon 等）で一次選別 → 手動で重要度付け・日本語要約
queries: ["gh search/repositories lorcana", "git clone great-illuminary/lorcana-data"]
source_en: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json
source_ja: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/ja/full.json
---

# Rise of the Floodborn （[[set:02-rise-of-the-floodborn]]）— カードのフレーバーテキストに見る物語

- カード数: 199（うちフレーバーテキストあり 145）
- 分類: Storyborn 104 / Dreamborn 32 / Floodborn 28
- 信頼度: すべて `official`（製品本体のカードテキスト。Ravensburger 公式アプリのデータを第三者が GitHub にミラーしたもの）。日本語公式訳はタカラトミー版データ（セット1〜4・Gateway・Deep Trouble の一部のみ）。
- 重要度: **A**=ロルカナ独自の設定・事件・固有名詞に直接触れる / **B**=世界観の補強 / **C**=背景描写のみ

## 物語的に重要なフレーバーテキスト

- **[A] Elsa – Gloves Off** （19/P1 EN 2）
  - 原文: "The power of ice may not stop the flood, but it will help protect Lorcana."
  - 要約: 氷の力ではフラッド（洪水）を止められないが、ロルカナを守る助けになる。
  - 再録: set2#39, set9#48
  - エンティティ: [[set:02-rise-of-the-floodborn]] [[event:the-flood]] [[location:lorcana]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] The Sorcerer's Spellbook** （68/204 EN 2、日本語名: 魔法使いの呪文書）
  - 原文: "Illumineers seek the power of knowledge—but must be aware of the price."
  - 日本語公式訳: 「イルミニアは知識の力を求める…ただし、その代償には気を付けなければならない。」
  - 要約: イルミニアは知識の力を求めるが、その代償に注意しなければならない。イルミニアの性格づけ。
  - エンティティ: [[set:02-rise-of-the-floodborn]] [[concept:illumineer]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Cheshire Cat – Always Grinning** （74/204 EN 2、日本語名: チェシャ猫 – ニヤニヤニャーニャー）
  - 原文: "Alice felt quite confused. “But I don’t see much ink here at all. How can the flood still be changing the Inklands?” / “Things are always changing, you know,” said the cat. “It would be quite a change if they didn’t.”"
  - 日本語公式訳: 「アリスはとても混乱しました。「でもここにはインクなんて全然ないわ。なのに、この洪水はインクランドを変化させ続けてるの？」 / 「物事は変化し続けるものなんだニャ」猫は言いました。「変化が止まったりしたら、それこそ大変な変化だニャ」」
  - 要約: アリス「インクがほとんどないのに、なぜフラッドはまだインクランドを変え続けるの？」チェシャ猫「物事は常に変わるものさ」。フラッドが土地を変容させ続けている描写。
  - エンティティ: [[set:02-rise-of-the-floodborn]] [[event:the-flood]] [[location:inklands]] [[concept:ink]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Queen of Hearts – Impulsive Ruler** （119/204 EN 2、日本語名: ハートの女王 – 衝動的な支配者）
  - 原文: "The glow of lore in the flood caught her eye. “The spellbook!” she cried. “Don’t let it get away!”"
  - 日本語公式訳: 「フラッドの中のロアの輝きが女王の目をとらえた。「呪文書だ！」女王は叫んだ。「取り逃がすんじゃないよ！」」
  - 要約: ハートの女王がフラッドの中にロアの輝きを見つけ「呪文書だ！逃がすな！」と叫ぶ。流出した呪文書（Sorcerer's Spellbook 系）の争奪。
  - 再録: set9#123
  - エンティティ: [[set:02-rise-of-the-floodborn]] [[concept:lore]] [[event:the-flood]] [[concept:sorcerers-spellbook]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Peter Pan's Dagger** （135/204 EN 2、日本語名: ピーター・パンの短剣）
  - 原文: "Like so much other lore, Peter Pan's dagger was safe in the Great Illuminary until the flood."
  - 日本語公式訳: 「他の無数のロアと同様、ピーター・パンの短剣も大イルミナで安全に保管されていた。フラッドが起こるまでは。」
  - 要約: ピーター・パンの短剣を含む多くのロアは、フラッドまで大イルミナ（Great Illuminary）に安全に保管されていた。大イルミナ＝ロアの保管庫。
  - エンティティ: [[set:02-rise-of-the-floodborn]] [[location:great-illuminary]] [[concept:lore]] [[event:the-flood]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Basil – Perceptive Investigator** （140/204 EN 2、日本語名: バジル – 鋭い私立探偵）
  - 原文: "'There is no question: something is afoot in the Great Illuminary.'"
  - 日本語公式訳: 「「疑問の余地はない。この大イルミナで何かが進行しているのだ」」
  - 要約: バジル「大イルミナで何かが進行している、疑いの余地はない」。大イルミナ内部の陰謀の予兆。
  - エンティティ: [[set:02-rise-of-the-floodborn]] [[location:great-illuminary]] [[character:basil]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Judy Hopps – Optimistic Officer** （152/204 EN 2、日本語名: ジュディ・ホップス – やる気いっぱいの警官）
  - 原文: "'I’ll get to the bottom of what happened with that locked lorebook. You can count on me!'"
  - 日本語公式訳: 「「ロアの書に何が起こったのか、必ず真相を突き止めるわ。私に任せて！」」
  - 要約: ジュディ「鍵のかかったロアブック（lorebook）に何が起きたのか突き止める」。ロアブックという概念の初出級。
  - エンティティ: [[set:02-rise-of-the-floodborn]] [[concept:lorebook]] [[character:judy-hopps]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Chief Bogo – Respected Officer** （175/204 EN 2、日本語名: ボゴ署長 – 一目置かれた警官）
  - 原文: "“We can confirm the ink flood was caused by an explosion. We have it under control—now clear the area.”"
  - 日本語公式訳: 「「インクの大量漏洩は爆発が原因であることが確認されました。状況は制御下にあります…この場所から解散してください」」
  - 要約: ボゴ署長「インクのフラッドは爆発によるものと確認された」。フラッドの原因＝爆発という作中証言。
  - エンティティ: [[set:02-rise-of-the-floodborn]] [[event:the-flood]] [[concept:ink]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Pinocchio – On the Run** （57/204 EN 2、日本語名: ピノキオ – 逃走中）
  - 原文: "He raced into the Inklands without a thought."
  - 日本語公式訳: 「ピノキオは考えるより早く、インクランドに駆け込みました。」
  - 要約: ピノキオが考えもなくインクランドへ駆け込む。
  - エンティティ: [[set:02-rise-of-the-floodborn]] [[location:inklands]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Little John – Loyal Friend** （84/204 EN 2、日本語名: リトル・ジョン – 義理堅い友）
  - 原文: "'What’s the rush, Rob? Take a load off! There’s plenty of time to go lookin’ for lore lost in that crazy ink.'"
  - 日本語公式訳: 「「何あわててんだ、ロビン？しっかり休もうぜ！イカレたインクに流されたロアを探しに行く時間なら、まだたっぷりあるさ」」
  - 要約: リトル・ジョン「イカれたインクに流されたロア（物語の欠片）を探しに行く時間はたっぷりある」。フラッドでロアが流出したことを示す。
  - エンティティ: [[set:02-rise-of-the-floodborn]] [[concept:lore]] [[event:the-flood]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Hiram Flaversham – Toymaker** （149/204 EN 2、日本語名: ヒーラム・フラバーシャム – おもちゃ職人）
  - 原文: "His creations are even more wondrous with the Illuminary's resources at his fingertips."
  - 日本語公式訳: 「大イルミナの資材を使えるようになった今、彼の作品はこれまで以上に素晴らしいものになる。」
  - 要約: 大イルミナの資材が使えるようになり、ハイラム・フレイバーシャムの発明はさらに素晴らしくなった。グリマーが大イルミナで働く描写。
  - エンティティ: [[set:02-rise-of-the-floodborn]] [[location:great-illuminary]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Prince Charming – Heir to the Throne** （157/204 EN 2、日本語名: プリンス・チャーミング – 王位継承者）
  - 原文: "He’d searched across the Inklands for the young woman who’d stolen his heart at the ball, only to find more mysteries."
  - 日本語公式訳: 「舞踏会で彼の心を奪った乙女を求めてインクランド中を探したが、見つかったのはさらなる謎ばかりだった。」
  - 要約: プリンス・チャーミングは舞踏会の乙女を探してインクランド中を巡ったが、見つかったのはさらなる謎だった。
  - エンティティ: [[set:02-rise-of-the-floodborn]] [[location:inklands]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Falling Down the Rabbit Hole** （162/204 EN 2、日本語名: うさぎの穴をまっさかさま）
  - 原文: "Down, down, down she went, floating in a swirl of ink. How curious!"
  - 日本語公式訳: 「下へ、下へ、もっと下へ。アリスはインクの渦の中に浮かんでいました。とっても不思議！」
  - 要約: アリスがインクの渦に浮かびながら落ちていく（兎の穴＝インクの渦として再解釈）。
  - エンティティ: [[set:02-rise-of-the-floodborn]] [[concept:ink]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Sardine Can** （170/204 EN 2、日本語名: イワシの空き缶）
  - 原文: "“Flight 3759 boarding now! Let’s go get that lore!” / —Orville"
  - 日本語公式訳: 「「３７５９便、搭乗開始！あのロアを取りに出発だぁ！」 / ― オービル」
  - 要約: オービル「3759便、搭乗開始！ロアを取りに行こう！」グリマーによるロア回収。
  - エンティティ: [[set:02-rise-of-the-floodborn]] [[concept:lore]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Donald Duck – Deep-Sea Diver** （178/204 EN 2、日本語名: ドナルドダック – 深海ダイバー）
  - 原文: "“You go ahead, Minnie! I’m going to see if there’s any lore over here.”"
  - 日本語公式訳: 「「先に行って、ミニー！僕はここにロアがないか調べてみるよ」」
  - 要約: ドナルド「ミニー、先に行って！こっちにロアがないか見てくる」（深海でのロア探し）。
  - エンティティ: [[set:02-rise-of-the-floodborn]] [[concept:lore]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Eli La Bouff – Big Daddy** （179/204 EN 2、日本語名: イーライ・ラバフ – ビッグ・ダディ）
  - 原文: "“I don’t suppose y’all could whip up some more magical beignets with them inkcasters?”"
  - 日本語公式訳: 「「諸君のそのインクキャスターとやらで、もっとたくさん魔法のベニエをこさえたりできないものかね？」」
  - 要約: イーライ・ラ・ブッフ「そのインクキャスターで魔法のベニエをもっと作れないか？」。インクキャスター（イルミニアの道具）の初出級。
  - エンティティ: [[set:02-rise-of-the-floodborn]] [[concept:inkcaster]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Hercules – Divine Hero** （181/204 EN 2、日本語名: ヘラクレス – 神聖なるヒーロー）
  - 原文: "A good guy to have around when something wrecks your inkworks."
  - 日本語公式訳: 「君のインク作品が台無しにされそうな時、そばにいてもらえると頼もしいヤツだ。」
  - 要約: 「何かが君のインク作品（inkworks）を壊しそうな時、そばにいると頼もしい」。
  - エンティティ: [[set:02-rise-of-the-floodborn]] [[concept:ink]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Lawrence – Jealous Manservant** （186/204 EN 2、日本語名: ローレンス – 妬み深い従者）
  - 原文: "In this new world, the crown could finally be his."
  - 日本語公式訳: 「この新しい世界でなら、ついに王冠が彼のものになるかもしれない。」
  - 要約: 「この新しい世界でなら、王冠はついに自分のものになる」。グリマーにとってロルカナは「新しい世界」。
  - 再録: set9#187
  - エンティティ: [[set:02-rise-of-the-floodborn]] [[location:lorcana]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]

## ストーリー性のあるカード名・サブタイトル（ロケーション／アイテム／Floodborn・Dreamborn）

**ロルカナ独自要素を含むアイテム/アクション名**: The Sorcerer's Spellbook

**Floodborn / Dreamborn 版（サブタイトルに物語上の変容が表れる）**: Alice – Growing Girl (D); Arthur – Trained Swordsman (D); Arthur – Wizard's Apprentice (D); Basil – Great Mouse Detective (F); Basil – Of Baker Street (D); Beast – Forbidding Recluse (D); Beast – Tragic Hero (F); Belle – Hidden Archer (F); Caterpillar – Calm and Collected (D); Cheshire Cat – From the Shadows (F); Chief Bogo – Respected Officer (D); Cinderella – Knight in Training (D); Cinderella – Stouthearted (F); Cogsworth – Grandfather Clock (F); Cruella De Vil – Fashionable Cruiser (D); Cruella De Vil – Perfectly Wretched (F); Daisy Duck – Secret Agent (D); Donald Duck – Deep-Sea Diver (D); Donald Duck – Not Again! (D); Donald Duck – Perfect Gentleman (F); Enchantress – Unexpected Judge (D); Fairy Godmother – Mystic Armorer (F); Felicia – Always Hungry (D); Fidget – Ratigan's Henchman (D); Flynn Rider – His Own Biggest Fan (F); Gaston – Baritone Bully (D); Goofy – Knight for a Day (D); HeiHei – Persistent Presence (D); Hercules – Divine Hero (F); Jafar – Dreadnought (F); Lady Tremaine – Imperious Queen (F); Lumiere – Hotheaded Candelabra (D); Minnie Mouse – Stylish Surfer (D); Minnie Mouse – Wide-Eyed Diver (F); Mulan – Reflecting (F); Pinocchio – On the Run (F); Prince Charming – Heir to the Throne (D); Prince John – Greediest of All (D); Queen of Hearts – Quick-Tempered (D); Queen of Hearts – Sensing Weakness (F); Rapunzel – Gifted Artist (F); Ratigan – Criminal Mastermind (D); Raya – Leader of Heart (F); Robin Hood – Capable Fighter (D); Snow White – Well Wisher (F); The Prince – Never Gives Up (D); The Queen – Commanding Presence (F); Tiana – Celebrating Princess (D); Tigger – One of a Kind (D); Yzma – Scary Beyond All Reason (F)


## 未確認・追加調査候補
- セットのテーマ説明文（製品パッケージ・公式サイト）はこのデータに含まれない → r1 の公式サイト調査と突き合わせ
- 日本語公式訳はセット5以降データ未収録（タカラトミー版の発売状況要確認）

## 使えた/使えなかった情報源
- 使えた: GitHub `great-illuminary/lorcana-data` の `data_existing/catalog/{en,ja}/full.json`（Ravensburger 公式アプリ API `api.lorcana.ravensburger.com` のスナップショット）
- 使えなかった: api.lorcast.com / lorcanajson.org / api.lorcana-api.com（プロキシで 403）

