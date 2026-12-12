# Lorcast API monthly snapshot (bertcafecito/disney-lorcana-datahub) -> flavor-only CSV for sets missing from the app catalog
import json,glob,sys,re,csv
L,out=sys.argv[1],sys.argv[2]
want={'Hyperia City',"Hunny Rescue – Illumineer's Quest",'Promo Set 3','Promo Set 4','PD1','RPH',"Curator's Collection: Heroines Edition",'Lorcana Challenge Year 3','EPCOT Festival of the Arts'}
rows=[]
for f in sorted(glob.glob(L+'/sets/*.json')):
    c=json.load(open(f))
    if not c or c[0]['set']['name'] not in want: continue
    for x in c:
        rows.append(dict(set_code=x['set']['code'],set_name=x['set']['name'],number=x.get('collector_number'),type='|'.join(x.get('type') or []),
            name=x['name'],subtitle=x.get('version') or '',classifications='|'.join(x.get('classifications') or []),rarity=x.get('rarity',''),
            flavor_text=(x.get('flavor_text') or '').replace('\n',' / ')))
rows.sort(key=lambda r:(r['set_code'],int(re.sub(r'\D','',r['number'] or '0') or 0)))
w=csv.DictWriter(open(out,'w',newline=''),fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows),sum(1 for r in rows if r['flavor_text']))
