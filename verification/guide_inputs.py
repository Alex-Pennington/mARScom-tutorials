"""Compare the pinned Web walk, public guide fields and complete mapping inventory."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from tutlib import config, load_json, repo_dir, Fail  # noqa: E402


def verify():
    cfg = config(ROOT)
    web = repo_dir(cfg, "web")
    contracts = repo_dir(cfg, "contracts")
    api = load_json(contracts / "v1/core-api.json")
    for command in ("guide_get", "guide_help", "guide_start", "guide_list"):
        entry = api["commands"][command]
        req = entry["request"]
        if req["fields"].get("language") != "string" or "language" not in req["optional"]:
            raise Fail(f"Contracts v1/core-api.json {command} needs optional language input")
        reply = api["types"]["GuidePageEntry"] if command == "guide_list" else entry["reply"]
        for key, kind in (("language", "string"), ("fallback", "bool"), ("stale", "bool")):
            if reply["fields"].get(key) != kind or key not in reply["optional"]:
                raise Fail(f"Contracts v1/core-api.json {command} needs optional {key} ({kind})")
    vectors = load_json(contracts / "v1/guide-vectors.json")["vectors"]
    if len(vectors) < 19:
        raise Fail("Restore the 19 pinned Contracts v1/guide-vectors.json cases")

    # The first handoff, T07, has the same names as Web's task e. Other walks can
    # have editorial step names and extra steps and are resolved separately.
    source = "docs/ui-review/walk-tasks.new.json"
    task = next((item for item in load_json(web / source)["tasks"] if item["id"] == "e"), None)
    if not task or len(task["steps"]) != 5:
        raise Fail(f"Web {source} task e must have the five T07 steps")
    for lang in ("en", "ste"):
        name = f"tutorial/records/e.new-{lang}.json"
        record = load_json(ROOT / name)
        if len(record["steps"]) != len(task["steps"]):
            raise Fail(f"Review tutorial/walks/e.json against Web {source}, then rebuild {name}")
        for step, expected in zip(record["steps"], task["steps"]):
            for field in ("id", "screen", "table", "action", "key", "show"):
                if step.get(field) != expected.get(field):
                    raise Fail(f"{name} {step['id']} {field} differs from Web {source}. Review the walk and rebuild.")
            if lang == "en" and "label" in expected:
                label = record["screenLabels"][step["screen"]] if step.get("table") == "screens" else step["label"]
                if label != expected["label"]:
                    raise Fail(f"{name} {step['id']} label differs from Web {source}. Review the sheet and walk.")

    reviewed = load_json(ROOT / "tutorial/binding-reviews.json")
    names = [screen for entry in reviewed.values() for screen in entry["screens"]]
    if len(reviewed) != 47 or len(names) != len(set(names)):
        raise Fail("Review the 47 cards and remove duplicate SCREENS mappings in tutorial/binding-reviews.json")
    print(f"Web T07 walk matches both records. {len(reviewed)} pairs cover {len(names)} guide IDs and aliases.")
    print(f"Contracts has four compatible guide commands and {len(vectors)} vectors. Runtime checks execute the vectors.")


if __name__ == "__main__":
    try:
        verify()
    except (Fail, KeyError, TypeError) as error:
        sys.exit(f"Guide input failure: {error}")
