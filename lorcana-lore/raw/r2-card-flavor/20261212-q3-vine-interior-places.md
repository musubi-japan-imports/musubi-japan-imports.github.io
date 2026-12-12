---
stream: r2-card-flavor
topic: hunny-rescue-vine-interior-places
collected: 2026-12-12
method: Lorcast API 2026-12-01 スナップショット（bertcafecito/disney-lorcana-datahub）から The Great Hunny Rescue（Q3）の全37枚を読み、カード名・サブタイトル・能力名・フレーバーに出てくる Vine 内部の地名や部屋名を抜き出した（統制から依頼された R3 の候補）
queries: ["Q3 set JSON の全カードを精読"]
source: https://github.com/bertcafecito/disney-lorcana-datahub/blob/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets/set_5a55ed51fe9144248bc9d1b5656bc6b4.json
---
# The Great Hunny Rescue：ヴァイン内部の地名・部屋（[[media:illumineers-quest-hunny-rescue]]）

## 前提の訂正
- "Rescued from the X" のカードは **37 枚ではなく 4 枚**（#1〜#5 のうちボスの #3 を除いた 4 体）。37 はセット全体の枚数。プレイヤー側の味方カードは、ヴァイン内部のどこから救出されたかをサブタイトルで示している。

## 事実 [official]（カード本文。Lorcast API スナップショット経由。出典: https://github.com/bertcafecito/disney-lorcana-datahub/blob/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets/set_5a55ed51fe9144248bc9d1b5656bc6b4.json 、2026-12-12 取得）
- **Entrance（入口）**: Mickey Mouse – *Rescued from the Entrance* (#1)。エンティティ: [[location:vine-entrance]]（set13 #207 のロケーション "Vine Entrance – Ominous Passageway" と同じ場所と思われる）
- **Darkness（暗闇）**: Rapunzel – *Rescued from the Darkness* (#2)。[[location:vine-darkness]]
- **Garden（庭）**: Sulley – *Rescued from the Garden* (#4)。[[location:vine-garden]]
- **Staircase（階段）**: Maleficent – *Rescued from the Staircase* (#5)。[[location:vine-staircase]]
- **Chamber（部屋）**: ボス "Chamber Guardian – Vine Protector" (#3)。倒すと「The Search for Piglet」の報酬パックが開く（能力 TRIUMPH）。→ シナリオ名「The Search for Piglet」= ピグレット捜索。[[location:vine-chamber]]
- **The Vine Maw（ヴァインの大顎）**: 最終ボス "The Vine Maw – Final Foe" (#6)。倒すと「**The Heart of the Vine**」の報酬パックが開く。→ ヴァインの中心部「Heart of the Vine」。[[location:heart-of-the-vine]]
- **The Stalk（茎）**: "Bramble Bully – *Protecting the Stalk*" (#10)、"Budding Stalk – Mass of Tendrils" (#16)。
- **Room（部屋）**: Accelerated Growth (#24) のフレーバー "New tendrils make it even more difficult to find the way through the room." 内部は部屋ごとに分かれている。
- **Story Star Cage（物語の星の檻）** (#37, item): ヴァイン側が持つアイテム。「物語の星」が囚われていることを示す名前（詳細不明）。
- その他の用語: Vine Tendril（トークン）、Vineling（ヴァイン側キャラクターの分類。Made by the Vine の Floodborn 複製もすべて Vineling）、プレイヤーは "Illumineers"、相手は "the Vine"。
- プーの仲間の冒険者クラス（フレーバーの話者）: Tigger = Hunny Barbarian、Rabbit = Hunny Paladin、Roo = Hunny Rogue、Owl = Hunny Ranger、Winnie the Pooh = Hunny Archmage、Eeyore = Hunny Scholar。

## 未確認・追加調査候補
- 「Rescued from the X」の 4 か所とシナリオの部屋構成（ルールブックや公式記事）との対応 → R1/R3 で公式の商品ページを確認する
- 「The Search for Piglet」「The Heart of the Vine」が報酬パックの名前かシナリオ名か
- Story Star Cage の物語上の意味

## 使えた/使えなかった情報源
- 使えた: GitHub 上の Lorcast スナップショット（上記の出典）
