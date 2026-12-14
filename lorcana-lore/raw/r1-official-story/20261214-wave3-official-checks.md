---
stream: r1-official-story
topic: wave3-official-checks
collected: 2026-12-14
method: WP REST API を再取得し、/wp-json/wp/v2/search?search= で検索。2026-12-12 に取った全文コーパスを grep。Web 検索。他ストリームの raw を git grep で照合
queries: ["wp search: Martin, flood, Hades, Inkdark, Khan, Curator", "Rise of the Floodborn lore video Martin locked lorebook", "\"Roar of Rushing Ink\" Martin inkcaster lorebook opened flood Venturo Shanzay"]
---
## 事実

### 0. 公式サイトの更新状況
- [official] 2026-12-14 時点で、新しいニュース投稿は 2026-12-07 の World Championship Recap が最新。2026-12-12 の取得から増えていない。
  - 出典: https://disneylorcana.com/wp-json/wp/v2/posts?per_page=10 (2026-12-14 取得)

### 1. 公式の「Lore Guide」PDF がある（新発見、未読）
- [official] 公式 Resources ページに "CORE - Lore Guide Document.pdf" へのリンクがある。英語版の総合ルール（Comprehensive Rules）の 2026 年版も同じ場所にあり、リンクがあるのは DE/FR/IT 版と、EN の更新版 CRUpdate_EN_Oct-2026.pdf。ほかにセットごとの Release Notes の PDF も並んでいる。
  - URL: https://files.disneylorcana.com/CORE%20-%20Lore%20Guide%20Document.pdf
  - 出典: https://disneylorcana.com/en/resources/ （WP API の pages からリンクを抽出、2026-12-14）
  - エンティティ: [[media:core-lore-guide]]
- 状態: files.disneylorcana.com を環境の許可リストに追加した後も、ダウンロードはセッションの権限判定で拒否された。**本文は未読。** ユーザーの許可が必要。
- 意義: キュレーターの世界創造（課題 3）と、洪水を起こしたのは誰か（課題 2）の決着に直結する可能性が高い。

### 2. 洪水を起こしたイルミニアは誰か
- [official] WP の全文（posts 176 件、pages 58 件）で、"Martin" を物語の文脈で書いているのは flood-ink-evolved（2026-06-23）だけ。そこには 3 人がロルカナに来て間もなく、混合インクが「誤って（mistakenly）」流れた、とあるだけで、誰が起こしたかは書かれていない。
  - 原文: "Soon after Illumineers Shanzay, Martin, and Venturo arrived in the realm of Lorcana, magical mixed ink mistakenly flooded through the halls of the Great Illuminary"
  - 出典: https://disneylorcana.com/en/news/2026/06/flood-ink-evolved/ （WP 検索 "Martin" の結果は 3 件で、残り 2 件は大会レポートに出てくる同じ名前の人物）
- [official] Collector's Guide 1–4 の公式あらすじは「イルミニアの 1 人が好奇心から誤って洪水を解き放った」と書き、名前は伏せている。
  - 原文: "Driven by curiosity, however, one of them accidentally unleashes a flood of magical ink."
  - 出典: https://disneylorcana.com/en/product/books/
- [official] 製品ページ（Rise of the Floodborn）は、原因を「突然の爆発」として書いている。
  - 原文: "A sudden explosion rocks the Great Illuminary. Inside, magical ink crashes together and a flood rushes through the hallways."
  - 出典: https://disneylorcana.com/en/product/rise-of-the-floodborn/
- [official] 旧 /story/roar の検索要約では、マーティンが鍵のかかったロアブックの錠（歌の錠）に欠けた音をインクキャスターで奏でて開く。そのあと爆発と洪水が起き、マーティンはヴェンチューロを洪水から引き上げ、シャンゼイがバルコニーで合流する。本文は読めていない。
  - 出典: https://www.disneylorcana.com/en-US/story/roar（404。検索インデックスの要約による）
- [secondary] 公式のロア動画（2023-11）のキャプション "Martin finds a mysterious, locked lorebook hidden in the Great Illuminary…"（WDWNT の報道経由。r3 が記録済み）。
  - 出典: https://wdwnt.com/2023/11/new-lorcana-lore-video-rise-of-the-floodborn
- **判断:** 公式の現存テキストに「マーティンが洪水を起こした」と一文で書いたものはない。ただし次の 3 つを合わせると、マーティンがロアブックを開けたことが洪水のきっかけになった、という筋は公式の範囲で強く支えられる。
  - 公式あらすじの「1 人が好奇心から誤って解き放った」
  - 公式動画の「マーティンが鍵のかかったロアブックを見つける」
  - 公式章ページ（要約）の「マーティンが奏でて開く」
  - 加えて、カードの歌題 "Martin and the Flood"（set5、r2 が記録済み）
- conflict（見かけ上）: 原因の書き方が「爆発（explosion）」と「1 人が誤って解き放った」で違う。「ロアブックを開いた結果インクが混ざって爆発した」と読めば矛盾しない。順序は旧 /story/roar の本文か Lore Guide で確認が要る。

### 3. キュレーターの世界創造は英語版にもあるか → 未確認
- [official] WP の全文では、"Curator" は製品ライン "Curator's Collection" にしか出てこない（2 件）。物語の人物としての記述は 0 件。
  - 出典: https://disneylorcana.com/wp-json/wp/v2/search?search=Curator (2026-12-14)
- 英語版の総合ルールのミラー（GitHub の hexastix/disney-lorcana-tcg-resources）は、このセッションのリポジトリ範囲の外。追加はセッションの権限判定で拒否された。公式の files.disneylorcana.com（英語 CR の更新版と Lore Guide）も上のとおり未読。
- 照合の対象: r4 の用語集にある「キュレーターが世界を作り、ストーリー・スターの力で物語を集め再構築しようとした」（日本語版ルールマニュアル rulemanual_ss.pdf、タカラトミー）。英語の原文での確認はできていない。

### 4. Inkdark（set15）と Inkwell Caverns（set10）、Khan Industries とハデス、Hyperia City の「裏の何か」
- [official] 公式の書き方では場所が違う。インクダークは「インクランドの下の深み」（D23 ページ）、インクウェル洞窟は「大イルミナリーの奥深く」（Case File #3）。（20261212-round2-open-questions.md の 4 を参照）
- [official] "Khan Industries" は、カード名 Shere Khan – Khan Industries CEO の中にしか出てこない（デッキ記事と大会レポート）。ハデス、インクドロップ、インクダークとの関係を書いた公式文はない。
  - 出典: https://disneylorcana.com/en/news/2026/11/cats-of-hyperia-city/
- [official] Hyperia City の「裏」の公式文言は、"something nefarious is happening in the back alleys and waterways" と "who might be trying to get their paws on this precious resource" の 2 つだけ（12-12 の記録と同じ）。プレリリースボックスに入る物語用の小物は「町の地図」。
  - 原文: "In each new prerelease box, we like to include a special item to help immerse you in the set's story. For Hyperia City, we included a map of the town"
  - 出典: https://disneylorcana.com/en/news/2026/10/hyperia-city-prerelease-guide/ (2026-12-12 取得)
  - エンティティ: [[media:hyperia-city-town-map]]
- [official] Wilds Unknown のプレリリースボックスには「バイオームのポストカード」と「旅人のプロモ」が入っていて、物語に浸るための小物という位置づけ。
  - 出典: https://disneylorcana.com/en/product/wilds-unknown/

### 5. partial だったセットの補強（1・5・6・12・14・15・16）
- WP の全文と検索をもう一度当たったが、12-12 のファイルに書いた以上の物語文はない。追加で見つかったのは次のとおり。
  - [official] set14 と set15 の予告をまとめた一文 "In these new quests, you'll delve into the depths below the Inklands, soar among the story stars in the Cosmos, and more."（https://disneylorcana.com/en/d23/）
  - [official] set14 のプレリリースボックスに町の地図（上の 4）。
  - [official] セット 1〜8 の一般発売日の一覧（/en/product-archive/。20261212-round2-open-questions.md を参照）
- 判断: 1・5・6 の物語本文は旧 /story にしかない。12 は消えた 2026-04 の記事にある。14〜16 は公式がまだ予告段階。WP API での補強はここで頭打ち。残る道は Lore Guide の PDF、web.archive.org、Collector's Guide。

## 未確認・追加調査候補
- **最優先:** files.disneylorcana.com の "CORE - Lore Guide Document.pdf" と CRUpdate_EN_Oct-2026.pdf を読む。ユーザーの許可が要る。
- 旧 /story/roar の本文（ファン転載先 thegreatilluminary.nl と thecardtable.gg/lore が検索に出た。どちらも未許可のホスト）。

## 使えた/使えなかった情報源・検索のコツ
- ◎ WP の検索 API（/wp-json/wp/v2/search?search=）は、語が出てくるページを横断して一覧にでき、不在の証明に使える。
- ◎ /en/resources/ のリンク一覧から公式 PDF の在りかがわかった（Lore Guide、各言語の Release Notes、Comprehensive Rules）。
- × files.disneylorcana.com はホストを許可したあとも、ダウンロードが権限判定で拒否された。他リポジトリ（hexastix）の追加も拒否された。
