#!/usr/bin/env python3
"""mARScom-tutorials: build, check and report. Run as `python3 -I tools/tutorials.py <command>`.

Commands
  check          The one verification command: pins, lint, records, lessons, pictures, stale-card report.
  build          Write the walk records and the rendered lessons. `build --check` writes nothing.
  cards          The stale-card report alone.
  generate-cards Write the cards, keys filled from Web's sheets, into an Apps tree (`--apps DIR`) and Web's mirror
                 (`--web DIR`). `--check` writes nothing and fails on a difference.
  review         `review card ID --reviewer NAME` or `review lesson ID [--step S] --reviewer NAME`.
  sidecar        Write the provenance file of a picture: `sidecar T07.settings.new-en.png`.
  import-walk    One-time import of a Web walk record into tutorial/walks/ (names the steps).
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cardlib  # noqa: E402
import bindings  # noqa: E402
from tutlib import (ROOT, Fail, Web, canon, check_captures, check_pins, config, load_json, load_walk, parse_lesson,  # noqa: E402
                    prose_hash, render_lesson, resolve_record, row_parts, row_slug, sha, step_digest, repo_dir)


def lessons(root):
    return sorted(p.name.split(".")[0] for p in (Path(root) / "tutorial" / "lessons").glob("T*.en.md"))


def paths(root, wid, lid, row):
    s = row_slug(row)
    return (Path(root) / "tutorial" / "records" / f"{wid}.{s}.json", Path(root) / "tutorial" / "build" / s / f"{lid}.md")


def compute(root, cfg, web):
    """Everything generated, from the sources: {path: text}, records, and lesson rows."""
    out, records, rows = {}, {}, []
    led = cardlib.ledger(root)["lessons"]
    ids = lessons(root)
    missing = {key.split("/")[0] for key in led} - set(ids)
    if not ids or missing:
        raise Fail(f"Restore the missing English lessons in tutorial/lessons: {sorted(missing) or 'no lessons found'}", 2)
    for lid in ids:
        fm, en_blocks, _ = parse_lesson(Path(root) / "tutorial" / "lessons" / f"{lid}.en.md")
        wid = fm["walk"]
        wtext = (Path(root) / "tutorial" / "walks" / f"{wid}.json").read_text()
        walk = load_walk(root, wid)
        for row in cfg["rows"]:
            rec = resolve_record(web, wtext, walk, row)
            records[(wid, row)] = rec
            rp, bp = paths(root, wid, lid, row)
            md, info = render_lesson(root, lid, row, rec, web)
            out[rp] = canon(rec)
            out[bp] = md
            _, lang = row_parts(row)
            if lang == "en":
                continue
            _, ste_blocks, _ = parse_lesson(Path(root) / "tutorial" / "lessons" / f"{lid}.{lang}.md") \
                if (Path(root) / "tutorial" / "lessons" / f"{lid}.{lang}.md").is_file() else ({}, {}, [])
            for st in rec["steps"]:
                sid = st["id"]
                if sid not in en_blocks:
                    continue
                enh = prose_hash(en_blocks[sid]["prose"])
                r = {"card": f"{lid}/{sid}", "screens": [st["screen"]], "lang": lang, "status": "current", "fallback": False,
                     "dep": "", "owner": "", "fix": "", "kind": "lesson"}
                b = ste_blocks.get(sid)
                if b is None:
                    r.update(status="missing", fallback=True, dep=f"tutorial/lessons/{lid}.{lang}.md block '{sid}'", owner="Tutorials",
                             fix=f"Write the '{sid}' block in {lid}.{lang}.md, then `python3 -I tools/tutorials.py review lesson {lid} --step {sid} --reviewer NAME`")
                elif b["en_sha"] != enh:
                    r.update(status="stale", dep=f"English block '{sid}' of {lid}.en.md changed ({(b['en_sha'] or 'no marker')[:8]} vs {enh[:8]})",
                             owner="Tutorials", fix=f"Revise the '{sid}' block of {lid}.{lang}.md, then `python3 -I tools/tutorials.py review lesson {lid} --step {sid} --reviewer NAME`")
                else:
                    L = led.get(f"{lid}/{sid}")
                    if not L or not L.get("reviewer", "").strip() or L.get("en_sha256") != enh or L.get("ste_sha256") != prose_hash(b["prose"]):
                        why = "not reviewed" if not L else ("English changed since the review" if L.get("en_sha256") != enh else "STE prose edited since the review")
                        r.update(status="stale", dep=f"review ledger tutorial/reviews.json: {why}", owner="Tutorials",
                                 fix=f"Read the block against the English, then `python3 -I tools/tutorials.py review lesson {lid} --step {sid} --reviewer NAME`")
                rows.append(r)
    return out, records, rows


def changed_files(old, new):
    try:
        o = json.loads(old)
    except ValueError:
        return []
    of = o.get("sources", {}).get("mARScom-web", {}).get("files", {})
    nf = json.loads(new).get("sources", {}).get("mARScom-web", {}).get("files", {})
    ch = [f"{f} ({of.get(f, 'new')[:8]} -> {nf[f][:8]})" for f in nf if of.get(f) != nf[f]]
    if o.get("walkSha256") != json.loads(new).get("walkSha256"):
        ch.append("tutorial/walks (walk spec changed)")
    return ch


def cmd_build(a, root, cfg):
    web = Web(cfg, root)
    check_pins(cfg, root, a.no_pin_check)
    out, _, _ = compute(root, cfg, web)
    wrote = 0
    problems = []
    for p, text in out.items():
        cur = p.read_text() if p.is_file() else None
        if cur == text:
            continue
        if a.check:
            rel = p.relative_to(root)
            dep = ", ".join(changed_files(cur, text)) if cur and p.suffix == ".json" else "prose, record or walk"
            problems.append(f"{rel}: {'missing' if cur is None else 'stale'} (changed: {dep or 'rendering'}). "
                            f"Fix: python3 -I tools/tutorials.py build, then review the diff")
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text)
            wrote += 1
            print(f"wrote {p.relative_to(root)}")
    if a.check:
        return problems
    print(f"build: {wrote} file(s) written, {len(out) - wrote} unchanged")
    return []


def cmd_cards(a, root, cfg, web, lesson_rows):
    rows = cardlib.build_rows(cfg, root, web)
    unused = cardlib.apply_gaps(rows, [] if a.strict else cardlib.known_gaps(root))
    return rows, unused


def cmd_generate_cards(a, root):
    cfg = config(root)
    web = Web(cfg, root)
    if not (a.apps or a.web):
        raise Fail("generate-cards: name --apps DIR, --web DIR or both", 2)
    rc = 0
    for label, target, key, mark in (("Apps", a.apps, "en", "guide"), ("Web", a.web, "mirror", "src/core")):
        if not target:
            continue
        dest = Path(target).resolve()
        if not (dest / mark).is_dir():
            raise Fail(f"{target}: not a {label} tree (no {mark}/ folder)", 2)
        written, same, extra = cardlib.generate(cfg, root, dest, web, check=a.check, key=key)
        for rel in written:
            print(("would write " if a.check else "wrote ") + rel)
        for rel in extra:
            print(f"extra (no source generates it; left alone): {rel}")
        print(f"generate-cards {label}: {len(written)} file(s) {'that differ' if a.check else 'written'}, {same} unchanged, {len(extra)} extra")
        rc = 1 if a.check and (written or extra) else rc
    return rc


def report(rows, lrows, cap, unused, strict):
    out = []
    for title, rs in (("Guide cards", rows), ("Lesson blocks", lrows)):
        t = cardlib.totals(rs)
        out.append(f"{title}: current {t['current']}, stale {t['stale']}, missing {t['missing']}, fallback {t['fallback']} "
                   f"(of {len(rs)} rows)")
        by_lang = {}
        for r in rs:
            by_lang.setdefault(r["lang"], []).append(r)
        for lang, rr in sorted(by_lang.items()):
            tt = cardlib.totals(rr)
            out.append(f"  {lang}: current {tt['current']}, stale {tt['stale']}, missing {tt['missing']}, fallback {tt['fallback']}")
        body = cardlib.format_rows(rs)
        if body.count("\n"):
            out.append(body)
        out.append("")
    if cap:
        out.append("Pictures:")
        for c in cap:
            out.append(f"  {c['item']}: {c['state']}; changed: {c['dep']}; owner: {c['owner']}; fix: {c['fix']}")
        out.append("")
    for g in unused:
        out.append(f"known gap matches nothing: {g}")
    return "\n".join(out)


def cmd_check(a, root):
    cfg = config(root)
    fails = []
    lines = check_pins(cfg, root, a.no_pin_check)
    web = Web(cfg, root)
    fails += cmd_build(argparse.Namespace(check=True, no_pin_check=True), root, cfg)
    out, records, lrows = compute(root, cfg, web)
    cap = check_captures(root, records)
    rows, unused = cmd_cards(a, root, cfg, web, lrows)
    ste = [r for r in rows if r["lang"] == "ste" and r["status"] == "current"]
    ledles = cardlib.ledger(root)["lessons"]
    les = [r for r in lrows if r["status"] == "current"]
    persons = sum(r["reviewedBy"] == "person" for r in ste) + sum(
        cardlib.reviewer_kind(ledles[r["card"]]["reviewer"]) == "person" for r in les if r["card"] in ledles)
    lines.append(f"STE reviews that are current: {persons} by a person, {len(ste) + len(les) - persons} by an agent only "
                 f"(of {len(ste)} cards and {len(les)} lesson blocks)")
    if fails:
        lines.extend(["Generated output drift:", *fails])
    txt = "\n".join(lines) + "\n\n" + report(rows, lrows, cap, unused, a.strict)
    if a.report:
        Path(a.report).parent.mkdir(parents=True, exist_ok=True)
        Path(a.report).write_text(txt + "\n")
        Path(a.report).with_suffix(".json").write_text(canon({"cards": rows, "lessons": lrows, "pictures": cap, "outputs": fails,
                                                              "totals": {"cards": cardlib.totals(rows), "lessons": cardlib.totals(lrows)}}))
    print(txt)
    for r in rows:
        if r["status"] != "current" and not r.get("waived"):
            fails.append(f"card {r['card']} ({r['lang']}) is {r['status']}")
    for r in lrows:
        if r["status"] != "current":
            fails.append(f"lesson block {r['card']} ({r['lang']}) is {r['status']}")
    fails += [f"picture {c['item']} is {c['state']}" for c in cap]
    fails += [f"unused known gap {g['lang']}/{g['status']}" for g in unused]
    if fails:
        print("\nFAIL:")
        for f in fails:
            print("  " + f)
        return 1
    print("\nOK: no stale or missing required content" + ("; known gaps waived (see verification/known-gaps.json)"
                                                           if any(r.get("waived") for r in rows) else ""))
    return 0


def cmd_review(a, root):
    cfg = config(root)
    if not a.reviewer.strip():
        raise Fail("Name the reviewer who read the changed text or bindings")
    if a.what == "bindings":
        cards = cardlib.Cards(cfg, root, Web(cfg, root))
        file = bindings.review_path(root)
        book = load_json(file)
        book[a.id] = bindings.reviewed(cards, bindings.groups_of(cards), a.id, a.reviewer)
        file.write_text(canon(book))
        print(f"reviewed Web bindings for {a.id} at {cards.web.rev}")
        return 0
    if a.what == "card":
        print(cardlib.review_card(root, cfg, Web(cfg, root), a.id, a.reviewer))
        return 0
    base = Path(root) / "tutorial" / "lessons"
    _, en_blocks, _ = parse_lesson(base / f"{a.id}.en.md")
    sp = base / f"{a.id}.ste.md"
    text = sp.read_text()
    _, ste_blocks, order = parse_lesson(sp)
    led = cardlib.ledger(root)
    for sid in ([a.step] if a.step else order):
        if sid not in ste_blocks or sid not in en_blocks:
            raise Fail(f"{a.id}: no block '{sid}' in both languages")
        enh = prose_hash(en_blocks[sid]["prose"])
        pat = re.compile(r"(## " + re.escape(sid) + r"\n)(en-sha256: [0-9a-f]{64}\n)?")
        text = pat.sub(lambda m: m.group(1) + f"en-sha256: {enh}\n", text, count=1)
        led["lessons"][f"{a.id}/{sid}"] = {"en_sha256": enh, "ste_sha256": prose_hash(ste_blocks[sid]["prose"]), "reviewer": a.reviewer}
        print(f"reviewed {a.id}/{sid} against English {enh[:8]}")
    sp.write_text(text)
    (Path(root) / "tutorial" / "reviews.json").write_text(canon(led))
    return 0


def cmd_sidecar(a, root):
    png = Path(root) / "tutorial" / "captures" / a.png
    m = re.fullmatch(r"(T\d+)\.([\w-]+?)\.(new-\w+)\.png", png.name)
    if not m:
        raise Fail(f"{png.name}: name must be <lesson>.<step>.<row>.png, for example T07.settings.new-en.png")
    lid, step, slug = m.groups()
    cfg = config(root)
    web = Web(cfg, root)
    _, records, _ = compute(root, cfg, web)
    fm, _, _ = parse_lesson(Path(root) / "tutorial" / "lessons" / f"{lid}.en.md")
    row = slug.replace("new-", "new:")
    rec = records[(fm["walk"], row)]
    if not png.is_file() or not any(s["id"] == step for s in rec["steps"]):
        raise Fail(f"{png.name}: missing picture or unknown step {step}")
    png.with_suffix(".json").write_text(canon({"pngSha256": sha(png.read_bytes()), "lesson": lid, "walk": fm["walk"], "row": row, "step": step,
                                               "stepSha256": step_digest(rec, step), "webRev": web.rev}))
    print(f"wrote {png.with_suffix('.json').relative_to(root)}")
    return 0


def cmd_import_walk(a, root):
    """Name the steps of Web's walk record, by action: reverse-look each key up in the sheet once."""
    cfg = config(root)
    web = Web(cfg, root)
    rec_path = repo_dir(cfg, "web", root) / "docs" / "ui-review" / f"walk-tasks.{web.profile}.json"
    data = load_json(rec_path)
    task = next((t for t in data["tasks"] if t["id"] == a.walk), None)
    if not task:
        raise Fail(f"walk {a.walk} is not in {rec_path}")
    ids = a.ids.split(",")
    if len(ids) != len(task["steps"]):
        raise Fail(f"--ids needs {len(task['steps'])} names, got {len(ids)}")
    hints = {int(h.split("=")[0]): h.split("=")[1] for h in (a.hint or [])}
    feats = cardlib.features(cfg, root)
    en_text = web.lang("en")[0]
    steps, prev_screen, prev_confirm = [], None, False
    for st, sid in zip(task["steps"], ids):
        out = {"id": sid, "screen": st["screen"]}
        if "key" in st:
            order = ([] if not prev_confirm else ["confirm"]) + [t for t in feats.get(prev_screen, [])] + ["screens", "fkeys", "bar-end"]
            hits = []
            hint = hints.get(st["n"])
            for t in ([] if hint else order):
                for act, e in web.tables.get(t, {}).items():
                    if e.get("key") == st["key"]:
                        hits.append((t, act))
                if hits:
                    break
            if hint:
                t, _, act = hint.partition(".")
                if act not in web.tables.get(t, {}) or web.tables[t][act].get("key") != st["key"]:
                    raise Fail(f"hint {st['n']}={hint} does not bind key '{st['key']}' in the sheet")
                hits = [(t, act)]
            if len(hits) != 1:
                raise Fail(f"step {st['n']} key '{st['key']}' on {prev_screen}: {len(hits)} candidates {hits}; name one with a hint")
            out["table"], out["action"] = hits[0]
        if "typed" in st:
            raise Fail(f"step {st['n']} types text; this importer does not handle typing yet")
        reads = []
        for r in st["read"]:
            exp = r["expected"]
            tags = [t for t, v in en_text.items() if v == exp]
            item = {"where": r["where"]}
            if len(tags) >= 1:
                item["tags"] = [sorted(tags)[0]]
            else:
                pre = [t for t, v in en_text.items() if v and exp.startswith(v) and len(v) > 3]
                done = False
                for t in pre:
                    rest = exp[len(en_text[t]):]
                    t2 = [u for u, v in en_text.items() if v == rest]
                    if t2:
                        near = [u for u in t2 if u.split(".")[0] == t.split(".")[0]]
                        item["tags"] = [t, sorted(near or t2)[0]]
                        done = True
                        break
                if not done:
                    up = [t for t, v in en_text.items() if v.startswith(exp + ":")]
                    if len(up) >= 1:
                        item["tags"] = [sorted(up)[0]]
                        item["upto"] = ":"
                    else:
                        raise Fail(f"step {st['n']} read '{r['where']}': no tag for the words {exp!r}")
            reads.append(item)
        out["reads"] = reads
        if st.get("note"):
            out["note"] = st["note"]
        steps.append(out)
        prev_screen = st["screen"]
        prev_confirm = any(r["where"] == "confirm" for r in st["read"])
    walk = {"walk": a.walk, "task": task["task"],
            "source": {"repo": "mARScom-web", "rev": web.rev, "path": f"docs/ui-review/walk-tasks.{web.profile}.json", "task": a.walk},
            "steps": steps}
    p = Path(root) / "tutorial" / "walks" / f"{a.walk}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(canon(walk))
    print(f"wrote {p.relative_to(root)}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=str(ROOT), help="the Tutorials tree (default: this repo)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for n in ("check", "build", "cards"):
        p = sub.add_parser(n)
        p.add_argument("--no-pin-check", action="store_true", help="skip the git revision check (disposable copies only)")
        p.add_argument("--strict", action="store_true", help="ignore verification/known-gaps.json")
        p.add_argument("--report", help="also write the report to this path (and a .json beside it)")
        if n == "build":
            p.add_argument("--check", action="store_true", help="write nothing; fail if a generated file differs")
    p = sub.add_parser("generate-cards")
    p.add_argument("--apps", help="an Apps tree to write guide/ into (a worktree or a copy, not the pinned checkout)")
    p.add_argument("--web", help="a Web tree to write src/core/core-guide/ into")
    p.add_argument("--check", action="store_true", help="write nothing; exit 1 if a file would change")
    p = sub.add_parser("review")
    p.add_argument("what", choices=["card", "lesson", "bindings"])
    p.add_argument("id")
    p.add_argument("--step")
    p.add_argument("--reviewer", required=True)
    p = sub.add_parser("sidecar")
    p.add_argument("png")
    p = sub.add_parser("import-walk")
    p.add_argument("walk")
    p.add_argument("--ids", required=True, help="comma-separated step names, one per step")
    p.add_argument("--hint", action="append", help="N=table.action when a key is bound twice, for example 2=fkeys.layer-station")
    a = ap.parse_args(argv)
    root = Path(a.root)
    try:
        if a.cmd == "check":
            return cmd_check(a, root)
        if a.cmd == "build":
            cfg = config(root)
            probs = cmd_build(a, root, cfg)
            if probs:
                print("\n".join(probs))
                return 1
            return 0
        if a.cmd == "cards":
            cfg = config(root)
            web = Web(cfg, root)
            _, _, lrows = compute(root, cfg, web)
            rows, unused = cmd_cards(a, root, cfg, web, lrows)
            print(report(rows, lrows, [], unused, a.strict))
            return 1 if any(r["status"] != "current" and not r.get("waived") for r in rows) else 0
        return {"generate-cards": cmd_generate_cards, "review": cmd_review, "sidecar": cmd_sidecar, "import-walk": cmd_import_walk}[a.cmd](a, root)
    except Fail as e:
        if a.cmd == "check" and a.report:
            path = Path(a.report)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f"FAIL: {e}\n")
            path.with_suffix(".json").write_text(canon({"error": str(e), "exit": e.code}))
        print(f"FAIL: {e}", file=sys.stderr)
        return e.code


if __name__ == "__main__":
    sys.exit(main())
