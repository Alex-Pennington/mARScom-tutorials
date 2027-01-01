# mARScom tutorial player

[Open the live player](https://alex-pennington.github.io/mARScom-tutorials/) · [Check the iframe at three widths](https://alex-pennington.github.io/mARScom-tutorials/embed.html) · [Open the embed directly](https://alex-pennington.github.io/mARScom-tutorials/?embed=1)

GitHub Pages serves the root of the `gh-pages` branch. This draft labels the films “Test version · candidate 11 screens”. Practice uses no radio and no delivery is expected. The public links above continue to serve the previous build until the reviewed changes are published.

The player follows the [demonstrations iframe](https://marscom.app/demonstrations). One iframe includes the playlist, chapter navigation, timed English transcript, captions, playback controls and downloads. It starts paused. Selecting a film or a chapter starts playback. The host does not need JavaScript or copies of the videos.

![Tutorial player in a demonstration-sized frame with the technician, playlist and chapter list](player/preview.png)

## For the website agent

Add the tutorials path to the **existing** frame-src directive on the page that embeds the player. Keep the recordings entry and any other sources already allowed. The policy observed on the demonstrations page allows the recordings path alone.

```http
frame-src https://alex-pennington.github.io/mARScom-recordings/ https://alex-pennington.github.io/mARScom-tutorials/;
```

Keep the other directives and the host’s framing protections intact. Reuse the existing player class and the standalone fallback link.

```html
<iframe id="player" class="marscom-player"
  src="https://alex-pennington.github.io/mARScom-tutorials/?embed=1"
  title="mARScom tutorials" width="100%" height="760"
  loading="lazy" allow="fullscreen; clipboard-write" allowfullscreen></iframe>
<p class="after-player">
  <a class="text-link" href="https://alex-pennington.github.io/mARScom-tutorials/">Open the player on its own page</a>
</p>
```

The example uses a 760 px frame and 680 px at host widths up to 600 px. If the site’s existing stylesheet does not include the class on this route, add the following to the site stylesheet.

```css
.marscom-player { display: block; width: 100%; height: 760px; border: 0; background: #0e1211; }
@media (max-width: 600px) { .marscom-player { height: 680px; } }
```

## Link to a specific tutorial

| Video | Query for the standalone player |
| --- | --- |
| Meet mARScom | `?video=meet` |
| Your First Five Minutes | `?video=first-five` |
| Become an Alpha Tester | `?video=alpha` |

Chapter numbers start at 1 within the selected video. For the **Compose** chapter, use `?video=first-five&chapter=4` on the standalone player. In an HTML iframe source use `?embed=1&amp;video=first-five&amp;chapter=4`. The selected chapter starts when the viewer presses Play. An unknown ID selects the first film. An invalid chapter selects the beginning of that film.

To support host links like the ones on Demonstrations, pass a known video ID and valid chapter number into the frame URL and the standalone link. The anchor `#player` belongs on the host page. **Share** in the player generates both forms for the current address. A link copied from a review server stays on that review server.

## Build and preview from GitHub

From the repository root with Python 3.9+ and ffprobe available, run

```sh
python3 player/build.py
python3 -m http.server 4244 --bind 127.0.0.1 --directory .t/pages
```

- [Standalone player](http://127.0.0.1:4244/)
- [Iframe preview with desktop, tablet and phone widths](http://127.0.0.1:4244/embed.html)
- [Practice walkthrough at Compose](http://127.0.0.1:4244/?video=first-five&chapter=4)

With Chromium and Python Playwright available, run `python3 player/verify.py http://127.0.0.1:4244/` from a second terminal. It checks chapter starts, caption loading, transcript search, sharing, playback and frame sizing. With the player focused, press Space or K to play and pause, M to mute, C for captions, F for fullscreen and the arrow keys to move five seconds.

For approved updates, publish only the static output at the root of `gh-pages`, including `.nojekyll` and excluding the local `.tutorial-build` marker. Pushing to the source branch does not deploy the player. All assets are relative and served from one origin. A host with byte ranges can stream the selected file. Simple servers without range support download the chosen MP4 in full before seeking. No MP4 is requested on initial page load.

## Add a video

1. Commit the finished MP4 and its sibling `english.vtt`. The build reads the MP4 duration and chapter titles and start times with ffprobe. A video without embedded chapters gets a single chapter.
2. Append an object to [player/videos.json](player/videos.json) following the existing examples. Pick a unique, stable lowercase ID with hyphens between words. The ID determines links. List order determines playback order. The path to the MP4 is relative to the repository root.
3. Set the title, series, topic and short summary. Use `context` for the candidate and hardware conditions that apply to this film. Pick `station`, `keys` or `tester` for the artwork. Run the build and check the new entry in both views. The iframe URL does not change.

The controls, mark, embed example and interaction patterns are adapted from [mARScom-recordings at d21a02c](https://github.com/Alex-Pennington/mARScom-recordings/tree/d21a02c8bdfbed7e31831829c85e76f1fddcb307). The illustrations and licensed Barlow type come from the existing T02 and mARScom tutorial assets. The [video notes](prototypes/videos/README.md) describe the practice exercise and its limits.
