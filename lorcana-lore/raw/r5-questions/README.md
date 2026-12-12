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

## data/
- `disneylorcana-wp-en-20261212.txt`: disneylorcana.com の WP REST API（posts 176 件、pages 58 件、英語）を本文ごと平文化したもの。2026-12-12 取得。`=== <date> <url>` で区切ってある。
- `kw.py`: 使い方は `python3 -I kw.py data/disneylorcana-wp-en-20261212.txt "<regex>" 300`。キーワードの前後の文脈を表示する。

## 情報源のコツ
- 一番効いたのは WP API。旧 /en-US/story/* は 404。wiki.mushureport.com と miniaturemarket は proxy 403。web.archive.org は fetch ツールが拒否。
- 公式記事の Case File #1–4（Set10）には大文字の隠し文字がある（founD / visiOns / mySterious / lore Book）。謎解きの仕掛けとみられるが、未解読。
