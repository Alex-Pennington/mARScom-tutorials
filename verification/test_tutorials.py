"""Tests for tools/tutorials.py on a small synthetic tree. Offline. Run: python3 -I -m unittest discover -s verification -p 'test_*.py'"""
import contextlib
import io
import json
import os
import shutil
import struct
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
import tutorials  # noqa: E402
from tutlib import sha  # noqa: E402


def w(p, text):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text if isinstance(text, str) else json.dumps(text, indent=1))


def png():
    def chunk(t, d):
        c = struct.pack(">I", len(d)) + t + d
        return c + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    raw = b"\x00\x00\x00\x00"
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 6, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b"")


PAGE = "PAGE {id}\nTITLE {id}\nKIND screen\nSCREENS {scr}\nBEGIN_TEXT\n{text}\nEND\n"


class Tree(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(dir=os.environ.get("TMPDIR") or None))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        t = self.tmp
        web, apps = t / "web", t / "apps"
        root = t / "tut"
        for lang in ("en", "ste"):
            w(web / f"lang/{lang}/new/frame.json", {"text": {
                "strip.emcon-off": "EMCON off", "strip.emcon-on": "radio silence ON", "layer.station": "Station setup",
                "screen-MAIN": "Start (MAIN)", "screen-SETTINGS": "Settings (SETTINGS)",
                "settings-emcon.before": "Radio silence: ", "settings-emcon.off": "OFF", "settings-emcon.on": "ON"}})
        w(web / "sheets/new/frame.json", {"keys": {
            "fkeys": {"layer-station": {"key": "F8", "label": "Station setup"}},
            "screens": {"SETTINGS": {"key": "x"}},
            "confirm": {"yes": {"key": "y", "label": "Yes"}}}})
        w(web / "sheets/new/radio.json", {"keys": {"radio-SETTINGS": {"emcon-on": {"key": "e", "label": "Radio silence ON"}}}})
        w(web / "operator/tests/guide_features.txt", "MAIN main\nSETTINGS radio-SETTINGS emcon-on\n")
        for cid, scr in (("MAIN", "MAIN"), ("SETTINGS", "SETTINGS"), ("OTHER", "MAIN")):
            w(root / f"tutorial/cards/en/{cid}.page", PAGE.format(id=cid, scr=scr, text=f"Text of {cid}."))
            w(apps / f"guide/{cid}.page", PAGE.format(id=cid, scr=scr, text=f"Text of {cid}."))
            w(web / f"src/core/core-guide/{cid}.page", PAGE.format(id=cid, scr=scr, text=f"Text of {cid}."))
        for lang in ("en", "ste"):
            pass
        self.env = {"TUT_WEB": str(web), "TUT_APPS": str(apps), "TUT_CONTRACTS": str(t / "contracts")}
        (t / "contracts").mkdir()
        os.environ.update(self.env)
        self.addCleanup(lambda: [os.environ.pop(k, None) for k in self.env])
        self.root = root
        w(root / "tutorial/sources.json", {
            "repos": {k: {"repo": "x", "rev": "0" * 40} for k in ("web", "apps", "contracts")},
            "rows": ["new:en", "new:ste"],
            "card_sources": {"en": "tutorial/cards/en", "ste": "tutorial/cards/ste"},
            "cards": {"en": "{apps}/guide", "ste": "{apps}/guide/ste", "mirror": "{web}/src/core/core-guide"},
            "features": "{web}/operator/tests/guide_features.txt"})
        w(root / "tutorial/walks/e.json", {"walk": "e", "task": "radio silence", "steps": [
            {"id": "start", "screen": "MAIN", "reads": [{"where": "st", "tags": ["strip.emcon-off"]}]},
            {"id": "station-setup", "screen": "MAIN", "table": "fkeys", "action": "layer-station",
             "reads": [{"where": "layer", "tags": ["layer.station"]}]},
            {"id": "settings", "screen": "SETTINGS", "table": "screens", "action": "SETTINGS",
             "reads": [{"where": "row", "tags": ["settings-emcon.before", "settings-emcon.off"]}]},
            {"id": "emcon-on", "screen": "SETTINGS", "table": "radio-SETTINGS", "action": "emcon-on"},
            {"id": "confirm", "screen": "SETTINGS", "table": "confirm", "action": "yes",
             "reads": [{"where": "st", "tags": ["strip.emcon-on"]}]}]})
        self.en = ("---\nid: T07\ntitle: Radio silence\ntask: Turn it on.\nwalk: e\n---\n\n"
                   "## start\nThe strip shows **{{read:st}}**.\n\n## station-setup\nPress {{key}} for {{label}}.\n\n"
                   "## settings\nPress {{key}} for {{screen}}. It reads **{{read:row}}**\n\n"
                   "## emcon-on\nPress {{key}}.\n\n## confirm\nPress {{key}}. The strip shows **{{read:st}}**.\n")
        self.ste = self.en.replace("title: Radio silence", "title: Radio silence STE")
        w(root / "tutorial/lessons/T07.en.md", self.en)
        w(root / "tutorial/lessons/T07.ste.md", self.ste)
        self.web, self.apps = web, apps

    def run_cmd(self, *args, root=None):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = tutorials.main(["--root", str(root or self.root), *args])
        return rc, out.getvalue() + err.getvalue()

    def build(self):
        rc, out = self.run_cmd("build", "--no-pin-check")
        self.assertEqual(rc, 0, out)

    def review_all(self):
        self.assertEqual(self.run_cmd("review", "lesson", "T07", "--reviewer", "t")[0], 0)
        self.build()

    def set_ste_cards(self, ids=("MAIN", "SETTINGS", "OTHER")):
        for cid in ids:
            en = (self.root / f"tutorial/cards/en/{cid}.page").read_bytes()
            w(self.root / f"tutorial/cards/ste/{cid}.page", f"; EN_SHA256 {sha(en)}\n" + en.decode().replace("Text of", "STE text of"))
            self.assertEqual(self.run_cmd("review", "card", cid, "--reviewer", "t")[0], 0)

    def check(self, *extra):
        return self.run_cmd("check", "--no-pin-check", *extra)


class TestPressAndTyped(Tree):
    """A key no sheet binds is a literal `press` that names its pinned source. Typed text is described, never recorded."""

    def add_lesson(self, steps, en):
        w(self.root / "tutorial/walks/p.json", {"walk": "p", "task": "fill a form", "steps": steps})
        w(self.root / "tutorial/lessons/T98.en.md", "---\nid: T98\ntitle: Form\ntask: Fill a form.\nwalk: p\n---\n\n" + en)

    def test_press_and_typed_render_and_flag_the_record(self):
        self.add_lesson([
            {"id": "type-it", "screen": "MAIN", "typed": "the subject line"},
            {"id": "next-field", "screen": "MAIN", "press": "Tab", "source": "walk-tasks.new.json task b step 4"},
            {"id": "send", "screen": "MAIN", "table": "confirm", "action": "yes"}],
            "## type-it\nType {{typed}}.\n\n## next-field\nPress {{key}} to go on.\n\n## send\nPress {{key}}.\n")
        self.build()
        rec = json.loads((self.root / "tutorial/records/p.new-en.json").read_text())
        self.assertEqual(rec["steps"][0]["typed"], "the subject line")
        self.assertNotIn("key", rec["steps"][0])
        self.assertEqual(rec["steps"][1]["key"], "Tab")
        self.assertTrue(rec["steps"][1]["unsheeted"])
        self.assertEqual(rec["steps"][1]["pressSource"], "walk-tasks.new.json task b step 4")
        self.assertNotIn("unsheeted", rec["steps"][2])
        md = (self.root / "tutorial/build/new-en/T98.md").read_text()
        self.assertIn("Type the subject line.", md)
        self.assertIn("Press Tab to go on.", md)

    def test_press_without_a_source_fails(self):
        self.add_lesson([{"id": "next-field", "screen": "MAIN", "press": "Tab"}], "## next-field\nPress {{key}}.\n")
        rc, out = self.run_cmd("build", "--no-pin-check")
        self.assertNotEqual(rc, 0)
        self.assertIn("name the pinned source", out)
        self.assertIn("next-field", out)

    def test_press_with_a_table_action_fails(self):
        self.add_lesson([{"id": "x", "screen": "MAIN", "press": "Tab", "source": "s", "table": "confirm", "action": "yes"}],
                        "## x\nPress {{key}}.\n")
        rc, out = self.run_cmd("build", "--no-pin-check")
        self.assertNotEqual(rc, 0)
        self.assertIn("both a table action and a literal press", out)

    def test_typed_placeholder_needs_a_typed_step(self):
        self.add_lesson([{"id": "x", "screen": "MAIN"}], "## x\nType {{typed}}.\n")
        rc, out = self.run_cmd("build", "--no-pin-check")
        self.assertNotEqual(rc, 0)
        self.assertIn("types nothing there", out)

    def test_prose_still_may_not_type_a_key(self):
        self.add_lesson([{"id": "next-field", "screen": "MAIN", "press": "Tab", "source": "s"}], "## next-field\nPress Tab.\n")
        rc, out = self.run_cmd("build", "--no-pin-check")
        self.assertNotEqual(rc, 0)
        self.assertIn("types a key after 'press'", out)

    def test_slot_is_filled_from_the_walk_and_an_open_slot_fails(self):
        for lang in ("en", "ste"):
            f = self.web / f"lang/{lang}/new/frame.json"
            d = json.loads(f.read_text())
            d["text"]["ask.type"] = "Type {word}, then go."
            f.write_text(json.dumps(d))
        self.add_lesson([{"id": "ask", "screen": "MAIN", "reads": [{"where": "q", "tags": ["ask.type"], "slots": {"word": "LOAD"}}]}],
                        "## ask\nThe box says **{{read:q}}**\n")
        self.build()
        self.assertIn("Type LOAD, then go.", (self.root / "tutorial/build/new-en/T98.md").read_text())
        rec = json.loads((self.root / "tutorial/records/p.new-en.json").read_text())
        self.assertEqual(rec["steps"][0]["reads"][0]["slots"], {"word": "LOAD"})
        self.add_lesson([{"id": "ask", "screen": "MAIN", "reads": [{"where": "q", "tags": ["ask.type"]}]}],
                        "## ask\nThe box says **{{read:q}}**\n")
        rc, out = self.run_cmd("build", "--no-pin-check")
        self.assertNotEqual(rc, 0)
        self.assertIn("keep the slot {word}", out)


class TestWalk(Tree):
    def test_key_comes_from_sheet_and_follows_a_change(self):
        self.build()
        rec = json.loads((self.root / "tutorial/records/e.new-en.json").read_text())
        self.assertEqual([s.get("key") for s in rec["steps"]], [None, "F8", "x", "e", "y"])
        self.assertIn("Press e.", (self.root / "tutorial/build/new-en/T07.md").read_text())
        sheet = self.web / "sheets/new/radio.json"
        sheet.write_text(sheet.read_text().replace('"e"', '"E"'))
        rc, out = self.run_cmd("build", "--check", "--no-pin-check")
        self.assertEqual(rc, 1)
        self.assertIn("sheets/new/radio.json", out)
        self.build()
        rec = json.loads((self.root / "tutorial/records/e.new-en.json").read_text())
        self.assertEqual(rec["steps"][3]["key"], "E")  # no walk or lesson edit
        self.assertIn("Press E.", (self.root / "tutorial/build/new-en/T07.md").read_text())

    def test_second_build_changes_nothing(self):
        self.build()
        before = {p: p.read_text() for p in (self.root / "tutorial").rglob("*") if p.is_file()}
        rc, out = self.run_cmd("build", "--no-pin-check")
        self.assertIn("0 file(s) written", out)
        self.assertEqual(before, {p: p.read_text() for p in (self.root / "tutorial").rglob("*") if p.is_file()})

    def test_typed_key_fails(self):
        w(self.root / "tutorial/lessons/T07.en.md", self.en.replace("Press {{key}}.\n\n## confirm", "Press e.\n\n## confirm"))
        rc, out = self.run_cmd("build", "--no-pin-check")
        self.assertEqual(rc, 1)
        self.assertIn("types a key after 'press'", out)
        self.assertIn("emcon-on", out)

    def test_function_key_in_prose_fails(self):
        w(self.root / "tutorial/lessons/T07.en.md", self.en.replace("The strip shows **{{read:st}}**.\n\n## station", "Use F8.\n\n## station", 1))
        rc, out = self.run_cmd("build", "--no-pin-check")
        self.assertEqual(rc, 1)
        self.assertIn("a function key", out)

    def test_unknown_step_fails(self):
        w(self.root / "tutorial/lessons/T07.en.md", self.en + "\n## no-such-step\nHello.\n")
        rc, out = self.run_cmd("build", "--no-pin-check")
        self.assertEqual(rc, 1)
        self.assertIn("'no-such-step' is not a step of walk 'e'", out)

    def test_missing_tag_fails(self):
        w(self.root / "tutorial/lessons/T07.en.md", self.en.replace("The strip shows **{{read:st}}**.", "{{text:no.such.tag}}", 1))
        rc, out = self.run_cmd("build", "--no-pin-check")
        self.assertEqual(rc, 1)
        self.assertIn("missing tag 'no.such.tag'", out)

    def test_missing_tag_in_walk_fails(self):
        p = self.root / "tutorial/walks/e.json"
        p.write_text(p.read_text().replace("strip.emcon-off", "strip.gone"))
        rc, out = self.run_cmd("build", "--no-pin-check")
        self.assertEqual(rc, 1)
        self.assertIn("missing tag 'strip.gone'", out)

    def test_unknown_action_fails(self):
        p = self.root / "tutorial/walks/e.json"
        p.write_text(p.read_text().replace('"emcon-on", "screen"', '"emcon-zzz", "screen"').replace('"action": "emcon-on"', '"action": "emcon-zzz"'))
        rc, out = self.run_cmd("build", "--no-pin-check")
        self.assertEqual(rc, 1)
        self.assertIn("unknown action 'emcon-zzz'", out)

    def test_hand_edited_build_fails(self):
        self.build()
        p = self.root / "tutorial/build/new-en/T07.md"
        p.write_text(p.read_text().replace("Press y", "Press n"))
        rc, out = self.run_cmd("build", "--check", "--no-pin-check")
        self.assertEqual(rc, 1)
        self.assertIn("T07.md: stale", out)

    def test_pin_mismatch_fails(self):
        rc, out = self.run_cmd("build")
        self.assertEqual(rc, 2)
        self.assertIn("not a git checkout", out)


class TestGenerateCards(Tree):
    def copy(self):
        d = self.root / ".t" / "apps-copy"
        shutil.copytree(self.apps, d)
        return d

    def snapshot(self, d):
        return {str(p.relative_to(d)): p.read_bytes() for p in sorted(Path(d).rglob("*")) if p.is_file()}

    def test_writes_apps_layout_and_second_run_changes_nothing(self):
        self.set_ste_cards()
        d = self.copy()
        for f in (d / "guide").glob("*.page"):
            f.unlink()  # a copy that lacks the cards, as Apps lacks the STE set
        rc, out = self.run_cmd("generate-cards", "--apps-copy", str(d))
        self.assertEqual(rc, 0, out)
        self.assertIn("6 file(s) written, 0 unchanged", out)
        for cid in ("MAIN", "SETTINGS", "OTHER"):
            self.assertEqual((d / f"guide/{cid}.page").read_bytes(), (self.root / f"tutorial/cards/en/{cid}.page").read_bytes())
            self.assertEqual((d / f"guide/ste/{cid}.page").read_bytes(), (self.root / f"tutorial/cards/ste/{cid}.page").read_bytes())
        first = self.snapshot(d)
        stamps = {p: p.stat().st_mtime_ns for p in d.rglob("*.page")}
        rc, out = self.run_cmd("generate-cards", "--apps-copy", str(d))
        self.assertEqual(rc, 0, out)
        self.assertIn("0 file(s) written, 6 unchanged", out)
        self.assertEqual(first, self.snapshot(d))
        self.assertEqual(stamps, {p: p.stat().st_mtime_ns for p in d.rglob("*.page")})  # not even rewritten
        self.assertEqual(self.run_cmd("generate-cards", "--apps-copy", str(d), "--check")[0], 0)

    def test_check_writes_nothing_and_fails_on_a_difference(self):
        self.set_ste_cards()
        d = self.copy()
        before = self.snapshot(d)
        rc, out = self.run_cmd("generate-cards", "--apps-copy", str(d), "--check")
        self.assertEqual(rc, 1)
        self.assertIn("would write guide/ste/MAIN.page", out)
        self.assertEqual(before, self.snapshot(d))

    def test_a_source_edit_changes_only_its_file(self):
        self.set_ste_cards()
        d = self.copy()
        self.assertEqual(self.run_cmd("generate-cards", "--apps-copy", str(d))[0], 0)
        p = self.root / "tutorial/cards/en/OTHER.page"
        p.write_text(p.read_text().replace("Text of OTHER", "Other words"))
        rc, out = self.run_cmd("generate-cards", "--apps-copy", str(d))
        self.assertEqual(rc, 0, out)
        self.assertIn("wrote guide/OTHER.page", out)
        self.assertIn("1 file(s) written, 5 unchanged", out)

    def test_extra_file_is_reported_and_left_alone(self):
        d = self.copy()
        w(d / "guide/GONE.page", "PAGE GONE\n")
        rc, out = self.run_cmd("generate-cards", "--apps-copy", str(d))
        self.assertEqual(rc, 0, out)
        self.assertIn("extra (no source generates it; left alone): guide/GONE.page", out)
        self.assertTrue((d / "guide/GONE.page").is_file())
        self.assertEqual(self.run_cmd("generate-cards", "--apps-copy", str(d), "--check")[0], 1)

    def test_refuses_apps_itself_and_a_target_outside_the_work_folder(self):
        before = self.snapshot(self.apps)
        for target in (self.apps, self.tmp / "elsewhere"):
            Path(target).mkdir(exist_ok=True)
            rc, out = self.run_cmd("generate-cards", "--apps-copy", str(target))
            self.assertEqual(rc, 2, out)
            self.assertIn("disposable copy of Apps under", out)
        self.assertEqual(before, self.snapshot(self.apps))
        rc, out = self.run_cmd("generate-cards", "--apps-copy", str(self.root / ".t" / "absent"))
        self.assertEqual(rc, 2)
        self.assertIn("no such folder", out)

    def test_rejects_ste_without_marker_or_without_english(self):
        d = self.copy()
        w(self.root / "tutorial/cards/ste/MAIN.page", "PAGE MAIN\n")
        rc, out = self.run_cmd("generate-cards", "--apps-copy", str(d))
        self.assertEqual(rc, 1)
        self.assertIn("first line must be", out)
        (self.root / "tutorial/cards/ste/MAIN.page").unlink()
        w(self.root / "tutorial/cards/ste/NOPE.page", f"; EN_SHA256 {'0' * 64}\nPAGE NOPE\n")
        rc, out = self.run_cmd("generate-cards", "--apps-copy", str(d))
        self.assertEqual(rc, 1)
        self.assertIn("has no English source", out)

    def test_stale_report_reads_the_sources_not_apps(self):
        self.build()
        self.review_all()
        self.set_ste_cards()
        self.assertEqual(self.check()[0], 0)
        # Apps's copy changing is not what the report judges; the source is
        p = self.apps / "guide/MAIN.page"
        p.write_text(p.read_text() + "\n")
        rc, out = self.check()
        self.assertEqual(rc, 0, out)
        self.assertIn("1 differ", out)
        # an edit of the source flags the STE pair, and the mirror
        s = self.root / "tutorial/cards/en/MAIN.page"
        s.write_text(s.read_text().replace("Text of MAIN", "New words of MAIN"))
        rc, out = self.check()
        self.assertEqual(rc, 1)
        self.assertRegex(out, r"MAIN\s+ste\s+stale\s+yes")
        self.assertRegex(out, r"MAIN\s+en\s+stale")
        self.assertIn("tutorial/cards/en/MAIN.page", out)

    def test_ste_card_marker_that_names_older_english_is_reported_not_rewritten(self):
        self.build()
        self.review_all()
        self.set_ste_cards()
        old = self.root / "tutorial/cards/ste/OTHER.page"
        old.write_text(f"; EN_SHA256 {'a' * 64}\n" + old.read_text().split("\n", 1)[1])
        text = old.read_bytes()
        rc, out = self.check("--strict")
        self.assertEqual(rc, 1)
        self.assertRegex(out, r"OTHER\s+ste\s+stale\s+yes")
        self.assertIn("aaaaaaaa vs", out)
        self.assertEqual(text, old.read_bytes())  # the check never edits a source


class TestStale(Tree):
    def setup_clean(self):
        self.build()
        self.review_all()
        self.set_ste_cards()
        rc, out = self.check()
        self.assertEqual(rc, 0, out)

    def test_clean_tree_passes_with_all_current(self):
        self.setup_clean()
        rc, out = self.check()
        self.assertIn("Guide cards: current 6, stale 0, missing 0, fallback 0", out)

    def test_english_edit_flags_ste_pair_only(self):
        self.setup_clean()
        p = self.root / "tutorial/cards/en/SETTINGS.page"
        p.write_text(p.read_text().replace("Text of SETTINGS", "New text of SETTINGS"))
        (self.web / "src/core/core-guide/SETTINGS.page").write_text(p.read_text())
        rc, out = self.check()
        self.assertEqual(rc, 1)
        self.assertRegex(out, r"SETTINGS\s+ste\s+stale\s+yes")
        self.assertIn("English tutorial/cards/en/SETTINGS.page changed", out)
        self.assertIn("current 5, stale 1, missing 0, fallback 1", out)
        self.assertNotRegex(out, r"\nMAIN\s+(en|ste)")
        # regeneration alone does not clear it
        self.build()
        rc, out = self.check()
        self.assertEqual(rc, 1)
        self.assertRegex(out, r"SETTINGS\s+ste\s+stale")
        # a hand-set marker without the ledger does not clear it either
        en = p.read_bytes()
        s = self.root / "tutorial/cards/ste/SETTINGS.page"
        s.write_text(f"; EN_SHA256 {sha(en)}\n" + s.read_text().split("\n", 1)[1])
        rc, out = self.check()
        self.assertEqual(rc, 1)
        self.assertIn("review ledger", out)
        # review clears it
        self.assertEqual(self.run_cmd("review", "card", "SETTINGS", "--reviewer", "t")[0], 0)
        rc, out = self.check()
        self.assertEqual(rc, 0, out)

    def test_ste_edit_after_review_flags(self):
        self.setup_clean()
        s = self.root / "tutorial/cards/ste/MAIN.page"
        s.write_text(s.read_text() + "\n")
        rc, out = self.check()
        self.assertEqual(rc, 1)
        self.assertIn("STE text edited since the review", out)

    def test_missing_card_and_mirror_mismatch(self):
        self.setup_clean()
        (self.root / "tutorial/cards/ste/OTHER.page").unlink()
        rc, out = self.check()
        self.assertEqual(rc, 1)
        self.assertRegex(out, r"OTHER\s+ste\s+missing\s+yes")
        (self.web / "src/core/core-guide/MAIN.page").write_text("PAGE MAIN\nSCREENS MAIN\nBEGIN_TEXT\nx\nEND\n")
        rc, out = self.check()
        self.assertIn("core-guide:sync", out)

    def test_wrong_key_line_is_stale(self):
        self.setup_clean()
        p = self.root / "tutorial/cards/en/SETTINGS.page"
        p.write_text(p.read_text().replace("BEGIN_TEXT", "KEY q Quit.\nBEGIN_TEXT"))
        (self.web / "src/core/core-guide/SETTINGS.page").write_text(p.read_text())
        rc, out = self.check("--strict")
        self.assertEqual(rc, 1)
        self.assertIn("KEY line(s) q not bound on SETTINGS", out)

    def test_known_gap_waives_and_unused_gap_fails(self):
        self.setup_clean()
        (self.root / "tutorial/cards/ste/OTHER.page").unlink()
        w(self.root / "verification/known-gaps.json", {"gaps": [{"lang": "ste", "status": "missing", "cards": ["OTHER"], "reason": "r"}]})
        rc, out = self.check()
        self.assertEqual(rc, 0, out)
        rc, out = self.check("--strict")
        self.assertEqual(rc, 1)
        self.set_ste_cards(["OTHER"])
        rc, out = self.check()
        self.assertEqual(rc, 1)
        self.assertIn("unused known gap", out)

    def test_lesson_english_edit_flags_ste_block(self):
        self.setup_clean()
        p = self.root / "tutorial/lessons/T07.en.md"
        p.write_text(p.read_text().replace("Press {{key}}.\n\n## confirm", "Press {{key}} now.\n\n## confirm"))
        self.build()
        rc, out = self.check()
        self.assertEqual(rc, 1)
        self.assertIn("T07/emcon-on", out)
        self.assertIn("current 4, stale 1, missing 0, fallback 0", out)
        self.assertEqual(self.run_cmd("review", "lesson", "T07", "--step", "emcon-on", "--reviewer", "t")[0], 0)
        self.build()
        self.assertEqual(self.check()[0], 0)

    def test_missing_lesson_block_falls_back_and_fails(self):
        self.setup_clean()
        p = self.root / "tutorial/lessons/T07.ste.md"
        t = p.read_text()
        p.write_text(t[: t.index("## emcon-on")] + t[t.index("## confirm"):])
        self.build()
        rc, out = self.check()
        self.assertEqual(rc, 1)
        self.assertIn("emcon-on", out)
        self.assertIn("fallback", (self.root / "tutorial/build/new-ste/T07.md").read_text())

    def test_picture_provenance(self):
        self.setup_clean()
        cap = self.root / "tutorial/captures"
        cap.mkdir(parents=True, exist_ok=True)
        (cap / "T07.settings.new-en.png").write_bytes(png())
        self.assertEqual(self.run_cmd("sidecar", "T07.settings.new-en.png")[0], 0)
        self.assertEqual(self.check()[0], 0)
        sheet = self.web / "sheets/new/frame.json"
        sheet.write_text(sheet.read_text().replace('"x"', '"z"'))
        self.build()
        rc, out = self.check()
        self.assertEqual(rc, 1)
        self.assertIn("T07.settings.new-en.png: stale", out)
        self.assertIn("retake the picture", out)

    def test_picture_without_sidecar_fails(self):
        self.setup_clean()
        cap = self.root / "tutorial/captures"
        cap.mkdir(parents=True, exist_ok=True)
        (cap / "T07.settings.new-en.png").write_bytes(png())
        rc, out = self.check()
        self.assertEqual(rc, 1)
        self.assertIn("missing", out)

    def test_missing_source_is_an_input_error(self):
        os.environ["TUT_WEB"] = str(self.tmp / "nowhere")
        shutil.rmtree(self.tmp / "web")
        rc, out = self.check()
        self.assertEqual(rc, 2)


if __name__ == "__main__":
    unittest.main()
