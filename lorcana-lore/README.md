# ロルカナ・ストーリー情報収集システム（Lorcana Lore Orchestra）

Disney Lorcana のストーリー・世界観・設定に関する情報を、複数の Claude Code セッションで分担して網羅的に集め、整理し、マッピングするための仕組み。

## 役割（セッション構成）

```
                 ┌──────────────────────────────┐
                 │  統制セッション (Controller)   │  方針決定・手法の考案・セッション起動・進捗監視
                 └──────┬───────────────┬───────┘
          指示/新手法    │               │ ギャップ報告
      ┌─────────────────┼───────┐       │
      ▼                 ▼       ▼       │
  調査セッション R1..Rn（手法ごと）  ──raw──▶ 保管セッション (Archivist) ──kb──▶ マップセッション (Mapper)
      │  必要ならサブサブセッションを起動                 重複統合・正規化・出典管理        関係図・年表・網羅率・穴の特定
      ▼
  調査サブセッション（細分化したテーマ）
```

| 役割 | 書き込むブランチ | 書き込む場所 | 仕事 |
|---|---|---|---|
| 統制 (Controller) | `claude/beautiful-fermat-cqxtki` | `control/` | 戦略ログ、セッション台帳、次の手法の設計と投入 |
| 調査 (Researcher) R* | `claude/lorcana-raw-<stream>` | `raw/<stream>/` | 割り当てられた手法で一次情報を収集。出典必須 |
| 保管 (Archivist) | `claude/lorcana-archive` | `kb/` | 全 raw ブランチを取り込み、重複統合・矛盾の記録・エンティティ化 |
| マップ (Mapper) | `claude/lorcana-map` | `map/` | `kb/` から関係グラフ・年表・網羅率表・未調査リストを生成 |

## 流れ（1 ラウンド）

1. 統制が手法（調査の切り口・情報源・検索の仕方）を決めて調査セッションを起動する。
2. 調査セッションは `raw/<stream>/` に記録し、自分のブランチへ push し、保管と統制に完了を `send_message` で知らせる。
3. 保管は `origin/claude/lorcana-raw-*` をすべて取り込み、`kb/` に整理して `claude/lorcana-archive` へ push し、マップに知らせる。
4. マップは archive ブランチから `map/` を生成し、`map/gaps.md`（穴・矛盾・次に調べるべきこと）を統制に知らせる。
5. 統制は gaps と `control/strategy-log.md` を見て、次の手法を考えて投入する。これを繰り返す。

データの書き方は [PROTOCOL.md](PROTOCOL.md) を参照。
