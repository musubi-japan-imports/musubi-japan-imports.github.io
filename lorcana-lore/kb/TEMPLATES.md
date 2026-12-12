# kb エンティティ雛形（PROTOCOL.md + 統制の追加規約 2026-12-12）

共通: frontmatter に `id, names{en,ja}, type, first_appearance, related, sources, confidence, updated, conflicts` を持つ。
矛盾は frontmatter の `conflicts: [...]` と本文 `## 矛盾・未解決` の**両方**に書く。

## set
```markdown
---
id: set:01-the-first-chapter
names: {en: The First Chapter, ja: 第1章}
type: set
release: {en: YYYY-MM-DD, ja: YYYY-MM-DD}
first_appearance: set:01-the-first-chapter
related: []
sources: []
confidence: official
coverage: {official_story: none, flavor_text: none, media: none, ja_names: none, motivations: none}  # none / partial / done
conflicts: []
updated: 2026-12-12
---
## 概要
## 時系列での登場
## 関連
## 矛盾・未解決
```

## character
```markdown
---
id: character:mickey-mouse
names: {en: Mickey Mouse, ja: ミッキーマウス}
type: character
first_appearance: set:01-the-first-chapter
related: []
sources: []
confidence: official
motivation: {summary: "1 行要約", source: "https://...", confidence: official}
flavor: [{card: "カード名 - バージョン名", set: "set:NN-slug", source: "https://..."}]
conflicts: []
updated: 2026-12-12
---
## 概要
## 時系列での登場
## 関連
## 矛盾・未解決
```

## その他（location / concept / faction / media / event）
PROTOCOL.md の雛形 + `conflicts: []`。
