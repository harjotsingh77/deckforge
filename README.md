<p align="center"><img src="docs/img/aurora-cards.jpg" width="100%" alt="DeckForge"></p>

<h1 align="center">DeckForge</h1>
<p align="center"><b>Pitch-deck quality presentations from one command.</b><br>
Write the storyline. Get an editable <b>PowerPoint</b>, vector <b>PDF</b> and shareable <b>HTML</b> deck with Gamma/Pitch-level design, web images, GIFs and video.<br>
Works from the terminal and as a <b>Claude skill</b>.</p>

<p align="center"><a href="https://harjotsingh77.github.io/deckforge/">Website</a> · <a href="#quick-start">Quick start</a> · <a href="#use-with-claude">Claude skill</a> · <a href="#layouts">Layouts</a> · <a href="#themes">Themes</a></p>

---

## Why
AI slides usually look like AI slides: topic titles, five bullets and a stock icon. DeckForge is reverse-engineered from Gamma, Beautiful.ai, Presentations.AI, Pitch, Apple keynotes, McKinsey decks, Nancy Duarte and *Storytelling with Data*. It combines a **method** (storyline → layout → design → QA) with an **engine** that enforces it:

- **Action titles** and an answer-first storyline (Pyramid Principle, SCQ, Duarte Sparkline).
- **24 content-matched layouts**: bento cards, KPI hero, 2×2 matrix, TAM/SAM/SOM, pricing, team, timeline, video demo frame and more.
- **8 designed themes** on a 12-column grid with a locked type scale, one accent colour, depth and grain.
- **Native editable PPTX.** Every text element is a real PowerPoint text box, and media are real pictures and movies.
- **Web media.** `image_query` finds and downloads photos (Pexels, Unsplash, Openverse, Wikimedia) with credits. GIFs animate and MP4s play.
- **Decluttered SVG charts** (bar, line, area, donut, grouped) with a "So what" panel.
- **QA lint** catches AI-slop words, weak titles, overflow, tiny text and repeated layouts.

## Quick start
```bash
pip install git+https://github.com/harjotsingh77/deckforge.git
deckforge setup                          # one time: browser + 8 font families + 2,400 icons
deckforge new mydeck.json --type pitch   # pitch | sales | board | lecture | blank
deckforge build mydeck.json --open       # -> mydeck_out/deck.pptx, deck.pdf, deck.html
```
Requires Python 3.9+, on macOS, Windows or Linux. Node is not needed. `ffmpeg` is optional (for video poster frames).

| Command | What it does |
|---|---|
| `deckforge setup` | Installs the rendering browser, fonts and icons |
| `deckforge new deck.json --type pitch` | Starts from a proven structure (YC/Sequoia pitch, sales proposal, board review, lecture) |
| `deckforge build deck.json --open` | Renders PPTX + PDF + HTML + previews and prints QA notes |
| `deckforge build deck.json --theme ivory` | Re-skins the whole deck |
| `deckforge build deck.json --pixel` | Image-only PPTX, 100% identical everywhere |
| `deckforge themes` / `layouts` | Lists themes / layouts |
| `deckforge skill --install` | Installs the Claude skill into `~/.claude/skills/deckforge` |
| `deckforge doctor` | Checks the setup |

## deck.json
```json
{
  "theme": "aurora",
  "meta": {"brand": "ACME · SEED 2026"},
  "slides": [
    {"layout": "cover", "kicker": "Seed round", "title": "Loyalty that *runs itself*", "image_query": "cafe owner at counter"},
    {"layout": "stats", "title": "Retention is the cheapest growth lever SMBs ignore",
     "stats": [{"value": "5×", "label": "cheaper than acquisition"}, {"value": "68%", "label": "never return"}]},
    {"layout": "chart", "title": "Pilot stores *tripled* repeat visits",
     "chart": {"type": "bar", "categories": ["M1","M2","M3","M4"], "series": [{"name": "Visits", "values": [120,180,260,390]}]},
     "takeaway": "3.2× growth with zero extra staff."},
    {"layout": "media", "title": "One dashboard wins customers back", "video": "media/demo.mp4"},
    {"layout": "closing", "title": "Raising *₹2 Cr* to reach 1,000 stores", "actions": ["Book a demo", "Join the round"]}
  ]
}
```
`*words*` are shown in the accent colour. Every slide takes `notes` (speaker notes). See [`examples/`](examples) and the full field reference in [`skill/SKILL.md`](skill/SKILL.md).

## Layouts
`cover` `statement` `section` `agenda` `stats` `kpi` `chart` `cards` `features` `compare` `process` `timeline` `matrix` `market` `quote` `image` `showcase` `media` `gallery` `team` `pricing` `table` `closing`

<p><img src="docs/img/aurora-chart.jpg" width="49%"> <img src="docs/img/consult-matrix.jpg" width="49%"></p>
<p><img src="docs/img/aurora-media.jpg" width="49%"> <img src="docs/img/aurora-pricing.jpg" width="49%"></p>

## Themes
| | | | |
|---|---|---|---|
| <img src="docs/img/aurora-cover.jpg"> **aurora** dark SaaS | <img src="docs/img/obsidian-cover.jpg"> **obsidian** bold startup | <img src="docs/img/ivory-cover.jpg"> **ivory** editorial serif | <img src="docs/img/consult-kpi.jpg"> **consult** exec |
| <img src="docs/img/editorial-statement.jpg"> **editorial** keynote | <img src="docs/img/electric-stats.jpg"> **electric** B2B light | <img src="docs/img/sunset-cover.jpg"> **sunset** marketing | <img src="docs/img/forest-stats.jpg"> **forest** premium |

To use your brand, add `"theme_overrides": {"accent": "#E11D48", "display": "Manrope"}`.

## Use with Claude
[`skill/SKILL.md`](skill/SKILL.md) holds the full method (brief → fact bank → ghost deck → layouts → placement rules → design → media → QA), with the engine embedded.
- **Claude.ai:** upload it under *Settings → Capabilities → Skills*, then ask: *"Make a 12-slide seed pitch deck for my startup."*
- **Claude Code:** run `deckforge skill --install`, or copy `skill/` to `~/.claude/skills/deckforge/`.
- **Other assistants:** paste SKILL.md as the system/project instructions.

## Images, GIFs & video
| Field | Source |
|---|---|
| `image` / `image_query` | local path, URL, or search query (Pexels → Unsplash → Openverse → Wikimedia) |
| `gif` / `gif_query` | local path, URL, or GIPHY search |
| `video` / `video_query` | local MP4, URL, or Pexels video search |

Optional keys: `PEXELS_API_KEY`, `UNSPLASH_ACCESS_KEY`, `GIPHY_API_KEY`. Openverse and Wikimedia need none. Photographer credits are added to the speaker notes automatically.

## Fonts in PowerPoint
The PPTX uses the theme's Google Fonts (Inter, Inter Tight, Fraunces, Manrope, Space Grotesk, Plus Jakarta Sans, Instrument Serif). Install them (free from fonts.google.com) so the deck looks identical on any machine, or build with `--pixel`.

## How it works
1. Each slide is laid out in HTML/CSS on a 1920×1080 grid and rendered in headless Chromium.
2. Text is auto-fitted, then every text element's position, font, size, colour and tracking is measured from the DOM.
3. The art layer is exported as the slide background, and each text element is rebuilt as a native PowerPoint text box on top. Images and videos are inserted as separate media.
4. A vector PDF and a self-contained HTML deck are produced from the same render.

## License
MIT © Harjot Singh. Icons: [Lucide](https://lucide.dev) (ISC). Fonts: SIL Open Font License via Fontsource.
