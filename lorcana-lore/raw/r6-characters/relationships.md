---
stream: r6-characters
topic: relationships
collected: 2026-12-12
method: R6 の人物ファイル 16 件から関係を集約した。各関係の出典は人物ファイルにある
---
# 相関表（R6）

## 1. 関係一覧
| from | relation | to | セット | 信頼度 | 根拠（人物ファイル） |
|---|---|---|---|---|---|
| character:the-curator | 創設した | location:great-illuminary | 太古 | secondary | the-curator.md |
| character:the-curator | 弟子に名付けた | concept:illumineer（最初の Illumineers） | 太古 | secondary | the-curator.md |
| character:archazia | 弟子だった（可能性） | character:the-curator | 太古 | secondary | archazia.md |
| character:rayyan | 師として捜索した | character:archazia | 過去（Quest of Wonders） | official（師）/ secondary（名前） | rayyan.md |
| character:rayyan | 不信の後に和解し、称号を譲った | character:barnaby | 過去 | secondary | rayyan.md |
| character:rayyan | 仲間 | character:peter-pan, character:pegasus | 過去 | official（小売の説明） | rayyan.md |
| character:shanzay | 日記を読み、注を付けた | character:rayyan | 2026 書籍 | official（注釈者）/ secondary | shanzay.md |
| character:barnaby | 失われたページ探しを手伝う | character:shanzay | 現在 | secondary | rayyan.md |
| character:martin | lorebook を開いて洪水を起こした | event:the-flood | set2 | official（動画） | martin.md |
| character:martin | 旧友 | character:venturo | — | secondary | martin.md |
| character:martin / shanzay / venturo | 初代組の仲間 | （相互） | set2〜 | official（WP） | martin.md |
| character:alan-a-dale | 歌に歌う | character:martin | set5, set12 | official | martin.md |
| character:venturo | 捜索隊リーダーに任命した | character:merlin | set5 | official via search | venturo.md, merlin.md |
| character:merlin | 幻視でクロミコンを見つけた | concept:chromicon | set5 | official | merlin.md |
| character:ursula | 絡め取った | character:jafar, minnie-mouse, anna ほか | set4/Q1 | official | ursula.md |
| character:ursula | 奪った | concept:hexwell-crown, concept:triton-trident | set4/Q1 | official | ursula.md |
| character:hades | 囮として利用した | character:ursula | set4 | official | hades.md |
| character:hans | Anna を連れていった | character:ursula | G1/Q1 | official | ursula.md |
| character:archazia | 割れた王冠の片割れを持ち去った | concept:hexwell-crown | set5〜6 | official（足跡）/ secondary | archazia.md |
| character:jafar | 催眠して操った | character:basil | set5〜7 | official | jafar.md, basil.md |
| character:basil | 足跡を追った | character:archazia | set6 | official | basil.md |
| character:archazia | dual inkcasting を教えた | concept:illumineer（Shanzay たち） | set7 | official | archazia.md |
| character:archazia | 会話した | character:shanzay | set7 | official | shanzay.md |
| character:jafar | 宮殿と島を奪った | character:archazia / location:archazias-island | set7〜8 | official | jafar.md |
| character:venturo | 幻影に対抗した | character:jafar | set8 | official | venturo.md |
| character:illumineers | 王冠を盗み返した | character:jafar | Q2 | official | jafar.md |
| character:shanzay | 持ち主不明のインクキャスターを発見した | location:great-illuminary | set10 | official | shanzay.md |
| character:the-curator | 小物の作り手 | character:the-sultan（遊び道具にした） | set10 | official | the-curator.md |
| character:elsa / character:shanzay | 凍結に失敗した | faction:the-vine | set11 | official（conflict あり） | shanzay.md, the-vine.md |
| character:martin | 一行を率いた | faction:the-vine（対抗） | set12 | official | martin.md |
| character:amazu | 遺跡を一緒に探検した | character:milo-thatch | set12 | official | amazu.md |
| character:hana | 研究し、警告した | faction:the-vine | set13 | official | hana.md |
| faction:the-vine | 複製した | character:ursula, aladdin, gaston ほか | set13 | official | the-vine.md |
| character:hades | 利用しようとした | faction:the-vine | set13 | official | hades.md |
| character:merlin | インクドロップを鍛造した | concept:ink-drops | set14 | official | merlin.md |
| character:arthur | 助手 | character:merlin | 全セット / set14 | official | merlin.md |
| character:madam-mim | インクドロップを狙った | character:merlin | set14 | official | merlin.md |
| character:shere-khan | インクドロップを流通・独占した | concept:ink-drops | set14 | official | shere-khan.md |
| character:merlin | 競合関係（推定） | character:shere-khan | set14 | community | merlin.md |
| character:cordelia | 仲間（グリマー） | character:tinker-bell, lady, scuttle | set14 | official | cordelia.md |
| character:hades | 地下で陰謀を進める | location:inkdark | 2027 | official | hades.md |

## 2. 図（Mermaid）
```mermaid
graph LR
  subgraph 太古・過去
    CUR[Curator キュレーター] -->|建設| GI[(大イルミナ)]
    ARC[Archazia アーケイジア] -.弟子?.-> CUR
    RAY[Rayyan] -->|師を捜索| ARC
    RAY -->|和解・称号| BAR[Barnaby]
  end
  subgraph 初代組 Illumineers
    MAR[Martin マーティン]
    SHA[Shanzay シャンザイ]
    VEN[Venturo ヴェンチュロ]
  end
  MAR -->|lorebook を開く→洪水| GI
  SHA -->|日記に注釈| RAY
  BAR -->|ページ探し| SHA
  URS[Ursula アースラ] -->|絡め取る| JAF[Jafar ジャファー]
  HAD[Hades ハデス] -->|囮に利用| URS
  VEN -->|任命| MER[Merlin マーリン]
  ARC -->|片割れを持ち去る| CROWN((Hexwell Crown))
  URS -->|奪う| CROWN
  JAF -->|催眠| BAS[Basil バジル]
  BAS -->|捜索| CROWN
  JAF -->|再鍛造・宮殿奪取| ARC
  ARC -->|dual inkcasting を伝授| SHA
  VINE{{The Vine ヴァインズ}}
  SHA -->|凍結失敗| VINE
  MAR -->|一行を率いる| VINE
  HANA[Hana] -->|研究・警告| VINE
  AMA[Amazu アマズ] -->|露出した遺跡を探検| VINE
  HAD -->|利用| VINE
  MER -->|インクドロップを鍛造| DROP((ink drops))
  KHAN[Shere Khan シア・カーン] -->|流通・独占| DROP
  COR[Cordelia] -.同じ街.-> DROP
  HAD -->|2027 Inkdark| DARK[(Inkdark)]
```

## 3. セット × 人物（○=行動あり、△=名前・言及のみ、□=単体カードのみで主筋なし）
| 人物 | 1 | 2 | 3 | 4 | Q1 | 5 | 6 | 7 | 8 | Q2 | 10 | 11 | 12 | 13 | Q3 | 14 | 書籍 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Curator | △(PG) |  |  |  |  |  |  |  |  |  | △ |  |  |  |  |  |  |
| Martin |  | ○(動画) |  |  |  | △ |  | ○ |  |  |  |  | ○ |  |  | △ |  |
| Shanzay |  | △(WP) |  |  |  |  |  | ○ |  |  | ○ | ○ |  | ○ |  |  | ○ |
| Venturo |  | ○(story) | ○ |  |  | ○ |  | ○ | ○ | ○ | ○ |  |  | ○ |  |  |  |
| Hana |  |  |  |  |  |  |  |  |  |  | △ | △ |  | ○ |  |  |  |
| Amazu |  |  |  |  |  |  |  |  |  |  |  |  | ○ |  |  |  |  |
| Cordelia |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ○ |  |
| Archazia |  |  |  |  |  |  | △ | ○ | △ |  |  |  |  |  |  |  | ○ |
| Rayyan / Barnaby |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ○ |
| Ursula | □ |  | ○ | ○ | ○ | △ |  | △ |  |  | □ |  | □ | ○(複製) |  |  |  |
| Jafar |  | □ | □ |  | ○ | ○ | ○ | ○ | ○ | ○ |  |  |  |  |  |  |  |
| Basil |  | ○ |  |  |  | ○ | ○ | ○ | ○ | ○ | ○ |  |  |  |  |  |  |
| Merlin | □ | □ |  |  |  | ○ |  | □ |  |  | □ |  |  | □ |  | ○ |  |
| Hades | □ | □ | □ | ○ | ○ | ○ | □ | □ | □ |  | □ |  |  | ○ |  |  | (2027 ○) |
| Shere Khan |  | □ |  |  |  |  |  | □ |  |  | □ |  |  |  |  | ○ |  |
| The Vine |  |  |  |  |  |  |  |  |  |  |  | ○ | ○ | ○ | ○ |  |  |

## 4. kb への修正提案（保管向け）
- kb/characters/ursula.md の first_appearance は `set:04` だが、カード初出は set1、主筋の初出は set3。
- kb/characters/jafar.md の first_appearance は `set:08` だが、カード初出は set2、主筋の初出は set5（Q1 では駒）。
- kb/characters/shere-khan.md の first_appearance は `set:14` だが、カード初出は set2。
- kb/characters/hades.md の first_appearance は空欄。カード初出は set1、主筋の初出は set4。
- 新しいエンティティの候補: `character:barnaby`（Quest of Wonders、secondary）、`location:inkdark`（2027、official）、`location:khan-industries`（kb にある）、`character:madam-mim`（set14 の主筋）。
- 日本語名: Amazu＝アマズ（secondary, r4）、The Vine＝ヴァインズ（official、セット名）。Shanzay の「シャンゼイ」は R2 の仮表記なので kb に使わないこと。
