---
stream: r2-card-flavor
topic: card-flavor-q2-palace-heist
collected: 2026-12-12
method: Ravensburger 公式アプリのカードカタログ JSON（GitHub 上のミラー great-illuminary/lorcana-data, commit 8e7f301, 2026-07-12）からフレーバーテキストを機械抽出し、物語キーワード（Lorcana/Illumineer/Inklands/Illuminary/ink/flood/lore/glimmer/vine/crown/chromicon 等）で一次選別 → 手動で重要度付け・日本語要約
queries: ["gh search/repositories lorcana", "git clone great-illuminary/lorcana-data"]
source_en: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json
source_ja: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/ja/full.json
---

# Palace Heist – Illumineer’s Quest （[[set:q2-palace-heist]]）— カードのフレーバーテキストに見る物語

- カード数: 102（うちフレーバーテキストあり 61）
- 分類: Storyborn 40 / Dreamborn 9 / Floodborn 6
- 信頼度: すべて `official`（製品本体のカードテキスト。Ravensburger 公式アプリのデータを第三者が GitHub にミラーしたもの）。日本語公式訳はタカラトミー版データ（セット1〜4・Gateway・Deep Trouble の一部のみ）。
- 重要度: **A**=ロルカナ独自の設定・事件・固有名詞に直接触れる / **B**=世界観の補強 / **C**=背景描写のみ

## 物語的に重要なフレーバーテキスト

- **[A] Sudden Power** （21/35 EN Q2）
  - 原文: "'Yes! I can feel it! All of Lorcana shall tremble before me!'"
  - 要約: 「ついに感じる！ロルカナ全土が我が前に震えるのだ！」（Illumineer's Quest: Palace Heist のジャファー）。
  - エンティティ: [[set:q2-palace-heist]] [[character:jafar]] [[media:illumineers-quest-palace-heist]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Amber Chromicon** （32/204 EN 5）
  - 原文: "'Comfort the weak and weary.' / —Inscription"
  - 要約: アンバー・クロミコンの銘文「弱き者、疲れた者を慰めよ」。
  - エンティティ: [[set:q2-palace-heist]] [[concept:chromicon]] [[concept:ink-colors]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Ludwig von Drake – Self-Proclaimed Genius** （151/204 EN 5）
  - 原文: "'So you see, there’s a dark void at the edge of Lorcana. A complete absence of electromagnetic radiation! What’s it made of? I don’t know! The light’s just gone. Kaput!'"
  - 要約: ルートヴィッヒ・フォン・ドレイク「ロルカナの果てには暗い虚無がある。電磁放射が完全に欠如している…光がただ消えている」。ロルカナの果ての謎。
  - エンティティ: [[set:q2-palace-heist]] [[concept:edge-of-lorcana]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Sapphire Coil** （179/204 EN 7）
  - 原文: "A single flash of light from the coil on Venturo's leg could blind any foe."
  - 要約: ヴェンチュロの脚のコイルの閃光はどんな敵も眩ませる。
  - エンティティ: [[set:q2-palace-heist]] [[character:venturo]] [[concept:coil]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]

## ストーリー性のあるカード名・サブタイトル（ロケーション／アイテム／Floodborn・Dreamborn）

**ロケーション**: Clockwork Sawblades – Treacherous Trap; Cobra Pit – Seething Serpents; Crystal Gate – Unbreakable Boundary; Deepwell Labyrinth – Mystifying Halls; Endless Staircase – Perilous Ascent; Hall of Illusions – Mysterious Chamber; Ink Moat – First Line of Defense; Royal Armory – Heavily Guarded

**ロルカナ独自要素を含むアイテム/アクション名**: Amber Chromicon; Sapphire Coil

**Floodborn / Dreamborn 版（サブタイトルに物語上の変容が表れる）**: Anna – Ice Breaker (D); Anna – Magical Mission (F); Anna – Mystical Majesty (F); Bolt – Superdog (F); Doc – Bold Knight (D); Elsa – Ice Maker (F); Elsa – The Fifth Spirit (D); Gazeem – Ruthless Ruffian (D); Hercules – Unwavering Demigod (D); Iago – Crown Seeker (D); Iago – Raucous Lookout (D); Razoul – Unyielding Guard (D); Rhino – One-Sixteenth Wolf (D); Rhino – Power Hamster (F); Simba – Son of Mufasa (F)


## 未確認・追加調査候補
- セットのテーマ説明文（製品パッケージ・公式サイト）はこのデータに含まれない → r1 の公式サイト調査と突き合わせ
- 日本語公式訳はセット5以降データ未収録（タカラトミー版の発売状況要確認）

## 使えた/使えなかった情報源
- 使えた: GitHub `great-illuminary/lorcana-data` の `data_existing/catalog/{en,ja}/full.json`（Ravensburger 公式アプリ API `api.lorcana.ravensburger.com` のスナップショット）
- 使えなかった: api.lorcast.com / lorcanajson.org / api.lorcana-api.com（プロキシで 403）

