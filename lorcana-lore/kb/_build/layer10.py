# layer10: r1 4f9d551（Wave 3 ラウンド完了: round2-open-questions, qa-log, wave3-official-checks）
W = "https://disneylorcana.com/en/"
R1O = R1 + "/20261212-round2-open-questions.md"; R1Q = R1 + "/20261212-qa-log.md"; R1W = R1 + "/20261214-wave3-official-checks.md"
NW = "r1 Wave3: 公式 WP 全文（posts 176 / pages 58）の grep と検索 API による確認。"
def drop(id, prefix):
    e = IDX[id]; e["conflicts"] = [c for c in e["conflicts"] if not c.startswith(prefix)]
# 決着
drop("set:12-wilds-unknown", "Sulley")
add("set:12-wilds-unknown","r1-official-story",R1O,[W+"news/2026/01/2026-01-winterspell-press-release/"],notes=["解決: Sulley（Monsters, Inc.）のデビューは Attack of the Vine!（Winterspell プレスリリース 2026-01-20 とプレリリースガイド 2026-07-14）。"])
add("set:13-attack-of-the-vine","r1-official-story",R1O,summary="Monsters, Inc.（Mike Wazowski, James P. Sullivan）のデビューセット [official: r1]。",notes=["Enchanted 様式名: Senior Art Director のインタビュー（2026-07-02）は \"Cinemagic\"、外部キャスター寄稿（2026-07-30）は \"Cinemayhem\"。未決着（アートディレクターの発言を優先するなら Cinemagic）。"])
drop("set:11-winterspell", "発売時期")
add("set:11-winterspell","r1-official-story",R1O,notes=["解決: Q1 2026（2026-02-20 一般発売）。2025-08-01 記事冒頭の \"Q2 2026\" は誤記。"])
drop("set:06-azurite-sea", "英語版一般発売日")
add("set:06-azurite-sea","r1-official-story",R1O,[W+"product-archive/",W+"product/azurite-sea/"],conflicts=["英語版一般発売日: 11-25 が多数（製品ページ \"Everywhere: 11/25/24\"・プロダクトアーカイブ）/ 発売前の告知記事（2024-11-13）だけ 11-27"])
IDX["set:06-azurite-sea"]["extra"]["release"]["en"]="先行 2024-11-15 / 一般 2024-11-25（告知記事は 11-27）"
add("set:08-reign-of-jafar","r1-official-story",R1O,[W+"product-archive/"])
IDX["set:08-reign-of-jafar"]["extra"]["release"]["en"]="先行 2025-05-30 / 一般 2025-06-06（プロダクトアーカイブは 06-05）"
add("set:04-ursulas-return","r1-official-story",R1O,[W+"product-archive/"],notes=["プロダクトアーカイブの Ursula's Return は 2024-05-17（ホビー店の日）で、他セット（一般発売日）と基準が混在。"])
# Martin
add("character:martin","r1-official-story",R1W,notes=[NW+" 判断: 「Martin が洪水を起こした」と一文で書いた公式テキストは無いが、①公式あらすじ「1 人が好奇心から誤って解き放った」②公式動画キャプション「Martin が鍵のかかったロアブックを見つける」③旧章ページ（検索要約）「Martin がインクキャスターで欠けた音を奏でて開く」④カードの歌題 \"Martin and the Flood\" を合わせると、公式の範囲で強く支えられる。"])
add("event:the-flood","r1-official-story",R1W,summary="旧 /story/roar の検索要約: Martin が鍵のかかったロアブックの錠（歌の錠）に欠けた音をインクキャスターで奏でて開く → 爆発と洪水 → Martin が Venturo を洪水から引き上げ、Shanzay がバルコニーで合流 [r1, 検索要約]。「爆発」（製品ページ）と「1 人が誤って解き放った」（Collector's Guide）は、ロアブックを開いた結果インクが混ざって爆発した、と読めば両立 [r1 の判断]。")
# Inkdark / Inkwell Caverns
for lid in ("location:inkdark","location:inkwell-caverns"):
    e = IDX[lid]; e["conflicts"] = [c for c in e["conflicts"] if "Inkwell Caverns" not in c and "Inkdark" not in c]
    add(lid,"r1-official-story",R1O,[W+"d23/",W+"news/2025/10/2025-10-ducktales/"],
        notes=["r1: 公式の書き方では別の場所（Inkdark =「インクランドの下の深み」、Inkwell Caverns =「大イルミナの奥深く」）。どちらも地下でつながる可能性は残る（未確認）。"])
add("location:inkdark","r1-official-story",R1O,related=["location:inkwell-caverns"]); add("location:inkwell-caverns","r1-official-story",R1O,related=["location:inkdark"])
# Curator
add("character:the-curator","r1-official-story",R1W,notes=["r1: 公式 WP 全文で \"Curator\" は製品ライン \"Curator's Collection\" にのみ出現（2 件）。物語の人物としての記述は 0 件。英語版での「世界を作った」記述は未確認（英語総合ルール・Lore Guide が未読）。"])
add("concept:whisper","r1-official-story",R1O,notes=["r1: Whispers の黒幕（Curator 説）は公式現存記事では未決着。ページを破った者は明かされていない。"])
# Chromicon
add("concept:chromicon","r1-official-story",R1O,summary="公式ニュースでの出現は大会デッキリストのカード名 \"Emerald Chromicon\"（\"plays a pivotal role in the winning build\"）のみ。色ごとのアイテムカードとして実在 [official: r1]。")
# ink drops
add("concept:ink-drops","r1-official-story",R1O,summary="Hyperia City で ink drops の出現を調べるのは Judy Hopps と Nick Wilde（\"glimmers of Judy Hopps and Nick Wilde are investigating the emergence of ink drops\"）。資源を狙う者を \"paws\" と表現 → 動物のキャラクターを示唆 [community: r1]。Hades・Inkdark との関係を書いた公式文はない（同じプレスリリース内で段落が別）[official: r1]。")
add("character:shere-khan","r1-official-story",R1W,notes=["r1: \"Khan Industries\" は公式文ではカード名 Shere Khan – Khan Industries CEO の中にしか出ない。Hades・ink drops・Inkdark との関係を書いた公式文はない。"])
# 新メディア
e = get("media:core-lore-guide","CORE - Lore Guide Document (official PDF)","","official","")
add("media:core-lore-guide","r1-official-story",R1W,["https://files.disneylorcana.com/CORE%20-%20Lore%20Guide%20Document.pdf",W+"resources/"],
    summary="公式 Resources ページにリンクされた公式 PDF「Lore Guide」。**本文は未読**（files.disneylorcana.com はホスト許可後もダウンロードが権限判定で拒否。ユーザーの許可が必要）。Curator の世界創造、洪水の当人などの決着に直結する可能性が高い [r1]。",
    related=["character:the-curator","event:the-flood"],notes=["未読の一次資料。読めれば最優先で取り込む。"])
e["summary"]=e["summary"].lstrip("\n- ")
e["conflicts"]=["本文未読（取得がセッションの権限判定で拒否）"]
e = get("media:hyperia-city-town-map","Hyperia City town map (prerelease box insert)","","official","set:14-hyperia-city")
add("media:hyperia-city-town-map","r1-official-story",R1W,[W+"news/2026/09/get-ready-for-some-city-living/"],
    summary="Hyperia City のプレリリースボックスに入る物語用の小物「町の地図」（\"In each new prerelease box, we like to include a special item to help immerse you in the set's story. For Hyperia City, we included a map of the town\"）[official: r1]。Wilds Unknown のボックスはバイオームのポストカードと旅人のプロモ。",
    related=["location:hyperia-city","set:14-hyperia-city"],notes=["r1: 公式 WP 本文。"])
e["summary"]=e["summary"].lstrip("\n- ")
add("location:hyperia-city","r1-official-story",R1W,related=["media:hyperia-city-town-map"])
add("set:14-hyperia-city","r1-official-story",R1W,related=["media:hyperia-city-town-map"])
add("media:collectors-guide-sets-1-4","r1-official-story",R1Q)
add("media:iq-palace-heist","r1-official-story",R1Q,summary="公式製品ページは直す王冠を \"Hexwell Crown\"、盗む王冠を \"Reforged Crown\" と書き分ける [official: r1]。")
