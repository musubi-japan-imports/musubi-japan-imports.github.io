---
stream: r2-card-flavor
topic: card-flavor-q1-deep-trouble
collected: 2026-12-12
method: Ravensburger 公式アプリのカードカタログ JSON（GitHub 上のミラー great-illuminary/lorcana-data, commit 8e7f301, 2026-07-12）からフレーバーテキストを機械抽出し、物語キーワード（Lorcana/Illumineer/Inklands/Illuminary/ink/flood/lore/glimmer/vine/crown/chromicon 等）で一次選別 → 手動で重要度付け・日本語要約
queries: ["gh search/repositories lorcana", "git clone great-illuminary/lorcana-data"]
source_en: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json
source_ja: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/ja/full.json
---

# Deep Trouble – Illumineer's Quest （[[set:q1-deep-trouble]]）— カードのフレーバーテキストに見る物語

- カード数: 79（うちフレーバーテキストあり 55）
- 分類: Storyborn 17 / Dreamborn 17 / Floodborn 2
- 信頼度: すべて `official`（製品本体のカードテキスト。Ravensburger 公式アプリのデータを第三者が GitHub にミラーしたもの）。日本語公式訳はタカラトミー版データ（セット1〜4・Gateway・Deep Trouble の一部のみ）。
- 重要度: **A**=ロルカナ独自の設定・事件・固有名詞に直接触れる / **B**=世界観の補強 / **C**=背景描写のみ

## 物語的に重要なフレーバーテキスト

- **[A] Minnie Mouse – Wild-Eyed Diver** （12/31 EN Q1）
  - 原文: "“The first—and best—of my entangled glimmers.” / —Ursula"
  - 要約: アースラ「絡め取ったグリマーの最初にして最高の一人」（ミニー）。
  - エンティティ: [[set:q1-deep-trouble]] [[concept:entangled-glimmer]] [[character:minnie-mouse]] [[character:ursula]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] The Hexwell Crown** （29/31 EN Q1）
  - 原文: "When she placed it on her head, Ursula felt a rush of power as the crown unlocked a deeper magic."
  - 要約: アースラが王冠をかぶると、王冠はより深い魔法を解き放った（Illumineer's Quest: Deep Trouble）。
  - エンティティ: [[set:q1-deep-trouble]] [[concept:hexwell-crown]] [[character:ursula]] [[media:illumineers-quest-deep-trouble]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Magic Broom – Bucket Brigade** （47/204 EN 1、日本語名: 魔法のほうき – バケツリレー）
  - 原文: "In the immense story-forge known as the Great Illuminary, there is always work to be done."
  - 日本語公式訳: 「大イルミナの名で知られる巨大な物語の鍛冶場には、やるべき仕事が溢れかえっている。」
  - 要約: 「大イルミナとして知られる巨大な物語の鍛冶場（story-forge）では、いつも仕事がある」。大イルミナの定義的記述。
  - エンティティ: [[set:q1-deep-trouble]] [[location:great-illuminary]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Magic Broom – Aerial Cleaner** （185/204 EN 4、日本語名: 魔法のほうき – 空飛ぶ清掃係）
  - 原文: "It spends its days keeping the treasured glimmers in the Hall of Lorcana sparkling clean."
  - 日本語公式訳: 「そのほうきは毎日を掃除に費やし、ロルカナの殿堂の貴重なグリマーの数々をピカピカに保っている。」
  - 要約: 魔法のほうきはロルカナの殿堂の貴重なグリマーたちを磨き続ける。
  - エンティティ: [[set:q1-deep-trouble]] [[location:hall-of-lorcana]] [[concept:glimmer]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Half Hexwell Crown** （223/204 EN 5）
  - 原文: "Even incomplete, the broken crown holds dark and mysterious powers."
  - 要約: 不完全でも、壊れた王冠（ハーフ・ヘックスウェル・クラウン）は暗く神秘的な力を持つ。
  - エンティティ: [[set:q1-deep-trouble]] [[concept:hexwell-crown]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Jetsam – Wicked Whisperer** （9/31 EN Q1）
  - 原文: "“My little poopsie can sway even the most stubborn glimmers.” / —Ursula"
  - 要約: アースラ「（ジェットサムは）頑固なグリマーさえ揺さぶれる」。
  - エンティティ: [[set:q1-deep-trouble]] [[character:ursula]] [[concept:glimmer]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Magic Broom – Industrial Model** （188/204 EN 2、日本語名: 魔法のほうき – 産業用モデル）
  - 原文: "Even with a hauling weight of “seriously, a lot,” it can only do so much in a magical flood."
  - 日本語公式訳: 「仕様上の運搬重量は「マジでたくさん」となってはいるけど、魔法の大水の中ではできることも限られるんだ。」
  - 要約: 運搬能力が「マジでたくさん」の箒でも、魔法の洪水の中ではできることは限られる。
  - エンティティ: [[set:q1-deep-trouble]] [[event:the-flood]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Piglet – Pooh Pirate Captain** （223/204 EN 3）
  - 原文: "“Ahoy! There’s lore out there, and I’m g-gonna find it!”"
  - 要約: ピグレット「ロアがある、ぼ、僕が見つけるんだ！」
  - 再録: gateway1#16
  - エンティティ: [[set:q1-deep-trouble]] [[concept:lore]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]

## ストーリー性のあるカード名・サブタイトル（ロケーション／アイテム／Floodborn・Dreamborn）

**ロルカナ独自要素を含むアイテム/アクション名**: Half Hexwell Crown; The Hexwell Crown

**Floodborn / Dreamborn 版（サブタイトルに物語上の変容が表れる）**: Elsa – Snow Queen (D); Jafar – Keeper of Secrets (D); Lumiere – Fiery Friend (D); Magic Broom – Aerial Cleaner (D); Magic Broom – Brigade Commander (D); Magic Broom – Bucket Brigade (D); Magic Broom – Dancing Duster (D); Magic Broom – Illuminary Keeper (D); Magic Broom – Industrial Model (D); Magic Broom – Lively Sweeper (D); Magic Broom – Swift Cleaner (D); Mickey Mouse – Playful Sorcerer (F); Mickey Mouse – Wayward Sorcerer (D); Mulan – Elite Archer (F); Mulan – Free Spirit (D); Piglet – Pooh Pirate Captain (D); Rapunzel – Sunshine (D); Raya – Unstoppable Force (D); Scar – Fiery Usurper (D)


## 未確認・追加調査候補
- セットのテーマ説明文（製品パッケージ・公式サイト）はこのデータに含まれない → r1 の公式サイト調査と突き合わせ
- 日本語公式訳はセット5以降データ未収録（タカラトミー版の発売状況要確認）

## 使えた/使えなかった情報源
- 使えた: GitHub `great-illuminary/lorcana-data` の `data_existing/catalog/{en,ja}/full.json`（Ravensburger 公式アプリ API `api.lorcana.ravensburger.com` のスナップショット）
- 使えなかった: api.lorcast.com / lorcanajson.org / api.lorcana-api.com（プロキシで 403）

