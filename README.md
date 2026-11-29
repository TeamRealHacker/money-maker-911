<div align="center">

<img src="mm911/assets/brand/logo_256.png" width="120" alt="Money Maker 911 logo">

# Money Maker 911

### The all-in-one Windows studio for faceless, satisfying physics Shorts

**2D + 3D simulation modes · one-click batch rendering · local PC or Google Colab GPU**

![Platform](https://img.shields.io/badge/platform-Windows%2010%20%7C%2011-0078D6?style=for-the-badge&logo=windows&logoColor=white)
![Python](https://img.shields.io/badge/core-Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Build](https://img.shields.io/github/actions/workflow/status/TeamRealHacker/money-maker-911/build.yml?style=for-the-badge&label=exe%20build)
![FFmpeg](https://img.shields.io/badge/encode-FFmpeg-007808?style=for-the-badge&logo=ffmpeg&logoColor=white)
![Colab](https://img.shields.io/badge/cloud-Google%20Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/status-in%20development-orange?style=for-the-badge)

**720p to 4K · 24 to 120 fps · H.264 / H.265 · YouTube Shorts / TikTok / Reels ready**

**[⬇️ Download the portable .exe](https://github.com/TeamRealHacker/money-maker-911/releases/tag/nightly)**

[Progress](#-progress) · [Features](#-features) · [Modes](#-simulation-modes) · [Install](#-install-windows) · [Colab GPU](#%EF%B8%8F-google-colab-gpu-rendering) · [Roadmap](#%EF%B8%8F-roadmap)

</div>

---

## 🚀 Progress

<div align="center">
<img src="docs/demo-merge.gif" width="260" alt="Merge demo">
&nbsp;&nbsp;
<img src="docs/merge-mid.png" width="260" alt="Merge mid-game">
&nbsp;&nbsp;
<img src="docs/merge-final.png" width="260" alt="Final Form">

*Real output from the engine: 🍉 Merge Evolution, Candy palette, seed 2 (demo GIF sped up 2.5×)*

<img src="docs/demo-emoji-merge.gif" width="260" alt="Emoji Fruit merge demo">
&nbsp;&nbsp;
<img src="docs/thumb-emoji-fruit.jpg" width="260" alt="Auto thumbnail">

*New: 🍒→🍉 emoji tiers with custom colours, 30s preset, and the auto-saved thumbnail (right)*

<img src="docs/escape-mid.jpg" width="260" alt="Escape mode">
&nbsp;&nbsp;
<img src="docs/escape-final.jpg" width="260" alt="Escape ending">
&nbsp;&nbsp;
<img src="docs/breaker-heart.jpg" width="260" alt="Breaker mode">

*v0.6.0: 🌀 Escape (left, ending in the middle) and 🧱 Breaker (right), real frames from the exported MP4s*
</div>

| Area | Status |
|------|--------|
| 🍉 Merge Evolution | ✅ **Working** (6 palettes, 11 shapes incl. custom polygon, spin + wobble, particles, Final Form ending) |
| 🎛️ Unlimited Merge customization | ✅ Physics, 3-15 forms, size curves, container colour/glow, solid / 3-colour angled gradient / image / looping video backgrounds, ball outline/shadow/glow, 6 particle styles, screen shake, per-text font/size/colour/position, 15s preset + custom seconds + "until Final Form", themes save/load/import/export |
| ✨ Shorts juice | ✅ Chain-combo popups, slow-mo final merge, progress bar to Final Form, near-miss tension ("ALMOST..."), tier-reached banners, merge counter |
| 🔊 Myinstants auto sounds | ✅ Search + preview + download-once cache, auto-assign low → high pitch across tiers (one sound pitched up, or several sorted by measured pitch), separate drop / final sounds, per-tier sound + pitch override, offline fallback to the built-in pop |
| 🎨 Merge polish | ✅ Tier image folder + circle-crop preview, per-tier names / hex colours / emoji, 5 emoji sets, auto thumbnail `.jpg`, 30/45/60s presets |
| 🔊 Drop-in sound + auto pitch | ✅ Working (any mp3/wav/ogg, built-in pop, pitch step / jitter / volumes) |
| 🏭 Batch factory + titles.csv | ✅ Working (anti-repeat rotation, pick which knobs vary, a Myinstants keyword per video, "only wins" seed search) |
| 🖥️ Desktop app | ✅ Splash, onboarding, live preview, inspector |
| 📦 Portable .exe | ✅ Built by GitHub Actions → [Nightly release](https://github.com/TeamRealHacker/money-maker-911/releases/tag/nightly) |
| ✂️ AI cut-outs + text filter | ✅ BiRefNet / ISNet / U²-Net offline (onnxruntime), sticker outline, skips images with text |
| 🔍 Picture quality (v0.6.0) | ✅ Full-resolution pictures, Lanczos in premultiplied alpha, sprites built at their exact on-screen size, crisp anti-aliased round balls / rims / containers, sharp HiDPI preview, BT.709 high-quality export |
| 🔁 Duplicate checker | ✅ Perceptual hash of sampled frames, skips or flags look-alikes in a batch (and vs. the whole output folder) |
| 🌀 Escape | ✅ **Working** (spinning rings with gaps, rising pitch per escape, ball wears / evolves through your pictures, shatter, ESCAPED! ending) |
| 🔵 **Glorp Countdown** | ✅ **Working** — portrait arc composition with fine separated rings, a large dark core, a deliberate upper-left wedge, orange/red comet ball, 960 → 0 countdown, chorus cascade, gap waveform driven by **any uploaded song**, final `which song next?` |
| 🧱 Breaker | ✅ **Working** (6 brick patterns, tough bricks, rising pitch per brick, balls multiply, CLEARED! ending) |
| 🥛 Glass Rush (v0.7.0) | ✅ Rings of glass crack with every hit and shatter one by one, pitch rising |
| 👻 Ghost Escape (v0.8.0) | ✅ Escape in the dark: a ghost light follows the ball, the front ring turns ghost every few seconds<br><img src="docs/demo-ghost.gif" width="180"> |
| 🎵 Rhythmic (v0.9.0) | ✅ Escape where every bounce plays the next note of a song: drop in any .mid file (or use built-in Ode to Joy), notes are your pop sound pitch-shifted<br><img src="docs/demo-rhythmic.gif" width="180"> |
| ➕ Accumulate (v0.10.0) | ✅ One ball bounces, every few wall hits spawns another until the target (default 100) is reached, pitch climbs with the count<br><img src="docs/demo-accumulate.gif" width="180"> |
| ✏️ Drawer (v0.11.0) | ✅ The ball is a brush that paints a hidden picture into view (your own photo or generated art), notes climb with the %, the rest fades in at the target |
| 🏢 Glass Tower (v0.12.0) | ✅ Balls crash down a tower of glass floors that crack where they are hit, each floor a note higher |
| 🚩 Flag Battle (v0.13.0) | ✅ Your pictures / flags are fighters with health bars; last one standing wins |
| ⚔️ Weapon Battle (v0.14.0) | ✅ Fighters swing swords, spears and maces; only weapons hurt |
| 🎯 Plinko (v0.15.0) | ✅ Balls fall through pegs into point slots, notes on every peg, jackpot at the target |
| 🏁 Race (v0.16.0) | ✅ 2-12 of your pictures race down a field of pegs, first across the chequered line wins<br><img src="docs/demo-race.gif" width="180"> |
| 🔄 Gravity Flip (v0.17.0) | ✅ Balls tumble while gravity flips down / up / left / right, each flip a higher note, GRAVITY BROKEN! at the end<br><img src="docs/demo-flip.gif" width="180"> |
| 🐍 Snake Grow (v0.18.0) | ✅ A snake of your pictures eats food and grows a segment per bite, each bite a higher note, LONGEST SNAKE! at the target<br><img src="docs/demo-snake.gif" width="180"> |
| 💥 Chain Reaction (v0.19.0) | ✅ One picture pops and the blast pops every picture it touches, each pop a higher note, CHAIN COMPLETE!<br><img src="docs/demo-chain.gif" width="180"> |
| ⏳ Countdown Survival (v0.20.0) | ✅ Pictures drift, one is eliminated at every tick of the countdown (higher note each time), last one standing: SURVIVOR!<br><img src="docs/demo-countdown.gif" width="180"> |
| 🎨 Color Sort (v0.21.0) | ✅ Pictures drift and curve into the goal ring that wears their own picture, each sorted one plays a higher note, SORTED!<br><img src="docs/demo-colorsort.gif" width="180"> |
| 🗳️ Voting (v0.22.0) | ✅ Candidates with live vote counters, the one with the fewest votes is voted out each round, last one wins: WINNER!<br><img src="docs/demo-voting.gif" width="180"> |
| 🎳 Bowling Strike (v0.23.0) | ✅ A pin triangle at the top of the lane, the ball is thrown (and re-thrown, hunting the nearest standing pin) until every pin is down, each pin a note higher, STRIKE! |
| 🏗️ Tower Stack (v0.23.0) | ✅ A crane sways a block over the tower and drops it; real physics blocks land, settle and freeze, each one a note higher, TOWER KING! (sloppy drops can topple it: TOPPLED!) |
| 🫧 Bubble Pop (v0.23.0) | ✅ Bubbles rise and wobble, your ball hunts them and pops them one by one, each pop a higher note, ALL POPPED! |
| 🕳️ Hole Eater (v0.23.0) | ✅ A glowing hole glides around swallowing drifting balls and grows with every one, each swallow a higher note, ALL EATEN! |
| ♾️ Infinite Zoom Physics Loop (v0.23.0) | ✅ The satisfying meme physics simulation: a raw PNG meme cutout bounces down glowing neon stairs in a pitch-black star space while the camera zooms in forever; every bounce plays a sound that is slower and deeper in pitch as the object grows, INFINITE! at the end |
| 📤 YouTube uploader | ✅ `mm911/publish.py`: upload videos or schedule a whole titles.csv queue across days (YouTube Data API v3, resumable upload, OAuth token cache) |
| 🎵 More 2D modes | 🔜 One by one (3D modes next) |
| ⚡ Quick start (v0.27.0) | ✅ One sheet: mode + look, how many, upload when finished — one button, `Ctrl+Q` |
| 🪐 Orbit 3D (v0.28.0) | ✅ Perspective tunnel mode: 8 hoops, depth fog, orbit speed, hoop weight — and it renders as fast as the 2D modes |
| 🧭 Sticky rails (v0.26.0) | ✅ Sidebar modes scroll on their own; Library / Publish / Colab / updates stay pinned |
| ☁️ Colab one-click (v0.26.0) | ✅ Install (WSL2 + pipx + CLI) and Google sign-in from inside the app, with a preflight before spending compute units |
| ☁️ Colab rendering (v0.23.0) | ✅ **Working**: `mm911/colab.py` + `colab/mm911_render.ipynb` — packs your project, rents a Colab GPU via `google-colab-cli` (WSL2 bridge on Windows), renders, downloads, stops the session. Since v0.25.0 it has its **own page in the app** (sidebar ▸ ☁️ Colab GPU): status, the setup commands, GPU choice, one button to render |
| 🔎 Search everything (v0.25.0) | ✅ **⌘K / Ctrl+K palette** (`mm911/palette.py`): actions, pages, settings *and* videos in one box, plus `?` for the shortcut sheet |
| 📤 One-click upload (v0.25.0) | ✅ Auto-upload toggle in *My videos* (green dot when armed) + **Upload new videos (N)** for everything not on YouTube yet |
| 🔵 3D modes | 🔜 Planned |

Full log: [docs/PROGRESS.md](docs/PROGRESS.md)

---

## ✨ What is Money Maker 911?

Money Maker 911 turns **one click into dozens of finished Shorts**. Pick a mode, pick a theme, drop in your images and one sound, and it simulates, records and exports ready-to-upload vertical videos, with titles and hashtags written for you.

Everything it can do in one place:

- 🎮 **34+ simulation modes**: 24 playable 2D formats (and the 3D set is on the roadmap)
- 🖥️ **Render on your own PC** (CPU or NVIDIA/AMD/Intel GPU)
- ☁️ **Or render in the cloud on Google Colab T4 / L4 / A100**, fully automatic
- 🔁 **Batch factory**: queue 10, 50 or 100+ unique videos at once
- 🎨 **Your own look**: no neon presets forced, every color, shape, font and speed editable
- 🔎 **⌘K search** over every action, page, setting and render
- 📤 **One-click upload** (auto-upload after a batch, or upload everything that is new)
- 🔊 **Drop-in sound** (Myinstants or any file): auto pitch per tier, per hit
- 🖼️ **Clean meme cut-outs**: built-in AI background removal, no captions
- 🧠 **Anti-repeat engine**: every video comes out different, so channels stay fresh

> 🚧 **Status:** active development. 🍉 Merge, 🌀 Escape and 🧱 Breaker work today; the other modes land one by one. See [Progress](#-progress).

---

## 🎬 Simulation Modes

### 🟢 2D Modes (run fast on any PC)

| # | Mode | What happens | Hook example |
|---|------|--------------|--------------|
| 1 | 🍉 **Merge Evolution** ✅ | Items drop into a ring and merge up tiers until the Final Form | *"Will it reach the Final Form?"* |
| 2 | 🌀 **Escape** ✅ | A ball bounces inside spinning rings with gaps and tries to escape | *"How fast can it escape?"* |
| 3 | 🔵 **Glorp Countdown** ✅ | Separated midnight arcs open into a dramatic wedge around a large dark core while any uploaded song drives the 960 → 0 comet countdown | *"which song next?"* |
| 4 | 🎵 **Rhythmic** ✅ | Every bounce plays the next note of a melody | *"Recognize this melody?"* |
| 5 | ✏️ **Drawer** ✅ | The ball leaves a trail that draws a hidden picture | *"You know this one?"* |
| 6 | ➕ **Accumulate** ✅ | Every bounce spawns a new ball until the screen fills | *"How many until it overflows?"* |
| 7 | 👻 **Ghost Escape** ✅ | Dodge a ring of spikes that closes in | *"Can it dodge the trap?"* |
| 8 | 🧱 **Breaker** ✅ | Balls smash through layered walls | *"Will the wall break?"* |
| 9 | 🏢 **Glass Tower** ✅ | Balls crash down a tower of glass floors | *"How many floors survive?"* |
| 10 | 🚩 **Flag Battle** ✅ | Country/team balls fight for territory | *"Which country wins?"* |
| 11 | ⚔️ **Weapon Ball Battle** ✅ | Balls with swords, shields and HP bars fight to the last one | *"Who survives?"* |
| 12 | 🥛 **Glass Rush** ✅ | Rings of glass crack layer by layer | *"Will the glass hold?"* |
| 13 | 🏁 **Race** *(new)* | Balls race down a randomized obstacle course | *"Pick your winner!"* |
| 14 | 🎯 **Plinko** *(new)* | Balls drop through pegs into prize slots | *"Where will it land?"* |
| 15 | 🧲 **Gravity Flip** *(new)* | Gravity rotates every few seconds | *"Can it stay inside?"* |
| 16 | 🐍 **Snake Grow** ✅ | A ball grows with every hit until it fills the arena | *"How big can it get?"* |
| 17 | 💥 **Chain Reaction** *(new)* | One hit sets off a domino of explosions | *"Watch it all go!"* |
| 18 | 🔢 **Countdown Survival** *(new)* | Last ball standing before the timer hits 0 | *"Will anyone survive 30s?"* |
| 19 | 🧩 **Color Sort** *(new)* | Balls sort themselves into matching tubes | *"So satisfying…"* |
| 20 | 🗳️ **Voting / Elimination** *(new)* | Viewers' picks battle in brackets | *"Comment who wins"* |
| 21 | 🎳 **Bowling Strike** ✅ | A meme ball is thrown at a triangle of pins until every pin is down | *"Can it bowl a STRIKE?"* |
| 22 | 🏗️ **Tower Stack** ✅ | A crane drops swinging blocks, the tower grows one note higher per block | *"How high can it go?"* |
| 23 | 🫧 **Bubble Pop** ✅ | Your ball hunts rising bubbles and pops them one by one | *"Can it pop every bubble?"* |
| 24 | 🕳️ **Hole Eater** ✅ | A glowing hole swallows drifting balls and grows with every bite | *"Can the hole eat them all?"* |
| 25 | ♾️ **Infinite Zoom Physics Loop** ✅ | A meme cutout tumbles down neon stairs in a star space while the camera zooms forever — bounces get slower and deeper as it grows | *"How deep do the stairs go?"* |
| 26 | 🪐 **Orbit 3D** ✅ (v0.28.0) | A real perspective tunnel — no GPU needed: the hoops nest to a vanishing point and the ball weaves through them one at a time | *"Can it fly through every hoop?"* |

### 🔵 3D Modes (best on an NVIDIA GPU or Colab)

| # | Mode | What happens |
|---|------|--------------|
| 27 | 🌊 **Wave 3D** | Thousands of glowing spheres form a moving wave funnel |
| 28 | 🎢 **Marble Run 3D** | A marble rolls down a procedurally built track |
| 29 | 🏋️ **Ball Crush 3D** | Heavy weights crush piles of balls, with a kg counter |
| 30 | 🍮 **Jelly 3D** | Soft-body jelly drops through layers, with a % solid meter |
| 31 | 🔪 **Cut Count 3D** | Objects get sliced again and again, with a cut counter |
| 32 | 🧲 **Magnet 3D** | A magnet pulls thousands of steel balls, power multiplier |
| 33 | 🏗️ **Hydraulic Press 3D** *(new)* | Press vs everyday objects |
| 34 | 🫧 **Liquid Pour 3D** *(new)* | Fluid fills shapes and containers |
| 35 | 🧊 **Shatter 3D** *(new)* | Objects explode into physics fragments |
| 36 | 🪙 **Coin Pusher 3D** *(new)* | Arcade coin pusher, will the stack fall? |

> All mechanics and visuals are built from scratch for Money Maker 911. No third-party app code or assets are copied.

---

## 🧰 Features

### 🎨 Studio & Customization
- Live preview at 60 fps while you edit
- Custom container shapes: circle, hexagon, star, heart, square, triangle, custom SVG
- Full color control: background, container, trails, particles, text (no forced neon)
- Backgrounds: solid, gradient, image, looping video, blur, parallax
- Fonts: any Google Font or local `.ttf`
- Speed, gravity, bounciness, friction, ball size and count sliders
- Hook text on top, counter/timer in the middle, watermark at the bottom, each editable
- Emoji and text tiers (🥚 → 🐣 → 🐔 → 🦅 …)
- Saveable **themes and presets**, plus import/export to share them

### 🖼️ Images & Meme Cut-outs
- Drag in any images or a whole folder for tiers and balls
- **Built-in AI background removal** (BiRefNet / ISNet / U²-Net via ONNX, runs offline)
- Auto crop, auto circle-mask, outline and drop-shadow
- **Sharp pictures** (v0.6.0): photos are loaded at full resolution (phone EXIF rotation respected), cropped
  around the subject (Smart / Centre / Top / Whole picture + zoom) and resized once with Lanczos in premultiplied
  alpha at the exact size they are shown, so there is no blur, no pixelation and no dark halo
- **Premium round balls**: exact anti-aliased circle masks with the rim drawn from the same circle (no jaggies,
  no seams), glossy highlight + 3D shading sliders, picture rim width; the picture rolls with the physics while
  the rim and light stay put
- Cut-out style: **sticker on a disc**, **sticker only** (no circle, smooth round white outline) or **fill the circle**;
  cut-out edges are colour-cleaned so no white/green fringe from the old background
- Caption remover: rejects or crops out images that contain text

```bash
# AI cut-outs from the command line (models download once, then work offline)
python main.py render --image-folder memes/ --cutout isnet-general-use --reject-text
python main.py cutout --in memes/ --out memes_cut/ --model birefnet-general --reject-text
pip install -r requirements-ai.txt   # only needed when running from source
```
- Meme finder helpers: GIPHY search (free key) and bulk folder import

### 🔊 Sound
- Drop in **any sound file**: Myinstants clips, your own recordings, `.mp3 / .wav / .ogg`
- **Myinstants built in**: search, ▶ preview, "Use for tiers", or **✨ Auto fill low → high**. Several clips are
  measured (spectral centroid + fundamental, decoded with the bundled FFmpeg), sorted, and pitch-shifted so tier 1 is
  the lowest and the Final Form the highest. Optional separate drop / final sounds (e.g. `click` / `vine boom`).
  Clips download once to `%APPDATA%\MoneyMaker911\sounds` (`~/.mm911/sounds` on Linux/macOS), never into the repo.
- **Auto pitch** per tier, per bounce, per merge (rising pitch = more satisfying), with per-tier manual overrides
- Melody mode: import a MIDI file and every hit plays the next note
- Volume, reverb and random pitch-jitter so no two videos sound the same
- Optional background music slot (off by default)

### 🏭 Batch Factory
- Queue **10 / 50 / 100+ videos** in one go
- Randomize per video: theme, shape, colors, background, hook, speed, seed
- Seed control: re-render any video exactly the same
- Auto-skip boring runs (e.g. Merge that never reaches the final tier, Escape that never gets out)
- **Duplicate checker**: every new video is compared (perceptual hash of 8 sampled frames) with the videos
  already in the output folder; look-alikes are re-rendered with a new seed or flagged in `titles.csv`.
  `python main.py dedupe --in output [--delete]` checks any folder
- Auto file names, plus a CSV of titles, descriptions and hashtags for every video
- Title templates like `[Theme] Merge [emoji] Will it reach the Final Form? #shorts`

### 🧠 Anti-Repeat Engine (YouTube-friendly)
- Rotates layouts, palettes, shapes, hooks and endings across a batch
- Duplicate checker flags videos that look too similar
- Warns when you use real people, logos or copyrighted clips

### 🎞️ Export
- High quality by default (v0.6.0): x264 `medium`/`slow` at CRF 17 (High) / 14 (Max), NVENC `p6 hq` constant
  quality with a high bitrate ceiling, BT.709 colour conversion with full-precision chroma, correctly tagged so
  YouTube and phones show the colours you picked; frames are drawn at the export size (no rescaling)
- 9:16 vertical at 720p, 1080p, 2K or 4K; 24, 25, 30, 48, 50, 60, 90 or 120 fps; H.264 or H.265; MP4 or MOV; GPU encoding (NVIDIA / Intel / AMD) with CPU fallback
- H.264 / H.265 / AV1 via FFmpeg
- Hardware encoding: **NVIDIA NVENC**, AMD AMF, Intel QSV
- Length presets: 15 s, 30 s, 45 s, 60 s, or "until finished"
- Optional thumbnail frame export

### 📤 Publishing (v0.23.0)
- YouTube Data API v3 upload, resumable, with title, description and tags from your batch's `titles.csv`
- Upload queue: `publish queue output/titles.csv --spread-days 3 --times "10:00,17:30"` schedules every video across days (`publishAt`)
- OAuth token cache (`token.json`) — sign in once, then every upload is one command
- Everything before the API call is offline-testable (`read_titles`, `video_metadata`, `plan_schedule`, `queue_plan`)

---

## 🖥️ Render Engines

Money Maker 911 can render in three places. Pick per batch.

| Engine | Best for | Needs |
|--------|----------|-------|
| 🧮 **Local CPU** | All 2D modes | Any modern PC, 8 GB RAM |
| 🎮 **Local GPU** | 3D modes, fast 2D batches | NVIDIA (GTX 1650+ / RTX), AMD or Intel GPU |
| ☁️ **Google Colab** | Huge batches, heavy 3D, weak PCs | Free or Pro Google account |

```mermaid
flowchart LR
    A[🎨 Studio UI] --> B{Render engine}
    B -->|2D| C[🧮 Local CPU]
    B -->|3D| D[🎮 Local GPU]
    B -->|Cloud| E[☁️ Google Colab T4/L4/A100]
    C --> F[🎞️ FFmpeg encode]
    D --> F
    E --> G[📥 Auto download]
    G --> H[📂 output folder]
    F --> H
```

---

## ⚡ Quick start (one button)

Press **⚡ Quick start** in the dock (or `Ctrl+Q`, or type "quick" in `⌘K`) and answer three things:

1. **What should it make?** — pick a mode; the hook it asks ("Can it reach the jackpot?") is shown, and
   you can pick a look or let the app rotate looks for variety.
2. **How many?** — 1, 5, 10 or 25, with *vary them* and *only the winners* switches.
3. **Upload when finished?** — one switch. The app tells you up front whether YouTube is connected.

Then **Make it**. It renders, and if you left the upload switch on it uploads everything new the
moment the render ends — no second page, no second click. Private by default, never uploaded twice.

![Quick start](docs/ui-pass6-quick-start.png)

## 🔎 Search everything (⌘K)

Press **⌘K** (macOS) or **Ctrl+K** (Windows / Linux) anywhere in the app — or click **Search…** in the
top bar — and type. One box searches:

| You type | It finds |
| --- | --- |
| `upload`, `batch`, `undo` | **Actions** — run them straight from the palette |
| `library`, `colab`, `sounds` | **Pages** — jump to a page or a settings section |
| `gravity`, `length` | **Settings** — any control, by the label you actually see on screen |
| `fruit`, `meme_merge_001` | **Videos** — every render in the library, by title or file name |

`↑` `↓` to move, `↵` to run, `Esc` to close, `?` for the full shortcut sheet.

### ⌨️ Shortcuts

| Keys | What |
| --- | --- |
| `⌘K` / `Ctrl+K` | Search everything (the palette) |
| `Ctrl+Q` | Quick start (render + upload in one button) |
| `Ctrl+R` / `Ctrl+Shift+R` | Render one video / a batch |
| `Ctrl+Shift+P` | Search settings only |
| `Ctrl+P` | Upload the queue to YouTube |
| `Ctrl+L` | My videos |
| `Ctrl+Z` / `Ctrl+Shift+Z` / `Ctrl+Y` | Undo / redo |
| `?` | Shortcut sheet |
| `Esc` | Close whatever is open |

## 📤 Uploading is one click

Tick **Auto-upload after every batch** in *My videos* (or run the palette action) and new renders go to
YouTube by themselves — off by default, private by default, and a video is never uploaded twice. Prefer
to decide yourself? **📤 Upload new videos (N)** uploads everything that is not on YouTube yet, in one
click, with progress and per-video results. Details in [Publish studio](#-publish-studio).

## ☁️ Google Colab GPU Rendering

**On Windows too — no terminal needed.** Sidebar ▸ ☁️ Colab GPU shows what is missing and offers
**⚡ Install for me (one click)**: it sets up WSL2 + Ubuntu, then pipx and the Colab CLI inside it
(Ubuntu 24.04 refuses system pip, so the installer uses pipx), showing every command before it runs
and the live output while it does. Then **Sign in to Google** launches the CLI, catches the consent
URL, opens it *and* shows it in the app with Copy / Open. The sidebar dot is green when Colab is
ready, amber when a sign-in is still needed, grey before that.

Under the hood the same one button packs your project, rents the GPU, renders, downloads the videos
and stops the session — and a preflight refuses to spend compute units until the CLI, sign-in,
notebook and GPU choice are all valid, telling you the one thing to fix.

Money Maker 911 uses the official **[Google Colab CLI](https://github.com/googlecolab/google-colab-cli)** (`google-colab-cli`) to rent a Colab GPU, render your batch, download the videos and shut the GPU down, all automatically. Since v0.23.0 this is implemented: `mm911/colab.py` packs your project into a job zip and drives the whole session; `colab/mm911_render.ipynb` is the notebook that runs on the VM.

```powershell
:: is everything ready? (CLI found? WSL bridge? notebook present?)
MoneyMaker911.exe colab check

:: render one video on a T4 (or a batch: add --count 20)
MoneyMaker911.exe colab render --preset presets\infinite_zoom_stairs.json --gpu T4 --out output
MoneyMaker911.exe colab render --preset presets\fruit_candy.json --count 20 --gpu L4 --out output

:: just pack the job zip (then upload it by hand if you prefer)
MoneyMaker911.exe colab pack --preset presets\fruit_candy.json --out job.zip --count 10

:: quota / compute units
MoneyMaker911.exe colab quota
```

### How it works
1. You press **Render on Colab** and choose a GPU (T4 on free, L4/A100 on Pro).
2. The app packs your project (scene settings, images, sounds) into a job file.
3. It creates a session: `colab new -s mm911 --gpu T4`
4. Uploads the job, installs the renderer: `colab upload` and `colab install`
5. Runs the render notebook: `colab exec -s mm911 -f render.ipynb`
6. Downloads every finished video: `colab download`
7. Stops the session to save your quota: `colab stop -s mm911`

Your login is saved, so you sign in once and every render after that is one click. Colab CLI keeps its session tokens in `~/.config/colab-cli/sessions.json`. The app never uploads your tokens anywhere else.

### ⚠️ Windows note
The Colab CLI officially supports **Linux and macOS only**. On Windows, Money Maker 911 runs it inside **WSL2 (Ubuntu)** for you. Setup is a one-time step:

```powershell
# 1. Install WSL2 with Ubuntu (PowerShell as Administrator), then restart
wsl --install -d Ubuntu
```

```bash
# 2. Inside Ubuntu: install the Colab CLI
sudo apt update && sudo apt install -y python3-pip pipx
pipx install google-colab-cli

# 3. Sign in to Google (opens your browser; default auth is ADC)
#    Install the gcloud CLI first: https://cloud.google.com/sdk/docs/install
gcloud auth application-default login

# 4. Test a T4 GPU
colab new -s test --gpu T4
echo '!nvidia-smi' | colab exec -s test
colab stop -s test
```

After that, Money Maker 911 detects WSL + Colab CLI automatically and shows **☁️ Colab ready** in the status bar.

### Colab limits to know
- Free tier GPUs are not guaranteed and sessions time out. The app retries and resumes unfinished videos.
- Use `colab usage` (or the app's quota panel) to check compute units on Pro.
- Follow [Colab's Terms of Service](https://research.google.com/colaboratory/tos_v6.html).

---

## 💻 Install (Windows)

### Requirements
| | Minimum | Recommended |
|---|---|---|
| OS | Windows 10 64-bit | Windows 11 |
| CPU | 4 cores | 8+ cores |
| RAM | 8 GB | 16 GB+ |
| GPU (2D) | Any | Any |
| GPU (3D) | GTX 1650 / 4 GB VRAM | RTX 3060+ / 8 GB VRAM |
| Disk | 5 GB free | SSD, 50 GB+ for batches |

### Option A: Portable .exe (no install)
1. Download **`MoneyMaker911.exe`** from the [Nightly release](https://github.com/TeamRealHacker/money-maker-911/releases/tag/nightly).
2. Double-click it. FFmpeg is bundled.
3. If Windows SmartScreen shows a warning, click **More info → Run anyway** (the app isn't code-signed yet).

> Needs Microsoft Edge WebView2, which Windows 10/11 already include.

Command line works too:
```powershell
MoneyMaker911.exe render --preset presets\fruit_candy.json --out output\merge.mp4
MoneyMaker911.exe batch --count 20 --out output --length 30 --emoji-set Fruit
MoneyMaker911.exe thumb --preset presets\emoji_fruit.json --out output\thumb.jpg
MoneyMaker911.exe render --image-folder C:\memes\cats --length 45 --out output\cats.mp4

:: Myinstants sounds, picked automatically and laid out low -> high
MoneyMaker911.exe render --myinstants "bubble pop" --out output\bubbles.mp4
MoneyMaker911.exe render --auto-sounds --sound-strategy pitch_up --final-keyword "vine boom" --out output\pop.mp4
MoneyMaker911.exe sounds search boing
MoneyMaker911.exe sounds auto "pop, bubble" --tiers 9

:: deep customization: flags for the common knobs, --set for any setting (export flags --fps --res --codec ... work too)
MoneyMaker911.exe render --preset presets\neon_triangle_combo.json --length 15
MoneyMaker911.exe render --forms 12 --shape triangle --bg-colors "#1a1a40,#7a1fa2,#ff6f61" --bg-angle 60 ^
  --particles confetti --shake 12 --set ball_glow=0.6 --set show_progress_bar=true --out output\custom.mp4
MoneyMaker911.exe batch --count 20 --randomize palette,shape,background,particles,sound_keyword ^
  --sound-keywords "pop,bubble,boing,water drop" --out output
```
Showcase presets: `neon_triangle_combo`, `space_planets_slowmo`, `custom_bowl_confetti`, `minimal_mono_15s`, and the v0.23.0 set `bowling_strike`, `tower_stack`, `bubble_pop`, `hole_eater`, `infinite_zoom_stairs`. Every setting in the app is a key in the preset `.json` (see `mm911/config.py`), so a preset can change anything.

Every video also gets a matching `.jpg` thumbnail (the Final Form moment). Tier image folders are read in name order, so call files `1.png, 2.png, 3.png…`.

### Option B: Run from source
```powershell
winget install Python.Python.3.12
git clone https://github.com/TeamRealHacker/money-maker-911.git
cd money-maker-911
pip install -r requirements.txt
python main.py            # desktop app
python main.py batch --count 10 --out output
python main.py render --preset presets/escape_rings.json --out output/escape.mp4    # 🌀 Escape
python main.py render --mode breaker --set breaker_pattern=heart --out output/breaker.mp4   # 🧱 Breaker
python main.py batch --mode escape --count 20 --dedupe-action flag --out output     # any mode in a batch
python main.py dedupe --in output                                                   # find look-alikes

:: ☁️ render on a Colab GPU (T4 free / L4 & A100 Pro), download, and stop the session
python main.py colab check
python main.py colab render --preset presets/infinite_zoom_stairs.json --gpu T4 --out output
python main.py colab render --preset presets/fruit_candy.json --count 20 --gpu L4 --out output

:: 📤 upload to YouTube (OAuth sign-in on the first run), or schedule a whole batch
python main.py publish check
python main.py publish upload output/merge.mp4 --title "Will it merge?" --tags "shorts,merge"
python main.py publish queue output/titles.csv --spread-days 3 --times "10:00,17:30" --dry-run
python main.py publish queue output/titles.csv --spread-days 3 --times "10:00,17:30"
```

### Using your PC for 3D
1. Update your GPU driver (NVIDIA Game Ready / Studio, AMD Adrenalin, Intel Arc).
2. In **Settings → Render**, pick **Local GPU** and your graphics card.
3. Turn on **Hardware encoding (NVENC/AMF/QSV)** for much faster exports.
4. Weak GPU? Lower **3D quality** to *Fast*, or send the batch to **Colab**.

---

## 🏗️ Tech Stack

| Part | Tech |
|------|------|
| App shell | Python 3.12 + pywebview (Edge WebView2, tiny and fast) |
| UI | HTML/CSS/JS, Apple-style |
| 2D physics | pymunk (Chipmunk2D) |
| Rendering | pygame-ce offscreen, 3× supersampled sprites |
| 3D (planned) | GPU renderer, chosen when 3D work starts |
| Encoding | FFmpeg (x264 / NVENC / AMF / QSV, auto-detected) |
| Background removal | rembg + BiRefNet / ISNet / U²-Net (planned) |
| Packaging | PyInstaller → one portable .exe via GitHub Actions |
| Cloud | Google Colab CLI via WSL2 (planned) |

### 📁 Project structure
```
money-maker-911/
├─ main.py              # app + CLI entry
├─ mm911/
│  ├─ config.py         # every editable setting, palettes, hooks
│  ├─ render.py         # Merge renderer + FFmpeg export (shared by every mode)
│  ├─ render_modes.py   # Escape + Breaker renderers
│  ├─ sprites.py        # high-quality ball sprites (full-res, Lanczos, anti-aliased, premultiplied)
│  ├─ dedupe.py         # duplicate checker (perceptual hashes)
│  ├─ audio.py          # sound loading, pitch, mixing (SoundBank: per-tier sounds)
│  ├─ sounds.py         # Myinstants search / cache / pitch analysis / auto low->high
│  ├─ colab.py          # ☁️ Google Colab GPU rendering (google-colab-cli bridge, job packing)
│  ├─ publish.py        # 📤 YouTube uploader (titles.csv queue, OAuth, resumable upload)
│  ├─ batch.py          # batch factory + titles.csv
│  ├─ modes/merge.py    # 🍉 Merge Evolution physics
│  ├─ modes/escape.py   # 🌀 Escape physics
│  ├─ modes/breaker.py  # 🧱 Breaker physics
│  ├─ modes/registry.py # mode -> simulation + renderer
│  ├─ gui/              # desktop app (splash, onboarding, studio)
│  └─ assets/           # logo, fonts (Poppins, OFL)
├─ presets/             # ready-made looks
├─ colab/               # ☁️ mm911_render.ipynb — the notebook that renders on the Colab VM
├─ docs/                # demo + progress log
└─ .github/workflows/   # portable .exe build
```

---

## 🗺️ Roadmap

- [x] Project plan and repository
- [x] **Phase 1: Core engine** (physics, renderer, audio pitch, FFmpeg export)
- [x] **Phase 2: 🍉 Merge Evolution** (first full mode + studio UI)
- [x] **Phase 3: Batch factory** + title/hashtag CSV + anti-repeat rotation
- [x] **Phase 4: AI cut-outs** + image/meme import
- [x] **Phase 5: Escape ✅, Breaker ✅, Glass Rush ✅, Ghost Escape ✅, Rhythmic ✅, Accumulate ✅**
- [x] **Phase 6: Battle modes** (Flag, Weapon) + all 24 2D modes (Bowling, Tower Stack, Bubble Pop, Hole Eater, Infinite Zoom…)
- [x] **Phase 7: ☁️ Colab GPU rendering** (`colab.py` + `colab/mm911_render.ipynb`, WSL2 bridge)
- [ ] **Phase 8: 3D modes** (Wave, Marble Run, Ball Crush, Jelly, Cut Count, Magnet)
- [ ] **Phase 9: New 3D modes** + YouTube upload queue polish (uploader shipped in v0.23.0)
- [x] Portable .exe via GitHub Actions
- [ ] **Phase 10: Windows installer** + auto-update

---

## ⚖️ Content & Copyright Tips

- Use sounds and images you have the right to use. Clips cut from songs, movies or TV can get **Content ID claims**.
- Avoid real people's faces and club/brand logos in monetized videos.
- YouTube can demonetize "mass-produced or repetitive" content. Use the anti-repeat engine and vary your themes.
- For commercial use of AI cut-outs, stick to the bundled BiRefNet / ISNet / U²-Net models.

---

## 🤝 Contributing

Ideas, bug reports and new mode concepts are welcome. Open an **Issue** or a **Pull Request**.

## 📜 License

[MIT](LICENSE) © 2026 TeamRealHacker

Emoji graphics: [Twemoji](https://github.com/jdecked/twemoji) © Twitter, Inc. and contributors, [CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/). Font: Poppins (SIL OFL).

<div align="center">

**Made for creators who'd rather render than record.**

<sub>made by TeamRealHackers</sub>

⭐ Star the repo to follow progress!

</div>
