import json,sys,collections
E=json.load(open(sys.argv[1]))
order=[("set","セット (sets)"),("character","キャラクター (characters)"),("location","場所 (locations)"),("concept","概念 (concepts)"),("faction","勢力 (factions)"),("media","メディア (media)"),("event","出来事 (events)")]
D={"set":"sets","character":"characters","location":"locations","concept":"concepts","faction":"factions","media":"media","event":"events"}
out=[]
for t,h in order:
    out.append(f"\n### {h}\n| ID | English | 日本語 | 信頼度 |\n|---|---|---|---|")
    for e in sorted([e for e in E if e["id"].startswith(t+":")],key=lambda e:e["id"]):
        s=e["id"].split(":",1)[1]
        out.append(f"| [`{e['id']}`]({D[t]}/{s}.md) | {e['en']} | {e['ja'] or '—'} | {e['conf']} |")
open(sys.argv[2],"w").write("\n".join(out)+"\n")
src=collections.defaultdict(list)
for e in E:
    for u in e["sources"]: src[u].append(e["id"])
def kind(u):
    h=u.split("/")[2]
    return h
off=("disneylorcana.com","ravensburger","files.disneylorcana","takaratomy","great-illuminary","x.com","disney.co.jp")
rows=[]
for u,ids in sorted(src.items()):
    h=kind(u); c="official" if any(o in h for o in off) or "great-illuminary/lorcana-data" in u or "amazon.com" in h else "community" if any(k in h for k in ("geekydomain","acast","lorcanacollectors","cinemarascals")) else "secondary"
    st=", ".join(sorted({x for e in E if e.get("streams") for x in e["streams"].get(u,[])})) or "r3-media"
    rows.append(f"| {u} | {h} | {c} | {st} | 2026-12-12 | {', '.join(sorted(set(ids)))} |")
open(sys.argv[3],"w").write("\n".join(rows)+"\n")
print(len(src))
