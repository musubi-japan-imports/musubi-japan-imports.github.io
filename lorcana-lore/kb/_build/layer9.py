# layer9: マップの指摘（相関表にあって kb に無い ID）への対応
ALIAS["character:illumineers"] = "concept:illumineer"
R6R = "raw/r6-characters/relationships.md"
NS = ["r6 相関表に登場する人物の最小エントリ（物語上の役割のみ）。根拠は r2/r6 の公式カード本文。"]
for (id,en,first,summ,rel,raw) in [
 ("character:milo-thatch","Milo Thatch","set:03-into-the-inklands","Set12 で Illumineer Amazu と遺跡を探検する [official: r6]。Set7 Undaunted Scholar: 地球儀を回して壁画を動かし座標を得る（Archazia の島の仕掛け）[official: r2]。",["character:amazu","location:archazias-island"],"raw/r6-characters/amazu.md"),
 ("character:tinker-bell","Tinker Bell","set:01-the-first-chapter","Set10: Venturo が妖精の粉は破れたロアブックのページに効かないと確かめる（Tinker Bell – Fancy Footwork）[official: r2]。Set14 で Cordelia の仲間のグリマー [official: r6]。",["character:venturo","character:cordelia","concept:lorebook"],"raw/r6-characters/cordelia.md"),
 ("character:alan-a-dale","Alan-a-Dale","set:05-shimmering-skies","Martin を歌う吟遊詩人役: Set5 \"a little ditty for our floodborn friends that we call 'Martin and the Flood.'\"、Set12 \"When the vine was loomin' large… Ol' Martin stood up, took charge\" [official: r2/r5/r6]。",["character:martin","event:the-flood","faction:the-vine"],"raw/r6-characters/martin.md"),
 ("character:arthur","Arthur (Wart)","set:01-the-first-chapter","Merlin の助手。Set14 Arthur – Novice Blacksmith に Merlin の言葉 \"You need a strong arm and a strong mind to craft these ink drops.\" [official: r2/r6]。",["character:merlin","concept:ink-drops"],"raw/r6-characters/merlin.md"),
 ("character:the-sultan","The Sultan","set:10-whispers-in-the-well","Set10 The Sultan – Playful Monarch: Curator が残した小物を自分の遊び道具にする（\"Never mind what the Curator intended these trinkets for…\"）。Curator の名が出る唯一のカード [official: r2/r5]。Palace Heist では Jafar の幻影 The Sultan – Spectral Ruler [official: r3]。",["character:the-curator","concept:illusion-glimmer"],"raw/r6-characters/the-curator.md"),
 ("character:hans","Hans","set:01-the-first-chapter","Gateway / Deep Trouble: クリストフの持ち物で Anna をおびき寄せ Ursula に届けようとする（Hans – Noble Scoundrel）[official: r2/r6]。",["event:anna-abduction","character:ursula"],"raw/r6-characters/ursula.md"),
]:
    e = get(id, en, "", "official", "", first)
    add(id, "r6-characters", raw, [GH], summary=summ, first=first, related=rel)
    add(id, "r6-characters", R6R)
    e["summary"] = e["summary"].lstrip("\n- "); e["notes"] = list(NS)
