# セッション台帳

| 役割 | session_id | ブランチ | Wave | 状態 |
|---|---|---|---|---|
| 統制 Controller | session_01JpkRT3f7zXGkmMnGHB5su9 | claude/beautiful-fermat-cqxtki | - | 稼働中 |
| 保管 Archivist | session_01JpkRSyCJ5TVo94nky11Zbz | claude/lorcana-archive | - | 稼働中 |
| マップ Mapper | session_01JpkRT3X7mzaynf6e5nNLhw | claude/lorcana-map | - | 稼働中 |
| 調査 R1 公式ストーリー | session_01JpkRT2JxkkCJL21x2ReALt | claude/lorcana-raw-r1-official-story | 1 | 稼働中 |
| 調査 R2 カードフレーバー | session_01JpkRT3PeZygjoZgNGpmMHz | claude/lorcana-raw-r2-card-flavor | 1 | 完了・アーカイブ（Wave3） |
| 調査 R3 関連メディア | session_01JpkRT2XaHj61cKSuETtWZ1 | claude/lorcana-raw-r3-media | 1 | 完了・アーカイブ（Wave3） |
| 調査 R4 コミュニティ・日本語 | session_01JpkRT2QKUWPz5Jvniubda3 | claude/lorcana-raw-r4-community-ja | 1 | 完了・アーカイブ（Wave3） |
| 調査 R5 謎解き検証 | session_01JpkRT2vmYUo1de6ED73KTC | claude/lorcana-raw-r5-questions | 2 | 稼働中 |
| 調査 R6 キャラクター動機 | session_01JpkRSzP51W6MrDVe6832aa | claude/lorcana-raw-r6-characters | 2 | 完了・アーカイブ（Wave3） |
| 調査 R7 迂回データ源探索 | session_01JpkRT1boFh13skBMjGGCD3 | claude/lorcana-raw-r7-mirrors | 2 | 廃止（R2 Round3 に統合） |

サブサブセッションは各調査セッションが起動し、親と同じブランチに書く。同時実行上限があるため、分割には Agent サブエージェントを優先する。
