_Mapper の手書き分析（kb スナップショット: archive bedb70b、r2（全件精読の補遺）・r3・r4 を取り込んだ後。エンティティ 148 件）。下の「自動検出」の一覧と合わせて読む。_

### 全体の所見
- **前回から解決したこと:** セット番号（Wilds Unknown=12 / Attack of the Vine!=13）。フレーバーテキストが Set1〜14 で揃った（r2、公式カードカタログ由来で本文確認済み）。物語内の出来事順（timeline B 表 0〜13）。Martin は Illumineer で確定（r2 が自ら訂正）。Set14 は Port Authority・Cordelia・Khan Industries などで物語の要点が入った。
- **物語の骨格（kb/timeline.md B 表）:** Curator が大イルミナを建てる → Illumineer の召喚（Set1）→ Martin が lorebook を開けて洪水と Floodborn（Set2）→ インクランド探索（Set3）→ Ursula と Hexwell Crown（Set4）→ Chromicons で修復（Set5）→ アズライト海（Set6）→ Archazia の島と Coils（Set7）→ Jafar の治世（Set8）→ Whispers と研究室（Set10）→ Vine と凍結（Set11）→ Vine の拡大と Amazu（Set12）→ Vine アーク完結（Set13）→ Hyperia City（Set14）。
- **B 表で抜けている所:** Set9（Fabled）の物語上の出来事が無い。
- **一番大きな穴は公式ストーリー本文**（r1 がまだ届いていない）。official_story は全セット partial で、full が 1 つも無い。カードの断片はそろったが、公式 story ページ・narrative 記事の本文による骨格の裏付けが無い。
- **検索要約経由で本文が未確認のもの:** r3 由来 66 件、r4 由来 19 件。

### 優先度つきの問い（上位 10）
| # | 優先 | 問い | 当たる情報源 | 検索クエリ案 |
|---|---|---|---|---|
| 1 | P1 | 公式 story 章と narrative 記事の本文で、timeline B 表 0〜13 の骨格を裏付ける。official_story を full にできるセットはどれか | disneylorcana.com/en-US/story（magic / roar / shimmering 等の章）、/news の narrative 記事、Player's Guide PDF（files.disneylorcana.com） | `site:disneylorcana.com/en-US/story` / `site:disneylorcana.com news narrative 2024` / `site:files.disneylorcana.com players guide` |
| 2 | P2 | Set9 Fabled は再録が中心（timeline A 表）。新しい物語要素があるのか、まったく無いのかを確かめる | Fabled の公式発表記事、新規カード一覧 | `site:disneylorcana.com Fabled reprint new cards story` |
| 3 | P1 | Archazia の正体。公式カードでは巨大なフクロウ、wiki では第一世代 Illumineer で「砂時計に閉じ込められる」（secondary）。両立するのか。短編「Encountering Archazia」に答えがあるか | Set6・7 のカード本文、Quest of Wonders の公式説明、Set7 の narrative 記事 | `Archazia owl Illumineer Lorcana` / `site:disneylorcana.com Archazia` |
| 4 | P1 | Curator と最初の Illumineers の正体・過去・失踪理由（r4 open mysteries #1, #2）。建設と失踪は secondary にとどまる | ルールマニュアル（official）、Lorecast の物語回、Set10 の研究室関連カード | `Lorcana Curator disappeared first Illumineers` / `Lorecast Curator story` |
| 5 | P1 | 英語版の各セット発売日（ほぼ全部が未収集） | 公式 news、Ravensburger のプレスリリース、ICv2 | `site:icv2.com "Disney Lorcana" release date` / `site:ravensburger.us Lorcana release` |
| 6 | P1 | the Vine の初出は Set10（二次情報）か Set11（カード）か。Whispers in the Well の時点で Vine は示唆されているか | Set10 の narrative 記事・公式動画、Set10 カード全文 | `"Whispers in the Well" Lorcana Vine story` |
| 7 | P2 | Martin・Shanzay・Venturo の 3 人の役割と、Venturo の公式な扱い（Martin が Illumineer であることは確定済み） | 公式 story、Set7 の Coils 関連カード、ルールブック | `Lorcana Martin Shanzay Venturo Illumineers` / `"Venturo" site:disneylorcana.com` |
| 8 | P2 | 日本語の公式表記を確定する。大イルミナ／グレート・イルミナリー、シャンザイ／シャンサイ、ヴェンチュロ／ヴェンチューロ、Chromicon・Hexwell Crown のカタカナ、Hana・Amazu の和名。日本語名が無いエンティティは約 70 件 | takaratomy.co.jp の公式サイト（disneylorcana.jp は運営者が未確認）、日本語版のカードテキスト | `site:takaratomy.co.jp ロルカナ 大イルミナ` / `ロルカナ クロミコン` / `ロルカナ ヘックスウェル` |
| 9 | P2 | Quest of Wonders の形式・語り手・陰謀の中身。Inkcaster が物語上で何を指すか | 版元の商品ページ、レビュー、ルールブックの用語集 | `"Quest of Wonders" review Rayyan` / `Lorcana inkcaster lore meaning` |
| 10 | P2 | Set14 Hyperia City の公式ストーリー本文（カード断片だけで、関連メディアは 0 件）、Gateway（g1）の位置づけ | Set14 の narrative 記事、D23 2026 パネルの記事 | `"Hyperia City" Lorcana narrative Port Authority` / `Lorcana Gateway set story` |

### 新しく入った問い（archive bedb70b）
- P1 the Council（悪役の評議会、Set12 初出）の正体と構成員。Set14 の Prophetic Vision の伏線とどうつながるか。クエリ案: `Lorcana "the Council" villains Wilds Unknown` / `Lorcana villain council lore`
- P2 悪役のルール（Rules of Villainy）の欠番 3・7・10・11 番。全カードの精読で番号を埋める。クエリ案: `Lorcana "Rule #3" villain flavor text`
- P2 Set10 でのアリエルの異変は何か。行方不明の人魚（Set3）の結末。
- P3 Beast's Castle の花の伏線の回収先。

### 前回入った問い（archive 946a5dc）
- P2 Collector's Guide の短編 5 本（A Fantastic Discovery、Adventures on the Horizon、Encountering Archazia、The Mole and the Street Rat、The Vanishing Act）のあらすじと、どのセットの物語に当たるか。2 本は掲載媒体（公式サイトか Collector's Guide か）が矛盾している。クエリ案: `site:disneylorcana.com "The Vanishing Act"` / `Lorcana short story "A Fantastic Discovery"`
- P2 Palace Heist の王冠は Reforged Crown か Hexwell Crown か（同じ物の別名か、Set7 で復元された王冠か）。

### P3（余裕があれば）
- 動機の記述があるキャラは Ursula・Jafar・Rayyan・Curator の 4 件だけ。ほかの 24 件は空。
- 日本語版と英語版でフレーバーが異なる例（Lantern）がある。ほかにも日本語版独自のフレーバーがないか調べる。
- 孤立しているエンティティ（Elsa、Maleficent、Mickey、Queen of Hearts、Lorecast、Companion App など）がどのセットとつながるか（first_appearance を埋める）。
- 「Illumineer Tales」動画シリーズは実在するか（根拠は community だけ）。
