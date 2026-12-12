---
stream: r2-card-flavor
topic: card-flavor-03-into-the-inklands
collected: 2026-12-12
method: Ravensburger 公式アプリのカードカタログ JSON（GitHub 上のミラー great-illuminary/lorcana-data, commit 8e7f301, 2026-07-12）からフレーバーテキストを機械抽出し、物語キーワード（Lorcana/Illumineer/Inklands/Illuminary/ink/flood/lore/glimmer/vine/crown/chromicon 等）で一次選別 → 手動で重要度付け・日本語要約
queries: ["gh search/repositories lorcana", "git clone great-illuminary/lorcana-data"]
source_en: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json
source_ja: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/ja/full.json
---

# Into the Inklands （[[set:03-into-the-inklands]]）— カードのフレーバーテキストに見る物語

- カード数: 211（うちフレーバーテキストあり 165）
- 分類: Storyborn 86 / Dreamborn 43 / Floodborn 17
- 信頼度: すべて `official`（製品本体のカードテキスト。Ravensburger 公式アプリのデータを第三者が GitHub にミラーしたもの）。日本語公式訳はタカラトミー版データ（セット1〜4・Gateway・Deep Trouble の一部のみ）。
- 重要度: **A**=ロルカナ独自の設定・事件・固有名詞に直接触れる / **B**=世界観の補強 / **C**=背景描写のみ

## 物語的に重要なフレーバーテキスト

- **[A] Orville – Ace Pilot** （13/204 EN 3、日本語名: オービル – エースパイロット）
  - 原文: "'Boy, look at those things go! Whaddaya call 'em? Inkrunners? I wish I could fly like that.'"
  - 日本語公式訳: 「「おい、空を見ろ！アレは何てんだ？”インクランナー”？俺もあんな風に飛んでみたいもんだぜ」」
  - 要約: オービル「あれは何だ？インクランナー？」。インクランナー（Inkrunner、インクランドの飛行乗り物）の初出。
  - エンティティ: [[set:03-into-the-inklands]] [[concept:inkrunner]] [[location:inklands]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Queen of Hearts – Wonderland Empress** （20/204 EN 3、日本語名: ハートの女王 – ふしぎの国の女帝）
  - 原文: "The more of the Inklands she claims, the more she wants."
  - 日本語公式訳: 「インクランドを占領すればするほど、女王はさらに多くを求める。」
  - 要約: ハートの女王はインクランドを占領すればするほど、さらに欲しがる（女王の領土拡大）。
  - 再録: set9#23
  - エンティティ: [[set:03-into-the-inklands]] [[character:queen-of-hearts]] [[location:inklands]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Flotsam – Riffraff** （72/204 EN 3、日本語名: フロットサム – ごろつき）
  - 原文: "'Ursula needs lore to complete her plan. . . .'"
  - 日本語公式訳: 「「あのお方の計画にはロアが必要だ…」」
  - 要約: フロットサム「アースラは計画を完成させるためにロアが必要だ…」。セット3〜4のアースラの陰謀の伏線。
  - エンティティ: [[set:03-into-the-inklands]] [[character:ursula]] [[concept:lore]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Peter Pan – Lost Boy Leader** （82/204 EN 3、日本語名: ピーター・パン – ロスト・ボーイズのリーダー）
  - 原文: "The Illumineers needed someone to find a missing spellbook, and Peter was the first to volunteer."
  - 日本語公式訳: 「イルミニアは失われた呪文書を探してくれる誰かを必要としており、ピーターは真っ先に手を挙げました。」
  - 要約: イルミニアは失われた呪文書を探す者を必要とし、ピーターが真っ先に志願した。グリマーがイルミニアの依頼で動く構図。
  - エンティティ: [[set:03-into-the-inklands]] [[concept:illumineer]] [[concept:sorcerers-spellbook]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Ursula – Deceiver of All** （91/204 EN 3、日本語名: アースラ – 七つの海の騙し屋）
  - 原文: "'I don't want much—just the most powerful lore!'"
  - 日本語公式訳: 「「そんなにたくさんはいらないの…一番パワフルなロアだけでいいわ！」」
  - 要約: アースラ「欲しいのは一番強力なロアだけ」。
  - エンティティ: [[set:03-into-the-inklands]] [[character:ursula]] [[concept:lore]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Prince Eric – Expert Helmsman** （121/204 EN 3、日本語名: エリック王子 – 腕利きの舵取り）
  - 原文: "The storm came out of nowhere, forcing Eric to turn back before he reached the mysterious structure at the edge of Lorcana."
  - 日本語公式訳: 「どこからともなく嵐が巻き起こり、エリックはロルカナの果てにある謎めいた建造物にたどり着く前に引き返さざるを得なくなった。」
  - 要約: 突然の嵐により、エリックは「ロルカナの果てにある謎の建造物」に辿り着く前に引き返した。ロルカナの果て（edge of Lorcana）のミステリー。
  - エンティティ: [[set:03-into-the-inklands]] [[concept:edge-of-lorcana]] [[location:lorcana]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Aurelian Gyrosensor** （163/204 EN 3、日本語名: オーレリアン・ジャイロセンサー）
  - 原文: "“It can point you toward lost lore, but if you’re not careful, it’ll lead you off a cliff.” / —Venturo, an Illumineer"
  - 日本語公式訳: 「「こいつは失われたロアの在処を指し示してくれる。ただし足下は自分で注意しろ」 / ― イルミニアのヴェンチュロ」
  - 要約: イルミニアのヴェンチュロ「（オーレリアン・ジャイロセンサーは）失われたロアの方向を示すが、気をつけないと崖から落ちる」。オリジナルキャラ Venturo の初出。
  - 再録: set9#167
  - エンティティ: [[set:03-into-the-inklands]] [[character:venturo]] [[concept:illumineer]] [[concept:lore]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Mickey Mouse – Stalwart Explorer** （181/204 EN 3、日本語名: ミッキーマウス – 勇敢な探検家）
  - 原文: "Mickey knew just where to start searching for the Sorcerer’s Hat, but he didn’t expect it to be guarded."
  - 日本語公式訳: 「ミッキーには魔法使いの帽子のありかについての心当たりはあったが、それが守られていることは予想していなかった。」
  - 要約: ミッキーは魔法使いの帽子（Sorcerer's Hat）を探す場所に心当たりがあったが、守護者がいるとは思わなかった。
  - エンティティ: [[set:03-into-the-inklands]] [[character:mickey-mouse]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[A] Gizmosuit** （200/204 EN 3、日本語名: ギズモスーツ）
  - 原文: "It stands in the Hall of Lorcana, waiting for someone to speak the secret words."
  - 日本語公式訳: 「ロルカナの殿堂で静かに立つそれは、誰かの秘密の合言葉を待っている。」
  - 要約: ギズモスーツは「ロルカナの殿堂（Hall of Lorcana）」に立ち、誰かが秘密の言葉を唱えるのを待っている。
  - エンティティ: [[set:03-into-the-inklands]] [[location:hall-of-lorcana]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Joshua Sweet – The Doctor** （5/204 EN 3、日本語名: ジョシュア・スウィート – ドクター）
  - 原文: "“Heading out to the Inklands? Come on back if you need patching up.”"
  - 日本語公式訳: 「「インクランドへ向かうのか？首が痛くなったらいつでも戻ってきな」」
  - 要約: ジョシュア・スウィート「インクランドへ出かけるのか？治療が必要なら戻ってきな」。
  - エンティティ: [[set:03-into-the-inklands]] [[location:inklands]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Kida – Atlantean** （6/204 EN 3、日本語名: キーダ – アトランティス人）
  - 原文: "Welcome to the Inklands!"
  - 日本語公式訳: 「インクランドへようこそ！」
  - 要約: キーダ「インクランドへようこそ！」（セット3『Into the Inklands』の導入）。
  - エンティティ: [[set:03-into-the-inklands]] [[location:inklands]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Boss's Orders** （25/204 EN 3、日本語名: ボスの命令）
  - 原文: "'Snoops! I know you can look harder! Find me that lore!' / —Madame Medusa"
  - 日本語公式訳: 「「スヌープス！もっとしっかりお探しよ！あのロアを見つけるんだ！」  / ― マダム・メデューサ」
  - 要約: マダム・メデューサ「スヌープス！もっと探して！あのロアを見つけな！」。ヴィランによるロア争奪。
  - エンティティ: [[set:03-into-the-inklands]] [[concept:lore]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Diablo – Faithful Pet** （37/204 EN 3、日本語名: ディアブロ – 忠実なペット）
  - 原文: "With a little ink-enhanced magic, nothing escapes his sight."
  - 日本語公式訳: 「インクの魔法がかけられた彼の目からは何者も逃れられない。」
  - 要約: インクで強化された魔法により、ディアブロの目からは何も逃れられない。
  - エンティティ: [[set:03-into-the-inklands]] [[concept:ink]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Magic Carpet – Flying Rug** （47/204 EN 3、日本語名: 魔法のじゅうたん – 空飛ぶ敷物）
  - 原文: "“Carpet and I can swoop in, grab the lore, and be back before anyone knows it!” / —Aladdin"
  - 日本語公式訳: 「「コイツとなら、誰にも気付かれずにロアを取ってこれるさ！」 / ― アラジン」
  - 要約: アラジン「絨毯とならこっそりロアを取ってこれる」。
  - エンティティ: [[set:03-into-the-inklands]] [[concept:lore]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Bestow a Gift** （60/204 EN 3、日本語名: 贈り物を授けよう）
  - 原文: "'From magic ink I call this gift.  / Fly my minion, thy wings be swift!' / —Maleficent"
  - 日本語公式訳: 「「汝に授ける、インクの魔法 我の手先よ、天空を舞おう！」 / ― マレフィセント」
  - 要約: マレフィセント「魔法のインクよりこの贈り物を呼び出す」。インクで魔法を行使。
  - エンティティ: [[set:03-into-the-inklands]] [[concept:ink]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Jetsam – Riffraff** （76/204 EN 3、日本語名: ジェットサム – ごろつき）
  - 原文: "'There must be powerful lore here, very powerful.'"
  - 日本語公式訳: 「「ここにロアがあるはずだ、とてもパワフルなロアが」」
  - 要約: ジェットサム「ここには強力なロアがあるはずだ」。
  - エンティティ: [[set:03-into-the-inklands]] [[concept:lore]] [[character:ursula]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Ursula – Deceiver** （90/204 EN 3、日本語名: アースラ – 騙し屋）
  - 原文: "'Flotsam! Jetsam! Keep an eye out for scattered lore. Find me something special!'"
  - 要約: アースラ「フロットサム、ジェットサム！散らばったロアを見張って。特別なものを見つけておいで！」
  - エンティティ: [[set:03-into-the-inklands]] [[character:ursula]] [[concept:lore]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Della Duck – Unstoppable Mom** （106/204 EN 3、日本語名: デラ・ダック – 無敵のママ）
  - 原文: "“I survived the moon. How tough could the flooded Inklands be?”"
  - 日本語公式訳: 「「私は月で10年ひっどい味のガム嚙んでたのよ。 / フラッドまみれがなんだってのよ？」」
  - 要約: デラ・ダック「月で生き延びた私が、洪水に浸かったインクランドで怖気づく？」。
  - エンティティ: [[set:03-into-the-inklands]] [[location:inklands]] [[event:the-flood]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Madame Medusa – The Boss** （112/204 EN 3、日本語名: マダム・メデューサ – ザ・ボス）
  - 原文: "'Finding lore will be as easy as taking candy from children.'"
  - 日本語公式訳: 「「ロアを見つけるくらい、子供からお菓子を取り上げるくらい簡単だろうさ」」
  - 要約: マダム・メデューサ「ロア探しなんて子供から飴を取るくらい簡単」。
  - エンティティ: [[set:03-into-the-inklands]] [[concept:lore]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Simba – Scrappy Cub** （123/204 EN 3、日本語名: シンバ – やんちゃな仔ライオン）
  - 原文: "He’ll join the hunt for lore after he’s had a quick snack."
  - 日本語公式訳: 「彼もロア狩りに加わるんだ、おやつの後でね。」
  - 要約: シンバもおやつの後でロア狩りに参加する。
  - 再録: set9#105
  - エンティティ: [[set:03-into-the-inklands]] [[concept:lore]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Kit Cloudkicker – Spunky Bear Cub** （148/204 EN 3、日本語名: キット・クラウドキッカー – 活発なクマの子）
  - 原文: "Thrilled to have his airfoil back, he launched into the Inklands."
  - 日本語公式訳: 「愛用のスカイボードを取り戻したことに興奮して、彼はインクランドに飛び立った。」
  - 要約: キットはエアフォイルを取り戻し、インクランドへ飛び立った。
  - エンティティ: [[set:03-into-the-inklands]] [[location:inklands]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] Belle's House – Maurice's Workshop** （168/204 EN 3、日本語名: ベルの家 – モーリスの工房）
  - 原文: "Some of the most important tools in Lorcana are crafted here."
  - 日本語公式訳: 「ロルカナの最も重要な道具の一部が、ここで造られている。」
  - 要約: ロルカナで最も重要な道具の一部はここ（モーリスの工房）で作られている。
  - エンティティ: [[set:03-into-the-inklands]] [[location:lorcana]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]
- **[B] McDuck Manor – Scrooge's Mansion** （169/204 EN 3、日本語名: マクダック邸 – スクルージの屋敷）
  - 原文: "'It's only the coolest home in Lorcana!' / —Webby Vanderquack"
  - 日本語公式訳: 「「これこそが、ロルカナで一番クールな家よ！」 / ― ウェビー・ヴァンダークワック」
  - 要約: ウェビー「ロルカナで一番クールな家よ！」（マクダック邸がロルカナに存在）。
  - エンティティ: [[set:03-into-the-inklands]] [[location:lorcana]]
  - 出典: https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json （card_identifier で検索、2026-12-12 取得） [official]

## ストーリー性のあるカード名・サブタイトル（ロケーション／アイテム／Floodborn・Dreamborn）

**ロケーション**: Agrabah – Marketplace; Belle's House – Maurice's Workshop; De Vil Manor – Cruella's Estate; Fang – River City; Forbidden Mountain – Maleficent's Castle; Jolly Roger – Hook's Ship; Kuzco's Palace – Home of the Emperor; Maui's Place of Exile – Hidden Island; McDuck Manor – Scrooge's Mansion; Motunui – Island Paradise; Never Land – Mermaid Lagoon; Nottingham – Prince John's Castle; Pride Lands – Pride Rock; RLS Legacy – Solar Galleon; The Bayou – Mysterious Swamp; The Queen's Castle – Mirror Chamber; The Sorcerer's Tower – Wondrous Workspace; Tiana's Palace – Jazz Restaurant

**ロルカナ独自要素を含むアイテム/アクション名**: Aurelian Gyrosensor

**Floodborn / Dreamborn 版（サブタイトルに物語上の変容が表れる）**: Alice – Tea Alchemist (D); Baloo – von Bruinwald XIII (D); Captain Hook – Master Swordsman (D); Dewey – Showy Nephew (D); Diablo – Faithful Pet (D); Don Karnage – Prince of Pirates (D); Flotsam – Riffraff (D); Gramma Tala – Spirit of the Ocean (F); Gustav the Giant – Terror of the Kingdom (D); Helga Sinclair – Femme Fatale (F); Huey – Savvy Nephew (D); Jafar – Striking Illusionist (F); Jetsam – Riffraff (D); Jim Hawkins – Thrill Seeker (D); John Silver – Greedy Treasure Seeker (D); Kida – Protector of Atlantis (F); Kit Cloudkicker – Navigator (F); Little John – Resourceful Outlaw (F); Louie – Chill Nephew (D); Magic Broom – The Big Sweeper (D); Magica De Spell – The Midas Touch (F); Mickey Mouse – Stalwart Explorer (D); Mickey Mouse – Trumpeter (D); Milo Thatch – Clever Cartographer (D); Milo Thatch – King of Atlantis (F); Minnie Mouse – Funky Spelunker (D); Minnie Mouse – Musical Artist (D); Moana – Born Leader (F); Peter Pan – Lost Boy Leader (D); Peter Pan – Pirate's Bane (F); Pluto – Mickey's Clever Friend (D); Prince Eric – Expert Helmsman (D); Queen of Hearts – Wonderland Empress (D); Rafiki – Mystical Fighter (D); Robin Hood – Champion of Sherwood (F); Robin Hood – Daydreamer (D); Rufus – Orphanage Cat (D); Scrooge McDuck – Uncle Moneybags (D); Sheriff of Nottingham – Corrupt Official (D); Simba – Fighting Prince (D); Sir Hiss – Aggravating Asp (D); Stitch – Covert Agent (D); Stitch – Little Rocket (D); Stitch – Rock Star (F); The Firebird – Force of Destruction (D); The Queen – Hateful Rival (D); Tinker Bell – Very Clever Fairy (D); Ursula – Deceiver of All (D); Ursula – Sea Witch (D); Wendy Darling – Talented Sailor (D)


## 未確認・追加調査候補
- セットのテーマ説明文（製品パッケージ・公式サイト）はこのデータに含まれない → r1 の公式サイト調査と突き合わせ
- 日本語公式訳はセット5以降データ未収録（タカラトミー版の発売状況要確認）

## 使えた/使えなかった情報源
- 使えた: GitHub `great-illuminary/lorcana-data` の `data_existing/catalog/{en,ja}/full.json`（Ravensburger 公式アプリ API `api.lorcana.ravensburger.com` のスナップショット）
- 使えなかった: api.lorcast.com / lorcanajson.org / api.lorcana-api.com（プロキシで 403）

