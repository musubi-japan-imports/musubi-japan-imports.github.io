---
stream: r4-community-ja
topic: missing-ja-fill
collected: 2026-12-12
method: map/missing-ja.md（claude/lorcana-map b5002f6, 105 件）の和名補完。(a) 公式日本語カタログ（Ravensburger アプリ API の ja スナップショット, Set1–4, 930 枚）を英語カタログとカード番号で突合し、カード名・フレーバー中の訳語を抽出 (b) Set5+ はショップ単品ページを WebSearch [via search summary] (c) 公式 X / タカラトミー story ページ
queries: ["ロルカナ ヴァインズ・アタック 野獣の城 ストーンサークル ...", "ロルカナ アースラ \"Created by the Vine\" 日本語", "ロルカナ ハイペリアシティ カーン・インダストリーズ ...", "ロルカナ ハナ イルミニア 日本語 カード ヴァインの源"]
---

出典 (a) = 公式 ja カタログ https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/ja/full.json と同 en カタログ（カード番号 "n/204 JA s" ⇔ "n/204 EN s" で突合）。訳語は短い語句のみ引用。

## 補完できたもの（42 件）

| ID | 英語 | 日本語 | 信頼度 | 根拠 |
|---|---|---|---|---|
| character:basil | Basil | バジル | official | (a) 2-140《バジル - 鋭い私立探偵》 |
| character:judy-hopps | Judy Hopps | ジュディ・ホップス | official | (a) 2-152 |
| character:belle | Belle | ベル | official | (a) 4-36/37 |
| character:minnie-mouse | Minnie Mouse | ミニーマウス | official | (a) |
| character:mirabel-madrigal | Mirabel Madrigal | ミラベル・マドリガル | official | (a) 4-19《ミラベル・マドリガル - 予言を探す者》 |
| character:merlin | Merlin | マーリン | official | (a) ; takaratomy story「発見の幻視」 |
| character:mr-smee | Mr. Smee | ミスター・スミー | official | (a) |
| character:elsa | Elsa | エルサ | official | (a) |
| character:hades | Hades | ハデス | official | (a) 4-145《ハデス - 緻密な計略家》 |
| character:maleficent | Maleficent | マレフィセント | official | (a) |
| character:mickey-mouse | Mickey Mouse | ミッキーマウス | official | (a) |
| character:pegasus | Pegasus | ペガサス | official | (a) |
| character:queen-of-hearts | Queen of Hearts | ハートの女王 | official | (a) 3-20《ハートの女王 - ふしぎの国の女帝》 |
| character:yen-sid | Yen Sid | イェン・シッド | official | (a) |
| character:shere-khan | Shere Khan | シア・カーン | official | (a) |
| character:amazu | Amazu | アマズ | secondary [via search summary] | 12-134《アマズのインクキャスター》 https://dorasuta.jp/disneylorcana/product?pid=686197 |
| location:hall-of-lorcana | Hall of Lorcana | ロルカナの殿堂 | official | (a) 3-200 ギズモスーツ「ロルカナの殿堂で静かに立つ…」; 4-185 |
| location:edge-of-lorcana | Edge of Lorcana | ロルカナの果て | official | (a) 3-121 エリック王子「ロルカナの果てにある謎めいた建造物」 |
| location:beasts-castle | Beast's Castle | 野獣の城（11-136【冬の庭園】/ 13-141【ヴァインズ占拠】） | secondary [via search summary] | https://www.merdisney.jp/product/4756 , ショップ JA13 141/207 |
| location:ring-of-stones | Ring of Stones | ストーンサークル（13-73【ヴァインズの支配下】, 12-68【伝説の場所】） | secondary [via search summary] | https://www.manasource.net/product/194697 , https://www.merdisney.jp/product/4572 |
| location:khan-industries | Khan Industries – Greenway Landmark | カーン産業 - グリーンウェイの名所（14-204） | secondary [via search summary] | https://www.c-labo-online.jp/product/414825 |
| location:khan-stadium | Khan Stadium | カーンスタジアム（《カーンスタジアム - 最先端施設》） | official [via search summary] | 公式 X https://x.com/DisneyLOR_JP/status/2107667284823269519 |
| location:merlins-shop-and-smithy | Merlin's Shop and Smithy – Magical Market | マーリンの工房店 – 魔法マーケット | secondary [via search summary] | https://www.family-and-disney.fun/14th_hyperiacity_newcards/ |
| location:archazias-island | Archazia's Island | アーケイジアの島（セット名は「アーケイジアと魔法の島」） | official（セット名） / 地名形は推定 | 公式 X 第7弾 |
| concept:lorebook | Lorebook | ロアの書 | official | (a) 2-152 ジュディ「ロアの書に何が起こったのか」 |
| concept:sorcerers-spellbook | The Sorcerer's Spellbook | 魔法使いの呪文書（「呪文書」） | official | (a) 2-68 |
| concept:inkrunner | Inkrunner | インクランナー | official | (a) 3-13 オービル「”インクランナー”？」 |
| concept:entangled-glimmer | Entangled (glimmers) | カラミティ（「カラミティになっちまったグリマー」） | official | (a) 4-148 ジョン・シルバー, 4-104 ベンジャ, 4-115《ムーラン - カラミティの仇》 |
| concept:mixed-ink | Mixed ink | 混ざり合ったインク | official | (a) 4-36 ベル |
| concept:prophecy | Madrigal prophecy | 予言 | official | (a) 4-19, 4-47, 4-55, 4-97 |
| concept:triton-trident | Triton's trident | トライデント | official | (a) 4-43/46/63 |
| concept:hexwell-crown | Hexwell Crown | ヘックスウェルの王冠（文中は「王冠」） | official | (a) 4-57 アースラ「ヘックスウェルの王冠が必要なんだ」 |
| concept:hexwell | Hexwell | ヘックスウェル | official（王冠の名から） | (a) 4-57 |
| concept:coil | Coils | コイル（「アンバー・コイル」等） | secondary [via search summary] | round2 ファイル参照 |
| concept:vineling | Vineling | ヴァインリング | official | 総合ルール JP 5.3.3.2（round2） |
| concept:vine-replica | "Created by the Vine" | ヴァインズの創造物（例《アースラ - ヴァインズの創造物》13-26） | secondary [via search summary] | https://www.c-labo-online.jp/ （JA・13・026）, BIGWEB《スカー - ヴァインズの創造物》 |
| faction:the-vine | The Vine | ヴァインズ（セット名「ヴァインズ・アタック!」、《ヴァインズの源泉》= Source of the Vine 13-72） | official（セット名） / secondary（源泉） | https://lorcana-atari.jp/expansion/attack-of-the-vine/card/072 |
| concept:ink-drops | Ink drops | インク・ドロップ | official | 総合ルール JP 用語集「インク・ドロップ」（round2） |
| concept:illusion-glimmer | Illusion glimmers | イリュージョン（クラス名） | official（クラス） | 総合ルール JP 5.3.3.2 |
| concept:whisper | Whispers | ささやき | secondary [via search summary] | disneylorcana.jp（非公式）https://disneylorcana.jp/cardlist/set/whispers-in-the-well/ |
| event:missing-mermaid | The missing mermaid | 行方不明の人魚 | official | (a) 3-23 ウェンディ「行方不明の人魚を探しに」 |
| set:10 / set:11 | Whispers in the Well / Winterspell | 日本語版の単独セットなし。キュレーターズ・ライブラリー枠では英題のまま「WHISPERS IN THE WELL」「Winterspell」。ショップ記事に「ウィスパーズ・イン・ザ・ウェル」の表記 | official（未発売の事実） / secondary（カナ表記） | glossary 参照 ; https://torecamap.co.jp/column/lorcana-ja10cl/ |

### 補完の副産物（kb の既存エンティティの訳語確認）
- [official] Great Illuminary = **大イルミナ**（1-12, 1-47, 2-140, 2-149, 2-135）。Illuminary 単独 = **イルミナ**（4-48《魔法のほうき - イルミナの保守係》, 4-141「イルミナの庭」）。→ disneylorcana.jp の「グレート・イルミナリー」は非公式表記と確定。
- [official] story-forge = 物語の鍛冶場（1-47）。flood = **フラッド**（2-39, 2-61, 2-119, 2-135）／ 文脈により「大水」（2-4, 2-188）「洪水」（2-74）。ink flood = 「インクの大量漏洩」（2-175 ボゴ署長、警察の言い回し）。
- [official] Illumineer = イルミニア（3-82, 4-145, 2-68）、Venturo = ヴェンチュロ（3-163「イルミニアのヴェンチュロ」）→ 公式表記はヴェンチュロ（ヴェンチューロは非公式）。
- [official] Mystical Rose = 神秘の薔薇（4-64）、Hidden Inkcaster = 隠されしインクキャスター（4-98）、Aurelian Gyrosensor = オーレリアン・ジャイロセンサー（3-163）、Belle's House – Maurice's Workshop = ベルの家 - モーリスの工房（3-168）、McDuck Manor = マクダック邸（3-169）、Never Land – Mermaid Lagoon = ネバーランド - 人魚の入り江（3-32）。

## Set10/11 のキュレーターズ・ライブラリー（カード単位の追加調査）[secondary][via search summary]
日本語版では Set10 は「キュレーターズ・ライブラリー WHISPERS IN THE WELL」として JA10 型番で収録（買取サイト掲載 102 枚: https://card-value.jp/lorcana/cards/pack/ja10/ ）。カード名はメルカード（merdisney.jp）の単品ページ。

| 英語（番号） | 日本語 | 出典 |
|---|---|---|
| The Great Illuminary – Abandoned Laboratory (10-68) | 大イルミナ【放棄された研究室】 | https://www.merdisney.jp/product/4808 |
| Illuminary Tunnels – Linked Caverns (10-202) | イルミナのトンネル【繋がり合った洞窟網】 | https://www.merdisney.jp/product/4204 |
| Inkrunner (10-169) | インクランナー | https://www.merdisney.jp/product/5375 |
| Enigmatic Inkcaster (10-100) | 謎めいたインクキャスター | https://www.merdisney.jp/product/6167 |
| The Black Cauldron (10-32) | ブラック・コルドロン | https://www.merdisney.jp/product/4176 |
| Duckburg – Funso's Funzone (10-34) | ダックバーグ【ファンゾーのファンゾーン】 | https://www.merdisney.jp/product/4177 |
| White Agony Plains – Golden Lagoon (10-102) | ホワイトアゴニー平原【黄金の沼】 | https://www.merdisney.jp/product/4185 |
| Horned King's Castle (10-170) | ホーンド・キングの城 - 悪の要塞 | https://www.merdisney.jp/product/6178 |
| Zootopia – Police Headquarters (10-203) | ズートピア【警察本部】 | https://www.merdisney.jp/product/6145 |
| Frozen Vine – Botanical Oddity (11-68) | 凍りついたつる【怪奇なる植物】 | https://www.merdisney.jp/product/4749 |
| Beast's Castle – Winter Gardens (11-136) | 野獣の城【冬の庭園】 | https://www.merdisney.jp/product/4756 |
| Zootopia – Tundratown (11-34) | ズートピア【ツンドラ・タウン】 | https://www.merdisney.jp/product/6213 |
| (Sanctuary – Protected Land) (11-102) | 禁猟区【護られた土地】 | https://www.merdisney.jp/product/5463 |

- 注: 英語の版名（ダッシュ以降）は日本語ショップ名からの逆推定を含む。カード番号で R2 の CSV と突合して確定すること。
- 注: 11-68 は「凍りついた**つる**」で、Set13 以降の「ヴァインズ」と訳語が異なる（vine = つる / ヴァインズ の揺れ）→ conflict として記録。
- 新たに補完: location:inkwell-caverns → 洞窟網（「繋がり合った洞窟網」）と表現される。固有名「Inkwell Caverns」の直訳形は未確認。
- 見つからず（キュレーターズ・ライブラリー未収録と推定）: The Bitterwood – Underground Forest (10-135), Ink Amplifier (10-167), Webby Vanderquack – Knowledge Seeker (10-9), Emily Quackfaster (10-80) など Hana / Hana's Herborium 関連カード。→ character:hana, media:hanas-herborium, location:the-bitterwood, concept:ink-amplifier は **日本語版未収録（推定）**。

## 補完できなかったもの（63 件）と理由
凡例: **【日本語版なし（推定）】** = 日本語版に製品・カードが存在しない見込みのため和名が無いもの。**【未確認】** = 日本語版にあり得るが和名が取れていないもの。

- **【日本語版なし（推定）】**: set:g1-gateway、media:iq-deep-trouble / iq-palace-heist / iq-great-hunny-rescue（Illumineer's Quest の日本語版発売情報は見つからず）と、その中のロケーション 15 件（location:vine-*, heart-of-the-vine, clockwork-sawblades, cobra-pit, crystal-gate, deepwell-labyrinth, endless-staircase, hall-of-illusions, ink-moat, jafars-palace, royal-armory）、concept:story-star-cage / reforged-crown、media のうち英語のみの動画・ポッドキャスト・アプリ・短編・書籍（official-short-stories, players-guide, story-page-video, video-*, we-are-royale-trailers, lore-cards-set7, collectors-guide-*, companion-app, digital-game, illumineer-tales, lorecast, quest-of-wonders, quick-start-books, short-story-*, visual-guide）、event:d23-2026-lorcana-panel / epcot-festival-of-the-arts。
- **【日本語版なし（推定）】（Set10/11 のキュレーターズ・ライブラリー未収録と推定、上節参照）**: location:inkwell-caverns / mysterious-ruins / the-bitterwood、concept:ink-amplifier / ley-lines、media:hanas-herborium、character:hana。→ キュレーターズ・ライブラリー収録カードに該当カードがあれば和名あり。次回、カード単位（例 "The Bitterwood - Underground Forest" 10-135）でショップ検索。
- **【未確認】**: character:rayyan, cordelia；location:remote-inklands, vine-entrance, port-authority；concept:thought-scrolls, hunnymancy；event:anna-abduction（訳語ではなく出来事名。関連フレーバー 4-42「アナの姿はどこにもなかった」, 4-146 ハンス「アナをアースラの元に連れて行ける」は official）, event:jafars-reign；character:hana。

## 使えた/使えなかった情報源・検索のコツ
- 効いた: 公式 ja カタログ × en カタログのカード番号突合 → Set1–4 のフレーバー中の訳語が official で一括で取れる（ロアの書, ロルカナの殿堂, ロルカナの果て, カラミティ 等）。
- 効いた: 「<日本語名の一部> ロルカナ JA13」型のショップ検索（メルカード, C-labo, マナソース, トレカバース, DMM マイカ）で Set11–14 の和名＋型番。
- 効かなかった: 日本語キャラ名推測（ハナ・コーデリア・レイヤン）での検索。英語名からの逆引きは日本語ショップページが拾われにくい。
