#!/usr/bin/env python3
"""Runtime simulation of guide cards (mARScom-tutorials#2, requirement 2).

Run by verification/runtime_sim.sh after it has built, under .t/rt/, two disposable cores and the Web client:

  pin  the Apps core at the pin in tutorial/sources.json, cards written by `generate-cards`
  ste  the STE-aware phoenix_nest_mars core (codex/tutorials-core-ste-sync3), a read-only copy, cards written by
       `generate-cards` over its own guide/ (a second, labelled configuration)

For each it starts the core as a zero-airtime loopback pair (nothing reaches a radio), asks it the guide calls on the line
API, then opens the built Web client on the core's web port in headless Chromium and presses ? on the screen. Cases:

  a  an embedded page          b  a locally overridden page          c  a fallback page (English where the language has none)

It writes verification/evidence/runtime-sim.md and exits 0 only when every expectation holds.
"""
import json
import os
import re
import socket
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RT = ROOT / ".t" / "rt"
SRC = ROOT / ".t" / "src"
CARDS = ROOT / "tutorial" / "cards"
API, WEB = 4110, 4101  # Web's built CSP names ws://127.0.0.1:4101, so the web port is fixed
SECRET_SHAPES = re.compile(r"/home/|/Users/|/tmp/|\bAAM\d|SIMA1|SIMB1")

OVERRIDE = """PAGE MSG-INBOX
TITLE In Box, written on this box
KIND screen
SCREENS MSG-INBOX
HELP Enter open  ? guide
BEGIN_TEXT
This page was written on this box. It answers ? on the In Box ahead of the
built-in page, until it is reset.
END
"""


def line(port, req):
    s = socket.create_connection(("127.0.0.1", port), timeout=20)
    s.sendall((json.dumps(req) + "\n").encode())
    buf = b""
    while not buf.endswith(b"\n"):
        d = s.recv(65536)
        if not d:
            break
        buf += d
    s.close()
    return json.loads(buf)


def port_free(p):
    with socket.socket() as s:
        return s.connect_ex(("127.0.0.1", p)) != 0


class Core:
    def __init__(self, binary, name):
        self.dir = RT / f"run-{name}"
        self.binary = binary
        self.proc = None

    def __enter__(self):
        for p in (API, API + 1, WEB, WEB + 1):
            if not port_free(p):
                sys.exit(f"runtime_sim: port {p} is in use; stop whatever holds it and run again")
        subprocess.run(["rm", "-rf", str(self.dir)], check=True)
        (self.dir / "db").mkdir(parents=True)
        (self.dir / "gale").mkdir()
        log = open(self.dir / "core.log", "w")
        self.proc = subprocess.Popen(
            [str(self.binary), "--loopback-pair", "SIMA1,SIMB1", "--loopback-bps", "0", "--db-dir", str(self.dir / "db"),
             "--gale-dir", str(self.dir / "gale"), "--api-port", str(API), "--web-port", str(WEB),
             "--web-root", str(RT / "web-copy" / "dist")], stdout=log, stderr=log, stdin=subprocess.DEVNULL)
        for _ in range(100):
            if not port_free(API) and not port_free(WEB):
                return self
            time.sleep(0.1)
        sys.exit("runtime_sim: the core did not start; see its log under .t/rt")

    def __exit__(self, *a):
        self.proc.terminate()
        try:
            self.proc.wait(10)
        except subprocess.TimeoutExpired:
            self.proc.kill()


def browse(screen):
    env = dict(os.environ, PLAYWRIGHT_BROWSERS_PATH=str(ROOT / ".t" / "browsers"), TMPDIR=str(ROOT / ".t" / "tmp"))
    r = subprocess.run(["node", str(ROOT / "verification/runtime_sim/browse.mjs"), str(RT / "web-copy"),
                        f"http://127.0.0.1:{WEB}", screen], capture_output=True, text=True, env=env, timeout=120)
    try:
        return json.loads(r.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        return {"error": f"browse.mjs failed: {r.stderr.strip()[:300]}"}


def card(lang, cid):
    """The card source: TITLE and the BEGIN_TEXT body, whitespace-normalised."""
    t = (CARDS / lang / f"{cid}.page").read_text()
    title = re.search(r"^TITLE (.*)$", t, re.M).group(1)
    body = re.search(r"^BEGIN_TEXT\n(.*?)^END", t, re.M | re.S).group(1)
    return {"title": title, "text": " ".join(body.split())}


def norm(s):
    return " ".join(s.split())


def grep_cite(repo_dir, rel, pattern):
    for n, ln in enumerate((repo_dir / rel).read_text(errors="replace").splitlines(), 1):
        if re.search(pattern, ln):
            return f"{rel}:{n}"
    return f"{rel}: NOT FOUND ({pattern})"


class Run:
    def __init__(self):
        self.cases = []
        self.fail = []

    def check(self, case, what, ok):
        case["checks"].append((what, bool(ok)))
        if not ok:
            self.fail.append(f"{case['id']}: {what}")

    def case(self, cid, title, config):
        c = {"id": cid, "title": title, "config": config, "calls": [], "web": None, "checks": [], "note": ""}
        self.cases.append(c)
        return c


def ask(c, req):
    r = line(API, req)
    c["calls"].append((req, r))
    return r


def page_of(r):
    return r.get("page") or {}


def lang(r):
    """(language, fallback, stale): the STE core writes them inside `page`."""
    p = page_of(r)
    return p.get("language"), p.get("fallback"), p.get("stale")


def web_matches_reply(run, c, reply, web, screen):
    c["web"] = web
    run.check(c, f"Web opened {screen} and drew the Guide screen for page {page_of(reply).get('id')}",
              "error" not in web and web.get("dataPage") == page_of(reply).get("id") and web.get("screenId") == screen)
    run.check(c, "the Web client sent guide_help for this screen and no language field",
              web.get("guideHelpSent") is not None and web["guideHelpSent"].get("screen") == screen
              and not ({"language", "lang"} & set(web["guideHelpSent"])))
    run.check(c, "what Web draws is exactly the reply's `lines` joined by newlines",
              "error" not in web and web.get("text") == "\n".join(page_of(reply).get("lines", [])))


def simulate(cfg, run):
    """Cases a, b and c against the core now running on the fixed ports."""
    label = "pin" if cfg == "pin" else "ste"
    line(API, {"cmd": "settings_reset", "key": "screen-profile"})
    line(API, {"cmd": "guide_page_reset", "id": "MSG-INBOX"})

    # a: embedded
    c = run.case(f"{label}-a", "an embedded page: ? on the In Box", cfg)
    r = ask(c, {"cmd": "guide_help", "screen": "MSG-INBOX"})
    p, en = page_of(r), card("en", "MSG-INBOX")
    run.check(c, "found, origin 'built in'", r.get("found") is True and p.get("origin") == "built in")
    run.check(c, "title and text are the card tutorial/cards/en/MSG-INBOX.page, as generate-cards wrote it into the build",
              p.get("title") == en["title"] and norm(p.get("text", "")) == en["text"])
    web_matches_reply(run, c, r, browse("MSG-INBOX"), "MSG-INBOX")

    # b: locally overridden
    c = run.case(f"{label}-b", "a locally overridden page: guide_page_put, then ? on the In Box", cfg)
    r0 = ask(c, {"cmd": "guide_page_put", "text": OVERRIDE})
    run.check(c, "guide_page_put accepted the page ('added' or 'replaced')", r0.get("ok") is True and r0.get("result") in ("added", "replaced"))
    r = ask(c, {"cmd": "guide_help", "screen": "MSG-INBOX"})
    p = page_of(r)
    run.check(c, "found, origin 'edited here', the written title and text",
              r.get("found") is True and p.get("origin") == "edited here" and p.get("title") == "In Box, written on this box"
              and "written on this box" in p.get("text", ""))
    web_matches_reply(run, c, r, browse("MSG-INBOX"), "MSG-INBOX")
    r1 = ask(c, {"cmd": "guide_page_reset", "id": "MSG-INBOX"})
    r2 = ask(c, {"cmd": "guide_help", "screen": "MSG-INBOX"})
    run.check(c, "guide_page_reset removes the local page and the built-in page answers again",
              r1.get("reset") is True and page_of(r2).get("origin") == "built in" and page_of(r2).get("title") == en["title"])

    # c: fallback
    if cfg == "pin":
        c = run.case("pin-c", "a fallback page: NOT SHOWN AT THE PIN (the core has no language selection); English only", cfg)
        line(API, {"cmd": "settings_set", "key": "screen-profile", "value": "new:ste"})
        r = ask(c, {"cmd": "guide_help", "screen": "MSG-INBOX", "language": "ste"})
        c["calls"].append(({"cmd": "settings_set", "key": "screen-profile", "value": "new:ste"}, "ok; then the Web client's own guide_help {screen} follows"))
        p = page_of(r)
        run.check(c, "the reply names no language, fallback or stale field (the pin does not know them)",
                  not ({"language", "fallback", "stale"} & set(r)) and not ({"language", "fallback", "stale"} & set(p)))
        run.check(c, "the page is the English card although STE was asked for twice (request field and screen-profile new:ste)",
                  p.get("title") == en["title"] and norm(p.get("text", "")) == en["text"])
        reply = line(API, {"cmd": "guide_help", "screen": "MSG-INBOX"})  # what the Web client's call returns under new:ste
        web_matches_reply(run, c, reply, browse("MSG-INBOX"), "MSG-INBOX")
        line(API, {"cmd": "settings_reset", "key": "screen-profile"})
        return

    line(API, {"cmd": "settings_set", "key": "screen-profile", "value": "new:ste"})
    # c0 positive control: a screen whose STE card matches its English, so the language works at all
    c = run.case("ste-c0", "control: ? on the Tuner with screen-profile new:ste; the STE card matches its English, so STE is served", cfg)
    r = line(API, {"cmd": "guide_help", "screen": "TUNER"})
    c["calls"].append(({"cmd": "guide_help", "screen": "TUNER"}, r))
    p, ste, en_t = page_of(r), card("ste", "TUNER"), card("en", "TUNER")
    run.check(c, "language 'ste', fallback false, stale false", lang(r) == ("ste", False, False))
    run.check(c, "the text is the STE card tutorial/cards/ste/TUNER.page and not the English", norm(p.get("text", "")) == ste["text"] != en_t["text"])
    web_matches_reply(run, c, r, browse("TUNER"), "TUNER")
    # c1 the language has no page for the screen
    c = run.case("ste-c1", "fallback, no STE page: ? on the Out Box with screen-profile new:ste (the STE card is absent from this disposable copy)", cfg)
    r = line(API, {"cmd": "guide_help", "screen": "MSG-OUTBOX"})
    c["calls"].append(({"cmd": "guide_help", "screen": "MSG-OUTBOX"}, r))
    p, en_o = page_of(r), card("en", "MSG-OUTBOX")
    run.check(c, "language 'en', fallback true, stale false", lang(r) == ("en", True, False))
    run.check(c, "the page is the English card", p.get("title") == en_o["title"] and norm(p.get("text", "")) == en_o["text"])
    web_matches_reply(run, c, r, browse("MSG-OUTBOX"), "MSG-OUTBOX")
    # c2 the STE page exists but was written against other English
    c = run.case("ste-c2", "fallback, stale STE page: ? on the In Box with screen-profile new:ste (the STE card's EN_SHA256 is not the English's)", cfg)
    r = line(API, {"cmd": "guide_help", "screen": "MSG-INBOX"})
    c["calls"].append(({"cmd": "guide_help", "screen": "MSG-INBOX"}, r))
    p = page_of(r)
    run.check(c, "language 'en', fallback true, stale true", lang(r) == ("en", True, True))
    run.check(c, "the page is the English card", p.get("title") == en["title"] and norm(p.get("text", "")) == en["text"])
    web_matches_reply(run, c, r, browse("MSG-INBOX"), "MSG-INBOX")
    # c3 override under STE: English shown, as the override has no STE pair
    c = run.case("ste-c3", "fallback under a local override: the In Box page written on this box, with screen-profile new:ste", cfg)
    line(API, {"cmd": "guide_page_put", "text": OVERRIDE})
    r = line(API, {"cmd": "guide_help", "screen": "MSG-INBOX"})
    c["calls"].append(({"cmd": "guide_help", "screen": "MSG-INBOX"}, r))
    p = page_of(r)
    run.check(c, "origin 'edited here', language 'en', fallback true", p.get("origin") == "edited here" and lang(r)[:2] == ("en", True))
    web_matches_reply(run, c, r, browse("MSG-INBOX"), "MSG-INBOX")
    line(API, {"cmd": "guide_page_reset", "id": "MSG-INBOX"})
    line(API, {"cmd": "settings_reset", "key": "screen-profile"})


def citations():
    apps, phx, web = SRC / "mARScom-apps", SRC / "phoenix", SRC / "mARScom-web"
    a, s = "appliance/src/guide.cpp", "src/appliance-core/src/guide.cpp"
    nolang = sum(len(re.findall(r"(?i)lang", (apps / f).read_text())) for f in ("appliance/src/guide.cpp", "appliance/src/guide.h", "appliance/src/api_guide.cpp"))
    return [
        ("Apps pin, override lookup: a page written on the box wins over the built-in page", f"mARScom-apps {grep_cite(apps, a, r'for \(bool local : \{true, false\}\)')}"),
        ("Apps pin, `guide_page_put` writes DB_DIR/CALL.guide/<ID>.page", f"mARScom-apps {grep_cite(apps, a, r'bool Library::put')} and {grep_cite(apps, 'appliance/src/api_guide.cpp', r'return db \+ \".guide\"')}"),
        ("Apps pin, a page is marked edited when it differs from the built-in text", f"mARScom-apps {grep_cite(apps, a, r'e.changed = !e.builtin')}"),
        ("Apps pin, built-in pages are the top-level guide/*.page only (no language folder)", f"mARScom-apps {grep_cite(apps, 'appliance/CMakeLists.txt', r'GLOB PNA_PAGE_FILES')} and {grep_cite(apps, 'assemble.py', r'glob..\*\.page')}"),
        ("Apps pin, no language selection: matches of 'lang' in guide.cpp, guide.h and api_guide.cpp", f"mARScom-apps appliance/src/guide.cpp, guide.h, api_guide.cpp: {nolang} matches"),
        ("STE core, the request's language or the screen-profile row selects STE", f"phoenix_nest_mars@38081e6 {grep_cite(phx, s, r'const bool ste =')}"),
        ("STE core, English is shown (fallback) unless the STE page's EN_SHA256 equals the English page's SHA-256", f"phoenix_nest_mars@38081e6 {grep_cite(phx, s, r'bool Library::select_ste')} and {grep_cite(phx, s, r'EN_SHA256')}"),
        ("STE core, the reply's `language`, `fallback` and `stale` fields", f"phoenix_nest_mars@38081e6 {grep_cite(phx, s, r'w.field.\"language\"')}"),
        ("STE core, guide/ste/*.page is embedded", f"phoenix_nest_mars@38081e6 {grep_cite(phx, 'src/appliance-core/CMakeLists.txt', r'GLOB PNA_PAGE_FILES')}"),
        ("Web pin, `?` sends `guide_help {screen, type?}` and no language", f"mARScom-web {grep_cite(web, 'src/core/api.ts', r'guide_help: ')}"),
        ("Web pin, Guide draws the reply's `lines`", f"mARScom-web {grep_cite(web, 'src/screens/guide/Guide.tsx', r'const lines = Array.isArray\(o.lines\)')}"),
    ]


def fence(s):
    return "```\n" + s.rstrip("\n") + "\n```\n"


def compact(r):
    if not isinstance(r, dict):
        return str(r)
    out = {k: v for k, v in r.items() if k != "page"}
    if "page" in r:
        p = r["page"]
        out["page"] = {k: p[k] for k in ("id", "title", "kind", "origin", "screens", "help", "see") if k in p}
        out["page"]["lines"] = f"<{len(p.get('lines', []))} lines, shown in full under 'Web draws'>"
    return json.dumps(out, indent=1)


def render(run, versions):
    cites = citations()
    missing = [c for _, c in cites if "NOT FOUND" in c]
    if missing:
        sys.exit(f"runtime_sim: a cited source line was not found (the source moved): {missing}")
    o = ["# Runtime simulation of guide cards (mARScom-tutorials#2, requirement 2)", "",
         "Written by `verification/runtime_sim.sh`. Do not edit by hand: the script rebuilds the cores and the Web client from",
         "the pinned sources in a disposable folder, runs the cases and rewrites this file.", "",
         "## What ran", "",
         "| Part | Revision | How |", "|---|---|---|"]
    o += [f"| {k} | {v[0]} | {v[1]} |" for k, v in versions.items()]
    o += ["", "Both cores run as a zero-airtime loopback pair (no link, no radio, no station). The Web client is the production build",
          "(`npm run build`) served by the core's own web port and driven by headless Chromium. Each case asks the core on its line API",
          "and then presses `?` on the screen in the Web client. A check passes only when the Web client's drawn text equals the reply's",
          "`lines` joined by newlines, which is how the Web pin's own real-core spec compares them.", "",
          "## Configurations", "",
          "- **pin**: the Apps core at the pin, cards from `generate-cards`. Cases a and b are shown. Case c cannot be shown at this pin: "
          "the core has no language selection (citations below). The case shows what the pin does when STE is asked for.",
          "- **ste (second configuration)**: the STE-aware core from phoenix_nest_mars `codex/tutorials-core-ste-sync3`, a read-only copy "
          "built unmodified, with the same cards written over its `guide/` by `generate-cards`. In this copy the Out Box's STE card is "
          "deleted so that one screen has no STE page. This is not the Apps pin. It shows how the cards behave in a core that selects a language.", "",
          "## Source lines", ""]
    o += [f"- {t}: `{c}`" for t, c in cites]
    o += ["", "## Limits of this run", "",
          "- The override is written with `guide_page_put` on the line API. Web's own editor for the same call (Station layer, `E`) is "
          f"`mARScom-web {grep_cite(SRC / 'mARScom-web', 'src/screens/guide/acts.ts', r'api.guide_page_put')}`; it is not driven here.",
          "- Web's `?` sends no language. Under STE the core chooses from its `screen-profile` row, which the script sets with `settings_set` "
          "on the disposable core before the page loads. The pin's Web does not send the request field `language` that the STE core also reads.",
          "- The Web README asks for Node 24 and npm 11. This run used the Node and npm named in the table at the top and the build "
          "and the check of offline files passed.",
          "- `tutorial/sources.json` holds no Network pin. The build used the Network revision in the table, the suite pin; Apps' README names "
          "its ancestor `666586f`. The guide pages do not depend on Network.", "",
          "## Results", "", "| Case | Configuration | Result |", "|---|---|---|"]
    for c in run.cases:
        ok = all(x[1] for x in c["checks"])
        o.append(f"| {c['id']}: {c['title']} | {c['config']} | {'pass' if ok else 'FAIL'} |")
    for c in run.cases:
        o += ["", f"## {c['id']}: {c['title']}", "", f"Configuration: {c['config']}.", ""]
        for req, rep in c["calls"]:
            o += ["Request:", "", fence(json.dumps(req)), "Reply:", "", fence(compact(rep))]
        w = c["web"]
        if w is not None:
            o += [f"Web draws, `?` on {w.get('screenId', w.get('screen'))} (Guide page `{w.get('dataPage')}`)"
                  + (f", error: {w['error']}" if "error" in w else "") + ":", "", fence(w.get("text", ""))]
        o += ["Checks:", ""] + [f"- {'pass' if ok else 'FAIL'}: {what}" for what, ok in c["checks"]] + [""]
    text = "\n".join(o) + "\n"
    bad = SECRET_SHAPES.findall(text)
    if bad:
        sys.exit(f"runtime_sim: the evidence would hold host-specific text {sorted(set(bad))}; nothing written")
    (ROOT / "verification/evidence/runtime-sim.md").write_text(text)


def main():
    cfgs = {"pin": RT / "apps-build/appliance-core", "ste": RT / "ste-build/appliance-core"}
    for b in cfgs.values():
        if not b.is_file():
            sys.exit(f"runtime_sim: {b.relative_to(ROOT)} is missing; run verification/runtime_sim.sh")
    versions = json.loads((RT / "versions.json").read_text())
    run = Run()
    for name, binary in cfgs.items():
        with Core(binary, name):
            simulate(name, run)
    render(run, versions)
    for c in run.cases:
        print(("PASS " if all(x[1] for x in c["checks"]) else "FAIL ") + c["id"] + "  " + c["title"])
    if run.fail:
        print("\nFailed expectations:\n  " + "\n  ".join(run.fail), file=sys.stderr)
        return 1
    print("\nruntime_sim: all cases rendered as expected; evidence in verification/evidence/runtime-sim.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
