---
stream: r2-card-flavor
topic: card-flavor-08-reign-of-jafar
collected: 2026-12-12
method: Ravensburger 公式アプリのカードカタログ JSON（GitHub 上のミラー great-illuminary/lorcana-data, commit 8e7f301, 2026-07-12）からフレーバーテキストを機械抽出し、物語キーワード（Lorcana/Illumineer/Inklands/Illuminary/ink/flood/lore/glimmer/vine/crown/chromicon 等）で一次選別 → 手動で重要度付け・日本語要約
queries: ["gh search/repositories lorcana", "git clone great-illuminary/lorcana-data"]
source_en: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json
source_ja: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/ja/full.json
---

# Reign of Jafar （[[set:08-reign-of-jafar]]）— カードのフレーバーテキストに見る物語

- カード数: 211（うちフレーバーテキストあり 105）
- 分類: Storyborn 134 / Dreamborn 21 / Floodborn 19
- 信頼度: すべて `official`（製品本体のカードテキスト。Ravensburger 公式アプリのデータを第三者が GitHub にミラーしたもの）。日本語公式訳はタカラトミー版データ（セット1〜4・Gateway・Deep Trouble の一部のみ）。
- 重要度: **A**=ロルカナ独自の設定・事件・固有名詞に直接触れる / **B**=世界観の補強 / **C**=背景描写のみ

## 物語的に重要なフレーバーテキスト

- **[A] Scarab** （83/204 EN 8）
  - 原文: "“If we can catch one, maybe we can recalibrate it to help us get rid of Jafar's illusions!” / —Venturo, an Illumineer"
  - 要約: ヴェンチュロ「一匹捕まえて再調整すれば、ジャファーの幻影を消せるかも！」（セット8、ジャファーの幻影）。
  - エンティティ: [[set:08-reign-of-jafar]] [[character:venturo]] [[character:jafar]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Wasabi – Always Prepared** （158/204 EN 8）
  - 原文: "“Okay, so the plan is ‘leave Wasabi to watch our backs while we steal the crown.' Good to know.”"
  - 要約: ワサビ「計画は『ワサビが見張り、その間に王冠を盗む』ね」（ジャファーから王冠を奪還する計画）。
  - エンティティ: [[set:08-reign-of-jafar]] [[concept:hexwell-crown]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Roquefort – Lock Expert** （172/204 EN 8）
  - 原文: "“Jafar will never expect us to hide lore from him in his own safe! How exciting!'"
  - 要約: ロックフォール「ジャファーの金庫にロアを隠すなんて、ジャファーは予想しないぞ！」
  - エンティティ: [[set:08-reign-of-jafar]] [[character:jafar]] [[concept:lore]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Jock – Attentive Uncle** （112/204 EN 8）
  - 原文: "“Settle in, ye wee pups, and let Uncle Jock tell ye a story about some Illumineers and a mad adventure . . .”"
  - 要約: ジョック「イルミニアたちと狂った冒険の話をしてやろう…」
  - エンティティ: [[set:08-reign-of-jafar]] [[concept:illumineer]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Jeweled Collar** （120/204 EN 8）
  - 原文: "Archazia created many wondrous things, but none as beautiful as this."
  - 要約: アーケイジアは多くの驚異を生み出したが、これ（宝石の首輪）ほど美しいものはない。
  - エンティティ: [[set:08-reign-of-jafar]] [[character:archazia]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Go Go Tomago – Mechanical Engineer** （159/204 EN 8）
  - 原文: "“Check it out! This ‘ink’ offers so many possibilities.”"
  - 要約: ゴー・ゴー「この『インク』には無限の可能性がある」。
  - エンティティ: [[set:08-reign-of-jafar]] [[concept:ink]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]

## ストーリー性のあるカード名・サブタイトル（ロケーション／アイテム／Floodborn・Dreamborn）

**ロルカナ独自要素を含むアイテム/アクション名**: Scarab

**Floodborn / Dreamborn 版（サブタイトルに物語上の変容が表れる）**: Abu – Illusory Pachyderm (D); Aladdin – Vigilant Guard (D); Alice – Clumsy as Can Be (F); Basil – Undercover Detective (D); Bruno Madrigal – Singing Seer (F); Captain Hook – Forceful Duelist (D); Captain Hook – The Pirate King (F); Fred – Giant-Sized (F); Go Go Tomago – Cutting Edge (F); Hades – Ruthless Tyrant (D); Jafar – High Sultan of Lorcana (D); Jasmine – Steady Strategist (F); Kuzco – Impulsive Llama (F); Lena Sabrewing – Pure Energy (D); Lilo – Causing an Uproar (D); Lumiere – Fired Up (F); Madam Mim – Rhino (F); Magic Carpet – Phantom Rug (D); Megara – Part of the Plan (D); Mickey Mouse – Giant Mouse (D); Minnie Mouse – Daring Defender (D); Mushu – Your Worst Nightmare (F); Palace Guard – Spectral Sentry (D); Perdita – Determined Mother (F); Rapunzel – High Climber (D); The Sultan – Royal Apparition (D); Tramp – Dapper Rascal (F); Wreck-It Ralph – Big Lug (F)


## 未確認・追加調査候補
- セットのテーマ説明文（製品パッケージ・公式サイト）はこのデータに含まれない → r1 の公式サイト調査と突き合わせ
- 日本語公式訳はセット5以降データ未収録（タカラトミー版の発売状況要確認）

## 使えた/使えなかった情報源
- 使えた: GitHub `great-illuminary/lorcana-data` の `data_existing/catalog/{en,ja}/full.json`（Ravensburger 公式アプリ API `api.lorcana.ravensburger.com` のスナップショット）
- 使えなかった: api.lorcast.com / lorcanajson.org / api.lorcana-api.com（プロキシで 403）

