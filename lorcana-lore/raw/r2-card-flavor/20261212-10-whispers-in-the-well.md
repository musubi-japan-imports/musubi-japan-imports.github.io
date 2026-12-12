---
stream: r2-card-flavor
topic: card-flavor-10-whispers-in-the-well
collected: 2026-12-12
method: Ravensburger 公式アプリのカードカタログ JSON（GitHub 上のミラー great-illuminary/lorcana-data, commit 8e7f301, 2026-07-12）からフレーバーテキストを機械抽出し、物語キーワード（Lorcana/Illumineer/Inklands/Illuminary/ink/flood/lore/glimmer/vine/crown/chromicon 等）で一次選別 → 手動で重要度付け・日本語要約
queries: ["gh search/repositories lorcana", "git clone great-illuminary/lorcana-data"]
source_en: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json
source_ja: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/ja/full.json
---

# Whispers in the Well （[[set:10-whispers-in-the-well]]）— カードのフレーバーテキストに見る物語

- カード数: 253（うちフレーバーテキストあり 124）
- 分類: Storyborn 137 / Dreamborn 30 / Floodborn 20
- 信頼度: すべて `official`（製品本体のカードテキスト。Ravensburger 公式アプリのデータを第三者が GitHub にミラーしたもの）。日本語公式訳はタカラトミー版データ（セット1〜4・Gateway・Deep Trouble の一部のみ）。
- 重要度: **A**=ロルカナ独自の設定・事件・固有名詞に直接触れる / **B**=世界観の補強 / **C**=背景描写のみ

## 物語的に重要なフレーバーテキスト

- **[A] The Great Illuminary – Abandoned Laboratory** （19/P3 EN 10）
  - 原文: "“Remember, we’re looking for clues to who tore up the lorebook pages.” / —Elisa Maza"
  - 要約: エリサ・メイザ「ロアブックのページを破いた犯人の手がかりを探すのよ」（大イルミナ・放棄された研究室）。セット10の謎の中心。
  - 再録: set10#68
  - エンティティ: [[set:10-whispers-in-the-well]] [[location:great-illuminary]] [[concept:lorebook]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Headless Manhorse – Manny** （4/204 EN 10）
  - 原文: "Manny was looking to get ahead, but he'd never considered that something in the Inkwell Caverns was looking for him."
  - 要約: ヘッドレス・マンホースのマニーは、インクウェル洞窟の何かが自分を探しているとは思わなかった。
  - エンティティ: [[set:10-whispers-in-the-well]] [[location:inkwell-caverns]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Webby Vanderquack – Knowledge Seeker** （9/204 EN 10）
  - 原文: "“If I’m correct, and I know I am, these are the plants from chapter 6 of Hana’s Herborium.'"
  - 要約: ウェビー「これはハナのハーバリウム第6章の植物よ」。イルミニア Hana の著作『Hana's Herborium』の初出。
  - エンティティ: [[set:10-whispers-in-the-well]] [[character:hana]] [[media:hanas-herborium]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Bagheera – Cautious Explorer** （12/204 EN 10）
  - 原文: "He had seen many strange things in the Mysterious Ruins, but the glowing river was the most concerning. It looked and moved like water but somehow felt . . . different."
  - 要約: バギーラは神秘の遺跡（Mysterious Ruins）で光る川を見た。水のように動くが何か…違う（インクの川）。
  - エンティティ: [[set:10-whispers-in-the-well]] [[location:mysterious-ruins]] [[concept:ink]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Search for Clues** （26/204 EN 10）
  - 原文: "Judy: “Wait, are these lorebook pages?” / Nick: “Looks like it, Carrots. Maybe that’s where the whispers come from!”"
  - 要約: ジュディ「これロアブックのページ？」ニック「たぶんな。囁き（whispers）はそこから来てるのかも！」
  - エンティティ: [[set:10-whispers-in-the-well]] [[concept:whisper]] [[concept:lorebook]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Lena Sabrewing – Mysterious Duck** （42/204 EN 10）
  - 原文: "'This is a strange kind of magic. These ‘whispers’ seem independent, but they're still incomplete.'"
  - 要約: レナ「奇妙な魔法。『囁き』は独立しているようで、まだ不完全」。
  - エンティティ: [[set:10-whispers-in-the-well]] [[concept:whisper]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Hook Hand – Unexpectedly Friendly** （78/204 EN 10）
  - 原文: "'You're a strange lookin' glimmer, ain'tcha?' he said to the whisper lingering uncertainly in the doorway. 'Welcome to the Snuggly Duckling!'"
  - 要約: フック・ハンド「変な見た目のグリマーだな」と戸口でためらう囁きに声をかけ、スナッグリー・ダックリングへ迎え入れる。囁き＝不完全なグリマー的存在。
  - エンティティ: [[set:10-whispers-in-the-well]] [[concept:whisper]] [[concept:glimmer]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Emily Quackfaster – Level-Headed Librarian** （80/204 EN 10）
  - 原文: "'Hana's Herborium? The book that Illumineer wrote? Our only copy has been checked out, sadly.'"
  - 要約: エミリー「ハナのハーバリウム？あのイルミニアが書いた本？唯一の蔵書は貸出中」。
  - エンティティ: [[set:10-whispers-in-the-well]] [[character:hana]] [[media:hanas-herborium]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Enigmatic Inkcaster** （100/204 EN 10）
  - 原文: "'Whoever's room this was, I think we just found their inkcaster.' / —Shanzay, an Illumineer"
  - 要約: シャンゼイ「この部屋の主が誰であれ、その人のインクキャスターを見つけたみたい」（謎のインクキャスター）。
  - エンティティ: [[set:10-whispers-in-the-well]] [[character:shanzay]] [[concept:inkcaster]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Diablo – Watchful Raven** （103/204 EN 10）
  - 原文: "'Be careful when gathering herbs in the Inkwell Caverns. You never know who's watching.' / —Hana's Herborium"
  - 要約: 『ハナのハーバリウム』より「インクウェル洞窟で薬草を集める時は注意。誰が見ているかわからない」。
  - エンティティ: [[set:10-whispers-in-the-well]] [[media:hanas-herborium]] [[location:inkwell-caverns]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Tinker Bell – Fancy Footwork** （106/204 EN 10）
  - 原文: "“Okay, now we know pixie dust doesn’t affect the torn lorebook pages. Thanks, Tink.”  / —Venturo, an Illumineer"
  - 要約: ヴェンチュロ「妖精の粉は破れたロアブックのページには効かないとわかった」。
  - 再録: set10#214
  - エンティティ: [[set:10-whispers-in-the-well]] [[character:venturo]] [[concept:lorebook]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Judy Hopps – On the Case** （137/204 EN 10）
  - 原文: "'More torn lorebook pages! Who could have done this?'"
  - 要約: ジュディ「また破れたロアブックのページ！誰がこんなことを？」
  - エンティティ: [[set:10-whispers-in-the-well]] [[concept:lorebook]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] The Sultan – Playful Monarch** （151/204 EN 10）
  - 原文: "Never mind what the Curator intended these trinkets for; the sultan found his own use for them soon enough."
  - 要約: キュレーター（Curator）がこれらの小物を何のために意図したにせよ、サルタンは独自の使い道を見つけた。謎の人物「Curator」の言及。
  - エンティティ: [[set:10-whispers-in-the-well]] [[character:the-curator]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Ink Amplifier** （167/204 EN 10）
  - 原文: "With a crackle of energy, the strange device lit up when the glimmers entered the study."
  - 要約: グリマーたちが書斎に入ると、奇妙な装置（インク・アンプリファイア）が光った。
  - エンティティ: [[set:10-whispers-in-the-well]] [[concept:ink-amplifier]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Putting It All Together** （196/204 EN 10）
  - 原文: "'Okay, so the ghostly glimmers were first seen here, and the trail of torn lorebook pages started in this part of the Illuminary . . .' / —Judy Hopps"
  - 要約: ジュディ「幽霊のようなグリマーが最初に目撃されたのはここ、破れたロアブックのページの跡はイルミナのこの部分から始まった…」
  - エンティティ: [[set:10-whispers-in-the-well]] [[concept:whisper]] [[concept:lorebook]] [[location:great-illuminary]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Violet Sabrewing – Senior Junior Woodchuck** （44/204 EN 10）
  - 原文: "'At last, an opportunity to earn my Mysterious Ruins Exploration badge!'"
  - 要約: ヴァイオレット「神秘の遺跡探検バッジを取るチャンス！」
  - エンティティ: [[set:10-whispers-in-the-well]] [[location:mysterious-ruins]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Webby Vanderquack – Mystery Enthusiast** （73/204 EN 10）
  - 原文: "“It’s happening! IT’S HAPPENING! There's a whisper nearby, and I get to see it!'"
  - 要約: ウェビー「近くに囁きがいる！見られるんだ！」
  - 再録: set10#211
  - エンティティ: [[set:10-whispers-in-the-well]] [[concept:whisper]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Peter Pan – High Flyer** （105/204 EN 10）
  - 原文: "“Wanna race? Last one through the Inkwell Caverns is a codfish!”"
  - 要約: ピーター「インクウェル洞窟を最後に抜けた奴はタラだ！」
  - エンティティ: [[set:10-whispers-in-the-well]] [[location:inkwell-caverns]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Chef Louis – In Over His Head** （140/204 EN 10）
  - 原文: "“When added to a clear soup, the pale, triple-pointed leaves of Trispiritus can have a restorative effect. CAUTION: DO NOT confuse it with Three Thorns, which causes itchy rashes.” / —Hana’s Herborium"
  - 要約: 『ハナのハーバリウム』より、トリスピリタスの葉の効能（スリー・ソーンズと混同注意）。
  - エンティティ: [[set:10-whispers-in-the-well]] [[media:hanas-herborium]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Cri-Kee – Good Luck Charm** （142/204 EN 10）
  - 原文: "“Small glimmers may feel safe in the jungle around the Mysterious Ruins, where they can easily go unnoticed.”  / —Hana’s Herborium"
  - 要約: 『ハナのハーバリウム』より「小さなグリマーは神秘の遺跡周辺のジャングルで安心できる」。
  - エンティティ: [[set:10-whispers-in-the-well]] [[media:hanas-herborium]] [[location:mysterious-ruins]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]

## ストーリー性のあるカード名・サブタイトル（ロケーション／アイテム／Floodborn・Dreamborn）

**ロケーション**: Castle Wyvern – Above the Clouds; Castle of the Horned King – Bastion of Evil; Duckburg – Funso’s Funzone; Illuminary Tunnels – Linked Caverns; Sleepy Hollow – The Bridge; The Bitterwood – Underground Forest; The Great Illuminary – Abandoned Laboratory; White Agony Plains – Golden Lagoon; Zootopia – Police Headquarters

**ロルカナ独自要素を含むアイテム/アクション名**: Enigmatic Inkcaster; Ink Amplifier; Inkrunner

**Floodborn / Dreamborn 版（サブタイトルに物語上の変容が表れる）**: Baloo – Carefree Bear (F); Basil – Tenacious Mouse (D); Clawhauser – Donut Detective (D); Daisy Duck – Ghost Finder (D); Daisy Duck – Paranormal Investigator (F); Daisy Duck – Sapphire Champion (D); Donald Duck – Ghost Hunter (D); Donald Duck – Ruby Champion (D); Elsa – Exploring the Unknown (D); Flash – Records Specialist (D); Gazelle – Ballad Singer (D); Goliath – Clan Leader (D); Goofy – Emerald Champion (D); Goofy – Galumphing Gumshoe (F); Goofy – Ghost Hunter (D); Higgins – Undercover Officer (D); Judy Hopps – Lead Detective (F); Magica De Spell – Conniving Sorceress (F); Mickey Mouse – Amber Champion (D); Mickey Mouse – Detective (D); Minnie Mouse – Amethyst Champion (D); Minnie Mouse – Ghost Hunter (D); Nick Wilde – Persistent Investigator (F); Nick Wilde – Sly Fox Sleuth (D); Pluto – Clever Cluefinder (D); Pluto – Steel Champion (D); Prince Charming – Protector of the Realm (D); Rapunzel – Ready for Adventure (D); Scrooge McDuck – Cavern Prospector (F); Scuttle – Birdbrained (D); Shere Khan – Fierce and Furious (F); The Headless Horseman – Cursed Rider (F); The Horned King – Wicked Ruler (F); Tinker Bell – Temperamental Fairy (F); Webby Vanderquack – Junior Prospector (F)


## 未確認・追加調査候補
- セットのテーマ説明文（製品パッケージ・公式サイト）はこのデータに含まれない → r1 の公式サイト調査と突き合わせ
- 日本語公式訳はセット5以降データ未収録（タカラトミー版の発売状況要確認）

## 使えた/使えなかった情報源
- 使えた: GitHub `great-illuminary/lorcana-data` の `data_existing/catalog/{en,ja}/full.json`（Ravensburger 公式アプリ API `api.lorcana.ravensburger.com` のスナップショット）
- 使えなかった: api.lorcast.com / lorcanajson.org / api.lorcana-api.com（プロキシで 403）

