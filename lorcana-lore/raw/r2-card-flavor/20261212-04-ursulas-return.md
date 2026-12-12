---
stream: r2-card-flavor
topic: card-flavor-04-ursulas-return
collected: 2026-12-12
method: Ravensburger 公式アプリのカードカタログ JSON（GitHub 上のミラー great-illuminary/lorcana-data, commit 8e7f301, 2026-07-12）からフレーバーテキストを機械抽出し、物語キーワード（Lorcana/Illumineer/Inklands/Illuminary/ink/flood/lore/glimmer/vine/crown/chromicon 等）で一次選別 → 手動で重要度付け・日本語要約
queries: ["gh search/repositories lorcana", "git clone great-illuminary/lorcana-data"]
source_en: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json
source_ja: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/ja/full.json
---

# Ursula's Return （[[set:04-ursulas-return]]）— カードのフレーバーテキストに見る物語

- カード数: 185（うちフレーバーテキストあり 95）
- 分類: Storyborn 80 / Dreamborn 29 / Floodborn 25
- 信頼度: すべて `official`（製品本体のカードテキスト。Ravensburger 公式アプリのデータを第三者が GitHub にミラーしたもの）。日本語公式訳はタカラトミー版データ（セット1〜4・Gateway・Deep Trouble の一部のみ）。
- 重要度: **A**=ロルカナ独自の設定・事件・固有名詞に直接触れる / **B**=世界観の補強 / **C**=背景描写のみ

## 物語的に重要なフレーバーテキスト

- **[A] Mulan – Enemy of Entanglement** （37/P1 EN 4）
  - 原文: "Ursula’s messengers fled, leaving behind tendrils of dark ink."
  - 要約: アースラの使者は暗いインクの触手を残して逃げ去った。「エンタングル（絡め取られた）」グリマーの事件。
  - 再録: quest1#115
  - エンティティ: [[set:04-ursulas-return]] [[character:ursula]] [[concept:entangled-glimmer]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Belle – Accomplished Mystic** （41/P3 EN 4）
  - 原文: "The mixed ink had changed more than just the rose."
  - 要約: 混ざり合ったインク（mixed ink）は薔薇以外のものも変えた。ミックスインク概念の初出級。
  - 再録: set4#36, set9#40
  - エンティティ: [[set:04-ursulas-return]] [[concept:mixed-ink]] [[character:belle]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Mirabel Madrigal – Prophecy Finder** （19/204 EN 4、日本語名: ミラベル・マドリガル – 予言を探す者）
  - 原文: "'Why would Bruno break this prophecy? Could it be something dangerous? We have to find out!'"
  - 日本語公式訳: 「「ブルーノはどうしてこの予言を壊したの？何か危険なことなの？確かめなきゃ！」」
  - 要約: ミラベル「なぜブルーノはこの予言を壊したの？危険なもの？突き止めなきゃ」。セット4のマドリガル家の予言探索。
  - エンティティ: [[set:04-ursulas-return]] [[character:mirabel-madrigal]] [[concept:prophecy]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Flotsam – Ursula's "Baby"** （43/204 EN 4、日本語名: フロットサム – アースラの”かわいい子分”）
  - 原文: "“Now the crown and the trident are mine!” —Ursula"
  - 日本語公式訳: 「「これで王冠とトライデントは両方ともあたしのものよ！」 / ― アースラ」
  - 要約: アースラ「これで王冠も三叉槍も私のもの！」
  - エンティティ: [[set:04-ursulas-return]] [[character:ursula]] [[concept:hexwell-crown]] [[concept:triton-trident]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Jetsam – Ursula's "Baby"** （46/204 EN 4、日本語名: ジェットサム – アースラの”かわいい子分”）
  - 原文: "He snatched the trident from the betrayed glimmer."
  - 日本語公式訳: 「彼は裏切られたグリマーからトライデントをひったくった。」
  - 要約: ジェットサムが裏切られたグリマーから三叉槍をひったくる。
  - エンティティ: [[set:04-ursulas-return]] [[character:ursula]] [[concept:triton-trident]] [[concept:glimmer]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Ursula – Mad Sea Witch** （57/204 EN 4、日本語名: アースラ – 荒れ狂う海の魔女）
  - 原文: "“After her, Flotsam! I can’t rule Lorcana without the Hexwell Crown!”"
  - 日本語公式訳: 「「あのアバズレを追いかけるんだよ、フロットサム！ロルカナを支配するにはヘックスウェルの王冠が必要なんだ！」」
  - 要約: アースラ「ヘックスウェル・クラウンがなければロルカナを支配できない！」。ヘックスウェル・クラウンの初出。
  - エンティティ: [[set:04-ursulas-return]] [[concept:hexwell-crown]] [[character:ursula]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Ursula’s Plan** （63/204 EN 4、日本語名: アースラの計画）
  - 原文: "“With both the crown and the trident, together we would be unstoppable!”"
  - 日本語公式訳: 「「王冠とトライデントが揃った今、あたしたちは無敵だよ！」」
  - 要約: 「王冠と三叉槍が揃えば、我々は無敵！」
  - エンティティ: [[set:04-ursulas-return]] [[concept:hexwell-crown]] [[concept:triton-trident]] [[character:ursula]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Mystical Rose** （64/204 EN 4、日本語名: 神秘の薔薇）
  - 原文: "Ink surrounded Belle's last hope to heal the Beast. With no other choice, she reached out for it . . ."
  - 日本語公式訳: 「野獣を癒す最後の望みはインクに包まれていました。手が尽きたベルはとうとうその薔薇に手を伸ばしました…」
  - 要約: ベルは野獣を癒す最後の望み（インクに包まれた薔薇）に手を伸ばす。
  - エンティティ: [[set:04-ursulas-return]] [[character:belle]] [[concept:ink]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Ursula’s Trickery** （96/204 EN 4、日本語名: アースラの策略）
  - 原文: "“How dare you double-cross me!” Ursula shouted, lunging at the other glimmer."
  - 日本語公式訳: 「「このあたしを裏切るなんて、よくも！」そう叫びながら、アースラはもう一人のグリマーに飛びかかった。」
  - 要約: アースラ「よくも裏切ったね！」ともう一人のグリマーに飛びかかる（アースラ同士/グリマー同士の対立）。
  - エンティティ: [[set:04-ursulas-return]] [[character:ursula]] [[concept:glimmer]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Hades – Meticulous Plotter** （145/204 EN 4、日本語名: ハデス – 緻密な計略家）
  - 原文: "“This neat little scheme has Ursula's tentacles all over it. That sneaky sea witch . . . Wait! I can use this. She can keep those obnoxious Illumineers busy while I roll out my own plan.”"
  - 日本語公式訳: 「「この小賢しい計画にはアースラの触手がびっしり絡んでるな。あのずる賢い海の魔女め…待てよ！こいつは使えるぞ。ウッザいイルミニアどもにはあの女の相手をさせておいて、その間に俺の計画を進めりゃあいいんだ」」
  - 要約: ハデス「この計画にはアースラの触手が絡んでいる…使える。彼女に厄介なイルミニアを足止めさせ、自分の計画を進めよう」。ハデスの暗躍。
  - エンティティ: [[set:04-ursulas-return]] [[character:hades]] [[character:ursula]] [[concept:illumineer]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] John Silver – Terror of the Realm** （148/204 EN 4、日本語名: ジョン・シルバー – 宙域の恐怖）
  - 原文: "“Strange things be at the edge of the map: sea witches, entangled glimmers, and whatnot. I’ll stay with me ship, thank you.”"
  - 日本語公式訳: 「「地図の端にゃあ奇妙なもんがある。海の魔女達、カラミティになっちまったグリマー、その他もろもろな。俺は自分の船に残るさ、ありがとよ」」
  - 要約: ジョン・シルバー「地図の端には奇妙なものがある。海の魔女、絡め取られたグリマー…」。
  - エンティティ: [[set:04-ursulas-return]] [[concept:entangled-glimmer]] [[concept:edge-of-lorcana]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Luisa Madrigal – Magically Strong One** （47/204 EN 4、日本語名: ルイーサ・マドリガル – 魔法の力持ち）
  - 原文: "“This rock? No problem. Go get that prophecy, hermana!”"
  - 日本語公式訳: 「「こんな岩？楽勝。ほら、予言を取っておいで！」」
  - 要約: ルイーサ「この岩は任せて。予言を取りに行って！」
  - 再録: set9#58
  - エンティティ: [[set:04-ursulas-return]] [[concept:prophecy]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Pico – Helpful Toucan** （55/204 EN 4、日本語名: ピコ – お助けオオハシ）
  - 原文: "He spotted a mysterious glow in the mountains nearby. Could it be the missing piece of the prophecy?"
  - 日本語公式訳: 「彼は近くの山の中に不思議な輝きを見つけた。もしかして、あの予言の欠けているピースなのでは？」
  - 要約: ピコが山に謎の輝きを見つける。予言の失われた欠片か？
  - エンティティ: [[set:04-ursulas-return]] [[concept:prophecy]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] We Don’t Talk About Bruno** （97/204 EN 4、日本語名: We Don’t Talk About Bruno）
  - 原文: "Your fate is sealed when your prophecy is read!"
  - 日本語公式訳: 「予言が運命を決める！」
  - 要約: 予言が読まれた時、運命は決まる（We Don't Talk About Bruno）。
  - エンティティ: [[set:04-ursulas-return]] [[concept:prophecy]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Flynn Rider – Frenemy** （106/204 EN 4、日本語名: フリン・ライダー – 薄情者）
  - 原文: "“You guys look busy—I'll just keep an eye on this lore for you.”"
  - 日本語公式訳: 「「みんな忙しそうだな…このロアは俺が見張っとくよ」」
  - 要約: フリン「忙しそうだな、このロアは俺が見張っとくよ」。
  - エンティティ: [[set:04-ursulas-return]] [[concept:lore]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]

## ストーリー性のあるカード名・サブタイトル（ロケーション／アイテム／Floodborn・Dreamborn）

**ロケーション**: Ariel’s Grotto – A Secret Place; Atlantica – Concert Hall; Casa Madrigal – Casita; Hidden Cove – Tranquil Haven; Snuggly Duckling – Disreputable Pub; The Underworld – River Styx; The Wall – Border Fortress; Thebes – The Big Olive; Training Grounds – Impossible Pillar; Ursula’s Garden – Full of the Unfortunate; Ursula’s Lair – Eye of the Storm; Winter Camp – Medical Tent

**ロルカナ独自要素を含むアイテム/アクション名**: Hidden Inkcaster

**Floodborn / Dreamborn 版（サブタイトルに物語上の変容が表れる）**: Aladdin – Brave Rescuer (F); Anna – True-Hearted (D); Ariel – Sonic Warrior (F); Aurora – Lore Guardian (F); Belle – Accomplished Mystic (F); Belle – Untrained Mystic (D); Cinderella – Melody Weaver (D); Daisy Duck – Musketeer Spy (D); Diablo – Devoted Herald (F); Donald Duck – Buccaneer (D); Donald Duck – Musketeer Soldier (D); Flotsam & Jetsam – Entangling Eels (F); Flotsam – Ursula's "Baby" (D); Goofy – Musketeer Swordsman (D); Gunther – Interior Designer (D); Jasmine – Desert Warrior (D); Jetsam – Ursula's "Baby" (D); John Silver – Terror of the Realm (D); LeFou – Opportunistic Flunky (D); Li Shang – Imperial Captain (D); Li Shang – Valorous General (F); Mickey Mouse – Musketeer Captain (F); Mickey Mouse – Playful Sorcerer (F); Minnie Mouse – Musketeer Champion (D); Mirabel Madrigal – Gift of the Family (D); Mulan – Elite Archer (F); Pegasus – Cloud Racer (F); Pete – Born to Cheat (D); Piglet – Sturdy Swordsman (D); Prince Eric – Seafaring Prince (D); Prince Eric – Ursula's Groom (F); Prince Phillip – Vanquisher of Foes (F); Prince Phillip – Warden of the Woods (D); Sisu – Empowered Sibling (F); The Queen – Diviner (D); Tor – Florist (D); Triton – Champion of Atlantica (F); Triton – Young Prince (D); Ursula – Eric's Bride (F); Ursula – Mad Sea Witch (D); Ursula – Sea Witch Queen (F)


## 未確認・追加調査候補
- セットのテーマ説明文（製品パッケージ・公式サイト）はこのデータに含まれない → r1 の公式サイト調査と突き合わせ
- 日本語公式訳はセット5以降データ未収録（タカラトミー版の発売状況要確認）

## 使えた/使えなかった情報源
- 使えた: GitHub `great-illuminary/lorcana-data` の `data_existing/catalog/{en,ja}/full.json`（Ravensburger 公式アプリ API `api.lorcana.ravensburger.com` のスナップショット）
- 使えなかった: api.lorcast.com / lorcanajson.org / api.lorcana-api.com（プロキシで 403）

