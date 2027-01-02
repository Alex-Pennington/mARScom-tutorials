"""Guide cards: the stale-card report.

One row per card and language. A row has a status (current, stale or missing) and a runtime
flag (fallback: the guide would answer an STE request with the English page).

The one editable source of a card is a file in this repository: English `tutorial/cards/en/<ID>.page`, STE
`tutorial/cards/ste/<ID>.page`. An STE file's first line is `; EN_SHA256 <sha256 of the English page file>`, the
marker the core already checks. A card never types a key: it writes `{key:table.action}` (Web's own form), which
the sheet fills, or `{press:Name}` for a key no sheet binds (listed in tutorial/unsheeted-keys.json). Apps'
`guide/` and Web's `src/core/core-guide/` are generated from the rendered cards (`generate`), and a difference in
either makes the card stale. The STE marker and the review ledger (tutorial/reviews.json) hold digests of the
rendered text, so a key change in a sheet flags the card. Regeneration never writes the ledger or the marker.
"""
import re
from pathlib import Path

import bindings

from tutlib import ROOT, Fail, expand, load_json, repo_dir, sha, canon

HDR = "; EN_SHA256 "
REF = re.compile(r"\{(key|press):([^}\n]+)\}")
GLOBAL_TABLES = ("fkeys", "screens", "confirm", "bar-end")

# A key typed by hand. A bare letter or "a" cannot always be told from a word; docs say which shapes are caught.
TYPED = [re.compile(x) for x in (
    r"\b(?:Ctrl|Control|Alt|Shift)(?:\+[A-Za-z0-9=\-]+)+",
    r"\bF(?:1[0-2]|[1-9])\b",
    r"\b(?:Esc|Escape|Tab|Backspace|Del|Page Up|Page Down|Up|Down|Left|Right|Home|End|Space)\b(?!\+)",
    r"\bEnter\b(?!\s+(?:the|your|a|an|each|its|only)\b)",
    r"(?:(?<=[Pp]ress )|(?<=[Pp]ush ))(?!a$)\S(?![\w'])",
    r"(?<=[Tt]he )\S(?= key\b)",
    r"(?<![\w'\-.=+{])(?<!\d )(?<!Annex )(?<!= )[b-hj-zB-HJ-Z](?![\w'\-=+})])(?!\.\w)",
    r"(?<!\S)[?/](?=[\s,.;:]|$)",
    r"\ba(?= (?:retries|sends|to send)\b)|^\d(?= (?:opens|gives)\b)|^A(?= plays\b)",
)]


def typed_keys_line(line):
    """Spans of hand-typed keys in one line of card text, placeholders excluded."""
    plain = REF.sub(lambda m: " " * len(m.group(0)), line)
    spans = []
    for rx in TYPED:
        for m in rx.finditer(plain):
            if not any(a < m.end() and m.start() < b for a, b in spans):
                spans.append(m.span())
    return sorted(spans)


def card_text_lines(data):
    """(line number, line) of the card's written text: everything from BEGIN_TEXT on."""
    body = False
    for n, line in enumerate(data.decode(errors="replace").split("\n"), 1):
        if body and line not in ("END", "BEGIN_EXAMPLE", "BEGIN_TEXT"):
            yield n, line
        body = body or line == "BEGIN_TEXT"


def keycap(name):
    """The name on the keycap, as Web's guide-page.mjs writes it."""
    name = re.sub(r"^Arrow(?=.)", "", name)
    name = re.sub(r"^Page(?=Up$|Down$)", "Page ", name)
    return "Esc" if name == "Escape" else name


def unsheeted(root):
    p = Path(root) / "tutorial" / "unsheeted-keys.json"
    return load_json(p) if p.is_file() else {}


class Cards:
    """The card sources rendered against one Web checkout."""

    def __init__(self, cfg, root, web):
        self.cfg, self.root, self.web = cfg, Path(root), web
        self.feats = features(cfg, root)
        self.listed = unsheeted(root)
        en_dir, ste_dir = source_dirs(cfg, root)
        self.src = {"en": read_cards(en_dir), "ste": read_cards(ste_dir)}
        self.dirs = {"en": en_dir, "ste": ste_dir}
        self.info = {cid: parse_card(d) for cid, d in self.src["en"].items()}

    def allowed(self, cid):
        """The key tables a card may name: of its screens, of the cards it says "See" to, and the frame's."""
        info = self.info.get(cid, {"screens": [], "see": []})
        ids = list(info["screens"] or [cid]) + [cid]
        for other in info["see"]:
            ids += [other] + self.info.get(other, {}).get("screens", [])
        return set(GLOBAL_TABLES) | {t for s in ids for t in self.feats.get(s, [])}

    def render(self, lang, cid):
        """(bytes, problems). A problem names the file, line and correction; its placeholder is left in place."""
        data = self.src[lang][cid]
        rel = f"{self.cfg['card_sources'][lang]}/{cid}.page"
        probs = []
        for n, line in card_text_lines(data):
            for a, b in typed_keys_line(line):
                probs.append(f"{rel}:{n}: types a key ('{line[a:b]}'). Write {{key:table.action}} so the sheet decides")
        for n, line in enumerate(data.decode(errors="replace").split("\n"), 1):
            if line.split(" ", 1)[0] in ("KEY", "HELP"):
                probs.append(f"{rel}:{n}: a KEY or HELP line. The key list is drawn from the sheet; remove it")
        allowed = self.allowed(cid)

        def sub(m):
            kind, ref = m.group(1), m.group(2)
            if kind == "press":
                source = self.listed.get(cid, {}).get(ref)
                if not source:
                    probs.append(f"{rel}: {{press:{ref}}} is not listed for {cid} in tutorial/unsheeted-keys.json")
                    return m.group(0)
                f = self.web.dir / source
                if not f.is_file() or not re.search(PRESS_SHAPES.get(ref, re.escape(ref)), f.read_text(errors="replace")):
                    probs.append(f"{rel}: {{press:{ref}}}: Web {source} no longer shows that key; correct "
                                 "tutorial/unsheeted-keys.json")
                return ref
            table, _, action = ref.partition(".")
            entry = self.web.tables.get(table, {}).get(action)
            if not entry or "key" not in entry:
                probs.append(f"{rel}: wrong key {{key:{ref}}}: no such key in Web's sheets")
                return m.group(0)
            if table not in allowed and ref != "main.guide":
                probs.append(f"{rel}: wrong key {{key:{ref}}}: table {table} is not on this card's screens or See list")
            return keycap(entry.get("show") or entry["key"])

        out = REF.sub(sub, data.decode()).encode()
        return out, probs

    def rendered(self, lang):
        return {cid: self.render(lang, cid)[0] for cid in self.src[lang]}


PRESS_SHAPES = {"Up": r"ArrowUp|Up/Down|\bUp\b", "Down": r"ArrowDown|Up/Down|\bDown\b", "Esc": r"Escape|\bEsc\b",
                "j": r"j/k", "1": r"1-9", "9": r"1-9"}


def read_cards(d):
    d = Path(d)
    return {p.stem: p.read_bytes() for p in sorted(d.glob("*.page"))} if d.is_dir() else {}


def parse_card(data):
    """The header of a card."""
    c = {"screens": [], "see": []}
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


def target_files(cfg, root, web, key="en"):
    """{path relative to the target tree: bytes} that the sources generate. `key` "mirror" is Web's copy."""
    cards = Cards(cfg, root, web)
    base = {lang: cfg["cards"][lang].split("/", 1)[1] for lang in ("en", "ste")}
    if key == "mirror":
        m = cfg["cards"]["mirror"].split("/", 1)[1]
        base = {"en": m, "ste": f"{m}/ste"}
    out, probs = {}, []
    for lang in ("en", "ste"):
        for cid in cards.src[lang]:
            data, p = cards.render(lang, cid)
            probs += p
            out[f"{base[lang]}/{cid}.page"] = data
    if probs:
        raise Fail("\n".join(probs))
    return out, base


def generate(cfg, root, dest, web, check=False, key="en"):
    """Write the rendered cards into `dest`, an Apps tree (or, with key "mirror", a Web tree).

    Writes only files whose bytes differ and never deletes. Returns (written, unchanged, extra): the relative
    paths written (or, with check, that would be), the count already identical, and the `.page` files in the
    target folders that no source generates.
    """
    en_dir, ste_dir = source_dirs(cfg, root)
    for cid, data in read_cards(ste_dir).items():
        if cid not in read_cards(en_dir):
            raise Fail(f"{ste_dir}/{cid}.page has no English source {en_dir}/{cid}.page")
        if not re.match(re.escape(HDR) + r"[0-9a-f]{64}\n", data.decode(errors="replace")):
            raise Fail(f"{ste_dir}/{cid}.page: first line must be `{HDR}<sha256 of the English card>`")
    want, base = target_files(cfg, root, web, key)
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
        d = dest / base[lang]
        if d.is_dir():
            extra += [f"{base[lang]}/{p.name}" for p in sorted(d.glob("*.page")) if f"{base[lang]}/{p.name}" not in want]
    return written, same, extra


def features(cfg, root):
    """screen or page id -> key tables, from Web's guide-features.json."""
    p = expand(cfg, cfg["features"], root)
    if not p.is_file():
        raise Fail(f"{p}: missing; cannot map screens to key tables", 2)
    out = {}
    for g in load_json(p):
        for page in g["pages"]:
            out.setdefault(page, [])
            if g["table"] not in out[page]:
                out[page].append(g["table"])
    out.setdefault("FKEYS", ["fkeys"])  # Web: all shortcuts in the fkeys tables share the FKEYS topic
    return out


def ledger(root):
    p = Path(root) / "tutorial" / "reviews.json"
    return load_json(p) if p.is_file() else {"cards": {}, "lessons": {}}


def known_gaps(root):
    p = Path(root) / "verification" / "known-gaps.json"
    return load_json(p).get("gaps", []) if p.is_file() else []


def build_rows(cfg, root, web):
    cards = Cards(cfg, root, web)
    en_dir, ste_dir = cards.dirs["en"], cards.dirs["ste"]
    en, ste = cards.src["en"], cards.src["ste"]
    mirror_dir = expand(cfg, cfg["cards"]["mirror"], root)
    mirror = {"en": read_cards(mirror_dir), "ste": read_cards(mirror_dir / "ste")}
    apps = {lang: read_cards(expand(cfg, cfg["cards"][lang], root)) for lang in ("en", "ste")}
    feats = cards.feats
    led = ledger(root)["cards"]
    approved = load_json(bindings.review_path(root))
    ids = sorted(set(approved) | set(led) | set(en) | set(ste) | set(mirror["en"]) | set(mirror["ste"])
                 | set(apps["en"]) | set(apps["ste"]))
    rows = []
    regen = "`python3 -I tools/tutorials.py generate-cards --apps <Apps worktree>`, review the diff, commit"
    sync = "In Web run `npm run core-guide:sync -- <Apps worktree>` (or generate-cards --web), review the diff, commit"

    def drift(r, lang, cid, want):
        """A generated copy that is not what the sources give."""
        issues = []
        for name, have, owner, fix, rel in (("Apps", apps, "Apps", regen, cfg["cards"][lang].split("/", 1)[1]),
                                            ("Web", mirror, "Web", sync, cfg["cards"]["mirror"].split("/", 1)[1]
                                             + ("" if lang == "en" else "/ste"))):
            if have[lang].get(cid) != want:
                issues.append((owner, fix, f"{name} {rel}/{cid}.page", cid not in have[lang]))
        if issues:
            r.update(status="missing" if any(i[3] for i in issues) else "stale",
                     owner=", ".join(i[0] for i in issues), fix=". ".join(i[1] for i in issues),
                     dep=", ".join(i[2] for i in issues) + f" — expected output of tutorial/cards/{lang}/{cid}.page and its sheet")
        return bool(issues)

    for cid in ids:
        e, probs = cards.render("en", cid) if cid in en else (None, [])
        info = cards.info.get(cid, {"screens": []})
        if e and not info["screens"]:
            info["screens"] = [cid]  # a card with no SCREENS line is looked up by its own id
        row = {"card": cid, "screens": info["screens"], "lang": "en", "status": "current", "fallback": False,
               "dep": "", "owner": "", "fix": ""}
        if e is None:
            row.update(status="missing", dep=f"tutorial/cards/en/{cid}.page", owner="Tutorials",
                       fix=f"Add tutorial/cards/en/{cid}.page; Apps, Web or an STE card has it")
        elif probs:
            row.update(status="stale", dep="; ".join(probs), owner="Tutorials", fix=f"Correct tutorial/cards/en/{cid}.page")
        elif not drift(row, "en", cid, e) and not any(s in feats for s in info["screens"]):
            # a card may name aliases (GW-BOOK BOOK); one known screen is enough
            row.update(status="stale", dep=f"screen {','.join(info['screens'])} is not in Web guide-features.json", owner="Tutorials",
                       fix=f"Correct the SCREENS line of tutorial/cards/en/{cid}.page or add the screen to Web")
        rows.append(row)
        # STE
        enh = sha(e) if e is not None else None
        r2 = {"card": cid, "screens": info["screens"], "lang": "ste", "status": "current", "fallback": False,
              "dep": "", "owner": "", "fix": "", "reviewedBy": ""}
        if cid not in ste:
            r2.update(status="missing", fallback=True, dep=f"tutorial/cards/ste/{cid}.page", owner="Tutorials",
                      fix=f"Write tutorial/cards/ste/{cid}.page from tutorial/cards/en/{cid}.page, then review it: "
                          f"`python3 -I tools/tutorials.py review card {cid} --reviewer NAME`")
        else:
            s, sprobs = cards.render("ste", cid)
            m = re.match(re.escape(HDR) + r"([0-9a-f]{64})\n", s.decode(errors="replace"))
            L = led.get(cid)
            again = f"then `python3 -I tools/tutorials.py review card {cid} --reviewer NAME`"
            if e is None:
                r2.update(status="stale", fallback=True, dep=f"tutorial/cards/en/{cid}.page is missing", owner="Tutorials",
                          fix="Restore the English card or remove the STE card")
            elif sprobs:
                r2.update(status="stale", fallback=True, dep="; ".join(sprobs), owner="Tutorials",
                          fix=f"Correct tutorial/cards/ste/{cid}.page")
            elif not m or m.group(1) != enh:
                r2.update(status="stale", fallback=True,
                          dep=f"English card {cid} changed after the STE card was reviewed, in its words or a sheet key "
                              f"({(m.group(1)[:8] if m else 'no marker')} vs {enh[:8]})",
                          owner="Tutorials", fix=f"Read tutorial/cards/ste/{cid}.page against the English, {again}")
            elif not L or not L.get("reviewer", "").strip() or L.get("en_sha256") != enh or L.get("ste_sha256") != sha(s):
                why = "not reviewed" if not L else ("English changed since the review" if L.get("en_sha256") != enh
                                                    else "STE text changed since the review")
                r2.update(status="stale", dep=f"review ledger tutorial/reviews.json: {why}", owner="Tutorials",
                          fix=f"Read the STE card against the English, {again}")
            else:
                r2["reviewedBy"] = reviewer_kind(L["reviewer"])
                drift(r2, "ste", cid, s)
        live_marker = re.match(rb"; EN_SHA256 ([0-9a-f]{64})\n", apps["ste"].get(cid, b""))
        if not live_marker or live_marker[1].decode() != sha(apps["en"].get(cid, b"")):
            r2["fallback"] = True
        rows.append(r2)
    bindings.check(cards, rows, approved, parse_card)
    return rows


def reviewer_kind(name):
    """An agent's review is not a person's: the report counts them apart."""
    return "agent" if re.search(r"(?i)agent|worker|claude|codex", name) else "person"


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


def review_card(root, cfg, web, cid, reviewer):
    cards = Cards(cfg, root, web)
    if cid not in cards.src["en"]:
        raise Fail(f"no English card {cid}")
    sp = cards.dirs["ste"] / f"{cid}.page"
    if not sp.is_file():
        raise Fail(f"{sp}: no STE card to review")
    en, p1 = cards.render("en", cid)
    text = sp.read_text()
    body = re.sub(r"^" + re.escape(HDR) + r"[0-9a-f]{64}\n", "", text)
    sp.write_text(f"{HDR}{sha(en)}\n{body}")
    cards.src["ste"][cid] = sp.read_bytes()
    ste, p2 = cards.render("ste", cid)
    if p1 or p2:
        sp.write_text(text)
        raise Fail("\n".join(p1 + p2))
    led = ledger(root)
    led["cards"][cid] = {"en_sha256": sha(en), "ste_sha256": sha(ste), "reviewer": reviewer}
    (Path(root) / "tutorial" / "reviews.json").write_text(canon(led))
    return f"reviewed {cid}: marker and ledger now match English {sha(en)[:8]}"
