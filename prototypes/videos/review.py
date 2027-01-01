"""Compare all three caption formats and extract the review frames from the final MP4s."""
import json
from pathlib import Path
import re
from subprocess import check_output, run

ROOT = Path(__file__).resolve().parents[2]
FRAMES = {"meet": [16], "first-five": [2, 68], "alpha": [10, 24, 80]}


def review(movie):
    path = ROOT / movie["mp4"]
    info = json.loads(check_output(["ffprobe", "-v", "error", "-of", "json",
                                    "-show_entries", "format_tags=title,comment", path]))
    tags = info["format"]["tags"]
    assert tags["title"] == movie["title"], path
    assert tags["comment"].split(" | ")[:2] == [movie["series"], movie["context"]], path

    srt = (path.parents[1] / "english.srt").read_text(encoding="utf-8").strip()
    vtt = path.with_name("english.vtt").read_text(encoding="utf-8-sig").strip()
    embedded = check_output(["ffmpeg", "-v", "error", "-i", path, "-map", "0:s:0",
                             "-f", "srt", "-"], encoding="utf-8").strip()
    assert embedded == srt, f"MP4 captions differ from {path.parents[1] / 'english.srt'}"
    assert vtt == "WEBVTT\n\n" + re.sub(r"(?<=\d\d:\d\d:\d\d),(?=\d{3})", ".", srt), path
    for second in FRAMES[movie["id"]]:
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(second), "-i", path,
             "-frames:v", "1", "-vf", "scale=1280:-2", "-q:v", "2",
             path.with_name(f"frame-{second:03}.jpg")], check=True)
    print(f"{path.name} matches catalog and all {srt.count('-->')} caption cues.")


if __name__ == "__main__":
    for item in json.loads((ROOT / "player/videos.json").read_text(encoding="utf-8")):
        if item["id"] in FRAMES:
            review(item)
