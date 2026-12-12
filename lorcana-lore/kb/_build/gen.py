import os, sys
KB = sys.argv[1]
D = "2026-12-12"
R = "raw/r3-media"
DIRS = {"set":"sets","character":"characters","location":"locations","concept":"concepts","faction":"factions","media":"media","event":"events"}
NOTE_UNVERIFIED = "r3-media は検索要約経由で収集（ページ本文未確認）。本文確認が済むまで記述は暫定。"

E = []
def ent(id, en, ja, conf, summary, timeline="", related=(), sources=(), first="", conflicts=(), extra=None, rawrefs=()):
    E.append(dict(id=id,en=en,ja=ja,conf=conf,summary=summary,timeline=timeline,related=list(related),sources=list(sources),first=first,conflicts=list(conflicts),extra=extra or {},rawrefs=list(rawrefs)))

Q = "20261212-quest-of-wonders-lorebook.md"; IQ="20261212-illumineers-quest.md"; CG="20261212-collectors-guides.md"
V="20261212-videos-and-in-pack-story.md"; EV="20261212-events-digital-announcements.md"; CAT="media-catalog.md"

# ---- media
ent("media:collectors-guide-sets-1-4","Disney Lorcana TCG – Official Collector's Guide: Sets 1–4","",
 "official","公式ガイドブック。Set1–4 と Illumineer's Quest: Deep Trouble の短編（\"fantastic short stories\"）、イースターエッグ、カードカタログを収録。2026-02-01 発売、MSRP $19.99、英・仏・独。120 ページ・ハードカバー（小売表記）。短編は Ravensburger Narrative team 執筆とされる [community]。",
 "- 2026-02-01 発売 [official]",
 ["set:01-the-first-chapter","set:02-rise-of-the-floodborn","set:03-into-the-inklands","set:04-ursulas-return","media:iq-deep-trouble"],
 ["https://www.disneylorcana.com/en-US/product/books","https://www.disneylorcana.com/en-US/news/2025/12/2025-12-december-product-announcement","https://www.ravensburger.us/en-US/products/disney-lorcana/books/collectors-guide-14-13000005","https://shows.acast.com/theinktable/episodes/6820bcdc182b2144affe519f"],
 rawrefs=[CG,CAT], extra={"release":"2026-02-01"})
ent("media:collectors-guide-sets-5-8","Official Collector's Guide: Sets 5–8","",
 "official","Set5–8（Shimmering Skies / Azurite Sea / Archazia's Island / Reign of Jafar）と Illumineer's Quest: Palace Heist の短編フィクション、イースターエッグ、チェックリスト。",
 "- 2026-02 頃（小売の再入荷表記。正確な日付は未確認）",
 ["set:05-shimmering-skies","set:06-azurite-sea","set:07-archazias-island","set:08-reign-of-jafar","media:iq-palace-heist"],
 ["https://www.ravensburger.us/en-US/products/disney-lorcana/books/collectors-guide-58-13000008","https://www.entertainmentearth.com/product/disney-lorcana-tcg-official-collectors-guide-sets-58/ra0008","https://boardgames.ca/products/disney-lorcana-tcg-official-collectors-guide-sets-5-8"],
 conflicts=["発売日: 正確な日付未確認（小売の 2026-02 表記のみ）"], rawrefs=[CG,CAT])
ent("media:collectors-guide-sets-9-13","Official Collector's Guide: Sets 9–13","",
 "official","Set9–13 と Illumineer's Quest（Great Hunny Rescue と推定）の短編・カタログ。公式告知は 2026-11-01 発売予定、Asmodee は Q4 2026。",
 "- 2026-11-01 予定 [official]",
 ["set:09-fabled","set:10-whispers-in-the-well","set:11-winterspell","set:13-attack-of-the-vine","set:12-wilds-unknown","media:iq-great-hunny-rescue"],
 ["https://www.disneylorcana.com/en-US/news/2026/04/books-announcement","https://shop.asmodee.ca/en/rav13000011","https://www.miniaturemarket.com/Lorcana-TCG-Official-Collector-s-Guide-Sets-9-13-New-Arrival/RVN13000011"],
 conflicts=["収録セット: 公式/Asmodee は Fabled・Whispers in the Well・Winterspell・Attack of the Vine! を挙げ、Miniature Market は Attack of the Vine! の代わりに「Wilds Kingdom」（Wilds Unknown の誤記か）を挙げる。9–13 は 5 セットなので両方収録の可能性 [r3-media]","収録 Illumineer's Quest が Great Hunny Rescue かは推定"], rawrefs=[CG,CAT])
ent("media:quest-of-wonders","Disney Lorcana Quest of Wonders: An Illumineer's Lorebook","",
 "official","作中の lorebook そのものという体裁の物語本（288p、エンボス加工ハードカバー＋スリップケース）。著 Jacob Rennaker、画 Daniel Rodriguez、ISBN 9783380000020。Illumineer の Shanzay が「読むな」と警告された古い lorebook を見つけ、著者が glimmer の仲間 Peter Pan と Pegasus とともに行方不明の師を探す旅を読み進める。陰謀と悲劇的な裏切りが明らかになる。Shanzay は余白に注を書き込む [official]。\n  - 原文: \"follows its author's daring quest, alongside his glimmer companions Peter Pan and Pegasus, to find a missing mentor, uncovering a conspiracy and a tragic betrayal\"\n- 行方不明の師は Archazia [secondary: GameSpot]。日記の著者は過去の Illumineer Rayyan [secondary: wiki]。\n- 全冊にプロモカード付属。D23 2026 で先行販売、ほぼ完売との報道 [secondary]。",
 "- 2026-08 D23 2026 で先行販売 [secondary]\n- 2026-09-01 発売 [official]\n- 物語内: Set7 Archazia's Island 関連の前日譚的内容 [r3-media の位置づけ]",
 ["character:shanzay","character:rayyan","character:peter-pan","character:pegasus","character:archazia","concept:lorebook","set:07-archazias-island","event:d23-2026-lorcana-panel"],
 ["https://www.amazon.com/Disney-Lorcana-Quest-Wonders-Illumineers/dp/3380000027","https://www.disneylorcana.com/en-US/news/2026/04/books-announcement","https://lorcanaplayer.com/product/quest-of-wonders-an-illumineers-lorebook/","https://www.gamespot.com/articles/disney-lorcana-quest-of-wonders-art-book/1100-6539698/","https://wiki.mushureport.com/wiki/Quest_of_Wonders:_An_Illumineer's_Lorebook","https://lorcana.fandom.com/wiki/Quest_Of_Wonders:_An_Illumineer's_Lorebook","https://disneyparksblog.com/products/reveals-and-announcements-from-the-disney-lorcana-panel-at-d23-2026/","https://screenrant.com/disney-lorcana-quest-of-wonders-illumineers-lorebook-book/"],
 conflicts=["形式: 版元=日記形式の物語本 / Fandom wiki=graphic novel / GameSpot=art book","プロモカード名: 小売「Pegasus – Searching High and Low」/ wiki「Pegasus - Searching Far and Wide」","語り手: 検索要約の一つは Shanzay 視点、wiki は Rayyan 視点。本文=Rayyan、余白注=Shanzay で両立と解釈可能（未確認）","陰謀・裏切りの具体内容は未収集"], rawrefs=[Q,CAT], extra={"release":"2026-09-01"})
ent("media:visual-guide","Disney Lorcana: A Visual Guide Through the Magical Realm","",
 "secondary","世界の各地を紹介するビジュアルガイド。D23 2026 で発表・初公開。「来年」（2027）発売との報道。",
 "- 2026-08 D23 2026 で発表\n- 発売 2027 見込み（報道）",
 ["event:d23-2026-lorcana-panel"],
 ["https://www.laughingplace.com/disney-merchandise/disney-lorcana-visual-guide-book-coming-next-year/","https://disneyparksblog.com/products/reveals-and-announcements-from-the-disney-lorcana-panel-at-d23-2026/"], rawrefs=[CAT])
ent("media:iq-deep-trouble","Illumineer's Quest: Deep Trouble","",
 "official","協力型スタンドアロン製品。Ursula が Lorcana の支配を狙って台頭し、プレイヤーは Ursula と entangled glimmers の群れに立ち向かう [official]。\n  - 原文: \"Stand against her and her horde of entangled glimmers to save the realm.\"\n- 構築済みデッキは Yen Sid と Mulan。勝利条件は各プレイヤー 20 lore、Ursula 40 lore [secondary]。\n- 第 1 年目ストーリーのクライマックスと評される [secondary]。",
 "- 2024-05（Set4 Ursula's Return と同時）",
 ["set:04-ursulas-return","character:ursula","character:yen-sid","character:mulan","concept:entangled-glimmer","media:collectors-guide-sets-1-4"],
 ["https://www.disneylorcana.com/en-US/product/deep-trouble","https://dicetower.com/board-game/421547","https://www.goonhammer.com/mikey-mouse-club-25-illumineers-quest-deep-trouble-review","https://www.laughingplace.com/w/disney-merchandise/disney-lorcana-illumineers-quest-deep-trouble-review/"],
 first="set:04-ursulas-return", rawrefs=[IQ,CAT])
ent("media:iq-palace-heist","Illumineer's Quest: Palace Heist","",
 "secondary","Jafar の宮殿に忍び込み Hexwell Crown を奪い返して脱出し、Jafar の力を削ぐ。Jafar の手下や Aladdin 作品の「幻影の heel-turn キャラ」とも戦う。MSRP $59.99。\n  - 原文: \"It's up to the Illumineers to steal back the Hexwell Crown and escape, thus robbing Jafar of his power.\"\n- 公式 narrative 記事 \"HIS REIGN BEGINS\"（2025-05）が物語導入 [official、本文未取得]。",
 "- 2025-06-06 発売（ICv2）",
 ["set:08-reign-of-jafar","character:jafar","concept:hexwell-crown","media:collectors-guide-sets-5-8"],
 ["https://icv2.com/articles/reviews/view/59846/review-disney-lorcana-tcg-illumineers-quest-palace-heist-card-game-expansion","https://gamingtrend.com/reviews/lorcana-illumineers-quest-palace-heist-review-lorcana-perfected","https://www.goonhammer.com/mikey-mouse-club-62-illumineers-quest-place-heist-reviewed","https://www.disneylorcana.com/en-US/news/2025/05/2025-5_narrative"],
 first="set:08-reign-of-jafar", conflicts=["プレイ人数: 1–2 人（小売）/ 最大 4 人（wiki）"], rawrefs=[IQ,CAT])
ent("media:iq-great-hunny-rescue","Illumineer's Quest: The Great Hunny Rescue","",
 "secondary","Piglet が the Vine の蔓に「pignapped」され、プーさんの仲間たちが冒険パーティを組んで Vine 内部の部屋を進み、力の源を探して Piglet を救い Vine を倒す。Vine アークの完結編。全 37 枚（例: \"Mickey Mouse - Rescued from the Entrance\", \"Sulley - Rescued from the Garden\"）。60 枚構築済み×2、50 枚シナリオデッキ、ボード、4 難易度、MSRP $59.99。Gen Con で先行。\n- [community] 「Entrance」「Garden」は Vine 内部の部屋（chambers）名と推定。",
 "- 2026-08 Gen Con で先行\n- 2026-10 初旬発売（日付に諸説）",
 ["set:13-attack-of-the-vine","faction:the-vine","character:piglet","character:winnie-the-pooh","media:collectors-guide-sets-9-13"],
 ["https://lorcanaplayer.com/product/illumineers-quest-the-great-hunny-rescue/","https://geekydomain.com/blogs/guides/lorcana-great-hunny-rescue-preview-preorder-guide","https://screenrant.com/disney-lorcana-great-hunny-rescue-end-current-arc/","https://gamertagmythras.com/blog/disney-lorcana/lorcana-illumineers-quest-great-hunny-rescue","https://mightymeeple.com/products/mickey-mouse-rescued-from-the-entrance-1-37-illumineers-quest-the-great-hunny-rescue","https://mightymeeple.com/products/sulley-rescued-from-the-garden-4-37-illumineers-quest-the-great-hunny-rescue"],
 first="set:13-attack-of-the-vine", conflicts=["発売日: 2026-10-02（多数説）/ 10-03 / 10-13 / 10-23"], rawrefs=[IQ,CAT])
for mid,en,when,place,conf,summ,srcs in [
 ("media:video-teaser-2023","Narrative teaser (\"The First Chapter\")","2023-08","set:01-the-first-chapter","official","Ravensburger NA 公式 YouTube の物語ティーザー。最後に「The First Chapter」と示す。",["https://wdwnt.com/2023/08/video-new-teaser-for-narrative-of-disney-lorcana"]),
 ("media:video-story-trailer-launch","Launch story trailer","2023-08","set:01-the-first-chapter","official","発売時のストーリートレーラー（公式 X）。3 人のオリジナル人間キャラが登場。",["https://wdwnt.com/2023/08/disney-lorcana-story-trailer-game-released/"]),
 ("media:video-rotf-lore","Rise of the Floodborn lore video","2023-11","set:02-rise-of-the-floodborn","official","Discord 先行公開。Martin が Great Illuminary に隠された施錠 lorebook を発見。lorebook が光って歌い、Martin が楽器で応えると錠が開き、インクの洪水が流れ出て Floodborn が生まれる。\n  - 原文(キャプション): \"Martin finds a mysterious, locked lorebook hidden in the Great Illuminary…\"\n- Narrative Lead Samantha McFerrin が IGN で同場面を事前説明 [secondary]。",["https://wdwnt.com/2023/11/new-lorcana-lore-video-rise-of-the-floodborn","https://wdwnt.com/2023/11/new-interview-lorcanas-floodborn-glimmers","https://mushureport.com/disney-lorcana-narrative-lead-interview/"]),
 ("media:video-ink-flood-unleashed","Story Trailer \"Ink Flood Unleashed\"","2023-12","set:02-rise-of-the-floodborn","official","Set2 のストーリートレーラー。",["https://wdwnt.com/2023/12/story-trailer-disney-lorcana-ink-flood-unleashed"]),
 ("media:we-are-royale-trailers","Animated trailers by We Are Royale","2023–2024","set:01-the-first-chapter","secondary","We Are Royale 制作のアニメーション・トレーラー群（2.5D・セル・3D、絵画調）。",["https://shots.net/news/view/disney-lorcana-awakens-with-animated-trailers-by-we-are-royale","https://gema.org/brief/we-are-royale-livens-up-disney-lorcana"]),
 ("media:story-page-video","\"The Story Begins\" video (official story page)","不明","set:01-the-first-chapter","official","公式 story ページ掲載の動画。",["https://disneylorcana.com/en-US/story"]),
 ("media:lorecast","Lorecast","2024-03-20 初回","","official","公式ライブ配信（Twitch）。新セット発表の場。",["https://www.disneylorcana.com/en-US/news/lorcast-march202024"]),
 ("media:players-guide","Player's Guide (Illumineer's Trove 同梱)","各セット","set:01-the-first-chapter","official","各セットの Illumineer's Trove 同梱 Player's Guide（50p+）。冒頭に世界紹介フィクション。\n  - 原文(Set1): \"Welcome to Lorcana, an enchanted realm of imagination in a distant dimension. At the center of this realm is a wonder unto itself: the Great Illuminary.\" / \"New Illumineers must resume the great work of the Curator to collect and preserve lore.\"\n- Set2 版で Illumineer が複数召喚されていることが明かされる [secondary]。",["https://cdn.ravensburger.com/lorcana/s1-playersguide-en","https://wiki.mushureport.com/wiki/The_First_Chapter_-_Player's_Guide"]),
 ("media:quick-start-books","Quick Start Books","各セット","","official","スターター同梱のルール中心の冊子（PDF 公開あり）。物語量は未確認。",["https://files.disneylorcana.com/S3_Quick_Start_Book_EN.pdf","https://files.disneylorcana.com/Shimmering-Skies_Quick_Start_Book_EN.pdf"]),
 ("media:lore-cards-set7","Archazia's Island Lore cards","2025","set:07-archazias-island","official","ブースター 1 パックに Lore カード 1 枚。裏面に物語文、全部集めると物語が読め 2 枚のアートが完成。Illumineers は Great Illuminary 復興のため出航し、Archazia が治める島へ向かう。",["https://www.disneylorcana.com/en-US/news/2025/02/2025-2-10_archazias-island-narrative"]),
 ("media:official-short-stories","Official website short stories","不明（wiki は 2024-09-03 掲載）","set:01-the-first-chapter","secondary","公式サイト掲載の短編群: \"The First Chapter: The Story Begins\", \"A Fantastic Discovery\", \"Rise of the Floodborn: The Roar of Rushing Ink\"（別名 The Hall of Lorcana）, \"Into the Inklands\", \"Adventures on the Horizon\" ほか。r1-official-story と重複領域。",["https://wiki.mushureport.com/wiki/Rise_of_the_Floodborn:_The_Roar_of_Rushing_Ink","https://wiki.mushureport.com/wiki/Hana","https://disneylorcana.com/en-US/story/magic"]),
 ("media:digital-game","Disney Lorcana digital game","2027 見込み（報道）","","official","PC/モバイル向けデジタル版。D23 2026 で開発発表（DisneyLorcana.com/digital で登録）。物語モードの有無は未発表。",["https://www.disneylorcana.com/en-US/news/2026/08/d23-announcements","https://bleedingcool.com/games/disney-lorcana-announces-new-digital-game-during-d23-2026/"]),
 ("media:companion-app","Official companion app","2023-07","","official","カード/ルール DB。物語要素なし。",["https://www.disneylorcana.com/en-US/app"]),
 ("media:ja-edition","Japanese edition (Takara Tomy)","2025-01-25〜","set:01-the-first-chapter","secondary","タカラトミー発売の日本語版。第 1 弾「THE FIRST CHAPTER 物語のはじまり」2025-01-25、第 6 弾「大いなるアズライト」2025-10-31、「WILDS UNKNOWN 未知なる彼方へ!」2026-05-08（英語版と初の同時発売）。用語: イルミニア、グリマー、ロアのかけら。",["https://dengekionline.com/article/202504/38812","https://gamebiz.jp/news/419663","https://takaratomy.co.jp/product_release/pdf/p240829.pdf"]),
]:
    rel=[place] if place else []
    if mid=="media:video-rotf-lore": rel+=["character:martin","location:great-illuminary","concept:floodborn","concept:lorebook"]
    if mid=="media:players-guide": rel+=["character:the-curator","location:great-illuminary","concept:illumineer","concept:lore"]
    if mid=="media:lore-cards-set7": rel+=["character:archazia","location:archazias-island","location:great-illuminary"]
    if mid=="media:digital-game": rel+=["event:d23-2026-lorcana-panel"]
    ja = "日本語版（タカラトミー）" if mid=="media:ja-edition" else ""
    ent(mid,en,ja,conf,summ,f"- {when}",rel,srcs,first=place,rawrefs=[V if "video" in mid or mid in("media:players-guide","media:lore-cards-set7","media:official-short-stories","media:we-are-royale-trailers","media:story-page-video") else EV if mid in ("media:lorecast","media:digital-game","media:ja-edition") else CAT, CAT])
ent("media:illumineer-tales","\"Illumineer Tales\" (video series)","","community","ファン記事 1 件のみが言及する短編動画シリーズ。実在は未確認。",
 "",[],["https://geekydomain.com/blogs/guides/lorcana-lore-story-so-far"],conflicts=["実在未確認（独立した裏付けなし）"],rawrefs=[V,CAT])

# ---- events
ent("event:d23-2026-lorcana-panel","D23 2026 Disney Lorcana panel","","official","2026-08 中旬。PC/モバイル向けデジタル版の開発、Set14 Hyperia City（\"metro meets fantasy\"、Coco のキャラ初登場、新メカニクス ink drops、プレリリース 2026-10-16）、宇宙テーマの Cosmic Quest（2027）、Visual Guide と新 lorebook の初公開、Beauty and the Beast Curator's Collection を発表。\n- [secondary] Co-creator Ryan Miller:「ゲームデザインより先に Lorcana の世界が作られた」。",
 "- 2026-08 中旬",["media:digital-game","set:14-hyperia-city","location:hyperia-city","concept:ink-drops","media:visual-guide","media:quest-of-wonders"],
 ["https://www.disneylorcana.com/en-US/news/2026/08/d23-announcements","https://disneyparksblog.com/products/reveals-and-announcements-from-the-disney-lorcana-panel-at-d23-2026/","https://www.fantasylandnews.com/2026/08/17/every-disney-lorcana-tcg-reveal-from-the-d23-2026-panel/","https://www.laughingplace.com/disney-merchandise/ryan-miller-disney-lorcana-d23-interview-figment-digital/"],rawrefs=[EV,CAT])
ent("event:epcot-festival-of-the-arts","EPCOT Festival of the Arts – Disney Lorcana","","secondary","2026: Collection Quest＋無料 Questbook＋スカベンジャーハント。2027（1/15–3/1）: Figment カードの Curator's Collection。限定ストーリーの存在は未確認。",
 "- 2026-01〜\n- 2027-01-15〜03-01",[],["https://wdwnt.com/2026/01/disney-lorcana-questbook-epcot-festival-of-the-arts-2026/","https://blogmickey.com/2026/11/disney-lorcana-collection-revealed-for-2027-festival-of-the-arts-at-epcot/","https://www.laughingplace.com/disney-parks/disney-lorcana-offerings-festival-of-the-arts-2027/"],rawrefs=[EV,CAT])

# ---- sets
setcov = lambda media="partial": {"official_story":"none","flavor_text":"none","media":media,"ja_names":"none","motivations":"none"}
for sid,en,ja,summ,rel,srcs,conf in [
 ("set:01-the-first-chapter","The First Chapter","THE FIRST CHAPTER 物語のはじまり","第 1 セット。物語ティーザー・発売トレーラー（2023-08）。Player's Guide 冒頭で Great Illuminary と Curator の仕事を引き継ぐ Illumineer が紹介される。日本語版第 1 弾は 2025-01-25 [secondary]。",["media:collectors-guide-sets-1-4","media:video-teaser-2023","media:video-story-trailer-launch","media:players-guide"],["https://wdwnt.com/2023/08/video-new-teaser-for-narrative-of-disney-lorcana","https://cdn.ravensburger.com/lorcana/s1-playersguide-en","https://dengekionline.com/article/202504/38812"],"official"),
 ("set:02-rise-of-the-floodborn","Rise of the Floodborn","","Martin が施錠 lorebook を開け、インクの洪水から Floodborn が生まれる（ロア動画 2023-11）。Player's Guide で Illumineer が複数召喚されたことが判明 [secondary]。",["media:video-rotf-lore","media:video-ink-flood-unleashed","concept:floodborn","character:martin","media:collectors-guide-sets-1-4"],["https://wdwnt.com/2023/11/new-lorcana-lore-video-rise-of-the-floodborn","https://wdwnt.com/2023/12/story-trailer-disney-lorcana-ink-flood-unleashed"],"official"),
 ("set:03-into-the-inklands","Into the Inklands","","Collector's Guide Sets 1–4 収録。公式短編 \"Into the Inklands\" あり [secondary]。",["media:collectors-guide-sets-1-4","media:official-short-stories"],["https://www.disneylorcana.com/en-US/product/books"],"official"),
 ("set:04-ursulas-return","Ursula's Return","","Illumineer's Quest: Deep Trouble（2024-05）と連動。第 1 年目ストーリーのクライマックス [secondary]。",["media:iq-deep-trouble","character:ursula","media:collectors-guide-sets-1-4"],["https://www.disneylorcana.com/en-US/product/deep-trouble","https://www.disneylorcana.com/en-US/product/books"],"official"),
 ("set:05-shimmering-skies","Shimmering Skies","","Collector's Guide Sets 5–8 収録。",["media:collectors-guide-sets-5-8"],["https://www.ravensburger.us/en-US/products/disney-lorcana/books/collectors-guide-58-13000008"],"official"),
 ("set:06-azurite-sea","Azurite Sea","大いなるアズライト","Collector's Guide Sets 5–8 収録。日本語版第 6 弾「大いなるアズライト」2025-10-31 [secondary]。",["media:collectors-guide-sets-5-8"],["https://www.ravensburger.us/en-US/products/disney-lorcana/books/collectors-guide-58-13000008","https://gamebiz.jp/news/419663"],"official"),
 ("set:07-archazias-island","Archazia's Island","","Illumineers は Great Illuminary 復興のため出航し、Archazia が治める島へ。ブースターに物語入り Lore カード [official]。Quest of Wonders は関連する前日譚的内容。",["media:lore-cards-set7","character:archazia","location:archazias-island","media:quest-of-wonders","media:collectors-guide-sets-5-8"],["https://www.disneylorcana.com/en-US/news/2025/02/2025-2-10_archazias-island-narrative"],"official"),
 ("set:08-reign-of-jafar","Reign of Jafar","","公式 narrative 記事 \"HIS REIGN BEGINS\"（2025-05）。Illumineer's Quest: Palace Heist（Hexwell Crown 奪還）と連動。",["media:iq-palace-heist","character:jafar","concept:hexwell-crown","media:collectors-guide-sets-5-8"],["https://www.disneylorcana.com/en-US/news/2025/05/2025-5_narrative"],"official"),
 ("set:09-fabled","Fabled","","Collector's Guide Sets 9–13 収録。",["media:collectors-guide-sets-9-13"],["https://www.disneylorcana.com/en-US/news/2026/04/books-announcement"],"official"),
 ("set:10-whispers-in-the-well","Whispers in the Well","","Collector's Guide Sets 9–13 収録。",["media:collectors-guide-sets-9-13"],["https://www.disneylorcana.com/en-US/news/2026/04/books-announcement"],"official"),
 ("set:11-winterspell","Winterspell","","Collector's Guide Sets 9–13 収録。",["media:collectors-guide-sets-9-13"],["https://www.disneylorcana.com/en-US/news/2026/04/books-announcement"],"official"),
 ("set:12-wilds-unknown","Wilds Unknown","WILDS UNKNOWN 未知なる彼方へ!","日本語版が英語版と初の同時発売（2026-05-08）[secondary]。Collector's Guide Sets 9–13 収録の可能性（Miniature Market の「Wilds Kingdom」表記）。",["media:collectors-guide-sets-9-13","media:ja-edition"],["https://gamebiz.jp/news/419663","https://www.miniaturemarket.com/Lorcana-TCG-Official-Collector-s-Guide-Sets-9-13-New-Arrival/RVN13000011"],"secondary"),
 ("set:13-attack-of-the-vine","Attack of the Vine!","","the Vine アークのセット。Illumineer's Quest: The Great Hunny Rescue が完結編 [secondary]。",["faction:the-vine","media:iq-great-hunny-rescue","media:collectors-guide-sets-9-13"],["https://www.disneylorcana.com/en-US/news/2026/04/books-announcement","https://screenrant.com/disney-lorcana-great-hunny-rescue-end-current-arc/"],"official"),
 ("set:14-hyperia-city","Hyperia City","","D23 2026 発表。\"metro meets fantasy\" の街、Coco のキャラ初登場、新メカニクス ink drops、プレリリース 2026-10-16 [official]。名は Mickey が生まれた Hyperion Studio に由来 [secondary]。Gen Con で Collector Boosters「Into the Inkdark」（2027 Q1）も発表 [secondary]。",["location:hyperia-city","concept:ink-drops","event:d23-2026-lorcana-panel"],["https://www.disneylorcana.com/en-US/news/2026/08/d23-announcements","https://www.gametrader.sg/blog/disney-lorcana-digital-d23-2026-hyperia-city-inkdark/","https://articles.starcitygames.com/lorcana/disney-lorcana-reveals-next-set-details-introduces-collector-boosters-and-official-digital-client/"],"official"),
]:
    c=[]
    if sid in("set:12-wilds-unknown","set:13-attack-of-the-vine"): c=["解決済み: r3-media は Attack of the Vine! を「Set12?」としたが、公式カードカタログ（r2）と日本語版カード番号（r4）で Wilds Unknown=12 / Attack of the Vine!=13 と確定"]
    jacov = "partial" if ja else "none"
    cov=setcov(); cov["ja_names"]=jacov
    ent(sid,en,ja,conf,summ,"",rel,srcs,first=sid,conflicts=c,extra={"coverage":cov},rawrefs=[CAT,CG])

# ---- characters
CH=[
 ("character:shanzay","Shanzay","","official","Illumineer。Quest of Wonders で「読むな」と警告された古い lorebook を見つけて読み、余白にメモを書き込む [official]。",["media:quest-of-wonders","character:rayyan"],["https://www.amazon.com/Disney-Lorcana-Quest-Wonders-Illumineers/dp/3380000027"],"media:quest-of-wonders",["ファン記事の「Shayzan」（主要 Illumineer 3 人の 1 人）と同一人物の表記ゆれか未確認"]),
 ("character:rayyan","Rayyan","","secondary","過去の Illumineer。Quest of Wonders の日記の著者とされ、glimmer の Peter Pan・Pegasus と行方不明の師（Archazia）を探す。「Peter Pan - Searching High and Low」「Pegasus - Searching Far and Wide」を生み出した Illumineer と紹介される [secondary: wiki]。",["media:quest-of-wonders","character:archazia","character:peter-pan","character:pegasus"],["https://wiki.mushureport.com/wiki/Quest_of_Wonders:_An_Illumineer's_Lorebook","https://lorcana.fandom.com/wiki/Quest_Of_Wonders:_An_Illumineer's_Lorebook"],"media:quest-of-wonders",["Pegasus カードのバージョン名が資料で食い違う（Searching High and Low / Searching Far and Wide）"]),
 ("character:archazia","Archazia","","official","賢く強大な存在で、Set7 の島を治める [official、r3 は検索要約経由]。Quest of Wonders で行方不明の「師」とされる [secondary: GameSpot]。",["set:07-archazias-island","location:archazias-island","media:quest-of-wonders","character:rayyan"],["https://www.disneylorcana.com/en-US/news/2025/02/2025-2-10_archazias-island-narrative","https://www.gamespot.com/articles/disney-lorcana-quest-of-wonders-art-book/1100-6539698/"],"set:07-archazias-island",[]),
 ("character:peter-pan","Peter Pan","ピーター・パン","official","Quest of Wonders で lorebook 著者の glimmer の仲間 [official]。カード「Peter Pan - Searching High and Low」[secondary]。",["media:quest-of-wonders","character:rayyan"],["https://www.amazon.com/Disney-Lorcana-Quest-Wonders-Illumineers/dp/3380000027"],"",[]),
 ("character:pegasus","Pegasus","","official","Quest of Wonders で lorebook 著者の glimmer の仲間 [official]。同書付属プロモカードあり。",["media:quest-of-wonders","character:rayyan"],["https://www.amazon.com/Disney-Lorcana-Quest-Wonders-Illumineers/dp/3380000027","https://wiki.mushureport.com/wiki/Quest_of_Wonders:_An_Illumineer's_Lorebook"],"",["プロモカード名: 「Searching High and Low」（小売）/「Searching Far and Wide」（wiki）"]),
 ("character:ursula","Ursula","アースラ","official","Lorcana の支配を狙って台頭し、entangled glimmers の群れを率いる（Illumineer's Quest: Deep Trouble のボス）[official]。",["set:04-ursulas-return","media:iq-deep-trouble","concept:entangled-glimmer"],["https://www.disneylorcana.com/en-US/product/deep-trouble"],"set:04-ursulas-return",[]),
 ("character:yen-sid","Yen Sid","","secondary","Deep Trouble の構築済みデッキの一方（ファンタジア）。",["media:iq-deep-trouble"],["https://www.goonhammer.com/mikey-mouse-club-25-illumineers-quest-deep-trouble-review"],"",[]),
 ("character:mulan","Mulan","ムーラン","secondary","Deep Trouble の構築済みデッキの一方。",["media:iq-deep-trouble"],["https://www.goonhammer.com/mikey-mouse-club-25-illumineers-quest-deep-trouble-review"],"",[]),
 ("character:jafar","Jafar","ジャファー","secondary","Reign of Jafar の中心。Hexwell Crown によって力を得ており、Palace Heist で Illumineers が奪還を図る。",["set:08-reign-of-jafar","media:iq-palace-heist","concept:hexwell-crown"],["https://icv2.com/articles/reviews/view/59846/review-disney-lorcana-tcg-illumineers-quest-palace-heist-card-game-expansion","https://www.disneylorcana.com/en-US/news/2025/05/2025-5_narrative"],"set:08-reign-of-jafar",[]),
 ("character:piglet","Piglet","ピグレット","secondary","the Vine の蔓に攫われる（\"pignapped\"）。Great Hunny Rescue で救出対象。",["media:iq-great-hunny-rescue","faction:the-vine"],["https://gamertagmythras.com/blog/disney-lorcana/lorcana-illumineers-quest-great-hunny-rescue"],"",[]),
 ("character:winnie-the-pooh","Winnie the Pooh","くまのプーさん","secondary","Great Hunny Rescue でプーさんの仲間たちが冒険パーティを組み Piglet を救う。",["media:iq-great-hunny-rescue","character:piglet"],["https://gamertagmythras.com/blog/disney-lorcana/lorcana-illumineers-quest-great-hunny-rescue","https://screenrant.com/disney-lorcana-great-hunny-rescue-end-current-arc/"],"",[]),
 ("character:martin","Martin","","official","吟遊詩人風の Illumineer（緑と黄の服）。Great Illuminary で施錠 lorebook を見つけて開け、インクの洪水を招く（2023-11 ロア動画）[official]。第 2 ティーザーにも登場。ファン記事は主要 Illumineer 3 人（Martin, Shayzan, Venturo）の 1 人とする [community]。",["media:video-rotf-lore","set:02-rise-of-the-floodborn","concept:lorebook","concept:floodborn","location:great-illuminary"],["https://wdwnt.com/2023/11/new-lorcana-lore-video-rise-of-the-floodborn","https://wdwnt.com/2023/12/story-trailer-disney-lorcana-ink-flood-unleashed","https://geekydomain.com/blogs/guides/lorcana-lore-story-so-far"],"set:02-rise-of-the-floodborn",[]),
 ("character:the-curator","The Curator","","official","Great Illuminary でロアを収集・保存してきた存在。新たな Illumineer がその仕事を引き継ぐ（Player's Guide）。",["location:great-illuminary","concept:illumineer","concept:lore","media:players-guide"],["https://cdn.ravensburger.com/lorcana/s1-playersguide-en"],"set:01-the-first-chapter",[]),
 ("character:venturo","Venturo","","community","ファン記事が主要 Illumineer 3 人の 1 人として挙げる。独立確認なし。",["character:martin"],["https://geekydomain.com/blogs/guides/lorcana-lore-story-so-far"],"",["公式での確認なし"]),
]
for cid,en,ja,conf,summ,rel,srcs,first,c in CH:
    mot = {"summary":"","source":"","confidence":""}
    if cid=="character:ursula": mot={"summary":"Lorcana の支配","source":"https://www.disneylorcana.com/en-US/product/deep-trouble","confidence":"official"}
    if cid=="character:rayyan": mot={"summary":"行方不明の師（Archazia）を探す","source":"https://www.amazon.com/Disney-Lorcana-Quest-Wonders-Illumineers/dp/3380000027","confidence":"official（師=Archazia は secondary）"}
    if cid=="character:the-curator": mot={"summary":"ロアの収集と保存","source":"https://cdn.ravensburger.com/lorcana/s1-playersguide-en","confidence":"official"}
    ent(cid,en,ja,conf,summ,"",rel,srcs,first=first,conflicts=c,extra={"motivation":mot,"flavor":[]},rawrefs=[Q if "quest-of-wonders" in rel else IQ if any("iq-" in r for r in rel) else V])

# ---- locations / concepts / factions
for lid,en,ja,conf,summ,rel,srcs,first in [
 ("location:great-illuminary","Great Illuminary","","official","ロルカナの中心にある驚異の場所。Curator がロアを収集・保存してきた。Set2 では隠された区画で施錠 lorebook が見つかる。Set7 では Illumineers がその復興のため出航する。\n  - 原文: \"At the center of this realm is a wonder unto itself: the Great Illuminary.\"",["character:the-curator","character:martin","concept:lorebook","set:07-archazias-island"],["https://cdn.ravensburger.com/lorcana/s1-playersguide-en","https://wdwnt.com/2023/11/new-lorcana-lore-video-rise-of-the-floodborn","https://www.disneylorcana.com/en-US/news/2025/02/2025-2-10_archazias-island-narrative"],"set:01-the-first-chapter"),
 ("location:archazias-island","Archazia's Island","","official","賢く強大な Archazia が治める島 [r3]。Illumineers が Great Illuminary 復興のため向かう。",["character:archazia","set:07-archazias-island"],["https://www.disneylorcana.com/en-US/news/2025/02/2025-2-10_archazias-island-narrative"],"set:07-archazias-island"),
 ("location:hyperia-city","Hyperia City","","official","\"metro meets fantasy\" の街（Set14）。名は Hyperion Studio に由来 [secondary]。",["set:14-hyperia-city"],["https://www.disneylorcana.com/en-US/news/2026/08/d23-announcements","https://www.gametrader.sg/blog/disney-lorcana-digital-d23-2026-hyperia-city-inkdark/"],"set:14-hyperia-city"),
 ("concept:floodborn","Floodborn","","official","施錠 lorebook から流れ出したインクの洪水によって生まれた存在（2023-11 ロア動画）。",["character:martin","concept:lorebook","set:02-rise-of-the-floodborn"],["https://wdwnt.com/2023/11/new-lorcana-lore-video-rise-of-the-floodborn"],"set:02-rise-of-the-floodborn"),
 ("concept:lorebook","Lorebook","","official","物語を収めた書物。Set2 では Great Illuminary の施錠 lorebook が歌い、開くとインクの洪水が起きた。Quest of Wonders は作中 lorebook そのものの体裁。",["character:martin","concept:floodborn","media:quest-of-wonders"],["https://wdwnt.com/2023/11/new-lorcana-lore-video-rise-of-the-floodborn","https://www.amazon.com/Disney-Lorcana-Quest-Wonders-Illumineers/dp/3380000027"],"set:02-rise-of-the-floodborn"),
 ("concept:illumineer","Illumineer","イルミニア","official","Curator の仕事（ロアの収集と保存）を引き継ぐ者たち。複数召喚されている（Set2 Player's Guide, secondary）。",["character:the-curator","location:great-illuminary"],["https://cdn.ravensburger.com/lorcana/s1-playersguide-en","https://wiki.mushureport.com/wiki/The_First_Chapter_-_Player's_Guide","https://dengekionline.com/article/202504/38812"],"set:01-the-first-chapter"),
 ("concept:lore","Lore","ロア","official","Illumineer が収集・保存するもの。日本語版でゲーム用語「ロアのかけら」[secondary]。",["concept:illumineer","character:the-curator"],["https://cdn.ravensburger.com/lorcana/s1-playersguide-en","https://dengekionline.com/article/202504/38812"],"set:01-the-first-chapter"),
 ("concept:glimmer","Glimmer","グリマー","secondary","日本語版用語「グリマー」。Quest of Wonders では Peter Pan・Pegasus が「glimmer companions」と書かれる [official]。",["media:quest-of-wonders","concept:entangled-glimmer"],["https://dengekionline.com/article/202504/38812","https://www.amazon.com/Disney-Lorcana-Quest-Wonders-Illumineers/dp/3380000027"],""),
 ("concept:entangled-glimmer","Entangled glimmers","","official","Ursula が率いる群れ（Deep Trouble）。\n  - 原文: \"her horde of entangled glimmers\"",["character:ursula","media:iq-deep-trouble","concept:glimmer"],["https://www.disneylorcana.com/en-US/product/deep-trouble"],"set:04-ursulas-return"),
 ("concept:hexwell-crown","Hexwell Crown","","secondary","Jafar の力の源となっている王冠。Palace Heist で Illumineers が奪還する。",["character:jafar","media:iq-palace-heist","set:08-reign-of-jafar"],["https://icv2.com/articles/reviews/view/59846/review-disney-lorcana-tcg-illumineers-quest-palace-heist-card-game-expansion"],"set:08-reign-of-jafar"),
 ("concept:ink-drops","Ink drops","","official","Set14 Hyperia City の新メカニクス。物語上の意味は未確認。",["set:14-hyperia-city"],["https://www.disneylorcana.com/en-US/news/2026/08/d23-announcements"],"set:14-hyperia-city"),
 ("concept:inkcaster","Inkcaster","","official","r3-media が Set7 Lore カード記事の関連エンティティとして挙げた語。内容は raw に記述なし。",["set:07-archazias-island"],["https://www.disneylorcana.com/en-US/news/2025/02/2025-2-10_archazias-island-narrative"],"set:07-archazias-island"),
 ("faction:the-vine","The Vine","","secondary","棘のある蔓の敵。Piglet を攫い、内部に複数の部屋（chambers）を持つとされる。Vine アークは Great Hunny Rescue で完結。",["set:13-attack-of-the-vine","media:iq-great-hunny-rescue","character:piglet"],["https://screenrant.com/disney-lorcana-great-hunny-rescue-end-current-arc/","https://gamertagmythras.com/blog/disney-lorcana/lorcana-illumineers-quest-great-hunny-rescue"],"set:13-attack-of-the-vine"),
]:
    c=["内容未収集（名称のみ）"] if lid=="concept:inkcaster" else []
    ent(lid,en,ja,conf,summ,"",rel,srcs,first=first,conflicts=c,rawrefs=[V if lid in("location:great-illuminary","concept:floodborn","concept:lorebook","concept:illumineer","concept:lore","concept:inkcaster","location:archazias-island") else IQ if lid in ("concept:entangled-glimmer","concept:hexwell-crown","faction:the-vine") else EV])

exec(open(os.path.join(os.path.dirname(__file__),'layer2.py')).read())
def yl(xs): return "[" + ", ".join(xs) + "]"
def q(s): return '"' + s.replace('"','\\"') + '"'
for e in E:
    t,slug = e["id"].split(":",1)
    p = os.path.join(KB, DIRS[t], slug+".md")
    fm = [ "---", f"id: {e['id']}", f"names: {{en: {q(e['en'])}, ja: {q(e['ja'])}}}", f"type: {t}",
           f"first_appearance: {e['first']}", f"related: {yl(e['related'])}", "sources:"]
    fm += [f"  - {s}" for s in e["sources"]]
    fm += [f"confidence: {e['conf']}"]
    x=e["extra"]
    if "release" in x: fm.append(f"release: {x['release']}")
    if "coverage" in x: fm.append("coverage: {" + ", ".join(f"{k}: {v}" for k,v in x["coverage"].items()) + "}")
    if "motivation" in x:
        m=x["motivation"]; fm.append(f"motivation: {{summary: {q(m['summary'])}, source: {q(m['source'])}, confidence: {q(m['confidence'])}}}")
        fl=e.get("flavor_items",[])
        fl=[f for f in fl if f["rank"]=="A"][:8] or fl[:5]
        if fl:
            fm.append("flavor:")
            fm += [f"  - {{card: {q(f['card'])}, set: {f['setid']}, source: {q(f['src'])}}}" for f in fl]
        else: fm.append("flavor: []")
    fm.append("conflicts:" + ("" if e["conflicts"] else " []"))
    fm += [f"  - {q(c)}" for c in e["conflicts"]]
    fm += [f"raw: {yl([r if r.startswith('raw/') else R+'/'+r for r in dict.fromkeys(e['rawrefs'])])}", f"updated: {D}", "---"]
    body = ["## 概要", f"- [{e['conf']}] {e['summary']}", "", "## 時系列での登場", e["timeline"] or "- （未収集）", "", "## 関連"]
    body += [f"- [[{r}]]" for r in e["related"]] or ["- なし"]
    body += ["", "## 矛盾・未解決"] + ([f"- conflict: {c}" for c in e["conflicts"]] or ["- なし"])
    body += [f"- 注: {n}" for n in e.get("notes",[NOTE_UNVERIFIED])]
    if e.get("extra_body"): body += [""] + e["extra_body"]
    if e.get("flavor_items"):
        body += ["", "## カードフレーバー（r2-card-flavor / 公式カードカタログ, official）"]
        for it in e["flavor_items"]:
            body.append(f"- [{it['rank']}] **{it['card']}**（{it['setid']} {it['num']}）")
            body.append(f"  - 原文: {it['en']}")
            if it.get('ja'): body.append(f"  - 日本語公式訳: {it['ja']}")
            body.append(f"  - 要約: {it['sum']}")
    open(p,"w").write("\n".join(fm+[""]+body)+"\n")
import json; json.dump([{k:e.get(k) for k in("id","en","ja","conf","sources","first","streams")} for e in E], open(sys.argv[2],"w"), ensure_ascii=False)
print(len(E))
