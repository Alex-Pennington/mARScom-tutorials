"""Smoke-test a local build of the playlist and the iframe example with Chromium."""
import argparse
import shutil
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright


def wait_playing(page, start):
    page.wait_for_function("""t => !video.paused && video.readyState >= 2 && !video.seeking &&
        video.currentTime >= t && video.currentTime < t + 5""", arg=start)
    page.evaluate("video.pause()")


def run(browser, root):
    page = browser.new_page(viewport={"width": 1366, "height": 800})
    page.set_default_timeout(12000)
    errors, media = [], []
    page.on("pageerror", lambda error: errors.append(error))
    page.on("request", lambda r: media.append(r.url) if urlparse(r.url).path.endswith(".mp4") else None)
    page.goto(root)
    page.wait_for_function("transcript.length > 0")
    videos = page.evaluate("videos")
    assert page.locator("#library button").count() == len(videos)
    assert not media
    page.click("#cc")
    for i, movie in enumerate(videos):
        page.locator("#library button").nth(i).click()
        wait_playing(page, 0)
        page.wait_for_function("transcript.length > 0")
        assert page.evaluate("video.textTracks[0].mode") == "showing"
        assert page.evaluate("video.duration") == movie["duration"]
        assert page.title() == f"{movie['title']} · {movie['series']}"
        assert page.locator("#context").inner_text() == (movie.get("context") or movie["series"])
        assert page.locator("#full-film").get_attribute("href") == movie["mp4"]
        assert page.locator("#english").get_attribute("href") == movie["captions"]
        assert page.locator("#list button").count() == len(movie["chapters"])
        for j, chapter in reversed(list(enumerate(movie["chapters"]))):
            page.locator("#list button").nth(j).click()
            wait_playing(page, chapter["start"])
            assert page.evaluate("chapter") == j
        page.get_by_role("button", name="Transcript", exact=True).click()
        lines = page.evaluate("transcript")
        page.click("#find")
        page.fill("#query", lines[-1]["name"])
        page.locator("#list button").last.click()
        wait_playing(page, lines[-1]["start"])
        page.click("#clear")
        page.get_by_role("button", name="Chapters", exact=False).first.click()
        print(movie["title"], len(movie["chapters"]), "chapters,", len(lines), "caption cues", flush=True)

    page.goto(root + "?video=first-five&chapter=4")
    assert page.evaluate("now()") == 41
    page.click("#open-share")
    assert page.input_value("#url") == root + "?video=first-five&chapter=4"
    assert "?embed=1&amp;video=first-five&amp;chapter=4" in page.input_value("#snippet")
    page.uncheck("#specific")
    assert page.input_value("#url") == root + "?video=first-five"
    page.keyboard.press("Escape")
    page.click("#watch")
    wait_playing(page, 41)
    page.focus("#player")
    page.keyboard.press("ArrowRight")
    page.wait_for_function("video.currentTime >= 46 && !video.seeking")
    page.click("#skip")
    wait_playing(page, 60)
    page.locator("#seek").evaluate("""e => {
        e.value = '10'; e.dispatchEvent(new Event('input', {bubbles:true}))
    }""")
    page.wait_for_function("video.currentTime === 10 && !video.seeking")
    page.click("#next-video")
    wait_playing(page, 0)
    assert page.evaluate("item.id") == "alpha"
    page.goto(root + "?video=unknown&chapter=3")
    assert page.evaluate("now() === 0 && selected === 0")

    media.clear()
    page.goto(root + "embed.html")
    frame = page.frame_locator("iframe")
    frame.locator("#watch").wait_for()
    version = frame.locator("#version")
    assert version.inner_text() == (videos[0].get("context") or videos[0]["series"])
    for width in [1440, 1160, 1024, 920, 880, 768, 635, 610, 480, 390, 360, 320]:
        page.set_viewport_size({"width": width, "height": 980})
        page.wait_for_timeout(75)
        assert version.is_visible(), width
        assert version.evaluate("""e => e.scrollWidth <= e.clientWidth &&
            e.scrollHeight <= e.clientHeight && e.clientHeight <= 3 * parseFloat(getComputedStyle(e).fontSize)"""), width
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), width
        assert frame.locator("body").evaluate("""e => document.documentElement.scrollWidth <= innerWidth
            && document.documentElement.scrollHeight <= innerHeight + 1
            && document.querySelector('.transport').scrollWidth <= document.querySelector('#player').clientWidth"""), width
    assert not media
    frame.locator("#videos-tab").click()
    frame.locator("#library button").nth(1).click()
    frame.locator("#modes button").nth(1).click()
    frame.locator("#list button").nth(3).click()
    child = page.frames[-1]
    wait_playing(child, 41)
    page.set_viewport_size({"width": 1260, "height": 980})
    frame.locator("#library").wait_for()
    assert frame.locator("#list button[aria-current]").inner_text().find("Compose") != -1
    assert not errors, errors
    print("Playback, captions, navigation, sharing and iframe sizes passed")
    page.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("url", help="Local HTTP address of the built player")
    address = parser.parse_args().url.rstrip("/") + "/"
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
        run(browser, address)
        browser.close()
