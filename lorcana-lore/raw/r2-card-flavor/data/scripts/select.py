import csv,re,json,sys
r=list(csv.DictReader(open(sys.argv[1])))
KW=r"Lorcana|Illumineer|Inkland|Illuminary|Inkwell|\bglimmers?\b|Floodborn|Storyborn|Dreamborn|\bink\b|\binked\b|Archazia|Azurite|Venturo|Shanzay|Amazu|Hexwell|Herborium|Inscription|\blore\b|lorebook|Recreated|\bflood|Hyperia|\bvine|Winterspell|whisper|Inkcaster|inkrunner|inkworks|\bHana\b|Curator|chromicon|\bcoil\b|vineling|spellbook|prophecy|edge of|the island|broken crown|half crown|the crown|Te Fiti|Sorcerer’s Hat|Mysterious Ruins|thought scroll|Amethyst trees|Martin|glowing symbols|secret room|Hall of Lorcana|realm|Elisa Maza"
seen={}; out=[]
for x in r:
    t=x['flavor_text']
    if not t or not re.search(KW,t,re.I): continue
    key=t.strip()
    if key in seen: seen[key]['reprints'].append(f"{x['set_id']}#{x['number']}"); continue
    d=dict(x); d['reprints']=[]; seen[key]=d; out.append(d)
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
print(len(out))
for i,d in enumerate(out): print(i,d['set_id'],d['number'],d['name'],'/',d['subtitle'],'|',d['flavor_text'][:160].replace('\n',' '),'|JA:' ,'Y' if d['ja_flavor_text'] else '')
