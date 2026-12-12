_Mapper の手書き分析（kb スナップショット: archive 37fe5a7。r1 初回（Set1〜4）・r2・r3・r4 を取り込んだ後。エンティティ 148 件）。下の「自動検出」の一覧と合わせて読む。_

### 全体の所見
- **r1（公式ストーリー）が初めて入った。** Set1〜4 の公式の筋が partial になり、Set1〜4 と Set14 の英語版発売日が入った。official_story はまだ full が 1 つも無い。Set5 以降の公式ストーリー本文は手つかず。
- **情報源の地図が変わった:** disneylorcana.com は 2026-08 頃に WordPress へ移行し、旧 `/story/*` 章ページはすべて 404 になっている。r1 によると WP REST API（`/wp-json/wp/v2/posts`、`/pages`）で投稿を一覧できる。kb の旧 URL（`/en-US/...`）はリンク切れの可能性がある。**次の調査は WP API の投稿一覧から narrative 記事をセット別に洗い出すのが最も効率がよい。**
- **決着したこと:** Pegasus のプロモ名、Great Hunny Rescue の発売日（10-02）、Collector's Guide 9–13 の収録内容、Quest of Wonders の形式。Martin は Illumineer。セット番号。
- **物語の骨格**（kb/timeline.md の B 表 0〜13）: Curator → 洪水 → インクランド → Ursula と王冠 → Chromicons → アズライト海 → Archazia の島 → Jafar → Whispers → Vine（Set11〜13）→ Hyperia City。Set1〜4 は r1 で公式に裏付けられつつある。Set5〜14 はカード断片と二次情報に頼っている。

### 優先度つきの問い（上位 10）
| # | 優先 | 問い | 当たる情報源 | 検索クエリ・手順案 |
|---|---|---|---|---|
| 1 | P1 | Set5〜14 の公式 narrative 記事の本文（r1 の続き）。official_story を full にできるか | disneylorcana.com の WP REST API（`/wp-json/wp/v2/posts?search=narrative`、`?search=<セット名>`）、Player's Guide PDF | `/wp-json/wp/v2/posts?search=Shimmering%20Skies` / `site:disneylorcana.com/en/ narrative` |
| 2 | P1 | 英語版の発売日が無いセット（Set5〜13・Gateway）。日本語版の日付は入っている | 公式 WP の news 投稿、Ravensburger のプレスリリース、ICv2 | `/wp-json/wp/v2/posts?search=release` / `site:icv2.com "Disney Lorcana" "Azurite Sea" release` |
| 3 | P1 | Ursula 敗北後の王冠片の行方。公式エピローグ（検索要約）では Illumineers が回収して Hall of Lorcana で保護、wiki では Archazia。Set6 の「フクロウが王冠片を運んだ」とどうつながるか | r1 が見つけた公式エピローグの本文、Set5〜6 の narrative 記事 | `Lorcana Ursula's Return epilogue crown Hall of Lorcana` |
| 4 | P1 | Archazia の正体（公式カードでは巨大なフクロウ、wiki では第一世代 Illumineer、砂時計に閉じ込められる）。短編「Encountering Archazia」の内容 | Collector's Guide 5–8 の短編、Set7 の narrative 記事 | `"Encountering Archazia"` / WP API `?search=Archazia` |
| 5 | P1 | the Council（悪役の評議会、Set12 初出）の正体・構成員と、Set14 の Prophetic Vision の伏線 | Set12〜14 の narrative 記事、カード全文 | `Lorcana "the Council" villains` / WP API `?search=council` |
| 6 | P1 | Curator と最初の Illumineers の正体・過去・失踪理由 | ルールマニュアル、Lorecast の物語回、Set10 の研究室関連 | `Lorecast Curator` / WP API `?search=Curator` |
| 7 | P1 | Set3 で三叉槍を奪った「謎の影」の正体、Ursula が大イルミナから解き放たれた経緯（どちらも公式の記述が無い） | Set3〜4 の公式ストーリー（r1 の続き）、Deep Trouble の物語 | `Lorcana Into the Inklands trident shadow` |
| 8 | P2 | the Vine の初出は Set10 か Set11 か | Set10〜11 の narrative 記事 | WP API `?search=Vine` |
| 9 | P2 | 日本語の公式表記を確定する（日本語名が無いもの 105 件。map/missing-ja.md を R4 に渡し済み）。大イルミナ／グレート・イルミナリー、シャンザイ／シャンサイ、ヴェンチュロ／ヴェンチューロ | takaratomy.co.jp、ショップの単品ページ | missing-ja.md を参照 |
| 10 | P2 | Collector's Guide の短編 5 本のあらすじと対応セット（うち 2 本は掲載媒体が矛盾）。Guide 9–13 の発売日（2026-11-01 か、2027-02-01 に延期か） | 公式 WP の投稿、版元の商品ページ | WP API `?search=short%20story` / `"Collector's Guide" "Sets 9-13" delay` |

### P2〜P3（そのほか）
- P2 悪役のルールの欠番 3・7・10・11 番。Set10 のアリエルの異変。行方不明の人魚（Set3）の結末。
- P2 Palace Heist の王冠は Reforged Crown か Hexwell Crown か（再鍛造版と推定）。
- P2 Martin・Shanzay・Venturo の役割。Quest of Wonders の語り手と陰謀の中身。Inkcaster が物語上で何を指すか。
- P3 動機の記述があるキャラはごく一部。Beast's Castle の花の伏線。日本語版独自のフレーバー（Lantern）。孤立しているエンティティ（Elsa、Maleficent、Mickey、Queen of Hearts 等）。「Illumineer Tales」は実在するか。
- 運用: kb の出典にある旧 `/en-US/` URL を、WP 移行後の `/en/` URL に置き換える（保管向け）。
