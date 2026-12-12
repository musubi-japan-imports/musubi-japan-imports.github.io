#!/usr/bin/env python3
"""kb/ から map/ を生成する（マップセッション用）。

使い方:  python3 lorcana-lore/map/build.py
生成物:  map/graph.json, map/coverage.md, map/overview.md, map/gaps.md

- kb/<type>/<slug>.md の frontmatter（PROTOCOL.md の kb 形式）を読む。
- 本文中の [[type:slug]] 参照と [official]/[secondary]/[community] タグも拾う。
- kb に無い事実は足さない。ここで作るのは「構造」と「穴の一覧」だけ。
- map/gaps-notes.md（手書きの考察・優先度づけ）があれば gaps.md の先頭に差し込む。

網羅率の判定に使う任意フィールド（保管セッションが書けば精度が上がる）:
  set ファイル:  coverage: {official_story: full|partial|none, flavor_text: ..., media: ..., ja_names: ..., motivations: ...}
  character:     motivation: "..."   flavor: ["..."]   （または本文に「動機」「フレーバー」見出し）
  共通:          set / sets / appears_in: [set:...]   conflicts: [...]
"""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

try:
    import yaml  # type: ignore
except ImportError:  # pragma: no cover
    yaml = None

ROOT = Path(__file__).resolve().parent.parent
KB = ROOT / "kb"
MAP = ROOT / "map"

REL_RE = re.compile(r"^\s*[-*]\s*([a-z]+:[A-Za-z0-9_\-]+)\s+—\s+(.+?)\s+→\s+(.+?)\s*[（(](.*?)[）)]\s*$")
LINK_RE = re.compile(r"\[\[([a-z]+):([A-Za-z0-9_\-]+)\]\]")
ID_RE = re.compile(r"^(set|character|location|concept|faction|media|event):[A-Za-z0-9_\-]+$")
CONF_RE = re.compile(r"\[(official|secondary|community)(?:\]|:)")
URL_RE = re.compile(r"https?://[^\s)\]>\"']+")
CONF_RANK = {"official": 3, "secondary": 2, "community": 1, None: 0}
TYPES = ["set", "character", "location", "concept", "faction", "media", "event"]
COV_KEYS = [
    ("official_story", "公式ストーリー"),
    ("flavor_text", "フレーバーテキスト"),
    ("media", "関連メディア"),
    ("ja_names", "日本語名称"),
    ("motivations", "キャラ動機"),
]


# ---------------------------------------------------------------- parsing
def split_frontmatter(text: str):
    m = re.match(r"^---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)(.*)$", text, re.S)
    if not m:
        return {}, text
    return parse_yaml(m.group(1)), m.group(2)


def parse_yaml(head: str) -> dict:
    if yaml is not None:
        try:
            data = yaml.safe_load(head)
            if isinstance(data, dict):
                return data
        except Exception:
            pass
    # 最小限のフォールバック: key: value / [a, b] / {k: v}
    out = {}
    for line in head.splitlines():
        m = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if not m:
            continue
        k, v = m.group(1), m.group(2).strip()
        if v.startswith("[") and v.endswith("]"):
            out[k] = [x.strip().strip("'\"") for x in v[1:-1].split(",") if x.strip()]
        elif v.startswith("{") and v.endswith("}"):
            d = {}
            for kv in v[1:-1].split(","):
                if ":" in kv:
                    a, b = kv.split(":", 1)
                    d[a.strip()] = b.strip().strip("'\"")
            out[k] = d
        else:
            out[k] = v.strip("'\"")
    return out


def filled(v) -> bool:
    """空文字・空リスト・中身が全部空の dict を「未記入」とみなす。"""
    if isinstance(v, dict):
        return any(filled(x) for k, x in v.items() if k in ("summary", "text", "quote", "ja", "en") or k not in ("source", "confidence"))
    if isinstance(v, (list, tuple)):
        return any(filled(x) for x in v)
    return v is not None and str(v).strip() not in ("", "なし", "（なし）", "未収集", "（未収集）")


def conflict_lines(fm):
    """矛盾セクションから「なし」と「注:」を除いた本物の矛盾行。注は別に返す。"""
    sec = next((v for h, v in fm["_sections"].items() if "矛盾" in h or "未解決" in h), "")
    real, notes = [], []
    for l in sec.splitlines():
        t = l.strip().lstrip("-*").strip()
        if not t or not filled(t) or re.match(r"^(解決済み|resolved)", t, re.I):
            continue
        if re.match(r"^(注|note)[:：]", t, re.I) and "確認済み" in t:
            continue
        (notes if re.match(r"^(注|note)[:：]", t, re.I) else real).append(t)
    return real, notes


def as_list(v):
    if v is None:
        return []
    if isinstance(v, (list, tuple)):
        return [x for x in v if x is not None]
    return [v]


def sections(body: str) -> dict:
    """## 見出し → 本文"""
    out, cur, buf = {}, "_", []
    for line in body.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            out[cur] = "\n".join(buf).strip()
            cur, buf = m.group(1), []
        else:
            buf.append(line)
    out[cur] = "\n".join(buf).strip()
    return out


def meaningful(text: str) -> bool:
    t = re.sub(r"[\s\-・…（）()]|なし|未調査|TBD|不明", "", text or "")
    return len(t) >= 4


def load_kb():
    ents = {}
    for p in sorted(KB.rglob("*.md")):
        if p.parent == KB or p.stem.upper().startswith("README") or any(x.startswith("_") for x in p.relative_to(KB).parts):  # index/timeline/sources/README はエンティティではない
            continue
        text = p.read_text(encoding="utf-8")
        fm, body = split_frontmatter(text)
        eid = str(fm.get("id") or "").strip()
        if not ID_RE.match(eid):
            # ディレクトリ名から推測（kb/characters/foo.md -> character:foo）
            t = p.parent.name.rstrip("s")
            eid = f"{t}:{p.stem}"
            fm.setdefault("_id_guessed", True)
        fm["_path"] = str(p.relative_to(ROOT))
        fm["_body"] = body
        fm["_sections"] = sections(body)
        ents[eid] = fm
    return ents


def first_url(text: str):
    m = URL_RE.search(text or "")
    return m.group(0) if m else None


def label_of(eid, fm):
    names = fm.get("names") if fm else None
    if isinstance(names, dict):
        en, ja = names.get("en"), names.get("ja")
        if en and ja:
            return f"{en} / {ja}"
        if en or ja:
            return str(en or ja)
    return eid.split(":", 1)[1].replace("-", " ")


# ---------------------------------------------------------------- graph
def build_graph(ents):
    nodes, edges, seen = {}, [], set()

    def add_node(eid, fm=None, stub=False):
        if eid in nodes:
            return
        t = eid.split(":", 1)[0]
        n = {"id": eid, "label": label_of(eid, fm), "type": t}
        if fm:
            names = fm.get("names") if isinstance(fm.get("names"), dict) else {}
            n.update({
                "names": {k: str(v) for k, v in names.items() if v},
                "confidence": fm.get("confidence"),
                "first_appearance": fm.get("first_appearance"),
                "path": fm.get("_path"),
                "sources": [str(s) for s in as_list(fm.get("sources"))],
            })
            m = re.match(r"^(\d+)", eid.split(":", 1)[1])
            if t == "set" and m:
                n["order"] = int(m.group(1))
        if stub:
            n["stub"] = True  # 参照されているが kb にファイルが無い
        nodes[eid] = n

    def add_edge(a, b, rel, src, conf=None):
        if a == b or not ID_RE.match(str(b)):
            return
        key = (a, b, rel)
        if key in seen:
            return
        seen.add(key)
        if b not in nodes and b not in ents:
            add_node(b, stub=True)
        e = {"from": a, "to": b, "relation": rel, "source": src}
        if conf:
            e["confidence"] = conf
        edges.append(e)

    for eid, fm in ents.items():
        add_node(eid, fm)
    for eid, fm in ents.items():
        fsrc = (as_list(fm.get("sources")) or [fm["_path"]])[0]
        conf = fm.get("confidence")
        if fm.get("first_appearance"):
            add_edge(eid, str(fm["first_appearance"]), "first_appearance", str(fsrc), conf)
        for k in ("set", "sets", "appears_in"):
            for s in as_list(fm.get(k)):
                add_edge(eid, str(s), "appears_in", str(fsrc), conf)
        for r in as_list(fm.get("related")):
            if isinstance(r, dict):  # {id:..., relation:..., source:...}
                add_edge(eid, str(r.get("id")), str(r.get("relation") or "related"),
                         str(r.get("source") or fsrc), r.get("confidence") or conf)
            else:
                add_edge(eid, str(r), "related", str(fsrc), conf)
        # 相関表の行「A — 関係 → B（時期, 信頼度）」を名前つきエッジにする
        for line in fm["_body"].splitlines():
            m = REL_RE.match(line)
            if not m:
                continue
            a, rel, tgts, meta = m.groups()
            cm = re.search(r"official|secondary|community", meta)
            for t in re.findall(r"[a-z]+:[A-Za-z0-9_\-]+", tgts):
                if ID_RE.match(a):
                    if a not in nodes and a not in ents:
                        add_node(a, stub=True)
                    add_edge(a, t, rel.strip(), f"{fm['_path']}（{meta.strip()}）", cm.group(0) if cm else None)
        # 本文の [[type:slug]] — その行の URL と信頼度を出典として使う
        for line in fm["_body"].splitlines():
            for m in LINK_RE.finditer(line):
                tgt = f"{m.group(1)}:{m.group(2)}"
                cm = CONF_RE.search(line)
                add_edge(eid, tgt, "mentions", first_url(line) or fm["_path"],
                         cm.group(1) if cm else None)
    return {"nodes": list(nodes.values()), "edges": edges}


# ---------------------------------------------------------------- coverage
def set_members(ents, graph):
    sets = sorted([n for n in graph["nodes"] if n["type"] == "set"],
                  key=lambda n: (n.get("order", 999), n["id"]))
    members = defaultdict(set)
    for e in graph["edges"]:
        if e["to"].startswith("set:"):
            members[e["to"]].add(e["from"])
        if e["from"].startswith("set:"):
            members[e["from"]].add(e["to"])
    return sets, members


def has_kw(fm, *kws):
    secs = fm.get("_sections", {})
    return any(any(k in h for k in kws) and meaningful(v) for h, v in secs.items())


def coverage(ents, graph):
    sets, members = set_members(ents, graph)
    rows = []
    for s in sets:
        sid = s["id"]
        fm = ents.get(sid, {})
        mem = [m for m in members[sid] if m in ents]
        chars = [m for m in mem if m.startswith("character:")]
        explicit = fm.get("coverage") if isinstance(fm.get("coverage"), dict) else {}
        cells = {}
        # 公式ストーリー
        story_ok = fm and fm.get("confidence") == "official" and (
            has_kw(fm, "概要", "ストーリー", "物語", "あらすじ") or meaningful(fm["_sections"].get("_", "")))
        # 自動判定は最大 partial（kb の概要があるだけ）。full は保管が coverage で付ける
        cells["official_story"] = ("partial" if story_ok else ("partial" if fm and has_kw(fm, "概要", "ストーリー", "物語") else "none"))
        # フレーバー
        fl = [c for c in chars if filled(ents[c].get("flavor")) or has_kw(ents[c], "フレーバー", "flavor", "Flavor")]
        cells["flavor_text"] = ratio(len(fl), len(chars)) if chars else ("partial" if fm and has_kw(fm, "フレーバー", "flavor") else "none")
        # 関連メディア
        med = [m for m in mem if m.startswith("media:")]
        cells["media"] = "full" if len(med) >= 2 else ("partial" if med else "none")
        # 日本語名称
        withja = [m for m in mem + [sid] if m in ents and isinstance(ents[m].get("names"), dict) and ents[m]["names"].get("ja")]
        tot = len([m for m in mem + [sid] if m in ents])
        cells["ja_names"] = ratio(len(withja), tot) if tot else "none"
        # 動機
        mot = [c for c in chars if filled(ents[c].get("motivation")) or has_kw(ents[c], "動機", "目的", "motivation")]
        cells["motivations"] = ratio(len(mot), len(chars)) if chars else "none"
        rank = {"none": 0, "partial": 1, "full": 2, "done": 2, "complete": 2}
        for k, _ in COV_KEYS:  # 保管の判定と自動判定の高い方を採る
            ev = str(explicit.get(k) or "")
            if ev in rank and rank[ev] > rank.get(cells[k], 0):
                cells[k] = "full" if rank[ev] == 2 else ev
        rel = fm.get("release") if isinstance(fm.get("release"), dict) else ({"en": fm.get("release")} if fm.get("release") else {})
        rows.append({"set": s, "cells": cells, "release": {k: str(v) for k, v in rel.items() if filled(v)}, "n_members": len(mem), "n_chars": len(chars),
                     "counts": {"flavor": (len(fl), len(chars)), "media": len(med),
                                "ja": (len(withja), tot), "mot": (len(mot), len(chars))}})
    return rows


def ratio(a, b):
    if b == 0:
        return "none"
    r = a / b
    return "full" if r >= 0.8 else ("partial" if r > 0 else "none")


MARK = {"full": "●", "partial": "◐", "none": "○"}


def score(rows):
    pts = {"full": 2, "partial": 1, "none": 0}
    tot = sum(pts.get(r["cells"][k], 0) for r in rows for k, _ in COV_KEYS)
    mx = 2 * len(rows) * len(COV_KEYS)
    return (100 * tot // mx) if mx else 0


def write_coverage(rows, stamp):
    L = [f"# 網羅率表（セット × 情報種別）", "",
         f"_自動生成: `map/build.py` / kb スナップショット {stamp}_", "",
         "凡例: ● 充足（≥80% / 公式出典あり） ◐ 一部 ○ 未収集。括弧内は 該当数/母数。", ""]
    if not rows:
        L += ["kb にセットのエンティティ（`kb/sets/*.md` または `set:` 参照）がまだありません。", ""]
    else:
        L.append(f"**総合スコア: {score(rows)}%**（● = 2 点、◐ = 1 点）\n")
        L.append("| セット | 発売日 EN / JA | 紐づくエンティティ | " + " | ".join(h for _, h in COV_KEYS) + " |")
        L.append("|---|---|---:|" + "---|" * len(COV_KEYS))
        for r in rows:
            c, n = r["cells"], r["counts"]
            det = {
                "official_story": "",
                "flavor_text": f" ({n['flavor'][0]}/{n['flavor'][1]})" if n["flavor"][1] else "",
                "media": f" ({n['media']})",
                "ja_names": f" ({n['ja'][0]}/{n['ja'][1]})",
                "motivations": f" ({n['mot'][0]}/{n['mot'][1]})" if n["mot"][1] else "",
            }
            stub = " ⚠stub" if r["set"].get("stub") else ""
            rel = r.get("release") or {}
            rs = f"{rel.get('en') or '—'} / {rel.get('ja') or '—'}".replace("|", "/")
            L.append(f"| `{r['set']['id']}`{stub} | {rs} | {r['n_members']} | " +
                     " | ".join(MARK.get(c[k], c[k]) + det[k] for k, _ in COV_KEYS) + " |")
        L.append("")
        L.append("⚠stub = 参照はあるが `kb/sets/` にファイルが無いセット。")
    (MAP / "coverage.md").write_text("\n".join(L) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- overview
def mid(eid):
    return re.sub(r"[^A-Za-z0-9_]", "_", eid)


def mlabel(s):
    return str(s).replace('"', "'").replace("[", "(").replace("]", ")")


def read_timeline():
    p = KB / "timeline.md"
    if not p.exists():
        return []
    items, sec, header = [], "", None
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            sec, header = line[3:].strip(), None
            continue
        if line.strip().startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if header is None:
                header = cells
            elif not all(re.fullmatch(r":?-+:?", c) for c in cells) and any(cells):
                items.append(f"［{sec}］ " + " / ".join(c for c in cells if c))
            continue
        m = re.match(r"^\s*[-*]\s+(.*)$", line)
        if m and meaningful(m.group(1)) and "矛盾" not in sec:
            items.append(f"［{sec}］ {m.group(1).strip()}")
    return items


def timeline_points(set_ids, names):
    """kb/timeline.md の表から セット ID → 物語上の要点 を拾う（kb の記述そのまま）。"""
    p = KB / "timeline.md"
    out = defaultdict(list)
    if not p.exists():
        return out
    sec = ""
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            sec = line
        if sec.startswith("## C") or not line.strip().startswith("|") or "---" in line:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        refs = re.findall(r"set:[A-Za-z0-9_\-]+", line)
        hits = {sid for r in refs for sid in set_ids if sid == r or sid.startswith(r + "-")}
        if len(hits) != 1:
            continue
        sid = hits.pop()
        cand = [c for c in cells if c and not re.search(r"[a-z]+:[A-Za-z0-9]", c)
                and not re.fullmatch(r"[\d?/\-— 頃（）().]+|official|secondary|community|.*(official|secondary).*", c)
                and c not in names.get(sid, ()) and "未収集" not in c and len(c) > 6
                and not re.match(r"^(\d{4}|\?)", c) and re.search(r"[ぁ-んァ-ン一-龥]", c)]
        if cand:
            t = max(cand, key=len)
            if t not in out[sid]:
                out[sid].append(t)
    return out


def write_overview(ents, graph, rows, stamp):
    nodes = {n["id"]: n for n in graph["nodes"]}
    deg = defaultdict(int)
    for e in graph["edges"]:
        deg[e["from"]] += 1
        deg[e["to"]] += 1
    L = ["# ロルカナ・ストーリー全体図", "", f"_自動生成: `map/build.py` / kb スナップショット {stamp}_", "",
         f"ノード {len(graph['nodes'])}・エッジ {len(graph['edges'])}。"
         "インタラクティブ版は [index.html](index.html)（`python3 -m http.server` で lorcana-lore/ を開く）。", ""]

    # 1. 年表
    L += ["## 1. ストーリー年表", ""]
    sets = [r["set"] for r in rows]
    tl = read_timeline()
    if sets:
        L += ["```mermaid", "timeline", "    title セット順のストーリー（kb/timeline.md の要点＋event エンティティ）"]
        names = {x["id"]: set((x.get("names") or {}).values()) for x in sets}
        pts = timeline_points([x["id"] for x in sets], names)
        for s in sets:
            evs = sorted({e["from"] for e in graph["edges"] if e["to"] == s["id"] and e["from"].startswith("event:")} |
                         {e["to"] for e in graph["edges"] if e["from"] == s["id"] and e["to"].startswith("event:")})
            tl_lab = lambda x: mlabel(x).replace(":", "：")
            line = f"    {tl_lab(s['label'])}"
            parts = [tl_lab(x)[:60] for x in pts.get(s["id"], [])[:4]] + [tl_lab(nodes[x]["label"]) for x in evs[:4]]
            if parts:
                line += " : " + " : ".join(parts)
            else:
                line += " : （出来事未収集）"
            L.append(line)
        L += ["```", ""]
    else:
        L += ["（kb にセットがまだありません）", ""]
    if tl:
        L += ["### kb/timeline.md の項目", ""] + [f"- {x}" for x in tl[:80]] + [""]

    # 2. 主要エンティティの関係図
    L += ["## 2. 主要キャラ・場所・概念の関係", ""]
    core = [n for n in graph["nodes"] if n["type"] in ("character", "location", "concept", "faction")]
    core = sorted(core, key=lambda n: -deg[n["id"]])[:30]
    cs = {n["id"] for n in core}
    GENERIC = ("related", "mentions", "first_appearance", "appears_in")
    ce = [e for e in graph["edges"] if e["from"] in cs and e["to"] in cs]
    # 名前つきの関係（相関表）を優先し、同じペアの汎用エッジは省く
    named = {(e["from"], e["to"]) for e in ce if e["relation"] not in GENERIC}
    ce = sorted([e for e in ce if e["relation"] not in GENERIC or ((e["from"], e["to"]) not in named and (e["to"], e["from"]) not in named)],
                key=lambda e: e["relation"] in GENERIC)
    seenpair = set()
    ce2 = []
    for e in ce:
        k = (e["from"], e["to"], e["relation"] in GENERIC)
        if e["relation"] in GENERIC and (k in seenpair or (e["to"], e["from"], True) in seenpair):
            continue
        seenpair.add(k)
        ce2.append(e)
    ce = ce2
    if core:
        L += ["```mermaid", "graph LR"]
        shape = {"character": ('(["', '"])'), "location": ('[/"', '"/]'), "concept": ('{{"', '"}}'), "faction": ('[["', '"]]')}
        for n in core:
            a, b = shape[n["type"]]
            L.append(f"    {mid(n['id'])}{a}{mlabel(n['label'])}{b}")
        for e in ce[:120]:
            arrow = "-.->" if e.get("confidence") == "community" else "-->"
            L.append(f"    {mid(e['from'])} {arrow}|{mlabel(e['relation'])}| {mid(e['to'])}")
        L += ["```", "", "形: (キャラ) /場所/ {{概念}} [[勢力]]。点線 = community 出典のみ。", ""]
    else:
        L += ["（まだありません）", ""]

    # 3. セット間のつながり（共有エンティティ数）
    L += ["## 3. セット間のストーリーのつながり", ""]
    _, members = set_members(ents, graph)
    pairs = []
    sl = [s["id"] for s in sets]
    for i, a in enumerate(sl):
        for b in sl[i + 1:]:
            shared = (members[a] & members[b]) - {a, b}
            if shared:
                pairs.append((a, b, sorted(shared)))
    seq = [(sl[i], sl[i + 1]) for i in range(len(sl) - 1)]
    if sl:
        L += ["```mermaid", "graph LR"]
        for s in sets:
            L.append(f"    {mid(s['id'])}[\"{mlabel(s['label'])}\"]")
        for a, b in seq:
            L.append(f"    {mid(a)} --> {mid(b)}")
        for a, b, sh in pairs:
            L.append(f"    {mid(a)} -.-|{len(sh)} 共有| {mid(b)}")
        L += ["```", "", "実線 = 発売順、点線 = 同じエンティティ（キャラ・場所・概念）が両方のセットに紐づく数。", ""]
        if pairs:
            L += ["| セット A | セット B | 共有エンティティ |", "|---|---|---|"]
            for a, b, sh in sorted(pairs, key=lambda x: -len(x[2]))[:40]:
                L.append(f"| `{a}` | `{b}` | " + ", ".join(f"`{x}`" for x in sh[:8]) + (" …" if len(sh) > 8 else "") + " |")
            L.append("")
    else:
        L += ["（まだありません）", ""]
    (MAP / "overview.md").write_text("\n".join(L) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- gaps
def write_gaps(ents, graph, rows, stamp):
    nodes = {n["id"]: n for n in graph["nodes"]}
    items = []  # (priority, category, text)
    provisional = defaultdict(list)

    def add(p, cat, txt):
        items.append((p, cat, txt))

    # stub: 参照されているが kb に無い
    refcount = defaultdict(int)
    for e in graph["edges"]:
        refcount[e["to"]] += 1
        refcount[e["from"]] += 1
    for n in graph["nodes"]:
        if n.get("stub"):
            p = 1 if n["type"] == "set" or refcount[n["id"]] >= 3 else 2
            add(p, "未作成エンティティ", f"`{n['id']}` が {refcount[n['id']]} 件参照されているが kb にファイルが無い。")
    # 矛盾
    for eid, fm in ents.items():
        cs = []
        for c in as_list(fm.get("conflicts")) + as_list(fm.get("conflict")) + conflict_lines(fm)[0]:
            if not filled(c):
                continue
            c = c if not isinstance(c, dict) else json.dumps(c, ensure_ascii=False)
            c = re.sub(r"^conflict[:：]\s*", "", str(c).strip())
            if re.match(r"^(解決済み|resolved)", c, re.I):
                continue
            if c not in cs:
                cs.append(c)
        if cs:
            add(1, "矛盾・未解決", f"`{eid}`: " + " ／ ".join(cs)[:400])
        notes = conflict_lines(fm)[1]
        for n in notes:
            # 解決済みの記録や「公式本文で確認済み」は穴ではない。未確認・暫定・検索経由だけ拾う
            if re.search(r"解決", n) or not re.search(r"未確認|暫定|検索要約|検索抜粋|推定", n):
                continue
            provisional[n].append(eid)
    for n, ids in provisional.items():
        add((1 if len(ids) >= 5 else 2) if ("未確認" in n or "暫定" in n) else 3, "本文未確認" if "未確認" in n else "出典の経路",
            f"{len(ids)} 件のエンティティに注記「{n[:80]}」 — 一次ページ本文での確認が必要: " +
            ", ".join(f"`{x}`" for x in ids[:12]) + (" …" if len(ids) > 12 else ""))
    # community のみ
    for eid, fm in ents.items():
        conf = fm.get("confidence")
        body_confs = set(CONF_RE.findall(fm["_body"]))
        if conf == "community" or (body_confs and body_confs <= {"community"}):
            add(1 if eid.split(":")[0] in ("set", "concept", "event") else 2,
                "community のみ", f"`{eid}` の根拠が community だけ。公式（disneylorcana.com の story/news、カード本文）で裏取りが必要。")
    # 出典なし
    for eid, fm in ents.items():
        if not as_list(fm.get("sources")) and not URL_RE.search(fm["_body"]):
            add(1, "出典なし", f"`{eid}` に出典 URL が無い（PROTOCOL 違反）。")
    # 日本語名なし
    noja = [eid for eid, fm in ents.items() if not (isinstance(fm.get("names"), dict) and fm["names"].get("ja"))]
    if noja:
        add(2, "日本語名称", f"日本語名が未確定: {len(noja)} 件 — " + ", ".join(f"`{x}`" for x in noja[:15]) + (" …" if len(noja) > 15 else ""))
    # 動機なし
    nomot = [eid for eid, fm in ents.items() if eid.startswith("character:") and not (filled(fm.get("motivation")) or has_kw(fm, "動機", "目的", "motivation"))]
    if nomot:
        add(3, "キャラ動機", f"動機の記述が無いキャラ: {len(nomot)} 件 — " + ", ".join(f"`{x}`" for x in nomot[:15]) + (" …" if len(nomot) > 15 else ""))
    # 孤立ノード
    linked = {e["from"] for e in graph["edges"]} | {e["to"] for e in graph["edges"]}
    iso = [n["id"] for n in graph["nodes"] if n["id"] not in linked]
    if iso:
        add(3, "孤立", f"どこにもつながっていないエンティティ: " + ", ".join(f"`{x}`" for x in iso[:20]))
    # first_appearance なし
    nofa = [eid for eid, fm in ents.items() if not eid.startswith(("set:", "media:")) and not fm.get("first_appearance")]
    if nofa:
        add(3, "初登場セット", f"first_appearance 未設定: {len(nofa)} 件 — " + ", ".join(f"`{x}`" for x in nofa[:15]))
    # 網羅率の穴
    for k, h in COV_KEYS:
        miss = [r["set"]["id"] for r in rows if r["cells"][k] == "none"]
        if miss:
            p = 1 if k == "official_story" else (2 if k in ("flavor_text", "ja_names") else 3)
            add(p, "網羅率", f"{h} が未収集のセット {len(miss)}/{len(rows)}: " + ", ".join(f"`{x}`" for x in miss))
    norel = [r["set"]["id"] for r in rows if not r.get("release", {}).get("en")]
    if norel:
        add(2, "発売日", f"英語版の発売日が無いセット {len(norel)}/{len(rows)}: " + ", ".join(f"`{x}`" for x in norel))
    if not ents:
        add(1, "kb 空", "kb にエンティティがまだ無い。保管セッションの初回取り込み待ち。")

    items.sort(key=lambda x: (x[0], x[1]))
    L = ["# 穴・矛盾・次に調べること", "", f"_自動生成: `map/build.py` / kb スナップショット {stamp}_", "",
         "優先度: **P1** すぐ調べる（骨格・正史・矛盾） / **P2** 次のラウンド / **P3** 余裕があれば", ""]
    notes = MAP / "gaps-notes.md"
    if notes.exists():
        L += ["## 考察と具体的な問い（手書き: map/gaps-notes.md）", "", notes.read_text(encoding="utf-8").strip(), ""]
    L += ["## 自動検出", ""]
    if not items:
        L.append("（検出なし）")
    for i, (p, cat, txt) in enumerate(items, 1):
        L.append(f"{i}. **P{p}** [{cat}] {txt}")
    (MAP / "gaps.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    return items


# ---------------------------------------------------------------- missing ja
CARD_RE = re.compile(r"\*\*(.+?)\*\*（(set:[A-Za-z0-9_\-]+)\s+(\d+/\d+)")


def write_missing_ja(ents, stamp):
    """日本語名が無いエンティティの一覧（R4 の和名補完用）。kb の記述だけを使う。"""
    rows = []
    for eid, fm in sorted(ents.items()):
        names = fm.get("names") if isinstance(fm.get("names"), dict) else {}
        if filled(names.get("ja")):
            continue
        cards = []
        for m in CARD_RE.finditer(fm["_body"]):
            c = f"{m.group(1)}（{m.group(2)} {m.group(3)}）"
            if c not in cards:
                cards.append(c)
        if not cards:
            for f in as_list(fm.get("flavor")):
                if isinstance(f, dict) and f.get("card"):
                    c = f"{f['card']}（{f.get('set') or '?'}）"
                    if c not in cards:
                        cards.append(c)
        rows.append((eid.split(":")[0], eid, str(names.get("en") or eid.split(":", 1)[1]),
                     str(fm.get("first_appearance") or "—"), cards))
    order = {t: i for i, t in enumerate(TYPES)}
    rows.sort(key=lambda r: (order.get(r[0], 99), r[3], r[1]))
    L = ["# 日本語名が無いエンティティ（R4 の和名補完用）", "",
         f"_自動生成: `map/build.py` / kb スナップショット {stamp}_", "",
         f"**{len(rows)} 件。** カード列は、kb のフレーバー節で名前が出てくるカード（カード名・セット・番号）。"
         "そのエンティティ自身のカードとは限らない。和名を探すときの手がかりとして使う。", "",
         "| 種別 | ID | 英語名 | 初出セット | 関連カード（最大 3 枚） |", "|---|---|---|---|---|"]
    for t, eid, en, fa, cards in rows:
        cs = " / ".join(cards[:3]) + (f" ほか {len(cards) - 3} 枚" if len(cards) > 3 else "")
        L.append(f"| {t} | `{eid}` | {en.replace('|', '/')} | `{fa}` | {cs.replace('|', '/') or '—'} |")
    (MAP / "missing-ja.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    return len(rows)


# ---------------------------------------------------------------- main
def main():
    stamp = sys.argv[1] if len(sys.argv) > 1 else ""
    if not stamp:
        import subprocess
        try:
            stamp = subprocess.run(["git", "log", "-1", "--format=%h %cs", "--", str(KB)], cwd=ROOT,
                                   capture_output=True, text=True).stdout.strip() or "未コミット"
        except Exception:
            stamp = "?"
    ents = load_kb()
    graph = build_graph(ents)
    graph["generated_from"] = stamp
    (MAP / "graph.json").write_text(json.dumps(graph, ensure_ascii=False, indent=1), encoding="utf-8")
    rows = coverage(ents, graph)
    write_coverage(rows, stamp)
    write_overview(ents, graph, rows, stamp)
    items = write_gaps(ents, graph, rows, stamp)
    nja = write_missing_ja(ents, stamp)
    print(f"entities={len(ents)} nodes={len(graph['nodes'])} edges={len(graph['edges'])} "
          f"sets={len(rows)} coverage={score(rows)}% gaps={len(items)} missing_ja={nja}")


if __name__ == "__main__":
    main()
