# r5-questions（Wave 2・問い駆動の検証）

1 問 1 ファイル。各ファイルの中身は「結論・確度・根拠の連鎖・反証・残った謎」。

| # | 問い | 状態 | 一行結論 |
|---|---|---|---|
| q01 | Archazia の正体 | 解決（official） | 古代の Illumineer、最初の Illumineers の一人。フクロウは装束と称号（"the Owl"）。"giant owl" は子猫の視点の描写 |
| q02 | Curator と最初の Illumineers | 一部解決 | 用語と Archazia の生存は official。失踪理由は公式では未公開 |
| q03 | Vine の初出 | 解決（official） | Set11 Winterspell。Set10 は伏線（地下の森、Hana's Herborium）だけ |
| q04 | Set9 Fabled の物語 | 解決（official） | 大イルミナへの帰還と再録の入門セット。筋は進まず、Set10 から新アーク |
| q05 | Quest of Wonders | 一部解決 | 作品世界の中の日記に Shanzay の余白注。書き手は失踪した師 Archazia を探す。裏切りの中身は未入手 |
| q06 | Inkcaster | 解決（official） | Illumineer がグリマーを呼び出す個人の道具で、持ち主の興味に合わせた形をしている（Set14 #143 で公式に確認） |
| q07 | 英語版の発売日（gaps P1 #5） | 解決（official） | Set1〜14 と予定の Set15・Cosmic Quest。archive との食い違い 3 件を記録 |
| q08 | 公式本文によるセット別の骨格（gaps P1 #1） | 解決（official） | Set1〜15 の公式要約を表にした。full 候補は Set2,3,4,7,8,10,11,13 |
| q09 | Pegasus プロモの版名 | 解決（official） | Pegasus＝Searching High and Low、Peter Pan＝Searching Far and Wide（wiki は入れ替えた誤り） |
| q10 | Martin・Shanzay・Venturo の役割（P2 #7） | 解決 | Martin＝音楽家で洪水の当事者、のちにリーダー。Shanzay＝神秘・記録。Venturo＝発明家。Cordelia・Amazu・Hana も公式の Illumineer |
| q11 | Hyperia City の公式ストーリー（P2 #10） | 解決（骨格） | ink drops の発見と Khan Industries による独占。裏路地の暗躍。新しい Illumineers が大勢到着 |
| q12 | the Council の正体、Set13〜15 とのつながり | 一部解決 | Council＝The Queen のグリマーたちの評議会。Hades は単独の陰謀家で Set15 の黒幕。Prophetic Vision の伏線は Hyperia City と ink drops |
| q13 | Reforged Crown と Hexwell Crown | R3 が決着（raw/r3-media/20261212-official-verification-via-r1.md） | 欠番（統制の指示でスキップ） |
| q14 | mixed ink、Story Star、支配の 3 型 | 解決 | mixed ink＝Vine の原動力。Story Star は捕らわれる側。支配は Ursula＝entangle、Jafar＝催眠と幻影、Vine＝複製 |
| q15 | Case Files の隠し大文字 | 一部解決 | 太字の D・O・S・B（#1〜#4）。正解は Sleepy Hollow（公式）。文字から正解への変換は未解決 |
| q16 | 悪役のルールの欠番 | 解決 | 9 個が判明（最大 13）。3・7・10・11 は 2026-12 時点で未発表 |
| q17 | アリエルの異変、行方不明の人魚 | 一部解決 | アリエルが Whisper になり、声を取り戻す流れ。人魚の結末は公式では未回収 |
| q18 | 三叉槍の「影」、Ursula の解放 | 一部解決 | 経路：洪水で流出 → 影が回収 → 裏切られたグリマーから Jetsam が奪う。影の正体は未公表。Ursula は Martin が開けた本から解放された可能性が高い |
| q19 | Winterspell の凍結の術者 | 解決 | 術者は Elsa。mixed ink のせいで暴走した。Shanzay は Elsa を呼んだ側（推論） |
| q20 | 王冠片の入手順と、Jafar 敗北後の王冠 | 順番は解決 | 割れる → Jafar が片方 → フクロウが島へ運んだ片方を Basil が回収 → Hexwell で再鍛造。敗北後の行方は未記載 |
| q21 | Ursula を裏切った女性グリマー、Basil の催眠 | 解決（構図） | 裏切ったのはもう 1 体の Ursula。催眠は Set7 と Set8 の間に解けた（推論） |
| q22 | Case Files の D/O/S/B の解読 | 未完（中断） | 調べた事実：ドイツ語版の Case File には太字の文字が無い（英語だけの仕掛け）。Set10 #4 は Headless Manhorse（偶然の可能性）。文字の意味は未解読 |
| q23 | Set3 の「影」と lorebook | 未完（中断） | 手がかり：P1 #8 Mickey – Detective "Wherever the seaweed had come from…"。Ursula は Storyborn と Dreamborn の 2 体（q21） |

## 補足
- 統制の担当整理によれば、q07（発売日）と q08（セット別の骨格）は R1、q10（人物）は R6、q11（Hyperia City）は R1 の担当。R5 のファイルは参考として残す。
- q12 以降のカードデータは bertcafecito/disney-lorcana-datahub（Lorcast 2026-12-01 スナップショット。能力テキスト入り）を使った。

## data/
- （公式記事の全文ダンプは、再配布を避ける統制の方針により削除した。各自 WP REST API から取得すること。索引は R1 の wp-index.json を使う）
- `kw.py`: 使い方は `python3 -I kw.py <手元で取得したダンプ> "<regex>" 300`。キーワードの前後の文脈を表示する。

## 情報源のコツ
- 一番効いたのは WP API。旧 /en-US/story/* は 404。wiki.mushureport.com と miniaturemarket は proxy 403。web.archive.org は fetch ツールが拒否。
- 公式記事の Case File #1–4（Set10）には大文字の隠し文字がある（founD / visiOns / mySterious / lore Book）。謎解きの仕掛けとみられるが、未解読。
