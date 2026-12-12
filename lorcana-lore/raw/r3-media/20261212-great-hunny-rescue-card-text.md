---
stream: r3-media
topic: great-hunny-rescue-card-text
collected: 2026-12-12
method: GitHub code search '"Rescued from the Entrance"' → bertcafecito/disney-lorcana-datahub（Lorcast API の月次スナップショット）を sparse clone し、data/raw/lorcast/2026-12-01/sets/ の Q3 セットからカード名・フレーバー・効果文を抽出
queries: ["gh search/code \"Rescued from the Entrance\"", "gh search/code \"Hunny Rescue\" lorcana"]
---
信頼度: カード本文＝製品テキスト＝official（dataset 経由: Lorcast API → disney-lorcana-datahub）。
データ出典: https://github.com/bertcafecito/disney-lorcana-datahub/tree/main/data/raw/lorcast/2026-12-01/sets （set_5a55ed51fe9144248bc9d1b5656bc6b4.json, set code Q3 "Hunny Rescue – Illumineer's Quest", released_at 2026-10-02, 37 枚）

## 決着
- [official] 発売日 **2026-10-02**（Lorcast の released_at）。→ 保管の矛盾「Great Hunny Rescue 発売日」を 10-02 で決着（dataset 経由）。

## 事実
- [official] **プーさん一行は D&D 風の「Hunny」クラス名を名乗る**（フレーバーの話者表記）:
  - Winnie the Pooh = **Hunny Archmage**（"What a sticky predicament." / Tightening Grip）
  - Tigger = **Hunny Barbarian**（"I've never seen a plant do that before! Do you think it knows any other tricks?" / Vine Sprout - Thrasher；"What rotten luck!" / Cut Down）
  - Rabbit = **Hunny Paladin**（"It's going to take all of us working together to pull this weed!" / Budding Stalk）
  - Roo = **Hunny Rogue**（"What's that sparkly light, Mama? It's so pretty." / Vine Sprout - Flicker → Kanga 同行の示唆）
  - Owl = **Hunny Ranger**（"I propose, my dear archmage, that we decamp post-haste." / Overwhelm → Pooh を "archmage" と呼ぶ）
  - Eeyore = **Hunny Scholar**（"I knew I should have learned how to swim. Probably wouldn't help, though." / Ink Vortex）
  - エンティティ: [[character:winnie-the-pooh]] [[character:tigger]] [[character:rabbit]] [[character:roo]] [[character:owl]] [[character:eeyore]] [[media:iq-great-hunny-rescue]]
- [official] **Vine は glimmer の複製を作る**: 「Made by the Vine」版 — Yzma（"Every bit as intimidating as the original."）、Kronk、Flynn Rider、Isabela Madrigal（"A bloom as flawless as any other the vine has created."）、Sulley（"That vine-created copy could be Top Scarer!" —Mike Wazowski）、Pete、Cruella De Vil、Rapunzel、Ming Lee、4*Town。
  - 日本語要約: Vine は既存 glimmer の植物製コピーを生み出す（Ursula の "entangled"、Jafar の "illusion/phantasm" に続く、ボスごとの glimmer 支配の第 3 形態）。
  - エンティティ: [[concept:vine-made-glimmer]] [[faction:the-vine]]
- [official] **Vine に捕らわれていた glimmer の救出**（"Rescued from the X" = プレイヤー側）: Mickey Mouse（Entrance）、Rapunzel（Darkness）、Sulley（Garden）、Maleficent（Staircase）。→ Vine 内部の区画: **Entrance / Darkness / Garden / Staircase**。
  - エンティティ: [[location:vine-entrance]] [[location:vine-darkness]] [[location:vine-garden]] [[location:vine-staircase]]
- [official] ボス格: **Chamber Guardian - Vine Protector**（撃破で "The Search for Piglet" prize pack を開ける）、**The Vine Maw - Final Foe**（撃破で "The Heart of the Vine" prize pack）。→ シナリオ名/段階: The Search for Piglet → The Heart of the Vine。
  - エンティティ: [[location:heart-of-the-vine]] [[character:the-vine-maw]]
- [official] Vine の原動力は **mixed ink（混ざったインク）**: "Colorful energy overwhelms you as mixed ink bursts from the vine."（Catastrophic Rupture）/ "Filled with an eerie light, the seed is already putting out roots, seeking more mixed ink."（Sprouting Seed）
  - エンティティ: [[concept:mixed-ink]] [[concept:ink]]
- [official] その他の Vine 由来の存在: Vine Tendril、Vine Sprout（Thrasher / Buzzer / Flicker / Bruiser）、Vine Cluster - Aggressive Chomper、Bramble Bully - Protecting the Stalk（"A dry, whispering laugh fills the air. This is no mere vine sprout."）、Budding Stalk - Mass of Tendrils、"vinelings"（Wild Growth）。
- [official] アイテム **Story Star Cage**（Vine 側。"Story Star" を閉じ込める檻と推定 [community]）、Overgrown Defenses、Sprouting Seed。
  - エンティティ: [[concept:story-star]]
- [official] 迷宮的な部屋構造: "New tendrils make it even more difficult to find the way through the room."（Accelerated Growth）/ "Then the true scale of the plant becomes clear . . ."（Overprune）

## 未確認・追加調査候補
- Piglet 自身のカード（prize pack 内か）と、プレイヤー側構築済み 60 枚デッキのカード（Q3 の 37 枚には含まれない）。
- "Story Star" と "mixed ink" が本編（Set13 Attack of the Vine!）でどう定義されているか → R1/R2 と照合。
- Kanga の登場有無（Roo の "Mama"）。

## 使えた/使えなかった情報源・検索のコツ
- **GitHub code search で固有カード名を完全一致検索** → 最新スナップショットを持つデータリポジトリが見つかる。bertcafecito/disney-lorcana-datahub は 2026-12-01 時点で Set1–14、Q3、各種プロモ（D23 Collection, EPCOT FotA, Curator's Collection 等）を収録（Q1/Q2 は未収録）。R2 にも有用。
- spelbreker/lorcana-guides に Great Hunny Rescue のチートシート HTML あり（未読）。
