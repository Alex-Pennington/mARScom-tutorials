> **PARKED.** Alex answered "Plan only for now" to "create the droplet and start stage 1 now?"
> The live interactive demo is not being built. No droplet exists. Nothing below is scheduled.
> The recorded T6 video is the current demo path: see [demo-video-plan.md](demo-video-plan.md).

## Provenance

| Field | Value |
|---|---|
| Source repo | greybeard-ale-public (station development repo) |
| Branch | `plan/demo` |
| Commit | `19305a87f216b0128f08007d128b1b59e7f5afb2` |
| Path | `docs/demo-appliance-plan.md` |
| Copied | 2026-12-19, by the demo agent, as read-only content |

Text below the rule is the source file with these scrubs only (public-repo rule: no host paths,
no network addresses). No rule, step or decision was added. Alex's quotes are unchanged.

- The development host's name is replaced by "the dev host" at every occurrence. One occurrence sits
  inside the question text Tyr put to Alex ("... moves from the dev host (demo now) to its own
  droplet ..."); that is the question's wording, not Alex's answer, and his answers are unchanged.
- The remote ref for the dev host's `feat/appliance-core` branch is written "the dev-host remote's
  `feat/appliance-core`".
- The station data-store mount path is replaced by "the station data store".

---

# Demo appliance plan

A public demo of the appliance on the website marscom.app, using the real appliance.
This is a plan. Nothing here is built, deployed or started.

Status: this plan is parked. Alex is not convinced it is the right step, and no droplet
is created. He answered "Plan only for now" to "create the droplet and start stage 1 now?"

## 1. Ruling

Alex, 2026-12-17: "B simulated air with another appliance connected headless loopback (tbd)".

Alex, 2026-12-17, answering questions in the dialog. The options were numbered.

- Host. Option 1 was a new droplet. Option 2 was the dev host behind a tunnel. He picked
  "New droplet", with the note: "2 today as a demo, 1 when we go live". The note, and
  the dev host behind a tunnel, are SUPERSEDED by the 2026-12-18 ruling below. Kept as the record.
  Superseded plan text, kept as the record: the stand, driver, proxy and demo build ran on
  the dev host and the site droplet's caddy proxied over a tunnel, with no new spend. The stand's
  ports and RTP groups collide with a T1 run on the dev host, so the demo needed its own port
  range, group range and unit tag. The dev host ran the demo niced, under its load limit. The
  start check had to find out whether the dev host has a real serial or capture device, and if so
  the demo waited for Alex's decision. The demo was up while the dev host and the tunnel were. A
  tunnel address sat in the one config file, and the dev host and droplet configs were one
  file with host-specific values.
- Visitors: "open station we wipe or cleanup".
- Partner, first answer. Option 1 was two cores over T1 air. Option 2 was one core in
  `--loopback-pair`. He picked "One core, loopback pair", with the note: "2 but describe
  what the user sees." SUPERSEDED by the ALE answer below. Kept as the record.
- ALE on the loopback pair. The options were: accept, messages only / two cores over T1
  air / pair now, ALE later. He picked "Two cores over T1 air", replacing the pick above.
- Radio-side screens. The question was whether they stay reachable or the demo build hides
  them. He picked "Leave them as they are". No demo-only hiding.
- Partner reply. The question was whether the partner sends a canned reply message as well
  as the receipt. He picked "Add a canned reply", sent by a small driver.
- Services. The question was: "Which services may it run? Two of the three test services
  carry MARS names, which every visitor would see on screen." The options were: amateur
  service only / all three test services. He picked "Amateur service only".

Alex, 2026-12-18, answering two questions from the web-design review of this plan.

- First view. The question was "What do visitors see first?" The options were: tour
  first, then live / live station first. He picked "Tour first, then live". The demo
  page opens with a guided tour or short recording (send, watch it go, receipt, reply,
  with a real-time clock), then offers "try the live station". Phones and touch devices
  get the recording and the existing gallery, not the live kiosk. gale-web's
  `theme.css:44-47` pins a minimum width of 1280 px with overflow hidden.
- Guide panel. The question was "Should the demo page carry a guide panel beside the
  app?" The options were: add the guide panel / no panel. He picked "Add the guide
  panel". It sits beside the app on the demo page, outside gale-web, and the real screens
  stay as on the appliance. It shows the three steps, the partner's demo address and the
  keys to press (Ctrl+Enter, then y), and narrates each state change (queued, sent,
  acked, receipt, reply) with its expected wait. Alex sees all panel and tour wording as
  a file before go-live.

Alex, 2026-12-18, answering the packaging question. The question was: "How is the demo
packaged so it moves from the dev host (demo now) to its own droplet (go-live)?" The options were:
Docker with systemd inside / Docker with a simple process manager / a setup script on a
fresh host (extending `tools/remote_t1_host.sh`) / droplet snapshot (build on a droplet,
snapshot it, make the go-live droplet from that snapshot, as marscom.app's droplet was
made). He picked "Droplet snapshot".

Alex, 2026-12-18, in his words, spelling corrected: "let's just build right on the
droplet". This supersedes the host note "2 today as a demo, 1 when we go live". The dev host
behind a tunnel is dropped. The snapshot ruling above stands.

Alex, 2026-12-18, answering the size question. The question was "What size is the demo
droplet?" The options were: 4 CPU / 8 GB, and 2 CPU / 4 GB. His answer, spelling
corrected: "2 but I'm still not convinced that this is a good plan. a video of the
appliance working may be a better step. right now the appliance is still very obtuse."

Alex, 2026-12-18, in his words, spelling corrected: "the radio's audio should play
through the user's speaker."

Coordinator choices, not rulings:

- Route, from the build-on-the-droplet ruling and the snapshot ruling. The demo is built
  and developed on its own droplet from stage 1. The droplet is a dev box for the demo
  until go-live. It is snapshotted once the demo passes, and every rebuild, resize or
  recovery starts from a snapshot. The dev host runs none of the demo. No Docker.

- The demo lives on its own subdomain, not on a path of marscom.app.
- The wipe runs after 10 minutes idle, with a 60-minute hard limit. Stage 5 may tune it.
  It never fires while a connected visitor has a message in flight: it waits until that
  message is final or a grace limit passes. The page shows the countdown up front.
- The canned-reply driver sends the receipt as the partner's stand-in operator, through
  the standard operator receipt path (`qsl`). A human at that station would do the same,
  so it is not a shortcut to the standards.
- Go-live gate: the publish stage requires the measured send-to-reply time and the text
  walk of the first screen. If MAIN opens reading "not running" or "not connected", the
  link stays off the site until that is answered. If send-to-reply takes minutes, the
  guide panel says so before the visitor sends.

## 2. Facts

Core facts were read from the dev-host remote's `feat/appliance-core` at 34272b7 (2026-12-17), with
`git show`. The `phoenix_nest_mars` checkout lags at 63a7bea. Core paths are under
`src/appliance-core`. Site paths are under `greybeard-marscomap`. Other paths are in
this repo.

### gale-web

- The core address is a constant: the loopback address, port 4101, path `/ws`
  (`apps/gale-web/src/core/client.ts:10`).
- The CSP pins it in `connect-src` beside `'self'` (`apps/gale-web/vite.config.ts:26`).
- The offline check pins exactly that one ws address and allows no other ws or wss
  (`apps/gale-web/scripts/check-offline.mjs:12`).
- The stub core is for dev builds only: `?stub=1` works only when `import.meta.env.DEV`
  (`apps/gale-web/src/core/connect.ts:11`).
- The client retries every 2 s while down (`src/core/client.ts:13-14`).
- Station A's web port on the stand is 4101 and B's is 4102 (`tests/rt_stand.py:80-96`).
- The page body is at least 1280 by 720 px, with overflow hidden
  (`apps/gale-web/src/theme.css:40-47`).
- `tools/kiosk_screenshots.sh` takes PNG pictures and a `captions.txt` of a station's
  kiosk screens for the public site, by `Page.captureScreenshot` through the walk
  relay (`kiosk_screenshots.sh:1-12`). With `--tutorial` it takes them from a stub at
  `GALE_SHOT_URL` (`:16-19`). The site's `/screenshots` page is public
  (`alphaapp/site.py:102-103`).
- The site already hosts a built gale-web in stub mode: caddy serves the pinned
  gale-web-tutorials build at `/tutorials/app/` (`alphaapp/site.py:88-90`). That page
  has no core behind it.

### The core

- `--web-port N` serves gale-web's files and `/ws` on one port, bound to the loopback
  address (`src/main.cpp:90-91`).
- The core answers 403 to a Host that is not the loopback name with its own port
  (`src/web_server.cpp:421-425`, applied at `:476`) and to a wrong Origin
  (`:427-431`, applied at `:484`). With no Origin it accepts only a loopback peer
  (`:48-51`).
- At most 32 clients (`src/web_server.h:31`). No login: I found no auth code in
  `src/web_server.cpp`.
- A `--loopback-pair` has no key calls, so its screen cannot send
  (`apps/gale-web/e2e-roundtrip/roundtrip.ts:353`; `roundtrip.spec.ts:9`).
- A message's frame ACK is the link's automatic answer. The receipt is the operator's
  answer, sent with `qsl` and `send=Y`, and neither waits on the other
  (`docs/api.md`, "qsl, tag, correct, export", line 3065 onward).
- The core's `CMakeLists.txt` has no MELPe reference. It builds and runs without it.

### The T1 controller stand

- T1 runs the loopback pair first and then the controller stand (`tools/agent_walk.py:4930`).
  The stand's walks send from the screens, key a burst, and receipt it
  (`agent_walk.py:2306`, `roundtrip.ts:74-85`).
- `rt_stand.py` does not import `agent_walk`. `Stand(core_bin, modem_bin, web_root)` has
  `up()`, `close()` and `remove()` (`tests/rt_stand.py:890`, `:941`, `:1036`, `:1042`). The
  harness only names it in comments.
- Programs per station: gale-rx (the controller), gale-key (the PTT gate), the
  appliance-core, live_110a with m110_lan (the live decoder), and an `rt_air` sender
  (`rt_stand.py:536`, `:782-786`). gale-rx runs ale-link and the 5066 node under it
  (`rt_stand.py:665-675`). One `s5066-channel` process joins the two 5066 nodes
  (`rt_stand.py:962`). Station B is a radio head with no gale-key
  (`rt_stand.py:94-98`, `:536`).
- Each program is a transient unit of the user systemd manager, with
  `RuntimeMaxSec` 3600 (`rt_stand.py:72`, `:398-425`).
- The ports and the RTP group addresses are constants. One stand runs per host, under
  the t1 ports lock (`rt_stand.py:111-116`, `:947`; `agent_walk.py:1776`).
- The stand's data root is `tempfile.mkdtemp` under `TMPDIR` (`rt_stand.py:902-904`).
  `remove()` deletes it (`:1042`).
- The "radio" is fake. A's rig is `FakeFT897`, the CAT side on a pty, in a forked child
  of the stand's own Python process (`rt_stand.py:632`; `tests/test_gale_rx.py:515`).
  A thread of that process keeps the dial file (`rt_stand.py:764-780`). PTT is a plain
  file (`:636`). `arecord`, `amixer` and `aplay` are fake scripts (`test_gale_rx.py:107`,
  `rt_stand.py:133`, `:332`). B's radio head runs on a fake Pi (`rt_stand.py:174-207`).
- `aplay` copies each keyed burst into the station's air spool (`rt_stand.py:131-133`).
  `rt_air.py` sends it as one continuous RTP stream at real-time pace to the far
  station's decoder (`tests/rt_air.py:11-14`). It imports only `tools/rtp_send.py`
  (`rt_air.py:42`). "Nothing here keys, opens a device or leaves the host (TTL 0)"
  (`rt_air.py:17`).
- gale-rx and gale-key run with `--test-fakes`: the CAT port must be a pty slave and
  never a real serial device (`tools/gale_rx.py:569-583`), and the PTT port may be a
  plain file (`tools/gale_key.py:140`). A guard raises on any open of a real tty, sound,
  serial or radio device (`tests/test_gale_key.py:88-106`; `test_gale_rx.py:89`).
- gale-key's PTT and on-air markers are seeded as test markers (`rt_stand.py:846-867`).
  The stand's doc says an air key does not ask for the dummy-load step
  (`rt_stand.py:24`).
- The stand takes its fixtures from `tests/`: the three test services, with made-up
  addresses that start with Q (`rt_stand.py:60-62`, `:83-99`).
- Building the stand needs the modem programs and `ale-link`, `s5066-node` and
  `s5066-channel` from cmake and g++ (`rt_stand.py:1051-1100`).
- T1 caps each wait at 60 s and the whole stand test at 30 min, "the air runs at real
  time" (`agent_walk.py:2180-2181`).

### The website

- One droplet, `s-1vcpu-2gb`, with Authentik, the site, the relay and caddy
  (`estate-services.toml:5`). About 950 MB used and 1.0 GB available,
  Authentik's three containers near 480 MB (`docs/alpha-app-design.md:382-384`). A 2 GB
  swap file is added.
- The site app is the stdlib server, one request at a time (`alphaapp/serve.py:3`).
- The page CSP has `connect-src 'self'` (`alphaapp/web.py:659-661`).
- Public pages, `/screenshots` among them, skip sign-in (`alphaapp/site.py:102-103`).
  Every other path goes through Authentik forward_auth (`alphaapp/site.py:92`).
- The Caddyfile is generated by `python3 -m alphaapp.site caddyfile`
  (`alphaapp/site.py:4`).
- Public content rules forbid call signs, frequencies, IP addresses, host names, times
  and net schedules, channel names, and MARS endorsement wording
  (`alphaapp/engineering.py:45-58`).

### Standing rulings that bind this plan

- do_compute was rescinded on 2026-12-15. A new paid host is Alex's call.
- alpha-01 data carries MARS/TAS and CUI marking. It never goes in a demo.
- Never run VMs on the dev host.
- Screens show the operating app. The engineering kiosk is separate.

## 3. Proposal

Every item in this section is a PROPOSAL, awaiting Alex.

### P1. What the demo is (PROPOSAL, awaiting Alex)

- Two real appliance-cores with controller units on the T1 simulated air (`rt_air` and
  `s5066-channel`, real time, nothing leaves the host). The visitor drives station A
  through the real screens. Station B is headless. The station is open, shared and
  wiped on a rule (P5). The demo page has a tour, a guide panel and the air audio (P8).

### P2. Where it runs (PROPOSAL, awaiting Alex)

Alex's ruling: build right on the droplet (section 1). The dev host runs none of the demo.

- **The demo droplet (ruled).** The stand, driver, proxy, audio tap and demo build run on
  a droplet of their own. It is built and developed there from stage 1 and is a dev box
  for the demo until go-live. A new paid host is Alex's call (do_compute was rescinded on
  2026-12-15). He named it. The demo passes on it, then it is snapshotted (stage 12).
  Every rebuild, resize or recovery starts from a snapshot. No Docker.
- **Precedent.** marscom.app's droplet was made with doctl from the last `alpha-app`
  snapshot (`greybeard-marscomap` `docs/alpha-app-design.md:339-342`).
- **Size (ruled).** 2 vCPU and 4 GB (`s-2vcpu-4gb`), his pick over 4 CPU and 8 GB. The
  two live decoders are the main load, with about 17 processes (my estimate). Stage 1
  measures CPU and memory on it.
- **What the build installs, and where each requirement comes from.**
  - The core build and the `-dev` packages its build needs, installed with apt (the
    stand takes a built core, `Stand(core_bin, ...)`, `rt_stand.py:890`; the repo rule
    that build-only `-dev` packages are installed without asking).
  - The modem programs, `ale-link` and `s5066-node` (and `s5066-channel`), built with
    cmake and g++ (`rt_stand.py:1051-1100`).
  - The stand package (P3).
  - The gale-web demo build (P6).
  - The proxy and the audio tap (P6, P8).
  - The systemd user manager enabled for the demo user, because the stand's programs are
    transient user units (`rt_stand.py:72`, `:398-425`).
  - Caddy, the certificate and DNS (P6; the Caddyfile is generated by
    `python3 -m alphaapp.site caddyfile`, `alphaapp/site.py:4`).
- **How the subdomain reaches it. PROPOSAL, awaiting Alex.** The site droplet stays as it
  is. Two ways:
  1. DNS points the subdomain at the demo droplet directly. The demo droplet runs its own
     caddy and certificate. This needs no change on the site droplet.
  2. Caddy on the site droplet proxies the subdomain to the demo droplet. This adds one
     caddy block on the site droplet, and a second hop for every wss and audio frame.
- **Ports and groups.** The stand's ports and RTP groups are constants. They become
  settings in the lift (P3), because T1 still shares the stand package.
- **The snapshot's content.** It holds seed data only and no station data. It holds no
  secret in plain view that would be wrong to keep. A test checks both (stage 12).
- **One config file.** It holds paths and ports, with host-specific values, so a rebuilt
  droplet and the snapshot never drift.
- The demo host holds no real radio, CAT device or station record. Its data is demo
  scratch, never the station data store.

### P3. The partner and the stand (PROPOSAL, awaiting Alex)

Two separate cores, each with gale-rx, gale-key (A only), ale-link, the 5066 node and a
live decoder, linked by `rt_air` and `s5066-channel`. This is what `Stand` already
brings up. Station B is the radio-head shape.

**Separability, settled from code.** `Stand` runs alone: it needs a core binary, a
modem directory and a built gale-web, and it has `up()`, `close()` and `remove()`.
`rt_air.py` is already clean. What is test-only is its content, so it moves, not copies:

| What | Where it is today | Move |
|---|---|---|
| Fake CAT on a pty, `FakeFT897` | `tests/test_gale_rx.py:515`, `tests/ft897_fake.py` | into a supported stand package |
| PTT as a file | a file the stand writes; gale-key `--test-fakes` allows it | stays a stand setting |
| Fake `arecord`, `amixer` | `test_gale_rx.py:107`, `rt_stand.py:332` | into the package |
| Fake `aplay` that feeds the air | `rt_stand.py:133` | into the package |
| `rt_air.py` | `tests/rt_air.py`, needs only `tools/rtp_send.py` | into the package, unchanged |
| Fake Pi for B's radio head | `rt_stand.py:174-207`, `:753` | into the package |
| Real-device guards | `test_gale_key.py:88`, `test_gale_rx.py:89` | into the package |
| `write`, `ask_unix`, `socket_scratch` helpers | `test_gale_rx.py`, `tests/socket_scratch.py` | into the package |
| Stand, Station, Units | `rt_stand.py` | the package keeps them |

- `rt_stand.py` and T1 then import from the package. One copy, never two.
- The package takes ports, RTP groups, unit tag and data root as settings.
  T1 passes today's constants.
- The stand carries variants the demo does not use: AQC, Ground Zero, LQA and the relay
  station C. The package leaves them with T1.
- The amateur service's fixtures are copied from `tests/fixtures/test-services` into the
  demo seed.
- **Amateur service only.** The demo seed and the service tables hold only the amateur
  test service. The stand today works three services and names the first, a MARS one, as
  its default (`rt_stand.py:60-62`). The package takes the service set and the default
  service as settings, and the demo passes the amateur one. How much of the stand assumes
  the first service is NOT DETERMINABLE. Stages 1 and 2 answer it.
- No MARS-named service, table or text appears anywhere in the demo.
- Units die after `RuntimeMaxSec` 3600 (`rt_stand.py:72`). The hard limit is 60 min, so
  the demo sets a longer unit life or a shorter limit. Stage 2 picks.
- The stand's Python process must stay up for the whole demo, because it owns the fake
  rig's child and the dial thread. The demo's supervisor is that process.
- The systemd user manager is needed. A new droplet needs it enabled for the demo user.
- **B's start.** The start script does what T1's ALE walk does through the line API:
  B answers ALE calls (the typed ALE ANSWER step), and B holds the key grants the driver
  needs. The exact API calls are NOT DETERMINABLE without running them. Stage 2 answers.
- The demo seed: both stations in each other's book, made-up addresses with the Q prefix.
  No call signs, no CUI marking. Never alpha-01 data.

### P4. The canned-reply driver (PROPOSAL, awaiting Alex)

A small process beside B. It is not part of the core.

- **Watches.** B's inbox through B's line API: `list` with `dir=in`
  (`roundtrip.ts:88` shows the call). It polls every few seconds.
- **Acts on.** A message that came from A's address, that it has not handled before,
  and that is not the canned reply text. It keeps the handled ids in the demo scratch.
- **Sends.** A fixed reply from a seed file, as one ordinary message to A's address
  (`compose_send`, as `roundtrip.ts:350` calls it). The seed text passes the site's
  content checker (`alphaapp/engineering.py:45-58`) in a test. The key question for each
  send is answered through the key calls (`key_prepare`, `key_confirm`, `api_server.cpp`).
  Whether that or a standing grant is used is NOT DETERMINABLE. Stage 3 answers.
- **The receipt.** As the partner's stand-in operator, through the operator receipt path:
  `qsl` with `send=Y` (coordinator choice, section 1).
- **No loop.** Four rules, each tested:
  1. It runs on B only. A has no driver, so a reply to the visitor starts nothing.
  2. It never acts on a message whose text is the canned reply.
  3. It acts once per inbound message id, and the handled ids survive its own restart.
  4. It sends at most 20 replies an hour (a starting value), and stops at a kill file.
- It restarts with the stand, so a wipe also resets its handled list.

### P5. Visitors and the wipe (PROPOSAL, awaiting Alex)

One open, shared station A. No sign-in and no per-visitor copy, as ruled.

**When.** Coordinator choice: wipe after 10 minutes with no browser connected, and
every 60 minutes regardless. Stage 5 may tune both.

**The deferral.** The hard wipe never fires while a connected visitor has a message in
flight. In flight is an out row on A, or the driver's reply on B, not yet in a final
state. The final states are `refused`, `failed`, `cancelled`, `held`, `expired` and the
states after a send (`roundtrip.ts:100-104`). The supervisor reads both stations' `list` first and
defers until each such row is final or a grace limit passes. The limit is a starting
value of 10 minutes. Stage 5 tunes it. The idle wipe needs no deferral, because the
proxy knows who is connected, and nobody is.

**The countdown.** The page shows the wipe countdown up front, in the guide panel (P8).
While a wipe is deferred it says so.

**What it wipes.** The whole stand: `Stand.close()` stops every unit, `remove()` deletes
the stand's data root, and a new `Stand` starts on a fresh root made from the read-only
seed. Both stations' stores, keys, spools, air spools and logs go. The root only ever
held demo data.

**The cost.** The ports are constants, so a new stand cannot start beside the old one.
The page is down for the whole start. The start waits on many readiness checks of up to
60 s each (`rt_stand.py:792`, `:1013`). How long it takes is NOT DETERMINABLE. Stage 5
measures it. The proxy serves a "wiping, back in a minute" page meanwhile.

**The content risk.** A stranger's text is visible to the next visitor until the wipe.
The site's public-content rules do not cover what a visitor types. The page banner says
so. The 60-minute limit bounds it. Anything more (a body length limit at the proxy, a
manual wipe switch) is for Alex.

### P6. What must change elsewhere (PROPOSAL, awaiting Alex)

**gale-web.**

- The core URL comes from a build setting: wss on the subdomain for the demo build. The
  appliance build stays on the loopback address and is byte identical. The CSP and the
  offline check follow the setting, each with an exact rule: one named address.
- No hiding of screens and no banner inside gale-web, as ruled. The banner is on the demo
  page (P8): a simulation, nothing is transmitted, what you type is public and is wiped.

**The core and the proxy.** Leave the core as it is. A same-box proxy takes the public
wss, opens a plain ws to A's web port, and rewrites Host and Origin to what the core
accepts. It enforces connection limits below the core's 32, a frame size limit, an idle
timeout and a session lifetime, and refuses every path but the demo's files and `/ws`.
**B's web port is never proxied.**

**The subdomain, CSP and caddy.** The subdomain page has its own CSP, so the site's CSP and
public pages list stay as they are. A wss to the page's own host should match
`connect-src 'self'`. Stage 6 tests it in a real browser. The demo's caddy block has
no sign-in and serves the files and the wss, with DNS and a certificate. Where that
caddy runs is the P2 proposal. The site's one-at-a-time server is not in the path.

### P7. Keeping it safe (PROPOSAL, awaiting Alex)

- The fakes are the only "radio". The stand's gale-rx and gale-key run with `--test-fakes`,
  so the CAT port must be a pty slave and never a real serial device. The real-device
  guards raise on any open of a tty, sound, serial or radio device.
- The demo keeps a start check: it refuses to start if the host has a real serial or
  capture device a program could open. A test proves it. It runs on the demo droplet.
- Nothing reaches the air. `rt_air` sends on a multicast group with TTL 0, so it never
  leaves the host.
- The markers are test markers, seeded in the stand's own state directory. Nothing reads
  or writes a real station's markers.
- Only the proxy listens publicly. Every core, controller and air port is on the
  loopback address or the host's own multicast.
- Only the operating screens are in the build. The engineering kiosk is not.
- Content: made-up addresses and seed text only. A test runs the site's checker, a grep
  for alpha-01 identifiers and a grep for the MARS service names over the seed, the
  service tables, the build and the text of every screen the stage 4 walk reads. Any hit
  fails it.
- A log of connects and refusals, with no message text.

### P8. The demo page: tour, recording and guide panel (PROPOSAL, awaiting Alex)

The demo page is the subdomain's own page, outside gale-web. gale-web stays as on the
appliance, with the one build setting of P6.

**The tour first, then live.**

- The page opens on a short recording of the walk: a send, watching it go, the receipt and
  the reply, with a real-time clock so the waits read as real. Then it offers "try the
  live station".
- Phones and touch devices get the recording and the existing gallery (`/screenshots`),
  never the live kiosk. The test is a viewport under 1280 px wide or a coarse pointer.
  Neither loads the live frame or opens a wss.
- The recording is captured with `tools/kiosk_screenshots.sh`, extended if needed: no
  second capture path, because that tool feeds the tutorials. Today it makes still PNGs
  and captions, and its stub mode takes one URL. The extension takes the demo stand's
  gale-web URL and a timed series of stills at each state change, each with its clock
  reading and caption. Whether the page plays stills or an encoded video is NOT
  DETERMINABLE here. Stage 9 decides.
- It is captured from the demo stand only, never from a live station or alpha-01. At each
  capture the script reads the screen's text and runs the content checker and the
  MARS-service-name grep over it and every caption. A picture cannot be grepped, so its
  text is.

**The guide panel.**

- It sits beside the app, outside gale-web. It shows the three steps, the partner's demo
  address from the seed, the keys (Ctrl+Enter, then y), and the wipe countdown (P5).
- It narrates each state change (queued, sent, acked, receipt, reply) with its expected
  wait, from the times measured in stages 2 and 3, kept in a config file. If send-to-reply
  takes minutes, the panel says so before the visitor sends.
- **How it learns the states. PROPOSAL.** A read-only feed in the proxy. It polls A's line
  API `list` on the loopback address and serves only `id`, `state` and times, never text,
  as server-sent events at one GET path on the page's own origin (`connect-src 'self'`).
  gale-web is unchanged. I did not take reading the app's own frames: it reaches into
  gale-web and adds a second reader of its socket.
- Which message is the visitor's is NOT DETERMINABLE on an open station. The panel
  follows the newest out message on A, and with two visitors it can follow the wrong one.
  Stage 7 tests two visitors and records what it shows.

**The air audio (PROPOSAL).** Alex ruled the radio's audio plays through the user's
speaker. These are my proposals for how.

- **Streams that exist.** `rt_air` builds one RTP stream per station: 48 kHz mono S16 in
  10 ms packets, near-silent between bursts (peak 24 of 32768), each keyed burst in it at
  real-time pace (`rt_air.py:44-45`, `:11-14`; `tools/rtp_send.py:49-50`). A's air sender
  carries what A keyed to B's group, and B's carries B's to A's (`rt_stand.py:713-725`). A
  live decoder hears each. The gale-rx capture card is a fake `arecord` that makes quiet
  noise, not the air (`test_gale_rx.py:107`, `:128`).
- **Which one. PROPOSAL.** A tap joins both groups (host-local, TTL 0) and mixes them to
  mono: the channel as a bystander hears it. Why: A's receive audio alone is silent while
  the visitor sends, so the burst the screen shows sending is not heard. The mix adds it,
  then the partner's receipt and reply.
- **Noise.** Between bursts the air is near-silent. Channel noise exists only where the
  stand's noise file names a dial (`rt_air.py:96-114`; `rt_stand.py:1017`). Alex hears it
  at go-live.
- **Transport. PROPOSAL.** One-way binary frames of 20 ms on a same-origin wss at `/audio`,
  through the proxy. Raw S16 PCM at 8 kHz mono: 16,000 B/s, 128 kbit/s a listener. The
  same at 48 kHz would be 96,000 B/s, 768 kbit/s. A codec such as Opus is smaller but adds
  one at each end. The HF audio passband is under 4 kHz (inference), and gale-web's own
  CAPTURES player already plays 8 kHz 16-bit mono PCM with Web Audio
  (`screens/radio/player.ts:1-14`). The tap downsamples 6 to 1 with a low-pass, once, and
  the proxy fans it out. A cap on listeners (a starting value of 10) bounds the droplet's uplink.
- **Latency.** The burst is in the stream within one 10 ms read of the key start
  (`rt_stand.py:131-147`; `rtp_send.py:50`). The 20 ms frames and a jitter buffer of
  100 to 200 ms (a starting value) put it in the speaker about 0.2 s after the key. The
  screen shows `sending` from the core's status (`core.cpp:783`) and `sent` at the burst's
  end, so the tones play while the screen says sending. The stage measures the offset, and
  sets no bound before it has.
- **Browser.** Autoplay needs a gesture, so the panel has a "Sound on" button that
  starts the audio context, off by default. Volume and mute are in the panel, outside
  gale-web. The wss is covered by `connect-src 'self'` and the playback worklet by
  `script-src 'self'`. There is no media element, so no `media-src`.
- **Shared.** Every visitor hears the same air, other visitors' traffic included.
- **Safety.** The tap joins multicast groups and opens no sound device, and the start check
  stays. The audio is the simulated air only: no recording from a station store, no
  off-air recording, never alpha-01 audio. Recordings stay private. gale-web's CAPTURES
  player is unchanged and plays only the stand's own synthetic captures.
- **The tour.** The recording carries the same air audio, taken from the demo stand
  through the same tap while the capture tool shoots. Whether the page plays stills
  with an audio file or an encoded video is NOT DETERMINABLE. Stage 9 decides.

**Wording.** Alex sees all panel and tour wording as a file before go-live, never in a
dialog. He also reads the page banner wording as a file before it ships.

### P9. Stages (PROPOSAL, awaiting Alex)

Each stage has one test. Run only the tests for what the stage touched.

1. **Create the droplet, build there.** Create the demo droplet and build on it what P2
   lists. Lift the fakes there: move them into the stand package, with ports, groups, tag,
   root and services as settings. Test: the programs P2 lists are present and run;
   `test_gale_rx` and `test_gale_key` pass with only their imports changed; T1's stand
   starts and stops with today's constants. It records CPU and memory at idle and under
   the stand, which settle the size.
2. **The demo stand runs headless.** One script starts it on its own ports with the demo
   seed, and B answers ALE. Test: A sends to B through the line API and its message
   reaches `acked`. It records start time, send-to-acked time, CPU and memory, and checks
   that stop leaves no unit or port behind. Pass is the exit code.
3. **The driver.** Test: a message from A gets the canned reply at A, a second gets a
   second, the canned text gets none, the cap and kill file stop it, and its restart does
   not reply twice. It records send-to-reply time.
4. **The visitor walk, as text.** On the stage 2 stand, open every screen in section 4 and
   read its text. Test: exit 0 only if each shows what section 4 says. The observed words
   replace every NOT DETERMINABLE there. No screenshots.
5. **The wipe.** Test: send a message, wait out the rule, and read the inbox and outbox as
   empty but for the seed; the old root is gone; an open browser reconnects. A wipe due
   during a message in flight waits for it. The start time is recorded.
6. **Demo build and proxy.** Test: the check's unit tests pass for both rules, the appliance
   `dist/` is unchanged, a browser loads the demo through the proxy (build setting, CSP, offline check, proxy limits), a foreign Host is
   refused, each limit refuses an over-limit client, B's port is unreachable.
7. **The guide panel and its feed.** Test: a send from A moves the panel through queued,
   sent, acked, receipt and reply, each with its wait. The page's CSP admits the feed. The feed carries no text and
   refuses POST. With two visitors, its choice of message is recorded.
8. **The air audio.** Test: in a real browser, with the stage 2 stand and the proxy, a
   burst keyed on A is heard after "Sound on", and the partner's reply burst too. With sound
   off nothing plays. The start offset against the screen's `sending` state is measured.
   The tap's open files hold no sound device, and its frames carry only the mixed air.
9. **The tour and recording.** Extend `tools/kiosk_screenshots.sh` to the demo stand's URL
   and a timed series, with the air audio taken through the same tap. Test: one run makes
   the frames, captions and audio of a send, receipt and reply, with the clock in each, and
   the checker and MARS grep pass on their text. At a phone viewport, and with a coarse
   pointer, the page shows the recording and gallery, loads no live frame and opens no wss.
10. **Safety.** Test: the start check refuses a host with a real device. The checker and
    both greps pass over the seed, tables, build, panel and tour. No core, controller or
    air port is bound publicly.
11. **Subdomain, caddy and certificate.** The subdomain's DNS, caddy block and certificate,
    by the route Alex picks in P2. Test: from outside, the demo loads, the wss and
    `/audio` connect and a send comes back acked. The site's own pages and tests are
    unchanged, and the site droplet's memory is as before.
12. **Snapshot the passing droplet.** When stages 2 to 11 pass on the demo droplet, take a
    snapshot of it. Make a fresh droplet from the snapshot. Test: on the fresh droplet the
    same send, acked and reply check as stages 2 and 3 passes, stage 10's safety checks
    pass, the snapshot holds seed data only and no station data and no secret in plain
    view that would be wrong to keep, and stage 11's outside test passes.
13. **Walk and publish.** A text walk as a visitor, ending in the wipe. The gate (a
    coordinator choice) needs stage 3's send-to-reply time and stage 4's first-screen
    walk. If MAIN opens reading "not running" or "not connected", the link stays off the
    site until that is answered. Alex reads all wording as a file and hears the air audio
    first. Only his yes puts the link on the site.

## 4. What the visitor sees

Topology: two cores with controllers on the T1 air, one open shared station A, reached
over wss. Read from code only. Nothing was run. Where reading cannot settle a point it
says so and names the stage.

### Opening the page and the first screen

1. The visitor opens the subdomain and sees the tour first, then "try the live station".
   A phone or touch device gets only the recording and the gallery (P8).
2. They choose the live station. Caddy sends the files to the proxy, which serves A's
   core, which serves gale-web (`main.cpp:90-91`). The guide panel sits beside it, with
   a "Sound on" button and a volume control. Sound is off until they press it.
3. A has a call, so it is not a first start. The visitor is not asked to set one.
4. The page opens the wss. Until it is up the frame shows the link as connecting
   (`apps/gale-web/src/state/frame.ts:112`) and retries every 2 s.
5. The first screen is MAIN, in the Operate layer (`state/frame.ts:106-110`). It reads the
   scanner status, health, word feed, heard stations, the in box and the log, and `rx_log`
   and `ale_calls` every 2 s (`screens/main/panels.ts:1-4`; `screens/Main.tsx:14-24`).
6. Channels show by the core's name only, never a frequency (`panels.ts:7-8`).
7. The stand has "no scanner here" (`rt_stand.py:660`). How MAIN draws the scanner and
   signal panels without one is NOT DETERMINABLE. Stage 4 reads it. If MAIN opens reading
   "not running" or "not connected", the go-live gate holds the link off the site.

### Screens against the fake radio

| Screen | Against the stand |
|---|---|
| MSG-INBOX, MSG-VIEW, MSG-COMPOSE, MSG-OUTBOX | Work, on the real send path (below). |
| NET, DUTY, MONTHLY, CHAT, BBS-*, FORMS, SETTINGS, BOOK, CHANNELS, SCHEDULE, HELP, guide | Expected to work. They use the station's store. Stage 4 proves it. |
| RADIO | Reads the radio table and the controller's radio status. A's rig answers CAT from `FakeFT897`, so a fake FT-897D shows. Exact text NOT DETERMINABLE. Stage 4. |
| HEALTH | Reads files the launcher writes. The stand runs no launcher, so expect "not available". NOT DETERMINABLE. Stage 4. |
| TUNER | No tuner daemon runs on the stand. Expected: "no tuner is set up on this box" (`tuner.cpp:605-609`). Stage 4. |
| BOOK, calls | Place and end ALE calls (below). |
| CAPTURES | The core has a captures folder and the controller's modem-rx folder (`rt_stand.py:704`). What it lists is NOT DETERMINABLE. Stage 4. |
| RX-LOG | Reads the receive log. What it shows on the stand is NOT DETERMINABLE. Stage 4. |
| HEARD | Lists stations heard (`station_view.cpp:791`). What it shows is NOT DETERMINABLE. Stage 4. |
| STEPS | Dummy-load, first-on-air and ALE ANSWER, with typed confirms (`roundtrip.spec.ts:76-92`). See below. |
| TRAINING | Starts its own private loopback pair in A's process (`training.cpp:119-164`). It is shared and is not the demo air. |
| KEYS | Needs a key tape. What a visitor can do is NOT DETERMINABLE. Stage 4. |

The radio-side screens are in the Station layer, behind F8 (`screens.ts:63-80`).

### Calls, keying and sending

- A controller and ale-link run, so the core can place a call (`api_ale.cpp:20-22` is the
  no-controller refusal, which no longer applies). The visitor places and ends one from
  BOOK (`l`, `r`), as T1 walks (`agent_walk.py:2541`). B answers, because the start script
  turns ALE ANSWER on (P3). A, as the called station, answers only if the visitor turns ALE
  ANSWER on in STEPS. MAIN's link line reads `ale_calls` every 2 s and shows the
  link up with peer, channel, service and time, then its end (`screens/Main.tsx:14-24`).
- A link ends only on the end key or the peer's end (`rt_stand.py:99-102`), so one left up
  holds the only link. Stage 4 under load shows what that does to a send.
- Keying is the normal operator flow. COMPOSE sends with Ctrl+Enter and one y question that
  names the message, service and channel (`roundtrip.ts:215-241`, `:254-258`, `:515-549`).
  The markers are seeded (`rt_stand.py:846-867`), so no dummy-load step is in the way.
  gale-key plays the burst through the fake `aplay` into A's air spool (`rt_stand.py:131-133`),
  PTT goes to a plain file, and `rt_air` sends it to B only, TTL 0 (`rt_air.py:17`).
  The visitor cannot key anything but the fake PTT file, because no real device exists (P7).
- STEPS (dummy load, first on air) write test markers in the stand's state. What they
  change beyond a send is NOT DETERMINABLE. Stage 4 walks them.
- The message goes `queued`, `sent` when the burst has gone, then `acked` when B's frame ACK
  comes back (`roundtrip.ts:102-104`). The air is real time and the ARQ path adds timers
  (`S5066_STAND`, `rt_stand.py:121-124`). T1 caps each wait at 60 s (`agent_walk.py:2181`).
  Each return burst takes airtime. The visitor sees the receipt and the reply arrive one
  after the other, in the order the driver sent them. The visitor's total wait is NOT DETERMINABLE. Stage 2 measures it. The panel shows a wait.
- Whether a plain send places a call itself is NOT DETERMINABLE. COMPOSE's transport defaults
  to auto (`screens/Compose.tsx:805-807`). Stage 4 reads which route auto takes.

### Hearing the air

- With sound on, the visitor hears the keyed bursts (ALE and the data modem tones) and the
  near-silent channel through their own speaker (P8). A burst keyed on A is heard about
  0.2 s after the key starts, while the screen shows it sending, then the partner's receipt
  and reply bursts. Stage 8 measures the offset.
- Every visitor hears the same air, other visitors' traffic too. Until "Sound on" is
  pressed nothing plays. Phones get the recording, with its audio.

### The receipt, then the canned reply

- B's core files the message and its controller returns the frame ACK on its own. A's
  outbox shows `acked`.
- The receipt is not automatic (see Facts). The driver queues it through `qsl` with
  `send=Y` as B's stand-in operator. A's outbox then shows the receipt row
  (`roundtrip.ts:82-84`).
- The driver sends the canned reply as an ordinary message, keyed through B's grants. A's
  inbox shows it, with how it was heard. How long the receipt and reply take is NOT
  DETERMINABLE. Stage 3 measures it.

### What other visitors' traffic looks like

- Everyone shares station A: inbox, outbox, log, book and link line. A visitor sees other
  visitors' messages with their text, receipts and replies.
- A visitor can cancel, hold or requeue another visitor's message. Compose drafts live in each browser. Whether an opened message view is shared is NOT
  DETERMINABLE. Stage 4.
- There is one rig, one PTT gate and one channel, so sends go out one burst at a time. A
  busy demo queues messages, each costing real airtime. The driver replies to each, until
  the hourly cap (P4) stops it. Replies come back in the order the messages were sent.

### When a wipe happens

- The banner shows a wipe countdown. It has been in the panel from the start, and a wipe waits for a connected
  visitor's message in flight, up to the grace limit (P5).
- The stand is closed and removed, so the wss drops. The page shows the link as connecting
  and retries every 2 s (`client.ts:13-14`). The audio stops. The proxy shows its "wiping"
  page for however long the start takes (P5). Then the page reconnects with no reload
  (read from the retry loop), and the audio returns. Stage 5 proves it.
- The inbox, outbox, log and link line are back to the seed. A message or call in flight is
  lost. Message numbers start again, so an open view may show another message. What the page
  does with a half-typed draft is NOT DETERMINABLE. Stage 5.

## 5. Open questions for Alex

No question is open. The stages carry the NOT DETERMINABLE points.
