"""Guide cards: the stale-card report.

One row per card and language. A row has a status (current, stale or missing) and a runtime
flag (fallback: the guide would answer an STE request with the English page).

English card source: Apps `guide/<ID>.page`. STE card source: Apps `guide/ste/<ID>.page`, first line
`; EN_SHA256 <sha256 of the English page file>`, the marker the core already checks. The Web mirror
is `src/core/core-guide/<ID>.page`. The review ledger (tutorial/reviews.json) holds the English and
STE digests a reviewer approved. Regeneration never writes the ledger or the marker.
"""
import re
from pathlib import Path

from tutlib import ROOT, Fail, expand, load_json, repo_dir, sha, canon

HDR = "; EN_SHA256 "


def read_cards(d):
    d = Path(d)
    return {p.stem: p.read_bytes() for p in sorted(d.glob("*.page"))} if d.is_dir() else {}


def parse_card(data):
    c = {"screens": [], "keys": [], "see": []}
    for line in data.decode(errors="replace").splitlines():
        if line.startswith("BEGIN_TEXT"):
            break
        w = line.split()
        if not w:
            continue
        if w[0] == "SCREENS":
            c["screens"] = w[1:]
        elif w[0] == "SEE":
            c["see"] = w[1:]
        elif w[0] == "KEY" and len(w) > 1:
            c["keys"].append(w[1])
    return c


def features(cfg, root):
    """screen id -> key tables, from Web's guide_features.txt."""
    p = expand(cfg, cfg["features"], root)
    if not p.is_file():
        raise Fail(f"{p}: missing; cannot map screens to key tables", 2)
    out = {}
    for line in p.read_text().splitlines():
        if line.startswith("#") or not line.strip():
            continue
        w = line.split()
        if len(w) >= 2:
            out.setdefault(w[0], [])
            if w[1] not in out[w[0]]:
                out[w[0]].append(w[1])
    out.setdefault("FKEYS", ["fkeys"])  # Web: all shortcuts in the fkeys tables share the FKEYS topic
    return out


def bound_keys(web, tables):
    ks = set()
    for t in tables + ["screens", "fkeys", "confirm", "bar-end"]:
        for e in web.tables.get(t, {}).values():
            for f in ("key", "show", "fkey"):
                if e.get(f):
                    ks.add(e[f])
    return ks


def ledger(root):
    p = Path(root) / "tutorial" / "reviews.json"
    return load_json(p) if p.is_file() else {"cards": {}, "lessons": {}}


def known_gaps(root):
    p = Path(root) / "verification" / "known-gaps.json"
    return load_json(p).get("gaps", []) if p.is_file() else []


def build_rows(cfg, root, web):
    en = read_cards(expand(cfg, cfg["cards"]["en"], root))
    ste = read_cards(expand(cfg, cfg["cards"]["ste"], root))
    mirror = read_cards(expand(cfg, cfg["cards"]["mirror"], root))
    feats = features(cfg, root)
    led = ledger(root)["cards"]
    ids = sorted(set(en) | set(mirror))
    rows = []
    for cid in ids:
        e = en.get(cid)
        info = parse_card(e) if e else {"screens": [], "keys": []}
        if e and not info["screens"]:
            info["screens"] = [cid]  # a card with no SCREENS line is looked up by its own id
        # English
        row = {"card": cid, "screens": info["screens"], "lang": "en", "status": "current", "fallback": False,
               "dep": "", "owner": "", "fix": ""}
        if e is None:
            row.update(status="missing", dep=f"Apps guide/{cid}.page", owner="Apps",
                       fix=f"Add guide/{cid}.page to Apps; the Web mirror has it")
        elif mirror.get(cid) != e:
            row.update(status="stale" if cid in mirror else "missing", dep=f"Web src/core/core-guide/{cid}.page differs from Apps guide/{cid}.page",
                       owner="Web", fix="In Web run `npm run core-guide:sync -- ../mARScom-apps`, review the diff, commit")
        else:
            unk = [s for s in info["screens"] if s not in feats]
            if len(unk) == len(info["screens"]):  # a card may name aliases (GW-BOOK BOOK); one known screen is enough
                row.update(status="stale", dep=f"screen {','.join(unk)} is not in Web guide_features.txt", owner="Apps",
                           fix=f"Correct the SCREENS line of guide/{cid}.page or add the screen to Web")
            else:
                tables = [t for s in info["screens"] for t in feats.get(s, [])]
                ok = bound_keys(web, tables)
                bad = [k for k in info["keys"] if (len(k) == 1 or re.fullmatch(r"F\d+", k)) and k != "?" and k not in ok]
                if bad:
                    row.update(status="stale", dep=f"KEY line(s) {', '.join(bad)} not bound on {','.join(info['screens'])} in "
                               + ", ".join(sorted({web.table_file[t] for t in tables if t in web.table_file})),
                               owner="Apps", fix=f"Edit guide/{cid}.page: use the key the sheet binds (or remove the KEY line once the key list is drawn from the sheet)")
        rows.append(row)
        # STE
        s = ste.get(cid)
        enh = sha(e) if e else None
        r2 = {"card": cid, "screens": info["screens"], "lang": "ste", "status": "current", "fallback": False,
              "dep": "", "owner": "", "fix": ""}
        if s is None:
            r2.update(status="missing", fallback=True, dep=f"Apps guide/ste/{cid}.page", owner="Apps",
                      fix=f"Write guide/ste/{cid}.page from guide/{cid}.page, then review it: "
                          f"`python3 -I tools/tutorials.py review card {cid} --reviewer NAME`")
        else:
            text = s.decode(errors="replace")
            m = re.match(re.escape(HDR) + r"([0-9a-f]{64})\n", text)
            L = led.get(cid)
            if e is None:
                r2.update(status="stale", fallback=True, dep=f"guide/{cid}.page is missing", owner="Apps", fix="Restore the English card or remove the STE card")
            elif not m or m.group(1) != enh:
                r2.update(status="stale", fallback=True,
                          dep=f"English guide/{cid}.page changed after the STE card was written ({(m.group(1)[:8] if m else 'no marker')} vs {enh[:8]})",
                          owner="Apps", fix=f"Revise guide/ste/{cid}.page against the English, then `python3 -I tools/tutorials.py review card {cid} --reviewer NAME`")
            elif not L or L.get("en_sha256") != enh or L.get("ste_sha256") != sha(s):
                why = "not reviewed" if not L else ("English changed since the review" if L.get("en_sha256") != enh else "STE text edited since the review")
                r2.update(status="stale", dep=f"review ledger tutorial/reviews.json: {why}", owner="Tutorials",
                          fix=f"Read the STE card against the English, then `python3 -I tools/tutorials.py review card {cid} --reviewer NAME`")
        rows.append(r2)
    return rows, set(en) | set(mirror), feats


def apply_gaps(rows, gaps):
    """Rows covered by a known gap are `waived`. A gap that matches no row is itself an error."""
    unused = []
    for g in gaps:
        hit = 0
        for r in rows:
            if r["lang"] == g["lang"] and r["status"] == g["status"] and (g["cards"] == "*" or r["card"] in g["cards"]):
                r["waived"] = g["reason"]
                hit += 1
        if not hit:
            unused.append(g)
    return unused


def totals(rows):
    t = {"current": 0, "stale": 0, "missing": 0, "fallback": 0}
    for r in rows:
        t[r["status"]] += 1
        t["fallback"] += 1 if r["fallback"] else 0
    return t


def format_rows(rows, lessons=None):
    out = []
    head = f"{'card':<14}{'lang':<5}{'status':<9}{'fb':<4}screen / changed dependency / owner / correction"
    out.append(head)
    waived = {}
    for r in rows:
        if r["status"] != "current" and r.get("waived"):
            waived.setdefault((r["lang"], r["status"], r["waived"]), []).append(r["card"])
    for (lang, st, why), cs in sorted(waived.items()):
        out.append(f"waived known gap: {len(cs)} {lang} card(s) {st}: {why}")
    for r in rows:
        if r["status"] == "current" or r.get("waived"):
            continue
        w = ""
        out.append(f"{r['card']:<14}{r['lang']:<5}{r['status']:<9}{'yes' if r['fallback'] else 'no':<4}"
                   f"screen {','.join(r['screens']) or '-'}{w}")
        out.append(f"{'':<32}changed: {r['dep']}")
        out.append(f"{'':<32}owner: {r['owner']}")
        out.append(f"{'':<32}fix: {r['fix']}")
    return "\n".join(out)


def review_card(root, cfg, cid, reviewer):
    en = read_cards(expand(cfg, cfg["cards"]["en"], root)).get(cid)
    sdir = expand(cfg, cfg["cards"]["ste"], root)
    sp = sdir / f"{cid}.page"
    if en is None:
        raise Fail(f"no English card {cid}")
    if not sp.is_file():
        raise Fail(f"{sp}: no STE card to review")
    text = sp.read_text()
    body = re.sub(r"^" + re.escape(HDR) + r"[0-9a-f]{64}\n", "", text)
    new = f"{HDR}{sha(en)}\n{body}"
    sp.write_text(new)
    led = ledger(root)
    led["cards"][cid] = {"en_sha256": sha(en), "ste_sha256": sha(new.encode()), "reviewer": reviewer}
    (Path(root) / "tutorial" / "reviews.json").write_text(canon(led))
    return f"reviewed {cid}: marker and ledger now match English {sha(en)[:8]}"
