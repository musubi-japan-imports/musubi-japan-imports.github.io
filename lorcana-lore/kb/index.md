# KB 目次（全エンティティ・日英名称対応）

保管セッション (Archivist) が保守。raw の取り込みごとに更新する。雛形は [TEMPLATES.md](TEMPLATES.md)。

## ディレクトリ規約
| ID 接頭辞 | ディレクトリ |
|---|---|
| `set:` | `sets/` |
| `character:` | `characters/` |
| `location:` | `locations/` |
| `concept:` | `concepts/` |
| `faction:` | `factions/` |
| `media:` | `media/` |
| `event:` | `events/` |

## 取り込み状況
| raw ブランチ | 取り込んだコミット | 取り込み日 | 備考 |
|---|---|---|---|
| claude/lorcana-raw-r3-media | f9e3af9（… → 3933ae9 → f9e3af9: official-verification-via-r1） | 2026-12-12 | 大半は検索要約経由（[via search summary]）。Illumineer's Quest Q1/Q2 のカード本文のみ npm lorcana-oracle（LorcanaJSON 由来）で本文確認 |
| claude/lorcana-raw-r2-card-flavor | 738bc9b（… → c2ec91e → 738bc9b: access-routes.md） | 2026-12-12 | 公式カードカタログ（GitHub ミラー）。A/B 重要度の項目を各エンティティに展開。全件は raw/r2-card-flavor/data/cards-flavor.csv。set14/Q3 は Lorcast スナップショット（cards-flavor-lorcast-20261201.csv） |
| claude/lorcana-raw-r4-community-ja | 743dd8f（… → 3ff5ad5 → 743dd8f: missing-ja-fill） | 2026-12-12 | 検索抜粋経由。公式和名・コミュニティ主張・未解決の謎 |
| claude/lorcana-raw-r1-official-story | 4f9d551（… → 4150550 → 4f9d551: Wave3 round2-open-questions, qa-log, wave3-official-checks） | 2026-12-12 | 製品ページ・ニュースは WP REST API で本文取得。旧 /story/* は 404 で検索要約のみ |

## 正規 ID と raw 側の別 ID（エイリアス）
| 正規 ID | raw で使われた別 ID | 理由 |
|---|---|---|
| faction:the-vine | concept:the-vine (r2) | 敵対勢力として faction に統一 |
| event:the-flood | event:ink-flood (r4) | r2 の使用数が多い方 |
| concept:chromicon | concept:chromicons (r4) | concept:coil と単数形で揃える |
| location:edge-of-lorcana | concept:edge-of-lorcana (r2) | 場所として扱う |
| media:iq-deep-trouble | media:illumineers-quest-deep-trouble, set:q1-deep-trouble (r2) | r3 の ID を正とする |
| media:iq-palace-heist | media:illumineers-quest-palace-heist, set:q2-palace-heist (r2) | 同上 |
| media:iq-great-hunny-rescue | media:illumineers-quest-hunny-rescue, set:q3-hunny-rescue (r2) | 同上 |
| concept:vine-replica | concept:vine-made-glimmer (r3) | r2 の ID を正とする |
| location:heart-of-the-vine | character:the-vine-maw (r3) | 最終ボスは中心部エンティティに統合 |
| event:the-flood | concept:ink-flood (r1) | 出来事として扱う |
| concept:story-star | concept:story-stars (r1) | 単数形 |
| concept:triton-trident / concept:hexwell-crown | item:king-tritons-trident / item:hexwell-crown (r1) | PROTOCOL に item: 型はないため concept: に統一 |
| concept:entangled-glimmer | concept:entangled-glimmers (r1) | 単数形 |
| set:16-cosmic-quest | set:cosmic-quest（保管の旧暫定 ID） | r1 で Set16 と確定 |
| location:jafars-palace | location:jafars-stronghold (r3) | Archazia の城塞を Jafar が要塞化したもの（location:archazias-palace と関連） |
| location:inkdark | location:below-the-inklands (r3) | D23 の "depths below the Inklands" = Inkdark |
| concept:the-black-cauldron | item:the-black-cauldron (r1) | item: 型は concept: に統一 |
| concept:mixed-ink | concept:flood-ink (r1) | 公式は flood ink / mixed ink を同義に使う |
| location:archazias-palace | concept:archazia-forge (r1) | 鍛冶場は城塞の一部として統合 |
| location:magic-hyperia | location:magic-academy (r1) | M.A.G.I.C. |
| concept:illumineer | character:illumineers (r6) | 集団としての Illumineers は concept に統一 |
| location:vine-chamber | character:chamber-guardian (r3) | ボスは部屋の番人として部屋エンティティに統合 |
| set:12-wilds-unknown / set:13-attack-of-the-vine | set:wilds-unknown / set:attack-of-the-vine（保管の旧暫定 ID） | r2 公式カタログと r4 日本語版番号で 12/13 が確定 |

## エンティティ一覧（184 件）

### セット (sets)
| ID | English | 日本語 | 信頼度 |
|---|---|---|---|
| [`set:01-the-first-chapter`](sets/01-the-first-chapter.md) | The First Chapter | THE FIRST CHAPTER 物語のはじまり | official |
| [`set:02-rise-of-the-floodborn`](sets/02-rise-of-the-floodborn.md) | Rise of the Floodborn | フラッドボーンの渾沌 | official |
| [`set:03-into-the-inklands`](sets/03-into-the-inklands.md) | Into the Inklands | インクランド探訪 | official |
| [`set:04-ursulas-return`](sets/04-ursulas-return.md) | Ursula's Return | 逆襲のアースラ | official |
| [`set:05-shimmering-skies`](sets/05-shimmering-skies.md) | Shimmering Skies | 星々の輝き | official |
| [`set:06-azurite-sea`](sets/06-azurite-sea.md) | Azurite Sea | 大いなるアズライト | official |
| [`set:07-archazias-island`](sets/07-archazias-island.md) | Archazia's Island | アーケイジアと魔法の島 | official |
| [`set:08-reign-of-jafar`](sets/08-reign-of-jafar.md) | Reign of Jafar | ジャファーの王権 | official |
| [`set:09-fabled`](sets/09-fabled.md) | Fabled | FABLED 物語のおもいで | official |
| [`set:10-whispers-in-the-well`](sets/10-whispers-in-the-well.md) | Whispers in the Well | キュレーターズ・ライブラリー WHISPERS IN THE WELL（英題のまま） | official |
| [`set:11-winterspell`](sets/11-winterspell.md) | Winterspell | キュレーターズ・ライブラリー Winterspell（英題のまま） | official |
| [`set:12-wilds-unknown`](sets/12-wilds-unknown.md) | Wilds Unknown | WILDS UNKNOWN 未知なる彼方へ！ | secondary |
| [`set:13-attack-of-the-vine`](sets/13-attack-of-the-vine.md) | Attack of the Vine! | ヴァインズ・アタック! | official |
| [`set:14-hyperia-city`](sets/14-hyperia-city.md) | Hyperia City | ハイペリアシティ | official |
| [`set:15-into-the-inkdark`](sets/15-into-the-inkdark.md) | Into the Inkdark | — | official |
| [`set:16-cosmic-quest`](sets/16-cosmic-quest.md) | Cosmic Quest | — | official |
| [`set:g1-gateway`](sets/g1-gateway.md) | Gateway | — | official |

### キャラクター (characters)
| ID | English | 日本語 | 信頼度 |
|---|---|---|---|
| [`character:alan-a-dale`](characters/alan-a-dale.md) | Alan-a-Dale | — | official |
| [`character:amazu`](characters/amazu.md) | Amazu | アマズ | official |
| [`character:archazia`](characters/archazia.md) | Archazia | アーケイジア | official |
| [`character:ariel`](characters/ariel.md) | Ariel | — | official |
| [`character:arthur`](characters/arthur.md) | Arthur (Wart) | — | official |
| [`character:barnaby`](characters/barnaby.md) | Barnaby | — | secondary |
| [`character:basil`](characters/basil.md) | Basil | バジル | official |
| [`character:belle`](characters/belle.md) | Belle | ベル | official |
| [`character:boo`](characters/boo.md) | Boo | — | official |
| [`character:cordelia`](characters/cordelia.md) | Cordelia | — | official |
| [`character:elsa`](characters/elsa.md) | Elsa | エルサ | official |
| [`character:hades`](characters/hades.md) | Hades | ハデス | official |
| [`character:hana`](characters/hana.md) | Hana | — | official |
| [`character:hans`](characters/hans.md) | Hans | — | official |
| [`character:jafar`](characters/jafar.md) | Jafar | ジャファー | official |
| [`character:judy-hopps`](characters/judy-hopps.md) | Judy Hopps | ジュディ・ホップス | official |
| [`character:kanga`](characters/kanga.md) | Kanga | — | official |
| [`character:lionheart`](characters/lionheart.md) | Lionheart | — | official |
| [`character:madam-mim`](characters/madam-mim.md) | Madam Mim | — | official |
| [`character:maleficent`](characters/maleficent.md) | Maleficent | マレフィセント | official |
| [`character:martin`](characters/martin.md) | Martin | マーティン | official |
| [`character:merlin`](characters/merlin.md) | Merlin | マーリン | official |
| [`character:mickey-mouse`](characters/mickey-mouse.md) | Mickey Mouse | ミッキーマウス | official |
| [`character:milo-thatch`](characters/milo-thatch.md) | Milo Thatch | — | official |
| [`character:minnie-mouse`](characters/minnie-mouse.md) | Minnie Mouse | ミニーマウス | official |
| [`character:mirabel-madrigal`](characters/mirabel-madrigal.md) | Mirabel Madrigal | ミラベル・マドリガル | official |
| [`character:mr-smee`](characters/mr-smee.md) | Mr. Smee | ミスター・スミー | official |
| [`character:mulan`](characters/mulan.md) | Mulan | ムーラン | secondary |
| [`character:pegasus`](characters/pegasus.md) | Pegasus | ペガサス | official |
| [`character:peter-pan`](characters/peter-pan.md) | Peter Pan | ピーター・パン | official |
| [`character:piglet`](characters/piglet.md) | Piglet | ピグレット | secondary |
| [`character:queen-of-hearts`](characters/queen-of-hearts.md) | Queen of Hearts | ハートの女王 | official |
| [`character:rayyan`](characters/rayyan.md) | Rayyan | — | secondary |
| [`character:shanzay`](characters/shanzay.md) | Shanzay | シャンザイ | official |
| [`character:shere-khan`](characters/shere-khan.md) | Shere Khan | シア・カーン | official |
| [`character:the-curator`](characters/the-curator.md) | The Curator | キュレーター | official |
| [`character:the-horned-king`](characters/the-horned-king.md) | The Horned King | — | official |
| [`character:the-queen`](characters/the-queen.md) | The Queen (Snow White) | — | official |
| [`character:the-sultan`](characters/the-sultan.md) | The Sultan | — | official |
| [`character:tinker-bell`](characters/tinker-bell.md) | Tinker Bell | — | official |
| [`character:ursula`](characters/ursula.md) | Ursula | アースラ | official |
| [`character:venturo`](characters/venturo.md) | Venturo | ヴェンチュロ | official |
| [`character:violet-parr`](characters/violet-parr.md) | Violet Parr | — | official |
| [`character:winnie-the-pooh`](characters/winnie-the-pooh.md) | Winnie the Pooh | くまのプーさん | secondary |
| [`character:yen-sid`](characters/yen-sid.md) | Yen Sid | イェン・シッド | secondary |

### 場所 (locations)
| ID | English | 日本語 | 信頼度 |
|---|---|---|---|
| [`location:archazias-island`](locations/archazias-island.md) | Archazia's Island | アーケイジアの島（地名形は推定） | official |
| [`location:archazias-palace`](locations/archazias-palace.md) | Archazia's palace / citadel and forge | — | official |
| [`location:azurite-sea`](locations/azurite-sea.md) | Azurite Sea | アズライト海（r2 訳、公式訳未確認） | official |
| [`location:beasts-castle`](locations/beasts-castle.md) | Beast's Castle | 野獣の城 | official |
| [`location:city-center`](locations/city-center.md) | City Center (Hyperia City) | — | official |
| [`location:clockwork-sawblades`](locations/clockwork-sawblades.md) | Clockwork Sawblades (Treacherous Trap) | — | official |
| [`location:cobra-pit`](locations/cobra-pit.md) | Cobra Pit (Seething Serpents) | — | official |
| [`location:cosmos`](locations/cosmos.md) | The Cosmos | — | official |
| [`location:crystal-gate`](locations/crystal-gate.md) | Crystal Gate (Unbreakable Boundary) | — | official |
| [`location:deepwell-labyrinth`](locations/deepwell-labyrinth.md) | Deepwell Labyrinth (Mystifying Halls) | — | official |
| [`location:edge-of-lorcana`](locations/edge-of-lorcana.md) | Edge of Lorcana | ロルカナの果て | official |
| [`location:endless-staircase`](locations/endless-staircase.md) | Endless Staircase (Perilous Ascent) | — | official |
| [`location:great-illuminary`](locations/great-illuminary.md) | Great Illuminary | 大イルミナ | official |
| [`location:hall-of-illusions`](locations/hall-of-illusions.md) | Hall of Illusions (Mysterious Chamber) | — | official |
| [`location:hall-of-lorcana`](locations/hall-of-lorcana.md) | Hall of Lorcana | ロルカナの殿堂 | official |
| [`location:heart-of-the-vine`](locations/heart-of-the-vine.md) | Heart of the Vine | — | official |
| [`location:hyperia-city`](locations/hyperia-city.md) | Hyperia City | ハイペリアシティ | official |
| [`location:ink-moat`](locations/ink-moat.md) | Ink Moat (First Line of Defense) | — | official |
| [`location:inkdark`](locations/inkdark.md) | The Inkdark | — | official |
| [`location:inklands`](locations/inklands.md) | Inklands | インクランド | official |
| [`location:inkwell-caverns`](locations/inkwell-caverns.md) | Inkwell Caverns | — | official |
| [`location:jafars-palace`](locations/jafars-palace.md) | Jafar's palace | — | official |
| [`location:khan-industries`](locations/khan-industries.md) | Khan Industries (Greenway Landmark) | カーン産業 - グリーンウェイの名所 | official |
| [`location:khan-stadium`](locations/khan-stadium.md) | Khan Stadium | カーンスタジアム | official |
| [`location:lorcana`](locations/lorcana.md) | Lorcana | ロルカナ | official |
| [`location:magic-hyperia`](locations/magic-hyperia.md) | M.A.G.I.C. (Multidisciplinary Academy for Genius, Imagination, and Creativity) | — | official |
| [`location:marigold-district`](locations/marigold-district.md) | Marigold District (Hyperia City) | — | official |
| [`location:merlins-shop-and-smithy`](locations/merlins-shop-and-smithy.md) | Merlin's Shop and Smithy (Magical Market) | マーリンの工房店 – 魔法マーケット | official |
| [`location:mysterious-ruins`](locations/mysterious-ruins.md) | Mysterious Ruins | — | official |
| [`location:old-towne-hyperia`](locations/old-towne-hyperia.md) | Old Towne Hyperia | — | official |
| [`location:port-authority`](locations/port-authority.md) | Port Authority (Center Hub) | — | official |
| [`location:remote-inklands`](locations/remote-inklands.md) | Remote Inklands (desert ruins) | — | official |
| [`location:ring-of-stones`](locations/ring-of-stones.md) | Ring of Stones | ストーンサークル | official |
| [`location:royal-armory`](locations/royal-armory.md) | Royal Armory (Heavily Guarded) | — | official |
| [`location:the-bitterwood`](locations/the-bitterwood.md) | The Bitterwood | — | official |
| [`location:ursulas-lair`](locations/ursulas-lair.md) | Ursula's lair | — | official |
| [`location:vine-chamber`](locations/vine-chamber.md) | Chamber (inside the Vine) | — | official |
| [`location:vine-darkness`](locations/vine-darkness.md) | Darkness (inside the Vine) | — | official |
| [`location:vine-entrance`](locations/vine-entrance.md) | Vine Entrance | — | official |
| [`location:vine-garden`](locations/vine-garden.md) | Garden (inside the Vine) | — | official |
| [`location:vine-staircase`](locations/vine-staircase.md) | Staircase (inside the Vine) | — | official |
| [`location:wandering-straits`](locations/wandering-straits.md) | Wandering Straits (Hyperia City) | — | official |

### 概念 (concepts)
| ID | English | 日本語 | 信頼度 |
|---|---|---|---|
| [`concept:chromicon`](concepts/chromicon.md) | Chromicons | クロミコン（例: アメジストのクロミコン） | official |
| [`concept:coil`](concepts/coil.md) | Coils | コイル（アンバー・コイル 等） | official |
| [`concept:dreamborn`](concepts/dreamborn.md) | Dreamborn | ドリームボーン | official |
| [`concept:dual-inkcasting`](concepts/dual-inkcasting.md) | Dual-inkcasting | デュアルインク（カード種別の和名） | official |
| [`concept:entangled-glimmer`](concepts/entangled-glimmer.md) | Entangled glimmers | カラミティ | official |
| [`concept:floodborn`](concepts/floodborn.md) | Floodborn | フラッドボーン | official |
| [`concept:glimmer`](concepts/glimmer.md) | Glimmer | グリマー | official |
| [`concept:hexwell`](concepts/hexwell.md) | Hexwell | ヘックスウェル | official |
| [`concept:hexwell-crown`](concepts/hexwell-crown.md) | Hexwell Crown | ヘックスウェルの王冠 | secondary |
| [`concept:hunnymancy`](concepts/hunnymancy.md) | Hunnymancy / Hunny classes | — | official |
| [`concept:illumineer`](concepts/illumineer.md) | Illumineer | イルミニア | official |
| [`concept:illusion-glimmer`](concepts/illusion-glimmer.md) | Illusion / phantasm glimmers | イリュージョン（クラス名） | official |
| [`concept:ink`](concepts/ink.md) | Ink | インク | official |
| [`concept:ink-amplifier`](concepts/ink-amplifier.md) | Ink Amplifier | — | official |
| [`concept:ink-colors`](concepts/ink-colors.md) | Ink colors (six) | アンバー / アメジスト / エメラルド / ルビー / サファイア / スティール | official |
| [`concept:ink-drops`](concepts/ink-drops.md) | Ink drops | インク・ドロップ | official |
| [`concept:inkcaster`](concepts/inkcaster.md) | Inkcaster | インクキャスター | official |
| [`concept:inkrunner`](concepts/inkrunner.md) | Inkrunner | インクランナー | official |
| [`concept:ley-lines`](concepts/ley-lines.md) | Ley lines | — | official |
| [`concept:lore`](concepts/lore.md) | Lore | ロア | official |
| [`concept:lorebook`](concepts/lorebook.md) | Lorebook | ロアの書 | official |
| [`concept:mixed-ink`](concepts/mixed-ink.md) | Mixed ink | 混ざり合ったインク | official |
| [`concept:prophecy`](concepts/prophecy.md) | Madrigal prophecy | 予言 | official |
| [`concept:reforged-crown`](concepts/reforged-crown.md) | The Reforged Crown | — | official |
| [`concept:rules-of-villainy`](concepts/rules-of-villainy.md) | Rules of Villainy | 悪役のルール | official |
| [`concept:sorcerers-spellbook`](concepts/sorcerers-spellbook.md) | The Sorcerer's Spellbook | 魔法使いの呪文書 | official |
| [`concept:story-star`](concepts/story-star.md) | Story Star | ストーリー・スター | official |
| [`concept:story-star-cage`](concepts/story-star-cage.md) | Story Star Cage | — | official |
| [`concept:storyborn`](concepts/storyborn.md) | Storyborn | ストーリーボーン | official |
| [`concept:supreme-sorcerer-of-lorcana`](concepts/supreme-sorcerer-of-lorcana.md) | Supreme Sorcerer of Lorcana | — | official |
| [`concept:team-shift`](concepts/team-shift.md) | Team / Duo Shift / Combo Shift | — | official |
| [`concept:the-black-cauldron`](concepts/the-black-cauldron.md) | The Black Cauldron | ブラック・コルドロン（ショップ表記） | official |
| [`concept:thought-scrolls`](concepts/thought-scrolls.md) | Thought scrolls | — | official |
| [`concept:triton-trident`](concepts/triton-trident.md) | Triton's trident | トライデント | official |
| [`concept:villain-council`](concepts/villain-council.md) | The Council (villains) | 評議会（r2 訳） | official |
| [`concept:vine-replica`](concepts/vine-replica.md) | Vine replicas ("Created by the Vine") | ヴァインズの創造物 | official |
| [`concept:vineling`](concepts/vineling.md) | Vineling | ヴァインリング | official |
| [`concept:whisper`](concepts/whisper.md) | Whispers | ささやき（disneylorcana.jp 表記、公式未確認） | official |

### 勢力 (factions)
| ID | English | 日本語 | 信頼度 |
|---|---|---|---|
| [`faction:the-vine`](factions/the-vine.md) | The Vine | ヴァインズ | secondary |

### メディア (media)
| ID | English | 日本語 | 信頼度 |
|---|---|---|---|
| [`media:case-files`](media/case-files.md) | Case Files #1–#4 (Whispers in the Well) | — | official |
| [`media:collectors-guide-sets-1-4`](media/collectors-guide-sets-1-4.md) | Disney Lorcana TCG – Official Collector's Guide: Sets 1–4 | — | official |
| [`media:collectors-guide-sets-5-8`](media/collectors-guide-sets-5-8.md) | Official Collector's Guide: Sets 5–8 | — | official |
| [`media:collectors-guide-sets-9-13`](media/collectors-guide-sets-9-13.md) | Official Collector's Guide: Sets 9–13 | — | official |
| [`media:companion-app`](media/companion-app.md) | Official companion app | — | official |
| [`media:core-lore-guide`](media/core-lore-guide.md) | CORE - Lore Guide Document (official PDF) | — | official |
| [`media:digital-game`](media/digital-game.md) | Disney Lorcana digital game | — | official |
| [`media:hanas-herborium`](media/hanas-herborium.md) | Hana's Herborium | — | official |
| [`media:hyperia-city-town-map`](media/hyperia-city-town-map.md) | Hyperia City town map (prerelease box insert) | — | official |
| [`media:illumineer-tales`](media/illumineer-tales.md) | "Illumineer Tales" (video series) | — | community |
| [`media:iq-deep-trouble`](media/iq-deep-trouble.md) | Illumineer's Quest: Deep Trouble | — | official |
| [`media:iq-great-hunny-rescue`](media/iq-great-hunny-rescue.md) | Illumineer's Quest: The Great Hunny Rescue | — | official |
| [`media:iq-palace-heist`](media/iq-palace-heist.md) | Illumineer's Quest: Palace Heist | — | official |
| [`media:ja-edition`](media/ja-edition.md) | Japanese edition (Takara Tomy) | 日本語版（タカラトミー） | secondary |
| [`media:lorcana-notebook`](media/lorcana-notebook.md) | Disney Lorcana Notebook | — | official |
| [`media:lore-cards-set7`](media/lore-cards-set7.md) | Archazia's Island Lore cards | — | official |
| [`media:lorecast`](media/lorecast.md) | Lorecast | — | official |
| [`media:official-short-stories`](media/official-short-stories.md) | Official website short stories | — | secondary |
| [`media:players-guide`](media/players-guide.md) | Player's Guide (Illumineer's Trove 同梱) | — | official |
| [`media:quest-of-wonders`](media/quest-of-wonders.md) | Disney Lorcana Quest of Wonders: An Illumineer's Lorebook | — | official |
| [`media:quick-start-books`](media/quick-start-books.md) | Quick Start Books | — | official |
| [`media:short-story-a-fantastic-discovery`](media/short-story-a-fantastic-discovery.md) | A Fantastic Discovery | — | secondary |
| [`media:short-story-adventures-on-the-horizon`](media/short-story-adventures-on-the-horizon.md) | Adventures on the Horizon | — | secondary |
| [`media:short-story-encountering-archazia`](media/short-story-encountering-archazia.md) | Encountering Archazia | — | secondary |
| [`media:short-story-the-mole-and-the-street-rat`](media/short-story-the-mole-and-the-street-rat.md) | The Mole and the Street Rat | — | secondary |
| [`media:short-story-the-vanishing-act`](media/short-story-the-vanishing-act.md) | The Vanishing Act | — | secondary |
| [`media:story-page-video`](media/story-page-video.md) | "The Story Begins" video (official story page) | — | official |
| [`media:video-ink-flood-unleashed`](media/video-ink-flood-unleashed.md) | Story Trailer "Ink Flood Unleashed" | — | official |
| [`media:video-rotf-lore`](media/video-rotf-lore.md) | Rise of the Floodborn lore video | — | official |
| [`media:video-story-trailer-launch`](media/video-story-trailer-launch.md) | Launch story trailer | — | official |
| [`media:video-teaser-2023`](media/video-teaser-2023.md) | Narrative teaser ("The First Chapter") | — | official |
| [`media:visual-guide`](media/visual-guide.md) | Disney Lorcana: A Visual Guide Through the Magical Realm | — | official |
| [`media:we-are-royale-trailers`](media/we-are-royale-trailers.md) | Animated trailers by We Are Royale | — | secondary |

### 出来事 (events)
| ID | English | 日本語 | 信頼度 |
|---|---|---|---|
| [`event:anna-abduction`](events/anna-abduction.md) | Ursula's abduction of Anna | — | official |
| [`event:d23-2026-lorcana-panel`](events/d23-2026-lorcana-panel.md) | D23 2026 Disney Lorcana panel | — | official |
| [`event:endless-winter`](events/endless-winter.md) | The endless winter (Winterspell) | — | official |
| [`event:epcot-festival-of-the-arts`](events/epcot-festival-of-the-arts.md) | EPCOT Festival of the Arts – Disney Lorcana | — | secondary |
| [`event:festival-and-cryptic-map`](events/festival-and-cryptic-map.md) | The festival and the cryptic map | — | official |
| [`event:jafars-reign`](events/jafars-reign.md) | Jafar's reign as "high sultan" | — | official |
| [`event:missing-mermaid`](events/missing-mermaid.md) | The missing mermaid | 行方不明の人魚 | official |
| [`event:the-flood`](events/the-flood.md) | The Flood (ink flood) | フラッド（文脈により大水・洪水。ボゴ署長は「インクの大量漏洩」） | official |

## 表記ゆれ・別名
| 正規 ID | 別表記 | 備考 |
|---|---|---|
| character:shanzay | Shayzan（英）/ シャンサイ（disneylorcana.jp）/ シャンゼイ（r1・r2 の音写） | 公式和名はシャンザイ（タカラトミー） |
| concept:entangled-glimmer | カラミティ（公式和訳） | 英語 entangled |
| concept:lorebook | ロアの書（公式和訳） | |
| faction:the-vine | ヴァインズ（Set13 以降）/ つる（11-68） | 和訳のゆれ |
| character:venturo | ヴェンチューロ（disneylorcana.jp） | 公式和名はヴェンチュロ |
| location:great-illuminary | グレート・イルミナリー（disneylorcana.jp）/ Great Illusionary（Set2 リーク誤記）/ イルミナの塔（塔部分） | 公式和名は大イルミナ |
| character:cordelia | Cordellia | Lady のカードの誤植 |
| set:14-hyperia-city | ハイベリアシティ | 販売ページの誤記 |
| set:12-wilds-unknown | Wilds Kingdom | Miniature Market の誤記と推定 |
| media:official-short-stories | "The Roar of Rushing Ink" = "The Hall of Lorcana" | wiki による別名 |
| concept:reforged-crown | Hexwell Crown（報道） | Palace Heist の争奪対象。同一物かは未確認 |
| media:lorecast | Lorcast | 公式 URL のスラッグ |
| concept:ink-colors | Steel=スティール（スチールではない） | 公式日本語 |

## ゲーム用語の日英対応（参考・物語外）
出典: r4-community-ja glossary（日本語総合ルール 2.3.0 と英語版第 8 章の節順対照、GitHub ミラー hexastix/disney-lorcana-tcg-resources@281c03a）。official。

| 英語 | 日本語 |
|---|---|
| Alert | 警戒 |
| Bodyguard | 護衛 |
| Boost | （日本語総合ルールに節なし。disneylorcana.jp は「ブースト」= 非公式） |
| Challenger | 果敢 |
| Evasive | 回避 |
| Reckless | 暴勇 |
| Resist | 耐久 |
| Rush | 突進 |
| Shift | 変身 |
| Singer | 歌声 |
| Sing Together | 合唱 |
| Support | 支援 |
| Vanish | 霧消 |
| Ward | 魔除 |
| Adventurous | 冒険心 |
| inkwell | インクウェル |
| Illuminary icon | イルミナリー・アイコン |
| Story Star | ストーリー・スター |
| classification | クラス（42 語の英日対応は raw/r4-community-ja/20261212-glossary-ja-en.md。Boss / Colossus / Entangled / Ghost / Whisper は日本語版に無い） |
