"""Guide cards: the stale-card report.

One row per card and language. A row has a status (current, stale or missing) and a runtime
flag (fallback: the guide would answer an STE request with the English page).

The one editable source of a card is a file in this repository: English `tutorial/cards/en/<ID>.page`, STE
`tutorial/cards/ste/<ID>.page`. An STE file's first line is `; EN_SHA256 <sha256 of the English page file>`, the
marker the core already checks. Apps' `guide/` layout is generated from these files (`generate`); Apps `guide/`
is a target, and the check only reports how far it is from the sources. The Web mirror is
`src/core/core-guide/<ID>.page`. The review ledger (tutorial/reviews.json) holds the English and STE digests a
reviewer approved. Regeneration never writes the ledger or the marker.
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


def source_dirs(cfg, root):
    """(English, STE) card source folders in this repository."""
    cs = cfg["card_sources"]
    return Path(root) / cs["en"], Path(root) / cs["ste"]


def target_rel(cfg, lang):
    """Where a language's cards sit inside an Apps tree, for example `guide` and `guide/ste`."""
    t = cfg["cards"][lang]
    if not t.startswith("{apps}/"):
        raise Fail(f"sources.json cards.{lang} must start with {{apps}}/: {t}")
    return t[len("{apps}/"):]


def target_files(cfg, root):
    """{path relative to an Apps tree: bytes} that the sources generate."""
    en_dir, ste_dir = source_dirs(cfg, root)
    out = {}
    for lang, d in (("en", en_dir), ("ste", ste_dir)):
        for cid, data in read_cards(d).items():
            out[f"{target_rel(cfg, lang)}/{cid}.page"] = data
    return out


def generate(cfg, root, dest, check=False):
    """Write Apps' guide/ layout from the sources into `dest`, an Apps tree.

    Writes only files whose bytes differ and never deletes. Returns (written, unchanged, extra): the relative
    paths written (or, with check, that would be), the count already identical, and the `.page` files in the
    target folders that no source generates.
    """
    want = target_files(cfg, root)
    en_dir, ste_dir = source_dirs(cfg, root)
    for cid, data in read_cards(ste_dir).items():
        if cid not in read_cards(en_dir):
            raise Fail(f"{ste_dir}/{cid}.page has no English source {en_dir}/{cid}.page")
        if not re.match(re.escape(HDR) + r"[0-9a-f]{64}\n", data.decode(errors="replace")):
            raise Fail(f"{ste_dir}/{cid}.page: first line must be `{HDR}<sha256 of the English card>`")
    dest = Path(dest)
    written, same = [], 0
    for rel, data in sorted(want.items()):
        p = dest / rel
        if p.is_file() and p.read_bytes() == data:
            same += 1
            continue
        written.append(rel)
        if not check:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
    extra = []
    for lang in ("en", "ste"):
        d = dest / target_rel(cfg, lang)
        if d.is_dir():
            extra += [f"{target_rel(cfg, lang)}/{p.name}" for p in sorted(d.glob("*.page"))
                      if f"{target_rel(cfg, lang)}/{p.name}" not in want]
    return written, same, extra


def apps_drift(cfg, root, apps):
    """How far an Apps checkout's guide/ is from what the sources generate: (missing, differing, extra)."""
    want = target_files(cfg, root)
    missing = sorted(r for r in want if not (Path(apps) / r).is_file())
    differing = sorted(r for r in want if (Path(apps) / r).is_file() and (Path(apps) / r).read_bytes() != want[r])
    _, _, extra = generate(cfg, root, apps, check=True)
    return missing, differing, extra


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
    en_dir, ste_dir = source_dirs(cfg, root)
    en, ste = read_cards(en_dir), read_cards(ste_dir)
    mirror = read_cards(expand(cfg, cfg["cards"]["mirror"], root))
    feats = features(cfg, root)
    led = ledger(root)["cards"]
    ids = sorted(set(en) | set(mirror) | set(ste))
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
            row.update(status="missing", dep=f"tutorial/cards/en/{cid}.page", owner="Tutorials",
                       fix=f"Add tutorial/cards/en/{cid}.page; the Web mirror or an STE card has it")
        elif mirror.get(cid) != e:
            row.update(status="stale" if cid in mirror else "missing", dep=f"Web src/core/core-guide/{cid}.page differs from tutorial/cards/en/{cid}.page",
                       owner="Web", fix="In Web run `npm run core-guide:sync -- ../mARScom-apps`, review the diff, commit")
        else:
            unk = [s for s in info["screens"] if s not in feats]
            if len(unk) == len(info["screens"]):  # a card may name aliases (GW-BOOK BOOK); one known screen is enough
                row.update(status="stale", dep=f"screen {','.join(unk)} is not in Web guide_features.txt", owner="Tutorials",
                           fix=f"Correct the SCREENS line of tutorial/cards/en/{cid}.page or add the screen to Web")
            else:
                tables = [t for s in info["screens"] for t in feats.get(s, [])]
                ok = bound_keys(web, tables)
                bad = [k for k in info["keys"] if (len(k) == 1 or re.fullmatch(r"F\d+", k)) and k != "?" and k not in ok]
                if bad:
                    row.update(status="stale", dep=f"KEY line(s) {', '.join(bad)} not bound on {','.join(info['screens'])} in "
                               + ", ".join(sorted({web.table_file[t] for t in tables if t in web.table_file})),
                               owner="Tutorials", fix=f"Edit tutorial/cards/en/{cid}.page: use the key the sheet binds (or remove the KEY line once the key list is drawn from the sheet)")
        rows.append(row)
        # STE
        s = ste.get(cid)
        enh = sha(e) if e else None
        r2 = {"card": cid, "screens": info["screens"], "lang": "ste", "status": "current", "fallback": False,
              "dep": "", "owner": "", "fix": ""}
        if s is None:
            r2.update(status="missing", fallback=True, dep=f"tutorial/cards/ste/{cid}.page", owner="Tutorials",
                      fix=f"Write tutorial/cards/ste/{cid}.page from tutorial/cards/en/{cid}.page, then review it: "
                          f"`python3 -I tools/tutorials.py review card {cid} --reviewer NAME`")
        else:
            text = s.decode(errors="replace")
            m = re.match(re.escape(HDR) + r"([0-9a-f]{64})\n", text)
            L = led.get(cid)
            if e is None:
                r2.update(status="stale", fallback=True, dep=f"tutorial/cards/en/{cid}.page is missing", owner="Tutorials", fix="Restore the English card or remove the STE card")
            elif not m or m.group(1) != enh:
                r2.update(status="stale", fallback=True,
                          dep=f"English tutorial/cards/en/{cid}.page changed after the STE card was written ({(m.group(1)[:8] if m else 'no marker')} vs {enh[:8]})",
                          owner="Tutorials", fix=f"Revise tutorial/cards/ste/{cid}.page against the English, then `python3 -I tools/tutorials.py review card {cid} --reviewer NAME`")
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
    en_dir, sdir = source_dirs(cfg, root)
    en = read_cards(en_dir).get(cid)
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
