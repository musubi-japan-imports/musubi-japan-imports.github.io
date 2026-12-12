---
stream: r5-questions
question: "Q01 Archazia の正体：巨大なフクロウか、第一世代の Illumineer か"
collected: 2026-12-12
method: 問い駆動の検証。disneylorcana.com の WP REST API（posts 176 件・pages 58 件）を全件取得して grep。r2 のカード CSV（cards-flavor.csv）を grep
answer_status: resolved
confidence: official
entities: [character:archazia, location:archazias-island, concept:inkcaster, concept:illumineer, set:07-archazias-island]
---
## 結論
**両方とも正しく、矛盾していない。** 公式は Archazia を「古代の Illumineer」「最初の Illumineer の一人」と明言している。フクロウはその**装い（owl regalia）と象徴**。カードの「giant owl」は、グリマー（子猫 Toulouse）が彼女をそう見ているという視点の描写で、種族の定義ではない。島の人々は彼女を「the Owl」という称号で呼んでいる。
- 確度: **official（高）**。正体は公式本文で確定。「フクロウの姿をした人」か「フクロウそのもの」かは文章からは決めきれない（下の「残った謎」）。

## 根拠の連鎖
1. [official] 公式ナラティブ記事 "Enter Archazia's Island"（2025-02-06）
   - 原文: "a figure cloaked in elegant owl regalia greets you. Her wings stretch wide in welcome, but her eyes, hidden behind a mask…"
   - 原文: "Meet Archazia, an ancient Illumineer with wisdom from a forgotten age."
   - 要約: フクロウの装束をまとい、仮面で目を隠した人物。古代の Illumineer。
   - 出典: https://disneylorcana.com/en/news/2025/02/2025-2-10_archazias-island-narrative/ （2026-12-12 取得, WP API）
2. [official] 公式記事 "Dual-Ink"（2025-02-10）の "The Story Behind Dual-Inkcasting" 節
   - 原文: "they meet the titular Archazia – one of the original Illumineers and owner of the mysterious inkcaster."
   - 要約: 最初の Illumineer の一人で、謎めいた inkcaster の持ち主。挑戦を越えた者に、失われた技法 dual-inkcasting を教える。
   - 出典: https://disneylorcana.com/en/news/2025/02/2025-2-10_dual-ink/ （2026-12-12 取得）
3. [official] 同じ記事に、城が "a mysterious owl-shaped castle" とある。Art Set Lead のインタビューにも "Archazia is a Sapphire-Emerald Illumineer" とある（WP API の全文 grep で確認）。
4. [official] カードのフレーバー（r2 CSV = 公式カードカタログ）
   - Set7 #165 Toulouse – Artistic Kitten: "Archazia was fun, even if she was a giant owl."
   - Set7 #46 Tanana: "Pay attention to the Owl and see what she can teach you." / #112 Duchess: "What can you learn about the Owl from the house?" / #144 Sir Kay: "An owl in charge? Pshaw."
   - Set7 #8 Suzy: Archazia が魔法の糸を与える（人のように振る舞う）。Set7 #76 Archimedes: "Archazia's library"。Set8 #120 Jeweled Collar: "Archazia created many wondrous things"。
   - Set6 #79 Basil – Hypnotized Mouse: "Footprints from a large . . . owl? … crossed the Azurite Sea and absconded with the crown!"（催眠状態の Basil の推理）
   - 出典: raw/r2-card-flavor/data/cards-flavor.csv（origin/claude/lorcana-raw-r2-card-flavor）

## 反証の検討
- 「giant owl」を文字どおりに取ると「フクロウ＝種族」になる。ただしこれは子猫の内心の語りで、公式本文には owl regalia（装束）、wings、mask と並べて書かれている。翼が装束の一部か本物かは本文からは決められない。
- wiki の「第一世代 Illumineer」は、公式の "one of the original Illumineers" と一致する（二次情報が公式で裏付けられた）。
- r2 の索引ラベル「巨大フクロウの創造者」は誤り。Archazia 自身が owl として描かれており、フクロウを作った人ではない（kb の注記どおり）。

## 残った謎
- 翼が本物か装束か（人間なのか、変身しているのか）。Quest of Wonders の本文で確認したい。
- 最初の Illumineers の一人なのに、なぜ島に残り、Curator と一緒に消えなかったのか（→ Q02）。
- Set6 の Basil は「大きなフクロウが王冠を持ち去った」と推理している。Hexwell Crown を島へ運んだのは Archazia（または彼女の使い）なのか。Set8 では Jafar が「Archazia の宮殿の奥」で王冠を鍛え直している（公式記事 https://disneylorcana.com/en/news/2025/05/2025-5_narrative/ ）。
- Quest of Wonders の宣伝文には「失踪した師 Archazia」とある（→ Q05）。いつ失踪したのか、Set7 の出会いの前か後かは未確定。

## 情報源メモ
- WP REST API が一番効いた。英語版の記事・製品ページは本文ごと 234 件取れる。旧 /en-US/story/* は現行サイトでは 404。
