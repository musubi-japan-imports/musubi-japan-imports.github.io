import json, csv, re, sys, collections
base=sys.argv[1]; out=sys.argv[2]
en=json.load(open(base+'/en/full.json'))
ja=json.load(open(base+'/ja/full.json'))['cards']['all']
setnames={s['id']:s['name'] for s in en['card_sets']}
setorder={s['id']:i for i,s in enumerate(en['card_sets'])}
jamap={}
for c in ja:
    m=re.match(r'(\d+)/\d+ JA (\S+)',c['card_identifier'])
    if m: jamap[(m.group(2),m.group(1))]=c
rows=[]
for typ,lst in en['cards'].items():
    for c in lst:
        m=re.match(r'(\d+)[a-z]?/\d+ EN (\S+)',c['card_identifier'])
        num,setno=(m.group(1),m.group(2)) if m else ('','')
        j=jamap.get((setno,num),{})
        rows.append(dict(set_id=c['card_sets'][0],set_name=setnames.get(c['card_sets'][0],''),card_identifier=c['card_identifier'],
          number=num,type=typ[:-1],name=c['name'],subtitle=c.get('subtitle') or '',subtypes='|'.join(c.get('subtypes',[])),
          franchise='|'.join(c.get('searchable_keywords',[])),rarity=c.get('rarity',''),
          flavor_text=(c.get('flavor_text') or '').replace('\n',' / '),
          ja_name=j.get('name',''),ja_subtitle=j.get('subtitle') or '',ja_flavor_text=(j.get('flavor_text') or '').replace('\n',' / ')))
rows.sort(key=lambda r:(setorder.get(r['set_id'],99),int(r['number'] or 0)))
with open(out,'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(len(rows), sum(1 for r in rows if r['flavor_text']), sum(1 for r in rows if r['ja_flavor_text']))
print(collections.Counter(r['set_id'] for r in rows if r['ja_name']))
