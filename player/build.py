"""Build an isolated GitHub Pages directory. This command never publishes it."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ART = ROOT / "prototypes/ghostnet/meet/film"
ASSETS = ["index.html", "embed.html", "example.css", "site.css", "player.js", "mark.svg"]


def inspect_movie(path):
    data = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-of", "json", "-show_chapters",
        "-show_entries", "format=duration", path
    ]))
    duration = float(data["format"]["duration"])
    chapters = [
        {"start": float(row["start_time"]), "name": row["tags"]["title"]}
        for row in data.get("chapters", [])
    ]
    starts = [c["start"] for c in chapters]
    if starts and (starts[0] != 0 or starts[-1] >= duration or starts != sorted(set(starts))):
        raise ValueError(f"Invalid chapter times in {path}")
    return duration, chapters


def assemble(out):
    for asset in ASSETS:
        shutil.copyfile(HERE / asset, out / asset)
    (out / ".nojekyll").touch()
    for asset in ["point.jpg", "done.jpg", "type/barlow-700.woff2", "type/barlow.txt"]:
        shutil.copyfile(ART / asset, out / Path(asset).name)
    videos = json.loads((HERE / "videos.json").read_text(encoding="utf-8"))
    if not videos:
        raise ValueError("Add at least one video to videos.json")
    for item in videos:
        slug = item["id"]
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
            raise ValueError(f"Invalid video ID {slug}")
        if not all(item[k].strip() for k in ("title", "topic", "summary", "series")):
            raise ValueError(f"Incomplete metadata for {slug}")
        if item.get("art", "station") not in ("station", "tester", "keys"):
            raise ValueError(f"Unknown cover style for {slug}")
        media = out / "media" / slug
        media.mkdir(parents=True)  # Also disallows duplicate IDs.
        video = (ROOT / item["mp4"]).resolve()
        if not video.is_relative_to(ROOT) or video.suffix != ".mp4":
            raise ValueError(f"Expected an MP4 from this repository for {slug}")
        captions = video.with_name("english.vtt")
        if not captions.read_text(encoding="utf-8-sig").startswith("WEBVTT"):
            raise ValueError(f"Missing WebVTT header for {slug}")
        item["duration"], item["chapters"] = inspect_movie(video)
        if not item["chapters"]:
            item["chapters"] = [{"start": 0, "name": item["title"]}]
        item["mb"] = round(video.stat().st_size / 1_000_000, 1)
        for key, source in [("mp4", video), ("captions", captions)]:
            dest = media / source.name
            shutil.copyfile(source, dest)
            item[key] = dest.relative_to(out).as_posix()
    (out / "catalog.js").write_text(
        "const videos = " + json.dumps(videos, indent=2) + ";\n", encoding="utf-8"
    )
    print(f"{len(videos)} videos, {sum(len(v['chapters']) for v in videos)} chapters")


def build(out):
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists() and not (out / ".tutorial-build").is_file():
        raise ValueError(f"Choose a new build directory, {out} already exists")
    with tempfile.TemporaryDirectory(dir=out.parent) as workspace:
        dest = Path(workspace) / "site"
        dest.mkdir()
        assemble(dest)
        (dest / ".tutorial-build").touch()
        if out.exists():
            out.rename(Path(workspace) / "previous")
        dest.rename(out)
    print(f"Static player ready at {out}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / ".t" / "pages")
    build(parser.parse_args().out)
