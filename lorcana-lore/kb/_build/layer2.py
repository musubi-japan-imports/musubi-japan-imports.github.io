# layer2: r2-card-flavor + r4-community-ja を r3 ベースの E に統合する
import re, glob
RAWROOT = os.path.join(os.path.dirname(KB.rstrip("/")), "raw")
R2 = "raw/r2-card-flavor"; R4 = "raw/r4-community-ja"
R2RN = R2 + "/20261212-recurring-proper-nouns.md"
R4G = R4 + "/20261212-glossary-ja-en.md"; R4C = R4 + "/20261212-community-claims.md"; R4M = R4 + "/20261212-open-mysteries.md"
GH = "https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json"
GHJA = "https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/ja/full.json"
TT = "https://www.takaratomy.co.jp/products/disneylorcana/"

for e in E:
    e["rawrefs"] = [R + "/" + r for r in e["rawrefs"]]
    e["notes"] = [NOTE_UNVERIFIED]
    e["streams"] = {u: ["r3-media"] for u in e["sources"]}

IDX = {e["id"]: e for e in E}
ALIAS = {"concept:the-vine": "faction:the-vine", "media:illumineers-quest-deep-trouble": "media:iq-deep-trouble",
         "media:illumineers-quest-palace-heist": "media:iq-palace-heist", "event:ink-flood": "event:the-flood",
         "concept:chromicons": "concept:chromicon", "concept:edge-of-lorcana": "location:edge-of-lorcana",
         "set:q1-deep-trouble": "media:iq-deep-trouble", "set:q2-palace-heist": "media:iq-palace-heist",
         "set:q3-hunny-rescue": "media:iq-great-hunny-rescue", "media:illumineers-quest-hunny-rescue": "media:iq-great-hunny-rescue"}
canon = lambda i: ALIAS.get(i, i)

def get(id, en="", ja="", conf="official", summary="", first="", related=()):
    id = canon(id)
    if id not in IDX:
        ent(id, en, ja, conf, summary, "", list(related), [], first=first)
        e = E[-1]; e["notes"] = []; e["streams"] = {}
        IDX[id] = e
    return IDX[id]

def add(id, stream, raw, sources=(), summary=None, ja=None, conflicts=(), related=(), notes=(), first=None, conf=None, tl=None):
    e = get(id)
    if summary: e["summary"] = (e["summary"] + "\n- " if e["summary"] else "") + summary
    if ja is not None: e["ja"] = ja
    if conf: e["conf"] = conf
    if first and not e["first"]: e["first"] = first
    if tl: e["timeline"] = (e["timeline"] + "\n" if e["timeline"] else "") + tl
    for s in sources:
        if s not in e["sources"]: e["sources"].append(s)
        e["streams"].setdefault(s, [])
        if stream not in e["streams"][s]: e["streams"][s].append(stream)
    for c in conflicts:
        if c not in e["conflicts"]: e["conflicts"].append(c)
    for r in related:
        r = canon(r)
        if r != e["id"] and r not in e["related"]: e["related"].append(r)
    if raw not in e["rawrefs"]: e["rawrefs"].append(raw)
    for n in notes: e["notes"].append(n)
    return e

# ---------- r2: フレーバー項目の機械取り込み ----------
items = []
for f in sorted(glob.glob(os.path.join(RAWROOT, "r2-card-flavor", "20261212-*.md"))):
    if "recurring" in f: continue
    txt = open(f).read()
    m = re.search(r"（\[\[(set:[^\]]+)\]\]）", txt)
    if not m or "## 物語的に重要なフレーバーテキスト" not in txt: continue
    setid = canon(m.group(1))
    ms = re.search(r"^source(?:_en)?: (\S+)", txt, re.M); fsrc = ms.group(1) if ms else GH
    sec = txt.split("## 物語的に重要なフレーバーテキスト", 1)[1].split("\n## ", 1)[0]
    for blk in re.split(r"\n(?=- \*\*\[)", sec):
        m = re.match(r"- \*\*\[([ABC])\] (.+?)\*\* （([^）]*)）", blk.strip())
        if not m: continue
        it = {"rank": m.group(1), "card": m.group(2), "num": m.group(3), "setid": setid, "src": fsrc,
              "raw": R2 + "/" + os.path.basename(f)}
        for key, lab in (("en", "原文"), ("ja", "日本語公式訳"), ("sum", "要約")):
            mm = re.search(r"  - " + lab + r": (.*)", blk); it[key] = mm.group(1).strip() if mm else ""
        mm = re.search(r"  - エンティティ: (.*)", blk)
        it["ents"] = [canon(x) for x in re.findall(r"\[\[([a-z]+:[^\]]+)\]\]", mm.group(1))] if mm else []
        if it["rank"] in "AB": items.append(it)

# ---------- 新規エンティティ（r2 の索引ラベル + r4）----------
NEW = [
 ("character:hana","Hana","","official","Illumineer。著作『Hana's Herborium』（Whispers in the Well のカードで初出）。単身でインクランドの動植物を調べたとされる [secondary: r4]。Attack of the Vine! では Vine がロルカナのインクを吸い尽くす脅威を語る [official: r2 カード]。","set:10-whispers-in-the-well"),
 ("character:amazu","Amazu","","official","Illumineer（Wilds Unknown のカードで登場）。砂漠・遺跡、『Amazu's Inkcaster』[official: r2 カード]。","set:12-wilds-unknown"),
 ("character:merlin","Merlin","","official","Shimmering Skies: 倒壊したイルミナの塔の破片に打たれ Chromicons の幻視を見る。Venturo が彼を捜索隊のリーダーに送り出す [official: タカラトミー story「発見の幻視」/ disneylorcana.com story/merlin、r4 検索抜粋経由]。","set:05-shimmering-skies"),
 ("character:minnie-mouse","Minnie Mouse","","official","Ursula's Return: 入り江で海藻に絡まれ囚われる [official: タカラトミー story/ursulas-return/storm、r4 検索抜粋経由]。","set:04-ursulas-return"),
 ("character:belle","Belle","","official","Ursula's Return: 癒やしの薔薇を探す。薔薇は洪水で大イルミナからインクランド奥地へ運ばれていた [official: タカラトミー story/ursulas-return/belle、r4 検索抜粋経由]。ミックスインクが変化をもたらす [official: r2 カード]。","set:04-ursulas-return"),
 ("character:basil","Basil","","official","Shimmering Skies でジャファーに催眠をかけられ、壊れた王冠探しに使われる。Archazia's Island で「王冠の最後の欠片！ジャファーが喜ぶ」[official: r2 カード]。","set:02-rise-of-the-floodborn"),
 ("character:hades","Hades","","official","Ursula の計画に裏で便乗し、Attack of the Vine! では Vine を利用しようとする [official: r2 カード要約]。",""),
 ("character:mickey-mouse","Mickey Mouse","","official","r2 がフレーバーで物語言及を確認したカード 3 件（set3, gateway, set13）。Great Hunny Rescue に \"Mickey Mouse - Rescued from the Entrance\" [secondary: r3]。",""),
 ("character:elsa","Elsa","","official","グリマーは魔法のインクで「再創造」されロルカナに来た、とする Elsa プロモのフレーバー [official: r2]。Winterspell で Vine を凍らせようとし、終わらない吹雪を招いたとされる [secondary: r4]。",""),
 ("character:judy-hopps","Judy Hopps","","official","Rise of the Floodborn のフレーバーで「鍵のかかったロアブック」に言及（Fabled で再録、文言差あり）[official: r2]。","set:02-rise-of-the-floodborn"),
 ("character:queen-of-hearts","Queen of Hearts","","official","洪水でロアが流出した件、インクランドでの領土拡大に関わるフレーバー [official: r2]。",""),
 ("character:mirabel-madrigal","Mirabel Madrigal","","official","Ursula's Return でマドリガル家の予言の欠片探し [official: r2]。","set:04-ursulas-return"),
 ("character:maleficent","Maleficent","","official","Attack of the Vine! のフレーバーで Vine 関連の言及 [official: r2]。",""),
 ("character:mr-smee","Mr. Smee","","official","Azurite Sea の公式日本語 story はスミーの企みを含む海賊の章 [official: タカラトミー story/azurite-sea、r4 検索抜粋経由]。","set:06-azurite-sea"),
 ("location:lorcana","Lorcana","ロルカナ","official","世界の名。\"an enchanted realm of imagination in a distant dimension\"（Player's Guide）。日本語ルールマニュアル「不思議の世界「ロルカナ」へようこそ。」[official: r4]。Wilds Unknown では Vine に覆われ世界が「大きくなった」[official: r2]。","set:01-the-first-chapter"),
 ("location:inklands","Inklands","インクランド","official","大イルミナの外に広がる地。洪水で流出したロアを求めてグリマーとヴィランが探索する（Into the Inklands）[official: r2/r4]。","set:01-the-first-chapter"),
 ("location:azurite-sea","Azurite Sea","アズライト海（r2 訳、公式訳未確認）","official","Shimmering Skies〜Azurite Sea の海。フクロウ（Archazia）が王冠の片割れを持ってこの海を越えた痕跡 [official: r2]。","set:05-shimmering-skies"),
 ("location:inkwell-caverns","Inkwell Caverns","","official","Whispers in the Well の洞窟。『Hana's Herborium』に「薬草を集める時は注意。誰が見ているかわからない」[official: r2]。","set:10-whispers-in-the-well"),
 ("location:mysterious-ruins","Mysterious Ruins","","official","Whispers in the Well のフレーバーに登場する遺跡 [official: r2]。","set:10-whispers-in-the-well"),
 ("location:hall-of-lorcana","Hall of Lorcana","","official","カード（set3 Gizmosuit、Deep Trouble Magic Broom）に登場。公式短編 \"The Roar of Rushing Ink\" の別名とも [secondary: r3]。","set:03-into-the-inklands"),
 ("location:remote-inklands","Remote Inklands (desert ruins)","","official","Wilds Unknown のフレーバーに出る辺境インクランドの砂漠遺跡 [official: r2]。","set:12-wilds-unknown"),
 ("location:ring-of-stones","Ring of Stones","","official","Attack of the Vine! のロケーション。Vine に奪われる [official: r2]。","set:13-attack-of-the-vine"),
 ("location:beasts-castle","Beast's Castle","","official","Attack of the Vine! で Vine に覆われる城として登場 [official: r2]。","set:13-attack-of-the-vine"),
 ("location:edge-of-lorcana","Edge of Lorcana","","official","ロルカナの果て。謎の建造物（Prince Eric, set3）、Reign of Jafar 期の「暗い虚無」（Ludwig Von Drake, Palace Heist）[official: r2]。","set:03-into-the-inklands"),
 ("concept:ink","Ink","インク","official","グリマーを生み出す魔法の物質。6 色（アンバー / アメジスト / エメラルド / ルビー / サファイア / スティール）[official: r4]。","set:01-the-first-chapter"),
 ("concept:ink-colors","Ink colors (six)","アンバー / アメジスト / エメラルド / ルビー / サファイア / スティール","official","6 色のインク。日本語公式は Steel=「スティール」[official: r4]。Chromicon の銘文: Amber『弱き者を慰めよ』, Amethyst『力のために力を求めるな』, Emerald『変化の風を信じよ』, Ruby『恐れを置いていけ』, Sapphire『知識は永遠』, Steel『意志強き者、戦いに強し』（r2 の日本語要約）[official]。","set:01-the-first-chapter"),
 ("concept:chromicon","Chromicons","（章題「神秘の秘宝」、カタカナ表記未確認）","official","インク 6 色に結びついた 6 つの秘宝。崩れ始めた大イルミナを修復するために集める（Shimmering Skies）。Martin はそれがより大きな謎の一部にすぎないと気づく [official: r2 カード / r4 タカラトミー story]。","set:05-shimmering-skies"),
 ("concept:coil","Coils","","official","インク色別の装具。Archazia's Island で Martin・Shanzay・Venturo が装着し、癒し・神秘の力などを得る [official: r2]。Hexwell で作られた道具の一つとされる [secondary: r4]。","set:07-archazias-island"),
 ("concept:mixed-ink","Mixed ink","","official","混ざり合ったインク。変化をもたらし（Belle, set4）、ヒロにも難問（set7）、Vine はミックスインクに満ちている（set11）[official: r2]。洪水は 6 色すべてが混ざったインクだった [official: r4]。","set:04-ursulas-return"),
 ("concept:hexwell","Hexwell","","official","力の源泉。\"The Hexwell surged with pure creative energy, fusing the crown's pieces\"（Restoring the Crown, set7）[official: r2]。Illumineer が Hexwell Crown やコイルを作った魔法の炉とされる [secondary: r4]。","set:07-archazias-island"),
 ("concept:whisper","Whispers","","official","大イルミナの放棄された研究室などに現れる、不完全で幽霊のようなグリマー（Whispers in the Well）[official: r2]。","set:10-whispers-in-the-well"),
 ("concept:vine-replica","Vine replicas (\"Created by the Vine\")","","official","Vine が生み出すグリマーの複製（Attack of the Vine!）[official: r2]。","set:13-attack-of-the-vine"),
 ("concept:vineling","Vineling","","official","Vine から生まれる存在（Attack of the Vine!）[official: r2]。","set:13-attack-of-the-vine"),
 ("concept:prophecy","Madrigal prophecy","","official","Ursula's Return でマドリガル家の予言の欠片を探す [official: r2]。","set:04-ursulas-return"),
 ("concept:sorcerers-spellbook","The Sorcerer's Spellbook","","official","洪水で流出したロアの一つ（Queen of Hearts フレーバー）。Illumineer と関係する呪文書 [official: r2]。","set:02-rise-of-the-floodborn"),
 ("concept:triton-trident","Triton's trident","","official","Ursula が Hexwell Crown とともに狙う（set4 Flotsam/Jetsam/Ursula's Plan）[official: r2]。洪水で流された大事なロアの一つ [r4、要原文確認]。","set:04-ursulas-return"),
 ("concept:thought-scrolls","Thought scrolls","","official","Archazia の思考の巻物（Baymax, Jasmine のフレーバー）[official: r2]。","set:07-archazias-island"),
 ("concept:inkrunner","Inkrunner","","official","インクランド探索に使われる乗り物/道具（Orville, Alistair Krei のフレーバー、アイテム名）[official: r2]。","set:03-into-the-inklands"),
 ("concept:ink-amplifier","Ink Amplifier","","official","Whispers in the Well のアイテム [official: r2]。","set:10-whispers-in-the-well"),
 ("concept:story-star","Story Star","ストーリー・スター","official","ディズニーの物語の断片（日本語ルールマニュアル）。Curator はストーリー・スターの力で物語を集め再構築しようとした。グリマー召喚は本（lorebook）の上にインクキャスターを掲げ、インクとストーリー・スターの光で行う [official: r4]。","set:01-the-first-chapter"),
 ("media:hanas-herborium","Hana's Herborium","","official","Illumineer Hana の著作（フィールドジャーナル）。第 6 章に植物の記述、図書館の唯一の蔵書は貸出中（Whispers in the Well のカード）[official: r2]。公式商品として実在するかは未確認 [r4]。","set:10-whispers-in-the-well"),
 ("event:the-flood","The Flood (ink flood)","（インクの）洪水 / フラッド","official","鍵のかかった lorebook が開かれ、大イルミナが損傷、6 色すべてが混ざったインクの洪水が発生し、触れたグリマーが Floodborn に変わった [official: r4 — disneylorcana.com story/roar, s2-announcement, タカラトミー story]。2026 年の公式記事は \"mistakenly flooded through the halls of the Great Illuminary\" と表現 [official]。ロア（ピーター・パンの短剣、呪文書など）が流出 [official: r2]。洪水の中で Venturo が足をすくわれる [official: タカラトミー]。","set:02-rise-of-the-floodborn"),
 ("set:g1-gateway","Gateway","","official","入門製品（r2 の set:g1-gateway）。フレーバーに大イルミナ・ロア・洪水への言及 [official: r2]。",""),
]
for (id,en,ja,conf,summ,first) in NEW:
    raw = R2RN if ("r2" in summ) else R4C
    e = get(id, en, ja, conf, "", first)
    e["en"] = e["en"] or en
    add(id, "r2-card-flavor" if "r2" in summ else "r4-community-ja", raw, summary=summ, ja=ja or e["ja"], first=first)
    if "r4" in summ: add(id, "r4-community-ja", R4C)
    if "r3" in summ and "r3" not in "".join(e["rawrefs"]): e["rawrefs"].append(R+"/media-catalog.md")
    e["summary"] = e["summary"].lstrip("\n- ")
    if any("r4" in r for r in e["rawrefs"]): e["notes"] = ["r4-community-ja は検索抜粋経由（ページ本文未確認）。"]

# ---------- r4: 公式和名・既存エンティティへの追記 ----------
SETJA = {"set:01-the-first-chapter":("THE FIRST CHAPTER 物語のはじまり","2025-01-25",[TT+"story/the-first-chapter/","https://snkrdunk.com/articles/26769/"],"partial"),
 "set:02-rise-of-the-floodborn":("フラッドボーンの渾沌","2025-03-22",[TT+"story/rise-of-the-floodborn/","https://dengekionline.com/article/202504/38812"],"partial"),
 "set:03-into-the-inklands":("インクランド探訪","2025-05-17",["https://dengekionline.com/article/202504/38812","https://premium.gamepedia.jp/toreca/archives/7119"],"none"),
 "set:04-ursulas-return":("逆襲のアースラ","2025-07-12",[TT+"story/ursulas-return/","https://www.disney.co.jp/store/news/information/if20250708_101"],"partial"),
 "set:05-shimmering-skies":("星々の輝き","2025-09-06",["https://x.com/DisneyLOR_JP/status/1928768890185855141","https://lorcanalab.com/ch5-info/"],"partial"),
 "set:06-azurite-sea":("大いなるアズライト","2025-10-31",[TT+"story/azurite-sea/","https://dengekionline.com/article/202509/52921","https://gamebiz.jp/news/413719"],"partial"),
 "set:07-archazias-island":("アーケイジアと魔法の島","2025-12-27",["https://x.com/DisneyLOR_JP/status/1997939206060912887","https://cuberoomblog.com/lorcana-archazias-island-info/"],None),
 "set:08-reign-of-jafar":("ジャファーの王権","2026-02-21",["https://disneylorcana.jp/card/7443/","https://uribimog.com/disney-lorcana-reign-of-jafar/"],None),
 "set:09-fabled":("FABLED 物語のおもいで","2025-12-27〜（特別プロモーションパック vol.1 は第7弾 BOX 同梱）",["https://x.com/DisneyLOR_JP/status/1974768382106009868",TT+"news/column/48104/"],None),
 "set:10-whispers-in-the-well":("","（単独発売なし。キュレーターズ・ライブラリー枠で収録）",["https://lorcanalab.com/article-25/","https://www.family-and-disney.fun/14th_hyperiacity_curators/"],None),
 "set:11-winterspell":("","（単独発売なし。キュレーターズ・ライブラリー枠で収録）",["https://lorcanalab.com/article-25/","https://www.family-and-disney.fun/14th_hyperiacity_curators/"],None),
 "set:12-wilds-unknown":("WILDS UNKNOWN 未知なる彼方へ！","2026-05-08（英語版と同時）",["https://takaratomymall.jp/shop/g/g8202610207543/","https://x.com/DisneyLOR_JP/status/2046514287456436327","https://www.gamer.ne.jp/news/202604160017/"],None),
 "set:13-attack-of-the-vine":("ヴァインズ・アタック!","2026-07-17",["https://premium.gamepedia.jp/toreca/archives/26066","https://snkrdunk.com/en/magazine/2026/07/24/disney-lorcana-attack-of-the-vines-japanese-price-guide-iconic-rares-top-hits-secondary-market-values/"],None),
 "set:14-hyperia-city":("ハイペリアシティ","2026-10-16",["https://takaratomymall.jp/shop/g/g4904810093602/","https://toyget.com/maker/takara-tomy/195291/"],None)}
for sid,(ja,d,src,story) in SETJA.items():
    e = add(sid,"r4-community-ja",R4G,src,summary=f"日本語版（タカラトミー）: 「{ja or '—'}」 発売 {d} [r4]。",ja=(ja or IDX[sid]["ja"]))
    e["extra"].setdefault("release",{})
    if isinstance(e["extra"]["release"],dict): e["extra"]["release"]["ja"]=d
    cov=e["extra"]["coverage"]; cov["ja_names"]="partial" if ja else "none"
    if story: cov["official_story"]=story
add("set:13-attack-of-the-vine","r4-community-ja",R4G,["https://takaratomymall.jp/shop/c/cLorcana/"],conflicts=["日本語版発売日: 2026-07-17（複数の二次情報）/ タカラトミーモール一覧の「2026年11月24日から順次お届け」（再販配送日と推定）"])
add("set:14-hyperia-city","r4-community-ja",R4G,["https://www.disneylorcana.com/en-GB/product/hyperia-city"],conflicts=["和名: 一部販売ページで「ハイベリアシティ」と誤記。公式は「ハイペリアシティ」"],summary="日本語版カード番号は英語版のセット番号（14）を使う。日本での発売順は 11 番目 [secondary: lorcanalab]。")
add("set:01-the-first-chapter","r2-card-flavor",R2+"/20261212-01-the-first-chapter.md",conflicts=["Lantern（set1 #33 / Gateway 再録）: 英語フレーバー \"Lanterns fill the sky on one special night…\" に対し日本語版はラプンツェルの台詞『この光は…毎年私の誕生日に現れるのよ…』。日本語版独自フレーバーの可能性（要現物確認）"])
add("set:09-fabled","r4-community-ja",R4G,conflicts=[],summary="日本語版では通常ブースターでなく特別プロモーションパック vol.1/vol.2 として展開 [official: 公式 X / コラム]。")
for sid in ("set:10-whispers-in-the-well","set:11-winterspell"):
    add(sid,"r4-community-ja",R4G,summary="英語版 Set9–11 は日本語版では通常ブースターとしてスキップ [official: タカラトミー news 66614]。")
add("set:12-wilds-unknown","r4-community-ja",R4G,[TT+"news/other/66614/"],summary="日本限定「ここからはじまる！スタートデッキ 家族のきずな / 氷上の大冒険！」も同日発売 [official X]。")

# 既存エンティティへ
add("location:great-illuminary","r4-community-ja",R4G,[TT+"story/","https://disneylorcana.jp/story/29/",TT+"story/shimmering-skies/merlin/","https://www.si.com/esports/lorcana/disney-lorcana-set-2-leaked-name-the-rise-of-the-floodborn"],ja="大イルミナ",
    summary="日本語公式（タカラトミー）は「大イルミナ」。「大イルミナ、それは物語のはじまりの場所！」。塔は「イルミナの塔」（Shimmering Skies で倒壊）[official: r4]。プレイヤーは想像力ゆえにここへ召喚され Illumineer になる [official: r4]。\n- 「巨大な物語の鍛冶場」かつロアの保管庫。Shimmering Skies で崩れ始め、Chromicons で修復を図る。Whispers in the Well では放棄された研究室、Winterspell では凍結が及ぶ [official: r2 カード]。\n- [secondary] Curator が建て、機械仕掛けで物語の保管庫（図書館）として機能させた（mushureport / thegamer）。",
    conflicts=["日本語表記: タカラトミー公式「大イルミナ」/ disneylorcana.jp（運営者未確認）「グレート・イルミナリー」","Set2 リーク記事の \"Great Illusionary\" は誤記"],related=["concept:chromicon","concept:whisper","event:the-flood","location:inklands"])
add("location:great-illuminary","r2-card-flavor",R2RN,[GH])
add("concept:illumineer","r4-community-ja",R4G,["https://www.takaratomy.co.jp/products/disneylorcana/common/pdf/rulemanual_aa.pdf","https://wiki.mushureport.com/wiki/Illumineer","https://lorcana.fandom.com/wiki/Illumineers_(In-Universe)"],
    summary="日本語ルールマニュアル「あなたはインクを操る魔法使い「イルミニア」の一人」[official: r4]。\n- [secondary] Curator の弟子が Illumineer と名付けられた。何「時代」も後に Curator と最初の Illumineers は姿を消した（理由不明）。\n- 作中に登場する個別の Illumineer: Venturo, Martin, Shanzay, Hana, Amazu, Rayyan（過去）、Archazia（第一世代とされる, secondary）。",
    related=["character:venturo","character:martin","character:shanzay","character:hana","character:amazu","concept:story-star"])
add("concept:glimmer","r4-community-ja",R4G,["https://www.takaratomy.co.jp/products/disneylorcana/common/pdf/rulemanual_aa.pdf"],conf="official",
    summary="日本語ルールマニュアル「グリマーと呼ばれるディズニーのキャラクターやアイテムを召喚し」[official: r4]。グリマーは魔法のインクで「再創造」されロルカナに来る。倒されると「ロアブックに追放」される（Glimmer vs Glimmer）[official: r2]。")
add("concept:lore","r4-community-ja",R4G,["https://www.takaratomy.co.jp/products/disneylorcana/common/pdf/rulemanual_aa.pdf"],summary="ゲーム上の点数（20 点で勝利）でもある [official: r4]。物語上はロアの欠片・宝物で、洪水で流出したものをグリマーやヴィランが探す [official: r2]。")
add("concept:floodborn","r4-community-ja",R4C,["https://disneylorcana.com/en-US/story/roar","https://www.disneylorcana.com/en-US/news/s2-announcement","https://www.disneylorcana.com/en-US/news/2026/06/flood-ink-evolved",TT+"story/rise-of-the-floodborn/"],ja="フラッドボーン",
    summary="洪水（6 色すべてが混ざったインク）に触れたグリマーが Floodborn に変わった [official: r4]。",conflicts=["起源: 公式は大イルミナの洪水 / ファン説「製図板にインクがこぼれて生まれた」[community]（公式と矛盾）"],related=["event:the-flood"])
add("concept:inkcaster","r4-community-ja",R4C,[TT+"story/the-first-chapter/"],ja="インクキャスター",
    summary="グリマー召喚の道具。本（lorebook）の上に掲げ、インクとストーリー・スターの光でキャラが飛び出す。タカラトミー story「それはインクキャスターだ。」[official: r4]。カード: Enigmatic Inkcaster（主のいない部屋の、set10）、Mystical Inkcaster（set11）、Amazu's Inkcaster（set12）[official: r2]。",related=["concept:story-star","concept:lorebook","character:amazu"])
IDX["concept:inkcaster"]["conflicts"]=[]
add("concept:lorebook","r4-community-ja",R4M,summary="Whispers in the Well では破られたロアブックのページが見つかる [official: r2]。誰が lorebook を作り/封印し、ページを破ったのかは未解決。Elisa Maza のカード \"Remember, we're looking for clues to who tore up the lorebook pages.\" [community 経由、原文未確認]。",
    conflicts=["Judy Hopps のフレーバー: set2 \"that locked lorebook\" / set9 再録 \"the locked lorebook\"（意味差なし）"])
add("concept:hexwell-crown","r2-card-flavor",R2RN,[GH],summary="カードの流れ [official: r2]: Ursula が狙う（set4）→ 割れて Half Hexwell Crown に → Jafar が Basil を催眠して追う（set5）→ フクロウ（Archazia）がアズライト海を越えて片割れを持ち去る（set6）→ Hexwell の力で復元、Jafar 戴冠「ヘックスウェル・クラウンがついに我が物に」（set7）。\n- [secondary: r4] Ursula 敗北後に砕け、Archazia が片割れを持ち帰った。宴の後に半分が盗まれ、Jafar は Archazia の宮殿で王冠を再鍛造した（mushureport / tvtropes、公式未確認）。",related=["character:ursula","character:archazia","character:basil","concept:hexwell"])
add("concept:entangled-glimmer","r2-card-flavor",R2RN,[GH],summary="Ursula がグリマーを「絡め取る」（Mulan, John Silver, Minnie Mouse のフレーバー）[official: r2]。")
add("faction:the-vine","r2-card-flavor",R2RN,[GH],summary="カード上の出現は Winterspell から（vine 言及: set11:8, set12:15, set13:45）[official: r2]。ミックスインクに満ちた巨大な蔓。凍結呪文が裏目に出る（set11）→ ロルカナを覆う（set12）→ 洪水のインクを吸い、ロルカナのインクを吸い尽くす脅威（Hana）、グリマーの複製・vineling を生み、城やストーンサークルを奪う（set13）[official: r2]。\n- [secondary: r4] Whispers in the Well で侵略的なインクウェル植物として露見。Winterspell で Elsa が凍らせようとして魔法が衝突、終わらない吹雪が起きたが Vine は霜の下で繁茂。The Card Table は Set10–13 を \"Arc III: Whispers and the Vine\" とまとめる。",
    conflicts=["初出: r4 の二次情報は Whispers in the Well（Set10）で露見とするが、r2 のカード言及は Set11 から（Set10 カードには vine 語なし）"],related=["concept:vine-replica","concept:vineling","concept:mixed-ink","character:hana","character:hades","set:11-winterspell","set:12-wilds-unknown"])
add("faction:the-vine","r4-community-ja",R4C,["https://cinemarascals.com/unraveling-the-ink-the-epic-narrative-arc-and-evolution-of-disney-lorcana/","https://www.gamesradar.com/tabletop-gaming/everything-you-need-to-know-about-disney-lorcana-winterspell/","https://thecardtable.gg/lore/","https://tvtropes.org/pmwiki/pmwiki.php/TabletopGame/DisneyLorcana"])
IDX["faction:the-vine"]["first"]="set:11-winterspell"
add("character:ursula","r2-card-flavor",R2RN,[GH],summary="「計画のため」最強のロアを求め（set3）、Hexwell Crown と Triton の三叉槍を狙い、グリマーを絡め取る（set4）[official: r2]。",related=["concept:triton-trident","concept:hexwell-crown","character:hades"])
IDX["character:ursula"]["extra"]["motivation"]={"summary":"Lorcana の支配（そのために Hexwell Crown・Triton の三叉槍・最強のロアを求める）","source":"https://www.disneylorcana.com/en-US/product/deep-trouble ; "+GH,"confidence":"official"}
add("character:jafar","r2-card-flavor",R2RN,[GH],summary="Basil を催眠し壊れた王冠を追う（set5）→ 片割れを追う（set6）→ 戴冠「ロルカナのいかなる力も我に抗えぬ！」（set7）→ 幻影・金庫にロアを隠す（set8）[official: r2]。",related=["character:basil"])
IDX["character:jafar"]["conf"]="official"
IDX["character:jafar"]["extra"]["motivation"]={"summary":"Hexwell Crown による絶対的な力（\"no force in Lorcana can stand against me\"）","source":GH+" (set7 Jafar – Newly Crowned)","confidence":"official"}
add("character:archazia","r2-card-flavor",R2RN,[GH],ja="アーケイジア",
    summary="カード上の Archazia は**巨大なフクロウ**（\"Archazia was fun, even if she was a giant owl.\" Toulouse, set7）。図書館・思考の巻物・罠・花壇を持ち、魔法の糸や宝石の首輪など多くの驚異を作った。フクロウがアズライト海を越えて王冠の片割れを持ち去った痕跡（set6）[official: r2]。\n- [secondary: r4] Curator の下にいた第一世代の Illumineer。Ursula 敗北後に砕けた Hexwell Crown の片割れを持ち帰った（mushureport wiki）。",
    conflicts=["正体: 公式カード=巨大なフクロウ（she）/ 二次（mushureport）=第一世代 Illumineer。両立する可能性あり（Illumineer がフクロウの姿）だが未確認","r2 の索引ラベル「巨大フクロウの創造者」は不正確の可能性（カードは Archazia 自身を giant owl と書く）"],related=["concept:thought-scrolls","location:azurite-sea","concept:hexwell-crown"])
add("character:archazia","r4-community-ja",R4C,["https://wiki.mushureport.com/wiki/Archazia"])
add("character:martin","r2-card-flavor",R2RN,[GH],ja="マーティン",
    summary="Archazia's Island で Amber/Emerald の Coil を装着（癒しのエネルギー）[official: r2]。Shimmering Skies で Chromicons がより大きな謎の一部にすぎないと気づく [official: r4]。Venturo とは以前からの友人とされる [secondary: r4]。\n- Alan-a-Dale（set5）が \"our floodborn friends\" へ歌う「Martin and the Flood」に登場 [official: r2]。",
    conflicts=["r2 は Martin を「フラッドボーン」と分類したが、根拠は Alan-a-Dale のフレーバー（Floodborn の友に贈る歌の題名）のみ。r3/r4 の公式資料では Martin は lorebook を開けた Illumineer。保管側は Illumineer として扱い、r2 の分類は解釈ゆれとして記録"],related=["concept:coil","character:venturo","concept:chromicon"])
add("character:martin","r4-community-ja",R4G,[TT+"story/shimmering-skies/chromicons/"])
add("character:venturo","r4-community-ja",R4G,[TT+"story/rise-of-the-floodborn/","https://wiki.mushureport.com/wiki/Lorcana_Storylore","https://lorcana.fandom.com/wiki/Venturo_(Illumineer)"],ja="ヴェンチュロ",conf="official",
    summary="Illumineer。洪水の中で足をすくわれる（タカラトミー story）[official: r4]。Shimmering Skies で Merlin を捜索隊のリーダーに送り出す [official: r4]。技術系の背景、Martin と旧友 [secondary]。\n- カード初出は Into the Inklands の Aurelian Gyrosensor「こいつは失われたロアの在処を指し示してくれる。ただし足下は自分で注意しろ」（日本語公式訳）。Ruby Coil（set7）、ジャファーの幻影対策にスカラベを再調整（set8）、破れたロアブックのページを調査（set10）[official: r2]。",
    conflicts=["日本語表記: タカラトミー「ヴェンチュロ」/ disneylorcana.jp「ヴェンチューロ」"],related=["character:merlin","concept:coil","concept:lorebook"],first="set:02-rise-of-the-floodborn")
IDX["character:venturo"]["conflicts"]=[c for c in IDX["character:venturo"]["conflicts"] if c!="公式での確認なし"]
add("character:venturo","r2-card-flavor",R2RN,[GH])
add("character:shanzay","r4-community-ja",R4G,[TT+"story/","https://disneylorcana.jp/story/29/"],ja="シャンザイ",
    summary="Illumineer。タカラトミー story「マーティンはのんびりとヴェンチュロのテントへ向かい、シャンザイはその場にひとり残された」[official: r4]。\n- カード: Amethyst/Steel Coil（set7）、Archazia と会話（Heihei, set7）、Enigmatic/Mystical Inkcaster（set10/11）、凍結呪文が裏目に出て大イルミナまで凍る（Winterspell, set11）、Petrify / Aladdin（set13）[official: r2]。",
    conflicts=["日本語表記: タカラトミー「シャンザイ」/ disneylorcana.jp「シャンサイ」/ r2 の独自音写「シャンゼイ」（公式訳ではない）","英語綴り: Shanzay / Shayzan（community 報告）"],related=["character:martin","character:venturo","character:archazia","concept:coil","set:11-winterspell"],first="set:07-archazias-island")
IDX["character:shanzay"]["conflicts"]=[c for c in IDX["character:shanzay"]["conflicts"] if not c.startswith("ファン記事の「Shayzan」")]
add("character:shanzay","r2-card-flavor",R2RN,[GH])
add("character:the-curator","r4-community-ja",R4C,["https://takaratomy.co.jp/products/disneylorcana/common/pdf/rulemanual_ss.pdf","https://wiki.mushureport.com/wiki/Illumineer","https://www.thegamer.com/the-disney-lorcana-story-so-far-explained/","https://lorcana.fandom.com/wiki/Illumineers_(In-Universe)"],ja="キュレーター",
    summary="日本語ルールマニュアル: キュレーターが世界を作り、ストーリー・スターの力で物語を集め再構築しようとした [official: r4]。Whispers in the Well のカードで「キュレーターが意図した小物」に言及（The Sultan）[official: r2]。\n- [secondary] 大イルミナを建て、弟子を Illumineer と名付けた。何時代も後に最初の Illumineers とともに姿を消した（理由不明）。",
    conflicts=["性格付け: mushureport「物語の断片に最初に手を伸ばした者」/ thegamer「ほとんど何もわかっていない謎の魔術師」","正体・過去・失踪理由は未解決（r4 open mysteries #1, #2）"],related=["concept:story-star","set:10-whispers-in-the-well"])
add("character:the-curator","r2-card-flavor",R2RN,[GH])
add("event:d23-2026-lorcana-panel","r4-community-ja",R4C,["https://www.thegamer.com/disney-lorcana-narrative-lead-interview-lore-story-reveal/"])
add("location:hyperia-city","r4-community-ja",R4C,["https://www.disneylorcana.com/en-GB/product/hyperia-city","https://lorcanacollectors.com/lorcana-sets-release-order/"],ja="ハイペリアシティ",summary="Coco が初登場（Remember Me）[official]。ここで新たな大きな謎が始まり 2027 年まで続くという予想 [community]。")
add("media:iq-palace-heist","r4-community-ja",R4C,["https://screenrant.com/disney-lorcana-illumineers-quest-palace-heist-jafars-story/","https://www.disneylorcana.com/en-GB/story/missing-piece-an-epilogue"],summary="公式エピローグ \"Missing Piece: An Epilogue\" あり [official: r4、本文未確認]。")
add("media:ja-edition","r4-community-ja",R4G,["https://www.disney.co.jp/shopping/itemnews/20240911_01",TT+"news/other/20909/"],summary="2024-08-29 プレスリリースで発表（東京おもちゃショー2024）。公式サイト "+TT+"、公式 X @DisneyLOR_JP。日本語版はローテーションを英語版に追いつくまで実施しない [secondary]。セット別の和名・発売日は各 set エンティティ参照。")

exec(open(os.path.join(os.path.dirname(__file__),'layer3.py')).read())
exec(open(os.path.join(os.path.dirname(__file__),'layer4.py')).read())
exec(open(os.path.join(os.path.dirname(__file__),'layer5.py')).read())
exec(open(os.path.join(os.path.dirname(__file__),'layer6.py')).read())
exec(open(os.path.join(os.path.dirname(__file__),'layer9.py')).read())
exec(open(os.path.join(os.path.dirname(__file__),'layer7.py')).read())
exec(open(os.path.join(os.path.dirname(__file__),'layer8.py')).read())
exec(open(os.path.join(os.path.dirname(__file__),'layer10.py')).read())
# ---------- r2 フレーバー割当 ----------
for it in items:
    targets = set(it["ents"]) | {it["setid"]}
    for t in targets:
        if t not in IDX: continue
        e = IDX[t]
        e.setdefault("flavor_items", []).append(it)
        if it["raw"] not in e["rawrefs"]: e["rawrefs"].append(it["raw"])
        if it["src"] not in e["sources"]: e["sources"].append(it["src"]); e["streams"][it["src"]]=["r2-card-flavor"]
        if it.get("ja") and GHJA not in e["sources"]: e["sources"].append(GHJA); e["streams"][GHJA]=["r2-card-flavor"]
for e in E:
    if e.get("flavor_items"): e["flavor_items"].sort(key=lambda x:(x["rank"], x["setid"]))
    if e["id"].startswith("set:") and e["id"][4:6].isdigit() and int(e["id"][4:6])<=14:
        e["extra"]["coverage"]["flavor_text"]="done"
    if any("r2-card-flavor" in r for r in e["rawrefs"]) and not any("r3-media" in r or "r4-" in r for r in e["rawrefs"]):
        e["notes"] = ["r2-card-flavor は公式アプリのカードカタログ（GitHub ミラー, 2026-07-12 スナップショット）から取得。"]
    elif any("r2-card-flavor" in r for r in e["rawrefs"]):
        e["notes"].append("r2-card-flavor（カード本文）は公式カタログ由来で本文確認済み。")
    if e["id"].startswith("character:") and "motivation" not in e["extra"]:
        e["extra"]["motivation"]={"summary":"","source":"","confidence":""}; e["extra"]["flavor"]=[]
# release を dict で出すための整形
for e in E:
    r=e["extra"].get("release")
    if isinstance(r,dict): e["extra"]["release"]="{"+", ".join(f'{k}: "{v}"' for k,v in sorted(r.items()))+"}"
