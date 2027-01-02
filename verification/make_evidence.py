"""Reproduce the #2 failures and recovery without touching any authoring or pinned source."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import tutlib  # noqa: E402


def require(ok, why):
    if not ok:
        raise RuntimeError(why)


def run(work):
    cfg = tutlib.config(ROOT)
    tutlib.check_pins(cfg, ROOT)
    src = work / "tutorials"
    for directory in ("tools", "tutorial"):
        shutil.copytree(ROOT / directory, src / directory)
    env = os.environ.copy()
    for key in ("web", "apps"):
        dest = work / key
        original = tutlib.repo_dir(cfg, key, ROOT)
        subprocess.run(["git", "clone", "--quiet", "--no-checkout", str(original), str(dest)], check=True)
        subprocess.run(["git", "-C", str(dest), "checkout", "--quiet", "--detach", cfg["repos"][key]["rev"]], check=True)
        env["TUT_" + key.upper()] = str(dest)
    env["TUT_CONTRACTS"] = str(tutlib.repo_dir(cfg, "contracts", ROOT))
    report = Path("report.txt")
    output = ["# Disposable guide verification", "", "Run `sh verification/make_evidence.sh` at the revisions in "
              "[sources.json](../../tutorial/sources.json). All mutations and demonstration reviews are isolated. "
              "The script checks exact failing sets, exit codes, copies, screenshots and repeat generation.", ""]

    def command(*args, expect=0):
        proc = subprocess.run([sys.executable, "-I", "tools/tutorials.py", *args], cwd=src, env=env,
                              capture_output=True, text=True)
        log = (proc.stdout + proc.stderr).replace(str(work), "<copy>")
        require(proc.returncode == expect, f"{args} expected {expect}, got {proc.returncode}: {log}")
        return log

    def check(title, issues, failures=False):
        code = int(bool(issues) or failures)
        args = ("check", "--strict", "--report", str(report))
        command(*args, expect=code)
        data = json.loads((src / report.with_suffix(".json")).read_text())
        bad = {(r["card"], r["lang"]) for r in data["cards"] if r["status"] != "current"}
        require(len(data["cards"]) == 94 and bad == issues, f"{title}: unexpected failing set {bad}")
        require(data["totals"]["lessons"]["current"] == 69, title)
        text = (src / report).read_text().strip().replace(str(work), "<copy>")
        output.extend([f"## {title}", "", "```text", "$ python3 -I tools/tutorials.py " + " ".join(args),
                       text, f"[exit {code}]", "```", ""])
        return data

    def generate(count):
        log = command("generate-cards", "--apps", "../apps", "--web", "../web")
        for owner in ("Apps", "Web"):
            require(f"{owner}: {count} file(s) written, {94-count} unchanged, 0 extra" in log, log)
        output.extend(["```text", "$ python3 -I tools/tutorials.py generate-cards --apps ../apps --web ../web",
                       log.strip(), "```", ""])

    def read(rel):
        return json.loads((src / rel).read_text())

    check("Unchanged pins", set())
    sheet = work / "web" / tutlib.Web(cfg, ROOT).table_file["main"]
    clean = sheet.read_bytes()
    keys = json.loads(clean)
    guide = keys["keys"]["main"]["guide"]
    require(guide["key"] == "?", "Unexpected guide key at pin")
    guide["key"] = "["
    sheet.write_text(json.dumps(keys, indent=2, ensure_ascii=False) + "\n")
    changed = {(cid, lang) for cid in ("MAIN", "GUIDE", "GUIDE-ASK") for lang in ("en", "ste")}
    r = check("Rebind main.guide from ? to [ in the copied Web sheet", changed)
    expected = {f"T11.open-guide.new-{lang}.png" for lang in ("en", "ste")}
    require({p["item"] for p in r["pictures"]} == expected, "wrong screenshots")
    require(any("tutorial/records/ask." in line for line in r["outputs"]), "walk record must change")
    command("build")
    for lang in ("en", "ste"):
        recorded = read(f"tutorial/records/ask.new-{lang}.json")
        require(next(s for s in recorded["steps"] if s["id"] == "open-guide")["key"] == "[", "walk key")
        require("[" in (src / f"tutorial/build/new-{lang}/T11.md").read_text(), "lesson key")
    output.extend(["A build resolved the new key in both T11 records and lessons. No prose or walk was edited.", ""])
    generate(4)
    r = check("Regeneration leaves the six binding reviews and two pictures stale", changed)
    require(r["totals"]["cards"]["fallback"] == 2 and len(r["pictures"]) == 2, "regeneration hid stale data")
    sheet.write_bytes(clean)
    command("build")
    generate(4)
    check("Restoring the reviewed key also restores both pictures", set())

    en, ste = (src / f"tutorial/cards/{lang}/TUNER.page" for lang in ("en", "ste"))
    en.write_text(en.read_text().replace("BEGIN_TEXT\n", "BEGIN_TEXT\nThis page explains the antenna tuner.\n"))
    output.extend(["One English edit adds “This page explains the antenna tuner.” to TUNER. "
                   "The first generation copies it to both consumers. The second writes nothing.", ""])
    generate(1)
    generate(0)
    r = check("Only the STE TUNER translation needs review", {("TUNER", "ste")})
    require(r["totals"]["cards"]["fallback"] == 1, "English edit did not flag fallback")
    ste.write_text(ste.read_text().replace("BEGIN_TEXT\n", "BEGIN_TEXT\nThis page tells you about the antenna tuner.\n"))
    command("review", "card", "TUNER", "--reviewer", "demo agent, disposable text only")
    output.extend(["In the disposable tree the STE line reads “This page tells you about the antenna tuner.” "
                   "The explicit `review card TUNER --reviewer` step records that pair. It grants no project approval.", ""])
    generate(1)
    missing = src / "tutorial/cards/ste/MSG-OUTBOX.page"
    saved = missing.read_bytes()
    missing.unlink()
    (work / "apps/guide/ste/MSG-OUTBOX.page").unlink()
    r = check("Remove the STE Out Box source and embedded copy", {("MSG-OUTBOX", "ste")})
    require(r["totals"]["cards"]["missing"] == r["totals"]["cards"]["fallback"] == 1, "missing case")
    missing.write_bytes(saved)
    command("generate-cards", "--apps", "../apps")
    generate(0)
    command("generate-cards", "--apps", "../apps", "--web", "../web", "--check")
    require("0 file(s) written, 44 unchanged" in command("build"), "non-idempotent build")
    check("After recovery and explicit review, 94 current and zero fallback", set())
    return "\n".join(output)


if __name__ == "__main__":
    (ROOT / ".t").mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=ROOT / ".t") as temporary:
        evidence = run(Path(temporary))
    (ROOT / "verification/evidence/stale-report-demo.md").write_text(evidence)
    print("Verified key, label source, lesson, picture, source edit, missing translation, review and clean repeat.")
