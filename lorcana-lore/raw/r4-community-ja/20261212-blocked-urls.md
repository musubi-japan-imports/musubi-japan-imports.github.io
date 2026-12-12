---
stream: r4-community-ja
topic: blocked-urls
collected: 2026-12-12
method: WebFetch（web-fetch エージェント）/ curl で取得を試み、プロキシ拒否（403 / ENOTFOUND）になった URL の記録
---
# 読めなかった URL（ネットワーク許可後に再取得すべきもの）

| URL | 目的 | 失敗 |
|---|---|---|
| https://www.takaratomy.co.jp/products/disneylorcana/ | 日本語公式トップ・商品一覧 | ENOTFOUND (proxy) |
| https://www.takaratomy.co.jp/products/disneylorcana/story/ 以下の章ページ（the-first-chapter, rise-of-the-floodborn, ursulas-return/{belle,storm}, shimmering-skies/{merlin,chromicons}, azurite-sea） | 日本語公式ストーリー全文・用語 | ENOTFOUND (proxy) |
| https://www.takaratomy.co.jp/products/disneylorcana/common/pdf/Disney-Lorcana-Comprehensive-Rules_JP.pdf?20260501 | キーワード能力の英日対応（第8章） | ENOTFOUND |
| https://www.takaratomy.co.jp/products/disneylorcana/common/pdf/comprehensive_rules.pdf | 同上（旧版） | ENOTFOUND |
| https://www.takaratomy.co.jp/products/disneylorcana/common/pdf/rulemanual_aa.pdf | 世界観説明・用語 | ENOTFOUND |
| https://www.takaratomy.co.jp/products/disneylorcana/for-beginners/how-to-play/ | キーワード一覧 | 未試行（同ホスト） |
| https://www.takaratomy.co.jp/products/disneylorcana/news/column/30082/ | Storyborn 等の説明 | 未試行（同ホスト） |
| https://disneylorcana.jp/story/29/ , /story/32/ , /story/2811/ | 日本語 story（運営者未確認サイト） | 未試行（許可外と推定） |
| https://www.disneylorcana.com/en-US/story | 英語公式 story（対訳用） | 403 (proxy) |
| https://wiki.mushureport.com/ , /wiki/Lorcana_Storylore , /wiki/Illumineer , /wiki/Archazia , /wiki/Shimmering_Skies | ファン wiki の主張と引用元 | ENOTFOUND |
| https://mushureport.com/tales-of-lorcana-unraveling-its-origins-and-the-rise-of-the-floodborn/ , https://mushureport.com/japanese-lorcana-begins-january-2025/ | 解説記事 | ENOTFOUND |
| https://geekydomain.com/blogs/guides/lorcana-lore-story-so-far | 解説記事 | ENOTFOUND |
| https://tvtropes.org/pmwiki/pmwiki.php/TabletopGame/DisneyLorcana , https://tvtropes.org/pmwiki/pmwiki.php/WMG/Lorcana | TV Tropes 本体・WMG | ENOTFOUND |
| https://lorcana.fandom.com/wiki/Illumineers_(In-Universe) , https://lorcana.fandom.com/wiki/Venturo_(Illumineer) | Fandom wiki | 403 (proxy) |
| https://www.reddit.com/r/Lorcana/ , r/DisneyLorcana | ファン説 | 403 (proxy) |
| https://samuraiswordtokyo.com/blogs/news/disney-lorcana-japanese-edition-sets | 日本語版セット一覧 | ENOTFOUND |
| https://gamebiz.jp/news/419663 , https://dengekionline.com/article/202509/52921 | 日本語版発売ニュース | ENOTFOUND |
| https://lorcanajson.org/ , https://api.lorcana-api.com/ | カードデータ | 403 (proxy) |
| https://thecardtable.gg/lore/ | 年表 | 未試行（許可外と推定） |
