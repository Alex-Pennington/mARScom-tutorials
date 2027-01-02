"""Review the Web inputs of each card independently from prose and generated copies."""
import re
from pathlib import Path

from tutlib import Fail, canon, expand, load_json, sha


def review_path(root):
    return Path(root) / "tutorial" / "binding-reviews.json"


def dependencies(web, groups, screens, cid, lang, source):
    """Follow guide-page.mjs, including MAIN, FKEYS and aliases such as BOOK."""
    ids = set(screens) | {cid}
    refs = {(g["table"], action) for g in groups if ids.intersection(g["pages"]) for action in g["actions"]}
    refs.update(re.findall(r"\{key:([\w-]+)\.([\w-]+)\}", source.decode()))
    for owner, table in (("FKEYS", "fkeys"), ("MAIN", "screens")):
        if owner in ids:
            refs.update((table, action) for action in web.tables[table])
    words, keys, _ = web.lang(lang)
    state = {"SCREENS": sha(canon(screens))}
    for table, action in sorted(refs):
        entry = web.tables.get(table, {}).get(action)
        if not entry or not (entry.get("key") or entry.get("fkey")):
            raise Fail(f"src/guide-features.json: unknown binding {table}.{action} in "
                       f"{web.table_file.get(table, 'sheets/new/*.json')}")
        # The base keys and language overrides can change independently.
        value = dict(entry, **keys.get((table, action), {}))
        if table == "screens":
            tag = f"screen-{action}"
            value.update(label=web.words(lang, tag), help=words.get(tag + ".help"))
        state[f"{table}.{action}"] = sha(canon(value))
    for screen in ids:
        tag = "screen-" + ("guide" if screen == "GUIDE" else screen)
        if tag in words:
            state[f"text.{tag}"] = sha(canon([words[tag], words.get(tag + ".help")]))
    return state


def reviewed(cards, groups, cid, name):
    if not name.strip() or cid not in cards.info:
        raise Fail(f"review bindings: supply an existing card and a reviewer ({cid})")
    screens = cards.info[cid]["screens"] or [cid]
    result = {"webRev": cards.web.rev, "reviewer": name, "screens": screens}
    for lang in ("en", "ste"):
        result[lang] = dependencies(cards.web, groups, screens, cid, lang, cards.src[lang].get(cid, b""))
    return result


def groups_of(cards):
    return load_json(expand(cards.cfg, cards.cfg["features"], cards.root))


def check(cards, rows, approved, parse_card):
    """Keep prose and copy faults in the report when a binding also changed."""
    web = cards.web
    groups = groups_of(cards)
    if not approved:
        raise Fail("tutorial/binding-reviews.json: no reviewed card inventory", 2)
    known = {s for entry in approved.values() for s in entry["screens"]}
    registry = web.dir / "src/screens.ts"
    if not registry.is_file():
        raise Fail("Web src/screens.ts is missing. Restore the pinned Web checkout.", 2)
    screens = {s.upper() for s in re.findall(r"""\{\s*id:\s*['"]([\w-]+)['"],\s*layer:""", registry.read_text())}
    screens.discard("DEV-CONFIRM")
    if not screens:
        raise Fail("Web src/screens.ts has no recognizable screens. Review the screen inventory parser.", 2)
    for missing in sorted((screens | {s for g in groups for s in g["pages"]}) - known):
        for lang in ("en", "ste"):
            rows.append({"card": missing, "screens": [missing], "lang": lang, "status": "missing",
                         "fallback": True, "dep": "src/screens.ts or src/guide-features.json names an unmapped screen",
                         "owner": "Tutorials", "fix": f"Add {missing} to the correct tutorial/cards/{lang} SCREENS "
                         "line and review the bindings in tutorial/binding-reviews.json"})
    for row in rows:
        cid, lang = row["card"], row["lang"]
        old = approved.get(cid, {})
        row["bindingsReviewedAt"] = old.get("webRev")
        if cid not in cards.src[lang]:
            if old:
                row["screens"] = old["screens"]
            continue
        data = cards.src[lang][cid]
        screens = parse_card(data)["screens"] or [cid]
        problems = []
        if not re.search(rb"(?m)^PAGE " + re.escape(cid.encode()) + rb"$", data):
            problems.append(f"PAGE must be {cid}")
        if not old.get("reviewer") or old.get("webRev") != web.rev:
            problems.append(f"Web revision {old.get('webRev', 'unreviewed')} → {web.rev}")
        try:
            now = dependencies(web, groups, screens, cid, lang, data)
            before = old.get(lang, {})
            for key in sorted(set(before) | set(now)):
                if before.get(key) == now.get(key):
                    continue
                table, _, action = key.partition(".")
                if table == "text":
                    path = web.tag_file(lang, action) or f"lang/{lang}/new/*.json"
                elif key == "SCREENS":
                    path = f"tutorial/cards/{lang}/{cid}.page"
                else:
                    path = web.table_file.get(table, "sheets/new/*.json")
                    override = web.lang(lang)[2].get(("key", table, action))
                    if override:
                        path += f", {override}"
                    if table == "screens":
                        path += f", {web.tag_file(lang, 'screen-' + action)}"
                problems.append(f"{key} ({path}, src/guide-features.json)")
        except Fail as error:
            problems.append(str(error))
        if problems:
            if row["status"] == "current":
                row["status"] = "stale"
            row["owner"] = ", ".join(sorted({o for o in row["owner"].split(", ") if o} | {"Web", "Tutorials"}))
            row["dep"] = "; ".join(filter(None, [row["dep"], *problems]))
            row["fix"] = ". ".join(filter(None, [row["fix"].rstrip("."),
                f"Check tutorial/cards/{lang}/{cid}.page against the named Web files. Correct the input or, "
                f"after review, run `python3 -I tools/tutorials.py review bindings {cid} --reviewer NAME`."]))
