---
stream: r5-questions
question: "Q15（統制）Set10 の Case Files にある隠し大文字（D/O/S/B）の解読"
collected: 2026-12-12
method: WP REST API で 2025-09〜12 の全記事の HTML を走査した。単独の <strong> で囲まれた大文字 1 字と、単語の途中にある大文字を機械的に抽出。ALT テキストも確認
answer_status: partially-resolved（文字の全数と配置は確定。何の言葉かは未確定）
confidence: official（文字）/ community（解釈）
entities: [set:10-whispers-in-the-well, event:case-files-2025]
---
## 結論
- **隠し大文字は全部で 4 字。Case File #1〜#4 に 1 字ずつ、HTML の `<strong>` で太字にして埋め込まれている。** 同じ時期のほかの記事（2025-09〜12 の全記事）には無い。
  | 順 | 記事（日付） | 埋め込み箇所 | 文字 |
  |---|---|---|---|
  | #1 | CASE FILE #1 – Gargoyles（2025-10-14） | "you foun**D** creative and strategic ways" | D |
  | #2 | CASE FILE #2 – The Black Cauldron（2025-10-14） | "She's been having visi**O**ns of what is to come." | O |
  | #3 | Case File #3 Some Good Deduction（2025-10-16） | "these my**S**terious Whispers" | S |
  | #4 | Case File #4 – Whispers（2025-10-21） | "their lore**B**ook page" | B |
- **答え合わせの記事:** 2025-10-23 "DID YOU CRACK THE CASE?" に "Many of you were able to dissect the clues and uncover that indeed, glimmers from Sleepy Hollow will soon be part of the adventure." とある。つまり**謎解きの正解（公式）は「Sleepy Hollow が参戦する」**こと。
- **文字の読み:** D・O・S・B の 4 字だけでは "Sleepy Hollow" にならない。**SNS など WP の外にも手がかりがあったと推定する**（community）。4 字を含む候補として「BROM BONES＋D」「ICHABOD＋S」などは試したが、どれも決め手にならない。記事の順番どおりに読んだ "DOSB" の意味は不明。
- 確度: 文字は official で全数確認済み。正解が Sleepy Hollow であることも official。文字から正解への変換は未解決。

## 根拠
- https://disneylorcana.com/en/news/2025/10/2025-10-gargoyles/ ・ /2025-10-black-cauldron/ ・ /2025-10-ducktales/ ・ /2025-10-whispers-new-classifications/ ・ /2025-10-sleepy-hollow-reveal/ （WP API の content.rendered を `<strong>` で抽出。2026-12-12）
- 各記事の画像 ALT は普通のカード名だけで、手がかりは見つからなかった。
- WebSearch でも、この仕掛けを解説した二次情報は見つからなかった。

## 残った謎
- 公式 Instagram、X、Discord の Case File 投稿に残りの文字があるか（例えば H、E、A、L…）。
- #2 で Hen Wen を指す "keep an eye on that pig… visiOns" は、Set10 #161 Hen Wen's Visions（予知）の伏線でもある。
