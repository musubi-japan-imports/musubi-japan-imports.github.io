---
stream: r3-media
topic: illumineers-quest-card-text
collected: 2026-12-12
method: npm パッケージ lorcana-oracle@0.1.2（LorcanaJSON 由来の SQLite を同梱）を npm pack で取得し、set_code Q1/Q2 のカード名・フレーバーテキストを抽出。WebSearch 要約ではなくカード本文そのもの
queries: ["npm view lorcana-oracle", "GitHub search: lorcanajson"]
---
信頼度: カード本文は製品テキスト＝official。ただし第三者データセット経由（LorcanaJSON → lorcana-oracle）なので出典表記は「official (via dataset)」。
データ出典: https://www.npmjs.com/package/lorcana-oracle （v0.1.2, dist/data/lorcana.sqlite）/ 元データ https://lorcanajson.org （LorcanaJSON、GitHub: https://github.com/LorcanaJSON/LorcanaJSON）
データ内のセット日付: Q1 Deep Trouble 2024-05-31（31 枚）、Q2 Palace Heist 2025-06-06（35 枚）。Great Hunny Rescue は未収録（このデータは Set13 が 0 枚の時点）。

## Deep Trouble（Q1）— Ursula のシナリオデッキ
### 事実
- [official] Ursula は glimmer たちを「entangled（絡め取られた）」状態にして手下にしている。Minnie Mouse は "The first—and best—of my entangled glimmers." と Ursula が語る（Minnie Mouse - Wild-Eyed Diver）。
  - エンティティ: [[concept:entangled-glimmer]] [[character:minnie-mouse]] [[character:ursula]] [[media:iq-deep-trouble]]
- [official] 手下になった glimmer: Anna（Ensnared Sister）、Bruno Madrigal（Unspeakable Seer）、Captain Hook（Devious Duelist）、Flotsam / Jetsam、Gaston、HeiHei、Hercules（Manipulated Hero）、Jafar（Double-Crossing Vizier）、Mad Hatter（Sinister Host）、Magica De Spell、Minnie Mouse、Prince Eric（Grim Groom）、Shark、Tamatoa、Triton's Daughters（Discordant Chorus）。
- [official] Jafar も entangle されていた: "With such a strong will, he was difficult to entangle. But I always get my way in the end." —Ursula（Jafar - Double-Crossing Vizier）。
  - 日本語要約: 意志が強く絡め取るのに苦労したが、結局は Ursula の思い通りになった。→ 後の Reign of Jafar（Set8）へのつながりとして重要。
  - エンティティ: [[character:jafar]]
- [official] **Hexwell Crown** が Ursula の手にある: "When she placed it on her head, Ursula felt a rush of power as the crown unlocked a deeper magic."（The Hexwell Crown, Item）
  - 日本語要約: Ursula が王冠を頭に載せると、王冠がより深い魔法を解き放ち、力がみなぎった。
  - エンティティ: [[concept:hexwell-crown]]
- [official] Ursula は Triton の三叉槍も奪っている: "With my magic, the trident has powers the foolish sea king never imagined!"（Ursula's Stolen Trident）。Triton's Daughters の声も奪う示唆: "Perhaps I should have taken their voices, too."
- [official] HeiHei のフレーバー: "He doesn't know why he's here. Neither does Ursula."（コミック的描写）
- [official] アクション名は海の災害が中心（Capsize, Choppy Waters, Crushing Wave, Riptide, Tsunami, Typhoon, Whirlpool, Lightning Storm）、"Entangling Magic"。

## Palace Heist（Q2）— Jafar のシナリオデッキ
### 事実
- [official] 争奪対象は **The Reforged Crown**（再鍛造された王冠）。Jafar 側カードの効果は「Jafar が The Reforged Crown を steal する」（Palace Guard - Crown Hunter, Iago - Crown Seeker, Mechanical Snake）。
  - 備考: 報道は「Hexwell Crown を奪還」と書くが、カード上の名称は "The Reforged Crown"。Hexwell Crown が作り直されたものと推定（[community]、要確認）。→ conflict 候補
  - エンティティ: [[concept:reforged-crown]] [[concept:hexwell-crown]] [[media:iq-palace-heist]]
- [official] Jafar は幻影（illusion）の glimmer を作る: Jasmine - Ephemeral Princess（"This version may be less substantial than the real princess, but she'll do."）、Aladdin - Misleading Phantom（"The best part about this illusion? He knows his place."）、Abu - Cheeky Phantasm、Genie - Towering Phantasm（"This genie is mine!"）、The Sultan - Spectral Ruler、Jafar - Spectral Sorcerer（"You didn't think this was over, did you? Bow before true power!"）、Basil - Shadow Sleuth。
  - エンティティ: [[character:jafar]] [[concept:illusion-glimmer]]
- [official] 宮殿の動く石像の番人（type: Lorcana＝作品外のオリジナル）: Metal Scorpion - Deadly Statue、Monumental Scarab - Skittering Statue、Gargantuan Cobra - Slithering Statue（"Even the stone is mine to command!"）、Tiger Behemoth - Hulking Statue（"The palace guardians don't take kindly to interlopers."）。
- [official] **宮殿内のロケーション（オリジナル地名）**: Cobra Pit - Seething Serpents / Endless Staircase - Perilous Ascent / Royal Armory - Heavily Guarded / Crystal Gate - Unbreakable Boundary（"Magical crystal to secure my most powerful treasures."）/ Deepwell Labyrinth - Mystifying Halls / Hall of Illusions - Mysterious Chamber / Clockwork Sawblades - Treacherous Trap / Ink Moat - First Line of Defense（"Don't get overconfident. They won't all be this easy."）。
  - エンティティ: [[location:jafars-palace]] [[location:cobra-pit]] [[location:endless-staircase]] [[location:royal-armory]] [[location:crystal-gate]] [[location:deepwell-labyrinth]] [[location:hall-of-illusions]] [[location:clockwork-sawblades]] [[location:ink-moat]]
  - 備考: "Deepwell" は Set10 Whispers in the Well との関連を示唆する可能性（[community]）。
- [official] Jafar の野望: "Yes! I can feel it! All of Lorcana shall tremble before me!"（Sudden Power）。アイテム: Mechanical Snake, Fiery Basin, Giant Hourglass。
- [official] 用語: 本製品ではプレイヤーを "Illumineers" と呼ぶ（カード効果文 "each Illumineer chooses…"）。

## 未確認・追加調査候補
- Great Hunny Rescue（Q3 相当）はこのデータに未収録。LorcanaJSON 本体（lorcanajson.org、ブロック中）の最新版か、別の npm/GitHub データで要確認。
- The Reforged Crown と Hexwell Crown の関係（Set8 のカード・公式記事 "HIS REIGN BEGINS" を R1/R2 と照合）。
- プレイヤー側構築済みデッキ（Yen Sid / Mulan 等）のカードはこのデータでは Q1 外に置かれている可能性。

## 使えた/使えなかった情報源・検索のコツ
- **npm レジストリは通る。** カードデータを同梱した npm パッケージ（lorcana-oracle）を `npm pack` → SQLite を読むと、フレーバーテキスト全文が手に入る。R2（card-flavor）にも有効なはず（2917 枚、story/flavor_text 列あり、Set12 は一部、Set13–14 は 0 枚）。
- GitHub の LorcanaJSON リポジトリはコードのみでデータ本体は無い。glimmerdb/lorcana-cards は空。
