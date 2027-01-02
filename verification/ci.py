"""Offline CI worker. Run once or monitor the actual checkouts for changed inputs."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import tutlib  # noqa: E402


def inputs():
    """Track content, not mtimes. Exclude cache, run outputs and unrelated source trees."""
    result = {}

    def add(path, name):
        if not path.exists():
            result[name] = None
        elif path.is_dir():
            for child in sorted(path.iterdir()):
                if child.name not in {"__pycache__", "out", "evidence"}:
                    add(child, f"{name}/{child.name}")
        else:
            result[name] = tutlib.sha(path.read_bytes())

    for path in ("tutorial", "tools", "verification"):
        add(ROOT / path, path)
    try:
        cfg = tutlib.config(ROOT)
        for key, files in {
            "web": ["sheets/new", "lang/en/new", "lang/ste/new", "src/screens.ts",
                    "docs/ui-review/walk-tasks.new.json", "src/guide-features.json", "src/guide-page.mjs", "src/core/core-guide"],
            "apps": ["guide", "appliance/src/guide.cpp"],
            "contracts": ["v1/guide-vectors.json", "v1/core-api.json"],
        }.items():
            directory = tutlib.repo_dir(cfg, key, ROOT)
            result[f"{key}/HEAD"] = tutlib.git_head(directory)
            for path in files:
                add(directory / path, f"{key}/{path}")
    except (tutlib.Fail, KeyError, TypeError) as error:
        result["invalid input"] = str(error)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--watch", action="store_true", help="monitor changed sources until stopped")
    args = parser.parse_args()
    prior = {}
    output = ROOT / "verification/out"
    output.mkdir(exist_ok=True)
    while True:
        current = inputs()
        if current != prior or not args.watch:
            changed = sorted(k for k in current.keys() | prior.keys() if k not in current or k not in prior or current[k] != prior[k])
            trigger = changed if prior else ["startup"]
            print("Guide CI triggered by", ", ".join(trigger), flush=True)
            rc = subprocess.run(["sh", "verification/verify.sh"], cwd=ROOT).returncode
            status = {"trigger": trigger, "exit": rc, "inputs": tutlib.sha(tutlib.canon(current))}
            tmp = output / "ci.tmp"
            tmp.write_text(json.dumps(status) + "\n")
            tmp.replace(output / "ci.json")
            print("Guide CI exit", rc, flush=True)
            if not args.watch:
                return rc
            prior = current
        time.sleep(2)


if __name__ == "__main__":
    sys.exit(main())
