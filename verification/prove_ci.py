"""Exercise the offline CI trigger with real inputs and disposable edits."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import tutlib  # noqa: E402


def prove(work):
    cfg = tutlib.config(ROOT)
    env = os.environ.copy()
    for key in cfg["repos"]:
        env["TUT_" + key.upper()] = str(tutlib.repo_dir(cfg, key, ROOT).resolve())
    for name in ("tools", "tutorial", "verification"):
        shutil.copytree(ROOT / name, work / name, ignore=shutil.ignore_patterns("out", "__pycache__"))

    status = work / "verification/out/ci.json"
    monitor = subprocess.Popen([sys.executable, "-I", "verification/ci.py", "--watch"], cwd=work, env=env)

    def wait(expected, trigger):
        until = time.monotonic() + 180
        while not status.exists():
            if monitor.poll() is not None or time.monotonic() > until:
                raise RuntimeError(f"no CI result for {trigger}")
            time.sleep(0.5)
        actual = json.loads(status.read_text())
        if actual["exit"] != expected or trigger not in actual["trigger"]:
            raise RuntimeError(f"unexpected CI result {actual}")
        status.unlink()

    try:
        wait(0, "startup")
        card = work / "tutorial/cards/en/TUNER.page"
        english = card.read_bytes()
        card.write_text(card.read_text().replace("BEGIN_TEXT\n", "BEGIN_TEXT\nThis page explains the antenna tuner.\n"))
        wait(1, "tutorial/cards/en/TUNER.page")
        card.write_bytes(english)
        pins = work / "tutorial/sources.json"
        original = pins.read_bytes()
        pins.write_text(pins.read_text().replace(cfg["repos"]["web"]["rev"], "0" * 40))
        wait(1, "tutorial/sources.json")
        pins.write_bytes(original)
        wait(0, "tutorial/sources.json")
    finally:
        monitor.terminate()
        monitor.wait()


if __name__ == "__main__":
    (ROOT / ".t").mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=ROOT / ".t") as scratch:
        prove(Path(scratch))
