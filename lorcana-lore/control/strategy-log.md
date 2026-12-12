# 戦略ログ（統制セッション）

## Wave 1（2026-12-12 開始）
仮説：ストーリーは「公式サイトの story ページ」「セットごとの物語記事・動画」「カードのフレーバーテキスト」「小説・コミック・Illumineer's Quest などの関連作品」「コミュニティの整理」に分散している。手法ごとに調査を分け、どの手法がよく効くかを比べる。

| stream | 手法 | 狙い |
|---|---|---|
| r1-official-story | 公式サイト巡回（disneylorcana.com の story・news の narrative 記事、各言語版） | 正史の骨格を作る |
| r2-card-flavor | カードデータベースからフレーバーテキストとストーリー性のあるカードを抽出（セット別） | カードに埋め込まれた物語の断片 |
| r3-media | 小説、コミック、Illumineer's Quest、Collector's Guide、公式動画、イベントの物語 | 本編外メディアの網羅 |
| r4-community-ja | ファン wiki（Mushu Report 等）・TV Tropes・Reddit・日本語情報源 | 二次整理と日本語名称の確定、手がかりの拾い上げ |

初期の手がかり（検索 1 回分）：
- 公式 story：https://www.disneylorcana.com/en-US/story （章ページ例 /story/magic, /story/roar, /story/shimmering）
- 公式 narrative 記事例：https://www.disneylorcana.com/en-GB/news/2025/02/2025-2-10_archazias-island-narrative
- ファン wiki：https://wiki.mushureport.com/
- 2026 年のセット：Winterspell（2月）、Wilds Unknown（5月）、Attack of the Vine!（7月）、Hyperia City（10月予定）、Illumineer's Quest: The Great Hunny Rescue。日付は要検証。

## 結果と次の手
（ラウンドごとに追記）

### 2026-12-12 01:30 ラウンド1 中間
- R3 の報告: WebFetch と curl はどちらも proxy 403 で、公式・wiki・小売のページ本文と PDF が読めない。効いたのは WebSearch の要約、Amazon など小売の商品説明、ICv2 や Goonhammer のレビュー。
- R3 の発見: 小説・コミックは無い。物語を載せた書籍は Collector's Guide 1–4 / 5–8 / 9–13 と Quest of Wonders lorebook。Illumineer's Quest は Deep Trouble / Palace Heist / Great Hunny Rescue。
- 統制の対応: update_environment で許可ホストを追加しようとしたが、環境サービスに拒否された。ユーザーに手動での設定を依頼中。
- 暫定方針（全調査セッションへ通知済み）: WebSearch の要約を主に使い、文に [via search summary] を付ける。GitHub・npm・PyPI 上のデータを活用する。読めなかった URL は blocked-urls.md に残し、ネットワークが開いたら再巡回する。
