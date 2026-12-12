---
stream: r2-card-flavor
topic: card-flavor-11-winterspell
collected: 2026-12-12
method: Ravensburger 公式アプリのカードカタログ JSON（GitHub 上のミラー great-illuminary/lorcana-data, commit 8e7f301, 2026-07-12）からフレーバーテキストを機械抽出し、物語キーワード（Lorcana/Illumineer/Inklands/Illuminary/ink/flood/lore/glimmer/vine/crown/chromicon 等）で一次選別 → 手動で重要度付け・日本語要約
queries: ["gh search/repositories lorcana", "git clone great-illuminary/lorcana-data"]
source_en: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json
source_ja: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/ja/full.json
---

# Winterspell （[[set:11-winterspell]]）— カードのフレーバーテキストに見る物語

- カード数: 253（うちフレーバーテキストあり 135）
- 分類: Storyborn 153 / Dreamborn 24 / Floodborn 18
- 信頼度: すべて `official`（製品本体のカードテキスト。Ravensburger 公式アプリのデータを第三者が GitHub にミラーしたもの）。日本語公式訳はタカラトミー版データ（セット1〜4・Gateway・Deep Trouble の一部のみ）。
- 重要度: **A**=ロルカナ独自の設定・事件・固有名詞に直接触れる / **B**=世界観の補強 / **C**=背景描写のみ

## 物語的に重要なフレーバーテキスト

- **[A] John Smith – Snow Tracker** （15/204 EN 11）
  - 原文: "'Interesting. These animal tracks lead away from the vine. But toward what?'"
  - 要約: ジョン・スミス「動物の足跡はヴァイン（巨大蔓）から離れていく。でも何へ向かって？」セット11でヴァイン初出。
  - エンティティ: [[set:11-winterspell]] [[concept:the-vine]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Anna – Little Sister** （52/204 EN 11）
  - 原文: "Even in the deep forest, Anna could see the vine poking above the treetops."
  - 要約: 深い森の中からでも、木々の上にヴァインが突き出ているのが見えた。
  - 再録: set11#209
  - エンティティ: [[set:11-winterspell]] [[concept:the-vine]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Mystical Inkcaster** （66/204 EN 11）
  - 原文: "'We need your help. Show us what you've got.' / —Shanzay, an Illumineer"
  - 要約: シャンゼイ「あなたの助けが必要。実力を見せて」。
  - エンティティ: [[set:11-winterspell]] [[character:shanzay]] [[concept:inkcaster]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Freeze the Vine** （96/204 EN 11）
  - 原文: "'There's only one way to stop this vine. Wait, no . . . It's full of mixed ink? There's too much! I can't control it!'"
  - 要約: 「このヴァインを止める方法は一つ…待って、ミックスインクだらけ？多すぎる！制御できない！」（Freeze the Vine）。
  - エンティティ: [[set:11-winterspell]] [[concept:the-vine]] [[concept:mixed-ink]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Elsa – Concerned Sister** （125/204 EN 11）
  - 原文: "'The vine is worse than I thought. I'll have to take care of this myself.'"
  - 要約: エルサ「ヴァインは思ったより酷い。私が何とかしなきゃ」。
  - 再録: set11#215
  - エンティティ: [[set:11-winterspell]] [[concept:the-vine]] [[character:elsa]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Winterspell** （199/204 EN 11）
  - 原文: "'Well, that backfired. Anyone know how to thaw an Illuminary?' / —Shanzay, an Illumineer"
  - 要約: シャンゼイ「裏目に出たわね。イルミナの解凍方法知ってる人？」（Winterspell の呪文が大イルミナを凍らせた）。
  - エンティティ: [[set:11-winterspell]] [[character:shanzay]] [[location:great-illuminary]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Nani – No Worries** （184/204 EN 11）
  - 原文: "“For a warming winter tea, add the following Lorcana spices to your cup: frosted peppercorns, silver cardamom, wishing star anise.” / —Hana’s Herborium"
  - 要約: 『ハナのハーバリウム』より冬のお茶のレシピ（ロルカナのスパイス：霜の胡椒、銀のカルダモン、願い星アニス）。
  - エンティティ: [[set:11-winterspell]] [[media:hanas-herborium]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]

## ストーリー性のあるカード名・サブタイトル（ロケーション／アイテム／Floodborn・Dreamborn）

**ロケーション**: Beast's Castle – Winter Gardens; Darkwing Tower – Icy Headquarters; Game Preserve – Protected Land; Graveyard of Christmas Future – Lonely Resting Place; Scrooge's Counting House – Ebenezer's Office; The Frozen Vine – Monstrous Plant; Zootopia – Tundratown

**ロルカナ独自要素を含むアイテム/アクション名**: Freeze the Vine; Infra-Pink Ultra Scan Specs; Mystical Inkcaster

**Floodborn / Dreamborn 版（サブタイトルに物語上の変容が表れる）**: Angela – Night Warrior (D); Anna – Soothing Sister (F); Copper – Champion of the Forest (F); Darkwing Duck – Dashing Gadgeteer (D); Elsa – Ice Artisan (F); Grand Councilwoman – Galactic Authority (D); Heihei – Persistent Presence (D); John Smith – Undaunted Protector (D); Judy Hopps – Snowball Patrol (D); Kristoff – Icy Explorer (D); Launchpad – Hideout Defender (D); Li Shang – Valiant Leader (F); Lilo – Bundled Up (D); Lilo – Rock Star (F); Marshmallow – Cranky Climber (D); McHorn – Ice-Cold Officer (D); Mickey Mouse – Snowboard Ace (D); Morgana Macawber – Reformed Spellcaster (F); Nani – Stage Manager (D); Negaduck – Public Enemy Number One (F); Piglet – Cocoa Maker (F); Pleakley – Arctic Naturalist (D); Pocahontas – Following the Wind (D); Pocahontas – Peacekeeper (F); Prince Naveen – Bundled Up (D); Scrooge McDuck – Ghostly Ebenezer (D); Scrooge McDuck – Reformed Ebenezer (F); Sven – Leaping Reindeer (D); Tiana – Warm and Happy (D); Tinker Bell – Snowflake Collector (D); Tod – Knows All the Tricks (F)


## 未確認・追加調査候補
- セットのテーマ説明文（製品パッケージ・公式サイト）はこのデータに含まれない → r1 の公式サイト調査と突き合わせ
- 日本語公式訳はセット5以降データ未収録（タカラトミー版の発売状況要確認）

## 使えた/使えなかった情報源
- 使えた: GitHub `great-illuminary/lorcana-data` の `data_existing/catalog/{en,ja}/full.json`（Ravensburger 公式アプリ API `api.lorcana.ravensburger.com` のスナップショット）
- 使えなかった: api.lorcast.com / lorcanajson.org / api.lorcana-api.com（プロキシで 403）

