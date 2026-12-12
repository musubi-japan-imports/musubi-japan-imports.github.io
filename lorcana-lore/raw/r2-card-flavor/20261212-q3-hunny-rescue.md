---
stream: r2-card-flavor
topic: card-flavor-q3-hunny-rescue
collected: 2026-12-12
method: Lorcast API の月次スナップショット（GitHub bertcafecito/disney-lorcana-datahub, MIT, commit 6c1fa48, data/raw/lorcast/2026-12-01）からフレーバーテキストを抽出 → 手動選別・日本語要約（公式アプリカタログのミラー great-illuminary/lorcana-data にこのセットが未収録のため）
queries: ["git clone bertcafecito/disney-lorcana-datahub"]
source: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets
---

# The Great Hunny Rescue – Illumineer's Quest （[[set:q3-hunny-rescue]]）— カードのフレーバーテキストに見る物語

- カード数: 37（うちフレーバーテキストあり 20）／ 2026-10-02 発売（Lorcast の released_at）
- 分類: Floodborn 10 / Storyborn 4
- 信頼度: `official`（Lorcast API 経由）
- 内容: プーさんの仲間たち（Hunny 〇〇 という冒険者クラス）がヴァインと戦う協力型クエスト。セット13『Attack of the Vine!』の続き。

## 物語的に重要なフレーバーテキスト

- **[A] Yzma / Isabela Madrigal / Sulley / 4*Town – Made by the Vine** （#7/12/13/22）
  - 原文: "Every bit as intimidating as the original. / A bloom as flawless as any other the vine has created. / 'Yikes! That vine-created copy could be Top Scarer!'"
  - 要約: ヴァインが作った複製グリマー（Made by the Vine）。セット13の 'Created by the Vine' の続き。
  - エンティティ: [[set:q3-hunny-rescue]] [[concept:vine-replica]] [[concept:the-vine]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Bramble Bully – Protecting the Stalk** （#10）
  - 原文: "A dry, whispering laugh fills the air. This is no mere vine sprout."
  - 要約: 乾いた囁くような笑い声。ただの蔓の芽ではない（ヴァイン側の意志の示唆）。
  - エンティティ: [[set:q3-hunny-rescue]] [[concept:the-vine]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[B] Vine Sprout – Thrasher / Buzzer / Flicker** （#11/18/21）
  - 原文: "'I've never seen a plant do that before!' —Tigger, Hunny Barbarian ほか"
  - 要約: ヴァインの芽（Vine Sprout）の敵。プーの仲間は Hunny Barbarian/Paladin/Rogue/Ranger/Archmage/Scholar という冒険者クラス名で登場。
  - エンティティ: [[set:q3-hunny-rescue]] [[concept:the-vine]] [[media:illumineers-quest-hunny-rescue]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Catastrophic Rupture** （#26）
  - 原文: "Colorful energy overwhelms you as mixed ink bursts from the vine."
  - 要約: ヴァインから**ミックスインク**が噴き出す。
  - エンティティ: [[set:q3-hunny-rescue]] [[concept:mixed-ink]] [[concept:the-vine]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Wild Growth** （#27）
  - 原文: "A skittering noise fills the air as vinelings and a thicket of thorns surround you."
  - 要約: ヴァインリングと茨に囲まれる。
  - エンティティ: [[set:q3-hunny-rescue]] [[concept:vineling]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[B] Overprune** （#33）
  - 原文: "The vine pulls back its tendrils, and you breathe a sigh of relief. Then the true scale of the plant becomes clear . . ."
  - 要約: 蔓が退くと、植物の本当の規模が明らかになる。
  - エンティティ: [[set:q3-hunny-rescue]] [[concept:the-vine]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]
- **[A] Sprouting Seed** （#36）
  - 原文: "Filled with an eerie light, the seed is already putting out roots, seeking more mixed ink."
  - 要約: 不気味な光を帯びた種が、さらなるミックスインクを求めて根を伸ばす。ヴァインはミックスインクを糧とする。
  - エンティティ: [[set:q3-hunny-rescue]] [[concept:the-vine]] [[concept:mixed-ink]]
  - 出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets （Lorcast API 経由、カード本文＝製品テキスト、2026-12-12 取得） [official]

## ストーリー性のあるカード名
Bramble Bully – Protecting the Stalk; Budding Stalk – Mass of Tendrils; Vine Sprout（Thrasher/Buzzer/Flicker）; Overgrown Defenses; Sprouting Seed; Story Star Cage; 〜 – Made by the Vine

## 未確認・追加調査候補
- 'Story Star Cage'（物語の星の檻）の意味。Hunny 〇〇 のクラス名一覧はプレイヤー側カードから要確認（r3-media と連携）
