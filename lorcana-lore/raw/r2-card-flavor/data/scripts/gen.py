import csv,json,re,sys,collections,os
csvp,selp,summp,outdir=sys.argv[1:5]
rows=list(csv.DictReader(open(csvp)))
sel=json.load(open(selp))
summ={}
for line in open(summp,encoding='utf-8'):
    p=line.rstrip('\n').split('\t')
    if len(p)>=3: summ[int(p[0])]=(p[1],p[2],p[3] if len(p)>3 else '')
SETS=[('set1','01-the-first-chapter'),('set2','02-rise-of-the-floodborn'),('set3','03-into-the-inklands'),('set4','04-ursulas-return'),('quest1','q1-deep-trouble'),('set5','05-shimmering-skies'),('gateway1','g1-gateway'),('set6','06-azurite-sea'),('set7','07-archazias-island'),('set8','08-reign-of-jafar'),('quest2','q2-palace-heist'),('set9','09-fabled'),('set10','10-whispers-in-the-well'),('set11','11-winterspell'),('set12','12-wilds-unknown'),('set13','13-attack-of-the-vine')]
SRC="https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/en/full.json"
SRCJA="https://github.com/great-illuminary/lorcana-data/blob/8e7f301d6ff640606d15d0c52654f0314a18e591/data_existing/catalog/ja/full.json"
bys=collections.defaultdict(list)
for i,d in enumerate(sel):
    if i in summ: bys[d['set_id']].append((i,d))
names={}
for r in rows: names.setdefault(r['set_id'],r['set_name'])
def q(t):
    t=t.replace('%',' / ').replace('<','').replace('>','').strip()
    t=t.replace('"','\'')
    return t
for sid,slug in SETS:
    rs=[r for r in rows if r['set_id']==sid]
    sub=collections.Counter()
    for r in rs:
        for s in r['subtypes'].split('|'):
            if s in('Floodborn','Dreamborn','Storyborn'): sub[s]+=1
    nfl=sum(1 for r in rs if r['flavor_text'])
    L=[]
    L.append(f"---\nstream: r2-card-flavor\ntopic: card-flavor-{slug}\ncollected: 2026-12-12\nmethod: Ravensburger 公式アプリのカードカタログ JSON（GitHub 上のミラー great-illuminary/lorcana-data, commit 8e7f301, 2026-07-12）からフレーバーテキストを機械抽出し、物語キーワード（Lorcana/Illumineer/Inklands/Illuminary/ink/flood/lore/glimmer/vine/crown/chromicon 等）で一次選別 → 手動で重要度付け・日本語要約\nqueries: [\"gh search/repositories lorcana\", \"git clone great-illuminary/lorcana-data\"]\nsource_en: {SRC}\nsource_ja: {SRCJA}\n---\n")
    L.append(f"# {names.get(sid,sid)} （[[set:{slug}]]）— カードのフレーバーテキストに見る物語\n")
    L.append(f"- カード数: {len(rs)}（うちフレーバーテキストあり {nfl}）")
    L.append(f"- 分類: Storyborn {sub['Storyborn']} / Dreamborn {sub['Dreamborn']} / Floodborn {sub['Floodborn']}")
    L.append("- 信頼度: すべて `official`（製品本体のカードテキスト。Ravensburger 公式アプリのデータを第三者が GitHub にミラーしたもの）。日本語公式訳はタカラトミー版データ（セット1〜4・Gateway・Deep Trouble の一部のみ）。")
    L.append("- 重要度: **A**=ロルカナ独自の設定・事件・固有名詞に直接触れる / **B**=世界観の補強 / **C**=背景描写のみ\n")
    L.append("## 物語的に重要なフレーバーテキスト\n")
    for i,d in sorted(bys[sid],key=lambda x:({'A':0,'B':1,'C':2}[summ[x[0]][0]],int(x[1]['number'] or 0))):
        imp,ja,ent=summ[i]
        title=d['name']+(f" – {d['subtitle']}" if d['subtitle'] else '')
        jt=d['ja_name']+(f" – {d['ja_subtitle']}" if d['ja_subtitle'] else '') if d['ja_name'] else ''
        L.append(f"- **[{imp}] {title}** （{d['card_identifier']}{'、日本語名: '+jt if jt else ''}）")
        L.append(f"  - 原文: \"{q(d['flavor_text'])}\"")
        if d['ja_flavor_text']: L.append(f"  - 日本語公式訳: 「{q(d['ja_flavor_text'])}」")
        L.append(f"  - 要約: {ja}")
        if d['reprints']: L.append(f"  - 再録: {', '.join(d['reprints'])}")
        ents=' '.join(f'[[{e}]]' for e in dict.fromkeys(ent.split()) if e!=f'set:{slug}')
        L.append(f"  - エンティティ: [[set:{slug}]] {ents}")
        L.append(f"  - 出典: {SRC} （card_identifier で検索、2026-12-12 取得） [official]")
    # story-relevant card names
    L.append("\n## ストーリー性のあるカード名・サブタイトル（ロケーション／アイテム／Floodborn・Dreamborn）\n")
    locs=[r for r in rs if r['type']=='location']
    if locs: L.append("**ロケーション**: "+'; '.join(sorted({f"{r['name']} – {r['subtitle']}" for r in locs}))+"\n")
    LORE_ITEM=re.compile(r'Chromicon|Coil|Inkcaster|Hexwell|Illuminary|Lorcana|Ink|Gyrosensor|Lorebook|Vine|Pod|Bloom|Spellbook|Scarab',re.I)
    its=[r for r in rs if r['type'] in('item','action') and LORE_ITEM.search(r['name'])]
    if its: L.append("**ロルカナ独自要素を含むアイテム/アクション名**: "+'; '.join(sorted({r['name'] for r in its}))+"\n")
    fb=[r for r in rs if 'Floodborn' in r['subtypes'].split('|') or 'Dreamborn' in r['subtypes'].split('|')]
    if fb:
        L.append("**Floodborn / Dreamborn 版（サブタイトルに物語上の変容が表れる）**: "+'; '.join(sorted({f"{r['name']} – {r['subtitle']} ({'F' if 'Floodborn' in r['subtypes'] else 'D'})" for r in fb}))+"\n")
    L.append("\n## 未確認・追加調査候補\n- セットのテーマ説明文（製品パッケージ・公式サイト）はこのデータに含まれない → r1 の公式サイト調査と突き合わせ\n- 日本語公式訳はセット5以降データ未収録（タカラトミー版の発売状況要確認）\n")
    L.append("## 使えた/使えなかった情報源\n- 使えた: GitHub `great-illuminary/lorcana-data` の `data_existing/catalog/{en,ja}/full.json`（Ravensburger 公式アプリ API `api.lorcana.ravensburger.com` のスナップショット）\n- 使えなかった: api.lorcast.com / lorcanajson.org / api.lorcana-api.com（プロキシで 403）\n")
    fn=os.path.join(outdir,f"20261212-{slug}.md")
    open(fn,'w').write('\n'.join(L)+'\n')
    print(fn,len(bys[sid]))
