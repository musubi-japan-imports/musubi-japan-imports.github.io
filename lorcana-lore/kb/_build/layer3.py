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
