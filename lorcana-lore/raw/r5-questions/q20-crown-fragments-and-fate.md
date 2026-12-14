---
stream: r5-questions
question: "Q20（Wave 3）Jafar の敗北後、王冠はどうなったか。Jafar が王冠片を手に入れた順番"
collected: 2026-12-14
method: Set4〜8・Q1・Q2 のカード（datahub と r2 CSV）と公式記事を時系列に並べて突き合わせた
answer_status: resolved（入手の順番）/ unresolved（敗北後の行方）
confidence: official（順番の骨格）/ community（つなぎの推論）
entities: [concept:hexwell-crown, concept:reforged-crown, concept:hexwell, character:jafar, character:basil, character:archazia, character:ursula]
---
## 結論：王冠の経路
| # | 時点 | 出来事 | 根拠 |
|---|---|---|---|
| 0 | Set4・Q1 | Ursula が Hexwell Crown をかぶり、"deeper magic" を解き放つ | Q1 #29 "When she placed it on her head, Ursula felt a rush of power" |
| 1 | Set4→5 | Ursula の敗北で王冠は**壊れて 2 つに割れる**（半分ずつの Half Hexwell Crown） | Set5 #65 Half Hexwell Crown "The broken crown holds dark and mysterious powers." |
| 2 | Set5（祝祭） | Basil が王冠の欠片を発見する | Set5 #166 Basil's Magnifying Glass "I say, a piece of the Hexwell Crown!" |
| 3 | Set5 | **Jafar が片方を手に入れ**、Basil を催眠にかけてもう片方を探させる | 公式 "After seizing one piece of the Crown, Jafar uses his snake staff to hypnotize a Basil glimmer into finding the other half." / Set5 #59 "Suddenly, Basil felt a strong desire to find the broken crown." / #94 "I . . . can . . . bring . . . it . . . to . . . him." |
| 4 | Set6 | Jafar が「もう片方は Inklands にある」と透視する。片方の力では足りない | Set6 #64 "I see the other half, in the Inklands. Quick, my tiny companion! Fetch me that crown!" / #193 "With both halves… I could rule all of Lorcana!" |
| 5 | Set6 | もう片方は**大きなフクロウ**が Azurite Sea を越えて持ち去っていた | Set6 #79 Basil – Hypnotized Mouse "Footprints from a large… owl? … absconded with the crown!" |
| 6 | Set7 | Archazia の島で、Basil が「最後の欠片」を見つけて Jafar に渡す | Set7 #93 Basil – Secret Informer "The final part of the crown! Jafar will be pleased." / #190 Jafar "At last, both halves of the crown belong to me!" |
| 7 | Set7→8 | Archazia の宮殿の奥の Hexwell（伝説の鍛冶場）で、2 つの欠片を融合して**再鍛造**する | Set7 #83 Restoring the Crown "The Hexwell surged with pure creative energy, fusing the crown's pieces" / 公式 "Sneaking into the depths of Archazia's palace, Jafar reforged the Hexwell Crown" |
| 8 | Set8・Q2 | Jafar は Supreme Sorcerer になる。Illumineers が **Reforged Crown** を盗み返す | 公式 Palace Heist "snatch the Reforged Crown before he becomes all-powerful" / Set8 #158 Wasabi "while we steal the crown" |

**入手の順番の答え:** ① 1 つ目の半分（Set5。どこで手に入れたかはカードに無い。Basil が祝祭で見つけた欠片を、催眠で Jafar に運ばせた可能性が高い）→ ② もう半分（フクロウ＝Archazia の側が島に持ち帰っていたものを、Set7 で Basil が回収）→ ③ Hexwell で融合。
- Q01 との接続: 「フクロウの足跡」は、**Archazia（または使い）が王冠の片方を島へ回収していた**と読める。Archazia の鍛冶場は "talismans… if the wrong hands grasp them, as the Ursula glimmer once did with the Hexwell Crown, chaos will follow" と公式記事で語られている。王冠の出どころが Archazia の鍛冶場（Hexwell）だったと考えると筋が通る（community）。

**敗北後の王冠: 公式には未記載（未解決）。** Palace Heist の勝利条件は「王冠を Jafar から遠ざける」で、王冠を奪い返すところまでしか書かれていない。Set9 以降のカードと公式記事に Hexwell Crown や Reforged Crown の言及は無い（全件 grep 済み）。Q2 #6 Jafar – Spectral Sorcerer "You didn't think this was over, did you?" は、王冠を奪われた後も Jafar が抵抗したことを示すだけ。
- 手がかり: Set8 の booster に入っている lore card 20 枚（"the epic tale of a high-stakes rescue"、公式記事 2025-05）に結末がある可能性が高い。カード本文は未入手。

## 残った謎
- lore card 20 枚の本文（Reign of Jafar の結末）。
- 王冠は Archazia の鍛冶場に戻されたのか、また壊されたのか。
