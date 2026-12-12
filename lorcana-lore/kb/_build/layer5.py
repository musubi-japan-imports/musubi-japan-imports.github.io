# layer5: r5-questions（07ccfd4, Q01–Q07）＋ r4 3ff5ad5（Round2 和名・総合ルール）
R5 = "raw/r5-questions"; Q = lambda n: R5 + "/" + n
W = "https://disneylorcana.com/en/"
NOTE5 = "r5-questions は公式サイト WP REST API の全文（234 件）を grep して検証（official 本文確認済み）。"
def ok(id, *a, **k):
    k.setdefault("notes", [NOTE5]); return add(id, "r5-questions", *a, **k)

# Q01 Archazia
a = IDX["character:archazia"]
a["conflicts"] = []
ok("character:archazia", Q("q01-archazia-identity.md"), [W+"news/2025/02/2025-2-10_archazias-island-narrative/", W+"news/2025/02/2025-2-10_dual-ink/"],
   summary="**正体（r5 で決着, official）**: \"Meet Archazia, an ancient Illumineer with wisdom from a forgotten age.\"／\"a figure cloaked in elegant owl regalia … her eyes, hidden behind a mask\"（2025-02-06）。\"one of the original Illumineers and owner of the mysterious inkcaster\"（Dual-Ink 記事 2025-02-10）。失われた技法 dual-inkcasting を教える。城は \"a mysterious owl-shaped castle\"。Art Set Lead: \"Archazia is a Sapphire-Emerald Illumineer\"。カードの \"giant owl\"（Toulouse）は子猫の視点の描写で、島の人々は称号として「the Owl」と呼ぶ。",
   notes=[NOTE5, "解決: 「巨大なフクロウ」と「第一世代 Illumineer」は両立（フクロウは装束と象徴）。r2 の索引ラベル「巨大フクロウの創造者」は誤り。", "残る謎: 翼が本物か装束か。失踪した師（Quest of Wonders）としての失踪時期。"],
   related=["concept:dual-inkcasting","concept:inkcaster"])
IDX["character:archazia"]["extra"]["motivation"] = {"summary":"挑戦を越えた者に失われた技法 dual-inkcasting を教える（Illumineers の師としての役割）","source":W+"news/2025/02/2025-2-10_dual-ink/","confidence":"official"}
e = get("concept:dual-inkcasting","Dual-inkcasting","デュアルインク（カード種別の和名）","official","","set:07-archazias-island")
ok("concept:dual-inkcasting", Q("q01-archazia-identity.md"), [W+"news/2025/02/2025-2-10_dual-ink/", W+"news/2025/02/2025-2-10_archazias-island-narrative/"],
   summary="Archazia が教える \"a long-forgotten method\"。それまで単色のグリマーしか inkcast できなかった Illumineers が、二色の inkcasting を学ぶ（\"Until now, you've only been able to inkcast single ink glimmers… you'll learn the art of dual inkcasting\"）[official: r5]。日本語版のカード種別「デュアルインク」（第7弾）[r4]。",
   related=["character:archazia","concept:inkcaster","concept:ink-colors"])
e["summary"]=e["summary"].lstrip("\n- ")
ok("location:archazias-island", Q("q01-archazia-identity.md"), [W+"news/2025/02/2025-2-10_dual-ink/"], summary="島には \"a mysterious owl-shaped castle\" がある [official: r5]。Set8 では Jafar が「Archazia の宮殿の奥」で王冠を鍛え直す [official]。")

# Q02 Curator
ok("character:the-curator", Q("q02-curator-original-illumineers.md"), [W+"news/2025/02/2025-2-10_dual-ink/"],
   summary="r5 の検証: 公式記事 234 件とカード全件で Curator の名は Set10 の The Sultan のフレーバー 1 件のみ。正体・失踪理由は公式未公開。\"the original Illumineers\" は公式用語で、その一人 Archazia は生存している → 「最初の Illumineers が全員消えた」わけではない。Set10 の大イルミナには「放棄された研究室」と持ち主不明の Enigmatic Inkcaster（\"Whoever's room this was, I think we just found their inkcaster.\" —Shanzay）がある [official]。Yen Sid＝Curator 説（Lorcana Player）は推測 [community]。",
   conflicts=["「Curator と最初の Illumineers が消えた」（wiki）は、最初の Illumineer の一人 Archazia の生存（公式）と部分的に矛盾。失踪は「大イルミナから去った」の意味と読むのが妥当（r5 の判断）"])
ok("concept:illumineer", Q("q02-curator-original-illumineers.md"), [W+"news/2025/02/2025-2-10_dual-ink/"], summary="\"the original Illumineers\"（最初の Illumineers）は公式用語。Archazia はその一人 [official: r5]。")

# Q03 Vine
v = IDX["faction:the-vine"]
v["conflicts"] = []
ok("faction:the-vine", Q("q03-vine-first-appearance.md"), [W+"news/2026/01/2026-01-winterspell-press-release/", W+"product/winterspell/", W+"news/2026/02/winterspell-whats-in-a-set/", W+"news/2025/10/2025-10-ducktales/"],
   summary="**初出は Set11 Winterspell（r5 で決着）**: \"Having discovered a mysterious plant growing out of the Inklands, an Elsa glimmer attempts to prevent this vine's growth by freezing it.\"（2026-01-20）。2026-01-20 より前の公式記事・製品ページ・Set10 カードに \"vine\" は 0 件。Set10 は伏線（Case File #3 の地下の森、Hana's Herborium、The Bitterwood）。\"While we trekked back to the Great Illuminary during the events of Wilds Unknown, the vine sucked up all the magical mixed ink\"（Flood Ink Evolved, 2026-06-23）[official]。",
   notes=[NOTE5, "解決: 初出は Set11（r4 の「Set10 で露見」は Set10 の伏線を初出と読み違えたもの）。"])
ok("location:the-bitterwood", Q("q03-vine-first-appearance.md"), [W+"news/2025/10/2025-10-ducktales/"], summary="Set10 Case File #3: \"Ruins of strange buildings rose up… the Illumineers could just make out an underground forest.\" Vine の伏線。Winterspell で Inklands に生えた植物と同じかは未確認 [official: r5]。")
ok("character:hana", Q("q03-vine-first-appearance.md"), summary="Set13 #72 Source of the Vine: \"Soon it'll drain every drop of ink in Lorcana . . .\" —Hana。Set13 #171 Hana's Inkcaster。Set10 時点で Vine と関わっていたかは未確認（Herborium の唯一の蔵書は誰が借りたのか）[official: r5]。")

# Q04 Fabled
ok("set:09-fabled", Q("q04-set9-fabled-story.md"), [W+"news/2025/09/2025-6-qa-enchanted-iconic/", W+"product/fabled/", W+"news/2025/10/2025-10_whispers-in-the-well-press-release/"],
   summary="**物語上は休止・再出発のセット（r5, official）**: \"Fabled is a return to the Great Illuminary and the classic look of Disney Lorcana\"（Enchanted Q&A）。再録中心の入門セットで、Jafar 編（Set5–8）を締め、Set10 からの新アークへのつなぎ（\"Whispers in the Well … sets up the next arc of storytelling\"）。新規フレーバーは王女たちの祝宴（Aurora）、Beast の舞踏会、Powerline のコンサートのみで Lorcana 固有名詞は 0 件。")
IDX["set:09-fabled"]["extra"]["coverage"]["official_story"]="done"

# Q05 Quest of Wonders
ok("media:quest-of-wonders", Q("q05-quest-of-wonders.md"), [W+"product/books/", W+"d23/", W+"news/2026/12/recap-2026-disney-lorcana-tcg-world-championship/", "https://www.miniaturemarket.com/Lorcana-TCG-Illumineer-s-Lorebook-Quest-of-Wonders-Preorder/RVN13000002"],
   summary="公式製品ページ: \"A first-of-its-kind in-world book that follows the journey of an enigmatic Illumineer from the past. Written in diary form with notes from Illumineer Shanzay, it explores the realm's deeper lore and mysteries.\" [official: r5]。公式 2026 Worlds のデッキリストに \"Pegasus – Searching High and Low\"。",
   conflicts=["発売日: 2026-09-01 / 米国版 09-03 とする表記あり","裏切りの当事者は未公開（Curator / 最初の Illumineers / Rayyan 自身?）"])
# Q06 Inkcaster
ok("concept:inkcaster", Q("q06-inkcaster-meaning.md"), [W+"news/2025/10/2025-10-ducktales/", W+"news/2026/09/get-ready-for-some-city-living/"],
   summary="**Illumineer の個人の道具（r5, official）**。動詞 inkcast / inkcasting = グリマーを呼び出すこと（\"Inkcasting glimmers of Webby Vanderquack…\"）。持ち主の名がつく inkcaster（Amazu's: \"It always points the way to new adventures.\"、Hana's）と持ち主不明の古い inkcaster（Hidden: \"It looks like it's been here forever.\"、Enigmatic）。Archazia は \"owner of the mysterious inkcaster\"。Set14: \"ink drops now allows Illumineers to supercharge their inkcasting abilities\"。[secondary] 持ち主の創作の仕方で形が変わる（作家ならペン、音楽家ならギター）。",
   conflicts=["Hidden Inkcaster（Set4）と Enigmatic Inkcaster（Set10）の持ち主は不明（最初の Illumineers / Curator の遺品?）"])

# Q07 英語版発売日
RD = {"01-the-first-chapter":("2023-08（日付は公式 WP に無い）","2023-09-01"),"02-rise-of-the-floodborn":("2023-11-17","2023-12-01"),"03-into-the-inklands":("2024-02-23","2024-03-08"),
 "04-ursulas-return":("2024-05-17","2024-05-31"),"05-shimmering-skies":("2024-08-09","2024-08-23"),"06-azurite-sea":("2024-11-15","2024-11-27"),"07-archazias-island":("2025-03-07","2025-03-21"),
 "08-reign-of-jafar":("2025-05-30","2025-06-06"),"09-fabled":("2025-08-29","2025-09-05"),"10-whispers-in-the-well":("2025-11-07","2025-11-14"),"11-winterspell":("2026-02-13","2026-02-20"),
 "12-wilds-unknown":("2026-05-08","2026-05-15"),"13-attack-of-the-vine":("2026-07-17","2026-07-24"),"14-hyperia-city":("2026-10-16","2026-10-23")}
for s,(pre,wide) in RD.items():
    e = IDX["set:"+s]; r = e["extra"].get("release")
    if not isinstance(r, dict): r = {}; e["extra"]["release"] = r
    r["en"] = f"先行 {pre} / 一般 {wide}"
    ok("set:"+s, Q("q07-en-release-dates.md"), [W+"product-archive/"])
add("set:06-azurite-sea","r5-questions",Q("q07-en-release-dates.md"),conflicts=["英語版一般発売日: 告知記事 2024-11-27 / product-archive 11-25"])
add("set:08-reign-of-jafar","r5-questions",Q("q07-en-release-dates.md"),conflicts=["英語版一般発売日: 告知記事 2025-06-06 / product-archive 06-05"])
add("set:01-the-first-chapter","r5-questions",Q("q07-en-release-dates.md"),conflicts=["英語版の先行日（一般に 2023-08-18 とされる）は公式 WP 本文に無い"])
add("set:12-wilds-unknown","r5-questions",Q("q07-en-release-dates.md"),conflicts=["日本語版は「英語版と同時」2026-05-08 とされるが、英語版の 05-08 は先行（プレリリース）日で一般は 05-15"])
add("media:iq-deep-trouble","r5-questions",Q("q07-en-release-dates.md"),[W+"product-archive/"],tl="- 2024-05-31（公式 product-archive）")
add("media:iq-great-hunny-rescue","r5-questions",Q("q07-en-release-dates.md"),[W+"product/great-hunny-rescue/"],summary="公式製品ページ: Piglet が Vine にさらわれ、救出したあと \"delve further into the roots and uncover the heart of this thorny problem\" [official: r5]。")
for (id,en,summ,rel) in [
 ("set:15-into-the-inkdark","Into the Inkdark","英語版 先行 2027-02-05 / 一般 2027-02-12（予定）。\"In the depths of the Inkdark, one meticulous plotter is devising a most ambitious plan. With his corrupt cohort fanning the flames of ambition, this villainous hothead…\" D23 ページ: \"delve into the depths below the Inklands\" [official: r5]。主役の悪役は Hades と推定（\"Meticulous Plotter\" は Set4 Hades の副題、\"hothead\"）[community]。Gen Con では Collector Boosters「Into the Inkdark」（2027 Q1）とも報道 [secondary: r3]。",["character:hades","location:inklands","event:d23-2026-lorcana-panel"]),
 ("set:cosmic-quest","Cosmic Quest","2027 Q2 予定。\"Lorcana's age of cosmic exploration… rocket into the mystical, far-off reaches to rescue story stars.\" D23: \"soar among the story stars in the Cosmos\" [official: r5]。宇宙テーマ（D23 2026 発表）[r3]。",["concept:story-star","event:d23-2026-lorcana-panel"]),
]:
    e = get(id, en, "", "official", "", id)
    ok(id, Q("q07-en-release-dates.md"), [W+"product/into-the-inkdark/" if "inkdark" in id else W+"product/cosmic-quest/", W+"d23/"], summary=summ, related=rel)
    e["summary"]=e["summary"].lstrip("\n- ")
    e["extra"]["coverage"]={"official_story":"partial","flavor_text":"none","media":"none","ja_names":"none","motivations":"none"}
IDX["set:15-into-the-inkdark"]["extra"]["release"]={"en":"先行 2027-02-05 / 一般 2027-02-12（予定）"}
IDX["set:15-into-the-inkdark"]["conflicts"]=["主役の悪役が Hades かは推定","Collector Boosters（r3 の Gen Con 報道）か通常セットか — 公式製品ページは Set15 として扱う"]
IDX["set:cosmic-quest"]["conflicts"]=["セット番号未確定（Set16 か別製品か）"]
add("character:hades","r5-questions",Q("q07-en-release-dates.md"),summary="Set15 Into the Inkdark の \"meticulous plotter\" / \"villainous hothead\" が Hades と推定 [community: r5]。",related=["set:15-into-the-inkdark"])
for sid in ("set:03-into-the-inklands","set:07-archazias-island","set:08-reign-of-jafar","set:10-whispers-in-the-well","set:11-winterspell","set:13-attack-of-the-vine"):
    if IDX[sid]["extra"]["coverage"]["official_story"]=="none": IDX[sid]["extra"]["coverage"]["official_story"]="partial"

# ---- r4 3ff5ad5 ----
R4R2 = R4 + "/20261212-round2-ja-data.md"
add("concept:chromicon","r4-community-ja",R4R2,["https://myca.dmm.com/disney-lorcana/items/single-card/470007165","https://www.torecabirth.jp/product/9683"],ja="クロミコン（例: アメジストのクロミコン）",
    summary="カード和名: 「アメジストのクロミコン」(066/204 JA-5)。他 5 色も「<色>のクロミコン」形式と推定 [secondary: ショップ単品ページ, via search summary]。")
add("concept:coil","r4-community-ja",R4R2,["https://myca.dmm.com/disney-lorcana/items/single-card/470011605","https://myca.dmm.com/disney-lorcana/items/single-card/470012030","https://myca.dmm.com/disney-lorcana/items/single-card/470012395","https://myca.dmm.com/disney-lorcana/items/single-card/470013225","https://disneylorcana.jp/cardlist/archazias-island/7112/","https://disneylorcana.jp/cardlist/archazias-island/7142/"],ja="コイル（アンバー・コイル 等）",
    summary="カード和名: アンバー・コイル / アメジスト・コイル / エメラルド・コイル / ルビー・コイル / サファイア・コイル / スティール・コイル [secondary: ショップ単品ページ・disneylorcana.jp, via search summary]。Chromicon は「アメジスト**の**クロミコン」、Coil は「アメジスト**・**コイル」と作り方が異なる。")
add("character:amazu","r4-community-ja",R4R2,["https://dorasuta.jp/disneylorcana/product?pid=686197","https://www.c-labo-online.jp/product/382412"],ja="アマズ",
    summary="カード和名「アマズのインクキャスター」(134/204 JA-12) [secondary: ショップ単品ページ]。",conflicts=["アマズのインクキャスターの番号: 134/204 / 134/224（ショップ表記の食い違い）"])
add("concept:whisper","r4-community-ja",R4R2,["https://disneylorcana.jp/cardlist/set/whispers-in-the-well/"],ja="ささやき（disneylorcana.jp 表記、公式未確認）",
    summary="クラス名「ささやき」は非公式ファンサイト disneylorcana.jp の表記。日本語総合ルール 2.3.0 のクラス一覧には Whisper が無い（日本語版は Set10 を通常発売していない）[r4]。",conflicts=["和名「ささやき」が公式（キュレーターズ・ライブラリー収録時の訳）か非公式サイト独自訳か未確認"])
add("concept:inkrunner","r4-community-ja",R4R2,["https://disneylorcana.jp/cardlist/whispers-in-the-well/11319/"],ja="インクランナー")
add("concept:hexwell-crown","r4-community-ja",R4R2,summary="和名は検索で取れず（r4 Round2）。")
add("media:ja-edition","r4-community-ja",R4R2,["https://github.com/hexastix/disney-lorcana-tcg-resources/blob/281c03ab67b8e91f8fc5d6242c6283ec71cecba3/text/comprehensive-rules-jp.txt"],
    summary="disneylorcana.com に ja ロケールは無い（en-US/en-GB/en/de/fr/it/zh-CN）。公式の日本語 story 訳はタカラトミーの /story/ のみ。日本語の機械可読カードデータは Set1–4 のみ公開。disneylorcana.jp は「当サイトは非公式ファンサイトです」と明記 → secondary/community 扱い [r4]。")
