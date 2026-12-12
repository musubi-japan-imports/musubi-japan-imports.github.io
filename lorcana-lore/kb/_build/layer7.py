# layer7: r6-characters（0cbaadc）人物プロフィールと相関表
R6 = "raw/r6-characters"; R6R = R6 + "/relationships.md"
NOTE6 = "r6-characters: 人物ごとの再構成（カード全件 [C][L]、公式 WP、検索要約）。詳細は raw/r6-characters/<slug>.md。"
for slug in ["martin","shanzay","venturo","hana","amazu","cordelia","the-curator","archazia","rayyan","ursula","jafar","basil","merlin","hades","shere-khan"]:
    add("character:"+slug, "r6-characters", R6 + "/" + slug + ".md", notes=[NOTE6])
add("faction:the-vine", "r6-characters", R6 + "/the-vine.md", notes=[NOTE6])

# first_appearance の修正（カード初出）と主筋の初出
for cid, card, main in [("character:ursula","set:01-the-first-chapter","set:03-into-the-inklands"),("character:jafar","set:02-rise-of-the-floodborn","set:05-shimmering-skies"),
                        ("character:shere-khan","set:02-rise-of-the-floodborn","set:14-hyperia-city"),("character:hades","set:01-the-first-chapter","set:04-ursulas-return")]:
    e = IDX[cid]; e["first"] = card
    add(cid, "r6-characters", R6R, notes=[f"first_appearance はカード初出（{card}）。物語の主筋での初登場は {main}（r6）。"])
add("character:venturo","r6-characters",R6+"/venturo.md",notes=["first_appearance は公式記事の到着（set:02）。カード上の初出は set3（Aurelian Gyrosensor）。"])
add("character:martin","r6-characters",R6+"/martin.md",notes=["first_appearance は 2023-11 のロア動画（set:02）。カード上の初出は set5。"])

# Martin: 公式ロア動画のキャプションが lorebook を開けた根拠
mm = IDX["character:martin"]
mm["conflicts"] = [c for c in mm["conflicts"] if not c.startswith("洪水の起点")]
add("character:martin","r6-characters",R6+"/martin.md",
    conflicts=["洪水の起点の根拠: 公式ロア動画（2023-11、キャプション \"Martin finds a mysterious, locked lorebook hidden in the Great Illuminary…\"、wdwnt 経由）とカードの歌題「Martin and the Flood」は Martin を示す / 公式記事・Collector's Guide のあらすじは名前を伏せる（\"one of them accidentally\"）。動画本体は未視聴"])

# 新規人物
e = get("character:barnaby","Barnaby","","secondary","","media:quest-of-wonders")
add("character:barnaby","r6-characters",R6+"/rayyan.md",["https://lorcana.fandom.com/wiki/Quest_Of_Wonders:_An_Illumineer's_Lorebook","https://wiki.mushureport.com/wiki/Quest_of_Wonders:_An_Illumineer's_Lorebook"],
    summary="Quest of Wonders の記録係（archivist）[secondary, via search summary]。Rayyan は最初「想像力がなく研究を盗む記録係」と嫌うが、Barnaby は控えめで Rayyan を助けたいと思っていた。のちに和解し、Rayyan はロルカナを去る前に \"Senior Archivist\" の称号を Barnaby に譲る。現在も大イルミナにいて、Rayyan の lorebook の失われたページを探す Shanzay を手伝う。Pegasus プロモのフレーバー \"even a terrified archivist\" と対応か [community]。長命か非人間の可能性 [community]。カードには登場しない。",
    related=["character:rayyan","character:shanzay","media:quest-of-wonders"], notes=[NOTE6, "和名未確認（日本語版なしと推定）。"])
e["summary"]=e["summary"].lstrip("\n- ")
add("character:rayyan","r6-characters",R6+"/rayyan.md",summary="[secondary] 記録係 Barnaby と不信の後に和解し、\"Senior Archivist\" の称号を譲ってロルカナを去る（wiki 要約）。和名は日本語版なしと推定。",related=["character:barnaby"])
add("media:quest-of-wonders","r6-characters",R6+"/rayyan.md",related=["character:barnaby"])
e = get("character:madam-mim","Madam Mim","","official","set:14-hyperia-city")
add("character:madam-mim","r6-characters",R6+"/merlin.md",[],summary="Set14: ink drops を狙い Merlin と対立（Madam Mim – Bauble Chaser \"A lovely little drop of power to fuel my wickedness.\"）[official: r2/r6]。",
    related=["character:merlin","concept:ink-drops"], notes=[NOTE6])
e["summary"]=e["summary"].lstrip("\n- ")
add("character:merlin","r6-characters",R6+"/merlin.md",related=["character:madam-mim"],conflicts=["Vision of the Future（set5）の話者は書かれていない（Merlin とするのは章ページとの組合せによる推定）"])

# 矛盾の追加
add("event:endless-winter","r6-characters",R6+"/shanzay.md",conflicts=["凍結呪文を唱えたのは誰か: 公式製品ページ・プレスリリース = Elsa のグリマー / カード Winterspell（\"Well, that backfired.\" —Shanzay）は Shanzay の関与を示す。Shanzay が Elsa を inkcast した、で両立する可能性 [community]"])
add("character:jafar","r6-characters",R6+"/jafar.md",conflicts=["王冠の片割れ入手の順序: 公式記事は「一方を奪ってから Basil に残りを探させた」/ カードは set5 で既に Basil に探させ、set6 で片割れを手にしている。set7 Treasure Guardian の「何年も探し続けて」は長期の探索を示す"])
add("character:ursula","r6-characters",R6+"/ursula.md",conflicts=["Ursula's Trickery の「もう一人のグリマー」（Ursula を裏切った女性グリマー）は誰か未記載（set4 Ursula – Mad Sea Witch \"After her\"）"])
add("character:the-curator","r6-characters",R6+"/the-curator.md",conflicts=["世界との関係: 日本語ルールマニュアル「キュレーターが世界を作った」/ 英語 Player's Guide は「ロアを収集・保存した」のみ"])
add("character:cordelia","r6-characters",R6+"/cordelia.md",conflicts=["表記ゆれ: Lady のカードに \"Cordellia\"（誤植と見る）"],summary="仲間のグリマー: Tinker Bell, Lady, Scuttle [official: r6]。公式製品ページ・PR は Cordelia に触れない。")
add("character:basil","r6-characters",R6+"/basil.md",conflicts=["催眠がいつ解けたか未記載（set8 Undercover Detective は解けて潜入中か、まだ Jafar 側か曖昧）"])
add("character:shere-khan","r6-characters",R6+"/shere-khan.md",conflicts=["Set15 の Hades の \"corrupt cohort\" と Khan Industries のつながりは公式に記述なし（地下の鉱山 ⇔ ジオードの仮説は community）"])
add("character:hades","r6-characters",R6+"/hades.md",summary="Set4 で Ursula を囮として利用（「俺の計画」）、Set13 で Vine を利用しようとする、2027 Set15 で Inkdark の黒幕 [official: r6]。Set15 製品ページの \"meticulous plotter\" は Set4 Hades のサブタイトル（緻密な計略家）と同じ語で意図的な呼応と見られる [community]。",
    conflicts=["Set4 の「俺の計画」の中身は未回収。Set15 Inkdark へ直接つながるかは未確認"])
add("character:amazu","r6-characters",R6+"/amazu.md",summary="Set12 のみ登場（Milo Thatch と遺跡を探検）。Wilds Unknown の製品ページは Amazu に触れない [r6]。",related=["location:remote-inklands"])
add("character:hana","r6-characters",R6+"/hana.md",summary="Set13 で Vine を研究し警告する [official: r6]。『Hana's Herborium』は公式 books ページに無く、作中の書物と見る [r6]。来訪時期（初代組か後発か）は不明。")
add("faction:the-vine","r6-characters",R6+"/the-vine.md",summary="Q3 の「乾いた、囁くような笑い声」が Set10 の Whispers や Curator の謎とつながるかは未確認 [community: r6]。")

# 相関表 → 各エンティティの「関係（r6 相関表）」節
txt = open(os.path.join(RAWROOT, "r6-characters", "relationships.md")).read()
sec = txt.split("## 1. 関係一覧", 1)[1].split("\n## ", 1)[0]
for line in sec.splitlines():
    if not line.startswith("| ") or line.startswith("| from") or line.startswith("|---"): continue
    c = [x.strip() for x in line.strip("|").split("|")]
    if len(c) < 5: continue
    frm, rel, to, when, conf = c[:5]
    froms = [canon(x.strip()) for x in re.split(r"[/,]", frm.replace("character:martin / shanzay / venturo","character:martin, character:shanzay, character:venturo")) if ":" in x]
    tos = [canon(t.split("（")[0].strip()) for t in re.split(r",", to) if ":" in t]
    for f in froms:
        for t in tos or [to]:
            lab = f"- {f} — {rel} → {t}（{when}, {conf}）"
            for end in (f, t):
                if end in IDX:
                    eb = IDX[end].setdefault("extra_body", [])
                    if not eb: eb.append("## 関係（r6 相関表）")
                    if lab not in eb: eb.append(lab)
                    if R6R not in IDX[end]["rawrefs"]: IDX[end]["rawrefs"].append(R6R)
            if f in IDX and t in IDX and t not in IDX[f]["related"]: IDX[f]["related"].append(t)
