# layer4: r3 9e51d4f/3933ae9（矛盾決着・Hunny Rescue 本文）＋ r1 初回（公式サイト構造・Set1–4）
R3RC = "raw/r3-media/20261212-round2-conflict-resolution.md"; R3HR = "raw/r3-media/20261212-great-hunny-rescue-card-text.md"
R1 = "raw/r1-official-story"; R1M = R1 + "/20261212-official-source-map.md"; R1S = R1 + "/20261212-sets-01-04.md"
W = "https://disneylorcana.com/en/"
for a,b in {"concept:vine-made-glimmer":"concept:vine-replica","character:the-vine-maw":"location:heart-of-the-vine","concept:ink-flood":"event:the-flood",
            "concept:story-stars":"concept:story-star","item:king-tritons-trident":"concept:triton-trident","item:hexwell-crown":"concept:hexwell-crown",
            "concept:entangled-glimmers":"concept:entangled-glimmer"}.items(): ALIAS[a]=b

# ---- r3 決着 ----
q = IDX["media:quest-of-wonders"]
q["conflicts"] = [c for c in q["conflicts"] if not c.startswith("プロモカード名") and not c.startswith("形式")]
add("media:quest-of-wonders","r3-media",R3RC,summary="付属プロモは \"Pegasus - Searching High and Low\"（Disney Lorcana Promo Cards #15）で決着。フレーバー（Rayyan）: \"This Pegasus can carry almost anything on his back—even a terrified archivist.\"（「怯えた記録係」が物語中の人物を示唆 [community]）。形式は版元説明（日記・手書きメモ・挿絵などの ephemera）を採用 [r3, via search summary]。",
    notes=["解決: プロモ名は \"Searching High and Low\"（wiki の \"Searching Far and Wide\" は誤り）。形式は作中書物形式の物語本（graphic novel / art book は二次の言い換え）。"])
for cid in ("character:pegasus","character:rayyan"):
    e=IDX[cid]; e["conflicts"]=[c for c in e["conflicts"] if "Searching" not in c]
    add(cid,"r3-media",R3RC,notes=["解決: Quest of Wonders のプロモは \"Pegasus - Searching High and Low\"（Promo #15）。"])
add("character:rayyan","r3-media",R3RC,summary="Pegasus プロモのフレーバーで話者として登場: \"This Pegasus can carry almost anything on his back—even a terrified archivist.\" [r3, via search summary]。")
cg = IDX["media:collectors-guide-sets-9-13"]
cg["conflicts"] = ["発売日: 公式告知 2026-11-01 / wiki は 2027-02-01 に延期と記載"]
add("media:collectors-guide-sets-9-13","r3-media",R3RC,notes=["解決: 収録は Fabled / Whispers in the Well / Winterspell / Wilds Unknown / Attack of the Vine! ＋ Illumineer's Quest（「Wilds Kingdom」は誤記）。"])
h = IDX["media:iq-great-hunny-rescue"]
h["conflicts"] = [c for c in h["conflicts"] if not c.startswith("発売日")]
add("media:iq-great-hunny-rescue","r3-media",R3HR,["https://github.com/bertcafecito/disney-lorcana-datahub/tree/main/data/raw/lorcast/2026-12-01/sets"],
    notes=["解決: 発売日は 2026-10-02（Lorcast released_at、r2/r3 一致）。10-03 は Gen Con 先行後の表記揺れ、10-13/10-23 は小売誤記と判断。"],
    summary="Made by the Vine の複製: Yzma, Kronk, Flynn Rider, Isabela Madrigal, Sulley, Pete, Cruella De Vil, Rapunzel, Ming Lee, 4*Town。Ursula の entangle、Jafar の illusion に続く「ボスごとの glimmer 支配」の第 3 形態 [r3 の整理]。Roo の \"Mama\" は Kanga 同行の示唆 [community]。")
add("concept:hunnymancy","r3-media",R3HR,summary="Q3 のクラス対応 [official via dataset: r3]: Pooh=Hunny Archmage, Tigger=Hunny Barbarian, Rabbit=Hunny Paladin, Roo=Hunny Rogue, Owl=Hunny Ranger, Eeyore=Hunny Scholar。")
add("concept:vine-replica","r3-media",R3HR,related=["concept:entangled-glimmer","concept:illusion-glimmer"])
add("set:14-hyperia-city","r3-media",R3RC,summary="英語版発売 2026-10-23、プレリリース 10-16。製品: booster、Illumineer's Trove（$49.99）、2-Player Starter Set（$29.99）、Prerelease Box、Beast Gift Box（11-13）。Hyperia City 専用の lorebook / Collector's Guide / Illumineer's Quest は見つからない [secondary, via search summary]。")
IDX["set:14-hyperia-city"]["extra"].setdefault("release",{})
if isinstance(IDX["set:14-hyperia-city"]["extra"]["release"],dict): IDX["set:14-hyperia-city"]["extra"]["release"]["en"]="2026-10-23"

# ---- r1 ----
REL = {"set:02-rise-of-the-floodborn":"2023-11-17（ホビー店）/ 2023-12-01（一般）","set:03-into-the-inklands":"2024-02-23（ホビー店）/ 2024-03-08（一般）","set:04-ursulas-return":"2024-05-17（ホビー店）/ 2024-05-31（一般）","set:01-the-first-chapter":"2023-08〜09"}
for sid,d in REL.items():
    e=IDX[sid]; e["extra"].setdefault("release",{})
    if isinstance(e["extra"]["release"],dict): e["extra"]["release"]["en"]=d
add("media:collectors-guide-sets-1-4","r1-official-story",R1S,[W+"product/books/"],summary="公式あらすじ [official: r1, WP API で本文取得]: \"After arriving in Lorcana, the Illumineers learn how to summon glimmers. Driven by curiosity, however, one of them accidentally unleashes a flood of magical ink. … But in the background a new threat rose in strength and tentacled might.\"")
add("concept:story-star","r1-official-story",R1S,[W+"product/books/"],summary="公式の基本設定 [official: r1]: \"Illumineers use magical ink to summon glimmers … to embark on quests to and collect and protect precious story stars.\" Illumineer の目的はストーリースターを集め守ること。")
add("concept:illumineer","r1-official-story",R1S,[W+"product/books/"],summary="Illumineer の目的: 魔法のインクでグリマーを呼び出し、貴重な story stars を集め守る [official: r1]。")
add("location:great-illuminary","r1-official-story",R1S,[W+"product/"],summary="\"At the center of this wondrous place is the Great Illuminary, where Illumineers wield magical ink to create glimmers of beloved Disney characters\" [official: r1 製品ページ]。")
add("concept:ink-colors","r1-official-story",R1S,[W+"amber/"],summary="新公式サイトにインク色ごとの固定ページ（/en/amber/ など）がある [official: r1]。")
add("event:the-flood","r1-official-story",R1S,[W+"news/2023/09/s2-announcement/",W+"product/rise-of-the-floodborn/",W+"news/2026/06/flood-ink-evolved/"],
    summary="公式本文 [official: r1, WP API]: \"A sudden explosion rocks the Great Illuminary. Inside, magical ink crashes together and a flood rushes through the hallways.\" 6 色が混ざった混合インクに storyborn / dreamborn が触れると floodborn に変わる。流出したロアには King Triton's trident。2026 年の記事: \"Soon after Illumineers Shanzay, Martin, and Venturo arrived in the realm of Lorcana, magical mixed ink mistakenly flooded through the halls of the Great Illuminary and into the Inklands below.\"\n- 削除済み章ページ \"The Roar of Rushing Ink\"（/story/roar, 2024-09-03）の検索要約: Martin が奥の通路で鍵のかかったロアブックを見つけ、インクキャスターで音を奏でて開いてしまう。爆発の後、洪水の中から Venturo を引き上げる [r1, via search summary]。",
    notes=["「爆発」と「lorebook を開けた」は矛盾ではなく同じ事件の別の面（開封 → 爆発 → 洪水）として扱う。Chief Bogo（set2）の「爆発」証言とも一致。"],
    related=["concept:storyborn","concept:dreamborn","concept:mixed-ink","concept:triton-trident"])
add("concept:floodborn","r1-official-story",R1S,[W+"news/2023/09/s2-announcement/",W+"news/2026/06/flood-ink-evolved/"],summary="storyborn / dreamborn が混合インクに触れて変わった姿。ゲーム上は Shift 能力を持つ [official: r1]。")
add("concept:storyborn","r1-official-story",R1S,[W+"news/2023/09/s2-announcement/"],summary="洪水の混合インクに触れると floodborn に変わる [official: r1]。")
add("concept:dreamborn","r1-official-story",R1S,[W+"news/2023/09/s2-announcement/"],summary="洪水の混合インクに触れると floodborn に変わる [official: r1]。")
add("concept:triton-trident","r1-official-story",R1S,[W+"news/2023/09/s2-announcement/"],summary="洪水で流出した大切なロアの一つ（\"treasured lore went with it, including King Triton's powerful trident\"）[official: r1]。Set3 の公式トレーラーで謎の影が三叉槍を奪うという報道 [secondary, 未確認]。",
    conflicts=["Set3 で三叉槍を奪った「謎の影」の正体（報道のみ）。Q1 では Ursula が所持"])
for c in ("character:shanzay","character:martin","character:venturo"):
    add(c,"r1-official-story",R1S,[W+"news/2026/06/flood-ink-evolved/"],summary="2026 年の公式記事: Shanzay・Martin・Venturo がロルカナに来て間もなく洪水が起きた [official: r1]。")
add("character:martin","r1-official-story",R1S,summary="削除済み章 \"The Roar of Rushing Ink\" の検索要約: 奥の通路で鍵のかかったロアブックを見つけ、インクキャスターで音を奏でて開いてしまう。公式あらすじは「好奇心から 1 人が誤って洪水を起こした」[official: r1]。")
IDX["character:martin"]["extra"]["motivation"]={"summary":"好奇心（\"Driven by curiosity\" — 洪水を起こした Illumineer）","source":W+"product/books/","confidence":"official（Martin と特定するのは r1 の章ページ検索要約）"}
add("character:venturo","r1-official-story",R1S,summary="Set4 エピローグ \"The Missing Piece\" の検索要約: 回収した王冠の破片を守る保護球に防犯機能とドローンを加えた [r1, via search summary]。")
add("character:shanzay","r1-official-story",R1S,summary="Set4 エピローグの検索要約: 王冠の破片の見張りに Sleepy と Kronk のグリマーを置いた [r1, via search summary]。")
add("location:hall-of-lorcana","r1-official-story",R1S,[W+"news/2023/12/s3-announcement-1/",W+"product/into-the-inklands/"],summary="散らばったロアを「悪い手に落ちる前に」戻す先（\"The scattered lore must be returned to the Hall of Lorcana… before it falls into the wrong hands.\"）[official: r1]。Set4 エピローグで王冠の破片もここへ運ばれる [via search summary]。")
add("location:inklands","r1-official-story",R1S,[W+"news/2023/12/s3-announcement-1/"],summary="大イルミナの「はるか下」（\"washed out into the Inklands far below\"）。Into the Inklands でロケーションカードが初登場し、ロア探索の旅と結びつく [official: r1]。")
add("character:ursula","r1-official-story",R1S,[W+"news/2024/03/announcement-march-20-2024/",W+"product/ursulas-return/"],
    summary="公式 [r1]: \"A powerful Ursula glimmer, unleashed from the Great Illuminary, is at last ready to put plans into motion. How far will the sea witch go to gain power over all Lorcana?\" 後の記事は「Ursula glimmer が Hexwell Crown を悪用した」と書く。",
    conflicts=["Ursula が「大イルミナから解き放たれた」経緯（洪水との関係）は公式に記述なし"])
add("concept:hexwell-crown","r1-official-story",R1S,[W+"news/2025/02/2025-2-10_archazias-island-narrative/",W+"news/2025/05/2025-5_narrative/"],
    summary="公式 [r1]: \"if the wrong hands grasp them, as the Ursula glimmer once did with the Hexwell Crown, chaos will follow.\" Set4 エピローグ \"The Missing Piece\"（削除済み、検索要約）: Ursula 敗北後、隠れ家近くの泥の中から王冠の破片を見つけ Hall of Lorcana へ持ち帰り、保護球で守った。2025-05 の公式記事は Jafar による王冠の再鍛造を扱う。",
    conflicts=["Ursula 敗北後の王冠片の行方: r1（公式エピローグの検索要約）= Illumineers が回収し Hall of Lorcana で保護 / r4（mushureport, secondary）= Archazia が片割れを持ち帰った。両方の片割れの話で両立する可能性"])
add("media:iq-deep-trouble","r1-official-story",R1S,[W+"news/2024/03/announcement-march-20-2024/"],summary="公式: \"Ursula is rising to seize power over Lorcana! Stand against her and her horde of entangled glimmers to save the realm.\" [official: r1]")
add("media:official-short-stories","r1-official-story",R1M,[W],
    summary="**公式サイトは 2026-08 頃 WordPress に移行し、旧 /story/* の章ページはすべて 404**（2026-12-12 確認）[official: r1]。判明している旧スラッグ: /story/magic \"The First Chapter: The Story Begins\"、/story/roar \"Rise Of The Floodborn: The Roar of Rushing Ink\"、/story/ursula \"Ursula's Return\"（小見出し \"When Hope Rose Transformed\" / \"How Belle Became a Powerful Mystic\"）、/story/missing-piece-an-epilogue \"The Missing Piece - An Epilogue\"（Set4）、/story/shimmering \"Shimmering Skies\"、/story/mine \"Days and Knights of Peace\"、/story/merlin \"A Vision of Discovery\"、/story/basil \"The After Party – An Epilogue\"（Set5）、/story/azurite（Set6、署名 Disney Lorcana Narrative Team）。Into the Inklands の章ページは見つからない。",
    conflicts=["/story/magic の日付: en-GB 2024-07-08 / en-US 2024-09-03","/story/shimmering は en-US と en-GB で本文が食い違うという検索要約（未確認）","2026-04〜06 の公式記事（Wilds Unknown press release, books-announcement, D23）が新サイトから欠落"])
add("set:01-the-first-chapter","r1-official-story",R1S,[W+"product/the-first-chapter/"],summary="公式: Great Illuminary で Illumineers が魔法のインクでグリマーを生み出し冒険を始める [official: r1]。")
add("set:02-rise-of-the-floodborn","r1-official-story",R1S,[W+"product/rise-of-the-floodborn/",W+"news/2023/09/s2-announcement/"],summary="英語版 2023-11-17（ホビー店）/ 12-01（一般）。大イルミナの爆発と混合インクの洪水、floodborn の誕生、Triton の三叉槍の流出 [official: r1]。")
add("set:03-into-the-inklands","r1-official-story",R1S,[W+"product/into-the-inklands/",W+"news/2023/12/s3-announcement-1/"],summary="英語版 2024-02-23（ホビー店）/ 03-08（一般）。散らばったロアを Hall of Lorcana へ戻す旅、ロケーションカード初登場 [official: r1]。")
add("set:04-ursulas-return","r1-official-story",R1S,[W+"product/ursulas-return/",W+"news/2024/03/announcement-march-20-2024/"],summary="英語版 2024-05-17（ホビー店）/ 05-31（一般）。大イルミナから解き放たれた Ursula glimmer が計画を動かす。エピローグ \"The Missing Piece\" で王冠の破片を回収 [official: r1]。")
add("character:belle","r1-official-story",R1S,summary="削除済み章 \"Ursula's Return\"（en-GB）の小見出し \"How Belle Became a Powerful Mystic\"、\"When Hope Rose Transformed\" [r1, via search index]。")
for sid in ("set:01-the-first-chapter","set:02-rise-of-the-floodborn","set:03-into-the-inklands","set:04-ursulas-return"):
    IDX[sid]["extra"]["coverage"]["official_story"]="partial"
for e in E:
    if any(r.startswith(R1) for r in e["rawrefs"]):
        e["notes"].append("r1-official-story: 製品ページ・ニュースは WP REST API で本文取得（official）。旧 /story/* 章ページは削除済みで検索要約のみ。")
