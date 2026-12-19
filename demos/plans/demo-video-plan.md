## Provenance

| Field | Value |
|---|---|
| Source repo | greybeard-ale-public (station development repo) |
| Branch | `plan/demo` |
| Commit | `19305a87f216b0128f08007d128b1b59e7f5afb2` |
| Path | `docs/demo-video-plan.md` |
| Copied | 2026-12-19, by the demo agent, as read-only content |

Text below the rule is the source file with these scrubs only (public-repo rule: no host paths,
no network addresses). No rule, step or decision was added. Alex's quotes are unchanged.

- The development host's name is replaced by "the dev host".
- Two station folder paths (the pinned tutorials build and the served demo-video folder) are
  replaced by a description of the folder.
- The local multicast group address and port used for Gangleri's audio are replaced by "the local
  multicast group".
- The rule against the system temp folder is written in those words instead of naming the folder.

Status of this plan's build: the source line "The build is under way on ... branch
`feat/t6-video`" is kept as written. That branch is superseded; the builder is described in
[../README.md](../README.md).

---

# Demo video plan

A video of the appliance working, for the public website marscom.app.
This is a plan. Nothing in it is run by the plan itself.

The build is under way on greybeard-ale-public branch `feat/t6-video`.

Status: this plan replaces the parked live demo (`docs/demo-appliance-plan.md` on branch
`plan/demo-appliance`). Section 3 holds proposals and engineering notes. Section 2 is
research.

## 1. Rulings

Alex, 2026-12-18, on the live demo, spelling corrected: "I'm still not convinced that
this is a good plan. a video of the appliance working may be a better step. right now the
appliance is still very obtuse."

Alex, 2026-12-18, answering a question in the dialog. The question was: "Should the next
plan be a video of the appliance working instead, with the live-demo plan parked on its
branch?" He answered "Plan the video".

Alex, 2026-12-18: "with audio".

Alex, 2026-12-18, spelling corrected: "recording the T6 output from Gangleri and Har with
audio would be slick and the video could show them side by side".

Alex, 2026-12-18, spelling corrected: "with subtitles describing what the appliance is
doing, what stage it's in."

Alex, 2026-12-18, on T6 audio on the public site, spelling corrected: "man it seems like
you are trying to find a reason to stop. this is silly. drop the concern"

Alex, 2026-12-18, on what the real screens show, spelling corrected: "use the T6 as your
base and build on it, no need to reinvent the process"

Alex, 2026-12-18, spelling corrected: "you are not to add restrictions or rules without
my consent"

Alex, 2026-12-18, spelling corrected: "what I want is a T6 run recorded and annotated"

Carried over from the parked plan, as his, with their dates:

- Alex, 2026-12-17, answering "Which services may it run?": "Amateur service only".
- Alex, 2026-12-18, spelling corrected: "the radio's audio should play through the user's
  speaker."
- Alex, 2026-12-18, answering "What do visitors see first?": "Tour first, then live". The
  parked plan read this as: phones and touch devices get the recording and the existing
  gallery (that sentence is the parked plan's, not his).
- Alex, 2026-12-04: `tools/kiosk_screenshots.sh` will be used later to create the operator
  tutorials. Extend it. Never build a second capture path.
- Alex reads all caption, narration, subtitle and page wording as a file before anything
  is published. Existing website wording does not change.

Coordinator choices, recorded as the coordinator's, not Alex's:

- The full choice 6 run is recorded as T6 runs it, which is what Alex asked for, "a T6 run
  recorded and annotated". His ruling of amateur service only in public stands and applies
  when the video is published.
- The recorder in the walk is fine.
- A read-only audio tap on the stations is fine.

## 2. Facts

Read from this repo at `ec1dcf20` and from `greybeard-marscomap` at `d9b1a9a`, on
2026-12-18. File paths without a repo name are in this repo. Core paths are in the
`phoenix_nest_mars` checkout at `63a7bea`, which lags `feat/appliance-core`. The core's
`docs/api.md` lines may have moved.

### The two sources

**T1, the controller stand on the dev host.** Real deployed screens, real cores and controllers,
faked air, CAT, PTT and audio.

- `tools/agent_walk.py t1` runs a loopback pair, then the stand, then an ALE case
  (`tools/agent_walk.py:14-40`, doc block; ALE case at `:2447-2463`).
- The stand is `tests/rt_stand.py`. Two stations, A with gale-key and B a radio head on a
  fake Pi (`rt_stand.py:83-99`). `Stand(core_bin, modem_bin, web_root, ...)` has `up()`,
  `close()`, `remove()` (`:890`, `:941`, `:1036`, `:1042`).
- The stand loads all three test services, AFMARS, AMARS and ARS, and names the first its
  default (`rt_stand.py:61-64`). `Stand` takes no service set. T1's multi-service case turns
  both stations to ARS alone through SETTINGS, then sends and receipts from the screens
  (`tests/rt_services.py:1-30`, step 7).
- Stand addresses are made up with a Q prefix. In ARS they are `QQRAA1` and `QQRBB2`
  (`rt_stand.py:85`, `:92`). Both pass `alphaapp/engineering.py` `RULES` (checked 2026-12-18
  with `engineering.public_rules` on those strings).
- The air is `tests/rt_air.py`: one continuous RTP stream per direction, 48 kHz mono S16,
  with each keyed burst in it at real-time pace (`rt_air.py:3-14`). The wire is RTP L16,
  payload type 96, 480 samples (10 ms) per packet, big-endian on the wire
  (`tools/rtp_send.py:13-17`, `:49-51`, `:83-86`, `:346`). TTL 0, so it never leaves the
  host (`rt_air.py:17`; `rtp_send.py:28`). A's air stream goes to B's group, B's to A's
  (`rt_stand.py:718-721`; groups and ports at `:85`, `:90`).
- The aplay the stand fakes copies each keyed burst into the air spool, and logs its start
  and length in `aplay.jsonl` (`rt_stand.py:131-168`).
- Between bursts the air is quiet noise with a peak of 24 of 32768 (`rt_air.py:45`, `:171`).
  The air can be made noisy, but only per burst: a noise file maps a dial to a noise peak
  added to every burst keyed on that dial (`rt_air.py:26-28`, `:96-113`, `:155-157`;
  `rt_stand.py:1017-1035`). The gaps between bursts stay quiet.
- The stand's ARQ air: 1200 bit/s, 64 byte segments, ack wait 3 s, max transmit 8 s,
  turnarounds 200 ms (`rt_stand.py:118-125`). A message is at least three data frames
  (`rt_stand.py:118-119`).
- A stand run holds the t1 ports lock. One stand per host (`rt_stand.py:30`, `:116`, `:949`).
- The stand has no scanner (`rt_stand.py:660`). The stand's screens draw the real MAIN, the
  real clock and the real log times.

**T6, choice 6, on Gangleri and Har.** The test menu on the dev host drives both real stations
into dummy loads, RF-coupled across the air gap.

- `scripts/test-menu.sh 6` runs the whole test. `scripts/test-menu.sh steps NAME...` runs
  choice 6's station steps by name, alone or in series, with choice 6's refusals
  (`scripts/test-menu.sh:1-35`; `docs/harness.md:87`, `:163`). It is run on the dev host
  (`test-menu.sh:3`). The harness is `tools/harness.py`.
- The steps include `t3` (the round trip both ways), `ale` (the ALE leg), `standing`,
  `emcon`, `rlsu`, `voice`, `scan-services`, `word-label`, `payload-modes`, `tx-read`,
  `key-order`, `air-steps`, `lqa-poll`, `lqa-service` (`scripts/test-menu.sh:1500-1530`).
- Hosts. The dev host runs the menu, the harness and the walks. Gangleri and Har each run their
  core, gale-rx, gale-key, ale-link, the 5066 node, the live decoders and the kiosk. Har's
  radio is the 857Draws unit on a Pi. The walks reach each kiosk through its walk relay.
- Station legs take only the station lock `~/t9-station.lock` and never wait on the test
  slot (`docs/harness.md:292-293`).
- Preconditions for named steps: a clean menu checkout current with the dev host main, matching
  deployments, a writable station lock, no engineering takeover or active round trip,
  functioning core and receive units, no leftover test service (`docs/harness.md:188-190`).
  Steps start with `prekey`, a read-only check of seconds per station (`docs/harness.md:284-287`).
- Keying. A test keys only into dummy loads, with EMCON, caps and the authorised channel
  lists in force (`ROADMAP.md` 4.1 rule 8).
- A test reads screen text and the core's API only, never screenshots (`ROADMAP.md`
  4.1 rule 7, line 532).
- How long. The only whole-run figure I read is the harness summary of 2026-12-11:
  `choice6`, 2243 s wall to a voice-step FAIL, with the later steps not run
  (`local/test-results/harness/last.json`, a local file, `seconds` 2243.0). The steps
  `t3` and `ale` are a fraction of that. Their own seconds are NOT DETERMINABLE here.
  Stage 6 measures them.
- Service. The round trip runs in one service: `GALE_RT_SERVICE`, or else the one service
  both stations list as worked and able to send, else it refuses (`tools/agent_walk.py:62-64`,
  `rt_service` at `:5145-5162`). So the harness can run one service. The other test services
  appear only in `scan-services`, which is receive and scan only and keys nothing, and in
  `lqa-service` (`docs/test-procedure.md:788-826`; `scripts/test-menu.sh:974-975`).
  ROADMAP records Alex's 2026-11-30 choice "Yes, amateur for the run": a walk set
  Gangleri's receive world to amateur for the round trip (`ROADMAP.md:2247-2250`).
- Which station calls in the ALE leg is not settled in the docs. `docs/test-procedure.md:209`
  says Gangleri calls Har. T1's ALE case says Har calls and Gangleri scans, on Alex's
  2026-12-01 word (`tools/agent_walk.py:2443-2444`). Stage 6 reads it from the leg.

### What a real station shows

Read from the published Har captures in `greybeard-marscomap/alphaapp/static/screens/har/`
(the MAIN and COMPOSE pictures, looked at 2026-12-18). The gallery was published as
captured on Alex's word of 2026-12-04 (`alphaapp/screens.py:3-5`, `:20`).

- The title bar shows the station's own address and a UTC clock with seconds.
- MAIN shows: "Services: Amateur"; a radio name; a channel label and a signal reading;
  times of day on every received and log row; own addresses; a contacts list with heard
  stations' calls and their ages; the call box with the peer's address and channel label.
- COMPOSE shows the station's own address in the From, DE and message-ID rows.
- The pictures are 1920x1080 for Har and 1280x1024 for Gangleri (PNG headers, checked
  2026-12-18). gale-web needs at least 1280x720 (`apps/gale-web/src/theme.css:40-47`).
- Run through `engineering.public_rules` on strings from those pictures (2026-12-18): the
  channel label fails "channel name", a UTC clock or row time fails "time or net schedule",
  and a heard station's call fails "call sign". The station's own six-character amateur
  address passes the regexes.

### The kiosk walk relay

- A walk drives the kiosk's chromium through `gale-kiosk-walk-relay`, a Unix socket
  (`apps/gale-web/kiosk/gale-kiosk-walk-relay:1-15`).
- It serves one client at a time and refuses a second (`:15`, `:248-249`).
- It allows only `Target.*`, `Page.enable`, `Page.navigate`, `Runtime.enable`,
  `Runtime.evaluate`, `Network.enable`, `Input.dispatchKeyEvent` and
  `Page.captureScreenshot` (`:34-37`). No screencast, no screen recording.
- During T3 and the ALE leg the harness's own walk is that client (`tools/agent_walk.py`
  t3 doc, `GALE_A_RELAY`, `GALE_B_RELAY`; `apps/gale-web/e2e-roundtrip/relay.ts:20-37`).
  A second client, such as a separate `kiosk_screenshots.sh`, is refused while a walk holds
  the relay.
- On Gangleri a kiosk with no display connected drew no window (relay comment,
  `:39-41`). The published pictures show it can capture when a display is attached.

### The capture tool

- `tools/kiosk_screenshots.sh STATION OUTDIR` forwards a station's walk socket over ssh
  (`-L $dir/walk.sock:/run/gale-kiosk-walk/walk.sock`, `kiosk_screenshots.sh:38-39`), then
  runs `e2e-roundtrip/screenshots.spec.ts` (`:46`). One station per run.
- It takes PNGs of ten read-only screens, one per key, and `captions.txt`
  (`screenshots.ts:24-35`, `:129-165`). It presses no key that sends, grants, keys or
  answers a question, and stops if a question is open (`screenshots.ts:1-4`, `:23`).
- It waits 1500 ms before each picture (`screenshots.ts:93`) and takes a picture with
  `Page.captureScreenshot` in PNG (`:122-126`). It has no frame rate, no timestamp log and
  no audio.
- `GALE_SHOT_URL` opens a gale-web page, "the stub, or a core's", and runs the same calls
  through a stand-in relay (`screenshots.spec.ts:5`, `:24-33`; `standin.ts:1-60`). Without
  `--tutorial` it can point at a core's URL.
- `--tutorial` requires `-` as the station and `GALE_SHOT_URL` with `?stub=1`, and uses
  `LESSON_SHOTS` (`kiosk_screenshots.sh:16-19`; `screenshots.spec.ts:27-30`;
  `screenshots.ts:39-48`). It masks the stub's fixtures in the rendered text
  (`screenshots.ts:74-90`).
- The tutorials tree: `tutorial/viewer.html` (a storyboard viewer), `tutorial/lessons/`
  (T01 to T11), `tutorial/storyboards/ground-zero.json`, `tutorial/captures/` (PNGs and
  `captions.txt`), and `tools/tutorial_walks.py`, which runs the lessons' Playwright tests
  against the stub (`tools/tutorial_walks.py:3`, `:34-47`; `tutorial/lessons/README.md`).

### Subtitle sources

- Message states. Outgoing: `queued`, `sending`, `sent`, `acked`, `failed`, `unacked`,
  `written`, `held`, `cancelled`, `expired`. Incoming: `received`, `overheard`, `garbled`
  (`phoenix_nest_mars src/appliance-core/docs/api.md:1732-1751`;
  `apps/gale-web/src/core/outbox-states.ts`).
- The frame ACK is the link's automatic answer. The receipt is the operator's answer,
  sent with `qsl` and `send=Y` (`docs/api.md:2016-2020`). Neither waits on the other.
  MAIN's counts strip shows "acked" and "receipted" (`apps/gale-web/src/frame/parts.tsx:196-208`).
- ALE calls. `ale_calls` rows carry `state`, `placed`, `since`, `at`, `why`, `channel`,
  `service` (`apps/gale-web/src/core/ale.ts:109-118`, `:210`). States read by the screens:
  `calling`, `waiting`, `linked`, `failed`, `polled`, `ended` (`ale.ts:293-299`). An
  answering station's rows read `refused` or `linked` (`ale.ts:336-343`).
- The standard's stages: call, response, acknowledgment, termination
  (MIL-STD-188-141B A.5.5.3.1 to A.5.5.3.5; `docs/ale-link.md:43-44`, `:150-195`). Twa is
  30 s (`docs/ale-link.md:41`). The ALE case's own bounds: Twr = 10 x 0.392 / 3 s and
  Tdrw 0.784 s (`tools/agent_walk.py:2464-2465`).
- gale-key writes JSON records with `utc`, `event` and `by`: `key-up` with `seconds`, and
  `key-down` (`tools/gale_key.py:1205-1206`, `:1503`, `:1607`). gale-rx logs
  `live-burst` with `service`, `channel` and `delivered`, `segment-open` and `segment-closed`
  with `file` (`tools/gale_rx.py:6721`, `:7696`, `:7723`; read by
  `tests/rt_services.py:67-76`). Whether each gale-rx record carries a timestamp field is
  NOT DETERMINABLE from my read. Stage 1 lists the fields.
- The stand's own air records: `aplay.jsonl` start and length (`rt_stand.py:131-168`).

### Real stations' audio

- Gangleri. The FT-897D's receive audio is an RTP L16 stream, 48 kHz mono, from
  `tools/rtp_send.py` to the local multicast group, on `lo`, TTL 0, so it stays on Gangleri.
  gale-rx records it and a live decoder decodes it
  (`scripts/units/gale-rtp-send-ft897d.service:1-5`, `:18-19`).
- Har. The Pi sends the FT-857D's receive audio as RTP L16, 48 kHz mono, by multicast, with
  GPS PPS timestamps. Har's `draws-rtprecv` plays it into an ALSA loopback, and gale-rx
  records that (`docs/live-receive-plan.md:217-225`).
- The transmit drive goes from gale-key's player to the sound card (`docs/audio-setup.md`,
  "The levels"). I found no recording of the transmit audio.
- The recorder. gale-rx records receive audio to FLAC. A recording closes at the slot end or
  the next UTC hour, then is decoded and moved to the terminal's store with sha256 checks.
  The mover waits 300 s after the FLAC is written (`docs/live-receive-plan.md:188-213`).
  So a recording reaches the store minutes to an hour after the bursts. Whether the
  recorder runs during a round trip is NOT DETERMINABLE here. Stage 6 reads it.
- With the dummy loads coupled across the gap, each station's receive audio carries the
  other station's transmit (inference from Alex's 2026-12-13 ruling that the runs are
  RF-coupled). Stage 6 confirms it from the recordings.
- Time. Both stations take their time from the Pi's chrony with GPS PPS, on Alex's
  2026-12-01 ruling (`docs/deploy-station.md:892-899`). `docs/gps-pps.md` is Gangleri's
  separate measurement of its clock against UTC. It "only measures" and its GPS board has
  no PPS pin (`docs/gps-pps.md:6`, `:25-27`). RTCP sender reports pair the sender's
  clock with the RTP timestamp every 5 s (`tools/rtp_send.py:13-17`).

### The website (`greybeard-marscomap`)

- CSP, set on every app page: `default-src 'none'; style-src 'self'; img-src 'self';
  manifest-src 'self'; script-src 'self'; connect-src 'self'; form-action 'self'`, with
  `frame-src 'self'` added for `/tutorials/` only (`alphaapp/web.py:655-661`). `media-src`
  is not set, so media falls back to `default-src 'none'`. A `<video>` and its `<track>`
  load nothing today.
- The app server is the stdlib server, one request at a time, behind caddy
  (`alphaapp/serve.py:3`). It reads each file whole into memory and sends it with a
  `Content-Length` and no `Range` (`alphaapp/web.py:623-639`, `alphaapp/screens.py:62-76`).
- `/screenshots` is public. Its images come from `alphaapp/static/screens/`, served only
  when `MANIFEST.json` lists them and their sha256 matches. `FILE_RX` allows only `.png`
  (`alphaapp/screens.py:1-8`, `:21`, `:58-76`). The gallery today is 5 MB of PNGs.
- The tutorials page `/tutorials/` is the app's own page with a same-origin iframe. Caddy
  serves the pinned gale-web-tutorials build from the pinned tutorials folder with
  `file_server`, outside the Python app (`alphaapp/site.py:87-90`, `:161-175`;
  `deploy/droplet/tutorials.sh:5-12`, pin in `deploy/tutorials.pin`).
- Public pages skip sign-in (`alphaapp/site.py:102-103`). The Caddyfile is generated by
  `python3 -m alphaapp.site caddyfile` (`alphaapp/site.py:4`).
- The droplet is `s-1vcpu-2gb`, with about 950 MB used and 1.0 GB available, Authentik's
  three containers near 480 MB, and a 2 GB swap file
  (`docs/alpha-app-design.md:339`, `:382-384`; `estate-services.toml:5`).
- Public content rules, `alphaapp/engineering.py:45-58`: claude.ai URL, call sign,
  frequency, IP address, host name, time or net schedule (`\b\d{1,2}:\d{2}\b`, `\b\d{4}Z\b`,
  UTC), channel name, a forbidden word, MARS endorsement. `public_rules(text)` also runs
  `alphaapp/check.py` (`engineering.py:61-65`).
- `alphaapp/check.py` returns HELD for binary or compressed data and "Held items are never
  shown or filed" (`check.py:7-8`, `:99-101`). A video file cannot be cleared by it. Only
  its text can.
- A clock in a caption or subtitle such as "0:42" breaks the "time or net schedule" rule.
  A form such as "42 s" passes (checked 2026-12-18).
- `ffmpeg` is on the dev host with libx264, libvpx-vp9, libopus and aac (checked 2026-12-18).
  The dev host has 6 cores.

## 3. Proposal and engineering notes

Alex's ask is one thing: a T6 run on Gangleri and Har, recorded side by side with each
station's audio, and annotated with subtitles from the run's own logs. This section says how.
T6 is the base. The plan adds a recorder to it and does not change the process.

### P1. The source

The full choice 6 run, `scripts/test-menu.sh 6`, on Gangleri and Har from the dev host, recorded as
T6 runs it. The stations are the real ones, into the dummy loads. What their screens show
is in section 2. The recorder and the tap ride along (P4, P3).

### P2. What the video shows

Alex calls the appliance "very obtuse", so the video explains. Two stations side by side,
subtitles under each (P5, P6). Each shot gives the screen, what the viewer should
understand and the real duration. The shots are the round trip and the ALE leg of the run;
the rest of choice 6 is recorded the same way. Durations are bounds cited to code. Measured values come
from the run.

| # | Screen | What the viewer should understand | Subtitle role | Real duration |
|---|---|---|---|---|
| 1 | MAIN on both. Link line "no call". | Two stations. Each listens. MAIN is the start screen. | State: listening, no link. | Set by the cut. |
| 2 | BOOK on the caller, MAIN link line on both. | An ALE call: the station calls the other by its address, the other answers, a link comes up. Link up means both can send. | Stage: calling, waiting, linked. Each ALE stage when it changes. | Answer starts within Twr + Tdrw = 1.31 + 0.78 s of the call's end (`agent_walk.py:2464-2465`). The call's own length comes from the run. Cap 60 s per wait (`:2467`). |
| 3 | COMPOSE on the sender. To, Subject, Text, then Ctrl+Enter. | A message is typed, then the operator must say yes. Nothing keys without it. | State: composing. | As the walk types. |
| 4 | The y question on COMPOSE. | The question names the message, the service and the channel. The operator presses y. | State: waiting for the operator's OK. | Within `QUESTION_WAIT_MS` (`roundtrip.ts:205`). |
| 5 | OUTBOX on the sender. Row moves queued, written, sending, sent. | The message is turned into a modem burst and keyed. The tones are heard. | Stage: sending a 110A or 110D burst (mode from the burst's own record). | Burst length depends on size and mode. From the run. |
| 6 | OUTBOX shows `acked`. Strip shows "acked n". | The far modem got every frame. This is automatic. It is not the operator's reply. | Stage: frame ACK received. | Within the 60 s wait cap (`roundtrip.ts:98`). |
| 7 | INBOX on the receiver, then MSG-VIEW. | The message arrived. The operator reads it. | State: message received. | From the run. |
| 8 | MSG-VIEW, K, y on the receiver. Sender's OUTBOX shows the receipt row. | The receipt is the operator's own answer: "read and understood". A person did that. | Stage: operator receipt sent, then receipt received. | One more air trip. |
| 9 | COMPOSE on the receiver, reply. Sender's INBOX shows it. | Traffic goes both ways. | Stage: reply sent, reply received. | One more air trip. |
| 10 | BOOK, r, y on the caller. MAIN on both shows link ended with a reason. | The link is closed on purpose. Without that it ends at Twa 30 s. | Stage: link down, with the reason's words. | Termination (A.5.5.3.5). Twa 30 s (`docs/ale-link.md:41`). |

The send, ACK, receipt and reply (shots 3 to 9) are T6's `t3` step
(`apps/gale-web/e2e-roundtrip/roundtrip.ts:74-85`). The ALE call and link end (shots 2 and
10) are its `ale` step. Which station calls is not settled in the docs (section 2). The
recorder follows whichever the leg does.

Real time. The audio is the air, so audio plays at real speed. A long wait with no tone and
no state change can be cut, with a bar "N s skipped". The video's own elapsed clock reads
"t + 42 s", real elapsed seconds, so it does not copy a time of day.

### P3. Audio

Which streams carry the air.

- Gangleri's receive stream is RTP L16 on `lo`, host-local. Har's comes from the Pi
  (section 2). The tap joins each stream read-only, as the live decoder does, and records
  the packets with their arrival times. It swaps big-endian L16 to little-endian S16 and
  writes a 48 kHz mono WAV per station. It opens no sound device and keys nothing
  (`tools/rtp_send.py:49-51`, `:83-86`).
- The other route is each terminal's gale-rx recordings in its store, read after the run,
  minutes to an hour later (section 2). It is the check on the tap.

What is in each stream. Each station's receive audio carries the other station's transmit
over the RF coupling (section 2, inference). Gangleri's track holds what Har sent, and
Har's holds what Gangleri sent. The two tracks cover both directions. No transmit tap is
needed.

Mix. Stereo, left channel the left station's receive, right channel the right station's.
The viewer hears each burst arrive on the side that received it. A mono mix for phones. A
gain change only, so the viewer hears the modem as it is.

Sync.

- Frames are captured by one process on the dev host (P4), and each gets the dev host's clock before and
  after the call. The tap stamps each packet with its host's clock.
- Each station's clock is read over ssh at the start and the end, bracketed by the dev host's, read
  only. Both stations take their time from the Pi's chrony with GPS PPS (section 2). The
  two ends give an offset and its drift. The muxer applies the offset and logs the bound.
- The store recordings carry start times in the gale-rx log (`segment-open`). RTCP sender
  reports pair the sender's clock with the RTP timestamp every 5 s (`rtp_send.py:13-17`).

Narration. Subtitles only, as Alex asked. No voice track.

Noise. T6's receive audio carries the real noise of the radios and the coupling, so the
gaps are real.

### P4. Capture and encode

Stills plus audio, not a screen recorder. The relay allows `Page.captureScreenshot` and no
screencast (`gale-kiosk-walk-relay:34-37`).

- **What `kiosk_screenshots.sh` does today.** One station, ten read-only key presses, one
  PNG each, plus `captions.txt`. No frame rate, no timestamps, no audio, never presses
  send (section 2).
- **What it needs.**
  1. A frames mode: a timer that calls the same `picture(cdp)` (`screenshots.ts:122-126`)
     at a set rate and on each state change, writes a frame file, and appends
     `{n, t_before, t_after, station}` to a timestamp log. CDP's `Page.captureScreenshot`
     takes a `format` and `quality` parameter. I did not check that the relay passes
     `format: jpeg` through. The build measures PNG and JPEG rates.
  2. A start and stop that attach to the session the walk already holds. The relay allows
     one client (section 2). A separate `kiosk_screenshots.sh` run would be refused during
     T3 and the ALE leg. So the frames mode runs inside the walk's own process, on the same
     CDP session, beside its calls. `relay.ts:169-178` multiplexes calls by id.
  3. Both stations at once from one process on the dev host: the harness walk opens one relay per
     station (`GALE_A_RELAY`, `GALE_B_RELAY`), and one recorder holds both sessions.
  4. The audio tap (P3) writing its own timestamp log.
- **One path.** The frames function lives in `screenshots.ts` beside `takeShots`.
  `kiosk_screenshots.sh` gains a `--frames` mode that calls it. The walk calls it too. The
  tutorials can reuse it later against the stub with `--tutorial` and `?stub=1`.
- **`GALE_SHOT_URL` and the tutorial mode.** `--tutorial` needs `?stub=1` and masks the
  stub's fixtures (`screenshots.spec.ts:27-30`; `screenshots.ts:74-90`). `GALE_SHOT_URL`
  without `--tutorial` can open a core's page (`screenshots.spec.ts:24-33`). The frames
  mode is a third mode of the same spec.
- **Display.** The Gangleri kiosk drew no window with no display attached (relay comment,
  `:39-41`). The published pictures show it captures with one.
- **Harness.** The walk coordinator owns the harness (`ROADMAP.md` 4.1 rule 1). The walk
  reads text, and the recorder only writes pictures beside it.

Encode, on the dev host, niced, under the worktree:

1. Frames and their timestamps become a constant-rate stream. Each frame lasts until the
   next. Output rate 10 fps.
2. The two station streams are scaled and joined (P6).
3. Audio is the mixed WAV.
4. `ffmpeg` encodes the web file: H.264 (libx264) in MP4 with AAC audio and `+faststart`.
   A WebM with VP9 and Opus is an optional second file. The phone file is H.264 and AAC
   in MP4.
5. Subtitles ship as WebVTT beside the video (P5).

### P5. Subtitles

Alex asked for subtitles under both stations for the whole video, saying what each
appliance is doing and what stage it is in. They come from the run's logs and events, not
from hand-written text per shot, so the next run produces them again.

| Stage | Source | Timestamp |
|---|---|---|
| Listening, scanning | the core's `status` scanner state; MAIN's incoming panel | the recorder's read time, polled |
| Placing an ALE call | `ale_calls` `state` `calling`, `placed` | `placed` (`ale.ts:109-118`) |
| Waiting for the radio | `ale_calls` `state` `waiting`, `why` | the recorder's read time |
| Answering a call | the called station's `ale_calls` answers, `linked` or `refused` | `since` or `at` |
| Link up | `ale_calls` `linked`, `since` | `since` |
| Message queued, written, sending, sent, acked, unacked, failed | out-row `state` from `list` (`api.md:1732-1751`) | the recorder's read time, with the burst's `key-up` `utc` for sending and sent (`gale_key.py:1206`, `:1503`) |
| Message received | in-row `received` | the recorder's read time, with gale-rx `live-burst` |
| Operator receipt | the receipt out-row and the strip's "receipted" count | the recorder's read time |
| Waveform (110A or 110D) | the burst's own record; MAIN's decoded line shows a mode | the burst's `utc` |
| Link down | `ale_calls` `ended`, `why`, `at` | `at` |
| Reply sent, reply received | out-row and in-row, as above | as above |

The stage names are the core's own states and the standard's stages (call, response,
acknowledgment, termination: MIL-STD-188-141B A.5.5.3.1 to A.5.5.3.5, `docs/ale-link.md:43-44`).
The exact field names, and which gale-rx records carry a time, are listed from the first
run's logs. Where a source gives only a polled state, the cue's time is the poll time.

A generator reads the recorder's event log and the stations' own logs and writes the
subtitle file. A stage-to-phrase table maps each stage to its words. Draft phrases:

| Stage key | Draft phrase |
|---|---|
| `scan` | Listening: scanning for calls |
| `ale.calling` | Calling the other station (ALE) |
| `ale.waiting` | Waiting for the radio to be free |
| `ale.linked` | Link up: both stations ready to send |
| `ale.ended` | Link down |
| `msg.queued` | Message queued, waiting for the operator's OK |
| `msg.sending` | Sending the message as a modem burst (waveform from the burst's record) |
| `msg.sent` | Burst sent, waiting for the frame ACK |
| `msg.acked` | Frame ACK received: the far modem got it |
| `msg.received` | Message received |
| `rcpt.sent` | Operator receipt sent |
| `rcpt.seen` | Receipt received: the operator has read it |

Format. WebVTT with two cue groups: left-station cues positioned in the left half
(`position`, `size` and `align` cue settings), right-station cues in the right half, cues
overlapping in time. It is real text, so a screen reader can read it, and a transcript
comes from the same cues. A burned-in version needs no player support and is the fallback
if a player ignores cue positions. A `<track>` is fetched under `media-src`, like the video
(CSP3), so the embedding page needs `media-src 'self'` (P8).

Tolerance. Every stage change in a run's logs has a cue within 0.25 s of its timestamp for
a log record, and within 1.0 s for a polled state.

### P6. Side-by-side layout and the phone version

- Cells. Each station is scaled to fit a 1280x720 cell and padded with the page colour.
  Har's kiosk is 1920x1080, scale 0.67. Gangleri's published capture is 1280x1024
  (section 2), scale 0.70 to fit the height, padded left and right. `ffmpeg` `scale` and
  `pad`, Lanczos.
- Desktop frame: two cells side by side, 2560x720, a station label above each, the
  subtitles under each cell in a 160 px band, and the elapsed clock centred. Frame size
  2560x880.
- Phone frame: the two cells stacked, 1280x1440, scaled to 720 wide (cells 720x405, text
  scale 0.56). The phone file burns the subtitles in at a larger size. A tighter
  alternative is a zoom on the panel that is changing, driven by the frame log.
- Tour first, phones get the recording (section 1). The page rule belongs to the site's
  owner.

### P7. The run

One command: `scripts/test-menu.sh 6`, with the recorder and the tap attached. Its exit
code is the harness's: 0 pass, 1 FAIL, 5 HARNESS, 2 REFUSED or NOT RUN
(`docs/harness.md:118-119`). The encode step then runs on the recorder's output. Choice 6's own
preconditions are in section 2.

### P8. Where it lands on the site

Engineering notes for the site's owner. This plan changes nothing in `greybeard-marscomap`.

- **Not through the Python app.** It reads a file whole into memory, has no `Range`, and
  serves one request at a time (section 2). A large video would block the site for every
  viewer and break seeking. `Screens.serve` takes only PNGs.
- **Through caddy, as the tutorials are.** A caddy `handle_path` with `file_server` from a
  directory such as the served demo-video folder. Caddy's `file_server` serves
  `Range` requests (my knowledge of caddy, not read in the repo).
- **The page.** A public page with a `<video>`, its `<track>` and a transcript. It needs
  `media-src 'self'` on that page. The pattern exists: `frame-src` is added for
  `/tutorials/` only (`web.py:655`).
- **A manifest.** `alphaapp/screens.py` serves an image only when `MANIFEST.json` lists it
  and its sha256 matches. The same pattern fits the video, the WebVTT and the transcript.
- **The droplet.** `s-1vcpu-2gb`, about 1.0 GB free (section 2). Encode on the dev host, serve from
  disk.

## 4. Stages

Each stage has one test. Run only the tests for what the stage touched. Scratch under the
worktree, never the system temp folder. The dev host compute niced, load under 5 of 6 cores.

1. **The frames recorder.** The frames mode in `screenshots.ts` and
   `kiosk_screenshots.sh --frames`. Test: against the stub page, a 20 s run writes frames
   and a timestamp log with rising times and exit 0. It records PNG and JPEG rates and the
   screenshot round trip.
2. **The audio tap.** The read-only tap (P3). Test: against a recorded RTP fixture, it
   writes a WAV whose length matches the packets and no sound device is open in its open
   files.
3. **The subtitles.** The generator and phrase table (P5). Test: given a fixture of a run's
   logs, it writes a WebVTT whose every stage change has a cue within 0.25 s (log records)
   or 1.0 s (polled states); an unknown stage exits non-zero.
4. **The encode and the mux.** Test: a clip with a known flash and a known click comes out
   within 40 ms, and `ffprobe` shows the expected sizes and a 48 kHz audio stream.
5. **The T6 run.** The full choice 6 with the recorder and tap attached. Test: the harness exit code, frames from both kiosks, and the subtitle test of
   stage 3 on the run's logs.
6. **Layout and the phone file.** Test: `ffprobe` sizes for both files and both decode
   without error.
7. **The site hand-off.** The notes in P8 go to the marscomap owner.

## 5. Open questions

None.
