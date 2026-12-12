---
stream: r2-card-flavor
topic: card-flavor-01-the-first-chapter
collected: 2026-12-12
method: Ravensburger 公式アプリのカードカタログ JSON（GitHub 上のミラー great-illuminary/lorcana-data, commit 8e7f301, 2026-07-12）からフレーバーテキストを機械抽出し、物語キーワード（Lorcana/Illumineer/Inklands/Illuminary/ink/flood/lore/glimmer/vine/crown/chromicon 等）で一次選別 → 手動で重要度付け・日本語要約
queries: ["gh search/repositories lorcana", "git clone great-illuminary/lorcana-data"]
source_en: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json
source_ja: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/ja/full.json
---

# The First Chapter （[[set:01-the-first-chapter]]）— カードのフレーバーテキストに見る物語

- カード数: 200（うちフレーバーテキストあり 163）
- 分類: Storyborn 94 / Dreamborn 42 / Floodborn 17
- 信頼度: すべて `official`（製品本体のカードテキスト。Ravensburger 公式アプリのデータを第三者が GitHub にミラーしたもの）。日本語公式訳はタカラトミー版データ（セット1〜4・Gateway・Deep Trouble の一部のみ）。
- 重要度: **A**=ロルカナ独自の設定・事件・固有名詞に直接触れる / **B**=世界観の補強 / **C**=背景描写のみ

## 物語的に重要なフレーバーテキスト

- **[A] Elsa – Snow Queen** （1TFC EN 3/P1）
  - 原文: "Recreated by magical ink, Elsa found herself in an entirely new world. Fortunately, ice works the same way everywhere."
  - 要約: 魔法のインクによって「再創造」されたエルサが、まったく新しい世界（ロルカナ）にいることに気づく。グリマーがインクで生まれる存在であることを示す最初期の記述。
  - 再録: quest1#41, set9#53, set9#210
  - エンティティ: [[set:01-the-first-chapter]] [[concept:ink]] [[concept:glimmer]] [[location:lorcana]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Mickey Mouse – Steamboat Pilot** （89/204 EN 1、日本語名: ミッキーマウス – 蒸気船の操舵手）
  - 原文: "On rivers throughout the Inklands, the little steamboat's whistle answers the cheery tunes of its pilot."
  - 日本語公式訳: 「インクランド各地の川で、小さな蒸気船の汽笛が、操舵手の陽気な口笛に合いの手を入れる。」
  - 要約: インクランド各地の川をミッキーの蒸気船が行き交う。インクランドという地名の初出例。
  - 再録: set9#80
  - エンティティ: [[set:01-the-first-chapter]] [[location:inklands]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]

## ストーリー性のあるカード名・サブタイトル（ロケーション／アイテム／Floodborn・Dreamborn）

**Floodborn / Dreamborn 版（サブタイトルに物語上の変容が表れる）**: Aladdin – Heroic Outlaw (F); Archimedes – Highly Educated Owl (D); Aurora – Dreaming Guardian (F); Beast – Wolfsbane (D); Captain Hook – Forceful Duelist (D); Captain Hook – Thinking a Happy Thought (F); Donald Duck – Musketeer (D); Donald Duck – Strutting His Stuff (D); Dr. Facilier – Agent Provocateur (F); Elsa – Snow Queen (D); Elsa – Spirit of Winter (F); Genie – Powers Unleashed (F); Genie – The Ever Impressive (D); Goofy – Daredevil (D); Goofy – Musketeer (D); Hades – Infernal Schemer (D); Hades – King of Olympus (F); Hercules – True Hero (D); Jumba Jookiba – Renegade Scientist (D); Lady Tremaine – Wicked Stepmother (D); LeFou – Instigator (D); Lilo – Galactic Hero (D); Maleficent – Biding Her Time (D); Maleficent – Uninvited (D); Maurice – World-Famous Inventor (D); Maximus – Relentless Pursuer (D); Megara – Pulling the Strings (D); Merlin – Self-Appointed Mentor (D); Mickey Mouse – Artful Rogue (F); Mickey Mouse – Brave Little Tailor (D); Mickey Mouse – Detective (D); Mickey Mouse – Musketeer (D); Mickey Mouse – Wayward Sorcerer (D); Mr. Smee – Loyal First Mate (D); Peter Pan – Never Landing (D); Rafiki – Mysterious Sage (D); Rapunzel – Letting Down Her Hair (D); Scar – Shameless Firebrand (F); Stitch – Carefree Surfer (D); Stitch – Rock Star (F); Tamatoa – Drab Little Crab (D); Te Kā – Heartless (D); Tinker Bell – Giant Fairy (F); Tinker Bell – Tiny Tactician (D); Yzma – Alchemist (D)


## 未確認・追加調査候補
- セットのテーマ説明文（製品パッケージ・公式サイト）はこのデータに含まれない → r1 の公式サイト調査と突き合わせ
- 日本語公式訳はセット5以降データ未収録（タカラトミー版の発売状況要確認）

## 使えた/使えなかった情報源
- 使えた: GitHub `great-illuminary/lorcana-data` の `data_existing/catalog/{en,ja}/full.json`（Ravensburger 公式アプリ API `api.lorcana.ravensburger.com` のスナップショット）
- 使えなかった: api.lorcast.com / lorcanajson.org / api.lorcana-api.com（プロキシで 403）

