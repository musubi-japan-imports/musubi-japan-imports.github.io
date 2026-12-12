---
stream: r5-questions
question: "Q07（gaps P1 #5）英語版の各セット発売日"
collected: 2026-12-12
method: WP API の全文で、セット名の近くにある日付と release / available / prerelease を抽出し、告知記事・製品ページ・product-archive を照らし合わせた
answer_status: resolved（Set1 の先行日だけ WP に無い）
confidence: official
entities: [set:01-the-first-chapter, set:02-rise-of-the-floodborn, set:03-into-the-inklands, set:04-ursulas-return, set:05-shimmering-skies, set:06-azurite-sea, set:07-archazias-island, set:08-reign-of-jafar, set:09-fabled, set:10-whispers-in-the-well, set:11-winterspell, set:12-wilds-unknown, set:13-attack-of-the-vine, set:14-hyperia-city, media:iq-deep-trouble, media:iq-palace-heist]
---
## 結論（英語版。「先行」は hobby 店・ゲーム店・Disney Parks のプレリリース）
| Set | 先行（hobby/prerelease） | 一般（everywhere/mass） | 主な出典 |
|---|---|---|---|
| 1 The First Chapter | 2023-08（日付は WP に無い） | 2023-09-01 | product-archive、"launched in August 2023"（release notes Fabled） |
| 2 Rise of the Floodborn | 2023-11-17 | 2023-12-01 | news/2023/09/s2-announcement、product-archive |
| 3 Into the Inklands | 2024-02-23 | 2024-03-08 | news/2023/12/s3-announcement-1、product/into-the-inklands |
| 4 Ursula's Return | 2024-05-17 | 2024-05-31 | news/2024/03/announcement-march-20-2024、product/ursulas-return |
| 5 Shimmering Skies | 2024-08-09 | 2024-08-23 | news/2024/06/s5-announcement、product/shimmering-skies |
| 6 Azurite Sea | 2024-11-15 | 2024-11-27（archive は 11-25） | news/2024/11/s6-announcement |
| 7 Archazia's Island | 2025-03-07 | 2025-03-21 | news/2025/02/2025-2-19_card-interview、product-archive |
| 8 Reign of Jafar | 2025-05-30 | 2025-06-06（archive は 06-05） | news/2025/05/2025-5_next-chapter |
| 9 Fabled | 2025-08-29 | 2025-09-05 | news/2025/08/2025-8-fabled-prerelease-primer、2025-5_next-chapter |
| 10 Whispers in the Well | 2025-11-07 | 2025-11-14 | news/2025/10/2025-10_whispers-in-the-well-press-release |
| 11 Winterspell | 2026-02-13 | 2026-02-20 | 同上、news/2026/01/winterspell-creative-spotlight |
| 12 Wilds Unknown | 2026-05-08 | 2026-05-15 | news/2026/01/2026-01-winterspell-press-release |
| 13 Attack of the Vine! | 2026-07-17 | 2026-07-24 | product/attack-of-the-vine |
| 14 Hyperia City | 2026-10-16 | 2026-10-23 | news/2026/09/…heads-to-hyperia-city、hyperia-city-prerelease-guide |
| 15 Into the Inkdark（予定） | 2027-02-05 | 2027-02-12 | product/into-the-inkdark |
| Cosmic Quest（予定） | – | 2027 Q2 | product/cosmic-quest |
| IQ Deep Trouble | – | 2024-05-31 | product-archive |
| IQ Palace Heist | – | 2025-06-06 | product-archive |

URL はすべて https://disneylorcana.com/en/ の下（2026-12-12 取得, WP REST API）。

## 根拠（抜粋）
- [official] "Rise of the Floodborn will first release at local game stores on November 17th, while the wide release…"（2023-09-12）
- [official] "Into the Inklands hits hobby stores February 23 and mass retailers on March 8."
- [official] "This set makes port at hobby stores on November 15 and at mass retailers on November 27."（Azurite Sea）
- [official] "Winterspell prereleases on February 13, 2026, followed by a wide release a week later on February 20."
- [official] "Into the Inkdark … Prelease: Feb 5, 2027 Everywhere: Feb 12, 2027"

## 矛盾（conflict）
- Azurite Sea の一般発売: 告知記事（2024-11-13）11-27 / product-archive・製品ページ "Everywhere: 11/25/24" は 11-25。公式どうしで食い違う。
- Reign of Jafar の一般発売: 告知記事 06-06 / product-archive 06-05（Palace Heist は archive でも 06-06）。
- product-archive の Ursula's Return は 05-17 で、これは hobby 日。ほかのセットは一般発売日なので、archive の表記がそろっていない。
- Set1 の hobby 日（一般に 2023-08-18 とされる）は WP の本文に無い。未確認。

## 物語に関わる新情報（kb への追加候補）
- **Set15 Into the Inkdark**（2027-02）: "In the depths of the Inkdark, one meticulous plotter is devising a most ambitious plan. With his corrupt cohort fanning the flames of ambition, this villainous hothead…" → "Meticulous Plotter"（Set4 Hades の副題）と "hothead" から、Hades が主役の悪役と推定（推定なので community 扱い）。D23 ページ: "delve into the depths below the Inklands, soar among the story stars in the Cosmos"。
- **Cosmic Quest**（2027 Q2）: "Lorcana's age of cosmic exploration… rocket into the mystical, far-off reaches to rescue story stars."
- **IQ The Great Hunny Rescue**: Piglet が Vine にさらわれ、救出したあと "delve further into the roots and uncover the heart of this thorny problem"（product/great-hunny-rescue）。
