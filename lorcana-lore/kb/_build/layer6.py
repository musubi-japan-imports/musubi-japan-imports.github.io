# layer6: r1 4150550（Set5–16）/ r5 0e4f9db（Q08–Q11）/ r4 743dd8f（missing-ja-fill）/ r3 f9e3af9（公式照合）
W = "https://disneylorcana.com/en/"
R1A = R1 + "/20261212-sets-05-08.md"; R1B = R1 + "/20261212-sets-09-12.md"; R1C = R1 + "/20261212-sets-13-16-and-media.md"
R5Q = lambda n: "raw/r5-questions/" + n
R4F = R4 + "/20261212-missing-ja-fill.md"; R3V = "raw/r3-media/20261212-official-verification-via-r1.md"
for a,b in {"set:cosmic-quest":"set:16-cosmic-quest","location:jafars-stronghold":"location:jafars-palace","location:below-the-inklands":"location:inkdark",
            "item:the-black-cauldron":"concept:the-black-cauldron","concept:flood-ink":"concept:mixed-ink","concept:archazia-forge":"location:archazias-palace",
            "location:magic-academy":"location:magic-hyperia"}.items(): ALIAS[a]=b
def r1(id, raw, src=(), **k):
    k.setdefault("notes", ["r1-official-story: 公式 WP 本文（製品ページ・ニュース）。旧 /story/* 由来は検索要約。"]); return add(id, "r1-official-story", raw, list(src), **k)
def new(id, en, ja, conf, first, stream, raw, src, summ, rel=(), notes=None):
    e = get(id, en, ja, conf, "", first)
    add(id, stream, raw, list(src), summary=summ, first=first, related=list(rel), ja=ja or e["ja"])
    e["summary"] = e["summary"].lstrip("\n- ")
    if notes is not None: e["notes"] = notes
    return e

# ---------- r1: Set5–8 ----------
r1("media:collectors-guide-sets-5-8", R1A, [W+"product/books/"], summary="公式あらすじ: \"Following the victory over the Ursula glimmer, the realm throws a party, but a cryptic map is found amid the revelry. It hints at a hidden island across the seas. … Yet as they test their new skills, a villainous vizier rises enacts a sinister scheme.\" [official: r1]")
r1("set:05-shimmering-skies", R1A, [W+"product/shimmering-skies/"], summary="公式: 大イルミナのそばで祝祭（\"games, food, music, dancing… an event the realm will always remember!\"）。新作品は Wreck-It Ralph と Frozen 2（魔法の森から戻った Anna, Elsa, Olaf）[official: r1]。削除済み章 3 本（検索要約）: \"Days and Knights of Peace\"（七人の小人が騎士になり見張り）、\"A Vision of Discovery\"（Merlin の捜索隊が隠された部屋でサファイアの Chromicon を発見）、\"The After Party – An Epilogue\"（王冠の破片を持つ Basil を Jafar が脅す: \"Once I have the Hexwell Crown, Lorcana shall be mine.\"）。")
new("event:festival-and-cryptic-map","The festival and the cryptic map","","official","set:05-shimmering-skies","r1-official-story",R1A,[W+"product/books/",W+"product/shimmering-skies/"],
    "Ursula に勝った後、大イルミナのそばで領域を挙げた祝祭。その騒ぎの中で、海の向こうの隠された島を示す謎めいた地図が見つかる（\"a cryptic map is found amid the revelry\"）→ Set6 の航海、Set7 の島へ [official: r1/r5]。",
    ["set:05-shimmering-skies","set:06-azurite-sea","location:archazias-island","media:collectors-guide-sets-5-8"],["r1/r5: 公式 WP 本文。"])
r1("set:06-azurite-sea", R1A, [W+"product/azurite-sea/"], summary="公式: \"Following an ancient map, you'll sail the beautiful yet unpredictable Azurite Sea.\" kakamora の海賊、\"the whirlpool of a new mystery\"、ココナッツ鎧の海賊・ずる賢い剣士・ロボット連れのライバル発明家。新作品は Big Hero 6 と Chip 'n Dale Rescue Rangers [official: r1]。", related=["event:festival-and-cryptic-map"])
r1("set:07-archazias-island", R1A, [W+"news/2025/02/2025-2-10_archazias-island-narrative/"], summary="公式: 島は猫や犬などの生き物の楽園で中心に城塞（citadel）。城塞の奥に伝説の鍛冶場（forge）があり \"some of the most unique talismans in all of Lorcana were crafted\"。Archazia は鍛冶場を守る罠と試練を作り、それが Illumineers の訓練場になる。背後では陰謀（\"ずる賢い大臣が中心にいるのか\"、\"Basil を催眠にかけたのは誰か\"）。各パックに物語のロアカード [official: r1]。", related=["location:archazias-palace"])
new("location:archazias-palace","Archazia's palace / citadel and forge","","official","set:07-archazias-island","r1-official-story",R1A,[W+"news/2025/02/2025-2-10_archazias-island-narrative/",W+"news/2025/05/2025-5_narrative/",W+"news/2025/02/2025-2-10_dual-ink/"],
    "島の中心の城塞（\"a mysterious owl-shaped castle\"）。高い壁の奥に伝説の鍛冶場（forge）があり、ロルカナでも特に珍しいタリスマンが作られた（悪い手に渡れば混乱を招く — Ursula と Hexwell Crown のように）。Archazia が罠と試練で守る。Set8 で Jafar がその深部で Hexwell Crown を再鍛造し、戴冠後は城塞を危険な要塞に変える [official: r1/r3/r5]。",
    ["character:archazia","location:archazias-island","concept:hexwell","concept:hexwell-crown","location:jafars-palace"],["r1/r3: 公式 WP 本文。"])
IDX["location:archazias-palace"]["conflicts"]=["島の鍛冶場（forge）と Hexwell（Set7 カードの力の源、r4 の wiki は「魔法の炉」）が同じものかは公式に明記なし"]
add("concept:hexwell","r1-official-story",R1A,related=["location:archazias-palace"],summary="Set7 の公式記事は島の城塞の奥の「伝説の鍛冶場」を語る（Hexwell の名は出ない）[r1]。")
r1("set:08-reign-of-jafar", R1A, [W+"news/2025/05/2025-5_narrative/", W+"news/2025/05/2025-5_next-chapter/", W+"product/palace-heist/"], summary="公式: Jafar は王冠の一方の破片を奪い、蛇の杖で Basil を催眠して残り半分を探させる。Archazia の宮殿の深部で王冠を再鍛造し、戴冠後は砂漠の砂を操って島の楽園を荒れ地に、城塞を要塞（罠、光と砂の幻影、動く巨像、砂の天災）に変える。\"Supreme Sorcerer of Lorcana\" となる。ロアカード全 20 枚で「危険な救出劇」。Jafar の物語は Reign of Jafar で完結（\"will culminate\"）[official: r1]。", related=["concept:supreme-sorcerer-of-lorcana","event:jafars-reign"])
new("concept:supreme-sorcerer-of-lorcana","Supreme Sorcerer of Lorcana","","official","set:08-reign-of-jafar","r1-official-story",R1A,[W+"product/palace-heist/"],
    "再鍛造した Hexwell Crown の力で Jafar が変貌した称号（\"Having reforged the broken Hexwell Crown, a Jafar glimmer has transformed into the formidable Supreme Sorcerer of Lorcana.\"）[official: r1/r3]。", ["character:jafar","concept:reforged-crown","concept:hexwell-crown"],["r1/r3: 公式 WP 本文。"])
add("concept:supreme-sorcerer-of-lorcana","r3-media",R3V)
cr = IDX["concept:reforged-crown"]; cr["conflicts"]=[]
add("concept:reforged-crown","r3-media",R3V,[W+"product/palace-heist/"],conf="official",summary="公式製品ページ: \"snatch the Reforged Crown\"、同梱 \"1 Reforged Crown tile\" [official: r3]。",notes=["解決: Hexwell Crown（壊れた元の王冠）を Jafar が作り直したもの = The Reforged Crown。報道とカードの表記はどちらも正しい。"])
ip = IDX["media:iq-palace-heist"]; ip["conflicts"]=[c for c in ip["conflicts"] if not c.startswith("争奪対象")]
add("media:iq-palace-heist","r3-media",R3V,[W+"product/palace-heist/"],notes=["解決: 争奪対象は Reforged Crown = 再鍛造された Hexwell Crown。"],related=["concept:supreme-sorcerer-of-lorcana"])
r1("location:jafars-palace", R1A, [W+"news/2025/05/2025-5_narrative/"], summary="公式: 戴冠した Jafar が Archazia の城塞を変えた要塞で、中心にほぼ難攻不落の玉座の間 [official: r1]。", related=["location:archazias-palace"])
r1("event:jafars-reign", R1A, [W+"news/2025/05/2025-5_narrative/"], summary="公式: 島の楽園が砂で荒れ地になる。最後はグリマーたちが力を合わせて王冠を取り返し、大臣を倒す（予告の文言）[official: r1]。", conflicts=["Jafar 敗北後の王冠の行方は公式に記述なし"])
r1("character:basil", R1A, [W+"news/2025/05/2025-5_narrative/"], summary="公式: Jafar の蛇の杖で催眠をかけられ、王冠の残り半分を探し出す [official: r1]。Set5 エピローグで王冠の破片を持ち Jafar に脅される [検索要約]。")
r1("character:merlin", R1A, summary="削除済み章 \"A Vision of Discovery\"（検索要約）: Merlin の捜索隊が隠された部屋でサファイアの Chromicon を見つける [r1]。")
r1("concept:chromicon", R1A, summary="章 \"A Vision of Discovery\"（検索要約）でサファイアの Chromicon が隠された部屋から見つかる [r1]。")
new("location:ursulas-lair","Ursula's lair","","official","set:04-ursulas-return","r3-media",R3V,[W+"product/deep-trouble/"],
    "Deep Trouble の戦場カードは Ursula との最初の遭遇の場所（\"at the site of your first encounter\"）[official: r3]。Set4 エピローグの検索要約: Ursula 敗北後、隠れ家の近くの泥の中から王冠の破片が見つかる [r1]。", ["character:ursula","media:iq-deep-trouble","concept:hexwell-crown"],["r3: 公式製品ページ。r1: 削除済み章の検索要約。"])

# ---------- r1: Set9–12 ----------
r1("set:09-fabled", R1B, [W+"news/2025/05/2025-5_next-chapter/"], summary="公式: \"The next chapter of Disney Lorcana TCG begins with the ninth set, Fabled\"。新作品は A Goofy Movie（Powerline）と Dumbo [official: r1]。")
r1("set:10-whispers-in-the-well", R1B, [W+"news/2025/10/2025-10-ducktales/", W+"news/2025/10/2025-10-whispers-new-classifications/", W+"news/2025/10/2025-10_whispers-in-the-well-press-release/"],
   summary="公式: \"Deep within the Great Illuminary, lie a series of caverns that contain long-forgotten secrets.\" Illumineers は不完全なグリマー Whisper の原因を探り、破れたロアブックのページの跡をたどってトンネルを抜け Inkwell Caverns へ。底に奇妙な建物の廃墟、遠くに地下の森。森には The Black Cauldron があり、Horned King が倒れたグリマーの復活に執着。Taran と Eilonwy は Cauldron Born から逃げる。探偵役は Judy と Nick（Case File #1–4）。\"the question remains as to where exactly these Whispers are coming from\"、\"sets up the next arc of storytelling\" [official: r1]。",
   related=["concept:the-black-cauldron","character:the-horned-king","location:inkwell-caverns","concept:whisper"])
r1("concept:whisper", R1B, [W+"news/2025/10/2025-10-whispers-new-classifications/"], summary="公式: \"These new types of glimmers are not fully formed, having been summoned off torn or damaged Lorebook pages.\" / \"They possess similar traits to their corporeal counterpart, but they are just an echo of it.\" 破れていないページ（＝インク）と組み合わせると新しい力を得る（ゲーム上の Boost）。発生源は公式でも謎 [official: r1]。[community] wiki は「Curator が昔使っていた研究室」に触れ、黒幕は Curator と示唆。")
r1("location:inkwell-caverns", R1B, [W+"news/2025/10/2025-10-ducktales/"], summary="公式: 大イルミナの奥深くの洞窟群。破れたロアブックのページの跡をたどって入る。底に奇妙な建物の廃墟、遠くに地下の森（The Bitterwood と推定）、The Black Cauldron [official: r1]。", related=["location:the-bitterwood","concept:the-black-cauldron","location:mysterious-ruins"],
   conflicts=["Inkdark（Set15）と Inkwell Caverns（Set10）が同じ地下世界かは未確認"])
new("concept:the-black-cauldron","The Black Cauldron","ブラック・コルドロン（ショップ表記）","official","set:10-whispers-in-the-well","r1-official-story",R1B,[W+"news/2025/10/2025-10-ducktales/","https://www.merdisney.jp/product/4176"],
    "Inkwell Caverns の森にある黒い大鍋。Horned King が倒れたグリマーの復活に執着し、Taran と Eilonwy は Cauldron Born から逃げる [official: r1]。和名「ブラック・コルドロン」はショップ単品ページ [secondary: r4]。", ["character:the-horned-king","location:inkwell-caverns"],["r1: 公式 WP 本文。和名は r4（検索要約）。"])
new("character:the-horned-king","The Horned King","","official","set:10-whispers-in-the-well","r1-official-story",R1B,[W+"news/2025/10/2025-10-ducktales/"],
    "Set10 で呼び出され、倒されたグリマーの復活に執着する（The Black Cauldron）[official: r1]。城のロケーション「ホーンド・キングの城 - 悪の要塞」(10-170, ショップ表記) [r4]。", ["concept:the-black-cauldron"],["r1: 公式 WP 本文。"])
r1("set:11-winterspell", R1B, [W+"news/2026/01/2026-01-winterspell-press-release/", W+"news/2026/02/winterspell-whats-in-a-set/"], summary="公式: Elsa のグリマーが Inklands から伸びる謎の植物（vine）を凍らせようとするが、魔法が裏目に出て冬が領域じゅうに広がる。リードデザイナー: \"she instead loses control of her powers and unleashes a winter shockwave that brings winter to Lorcana! It is only with the help of her sister that she can bring the endless winter to an end.\" 新作品は Mickey's Christmas Carol、Darkwing Duck、Pocahontas、Lilo & Stitch: The Series [official: r1]。",
   conflicts=["発売時期: 2025-08-01 の記事本文で \"coming in Q2 2026\" と \"coming Q1 2026\" が混在（実際は 2026-02-20）"], related=["event:endless-winter"])
new("event:endless-winter","The endless winter (Winterspell)","","official","set:11-winterspell","r1-official-story",R1B,[W+"news/2026/01/2026-01-winterspell-press-release/",W+"news/2026/02/winterspell-whats-in-a-set/"],
    "Elsa が Vine を凍らせようとして力を制御できなくなり、冬の衝撃波で終わらない冬をもたらす。妹 Anna の助けで終わる [official: r1]。カード: 「Well, that backfired. Anyone know how to thaw an Illuminary?」（Winterspell, —Shanzay）[official: r2/r5]。Elsa を inkcast したのは Shanzay という推測 [community: r5]。大会レポート: \"謎の（今は凍った）蔓\"。",
    ["character:elsa","faction:the-vine","character:shanzay","location:great-illuminary"],["r1/r5: 公式 WP 本文とカード。"])
add("event:endless-winter","r5-questions",R5Q("q10-martin-shanzay-venturo-roles.md"))
add("character:elsa","r1-official-story",R1B,related=["event:endless-winter"],summary="Winterspell: Vine を凍らせようとして終わらない冬を招き、Anna の助けで終わらせる [official: r1]。")
r1("set:12-wilds-unknown", R1B, [W+"product/wilds-unknown/", W+"news/2026/06/flood-ink-evolved/"], summary="公式: \"Brave glimmers of all shapes and plastics must traverse together through treacherous terrains to get back home.\" 領域の遠い片隅の脅威的な地形。Pixar 作品が初登場（Toy Story, The Incredibles, Brave）。その間に \"the vine sucked up all the magical mixed ink for itself\" [official: r1]。プレリリースボックスにバイオームのポストカードと旅人のプロモ。",
   conflicts=["Sulley（Monsters, Inc.）のデビュー: Wilds Unknown プレスリリース（欠落、検索要約）は言及 / 公式 2026-07 記事は Attack of the Vine! で導入","Illumineers が「なぜ」遠い場所にいたか（帰り道の出発点）は欠落したプレスリリースにあるはずで未確認"])

# ---------- r1: Set13–16 ----------
r1("set:13-attack-of-the-vine", R1C, [W+"product/attack-of-the-vine/"], summary="公式: Vine は Wilds Unknown の間に混合インク（flood ink）をすべて吸い上げ、不安定になって際限なく育つ。flood ink から新種 Vineling が生まれた（生まれたときから Floodborn で Shift 不要）。Vine は自分を守るためグリマーを捕らえて葉の Vineling（\"Created by the Vine\"）として複製し、複製は元の善悪にかかわらず宿主を守ることしか知らない。flood ink が無くなったため、グリマーたちは絆の力で flood ink なしに Shift できるようになった（Team / Duo Shift / Combo Shift）。新作品は Monsters, Inc.（Scare Floor）、Turning Red（4*Town のコンサート）、Up。製品ページ: \"勇敢な園遊会（garden party）が根の奥深くへ遠征\" → Great Hunny Rescue へ [official: r1]。",
   conflicts=["Enchanted のアート様式名: \"Cinemagic\"（Creative Spotlight）/ \"Cinemayhem\"（What's New 記事）。参考年代も '50s〜'70s / '60s〜'80s で食い違う"], related=["concept:team-shift"])
new("concept:team-shift","Team / Duo Shift / Combo Shift","","official","set:13-attack-of-the-vine","r1-official-story",R1C,[W+"product/attack-of-the-vine/"],
    "flood ink が Vine に吸い尽くされた後、グリマーたちは互いの絆の力で flood ink なしに Shift できるようになった（\"Through the bonds they share with each other, glimmers have unlocked the power to shift without flood ink!\"）[official: r1]。", ["concept:floodborn","concept:mixed-ink","faction:the-vine"],["r1: 公式 WP 本文。"])
r1("faction:the-vine", R1C, [W+"product/attack-of-the-vine/"], summary="公式（Set13）: \"With flood ink flowing through the vine, it was now able to bloom a new species never seen before: Vinelings.\" / \"To protect itself, it has begun trapping various glimmers and replicating them as leafy Vinelings.\" アート担当: \"a giant vine coursing with ink energy is wantonly destroying the realm\" [official: r1]。", conflicts=["Vine の発生源（なぜ Inklands に生えたか）と最終決着は公式に未記述（Hunny Rescue・Collector's Guide 9–13 待ち）"], related=["concept:team-shift","event:endless-winter"])
r1("concept:vineling", R1C, [W+"product/attack-of-the-vine/"], summary="公式: 生まれたときから Floodborn で Shift 不要（\"these Vinelings are Floodborn right from creation, not requiring Shift to power up\"）[official: r1]。")
r1("concept:vine-replica", R1C, [W+"product/attack-of-the-vine/"], summary="公式: 複製は \"whether they were good or evil before, they now know only to defend their host\" [official: r1]。")
r1("concept:mixed-ink", R1C, [W+"product/attack-of-the-vine/"], summary="公式では \"flood ink\" とも呼ぶ。Set12 の間に Vine がすべて吸い上げ、Set13 で Vineling を生む。以降グリマーは flood ink なしで Shift する [official: r1]。")
r1("media:iq-great-hunny-rescue", R1C, [W+"product/great-hunny-rescue/"], summary="公式: Vine の内部は自然にできた部屋がからみ合い、グリマーが閉じ込められている [official: r1]。2026-04 の books-announcement（欠落）は Vine アークの完結を述べていたとの検索要約 [r1]。")
add("media:iq-great-hunny-rescue","r3-media",R3V,[W+"product/great-hunny-rescue/"],summary="公式製品ページのプレイヤー側カード: Winnie the Pooh – Hunny Archmage、Tigger – Hunny Barbarian、Kanga – Hunny Bard、Violet Parr – Super Resilient、Boo – Energetic Child [official: r3]。",related=["character:kanga","character:violet-parr","character:boo"])
for (id,en,summ) in [("character:kanga","Kanga","Great Hunny Rescue のプレイヤー側カード Kanga – Hunny Bard（公式製品ページ）。Roo の \"Mama\" は Kanga [official: r3]。Hunny Bard は Set13 から [r2]。"),
                     ("character:violet-parr","Violet Parr","Great Hunny Rescue のプレイヤー側カード Violet Parr – Super Resilient [official: r3]。"),
                     ("character:boo","Boo","Great Hunny Rescue のプレイヤー側カード Boo – Energetic Child [official: r3]。")]:
    new(id,en,"","official","media:iq-great-hunny-rescue","r3-media",R3V,[W+"product/great-hunny-rescue/"],summ,["media:iq-great-hunny-rescue","concept:hunnymancy"],["r3: 公式製品ページ（R1 経由照合）。"])
add("concept:hunnymancy","r3-media",R3V,summary="Kanga – Hunny Bard（Q3 プレイヤー側）[official: r3]。",related=["character:kanga"])
r1("set:14-hyperia-city", R1C, [W+"news/2026/09/disney-lorcana-trading-card-game-heads-to-hyperia-city/", W+"news/2026/09/get-ready-for-some-city-living/", W+"product/hyperia-city/"],
   summary="公式: 地区は City Center、Wandering Straits、Old Towne Hyperia、Marigold District（Coco のグリマーが路上で演奏）、街の外れに M.A.G.I.C.。ink drops は最近発見された新しいエネルギー源で inkcasting を強める。路地や水路で「怪しい動き」（\"something nefarious is happening in the back alleys and waterways\"）。Judy と Nick が ink drops の件を捜査。Shere Khan は \"Khan Industries CEO\"。公式記事で「14 番目のセット」[official: r1/r3/r5]。",
   related=["location:city-center","location:wandering-straits","location:old-towne-hyperia","location:marigold-district","location:magic-hyperia","character:lionheart"])
for (id,en,summ) in [("location:city-center","City Center (Hyperia City)","Hyperia City の地区 [official: r1/r3]。"),
                     ("location:wandering-straits","Wandering Straits (Hyperia City)","Hyperia City の地区。水路の街 [official: r1/r3]。"),
                     ("location:old-towne-hyperia","Old Towne Hyperia","Hyperia City の旧市街地区 [official: r1/r3]。"),
                     ("location:marigold-district","Marigold District (Hyperia City)","Hyperia City の地区。Coco（Remember Me）のグリマーが路上で演奏する。Set14 のロケーション Land of the Dead – Marigold Bridge [official: r1/r2]。"),
                     ("location:magic-hyperia","M.A.G.I.C. (Multidisciplinary Academy for Genius, Imagination, and Creativity)","街の外れの研究機関。Big Hero 6 のグリマー（Honey Lemon など）が ink drop 技術を研究・実験する（\"busy researching and experimenting with the new ink drop technology\"）[official: r1]。カードの Institute of Technology – Honey Lemon's Lab と対応か [r2]。")]:
    new(id,en,"","official","set:14-hyperia-city","r1-official-story",R1C,[W+"news/2026/09/get-ready-for-some-city-living/",W+"product/hyperia-city/"],summ,["location:hyperia-city","set:14-hyperia-city"],["r1/r3: 公式 WP 本文。"])
    add("location:hyperia-city","r1-official-story",R1C,related=[id])
add("location:magic-hyperia","r1-official-story",R1C,related=["concept:ink-drops"])
new("character:lionheart","Lionheart","","official","set:14-hyperia-city","r5-questions",R5Q("q11-hyperia-city.md"),[],
    "Hyperia City の市長（Set14 #18 Lionheart – Incumbent Mayor、#147 Cleaning Up the City）[official: r5 カード]。", ["location:hyperia-city"],["r5: 公式カード本文（Lorcast CSV）。"])
add("location:hyperia-city","r5-questions",R5Q("q11-hyperia-city.md"),summary="r5 の整理: 物語の軸は ink drops の発見と Shere Khan の Khan Industries による独占（\"home to an ink drop empire\"）、その裏で路地と水路に何かがいる。Cordelia の台詞が 7 枚。市長は Lionheart。Set15 Inkdark とのつながりは未確定 [official / 推測]。",
    conflicts=["Hyperia City の「裏路地と水路の何か」の正体、Set15 Inkdark（Hades）との関係は未確認"], related=["character:lionheart"])
add("concept:ink-drops","r1-official-story",R1C,[W+"news/2026/09/get-ready-for-some-city-living/"],summary="公式: \"the recent discovery and development of ink drops now allows Illumineers to supercharge their inkcasting abilities\"。\"You never know who might be trying to get their paws on this precious resource.\" [official: r1/r5]",
    conflicts=["ink drops の出所（Merlin が作る / Inkdark で採れる / Vine 後のインクの行方と関係?）は未解決"])
add("character:shere-khan","r5-questions",R5Q("q11-hyperia-city.md"),summary="\"Khan Industries CEO\"（公式記事）。Set14 #83 Shere Khan – Ruthless Entrepreneur: \"Unfortunately, your usefulness has come to an end.\" [official: r1/r5]。",related=["concept:rules-of-villainy"])
IDX["character:shere-khan"]["extra"]["motivation"]={"summary":"ink drops の独占による権力（\"What we sell is power.\"）","source":"Set14 #199 Khan Transport Delivery（r2/r5 カード本文）","confidence":"official"}
r1("set:15-into-the-inkdark", R1C, [W+"product/into-the-inkdark/"], summary="公式: 策略家は Hades: \"A Hades glimmer is up to something sinister in the depths beneath the realm of Lorcana, and he's got some fiery ambitions that may cause a new threat to rise.\" 巨大グリマーの谷と洞窟状の鉱山を越える。新製品形態コレクターブースターと新レアリティ Illustrious（シリアル番号つき各 23 枚、最初の 1 枚は Maleficent – Biding Her Time）[official: r1]。",
   notes=["解決: Set15 の悪役は公式に Hades（r5 の推定を r1 が公式本文で確認）。"], related=["location:inkdark"])
IDX["set:15-into-the-inkdark"]["conflicts"]=[]
add("character:hades","r1-official-story",R1C,[W+"product/into-the-inkdark/"],summary="Set15: ロルカナの地下深くで「燃えるような野心」を抱く（公式）[official: r1]。",notes=["解決: Set15 の策略家は Hades（公式）。"])
IDX["character:hades"]["extra"]["motivation"]={"summary":"燃えるような野心でロルカナで最も急成長する脅威になること（Set15）","source":W+"product/into-the-inkdark/","confidence":"official"}
new("location:inkdark","The Inkdark","","official","set:15-into-the-inkdark","r1-official-story",R1C,[W+"product/into-the-inkdark/",W+"d23/"],
    "ロルカナの地下深く（\"In the depths of the Inkdark\"、\"the depths beneath the realm of Lorcana\"）。D23: \"you'll delve into the depths below the Inklands\"。Hades が計画を練る。巨大グリマーの谷と洞窟状の鉱山 [official: r1/r3]。", ["set:15-into-the-inkdark","character:hades","location:inklands"],["r1/r3: 公式 WP 本文。"])
IDX["location:inkdark"]["conflicts"]=["Inkwell Caverns（Set10）と同じ地下世界か別の場所か未確認"]
add("location:inkdark","r3-media",R3V)
r1("set:16-cosmic-quest", R1C, [W+"product/cosmic-quest/"], summary="公式（Set16、2027 春/Q2）: 異星人や星間旅行者向けのダイナー、海の生き物が栄える天の礁、にぎやかなステーションを拠点に、神秘的な彼方へ story stars を救いに行く。登場: Ariel と Flounder、Stitch と異星の実験体、初登場の WALL-E と EVE。2027 年末には \"a certain magical mayhem\" が放たれる（セット名未発表）[official: r1]。",
   notes=["解決: Cosmic Quest は Set16（r1）。"], related=["location:cosmos"])
IDX["set:16-cosmic-quest"]["extra"]["release"]={"en":"2027 春 / Q2（予定）"}
new("location:cosmos","The Cosmos","","official","set:16-cosmic-quest","r3-media",R3V,[W+"d23/"],
    "D23: \"soar among the story stars in the Cosmos\"。Set16 Cosmic Quest の舞台（ダイナー、天の礁、ステーション）[official: r1/r3]。", ["set:16-cosmic-quest","concept:story-star"],["r1/r3: 公式 WP 本文。"])
add("concept:story-star","r1-official-story",R1C,[W+"product/cosmic-quest/"],summary="Set16 Cosmic Quest: \"rocket into the mystical, far-off reaches to rescue story stars\" [official: r1]。Great Hunny Rescue の Story Star Cage と関連する可能性 [community: r3]。",related=["location:cosmos","set:16-cosmic-quest"])
new("media:lorcana-notebook","Disney Lorcana Notebook","","official","","r3-media",R3V,[W+"product/books/"],
    "公式 books ページ掲載の 4 点の一つ（2026-02-01、Collector's Guide 1–4 / 5–8 と同時）。物語性は未確認 [official: r3]。", ["media:collectors-guide-sets-1-4"],["r3: 公式製品ページ。"])
cg = IDX["media:collectors-guide-sets-5-8"]; cg["conflicts"]=[]
add("media:collectors-guide-sets-5-8","r3-media",R3V,[W+"product/books/"],notes=["解決: 発売日は 2026-02-01（公式 books ページ）。"],tl="- 2026-02-01 発売 [official]")
add("media:collectors-guide-sets-1-4","r3-media",R3V,[W+"product/books/"],summary="公式: \"Most pages feature stunning artwork alongside exciting short stories.\" 短編タイトルの記載なし [official: r3]。公式は「初めてセット間の物語のつながりを掘り下げる」本と紹介 [r1]。")
add("media:collectors-guide-sets-9-13","r3-media",R3V,summary="現存の公式ページに記載なし（2026-04 の books-announcement は移行で欠落）[r3]。")
for sid in [x for x in IDX if x.startswith("media:short-story-")]:
    add(sid,"r3-media",R3V,notes=["公式 books ページに短編タイトルの記載なし → secondary（wiki のみ）のまま。"])
add("media:visual-guide","r3-media",R3V,[W+"news/2026/08/d23-announcements/"],conf="official",summary="公式: \"Coming in 2027, this guide is a deep dive into the visual storytelling of the game.\" [official: r3]",notes=["解決: 2027 刊行（公式）。"])
add("media:digital-game","r3-media",R3V,[W+"digital/"],summary="公式 dev-blog: 物語・キャンペーンへの言及はなし。柱は全カード収録、クロスプレイ、ランク戦、練習マッチ（Kyle Brink, Executive Producer）[official: r3]。")
add("media:quest-of-wonders","r3-media",R3V,summary="公式ページには著者名・プロモ名・\"Rayyan\" の記載なし（\"an enigmatic Illumineer from the past\" のみ）。\"For those not attending, this book will be available in September.\"（/en/d23/）[official: r3]。")

# ---------- r5 Q08–Q11 ----------
for sid in ("set:02-rise-of-the-floodborn","set:03-into-the-inklands","set:04-ursulas-return","set:07-archazias-island","set:08-reign-of-jafar","set:10-whispers-in-the-well","set:11-winterspell","set:13-attack-of-the-vine"):
    IDX[sid]["extra"]["coverage"]["official_story"]="done"
    add(sid,"r5-questions",R5Q("q08-official-story-backbone.md"))
for sid in ("set:01-the-first-chapter","set:05-shimmering-skies","set:06-azurite-sea","set:12-wilds-unknown","set:14-hyperia-city"):
    IDX[sid]["extra"]["coverage"]["official_story"]="partial"; add(sid,"r5-questions",R5Q("q08-official-story-backbone.md"))
m = IDX["character:martin"]
add("character:martin","r5-questions",R5Q("q10-martin-shanzay-venturo-roles.md"),
    summary="**役割（r5, 公式カード）**: 音楽家（rhythm guitar）。洪水を起こした張本人として歌で語られる（Set5 \"Martin and the Flood\"）。Set12 では Vine に対して先頭に立ち皆を大イルミナへ連れ帰る: \"When the vine was loomin' large… Ol' Martin stood up, took charge / And now we're Illuminary bound\"（Alan-a-Dale #7）。Coil は Amber・Emerald。",
    conflicts=["洪水の起点: 公式記事は \"one of them accidentally unleashes a flood\"（Collector's Guide 1–4）/ \"mistakenly flooded\"（2026）とだけ書き、Martin の名は出さない。Martin が原因なのはカード（歌の題名）が裏付け。「lorebook を開けた」という具体的行為は削除済み章ページの検索要約のみ（公式本文で未確認）"])
IDX["character:martin"]["extra"]["motivation"]={"summary":"好奇心（洪水を起こした Illumineer）→ Set12 で皆を大イルミナへ連れ帰るリーダー","source":W+"product/books/ ; Set5 #20 / Set12 #7 Alan-a-Dale","confidence":"official（Martin＝洪水の当人はカードの歌の題名から）"}
add("character:shanzay","r5-questions",R5Q("q10-martin-shanzay-venturo-roles.md"),summary="**役割（r5）**: 魔法・神秘と調査・記録の担当。Coil は Amethyst・Steel。Enigmatic Inkcaster を発見、Set11 \"Well, that backfired. Anyone know how to thaw an Illuminary?\"、Set13 で Vineling を見抜く。Quest of Wonders の余白注 [official]。",related=["event:endless-winter"])
add("character:venturo","r5-questions",R5Q("q10-martin-shanzay-venturo-roles.md"),[W+"news/2025/10/2025-10-prizes-and-promos/"],summary="**役割（r5）**: 発明家・技術屋（Aurelian Gyrosensor、Scarab の再調整、pixie dust の実験、Set13 Broken Pod）。Coil は Ruby・Sapphire（Palace Heist #179 \"the coil on Venturo's leg\"）。公式商品の絵柄（Whispers in the Well storage box）にもなる正式な Illumineer [official]。")
add("concept:coil","r5-questions",R5Q("q10-martin-shanzay-venturo-roles.md"),summary="割り当て: Martin = Amber・Emerald、Shanzay = Amethyst・Steel、Venturo = Ruby・Sapphire [official: r5 カード]。")
for c in ("character:cordelia","character:amazu","character:hana"):
    add(c,"r5-questions",R5Q("q10-martin-shanzay-venturo-roles.md"),summary="公式カードで \"an Illumineer\" と署名される [official: r5]。Shanzay・Martin・Venturo と同じ世代か別の時期に呼ばれたかは未確認。")
add("concept:inkcaster","r5-questions",R5Q("q06-inkcaster-meaning.md"),summary="持ち主の趣味に合わせた形は公式カードで確認（Set14 #143 Abigail & Amelia \"each one matches its Illumineer's interests\"）→ secondary から official に格上げ [r5]。")
# Q09 Pegasus / Peter Pan
add("character:pegasus","r5-questions",R5Q("q09-pegasus-promo-name.md"),summary="Set12 #106 Pegasus – Searching High and Low（Dreamborn）: \"Lorcana had changed. It felt bigger somehow. But no matter how big it got, he was determined to find his friend.\" [official: r5]",
    notes=["解決: Pegasus = Searching High and Low（Set12 #106）、Peter Pan = Searching Far and Wide（Set12 #81）。wiki は版名を入れ替えていた。"],related=["set:12-wilds-unknown"])
add("character:peter-pan","r5-questions",R5Q("q09-pegasus-promo-name.md"),summary="Set12 #81 Peter Pan – Searching Far and Wide（Dreamborn）: \"I've already checked the whole jungle. He's got to be around here somewhere!\"。Quest of Wonders の「失踪した師を探す」筋と対応する探索のフレーバー [official: r5]。",related=["set:12-wilds-unknown"])
pp = IDX["character:peter-pan"]; pp["summary"]=pp["summary"].replace("カード「Peter Pan - Searching High and Low」[secondary]。","")
add("character:rayyan","r5-questions",R5Q("q09-pegasus-promo-name.md"),notes=["解決: Rayyan が生んだとされる 2 枚は Peter Pan – Searching Far and Wide と Pegasus – Searching High and Low（wiki の版名入れ替えを訂正）。Rayyan の名は公式ページに無い（secondary）。"])
r = IDX["character:rayyan"]; r["summary"]=r["summary"].replace("「Peter Pan - Searching High and Low」「Pegasus - Searching Far and Wide」を生み出した Illumineer と紹介される [secondary: wiki]","Peter Pan と Pegasus のカードを生み出した Illumineer と紹介される（wiki は版名を入れ替えて記載）[secondary]")

# ---------- r4 missing-ja-fill ----------
JA = {"character:basil":"バジル","character:judy-hopps":"ジュディ・ホップス","character:belle":"ベル","character:minnie-mouse":"ミニーマウス","character:mirabel-madrigal":"ミラベル・マドリガル",
 "character:merlin":"マーリン","character:mr-smee":"ミスター・スミー","character:elsa":"エルサ","character:hades":"ハデス","character:maleficent":"マレフィセント","character:mickey-mouse":"ミッキーマウス",
 "character:pegasus":"ペガサス","character:queen-of-hearts":"ハートの女王","character:yen-sid":"イェン・シッド","character:shere-khan":"シア・カーン",
 "location:hall-of-lorcana":"ロルカナの殿堂","location:edge-of-lorcana":"ロルカナの果て","concept:lorebook":"ロアの書","concept:sorcerers-spellbook":"魔法使いの呪文書",
 "concept:entangled-glimmer":"カラミティ","concept:mixed-ink":"混ざり合ったインク","concept:prophecy":"予言","concept:triton-trident":"トライデント","concept:hexwell-crown":"ヘックスウェルの王冠",
 "concept:hexwell":"ヘックスウェル","concept:vineling":"ヴァインリング","concept:ink-drops":"インク・ドロップ","concept:illusion-glimmer":"イリュージョン（クラス名）","event:missing-mermaid":"行方不明の人魚"}
JA2 = {"location:beasts-castle":"野獣の城","location:ring-of-stones":"ストーンサークル","location:khan-industries":"カーン産業 - グリーンウェイの名所","location:khan-stadium":"カーンスタジアム",
 "location:merlins-shop-and-smithy":"マーリンの工房店 – 魔法マーケット","location:archazias-island":"アーケイジアの島（地名形は推定）","concept:vine-replica":"ヴァインズの創造物","faction:the-vine":"ヴァインズ",
 "concept:inkcaster":"インクキャスター"}
GJ = "https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/ja/full.json"
for k,v in JA.items(): add(k,"r4-community-ja",R4F,[GJ],ja=v)
for k,v in JA2.items(): add(k,"r4-community-ja",R4F,ja=v)
add("concept:entangled-glimmer","r4-community-ja",R4F,summary="公式和訳は「カラミティ」（「カラミティになっちまったグリマー」4-148、《ムーラン - カラミティの仇》4-115）[official: r4 ja カタログ]。総合ルールのクラス Entangled は日本語版に無い。")
add("location:great-illuminary","r4-community-ja",R4F,[GJ],notes=["解決: 公式和名は「大イルミナ」（ja カタログ 1-12, 1-47 ほか）。Illuminary 単独は「イルミナ」。「グレート・イルミナリー」は非公式サイトの表記。"],summary="ja カタログ: story-forge = 物語の鍛冶場（1-47）[official: r4]。")
gi = IDX["location:great-illuminary"]; gi["conflicts"]=[c for c in gi["conflicts"] if not c.startswith("日本語表記")]
add("character:venturo","r4-community-ja",R4F,[GJ],notes=["解決: 公式和名は「ヴェンチュロ」（ja カタログ 3-163）。「ヴェンチューロ」は非公式。"])
vv = IDX["character:venturo"]; vv["conflicts"]=[c for c in vv["conflicts"] if not c.startswith("日本語表記")]
add("event:the-flood","r4-community-ja",R4F,[GJ],ja="フラッド（文脈により大水・洪水。ボゴ署長は「インクの大量漏洩」）")
add("faction:the-vine","r4-community-ja",R4F,["https://www.merdisney.jp/product/4749","https://lorcana-atari.jp/expansion/attack-of-the-vine/card/072"],summary="和名: セット名「ヴァインズ・アタック!」、《ヴァインズの源泉》= Source of the Vine（13-72）。Set11 の 11-68 Frozen Vine は「凍りついた**つる**」[r4]。",
    conflicts=["和訳のゆれ: vine = 「つる」（11-68 凍りついたつる）/「ヴァインズ」（Set13 以降）"])
add("location:inkwell-caverns","r4-community-ja",R4F,["https://www.merdisney.jp/product/4204"],summary="和名: 固有名の直訳形は未確認。Illuminary Tunnels – Linked Caverns（10-202）は「イルミナのトンネル【繋がり合った洞窟網】」[secondary: r4]。")
add("location:great-illuminary","r4-community-ja",R4F,["https://www.merdisney.jp/product/4808"],summary="The Great Illuminary – Abandoned Laboratory（10-68）=「大イルミナ【放棄された研究室】」[secondary: r4 ショップ表記]。")
add("concept:inkcaster","r4-community-ja",R4F,["https://www.merdisney.jp/product/6167"],summary="和名: 隠されしインクキャスター（4-98, official）、謎めいたインクキャスター（10-100, secondary）[r4]。")
for sid,ja in (("set:10-whispers-in-the-well","キュレーターズ・ライブラリー WHISPERS IN THE WELL（英題のまま）"),("set:11-winterspell","キュレーターズ・ライブラリー Winterspell（英題のまま）")):
    add(sid,"r4-community-ja",R4F,["https://card-value.jp/lorcana/cards/pack/ja10/"],ja=ja,summary="日本語版ではキュレーターズ・ライブラリー枠で英題のまま収録（Set10 は JA10 型番で 102 枚）[secondary: r4]。")
    IDX[sid]["extra"]["coverage"]["ja_names"]="partial"
add("character:hana","r4-community-ja",R4F,notes=["和名未確認: Hana / Hana's Herborium 関連カードはキュレーターズ・ライブラリー未収録と推定（日本語版に存在しない見込み）[r4]。"])
add("media:hanas-herborium","r4-community-ja",R4F,notes=["和名なし（日本語版未収録と推定）[r4]。"])
