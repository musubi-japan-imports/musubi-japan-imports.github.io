# layer8: r5-questions 15d56a8（Q12, Q14–Q18）
Q5 = lambda n: "raw/r5-questions/" + n
W = "https://disneylorcana.com/en/"
N5 = "r5-questions: 公式カード（Lorcast スナップショット）と公式 WP 本文から推論。推論部分は community と明記。"
q12, q14, q15, q16, q17, q18 = (Q5(x) for x in ("q12-the-council.md","q14-mixed-ink-story-star-control-types.md","q15-case-files-hidden-capitals.md","q16-rules-of-villainy-gaps.md","q17-ariel-and-missing-mermaid.md","q18-trident-shadow-and-ursula-release.md"))
# Q12
vc = IDX["concept:villain-council"]
vc["conflicts"] = ["Council が The Queen のグリマーたちの評議会であることはカードからの推論（公式明言なし）。Hyperia City / Inkdark との関わりは公式記述なし"]
add("concept:villain-council","r5-questions",q12,notes=[N5],
    summary="**r5 の結論**: 公式カードで \"Council\" が出るのは The Queen の 2 枚だけ。Set5 \"The Queen – Crown of the Council\" は場に出ると山札からほかの \"The Queen\" を集める（GATHERER OF THE WICKED）。Set12 \"The Queen – Evil Ruler\" の \"the Council's goals\"。→ the Council は「The Queen（白雪姫の女王）のグリマーたちの評議会」と読むのが最も整合的 [official カード + 推論]。Set12 の「贈り物」は Huntsman が届けた可能性 [community]。Hades は一員ではなく単独の陰謀家。",
    related=["character:the-queen","character:hades"])
e = get("character:the-queen","The Queen (Snow White)","","official","set:01-the-first-chapter")
add("character:the-queen","r5-questions",q12,summary="白雪姫の女王。Set5 The Queen – Crown of the Council（ほかの The Queen を集める）、Set12 The Queen – Evil Ruler（\"With such a gift to further the Council's goals, soon all will tremble before my power.\"）→ the Council の中心 [official カード / 推論: r5]。",related=["concept:villain-council"],notes=[N5])
e["summary"]=e["summary"].lstrip("\n- ")
add("character:hades","r5-questions",q12,summary="the Council の一員ではなく単独の陰謀家（Set4「Ursula を囮にして自分の計画を進める」、Set13 Cetus / Schemer「Vine は計画外だが flood ink を吸うのは好都合」）。Set15 の \"meticulous plotter… hothead\" は過去の副題 Meticulous Plotter（Set4）・Hotheaded Ruler（Set3）と一致 [official カード: r5]。")
add("location:hyperia-city","r5-questions",q12,summary="Set13 Prophetic Vision \"The vision showed the city but not the source of its power.\" → 都市＝Hyperia City、力の源＝ink drops と読める。誰の予知かは不記載 [r5]。")
# Q14
add("concept:mixed-ink","r5-questions",q14,notes=[N5],summary="**r5 の整理**: mixed ink（= flood ink）は 6 色が混ざって暴走したインクで、Set2 の洪水の正体。グリマーが触れると Floodborn に変わる（Shift の源）。Vine は Set12 でこれを吸い尽くして不安定に成長し、Vineling を生む。Set11 で Elsa が凍らせきれなかったのも Vine が mixed ink で満ちていたから。")
add("concept:story-star","r5-questions",q14,notes=[N5],summary="Illumineers が集めて守る「物語の星」で、ゲームの勝利条件（lore を集める競争）の物語上の賞品。Q3 の Story Star Cage は Vine 側のアイテムで Story Star を閉じ込めて Vine に力を与え、Illumineers が lore を払うと壊せる [official カード + r5 の解釈]。")
add("concept:story-star-cage","r5-questions",q14,summary="Story Star を閉じ込めて Vine に力（ドロー）を与え、Illumineers が lore を払うと壊せる（カード効果、フレーバーなし）[official: r5]。")
CT = "**グリマー支配の 3 型（r5 の比較）**: Ursula = entangle（黒いインクの触手で実在グリマーの心を操る、意志が強いと難しい、協力で癒せる）/ Jafar = 催眠（Basil）＋光と砂の幻影（実体なし、Vanish）/ Vine = 捕獲して mixed ink で植物製の複製（Vineling、最初から Floodborn、Vine だけを守る、本人の救出で解く）。"
for cid in ("concept:entangled-glimmer","concept:illusion-glimmer","concept:vine-replica","concept:glimmer"):
    add(cid,"r5-questions",q14,summary=CT,related=["concept:entangled-glimmer","concept:illusion-glimmer","concept:vine-replica"])
# Q15
e = get("media:case-files","Case Files #1–#4 (Whispers in the Well)","","official","set:10-whispers-in-the-well")
add("media:case-files","r5-questions",q15,[W+"news/2025/10/2025-10-gargoyles/",W+"news/2025/10/2025-10-ducktales/"],notes=[N5],
    summary="Set10 期の探偵記録形式の公式記事シリーズ（2025-10-14〜21）。各記事に 1 字ずつ `<strong>` の隠し大文字: #1 Gargoyles \"D\" / #2 The Black Cauldron \"O\" / #3 Some Good Deduction \"S\" / #4 Whispers \"B\"。答え合わせ（2025-10-23 \"DID YOU CRACK THE CASE?\"）の正解は「Sleepy Hollow のグリマーが参戦する」[official]。D・O・S・B から正解への変換は未解決（SNS など WP 外の手がかりがあったと推定 [community]）。",
    related=["set:10-whispers-in-the-well","concept:whisper","concept:the-black-cauldron"])
e["summary"]=e["summary"].lstrip("\n- ")
e["conflicts"]=["隠し文字 D/O/S/B と正解（Sleepy Hollow）の対応が未解読"]
add("set:10-whispers-in-the-well","r5-questions",q15,related=["media:case-files"])
# Q16
add("concept:rules-of-villainy","r5-questions",q16,notes=[N5],summary="2026-12 時点の公開カードに 3・7・10・11 番は存在しない（欠番を全件確認）。最大は 13。番号は登場順ではなく、全体のリストから小出しにしている書き方。Set13〜14 に新ルールなし。Set15 Into the Inkdark（悪役主役）が欠番を埋める有力候補 [community]。",
    conflicts=["欠番 3・7・10・11（と 14 以降）は未公開"])
# Q17
e = get("character:ariel","Ariel","","official","set:01-the-first-chapter")
add("character:ariel","r5-questions",q17,notes=[N5],
    summary="**Set10 の異変 = Ariel のグリマーが Whisper になった**（Set10 #17 Ariel – Ethereal Voice の分類に Whisper）。Sebastian \"If the Sea King finds out something's wrong with Ariel before we find a way to fix it…\"。公式ステッカー \"Regained Her Voice\" が回復を示す [official: r5]。Set12 #18 / Set14 #156 の Ariel は Dreamborn で Whisper ではない（同じグリマーかは不明）。Set16 Cosmic Quest に Flounder と登場 [official: r1]。",
    related=["concept:whisper","set:10-whispers-in-the-well","set:16-cosmic-quest"])
e["summary"]=e["summary"].lstrip("\n- ")
add("concept:whisper","r5-questions",q17,summary="Set10 の Ariel – Ethereal Voice は Whisper（Ariel の異変の正体）[official: r5]。",related=["character:ariel"])
add("event:missing-mermaid","r5-questions",q17,notes=[N5],summary="公式カード・記事に結末は無い（未回収）。洪水の後の出来事。Ursula が作った Cursed Merfolk（Set3 #70 \"someone couldn't pay the price\"）にされた、という仮説が最有力 [community: r5]。",related=["character:ursula"])
# Q18
add("concept:triton-trident","r5-questions",q18,notes=[N5],
    summary="**経路（r5）**: Set2 の洪水で大イルミナから流出 [official] → Set3 で「影」が回収 [secondary: 公式トレーラー報道] → Set4 で Jetsam が「裏切られたグリマー」から奪う（\"He snatched the trident from the betrayed glimmer.\"）[official] → Ursula が王冠と三叉槍の両方を持つ（Q1）。影は Ursula と取引して出し抜かれたグリマーと読むのが最も整合的 [community]。",
    conflicts=["「影」の正体: 公式未公開。候補 Hades（Hotheaded Ruler / Meticulous Plotter）・Jafar（Double-Crossing Vizier）はいずれも推測"])
tt = IDX["concept:triton-trident"]; tt["conflicts"]=[c for c in tt["conflicts"] if not c.startswith("Set3 で三叉槍を奪った")]
add("character:ursula","r5-questions",q18,notes=[N5],
    summary="**解き放たれた経緯（r5 の推論）**: Set4 製品ページ \"unleashed from the Great Illuminary\" [official]。Martin が開けた鍵のかかった lorebook は、海藻に覆われた Ursula の本（wiki: かつて未知の Illumineer が危険な Ursula のグリマーを封じた本）だった可能性が高く、洪水と同時に Ursula が解き放たれ、Set3 で失われたロアを集めた（\"Ursula needs lore to complete her plan\"）[推論: official カード + secondary 動画報道 + wiki]。",
    conflicts=["Ursula が「Martin の開けた lorebook」から解き放たれたというのは推論（公式は \"unleashed from the Great Illuminary\" のみ）"])
uu = IDX["character:ursula"]; uu["conflicts"]=[c for c in uu["conflicts"] if not c.startswith("Ursula が「大イルミナから解き放たれた」経緯")]
add("event:the-flood","r5-questions",q18,summary="公式 lore 動画の報道 [secondary]: Mickey は邪悪な気配のある海藻を、Basil は Ursula が残した不気味な本のある隠し部屋を見つける。→ 開けられた lorebook が Ursula を封じた本だった可能性 [推論: r5]。",related=["character:ursula"])
