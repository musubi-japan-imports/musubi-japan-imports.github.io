# layer3: r2-card-flavor 追加 push（3d5fcdb: set14 Hyperia City / Q3 Hunny Rescue, Lorcast スナップショット）
DH = "https://github.com/bertcafecito/disney-lorcana-datahub/tree/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets"
R2S14 = R2 + "/20261212-14-hyperia-city.md"; R2Q3 = R2 + "/20261212-q3-hunny-rescue.md"

for (id,en,summ,first) in [
 ("character:cordelia","Cordelia","Illumineer（Hyperia City で登場）。壁画を描く芸術家肌で「この街が大好き。私とインクキャスターと壁画があればいい」。インクキャスター兼スケート（Inkcaster Skates）を使う。グリマー（Lady）を「インクキャスト」すると安心できると語る [official: r2 set14]。","set:14-hyperia-city"),
 ("character:shere-khan","Shere Khan","Hyperia City で企業 Khan Industries を率い、インクドロップを流通させる。\"What we sell is power. The power of convenience.\" [official: r2 set14]。","set:14-hyperia-city"),
 ("location:port-authority","Port Authority (Center Hub)","Hyperia City のロケーション。新しい Illumineer の一団が到着する玄関口 [official: r2 set14]。","set:14-hyperia-city"),
 ("location:khan-industries","Khan Industries (Greenway Landmark)","Shere Khan の本社。\"home to an ink drop empire\" [official: r2 set14]。","set:14-hyperia-city"),
 ("location:khan-stadium","Khan Stadium","Hyperia City のスタジアム。なぜここにインクドロップがあったのかが捜査される [official: r2 set14]。","set:14-hyperia-city"),
 ("location:merlins-shop-and-smithy","Merlin's Shop and Smithy (Magical Market)","Merlin の店と鍛冶場。インクドロップはここで鍛造される [official: r2 set14]。","set:14-hyperia-city"),
]:
    e = get(id, en, "", "official", "", first)
    add(id, "r2-card-flavor", R2S14, [DH], summary=summ, first=first)
    e["summary"] = e["summary"].lstrip("\n- ")
    e["notes"] = ["set14 のカード本文は Lorcast API スナップショット（GitHub ミラー）由来。"]

add("location:hyperia-city","r2-card-flavor",R2S14,[DH],summary="カード [official: r2]: 水路のある都市。Port Authority、Central Station、Khan Stadium、Khan Industries、Institute of Technology、Merlin's Shop and Smithy、The Beanstalk、Land of the Dead – Marigold Bridge などのロケーション。新しい Illumineer の一団が Port Authority に到着する。「この街にも秘密が隠れている」（David Xanatos）。",
    related=["location:port-authority","location:khan-industries","location:khan-stadium","location:merlins-shop-and-smithy","character:cordelia","character:shere-khan","concept:ink-drops"])
add("concept:ink-drops","r2-card-flavor",R2S14,[DH],conf="official",summary="カード [official: r2 set14]: 「力のしずく」。ジオード（晶洞石）が原料と推定され、Merlin が鍛造（\"You need a strong arm and a strong mind to craft these ink drops.\"）、Shere Khan の Khan Industries（「インクドロップ帝国」）が流通させ、Big Hero 6 の面々が研究（効果 6%・80% 向上、インクキャスター強化の構想、研究事故 Ink Explosion）。ジオードの出所が Set14 の謎（Elisa Maza「このジオードはどこから来ているの？」）。",
    related=["character:merlin","character:shere-khan","location:khan-industries","location:merlins-shop-and-smithy","concept:inkcaster"])
IDX["concept:ink-drops"]["conflicts"]=["ジオード＝インクドロップの原料は r2 の推定（カードは両者を並べて語るのみ）"]
add("concept:inkcaster","r2-card-flavor",R2S14,[DH],summary="インクキャスターは持ち主の Illumineer の趣味に合わせた形をしている（\"how each one matches its Illumineer's interests\"）。グリマーを召喚することを「インクキャスト（inkcast）」と言う [official: r2 set14]。",related=["character:cordelia"])
add("concept:illumineer","r2-card-flavor",R2S14,[DH],summary="Hyperia City では新しい Illumineer の一団が Port Authority に到着。グリマーは特定の Illumineer と組み（\"my Illumineer\"）、その依頼で動く [official: r2 set14]。",related=["character:cordelia"])
add("character:merlin","r2-card-flavor",R2S14,[DH],summary="Hyperia City でインクドロップを鍛造（Merlin's Shop and Smithy）。Madam Mim とインクドロップを巡って対立 [official: r2 set14]。",related=["concept:ink-drops","location:merlins-shop-and-smithy"])
add("location:great-illuminary","r2-card-flavor",R2S14,[DH],summary="Set14 のジョーク: 光るステージを見て「だから『イルミナ』って呼ぶのか？」（Yax）[official: r2]。")
add("set:14-hyperia-city","r2-card-flavor",R2S14,[DH],summary="カード 242 枚（フレーバーあり 112）。Floodborn が 0 枚。中心テーマはインクドロップとジオード、新 Illumineer Cordelia [official: r2]。")
IDX["set:14-hyperia-city"]["extra"]["coverage"]["flavor_text"]="done"

# Martin: r2 が訂正
m = IDX["character:martin"]
m["conflicts"] = [c for c in m["conflicts"] if not c.startswith("r2 は Martin を")]
add("character:martin","r2-card-flavor",R2S14,[DH],summary="Set14 のカードで \"Martin the Illumineer\"（リズムギター担当, Gazelle – Pop Diva）と明示 [official: r2]。",
    notes=["解決済み: r2 は当初 Martin を Floodborn と分類したが、set14 #4 \"Martin the Illumineer\" により r2 自身が訂正（Illumineer で確定）。"])

# Q3 Great Hunny Rescue
add("media:iq-great-hunny-rescue","r2-card-flavor",R2Q3,[DH],conf="official",
    summary="カード [official: r2, Lorcast]: 37 枚（フレーバーあり 20）。Vine が作った複製グリマー \"Made by the Vine\"（Set13 の \"Created by the Vine\" の続き）。Vine からミックスインクが噴き出し、種は「さらなるミックスインクを求めて根を伸ばす」＝ Vine はミックスインクを糧にする。乾いた囁くような笑い声（Bramble Bully）が Vine 側の意志を示唆。プーの仲間は Hunny Barbarian / Paladin / Rogue / Ranger / Archmage / Scholar という冒険者クラス名で登場。カード名に \"Story Star Cage\"。",
    related=["concept:vine-replica","concept:vineling","concept:mixed-ink","concept:story-star"])
h = IDX["media:iq-great-hunny-rescue"]
h["conflicts"] = ["発売日: 2026-10-02（多数説、Lorcast の released_at も 10-02）/ 10-03 / 10-13 / 10-23"]
add("faction:the-vine","r2-card-flavor",R2Q3,[DH],summary="Great Hunny Rescue のカード: Vine はミックスインクを糧にし、種がさらなるミックスインクを求めて根を伸ばす。囁くような笑い声＝意志の示唆 [official: r2]。")
add("concept:vine-replica","r2-card-flavor",R2Q3,[DH],summary="Great Hunny Rescue では \"Made by the Vine\"（\"A bloom as flawless as any other the vine has created.\"）[official: r2]。")
add("concept:story-star","r2-card-flavor",R2Q3,[DH],summary="Great Hunny Rescue にカード名 \"Story Star Cage\"（意味は未確認）[official: r2]。")

# --- r2 fd053cb: Vine 内部の地名（Q3）---
R2VI = R2 + "/20261212-q3-vine-interior-places.md"
Q3J = "https://github.com/bertcafecito/disney-lorcana-datahub/blob/6c1fa485a8beec1f348239c05bef4ff2c4fc90ab/data/raw/lorcast/2026-12-01/sets/set_5a55ed51fe9144248bc9d1b5656bc6b4.json"
VI = [
 ("location:vine-entrance","Vine Entrance","Vine 内部の入口。Mickey Mouse – Rescued from the Entrance（Q3 #1）。Set13 #207 のロケーション \"Vine Entrance – Ominous Passageway\" と同じ場所と思われる [official: カード名 / 同一視は r2 の推定]。","set:13-attack-of-the-vine"),
 ("location:vine-darkness","Darkness (inside the Vine)","Vine 内部の暗闇。Rapunzel – Rescued from the Darkness（Q3 #2）[official]。","media:iq-great-hunny-rescue"),
 ("location:vine-garden","Garden (inside the Vine)","Vine 内部の庭。Sulley – Rescued from the Garden（Q3 #4）[official]。","media:iq-great-hunny-rescue"),
 ("location:vine-staircase","Staircase (inside the Vine)","Vine 内部の階段。Maleficent – Rescued from the Staircase（Q3 #5）[official]。","media:iq-great-hunny-rescue"),
 ("location:vine-chamber","Chamber (inside the Vine)","ボス \"Chamber Guardian – Vine Protector\"（Q3 #3）が守る部屋。倒すと「The Search for Piglet」の報酬パックが開く [official]。内部は部屋ごとに分かれる（Accelerated Growth のフレーバー \"…find the way through the room.\"）。","media:iq-great-hunny-rescue"),
 ("location:heart-of-the-vine","Heart of the Vine","Vine の中心部。最終ボス \"The Vine Maw – Final Foe\"（Q3 #6）を倒すと「The Heart of the Vine」の報酬パックが開く [official]。これが地名かパック名かは未確認。","media:iq-great-hunny-rescue"),
 ("concept:story-star-cage","Story Star Cage","Great Hunny Rescue の Vine 側アイテム（Q3 #37）。「物語の星」が囚われていることを示す名前だが詳細不明 [official: カード名]。","media:iq-great-hunny-rescue"),
]
for (id,en,summ,first) in VI:
    e = get(id, en, "", "official", "", first)
    add(id, "r2-card-flavor", R2VI, [Q3J], summary=summ, first=first, related=["faction:the-vine","media:iq-great-hunny-rescue"])
    e["summary"] = e["summary"].lstrip("\n- ")
    e["notes"] = ["カード本文は Lorcast API スナップショット（GitHub ミラー）由来。"]
IDX["location:heart-of-the-vine"]["conflicts"]=["「The Heart of the Vine」「The Search for Piglet」が報酬パック名かシナリオ名か未確認"]
IDX["location:vine-entrance"]["conflicts"]=["Set13 の Vine Entrance – Ominous Passageway と同一かは推定"]
add("media:iq-great-hunny-rescue","r2-card-flavor",R2VI,[Q3J],
    summary="Vine 内部: Entrance / Darkness / Garden / Staircase（\"Rescued from the X\" は 4 枚のみ）、Chamber（ボス Chamber Guardian）、最終ボス The Vine Maw → Heart of the Vine。The Stalk。プーの仲間のクラス: Tigger=Hunny Barbarian, Rabbit=Paladin, Roo=Rogue, Owl=Ranger, Pooh=Archmage, Eeyore=Scholar [official: r2]。",
    conflicts=["r3 は「全 37 枚」を \"Rescued from the X\" 系と読める記述をしたが、r2 によれば該当は 4 枚（37 はセット全体）"],
    related=[x[0] for x in VI])
add("faction:the-vine","r2-card-flavor",R2VI,[Q3J],related=[x[0] for x in VI],summary="Vine の内部は部屋に分かれ、入口・暗闇・庭・階段・部屋・中心（Heart of the Vine）がある。Vine 側キャラは Vineling に分類（\"Made by the Vine\" の複製も Vineling）[official: r2]。")
add("concept:vineling","r2-card-flavor",R2VI,[Q3J],summary="Great Hunny Rescue では Vine 側キャラクターの分類名（\"Made by the Vine\" の Floodborn 複製もすべて Vineling）[official: r2]。")
add("concept:story-star","r2-card-flavor",R2VI,[Q3J],related=["concept:story-star-cage"])

# --- r4 3a4d82a: Storyborn / Dreamborn ---
COL = "https://www.takaratomy.co.jp/products/disneylorcana/news/column/30082/"
for (id,en,ja,summ) in [
 ("concept:storyborn","Storyborn","ストーリーボーン","グリマーの分類の一つ（カードの分類表記）。日本語公式は「ストーリーボーン」[official: タカラトミー公式コラム、r4 検索抜粋経由]。各セットの枚数は r2 のセット別ファイル参照（例: Set7 は 140 枚）。"),
 ("concept:dreamborn","Dreamborn","ドリームボーン","グリマーの分類の一つ（カードの分類表記）。日本語公式は「ドリームボーン」[official: タカラトミー公式コラム、r4 検索抜粋経由]。Storyborn / Dreamborn / Floodborn の分類に関するファン説にナラティブリードが「一理ある」と発言 [community: thegamer]。"),
]:
    e = get(id, en, ja, "official", "", "set:01-the-first-chapter")
    add(id, "r4-community-ja", R4G, [COL], summary=summ, ja=ja, related=["concept:floodborn","concept:glimmer"])
    e["summary"] = e["summary"].lstrip("\n- ")
    e["notes"] = ["r4-community-ja は検索抜粋経由（ページ本文未確認）。"]
add("concept:dreamborn","r4-community-ja",R4M,["https://www.thegamer.com/disney-lorcana-narrative-lead-interview-lore-story-reveal/"])
add("concept:floodborn","r4-community-ja",R4G,related=["concept:storyborn","concept:dreamborn"])

# --- r3 de83abc: Illumineer's Quest カード本文（lorcana-oracle / LorcanaJSON 経由）＋ Collector's Guide 短編 ---
R3Q = "raw/r3-media/20261212-illumineers-quest-card-text.md"; R3CG = "raw/r3-media/20261212-collectors-guides.md"; R3QW = "raw/r3-media/20261212-quest-of-wonders-lorebook.md"
ORA = "https://www.npmjs.com/package/lorcana-oracle"; LJ = "https://github.com/LorcanaJSON/LorcanaJSON"
NOTE_DS = "r3 の Illumineer's Quest カード本文は npm lorcana-oracle（LorcanaJSON 由来）のデータで本文確認済み = official (via dataset)。"
ALIAS["character:chamber-guardian"] = "location:vine-chamber"
add("media:iq-deep-trouble","r3-media",R3Q,[ORA,LJ],conf="official",notes=[NOTE_DS],
    summary="カード本文 [official via dataset]: 31 枚、セット日付 2024-05-31。Ursula が glimmer を entangle して手下にする（Anna, Bruno Madrigal, Captain Hook, Flotsam/Jetsam, Gaston, HeiHei, Hercules, Jafar, Mad Hatter, Magica De Spell, Minnie Mouse, Prince Eric, Shark, Tamatoa, Triton's Daughters）。Hexwell Crown を戴き（\"the crown unlocked a deeper magic\"）、Triton の三叉槍も奪っている。アクションは海の災害（Capsize, Tsunami, Whirlpool 等）と \"Entangling Magic\"。",
    related=["character:minnie-mouse","character:jafar","concept:hexwell-crown","concept:triton-trident"], tl="- 2024-05-31（dataset のセット日付）")
add("concept:entangled-glimmer","r3-media",R3Q,[ORA],notes=[NOTE_DS],summary="Minnie Mouse は \"The first—and best—of my entangled glimmers.\"（Ursula）。Jafar も entangle されていた: \"With such a strong will, he was difficult to entangle. But I always get my way in the end.\" [official via dataset: r3]。",related=["character:jafar","character:minnie-mouse"])
add("character:jafar","r3-media",R3Q,[ORA],notes=[NOTE_DS],summary="Deep Trouble では Ursula に entangle されていた（Jafar - Double-Crossing Vizier）→ Reign of Jafar への伏線。Palace Heist では幻影（illusion）の glimmer を作り（Jasmine/Aladdin/Abu/Genie/Sultan/Basil の Phantasm 版）、宮殿の動く石像を操る（\"Even the stone is mine to command!\"）。\"All of Lorcana shall tremble before me!\"（Sudden Power）[official via dataset: r3]。",related=["concept:entangled-glimmer","concept:illusion-glimmer","concept:reforged-crown","location:jafars-palace"])
add("character:minnie-mouse","r3-media",R3Q,[ORA],summary="Deep Trouble: Ursula の最初の、そして最良の entangled glimmer（Minnie Mouse - Wild-Eyed Diver）[official via dataset: r3]。",related=["concept:entangled-glimmer"])
add("concept:hexwell-crown","r3-media",R3Q,[ORA],summary="Deep Trouble のアイテム \"The Hexwell Crown\": \"When she placed it on her head, Ursula felt a rush of power as the crown unlocked a deeper magic.\" [official via dataset: r3]。",related=["concept:reforged-crown"])
add("concept:triton-trident","r3-media",R3Q,[ORA],summary="Ursula's Stolen Trident: \"With my magic, the trident has powers the foolish sea king never imagined!\" [official via dataset: r3]。")
for (id,en,summ,first) in [
 ("concept:reforged-crown","The Reforged Crown","Palace Heist の争奪対象。Jafar 側カードの効果は「Jafar が The Reforged Crown を steal する」[official via dataset: r3]。Hexwell Crown が作り直されたもの（Set7 Restoring the Crown で復元）と推定 [community]。","media:iq-palace-heist"),
 ("concept:illusion-glimmer","Illusion / phantasm glimmers","Jafar が作る幻影の glimmer（Jasmine - Ephemeral Princess, Aladdin - Misleading Phantom, Abu - Cheeky Phantasm, Genie - Towering Phantasm, The Sultan - Spectral Ruler, Jafar - Spectral Sorcerer, Basil - Shadow Sleuth）[official via dataset: r3]。Set8 で Venturo がスカラベで幻影対策を考える [official: r2]。","media:iq-palace-heist"),
 ("location:jafars-palace","Jafar's palace","Palace Heist の舞台。動く石像の番人（Metal Scorpion, Monumental Scarab, Gargantuan Cobra, Tiger Behemoth、いずれも type: Lorcana のオリジナル）。内部: Cobra Pit / Endless Staircase / Royal Armory / Crystal Gate / Deepwell Labyrinth / Hall of Illusions / Clockwork Sawblades / Ink Moat [official via dataset: r3]。","media:iq-palace-heist"),
 ("location:cobra-pit","Cobra Pit (Seething Serpents)","Jafar の宮殿内のロケーション [official via dataset: r3]。","media:iq-palace-heist"),
 ("location:endless-staircase","Endless Staircase (Perilous Ascent)","Jafar の宮殿内のロケーション [official via dataset: r3]。","media:iq-palace-heist"),
 ("location:royal-armory","Royal Armory (Heavily Guarded)","Jafar の宮殿内のロケーション [official via dataset: r3]。","media:iq-palace-heist"),
 ("location:crystal-gate","Crystal Gate (Unbreakable Boundary)","Jafar の宮殿内。\"Magical crystal to secure my most powerful treasures.\" [official via dataset: r3]。","media:iq-palace-heist"),
 ("location:deepwell-labyrinth","Deepwell Labyrinth (Mystifying Halls)","Jafar の宮殿内のロケーション [official via dataset: r3]。\"Deepwell\" が Whispers in the Well と関連する可能性 [community]。","media:iq-palace-heist"),
 ("location:hall-of-illusions","Hall of Illusions (Mysterious Chamber)","Jafar の宮殿内のロケーション [official via dataset: r3]。","media:iq-palace-heist"),
 ("location:clockwork-sawblades","Clockwork Sawblades (Treacherous Trap)","Jafar の宮殿内の罠ロケーション [official via dataset: r3]。","media:iq-palace-heist"),
 ("location:ink-moat","Ink Moat (First Line of Defense)","Jafar の宮殿の第一防衛線。\"Don't get overconfident. They won't all be this easy.\" [official via dataset: r3]。","media:iq-palace-heist"),
]:
    e = get(id, en, "", "official", "", first)
    add(id, "r3-media", R3Q, [ORA,LJ], summary=summ, first=first, related=["media:iq-palace-heist","character:jafar"] + (["location:jafars-palace"] if id.startswith("location:") and id!="location:jafars-palace" else []))
    e["summary"] = e["summary"].lstrip("\n- "); e["notes"] = [NOTE_DS]
IDX["concept:reforged-crown"]["conflicts"]=["名称: カード=\"The Reforged Crown\" / 報道=\"Hexwell Crown\"（Palace Heist の争奪対象）。同一物の再鍛造版と推定（未確認）"]
add("media:iq-palace-heist","r3-media",R3Q,[ORA,LJ],conf="official",notes=[NOTE_DS],
    summary="カード本文 [official via dataset]: 35 枚、2025-06-06。争奪対象はカード上 \"The Reforged Crown\"。Jafar の幻影 glimmer、宮殿の動く石像、宮殿内ロケーション 8 か所（Ink Moat → … → Crystal Gate）。アイテム Mechanical Snake, Fiery Basin, Giant Hourglass。プレイヤーは \"Illumineers\" と呼ばれる。",
    conflicts=["争奪対象の名称: カード \"The Reforged Crown\" / 報道 \"Hexwell Crown\""],
    related=["concept:reforged-crown","concept:illusion-glimmer","location:jafars-palace"])
for x in ["location:cobra-pit","location:endless-staircase","location:royal-armory","location:crystal-gate","location:deepwell-labyrinth","location:hall-of-illusions","location:clockwork-sawblades","location:ink-moat"]:
    add("location:jafars-palace","r3-media",R3Q,related=[x])
# Collector's Guide 書き下ろし短編
for (id,en,guide) in [
 ("media:short-story-a-fantastic-discovery","A Fantastic Discovery","media:collectors-guide-sets-1-4"),
 ("media:short-story-adventures-on-the-horizon","Adventures on the Horizon","media:collectors-guide-sets-1-4"),
 ("media:short-story-encountering-archazia","Encountering Archazia","media:collectors-guide-sets-5-8"),
 ("media:short-story-the-vanishing-act","The Vanishing Act","media:collectors-guide-sets-5-8"),
 ("media:short-story-the-mole-and-the-street-rat","The Mole and the Street Rat","media:collectors-guide-sets-5-8"),
]:
    e = get(id, en, "", "secondary", "", "")
    add(id,"r3-media",R3CG,["https://wiki.mushureport.com/wiki/Official_Collector's_Guide:_Sets_1-4" if "1-4" in guide else "https://wiki.mushureport.com/wiki/Official_Collector's_Guide:_Sets_5-8"],
        summary=f"{guide} の書き下ろし短編とされる（wiki のみ、公式・小売で未確認）[secondary, via search summary]。", related=[guide])
    e["summary"]=e["summary"].lstrip("\n- ")
    add(guide,"r3-media",R3CG,related=[id])
for id in ("media:short-story-a-fantastic-discovery","media:short-story-adventures-on-the-horizon"):
    IDX[id]["conflicts"]=["掲載媒体: 公式サイト掲載の短編（wiki の Storylore 一覧、r3 先行ファイル）か Collector's Guide Sets 1–4 の書き下ろし（wiki の Guide ページ）か不一致"]
    add("media:official-short-stories","r3-media",R3CG,related=[id])
IDX["media:short-story-encountering-archazia"]["related"].append("character:archazia")
add("media:short-story-the-mole-and-the-street-rat","r3-media",R3CG,summary="[community] 題名は Basil 系の \"mole\"（スパイ）と Aladdin（street rat）の組合せを示唆。Palace Heist の Basil - Shadow Sleuth と関連する可能性。")
add("media:official-short-stories","r3-media",R3CG,conflicts=["\"A Fantastic Discovery\" と \"Adventures on the Horizon\" が公式サイト掲載か Collector's Guide 書き下ろしか不一致"])
add("character:archazia","r3-media",R3QW,["https://wiki.mushureport.com/wiki/Lorcana_Storylore"],
    summary="[secondary, via search summary] Storylore（wiki）: 古代の Illumineer。Jafar が Archazia の島を堕落させ、主人公たちは後に砂時計に閉じ込められた Archazia を発見する（Palace Heist のアイテム Giant Hourglass と符合 [community]）。")
add("media:quest-of-wonders","r3-media",R3QW,summary="「裏切り」の当事者は公開情報からは不明（公式説明は \"a tragic betrayal\" のみ）[r3]。")

# --- r2 c2ec91e: 全件精読の補遺 ---
R2SUP = R2 + "/20261212-full-read-supplement.md"
SECMAP = {"set1":"set:01-the-first-chapter","set2":"set:02-rise-of-the-floodborn","set3":"set:03-into-the-inklands","set4":"set:04-ursulas-return","set5":"set:05-shimmering-skies","set6":"set:06-azurite-sea","set7":"set:07-archazias-island","set8":"set:08-reign-of-jafar","set9":"set:09-fabled","set10":"set:10-whispers-in-the-well","set11":"set:11-winterspell","set12":"set:12-wilds-unknown","set13":"set:13-attack-of-the-vine","quest1":"media:iq-deep-trouble","quest2":"media:iq-palace-heist","gateway1":"set:g1-gateway"}
_t = open(os.path.join(RAWROOT, "r2-card-flavor", "20261212-full-read-supplement.md")).read()
_body = _t.split("## カード別", 1)[1].split("\n## 精読の所感", 1)[0]
for _sec in re.split(r"\n### ", _body)[1:]:
    _name, _rest = _sec.split("\n", 1); _sid = SECMAP.get(_name.strip())
    if not _sid: continue
    for blk in re.split(r"\n(?=- \*\*\[)", _rest):
        m = re.match(r"- \*\*\[([ABC])\] (.+?)\*\* （([^）]*)）", blk.strip())
        if not m: continue
        it = {"rank": m.group(1), "card": m.group(2), "num": m.group(3), "setid": _sid, "src": GH, "raw": R2SUP}
        for key, lab in (("en", "原文"), ("ja", "日本語公式訳"), ("sum", "要約")):
            mm = re.search(r"  - " + lab + r": (.*)", blk); it[key] = mm.group(1).strip() if mm else ""
        mm = re.search(r"  - エンティティ: (.*)", blk)
        it["ents"] = [canon(x) for x in re.findall(r"\[\[([a-z]+:[^\]]+)\]\]", mm.group(1))] if mm else []
        items.append(it)

for (id,en,ja,summ,first,rel) in [
 ("concept:rules-of-villainy","Rules of Villainy","悪役のルール","セットをまたぐ連番フレーバー [official: r2]: 1「悪をやるならスタイルを」(Ursula, set1) / 2「二位に甘んじるな」(Scar, set5) / 4「あらゆる手を尽くし、首の差で勝利せよ」(Queen of Hearts, set2、日本語公式訳あり) / 5 (Syndrome, set12) / 6「知性は常に鋭く、爪はもっと鋭く保つべし」(Shere Khan, set2・set9、日本語公式訳あり) / 8 (John Silver, set9) / 9「万策尽きたらドラゴンになれ」(Maleficent, set1) / 12「玉座がなければ奪え」(Lady Tremaine, set2) / 13 (Sheriff of Nottingham, set3)。3・7・10・11 番はカタログ（〜set14）に見当たらない。対の表現に Darkwing Duck「The first rule of superheroing…」(set11)。","set:01-the-first-chapter",["concept:villain-council","character:ursula","character:shere-khan","character:maleficent","character:queen-of-hearts"]),
 ("concept:villain-council","The Council (villains)","評議会（r2 訳）","ヴィランの「評議会」。\"With such a gift to further the Council's goals, soon all will tremble before my power.\"（The Queen – Evil Ruler, set12 #75）[official: r2]。関連の可能性: set5 のロケーション Bad-Anon – Villain Support Center。正体は未解決。","set:12-wilds-unknown",["concept:rules-of-villainy"]),
 ("location:the-bitterwood","The Bitterwood","","地下の森（ロケーション \"The Bitterwood – Underground Forest\", set10）。Akela が飛び込む [official: r2]。","set:10-whispers-in-the-well",[]),
 ("concept:hunnymancy","Hunnymancy / Hunny classes","","\"Hunnymancy is a powerful magic, suitable only for the pure of heart.\"（Winnie the Pooh – Hunny Archmage, set13）。Hunny クラスは set13 から（Kanga – Hunny Bard, Lumpy – Hunny Druid, Piglet – Hunny Mage Apprentice, Scholar）、Q3 で Barbarian/Paladin/Rogue/Ranger が加わる [official: r2]。","set:13-attack-of-the-vine",["media:iq-great-hunny-rescue","character:winnie-the-pooh","character:piglet"]),
 ("concept:ley-lines","Ley lines","","大イルミナの書庫と関係する「レイライン」。\"The books on these pages match up with those shelves. And the ley lines . . . The answer's right here!\"（Promising Lead, set10 — Judy Hopps）[official: r2]。","set:10-whispers-in-the-well",["concept:lorebook","location:great-illuminary"]),
 ("event:anna-abduction","Ursula's abduction of Anna","","Ursula が Anna を攫う事件 [official: r2]: Hans はクリストフの持ち物でアナをおびき寄せ Ursula に届けようとする（Hans – Noble Scoundrel）。Elsa が Ursula の嵐を散らした後、アナの姿はどこにもなかった（Elsa – Storm Chaser）。Deep Trouble では Anna – Ensnared Sister として entangle されている。","set:04-ursulas-return",["character:ursula","character:elsa","media:iq-deep-trouble","concept:entangled-glimmer"]),
 ("event:missing-mermaid","The missing mermaid","","Into the Inklands のサブプロット [official: r2]: 人魚たちは数日前に流れていった物より、姉妹の一人が行方不明なことを気にしていた（Never Land – Mermaid Lagoon）。ウェンディがティンクの改造した船で空から捜索（Wendy Darling – Talented Sailor）。結末は未確認。","set:03-into-the-inklands",["location:inklands","concept:lore"]),
 ("event:jafars-reign","Jafar's reign as \"high sultan\"","","Reign of Jafar [official: r2]: 戴冠した Jafar は「high sultan」と呼ばれ（Thumper）、森に砂が広がり森が消える（Friend Owl, Perdita）。スカラベの動力源（Gadget）。ネズミの女王「最上級の悪党」。","set:08-reign-of-jafar",["character:jafar","concept:hexwell-crown","concept:illusion-glimmer"]),
]:
    e = get(id, en, ja, "official", "", first)
    add(id, "r2-card-flavor", R2SUP, [GH], summary=summ, ja=ja, first=first, related=rel)
    e["summary"]=e["summary"].lstrip("\n- ")
    e["notes"]=["r2-card-flavor（公式カードカタログ全件精読）由来。"]
IDX["concept:villain-council"]["conflicts"]=["「the Council」の正体・構成員は未解決"]
IDX["event:missing-mermaid"]["conflicts"]=["行方不明の人魚の正体・結末は未確認"]
add("faction:the-vine","r2-card-flavor",R2SUP,[GH],summary="伏線: Beast's Castle – Winter Gardens（set11）\"While the flowers slept, something else began to bloom.\"。Vine の花には戦意を失わせる精神作用（Young MacGuffin, set12）[official: r2]。")
add("location:hyperia-city","r2-card-flavor",R2SUP,[GH],summary="伏線 [official: r2]: Powerline のコンサート（set9）、Prophetic Vision（set13）\"The vision showed the city but not the source of its power.\"、Sir Ector の「マーヴィン」（set5）。")
add("concept:whisper","r2-card-flavor",R2SUP,[GH],summary="幽霊に見えるが「本当は幽霊じゃない」（Daisy Duck – Ghost Finder, set10）。破れたページを本に戻す呪文 \"Alakazam, alakazook, send this page back to its book!\"（Begone!）[official: r2]。")
add("character:belle","r2-card-flavor",R2SUP,[GH],summary="set4: あらゆる手を試しても野獣の傷を完全には治せない。傷そのものより「病的な物質」が痛みを与えていた（Beast – Wounded）[official: r2]。")
add("character:archazia","r2-card-flavor",R2SUP,[GH],summary="島の住人は彼女を「the Owl」と呼ぶ（\"Pay attention to the Owl and see what she can teach you.\" Tanana, set7）[official: r2]。")
add("character:ursula","r2-card-flavor",R2SUP,[GH],summary="ヴィランを勧誘していた（Nessus は海の魔女の申し出を追い返した）。Anna 誘拐 [official: r2]。",related=["event:anna-abduction","concept:rules-of-villainy"])
add("character:jafar","r2-card-flavor",R2SUP,[GH],related=["event:jafars-reign"])
add("location:edge-of-lorcana","r2-card-flavor",R2SUP,[GH],summary="Captain Amelia（set3）「水平線に奇妙な建造物を発見」[official: r2]。")
add("location:lorcana","r2-card-flavor",R2SUP,[GH],summary="Lorcana の空の星はすべて違い、古い星図は役に立たない（Dr. Doppler, set6）[official: r2]。")
