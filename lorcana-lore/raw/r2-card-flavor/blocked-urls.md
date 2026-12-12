# 読めなかった URL（r2-card-flavor）

| URL | 状態 | 試した日 | 迂回策 |
|---|---|---|---|
| https://api.lorcast.com/v0/sets | proxy 403（host 不許可） | 2026-12-12 | GitHub の bertcafecito/disney-lorcana-datahub にある Lorcast 月次スナップショット |
| https://lorcanajson.org/files/current/en/allCards.json | proxy 403 | 2026-12-12 | GitHub の great-illuminary/lorcana-data（公式アプリのカタログのミラー） |
| https://api.lorcana-api.com/bulk/cards | proxy 403 | 2026-12-12 | 同上 |
| https://api.lorcana.ravensburger.com/ （カタログ内の画像 URL など） | 未試行（ホスト外と思われる） | — | 上のミラーで十分 |
| `gh api repos/great-illuminary/lorcana-data/...` | GitHub API がセッションの scope 外で 403 | 2026-12-12 | `git clone` は通る |
