---
stream: r2-card-flavor
topic: card-flavor-05-shimmering-skies
collected: 2026-12-12
method: Ravensburger 公式アプリのカードカタログ JSON（GitHub 上のミラー great-illuminary/lorcana-data, commit 8e7f301, 2026-07-12）からフレーバーテキストを機械抽出し、物語キーワード（Lorcana/Illumineer/Inklands/Illuminary/ink/flood/lore/glimmer/vine/crown/chromicon 等）で一次選別 → 手動で重要度付け・日本語要約
queries: ["gh search/repositories lorcana", "git clone great-illuminary/lorcana-data"]
source_en: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json
source_ja: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/ja/full.json
---

# Shimmering Skies （[[set:05-shimmering-skies]]）— カードのフレーバーテキストに見る物語

- カード数: 216（うちフレーバーテキストあり 110）
- 分類: Storyborn 101 / Dreamborn 29 / Floodborn 23
- 信頼度: すべて `official`（製品本体のカードテキスト。Ravensburger 公式アプリのデータを第三者が GitHub にミラーしたもの）。日本語公式訳はタカラトミー版データ（セット1〜4・Gateway・Deep Trouble の一部のみ）。
- 重要度: **A**=ロルカナ独自の設定・事件・固有名詞に直接触れる / **B**=世界観の補強 / **C**=背景描写のみ

## 物語的に重要なフレーバーテキスト

- **[A] Gazelle – Pop Star** （11/204 EN 5）
  - 原文: "“Good evening, Lorcana! We’re here tonight to celebrate what’s possible when we stand together as one.”"
  - 要約: ガゼル「こんばんは、ロルカナ！団結した時に何が可能かを祝う夜です」。セット5の祝祭（大イルミナの舞踏会）。
  - エンティティ: [[set:05-shimmering-skies]] [[location:lorcana]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Moana – Determined Explorer** （18/204 EN 5）
  - 原文: "“Investigate every part of the Illuminary, find the chromicons, restore the Illuminary, how hard can it—wait, what was that noise?”"
  - 要約: モアナ「イルミナを隅々まで調べ、クロミコンを見つけ、イルミナを修復する」。セット5の主題＝大イルミナ修復とクロミコン。
  - エンティティ: [[set:05-shimmering-skies]] [[concept:chromicon]] [[location:great-illuminary]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Alan-a-Dale – Rockin' Rooster** （20/204 EN 5）
  - 原文: "'Thank you! Now here's a little ditty for our floodborn friends that we call 'Martin and the Flood.''"
  - 要約: アラン・ア・デイル「フラッドボーンの友へ贈る小唄、『マーティンとフラッド』」。オリジナルキャラ「マーティン」（後に set14 でイルミニアと明記）の初出級。フラッドでの出来事を歌った曲か。
  - エンティティ: [[set:05-shimmering-skies]] [[character:martin]] [[concept:floodborn]] [[event:the-flood]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Minnie Mouse – Compassionate Friend** （24/204 EN 5）
  - 原文: "“Oh my! Is that part of the Illuminary? I have to go help!”"
  - 要約: ミニー「あれはイルミナの一部？助けなきゃ！」（大イルミナの崩落）。
  - エンティティ: [[set:05-shimmering-skies]] [[location:great-illuminary]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] White Rabbit – Royal Herald** （43/204 EN 5）
  - 原文: "“Oh me, oh my! Did a piece just fall off the Illuminary?! I’ve got to tell someone before it’s too late, late, late!'"
  - 要約: 白ウサギ「イルミナから欠片が落ちた？！手遅れになる前に知らせなきゃ」。大イルミナ崩壊の危機。
  - エンティティ: [[set:05-shimmering-skies]] [[location:great-illuminary]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Hypnotic Strength** （59/204 EN 5）
  - 原文: "Suddenly, Basil felt a strong desire to find the broken crown."
  - 要約: 突然、バジルは壊れた王冠を探したい強い欲求に駆られた（ジャファーの催眠）。
  - エンティティ: [[set:05-shimmering-skies]] [[character:basil]] [[concept:hexwell-crown]] [[character:jafar]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Half Hexwell Crown** （65/204 EN 5）
  - 原文: "The broken crown holds dark and mysterious powers."
  - 要約: 壊れた王冠は暗く神秘的な力を持つ。
  - エンティティ: [[set:05-shimmering-skies]] [[concept:hexwell-crown]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Amethyst Chromicon** （66/204 EN 5）
  - 原文: "“Seek not power for its own sake.”  / —Inscription"
  - 要約: アメジスト・クロミコンの銘文「力のために力を求めるな」。
  - エンティティ: [[set:05-shimmering-skies]] [[concept:chromicon]] [[concept:ink-colors]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Hypnotic Deduction** （94/204 EN 5）
  - 原文: "“A security device! Easily defeated, of course. Once I make room for the crown, I . . . can . . . bring . . . it . . . to . . . him."
  - 要約: バジル（催眠中）「王冠のための場所を空けたら…それを…彼に…届ける」。
  - エンティティ: [[set:05-shimmering-skies]] [[character:basil]] [[concept:hexwell-crown]] [[character:jafar]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Emerald Chromicon** （100/204 EN 5）
  - 原文: "“Trust in the winds of change.”  / —Inscription"
  - 要約: エメラルド・クロミコンの銘文「変化の風を信じよ」。
  - エンティティ: [[set:05-shimmering-skies]] [[concept:chromicon]] [[concept:ink-colors]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Glimmer vs Glimmer** （130/204 EN 5）
  - 原文: "Hades: “Listen, kid. If I'm gettin’ banished back to the lorebook, you're going with me.” / Hercules: “We’ll see about that.”"
  - 要約: ハデス「ロアブックに追放され戻されるなら、お前も道連れだ」。グリマーは倒されるとロアブックに戻される（banished back to the lorebook）という世界設定。
  - エンティティ: [[set:05-shimmering-skies]] [[concept:lorebook]] [[concept:glimmer]] [[character:hades]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Ruby Chromicon** （134/204 EN 5）
  - 原文: "“Leave fear behind.” / —Inscription"
  - 要約: ルビー・クロミコンの銘文「恐れを置いていけ」。
  - エンティティ: [[set:05-shimmering-skies]] [[concept:chromicon]] [[concept:ink-colors]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] The Queen – Cruelest of All** （139/204 EN 5）
  - 原文: "She'd seen what the ink could do for other glimmers. What could it do for her?"
  - 要約: 女王はインクが他のグリマーにもたらしたものを見た。自分には何をしてくれる？（インクによる変身・強化への欲望）
  - エンティティ: [[set:05-shimmering-skies]] [[concept:ink]] [[concept:glimmer]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Vision of the Future** （160/204 EN 5）
  - 原文: "“We must repair the Illuminary before it’s too late. And we’ll need these devices, these chromicons, to fix it.”"
  - 要約: 「手遅れになる前にイルミナを修復しなければ。そのためにクロミコンという装置が必要だ」（Vision of the Future）。
  - エンティティ: [[set:05-shimmering-skies]] [[concept:chromicon]] [[location:great-illuminary]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Basil's Magnifying Glass** （166/204 EN 5）
  - 原文: "“I say, a piece of the Hexwell Crown!” —Basil"
  - 要約: バジル「おや、ヘックスウェル・クラウンの欠片だ！」
  - エンティティ: [[set:05-shimmering-skies]] [[concept:hexwell-crown]] [[character:basil]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Sapphire Chromicon** （168/204 EN 5）
  - 原文: "'Knowledge is eternal.' / —Inscription"
  - 要約: サファイア・クロミコンの銘文「知識は永遠なり」。
  - エンティティ: [[set:05-shimmering-skies]] [[concept:chromicon]] [[concept:ink-colors]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Jafar – Tyrannical Hypnotist** （172/204 EN 5）
  - 原文: "'No one will keep me from the broken crown!'"
  - 要約: ジャファー「誰にも壊れた王冠を渡さぬ！」ジャファーが王冠争奪に参入。
  - エンティティ: [[set:05-shimmering-skies]] [[character:jafar]] [[concept:hexwell-crown]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Rudy – Groove Disrupter** （174/204 EN 5）
  - 原文: "“The Illuminary can’t handle this much groove! We have to keep the noise down or it’ll fall apart for sure!”"
  - 要約: ルーディ「イルミナはこれほどのグルーヴに耐えられない！静かにしないと崩れる！」
  - エンティティ: [[set:05-shimmering-skies]] [[location:great-illuminary]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Steel Chromicon** （202/204 EN 5）
  - 原文: "'Strong in will, strong in battle.' / —Inscription"
  - 要約: スチール・クロミコンの銘文「意志強き者、戦いに強し」。
  - エンティティ: [[set:05-shimmering-skies]] [[concept:chromicon]] [[concept:ink-colors]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Nala – Mischievous Cub** （3/P2 EN 5）
  - 原文: "The Lorcana Hide-and-Seek Championship was hers for the taking."
  - 要約: 「ロルカナかくれんぼ選手権」はナラのもの。ロルカナ内の祝祭・イベント。
  - 再録: set5#2
  - エンティティ: [[set:05-shimmering-skies]] [[location:lorcana]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Monstro – Whale of a Whale** （52/204 EN 5）
  - 原文: "The great beast breached the surface of the Azurite Sea, and the cry went out, “Monstro! Monstro!'"
  - 要約: 巨鯨モンストロがアズライト海の水面に現れる。アズライト海の初出級。
  - エンティティ: [[set:05-shimmering-skies]] [[location:azurite-sea]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Denahi – Avenging Brother** （115/204 EN 5）
  - 原文: "'You'll pay for what you've done! I'll track you all the way to the Azurite Sea if I have to!'"
  - 要約: デナヒ「アズライト海の果てまで追ってやる！」
  - エンティティ: [[set:05-shimmering-skies]] [[location:azurite-sea]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Scrooge McDuck – Afficionado of Antiquities** （140/204 EN 5）
  - 原文: "'The secret room should be right here! Ach, I cannot believe I paid a whole penny for this map.'"
  - 要約: スクルージ「秘密の部屋はここのはず！この地図に1ペニーも払ったとは」。
  - エンティティ: [[set:05-shimmering-skies]] [[location:great-illuminary]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Kronk – Unlicensed Investigator** （178/204 EN 5）
  - 原文: "'Maybe this one's a chromicon. Probably not. I really should have paid more attention when that wizard guy was talking . . .'"
  - 要約: クロンク「これがクロミコン？たぶん違う。あの魔法使いの話をもっと聞いておけば…」。
  - エンティティ: [[set:05-shimmering-skies]] [[concept:chromicon]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[C] Stitch – Team Underdog** （6/P2 EN 5）
  - 原文: "He’s not the biggest glimmer on the team, but he still packs a wallop."
  - 要約: 「チームで一番大きなグリマーではないが…」。「グリマー」が作中呼称として使われる例。
  - 再録: set5#171
  - エンティティ: [[set:05-shimmering-skies]] [[concept:glimmer]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[C] Taffyta Muttonfudge – Ruthless Rival** （103/204 EN 5）
  - 原文: "“There’s not a glimmer that can keep up with me. You might as well quit now.”"
  - 要約: 「私についてこれるグリマーはいない」。
  - エンティティ: [[set:05-shimmering-skies]] [[concept:glimmer]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]

## ストーリー性のあるカード名・サブタイトル（ロケーション／アイテム／Floodborn・Dreamborn）

**ロケーション**: Bad-Anon – Villain Support Center; Elsa's Ice Palace – Place of Solitude; Merlin's Cottage – The Wizard's Home; Pride Lands – Jungle Oasis; Rapunzel's Tower – Secluded Prison; Ratigan's Party – Seedy Back Room; Seven Dwarfs' Mine – Secure Fortress; Sherwood Forest – Outlaw Hideaway; Sugar Rush Speedway – Starting Line; The Great Illuminary – Radiant Ballroom; The Library – A Gift for Belle; Tropical Rainforest – Jaguar Lair

**ロルカナ独自要素を含むアイテム/アクション名**: Amethyst Chromicon; Emerald Chromicon; Half Hexwell Crown; Ruby Chromicon; Sapphire Chromicon; Steel Chromicon

**Floodborn / Dreamborn 版（サブタイトルに物語上の変容が表れる）**: Anna – Eager Acolyte (D); Archimedes – Electrified Owl (F); Arthur – King Victorious (F); Bashful – Adoring Knight (D); Belle – Of the Ball (D); Clarabelle – Light on Her Hooves (F); Cogsworth – Illuminary Watchman (D); Donald Duck – Focused Flatfoot (D); Donald Duck – Pie Slinger (F); Dopey – Knight Apprentice (D); Elsa – The Fifth Spirit (D); Fix-It Felix, Jr. – Niceland Steward (F); Gaston – Pure Paragon (D); Grumpy – Skeptical Knight (D); Happy – Lively Knight (D); HeiHei – Protective Rooster (D); Jafar – Tyrannical Hypnotist (D); King Candy – Sweet Abomination (F); Kristoff – Reindeer Keeper (D); Kronk – Head of Security (F); Kronk – Unlicensed Investigator (D); Maid Marian – Lady of the Lists (D); Maleficent – Formidable Queen (F); Merlin – Intellectual Visionary (F); Mickey Mouse – Enthusiastic Dancer (D); Minnie Mouse – Dazzling Dancer (D); Minnie Mouse – Drum Major (F); Minnie Mouse – Quick-Thinking Inventor (D); Mother Gothel – Unwavering Schemer (F); Pete – Games Referee (D); Pete – Wrestling Champ (D); Prince John – Opportunistic Briber (D); Ratigan – Party Crasher (F); Ratigan – Raging Rat (D); Robin Hood – Sneaky Sleuth (F); Sleepy – Sluggish Knight (D); Sneezy – Noisy Knight (D); Snow White – Fair-Hearted (D); Taffyta Muttonfudge – Sour Speedster (F); The Queen – Fairest of All (F); Vanellope von Schweetz – Candy Mechanic (D); Vanellope von Schweetz – Sugar Rush Princess (F); Yzma – Unjustly Treated (D)


## 未確認・追加調査候補
- セットのテーマ説明文（製品パッケージ・公式サイト）はこのデータに含まれない → r1 の公式サイト調査と突き合わせ
- 日本語公式訳はセット5以降データ未収録（タカラトミー版の発売状況要確認）

## 使えた/使えなかった情報源
- 使えた: GitHub `great-illuminary/lorcana-data` の `data_existing/catalog/{en,ja}/full.json`（Ravensburger 公式アプリ API `api.lorcana.ravensburger.com` のスナップショット）
- 使えなかった: api.lorcast.com / lorcanajson.org / api.lorcana-api.com（プロキシで 403）

