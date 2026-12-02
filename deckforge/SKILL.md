---
name: deckforge
description: Agency-grade presentation builder (pitch, sales, strategy, QBR, lecture, keynote). Gamma/Pitch-level design with web images, GIFs and video, editable PPTX + PDF + HTML. Use for any PPT, slides or deck request.
---

# DeckForge v2 — agency-grade decks

Reverse-engineered from Gamma, Beautiful.ai, Presentations.AI, Pitch, Genspark/Manus Slides, Apple keynotes, McKinsey/BCG decks, Duarte, and *Storytelling with Data*.

**What separates pro decks from AI slop:**
- **AI slop:** a topic title, five bullets, a stock icon and a flat background.
- **Pro decks:** a takeaway title, one idea, one dominant visual, a locked grid and type scale, one accent colour used only for emphasis, depth (layers, light, texture), real media, and speaker notes that carry the detail.

The method below follows the same pipeline the top tools use: *brief → source facts → storyline → layout per content shape → design system → media → render → QA loop*. Each layer adds the discipline the tools skip.

Never jump to slides. Run the phases in order.

---

## Phase 0 — Brief
Ask at most 4 questions only if they can't be inferred. Otherwise assume and state the assumptions.
- **Audience:** who they are and what they already know.
- **Goal:** "after this deck they will ___".
- **Mode:**
  - **Cinematic:** projected and spoken. ≤ 25 words a slide. Apple-style.
  - **Slidedoc:** sent to be read. ≤ 70 words a slide, with self-explanatory titles. Duarte calls this a *Slidedoc*.
- **Length:** about 1 slide per 1–2 minutes, or the slide count given. Pitch decks run 10–15 slides.
- **Brand:** website, logo, colours, fonts.
- **Sources:** files, data, URLs.
- **Language.**

## Phase 1 — Source content (fact bank)
Source priority:
1. The user's files, notes and data.
2. Connected apps.
3. Web research: 5–15 searches, primary sources first.
4. Your own knowledge, only for stable concepts.

Build `FACT | NUMBER/QUOTE | SOURCE` before writing anything. A number with no source is either labelled "illustrative" or dropped. Hunt for these five things:
- one striking stat (the hook)
- one human story
- one comparison
- one quote
- the "why now"

## Phase 2 — Storyline (ghost deck)
1. **Big Idea:** one sentence holding your point of view and the stakes.
2. **Answer first (Minto Pyramid):** give the conclusion by slide 2–3, then 2–4 MECE pillars.
3. **Open with SCQ:** Situation → Complication → Question → Resolution. For keynotes, use the **Duarte Sparkline** instead: alternate *what is* ↔ *what could be*, then end on the "new bliss" CTA.
4. **Rule of three:** at most 3 sections, 3 takeaways, 3 CTAs. The audience holds about 3–4 items.
5. Write **only action titles**, one per slide: full sentences, ≤ 14 words, with a number where possible. Then run the **Titles Test**: reading the titles alone must tell the whole story.
6. If the user is present, show them the ghost deck to edit before designing.

**Archetype orders**
- **Pitch (YC/Sequoia):** Cover/purpose → Problem → Why now → Solution → Product/demo → Traction → Market → Business model → Competition/why us → Team → Roadmap/use of funds → Ask.
- **Sales:** Their world → Cost of status quo → What could be → Solution → Proof (case/ROI) → Plan & pricing → Next step.
- **Exec/strategy:** Exec summary (answer) → 3 pillars (each: action title + evidence) → Risks → Recommendation → Next steps.
- **QBR/report:** Headline results → KPIs → Wins → Misses + why → Next-quarter plan → Asks.
- **Lecture:** Hook question → Why it matters → Concept 1-2-3 (assertion + visual each) → Example → Mistakes → Recap → Practice.

## Phase 3 — Map each slide to a layout (content shape → layout)

| Content | Layout |
|---|---|
| Deck opener | `cover` (split art/photo; `split:false` for type-only) |
| One bold claim / problem / why now | `statement` |
| Chapter break (decks > 12 slides) | `section` |
| 1–4 striking numbers | `stats` (Apple rule: one number per slide when it matters most → `kpi`) |
| One hero metric + 3 supporting facts | `kpi` |
| Trend / comparison / share | `chart` (bar, line, area, donut, grouped) + `takeaway` |
| 2–6 parallel pillars/features | `cards` (bento; `highlight` one hero; `stat` inside a card) |
| 3–6 features with icons, read-dense | `features` |
| Us vs them / before-after / option A-B | `compare` |
| Steps / how it works (3–5) | `process` |
| Roadmap / history (3–6) | `timeline` (`current` marks "now") |
| Positioning vs competitors | `matrix` (2×2, `us:true`) |
| TAM / SAM / SOM | `market` |
| Customer voice | `quote` |
| Emotion, place, people, product photo | `image` (half-bleed) or `showcase` (full-bleed cinematic) |
| Product demo video / GIF / screenshot | `media` (browser frame + 3 benefit bullets) |
| 2–4 photos/screens with captions | `gallery` |
| People | `team` |
| Plans | `pricing` (`featured` tier) |
| Detailed numbers | `table` (`highlight_col`) |
| Ask / next steps | `closing` (1–3 numbered actions) |
| Agenda (long decks only) | `agenda` |

**Rhythm:**
- Never use the same layout twice in a row.
- Alternate dense ↔ airy slides.
- Put a breather (`statement`, `kpi`, `quote`, `showcase`) every 3–4 slides.
- Put media every 4–5 slides.

## Phase 4 — Placement & composition system (what pros do invisibly)
- **Canvas & grid:** 1920×1080, 128 px side margins, a 12-column grid (it splits into 6+6, 4+4+4, 3×4, 8+4), 26–64 px gutters. Margins are always wider than gutters. Everything snaps to the grid; the engine enforces this.
- **Fixed anchors:** kicker + title sit in the same spot on every content slide (top-left). The footer (brand, page number) and source line are fixed at the bottom. Consistency reads as professional; the eye notices the inconsistencies.
- **Reading paths:**
  - **Z-pattern** for sparse slides: title top-left → visual top-right → takeaway bottom-left → CTA bottom-right.
  - **F-pattern** for dense slides: strongest message top-left, scannable headed chunks.
  - In split layouts, put the key message on the **left** and the evidence on the **right**.
- **Rule of thirds** for photos: put the subject on a third line and the text on the opposite two-thirds. Faces and motion should point *into* the slide, toward the text.
- **One dominant element per slide**, chosen by size, colour or position. Apply Knaflic's test: *"where are your eyes drawn?"* It must be the title's proof.
- **Preattentive emphasis:**
  - The accent colour appears only on what matters: one highlighted bar, the hero card, the `*accent words*` in a title.
  - Everything else is muted. If two things differ, make them very different.
- **Type scale (px at 1920):**

  | Element | Size |
  |---|---|
  | Cover title | 118 |
  | Statement / section | 96–104 |
  | Slide title | 70 (2 lines max) |
  | Card head | 42–52 |
  | Body | 28–32 |
  | Kicker / tag | 17–20, uppercase, tracked |
  | Big numbers | 140–300 |

  Nothing under 24 px (12 pt) except footer and source lines. Headings get negative tracking (−0.02 to −0.035em).
- **Whitespace:** about 40% of a content slide is empty. Duarte's line is "clutter is a failure of design".
- **Depth:** a layered background (soft light orbs, grid or rings), grain texture, cards with a hairline border and a long soft shadow, and a gradient edge on the hero card. Flat, single-colour slides read as cheap.
- **Charts (Storytelling with Data):**
  - Remove borders, gridlines and legends; label data directly.
  - Grey every series except the one that proves the title.
  - The title states the insight, and a "So what" panel restates it.
  - Horizontal bars are best for long category names.
- **Words:**
  - Apple keynotes average a handful of words per slide; corporate slides average about 40.
  - Target ≤ 25 words (cinematic) or ≤ 70 (slidedoc). Detail goes in the speaker notes.
  - Kawasaki's 10/20/30 rule is the floor for pitches: 10 slides, 20 minutes, ≥ 30 pt text.

## Phase 5 — Design system (themes)
Pick a theme by audience. A custom brand dict can override the tokens.

| Theme | Feel | Use |
|---|---|---|
| `aurora` | dark navy, indigo→teal light orbs, Inter Tight | SaaS/AI pitch, tech |
| `obsidian` | black, lime accent, grid, Space Grotesk | bold startup, dev tools |
| `ivory` | warm paper, Fraunces serif, terracotta | strategy, editorial, culture |
| `consult` | white/navy, gradient top rule | exec, consulting, finance |
| `sunset` | peach/lilac light orbs, Plus Jakarta | marketing, consumer, D2C |
| `editorial` | off-white, Instrument Serif, orange | keynote, brand, storytelling |
| `forest` | deep green, gold, rings, Fraunces/Manrope | ESG, finance, premium |
| `electric` | white, electric blue, dots, Manrope | product, B2B SaaS, light mode |

**Brand override:**
```json
"theme": "aurora",
"theme_overrides": {"accent": "#E11D48", "accent2": "#F59E0B", "display": "Manrope", "body": "Inter"}
```
If the user gives a website, read it and pull the primary/secondary colours and font into overrides.

**Inline emphasis in any text:** `*accent words*` renders in the accent colour (italic in serif themes); `**bold**`; `\n` for a line break. Accent at most 2–4 words per title.

## Phase 6 — Media (images, GIFs, video)
Every media slot accepts a path, a URL, or a **search query**, and the engine downloads it.
- **image:** `"image": "path|url"` or `"image_query": "busy indian café counter at night"`.
  - Providers, tried in order: Pexels (`PEXELS_API_KEY`) → Unsplash (`UNSPLASH_ACCESS_KEY`) → Openverse (free, CC, commercial-OK) → Wikimedia Commons.
  - The photographer credit goes into the notes automatically, and the `showcase` layout also shows it on the slide.
- **gif:** `"gif"` or `"gif_query"` (needs `GIPHY_API_KEY`). Animates in PowerPoint and in the HTML deck.
- **video:** `"video": "demo.mp4|url"` or `"video_query"` (needs `PEXELS_API_KEY`). The video is embedded as a real PowerPoint movie with a poster frame, and autoplays in the HTML deck.
- **Product screens:** screenshot the real product (or build an HTML mock and screenshot it with Playwright), then show it in `media` or `gallery`. To make a demo video or GIF, record frames with Playwright and stitch them with ffmpeg.
- **Query writing:**
  - Describe the subject, setting, mood and light, e.g. "young shop owner smiling behind counter, warm light, India".
  - Avoid handshake/puzzle clichés.
  - Use real people only in the user's own photos. Never fake logos, screenshots or customer photos.
- **If media can't be fetched** (offline or a blocked network), the engine draws a designed art panel and prints a QA note.
  - Tell the user to supply images, add API keys, or allow the image domains in their network settings (e.g. `images.pexels.com`, `images.unsplash.com`, `api.openverse.org`, `upload.wikimedia.org`).
- **Media cadence:** about one media slide per 4–5 slides. Always use real photos for people, places and product.

## Phase 7 — Build
1. **Host has a native slide editor/artifact type** (e.g. a Slides artifact) → use it with the storyline and design rules above.
2. **Otherwise use the DeckForge CLI** (fastest) — https://github.com/harjotsingh77/deckforge
```bash
pip install git+https://github.com/harjotsingh77/deckforge.git
deckforge setup                         # one time: browser + fonts + 2,400 icons
deckforge new deck.json --type pitch    # pitch | sales | board | lecture | blank
deckforge build deck.json --open        # -> deck.pptx, deck.pdf, deck.html, previews
```
   Other commands: `deckforge themes`, `deckforge layouts`, `deckforge doctor`, `deckforge build deck.json --theme ivory --pixel`.
   If pip/GitHub are unavailable, save the engine at the bottom of this file as `deckforge.py` and run `python3 deckforge.py deck.json out --assets ./node_modules` (after `pip install python-pptx playwright pillow && python -m playwright install chromium` and `npm i lucide-static @fontsource/inter @fontsource/inter-tight @fontsource/fraunces @fontsource/space-grotesk @fontsource/manrope @fontsource/instrument-serif @fontsource/plus-jakarta-sans`).

   Outputs:
   - `deck.pptx`: the art layer as background, **every text element as a real editable PowerPoint text box** (positions, fonts, colours and tracking measured from the browser), and images/GIFs/videos as separate replaceable media.
   - `deck.pdf`: vector text, pixel-perfect.
   - `deck.html`: a shareable web deck with arrow/click navigation and autoplaying video.
   - `slide_XX.jpg`: previews.
   - `--pixel` makes a non-editable but 100%-faithful PPTX.

**Fonts in PPTX:** text boxes use the theme font names. For identical rendering on another computer, install the same free Google Fonts (Inter, Inter Tight, Fraunces, Manrope, …). Otherwise PowerPoint substitutes a font and the layout stays close. Icons come from lucide (2,400+ icons) and use kebab-case names from lucide.dev, e.g. `brain-circuit`, `qr-code`, `indian-rupee`, `shield-check`.

## Phase 8 — QA loop (non-negotiable)
1. Read the engine's `QA:` lines and fix every one:
   - topic-label titles
   - AI-slop words ("seamless", "leverage", "unlock", "cutting-edge", …)
   - word overload
   - text auto-shrunk > 25% (cut words)
   - tiny text
   - off-slide text
   - repeated layouts
   - missing notes or media
2. **Look at every slide:** build a contact sheet of the `slide_XX.jpg` files and inspect each one at full size. Check for:
   - overflow and collisions
   - an empty-looking zone
   - weak hierarchy
   - accent overuse
   - unreadable contrast on photos
3. **Titles Test**, **3-second test** (main point is obvious instantly), **Cut test** (drop any slide you wouldn't say aloud), **Fact check** (every number is in the fact bank).
4. Rebuild until clean. Then deliver the PPTX (plus PDF/HTML), and list any placeholders or illustrative numbers to replace.

## deck.json reference
```json
{"theme":"aurora","theme_overrides":{},"meta":{"title":"Deck name","brand":"BRAND · CONTEXT 2026"},
 "slides":[
  {"layout":"cover","kicker":"","title":"Big *promise*","subtitle":"","pills":["",""],"byline":"","image_query":"","icon":"sparkles","split":true,"notes":""},
  {"layout":"statement","kicker":"","title":"","body":"","strong":false},
  {"layout":"section","number":1,"kicker":"","title":"","subtitle":""},
  {"layout":"agenda","title":"","items":[""]},
  {"layout":"stats","kicker":"","title":"","stats":[{"value":"68%","label":"","delta":"+12 pts"}],"source":""},
  {"layout":"kpi","kicker":"","title":"","value":"3.2×","label":"","facts":[{"icon":"check","text":""}]},
  {"layout":"chart","kicker":"","title":"","chart":{"type":"bar|line|area|donut|grouped","categories":[],"series":[{"name":"","values":[]}],"highlight":3,"fmt":"%|{:.1f}x|"},"takeaway":"","icon":"trending-up","source":""},
  {"layout":"cards","kicker":"","title":"","cards":[{"icon":"","tag":"","head":"","body":"","stat":"","highlight":false}]},
  {"layout":"features","kicker":"","title":"","items":[{"icon":"","head":"","body":""}]},
  {"layout":"compare","kicker":"","title":"","left":{"head":"","items":[]},"right":{"head":"","items":[]},"winner":"right","badge":"Recommended"},
  {"layout":"process","kicker":"","title":"","steps":[{"icon":"","head":"","body":""}]},
  {"layout":"timeline","kicker":"","title":"","current":1,"events":[{"when":"","head":"","body":""}]},
  {"layout":"matrix","kicker":"","title":"","matrix":{"x_label":"","y_label":"","quadrants":["","","",""],"items":[{"label":"Us","x":0.8,"y":0.85,"us":true},{"label":"Rival","x":0.3,"y":0.6}]},"takeaway":""},
  {"layout":"market","kicker":"","title":"","levels":[{"name":"TAM","value":"","note":""},{"name":"SAM","value":"","note":""},{"name":"SOM","value":"","note":""}]},
  {"layout":"quote","quote":"","author":"","role":""},
  {"layout":"image","kicker":"","title":"","body":"","bullets":[{"icon":"","text":""}],"image_query":"","side":"right"},
  {"layout":"showcase","kicker":"","title":"","body":"","image_query":""},
  {"layout":"media","kicker":"","title":"","video":"demo.mp4","url":"app.product.com","bullets":[{"icon":"","text":""}]},
  {"layout":"gallery","kicker":"","title":"","items":[{"image":"","gif":"","image_query":"","head":"","body":""}]},
  {"layout":"team","kicker":"","title":"","people":[{"name":"","role":"","bio":"","photo":""}]},
  {"layout":"pricing","kicker":"","title":"","tiers":[{"name":"","price":"","period":"/mo","for":"","features":[],"featured":false}]},
  {"layout":"table","kicker":"","title":"","columns":[],"rows":[[]],"highlight_col":1,"source":""},
  {"layout":"closing","kicker":"","title":"","actions":["",""],"contact":""}
 ]}
```
Limits: cards ≤ 6, features ≤ 6, stats ≤ 4, process ≤ 5, timeline ≤ 6, compare items ≤ 5, gallery ≤ 4, team ≤ 4, pricing ≤ 3, closing actions ≤ 3. Text auto-fits its container, but cut words rather than relying on the shrink.

## Engine — save as `deckforge.py`

```python
#!/usr/bin/env python3
"""
DeckForge v2 — agency-grade deck engine.
Design layer = HTML/CSS rendered in Chromium (gradients, depth, icons, SVG charts, real type).
Export = .pptx with the art as background + every text element as a REAL editable PowerPoint
text box (positions/fonts/colours measured from the DOM), plus vector PDF and a shareable HTML deck.

Setup (once):
  pip install python-pptx playwright && python -m playwright install chromium
  npm i lucide-static @fontsource/inter @fontsource/inter-tight @fontsource/fraunces \
        @fontsource/space-grotesk @fontsource/manrope @fontsource/instrument-serif \
        @fontsource/plus-jakarta-sans @fontsource/jetbrains-mono
Run:
  python3 deckforge.py deck.json out_dir [--assets path/to/node_modules] [--pixel]
"""
import json, sys, os, re, base64, html, math, argparse, colorsys

# =====================================================================================
# THEMES — design tokens (reverse-engineered from Gamma / Pitch / Beautiful.ai patterns)
# =====================================================================================
THEMES = {
 "aurora":   dict(dark=1, bg="#070A14", bg2="#0E1430", surface="rgba(255,255,255,0.045)", border="rgba(255,255,255,0.09)",
                  text="#F4F6FF", muted="#8F98B8", accent="#7C8CFF", accent2="#3EE6C1", display="Inter Tight", dw=600, body="Inter", decor="orbs"),
 "obsidian": dict(dark=1, bg="#0A0A0A", bg2="#111111", surface="#141414", border="#262626",
                  text="#FAFAFA", muted="#9E9E9E", accent="#D4FF3A", accent2="#FFFFFF", display="Space Grotesk", dw=600, body="Inter", decor="grid"),
 "ivory":    dict(dark=0, bg="#F6F1E8", bg2="#EFE7DA", surface="#FFFDF8", border="#E4D9C8",
                  text="#1D1A16", muted="#6E655A", accent="#B8430E", accent2="#1F4E5F", display="Fraunces", dw=500, body="Inter", decor="paper", em_italic=1),
 "consult":  dict(dark=0, bg="#FFFFFF", bg2="#F4F7FB", surface="#F5F7FA", border="#E2E8F0",
                  text="#0B1F3A", muted="#5A6B82", accent="#0B5FFF", accent2="#00A389", display="Inter Tight", dw=600, body="Inter", decor="rule"),
 "sunset":   dict(dark=0, bg="#FFF6F1", bg2="#F6EEFF", surface="rgba(255,255,255,0.72)", border="rgba(40,20,70,0.08)",
                  text="#1C1530", muted="#6A6280", accent="#FF5A36", accent2="#7B61FF", display="Plus Jakarta Sans", dw=700, body="Plus Jakarta Sans", decor="orbs"),
 "editorial":dict(dark=0, bg="#F3F2EE", bg2="#EAE8E2", surface="#FFFFFF", border="#DAD7CF",
                  text="#0E0E0E", muted="#6B6A66", accent="#FF4F00", accent2="#0E0E0E", display="Instrument Serif", dw=400, body="Inter", decor="none", em_italic=1, title_scale=1.2),
 "forest":   dict(dark=1, bg="#0C1C15", bg2="#12291F", surface="rgba(255,255,255,0.05)", border="rgba(255,255,255,0.10)",
                  text="#F0F5EE", muted="#98AD9F", accent="#E3B55B", accent2="#6FCF97", display="Fraunces", dw=500, body="Manrope", decor="rings", em_italic=1),
 "electric": dict(dark=0, bg="#FFFFFF", bg2="#F2F5FF", surface="#F5F7FC", border="#E3E8F3",
                  text="#0A0F1F", muted="#5B6478", accent="#2D5BFF", accent2="#00B8F0", display="Manrope", dw=700, body="Manrope", decor="dots"),
}
FONT_PKG = {"Inter": "inter", "Inter Tight": "inter-tight", "Fraunces": "fraunces", "Space Grotesk": "space-grotesk",
            "Manrope": "manrope", "Instrument Serif": "instrument-serif", "Plus Jakarta Sans": "plus-jakarta-sans",
            "JetBrains Mono": "jetbrains-mono"}

W, H = 1920, 1080
ASSETS = os.environ.get("DECKFORGE_ASSETS", os.path.join(os.path.expanduser("~"), ".deckforge", "assets", "node_modules"))

# ---------------------------------------------------------------- helpers
def esc(s): return html.escape(str(s if s is not None else ""))

def md(s):
    """inline markup: *accent words*  **bold**  line breaks with \\n"""
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)
    return s.replace("\n", "<br>")

def hex2rgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def lum(h):
    r, g, b = [c / 255 for c in hex2rgb(h)]
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)

def rgba(h, a): r, g, b = hex2rgb(h); return f"rgba({r},{g},{b},{a})"

_icon_cache = {}
def icon(name, size=40, stroke=1.75):
    name = (name or "sparkles").strip().lower().replace(" ", "-")
    p = os.path.join(ASSETS, "lucide-static", "icons", name + ".svg")
    if not os.path.exists(p): p = os.path.join(ASSETS, "lucide-static", "icons", "sparkles.svg")
    if not os.path.exists(p):   # no icon pack: simple dot
        return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24"><circle cx="12" cy="12" r="5" fill="currentColor"/></svg>'
    if p not in _icon_cache:
        svg = open(p).read()
        svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
        _icon_cache[p] = svg
    svg = _icon_cache[p]
    svg = re.sub(r'width="\d+"', f'width="{size}"', svg, count=1)
    svg = re.sub(r'height="\d+"', f'height="{size}"', svg, count=1)
    return re.sub(r'stroke-width="[\d.]+"', f'stroke-width="{stroke}"', svg, count=1)

def font_faces(families):
    css = []
    for fam in families:
        pkg = FONT_PKG.get(fam)
        if not pkg: continue
        d = os.path.join(ASSETS, "@fontsource", pkg, "files")
        if not os.path.isdir(d): continue
        for f in sorted(os.listdir(d)):
            m = re.match(rf"{pkg}-latin-(\d+)-(normal|italic)\.woff2$", f)
            if not m: continue
            w, st = m.groups()
            if w not in ("300", "400", "500", "600", "700", "800"): continue
            b64 = base64.b64encode(open(os.path.join(d, f), "rb").read()).decode()
            css.append(f"@font-face{{font-family:'{fam}';font-style:{st};font-weight:{w};src:url(data:font/woff2;base64,{b64}) format('woff2')}}")
    return "\n".join(css)

def img_uri(path):
    if not path: return None
    if path.startswith(("http://", "https://", "data:")): return path
    if not os.path.exists(path): return None
    ext = os.path.splitext(path)[1].lower().strip(".").replace("jpg", "jpeg")
    mime = "video/mp4" if ext == "mp4" else "image/svg+xml" if ext == "svg" else f"image/{ext}"
    return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()

GRAIN = ("data:image/svg+xml;utf8," + "<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'>"
         "<feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/></filter>"
         "<rect width='100%' height='100%' filter='url(%23n)' opacity='.55'/></svg>")


# =====================================================================================
# MEDIA — find & download images / GIFs / videos from the web (with credits)
#   image: "path" | "https://..."      image_query: "busy indian cafe counter"
#   gif:   "path" | URL                 gif_query (needs GIPHY_API_KEY)
#   video: "path.mp4" | URL             video_query (needs PEXELS_API_KEY)
# Providers: Pexels (PEXELS_API_KEY), Unsplash (UNSPLASH_ACCESS_KEY), Openverse (free, CC), Wikimedia Commons (free)
# =====================================================================================
import urllib.request, urllib.parse, hashlib, subprocess, shutil
CACHE = ".deckforge_media"
UA = {"User-Agent": "DeckForge/2.0 (presentation builder)"}

def _get(url, headers=None, timeout=20):
    req = urllib.request.Request(url, headers={**UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r: return r.read()

def _save(url, ext=None, headers=None):
    os.makedirs(CACHE, exist_ok=True)
    ext = ext or (os.path.splitext(urllib.parse.urlparse(url).path)[1] or ".jpg")[:5]
    p = os.path.join(CACHE, hashlib.md5(url.encode()).hexdigest()[:16] + ext)
    if not os.path.exists(p): open(p, "wb").write(_get(url, headers))
    return p

def search_image(q, orientation="landscape"):
    """returns (local_path, credit) or (None, reason)"""
    errs = []
    try:
        k = os.environ.get("PEXELS_API_KEY")
        if k:
            j = json.loads(_get(f"https://api.pexels.com/v1/search?per_page=1&orientation={orientation}&query={urllib.parse.quote(q)}", {"Authorization": k}))
            ph = j["photos"][0]; return _save(ph["src"]["large2x"], ".jpg"), f'Photo: {ph["photographer"]} / Pexels'
    except Exception as e: errs.append(f"pexels:{e}")
    try:
        k = os.environ.get("UNSPLASH_ACCESS_KEY")
        if k:
            j = json.loads(_get(f"https://api.unsplash.com/search/photos?per_page=1&orientation={orientation}&query={urllib.parse.quote(q)}", {"Authorization": "Client-ID " + k}))
            ph = j["results"][0]; return _save(ph["urls"]["regular"] + "&w=2000", ".jpg"), f'Photo: {ph["user"]["name"]} / Unsplash'
    except Exception as e: errs.append(f"unsplash:{e}")
    try:
        j = json.loads(_get(f"https://api.openverse.org/v1/images/?page_size=5&aspect_ratio=wide&size=large&license_type=commercial&q={urllib.parse.quote(q)}"))
        ph = j["results"][0]; return _save(ph["url"]), f'Photo: {ph.get("creator") or "unknown"} / {ph.get("license","cc").upper()} via Openverse'
    except Exception as e: errs.append(f"openverse:{e}")
    try:
        j = json.loads(_get("https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search&gsrnamespace=6&gsrlimit=3&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=2000&gsrsearch=" + urllib.parse.quote(q)))
        pg = next(iter(j["query"]["pages"].values()))["imageinfo"][0]
        art = re.sub("<.*?>", "", pg["extmetadata"].get("Artist", {}).get("value", "unknown"))
        return _save(pg["thumburl"]), f"Photo: {art} / Wikimedia Commons"
    except Exception as e: errs.append(f"wikimedia:{e}")
    return None, "; ".join(errs)[:200]

def search_gif(q):
    k = os.environ.get("GIPHY_API_KEY")
    if not k: return None, "no GIPHY_API_KEY"
    try:
        j = json.loads(_get(f"https://api.giphy.com/v1/gifs/search?limit=1&rating=g&api_key={k}&q={urllib.parse.quote(q)}"))
        return _save(j["data"][0]["images"]["original"]["url"], ".gif"), "GIF via GIPHY"
    except Exception as e: return None, str(e)

def search_video(q):
    k = os.environ.get("PEXELS_API_KEY")
    if not k: return None, "no PEXELS_API_KEY"
    try:
        j = json.loads(_get(f"https://api.pexels.com/videos/search?per_page=1&orientation=landscape&query={urllib.parse.quote(q)}", {"Authorization": k}))
        v = j["videos"][0]; f = sorted([x for x in v["video_files"] if x.get("width", 0) <= 1920], key=lambda x: -x.get("width", 0))[0]
        return _save(f["link"], ".mp4"), f'Video: {v["user"]["name"]} / Pexels'
    except Exception as e: return None, str(e)

def resolve(src=None, query=None, kind="image"):
    if src:
        if src.startswith("http"):
            try: return _save(src, ".gif" if kind == "gif" else ".mp4" if kind == "video" else None), None
            except Exception as e: return None, f"download failed {src[:60]}: {e}"
        return (src, None) if os.path.exists(src) else (None, f"missing file {src}")
    if query:
        return {"image": search_image, "gif": search_gif, "video": search_video}[kind](query)
    return None, None

def poster(video):
    p = video + ".poster.jpg"
    if not os.path.exists(p) and shutil.which("ffmpeg"):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-sseof", "-0.3", "-i", video, "-frames:v", "1", p])
    return p if os.path.exists(p) else None

def media_el(path, kind="image", style="", radius=0, bake=False):
    """Media block. In PPTX it becomes a real, replaceable picture/movie (unless bake=True)."""
    if not path: return None
    uri = img_uri(poster(path) if kind == "video" else path)
    inner = (f'<video src="{img_uri(path) if os.path.getsize(path) < 25e6 else ""}" poster="{uri}" data-autoplay="1" muted loop playsinline preload="none" '
             f'style="width:100%;height:100%;object-fit:cover;display:block"></video>') if kind == "video" else ""
    bg = "" if kind == "video" else f"background:url({uri}) center/cover;"
    return (f'<div class="media{" bake" if bake else ""}" data-src="{esc(os.path.abspath(path))}" data-kind="{kind}" '
            f'style="{bg}border-radius:{radius}px;overflow:hidden;{style}">{inner}</div>')

# =====================================================================================
# CSS
# =====================================================================================
def css(t):
    on_acc = "#0A0A0A" if lum(t["accent"]) > 0.45 else "#FFFFFF"
    soft = rgba(t["accent"], 0.14 if t["dark"] else 0.09)
    chart_mute = "rgba(255,255,255,0.16)" if t["dark"] else "rgba(15,20,40,0.12)"
    ts = t.get("title_scale", 1)
    em = "font-style:italic;" if t.get("em_italic") else "font-style:normal;"
    shadow = "0 1px 0 rgba(255,255,255,.04) inset, 0 30px 60px -30px rgba(0,0,0,.6)" if t["dark"] else "0 1px 2px rgba(16,24,40,.04), 0 24px 48px -24px rgba(16,24,40,.14)"
    return f"""
:root{{--bg:{t['bg']};--bg2:{t['bg2']};--surface:{t['surface']};--border:{t['border']};--text:{t['text']};--muted:{t['muted']};
--accent:{t['accent']};--accent2:{t['accent2']};--on-accent:{on_acc};--soft:{soft};--chart-mute:{chart_mute};
--display:'{t['display']}',Inter,system-ui,sans-serif;--body:'{t['body']}',Inter,system-ui,sans-serif;--dw:{t['dw']};--shadow:{shadow}}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#111}}
.slide{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:var(--bg);color:var(--text);font-family:var(--body);
  -webkit-font-smoothing:antialiased;font-feature-settings:"ss01","cv11";page-break-after:always}}
.decor{{position:absolute;inset:0;pointer-events:none;z-index:0}}
.wrap{{position:absolute;inset:0;padding:92px 128px 96px;display:flex;flex-direction:column;z-index:2}}
em{{{em}color:var(--accent);font-weight:inherit}}
strong{{font-weight:700;color:var(--text)}}
.kicker{{font:600 20px/1 var(--body);letter-spacing:.2em;text-transform:uppercase;color:var(--accent);display:flex;align-items:center;gap:14px}}
.kdot{{width:10px;height:10px;border-radius:50%;background:var(--accent);box-shadow:0 0 0 6px var(--soft)}}
.head{{max-width:1560px}}
.title{{font-family:var(--display);font-weight:var(--dw);font-size:{int(70*ts)}px;line-height:1.04;letter-spacing:-0.028em}}
.lead{{font-size:30px;line-height:1.42;color:var(--muted);margin-top:22px;max-width:1250px}}
.body{{flex:1;min-height:0;margin-top:56px;display:flex;flex-direction:column}}
.foot{{position:absolute;left:128px;right:128px;bottom:40px;display:flex;justify-content:space-between;font:500 17px/1 var(--body);color:var(--muted);z-index:3;letter-spacing:.02em}}
.src{{position:absolute;left:128px;bottom:72px;font:400 17px/1.3 var(--body);color:var(--muted);z-index:3;opacity:.85}}
.card{{background:var(--surface);border:1px solid var(--border);border-radius:28px;box-shadow:var(--shadow);position:relative;overflow:hidden}}
.chip{{display:inline-flex;align-items:center;justify-content:center;width:88px;height:88px;border-radius:24px;background:var(--soft);color:var(--accent);flex:none}}
.chip.solid{{background:var(--accent);color:var(--on-accent)}}
.tag{{font:600 17px/1 var(--body);letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}}
.h3{{font-family:var(--display);font-weight:var(--dw);font-size:42px;line-height:1.12;letter-spacing:-0.018em}}
.p{{font-size:28px;line-height:1.42;color:var(--muted)}}
.num{{font-family:var(--display);font-weight:var(--dw);letter-spacing:-0.04em;line-height:.92}}
.grad{{background:linear-gradient(120deg,var(--accent),var(--accent2));-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}}
.pill{{align-self:flex-start;display:inline-flex;align-items:center;gap:10px;padding:12px 22px;border-radius:999px;border:1px solid var(--border);background:var(--surface);font:500 22px/1 var(--body)}}
.hl{{position:absolute;inset:0;border-radius:28px;padding:2px;background:linear-gradient(140deg,var(--accent),transparent 60%);
  -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude}}
.glow{{position:absolute;width:520px;height:520px;border-radius:50%;background:radial-gradient(circle,{rgba(t['accent'],.35)},transparent 65%);filter:blur(30px)}}
.grain{{position:absolute;inset:0;background-image:url("{GRAIN}");opacity:{.07 if t['dark'] else .05};mix-blend-mode:overlay;z-index:1}}
.fit{{overflow:hidden}}
"""

# =====================================================================================
# DECOR — generative art layer (replaces stock photos; varies per slide)
# =====================================================================================
def decor(t, i, strong=False):
    a, b = t["accent"], t["accent2"]; d = t["decor"]; k = 1 if strong else .55
    rnd = lambda s: (math.sin(i * 12.9898 + s * 78.233) * 43758.5453) % 1
    out = []
    if d == "orbs":
        for j, (c, sz) in enumerate([(a, 900), (b, 700), (a, 500)]):
            x = int(rnd(j) * 1500) - 200 if not strong else [1100, 1400, -150][j]
            y = int(rnd(j + 5) * 900) - 300 if not strong else [-250, 500, 650][j]
            out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{sz}px;height:{sz}px;border-radius:50%;'
                       f'background:radial-gradient(circle,{rgba(c, .55 * k)},transparent 62%);filter:blur(60px)"></div>')
    elif d == "grid":
        out.append(f'<div style="position:absolute;inset:0;background-image:linear-gradient({rgba("#ffffff", .06)} 1px,transparent 1px),'
                   f'linear-gradient(90deg,{rgba("#ffffff", .06)} 1px,transparent 1px);background-size:96px 96px;'
                   f'-webkit-mask:radial-gradient(ellipse at {80 if strong else 90}% {20 if strong else 0}%,#000 0%,transparent {70 if strong else 45}%)"></div>')
        out.append(f'<div class="glow" style="right:-160px;top:-200px;opacity:{k}"></div>')
    elif d == "rings":
        cx, cy = (1600, 300) if strong else (1800, 120)
        rings = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{rgba(a, .22 * k * (1 - n / 9))}" stroke-width="1.5"/>' for n, r in enumerate(range(90, 900, 90)))
        out.append(f'<svg width="{W}" height="{H}" style="position:absolute;inset:0">{rings}</svg>')
    elif d == "dots":
        out.append(f'<div style="position:absolute;inset:0;background-image:radial-gradient({rgba(t["accent"], .28)} 1.6px,transparent 1.8px);'
                   f'background-size:34px 34px;-webkit-mask:radial-gradient(ellipse at 100% 0%,#000,transparent {60 if strong else 38}%)"></div>')
    elif d == "paper":
        out.append(f'<div style="position:absolute;right:0;top:0;bottom:0;width:{36 if strong else 14}px;background:{a}"></div>')
    elif d == "rule":
        out.append(f'<div style="position:absolute;left:0;right:0;top:0;height:10px;background:linear-gradient(90deg,var(--accent),var(--accent2))"></div>')
    out.append('<div class="grain"></div>')
    return f'<div class="decor">{"".join(out)}</div>'

def art_panel(t, seed=0, label=None, ic="sparkles", show_icon=True):
    """designed visual used when no photo is supplied (never an ugly '[add image]' box)"""
    a, b = t["accent"], t["accent2"]
    return f'''<div style="position:absolute;inset:0;background:linear-gradient(150deg,{rgba(a,.95)},{rgba(b,.85)});overflow:hidden">
      <div style="position:absolute;width:900px;height:900px;left:-200px;top:{-300+seed*40}px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.35),transparent 60%);filter:blur(40px)"></div>
      <svg width="100%" height="100%" style="position:absolute;inset:0;opacity:.35">{"".join(f'<circle cx="75%" cy="70%" r="{r}" fill="none" stroke="white" stroke-width="1.2"/>' for r in range(80,1000,80))}</svg>
      {"" if not show_icon else f'''<div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:300px;height:300px;border-radius:64px;background:rgba(255,255,255,.16);
        border:1px solid rgba(255,255,255,.4);backdrop-filter:blur(20px);display:flex;align-items:center;justify-content:center;color:white;box-shadow:0 40px 80px -20px rgba(0,0,0,.35)">{icon(ic,140,1.2)}</div>'''}
      <div class="grain"></div></div>'''

# =====================================================================================
# LAYOUTS
# =====================================================================================
class R:
    def __init__(s, t, meta, total): s.t, s.meta, s.total = t, meta, total

    def header(s, d):
        k = f'<div class="kicker t"><span class="kdot"></span>{esc(d["kicker"])}</div>' if d.get("kicker") else ""
        k = k.replace('<div class="kicker t"><span class="kdot"></span>', '<div class="kicker"><span class="kdot"></span><span class="t">') .replace("</div>", "</span></div>", 1) if k else ""
        lead = f'<div class="lead t">{md(d["lead"])}</div>' if d.get("lead") else ""
        return f'<div class="head">{k}<div class="fit" style="margin-top:22px;max-height:{int(170*s.t.get("title_scale",1))}px;padding-bottom:6px"><div class="title t">{md(d["title"])}</div></div>{lead}</div>'

    def foot(s, i, d):
        src = f'<div class="src t">Source: {esc(d["source"])}</div>' if d.get("source") else ""
        return src + f'<div class="foot"><span class="t">{esc(s.meta.get("brand", s.meta.get("title", "")))}</span><span class="t">{i:02d} / {s.total:02d}</span></div>'

    def page(s, i, d, inner, strong=False, bg=None):
        style = f' style="background:{bg}"' if bg else ""
        return f'<section class="slide"{style}>{decor(s.t, i, strong)}{inner}</section>'

    # ---------------------------------------------------------------- cover
    def cover(s, i, d):
        if d.get("split", True):
            vis = media_el(d.get("_image"), d.get("_kind", "image"), "position:absolute;inset:0", 40) or art_panel(s.t, i, ic=d.get("icon", "sparkles"))
            right = f'<div style="position:absolute;right:56px;top:56px;bottom:56px;width:700px;border-radius:40px;overflow:hidden;box-shadow:var(--shadow)">{vis}</div>'
            tw = 960
        else: right, tw = "", 1500
        meta = "".join(f'<span class="pill"><span class="t">{esc(x)}</span></span>' for x in d.get("pills", []))
        inner = f'''{right}<div class="wrap" style="justify-content:center;padding-right:{W-128-tw}px">
          {f'<div class="kicker"><span class="kdot"></span><span class="t">{esc(d["kicker"])}</span></div>' if d.get("kicker") else ""}
          <div class="fit" style="max-height:470px;margin-top:34px"><div class="t num" style="font-size:{int(118*s.t.get('title_scale',1))}px;line-height:.98;letter-spacing:-0.035em">{md(d["title"])}</div></div>
          {f'<div class="lead t" style="font-size:34px;margin-top:36px">{md(d["subtitle"])}</div>' if d.get("subtitle") else ""}
          <div style="display:flex;gap:14px;margin-top:48px;flex-wrap:wrap">{meta}</div>
          {f'<div class="t" style="position:absolute;left:128px;bottom:72px;font:500 22px/1.3 var(--body);color:var(--muted)">{esc(d["byline"])}</div>' if d.get("byline") else ""}
        </div>'''
        return s.page(i, d, inner, strong=True)

    # ---------------------------------------------------------------- section
    def section(s, i, d):
        n = str(d.get("number", "")).zfill(2)
        inner = f'''<div class="wrap" style="justify-content:flex-end">
          <div class="t num" style="position:absolute;right:110px;top:20px;font-size:520px;color:transparent;-webkit-text-stroke:2px {rgba(s.t['accent'],.55)};line-height:1">{n}</div>
          <div class="kicker"><span class="kdot"></span><span class="t">{esc(d.get("kicker", "Chapter " + n))}</span></div>
          <div class="fit" style="max-height:300px;margin-top:26px;max-width:1400px"><div class="t num" style="font-size:104px;line-height:1">{md(d["title"])}</div></div>
          {f'<div class="lead t" style="margin-top:28px">{md(d["subtitle"])}</div>' if d.get("subtitle") else ""}
          <div style="height:60px"></div></div>'''
        return s.page(i, d, inner, strong=True)

    # ---------------------------------------------------------------- statement
    def statement(s, i, d):
        inner = f'''<div class="wrap" style="justify-content:center">
          {f'<div class="kicker"><span class="kdot"></span><span class="t">{esc(d["kicker"])}</span></div>' if d.get("kicker") else ""}
          <div class="fit" style="max-height:520px;margin-top:36px;max-width:1580px"><div class="t num" style="font-size:{int(96*s.t.get('title_scale',1))}px;line-height:1.04;letter-spacing:-0.03em">{md(d["title"])}</div></div>
          {f'<div class="lead t" style="margin-top:44px;font-size:32px">{md(d["body"])}</div>' if d.get("body") else ""}
        </div>{s.foot(i, d)}'''
        return s.page(i, d, inner, strong=d.get("strong", False))

    # ---------------------------------------------------------------- agenda
    def agenda(s, i, d):
        items = d["items"][:8]; half = math.ceil(len(items) / 2) if len(items) > 4 else len(items)
        cols = [items[:half], items[half:]] if len(items) > 4 else [items]
        html_cols = ""
        for ci, col in enumerate(cols):
            rows = "".join(f'''<div style="flex:1;max-height:150px;display:flex;gap:40px;align-items:center;border-top:1px solid var(--border)">
              <div class="t num" style="font-size:60px;color:var(--accent);width:100px">{(ci*half)+j+1:02d}</div>
              <div class="t h3" style="font-size:48px">{md(x)}</div></div>''' for j, x in enumerate(col))
            html_cols += f'<div style="flex:1;display:flex;flex-direction:column">{rows}</div>'
        inner = f'<div class="wrap">{s.header(d)}<div class="body" style="flex-direction:row;gap:80px">{html_cols}</div></div>{s.foot(i, d)}'
        return s.page(i, d, inner)

    # ---------------------------------------------------------------- bento / cards
    def cards(s, i, d):
        cs = d["cards"][:6]; n = len(cs)
        grids = {1: ("1fr", "1fr"), 2: ("1fr 1fr", "1fr"), 3: ("1fr 1fr 1fr", "1fr"), 4: ("1fr 1fr", "1fr 1fr"),
                 5: ("1.25fr 1fr 1fr", "1fr 1fr"), 6: ("1fr 1fr 1fr", "1fr 1fr")}
        gc, gr = grids[n]
        cells = ""
        for j, c in enumerate(cs):
            span = "grid-row:span 2;" if n == 5 and j == 0 else ""
            hero = c.get("highlight") or (n == 5 and j == 0)
            bg = f"background:linear-gradient(160deg,var(--accent),{rgba(s.t['accent2'],.9)});border:none;color:var(--on-accent);" if c.get("highlight") else ""
            mcol = "color:var(--on-accent);opacity:.85;" if c.get("highlight") else ""
            stat = f'<div class="t num" style="font-size:{120 if hero else 84}px;margin-top:auto;{"" if c.get("highlight") else "color:var(--accent)"}">{esc(c["stat"])}</div>' if c.get("stat") else ""
            ic = f'<div class="chip{" solid" if not c.get("highlight") and hero else ""}" style="{ "background:rgba(255,255,255,.2);color:var(--on-accent)" if c.get("highlight") else ""}">{icon(c.get("icon"), 46)}</div>' if c.get("icon") else ""
            tag = f'<div class="tag t" style="{mcol}">{esc(c["tag"])}</div>' if c.get("tag") else ""
            # fill the empty middle: ghost index + oversized line-icon watermark + soft spotlight (Pitch/Linear style)
            wm_col = "rgba(255,255,255,.16)" if c.get("highlight") else rgba(s.t["accent"], .16 if s.t["dark"] else .12)
            ghost = f'''<div style="position:absolute;inset:0;overflow:hidden;border-radius:inherit;pointer-events:none"><div style="position:absolute;right:-34px;top:50%;transform:translateY(-62%);color:{wm_col};pointer-events:none">{icon(c.get("icon") or "sparkles", 300 if n <= 3 else 220, 1)}</div>
               <div class="num" style="position:absolute;left:48px;top:{150 if n <= 3 else 130}px;font-size:{150 if n <= 3 else 104}px;color:transparent;-webkit-text-stroke:1.5px {"rgba(255,255,255,.35)" if c.get("highlight") else rgba(s.t["accent"], .35)};pointer-events:none">{j+1:02d}</div>
               <div style="position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 0%,{"rgba(255,255,255,.18)" if c.get("highlight") else rgba(s.t["accent"], .10)},transparent 60%);pointer-events:none"></div></div>''' if not stat else ""
            cells += f'''<div class="card fit" style="{span}{bg}padding:48px;display:flex;flex-direction:column;gap:20px">
               {ghost}{'<div class="hl"></div>' if hero and not c.get("highlight") else ""}
               <div style="display:flex;justify-content:space-between;align-items:flex-start;position:relative;z-index:2">{ic}{tag}</div>
               <div class="t h3" style="{"font-size:52px;" if hero else "font-size:44px;"}{ "color:var(--on-accent);" if c.get("highlight") else ""}{"margin-top:auto;" if not stat else ""}">{md(c["head"])}</div>
               {f'<div class="t p" style="{mcol}">{md(c["body"])}</div>' if c.get("body") else ""}{stat}</div>'''
        inner = f'''<div class="wrap">{s.header(d)}<div class="body" style="display:grid;grid-template-columns:{gc};grid-template-rows:{gr};gap:26px">{cells}</div></div>{s.foot(i, d)}'''
        return s.page(i, d, inner)

    # ---------------------------------------------------------------- features (icon rows)
    def features(s, i, d):
        fs = d["items"][:6]; cols = 3 if len(fs) in (3, 6) else 2
        cells = "".join(f'''<div class="fit" style="display:flex;gap:30px;align-items:flex-start;padding-top:34px;border-top:1px solid var(--border)">
            <div class="chip">{icon(f.get("icon"), 38)}</div><div style="display:flex;flex-direction:column;gap:14px">
            <div class="t h3" style="font-size:34px">{md(f["head"])}</div><div class="t p">{md(f.get("body",""))}</div></div></div>''' for f in fs)
        inner = f'<div class="wrap">{s.header(d)}<div class="body" style="display:grid;grid-template-columns:repeat({cols},1fr);gap:46px 64px;align-content:center">{cells}</div></div>{s.foot(i, d)}'
        return s.page(i, d, inner)

    # ---------------------------------------------------------------- stats
    def stats(s, i, d):
        st = d["stats"][:4]; n = len(st)
        cells = ""
        for j, k in enumerate(st):
            delta = f'<span class="pill t" style="font-size:20px;padding:10px 18px;color:var(--accent2)">{esc(k["delta"])}</span>' if k.get("delta") else ""
            cells += f'''<div class="fit" style="flex:1;display:flex;flex-direction:column;justify-content:center;padding:20px 0 20px 44px;border-left:{"3px solid var(--accent)" if j==0 else "1px solid var(--border)"}">
                {delta}<div class="t num {"grad" if j==0 else ""}" style="font-size:{200 if n<=2 else 168 if n==3 else 130}px;margin-top:20px">{esc(k["value"])}</div>
                <div class="t p" style="font-size:32px;margin-top:30px;max-width:470px">{md(k["label"])}</div></div>'''
        inner = f'<div class="wrap">{s.header(d)}<div class="body" style="flex-direction:row;gap:56px;align-items:center;padding-bottom:30px"><div style="display:flex;gap:56px;width:100%;height:520px">{cells}</div></div></div>{s.foot(i, d)}'
        return s.page(i, d, inner)

    # ---------------------------------------------------------------- kpi hero
    def kpi(s, i, d):
        facts = "".join(f'''<div style="padding:28px 0;border-top:1px solid var(--border);display:flex;gap:26px;align-items:center">
             <div class="chip" style="width:60px;height:60px;border-radius:18px">{icon(f.get("icon","check"),30)}</div><div class="t p" style="color:var(--text);font-size:27px">{md(f["text"])}</div></div>''' for f in d.get("facts", [])[:3])
        inner = f'''<div class="wrap">{s.header(d)}<div class="body" style="flex-direction:row;gap:90px;align-items:center">
          <div style="flex:1.15"><div class="t num grad" style="font-size:300px">{esc(d["value"])}</div>
            <div class="t p" style="font-size:32px;margin-top:20px;color:var(--text)">{md(d.get("label",""))}</div></div>
          <div style="flex:1">{facts}</div></div></div>{s.foot(i, d)}'''
        return s.page(i, d, inner)

    # ---------------------------------------------------------------- chart (SVG)
    def chart(s, i, d):
        c = d["chart"]; side = d.get("takeaway")
        cw = 1060 if side else 1660; ch = 600
        svg = chart_svg(c, cw, ch, s.t)
        panel = f'''<div class="card fit" style="flex:1;padding:48px;display:flex;flex-direction:column;gap:26px">
            <div class="hl"></div><div class="chip solid">{icon(d.get("icon","trending-up"),40)}</div>
            <div class="tag t" style="color:var(--accent)">So what</div>
            <div class="t h3" style="font-size:50px;line-height:1.14;margin-top:auto">{md(side)}</div></div>''' if side else ""
        inner = f'<div class="wrap">{s.header(d)}<div class="body" style="flex-direction:row;gap:56px;align-items:stretch"><div style="width:{cw}px">{svg}</div>{panel}</div></div>{s.foot(i, d)}'
        return s.page(i, d, inner)

    # ---------------------------------------------------------------- compare
    def compare(s, i, d):
        win = d.get("winner", "right")
        def col(c, w):
            items = "".join(f'''<div style="display:flex;gap:22px;align-items:flex-start;padding:28px 0;border-top:1px solid var(--border)">
                <div style="flex:none;width:48px;height:48px;border-radius:50%;display:flex;align-items:center;justify-content:center;
                  {"background:var(--accent);color:var(--on-accent)" if w else "background:var(--soft);color:var(--muted)"}">{icon("check" if w else "x",24,2.4)}</div>
                <div class="t p" style="font-size:32px;{"color:var(--text)" if w else ""}">{md(x)}</div></div>''' for x in c["items"][:5])
            return f'''<div class="card fit" style="flex:1;padding:50px 52px;{"" if w else "background:transparent;box-shadow:none"}">{'<div class="hl"></div>' if w else ""}
              <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:26px"><div class="t h3" style="font-size:40px;{"color:var(--accent)" if w else "color:var(--muted)"}">{md(c["head"])}</div>
              {f'<span class="pill" style="background:var(--accent);color:var(--on-accent);border:none;font-weight:600"><span class="t">{esc(d.get("badge","Recommended"))}</span></span>' if w else ""}</div>{items}</div>'''
        inner = f'<div class="wrap">{s.header(d)}<div class="body" style="flex-direction:row;gap:30px">{col(d["left"], win=="left")}{col(d["right"], win=="right")}</div></div>{s.foot(i, d)}'
        return s.page(i, d, inner)

    # ---------------------------------------------------------------- process
    def process(s, i, d):
        st = d["steps"][:5]; n = len(st)
        cells = ""
        for j, x in enumerate(st):
            arrow = f'<div style="position:absolute;right:-26px;top:72px;width:36px;height:36px;border-radius:50%;background:var(--bg);border:1px solid var(--border);display:flex;align-items:center;justify-content:center;color:var(--accent);z-index:3">{icon("chevron-right",20,2.4)}</div>' if j < n - 1 else ""
            cells += f'''<div style="flex:1;position:relative"><div class="card fit" style="height:100%;padding:40px 36px;display:flex;flex-direction:column;gap:22px">
              <div style="display:flex;justify-content:space-between;align-items:center"><div class="chip{" solid" if j==n-1 else ""}">{icon(x.get("icon"),38)}</div>
              <div class="t num" style="font-size:56px;color:{rgba(s.t['accent'],.5)}">{j+1:02d}</div></div>
              <div class="t h3" style="margin-top:auto">{md(x["head"])}</div><div class="t p">{md(x.get("body",""))}</div></div>{arrow}</div>'''
        inner = f'<div class="wrap">{s.header(d)}<div class="body" style="flex-direction:row;gap:30px;align-items:center"><div style="display:flex;gap:30px;width:100%;height:560px">{cells}</div></div></div>{s.foot(i, d)}'
        return s.page(i, d, inner)

    # ---------------------------------------------------------------- timeline
    def timeline(s, i, d):
        ev = d["events"][:6]; n = len(ev); now = d.get("current", 0)
        cells = ""
        for j, e in enumerate(ev):
            on = j <= now
            cells += f'''<div class="fit" style="flex:1;display:flex;flex-direction:column;padding-right:24px">
               <div class="t num" style="font-size:76px;color:{"var(--accent)" if on else "var(--muted)"}">{esc(e["when"])}</div>
               <div style="position:relative;height:60px;margin:26px 0 30px"><div style="position:absolute;top:22px;left:0;width:{"18px" if j==n-1 else "calc(100% + 24px)"};height:3px;background:{"var(--accent)" if j<now else "var(--border)"}"></div>
                 <div style="position:absolute;top:10px;left:0;width:28px;height:28px;border-radius:50%;background:{"var(--accent)" if on else "var(--bg)"};border:3px solid {"var(--accent)" if on else "var(--border)"};box-shadow:{"0 0 0 10px var(--soft)" if j==now else "none"}"></div></div>
               <div class="t h3" style="font-size:44px">{md(e["head"])}</div><div class="t p" style="margin-top:16px">{md(e.get("body",""))}</div></div>'''
        inner = f'<div class="wrap">{s.header(d)}<div class="body" style="flex-direction:row;align-items:center">{cells}</div></div>{s.foot(i, d)}'
        return s.page(i, d, inner)

    # ---------------------------------------------------------------- matrix 2x2
    def matrix(s, i, d):
        m = d["matrix"]; size = 560
        dots = ""
        for p in m["items"]:
            x, y = p["x"] * size, (1 - p["y"]) * size; us = p.get("us")
            dots += f'''<div style="position:absolute;left:{x-18 if not us else x-26}px;top:{y-18 if not us else y-26}px;width:{36 if not us else 52}px;height:{36 if not us else 52}px;border-radius:50%;
               background:{"var(--accent)" if us else "var(--chart-mute)"};box-shadow:{"0 0 0 14px var(--soft)" if us else "none"}"></div>
               <div class="t" style="position:absolute;{f"left:{x+38}px" if p["x"]<0.68 or us else f"right:{size-x+30}px;text-align:right"};top:{y-18}px;font:{"700 28px" if us else "500 24px"}/1.2 var(--body);color:{"var(--text)" if us else "var(--muted)"};white-space:nowrap">{esc(p["label"])}</div>'''
        q = m.get("quadrants", ["", "", "", ""])
        qd = "".join(f'<div class="t tag" style="position:absolute;{pos};font-size:16px">{esc(q[k])}</div>' for k, pos in enumerate(["left:24px;top:24px", f"right:24px;top:24px", "left:24px;bottom:24px", "right:24px;bottom:24px"]) if q[k])
        box = f'''<div style="position:relative;width:{size}px;height:{size}px;border-radius:24px;background:var(--surface);border:1px solid var(--border)">
            <div style="position:absolute;left:50%;top:0;bottom:0;border-left:1px dashed var(--border)"></div><div style="position:absolute;top:50%;left:0;right:0;border-top:1px dashed var(--border)"></div>
            <div style="position:absolute;right:0;top:0;width:50%;height:50%;background:var(--soft);border-top-right-radius:24px"></div>{qd}{dots}
            <div class="t tag" style="position:absolute;left:0;right:0;bottom:-48px;text-align:center">{esc(m.get("x_label",""))} →</div>
            <div class="t tag" style="position:absolute;left:-54px;bottom:0;transform:rotate(-90deg);transform-origin:0 0;white-space:nowrap;width:{size}px;text-align:center">{esc(m.get("y_label",""))} →</div></div>'''
        side = f'<div class="card fit" style="flex:1;padding:48px;display:flex;flex-direction:column;gap:24px;align-self:center"><div class="hl"></div><div class="chip solid">{icon("crosshair",40)}</div><div class="t h3" style="font-size:40px">{md(d.get("takeaway",""))}</div></div>' if d.get("takeaway") else ""
        inner = f'<div class="wrap">{s.header(d)}<div class="body" style="flex-direction:row;gap:120px;align-items:center;padding-left:80px;padding-bottom:40px">{box}{side}</div></div>{s.foot(i, d)}'
        return s.page(i, d, inner)

    # ---------------------------------------------------------------- market (TAM SAM SOM)
    def market(s, i, d):
        lv = d["levels"][:3]; sizes = [600, 420, 240]
        circles = "".join(f'<div style="position:absolute;left:50%;bottom:0;transform:translateX(-50%);width:{sizes[j]}px;height:{sizes[j]}px;border-radius:50%;'
                          f'background:{rgba(s.t["accent"], [.12,.28,.95][j])};border:1px solid {rgba(s.t["accent"],.45)}"></div>' for j in range(len(lv)))
        legend = "".join(f'''<div style="display:flex;gap:30px;align-items:center;padding:30px 0;border-top:1px solid var(--border)">
            <div style="width:22px;height:22px;border-radius:50%;background:{rgba(s.t["accent"], [.25,.5,1][j])}"></div>
            <div class="t num" style="font-size:72px;width:300px">{esc(l["value"])}</div>
            <div><div class="t h3" style="font-size:30px">{esc(l["name"])}</div><div class="t p" style="font-size:22px;margin-top:8px">{md(l.get("note",""))}</div></div></div>''' for j, l in enumerate(lv))
        inner = f'<div class="wrap">{s.header(d)}<div class="body" style="flex-direction:row;gap:90px;align-items:center"><div style="position:relative;width:620px;height:600px">{circles}</div><div style="flex:1">{legend}</div></div></div>{s.foot(i, d)}'
        return s.page(i, d, inner)

    # ---------------------------------------------------------------- quote
    def quote(s, i, d):
        ini = "".join(w[0] for w in d.get("author", "A").split()[:2]).upper()
        inner = f'''<div class="wrap" style="justify-content:center;padding-right:260px">
          <div class="num" style="font-family:Georgia,serif;font-size:260px;line-height:.6;color:var(--accent);height:120px">“</div>
          <div class="fit" style="max-height:460px;margin-top:20px"><div class="t" style="font-family:var(--display);font-weight:{min(s.t['dw'],500)};font-size:66px;line-height:1.16;letter-spacing:-0.02em">{md(d["quote"])}</div></div>
          <div style="display:flex;gap:26px;align-items:center;margin-top:56px"><div style="width:84px;height:84px;border-radius:50%;background:linear-gradient(135deg,var(--accent),var(--accent2));display:flex;align-items:center;justify-content:center;font:700 30px var(--body);color:var(--on-accent)"><span class="t">{ini}</span></div>
          <div><div class="t" style="font:600 28px/1.2 var(--body)">{esc(d.get("author",""))}</div><div class="t" style="font:400 24px/1.3 var(--body);color:var(--muted);margin-top:6px">{esc(d.get("role",""))}</div></div></div>
        </div>{s.foot(i, d)}'''
        return s.page(i, d, inner, strong=True)

    # ---------------------------------------------------------------- image / split
    def image(s, i, d):
        left = d.get("side", "right") == "left"
        vis = media_el(d.get("_image"), d.get("_kind", "image"), "position:absolute;inset:0") or art_panel(s.t, i, ic=d.get("icon", "sparkles"))
        pos = "left:0" if left else "right:0"
        bullets = "".join(f'<div style="display:flex;gap:18px;align-items:center;padding:18px 0;border-top:1px solid var(--border)"><div style="color:var(--accent)">{icon(b.get("icon","arrow-right"),30,2)}</div><div class="t p" style="color:var(--text);font-size:27px">{md(b["text"])}</div></div>' for b in d.get("bullets", [])[:4])
        inner = f'''<div style="position:absolute;top:0;bottom:0;{pos};width:840px;overflow:hidden">{vis}</div>
          <div class="wrap" style="{"padding-left:960px" if left else "padding-right:960px"};justify-content:center">
          {f'<div class="kicker"><span class="kdot"></span><span class="t">{esc(d["kicker"])}</span></div>' if d.get("kicker") else ""}
          <div class="fit" style="max-height:330px;margin-top:26px"><div class="t title" style="font-size:66px;margin:0">{md(d["title"])}</div></div>
          {f'<div class="t lead">{md(d["body"])}</div>' if d.get("body") else ""}<div style="margin-top:36px">{bullets}</div></div>'''
        return s.page(i, d, inner)

    # ---------------------------------------------------------------- team
    def team(s, i, d):
        ppl = d["people"][:4]
        cells = ""
        for p in ppl:
            ini = "".join(w[0] for w in p["name"].split()[:2]).upper()
            av = media_el(p.get("_photo"), "image", "width:150px;height:150px", 75) if p.get("_photo") else \
                 f'<div style="width:150px;height:150px;border-radius:50%;background:linear-gradient(135deg,var(--accent),var(--accent2));display:flex;align-items:center;justify-content:center;font:700 52px var(--display);color:var(--on-accent)"><span class="t">{ini}</span></div>'
            cells += f'''<div class="card fit" style="flex:1;padding:46px 40px;display:flex;flex-direction:column;justify-content:center;gap:20px">{av}
              <div class="t h3" style="margin-top:20px">{esc(p["name"])}</div><div class="t tag" style="color:var(--accent)">{esc(p.get("role",""))}</div>
              <div class="t p" style="margin-top:8px">{md(p.get("bio",""))}</div></div>'''
        inner = f'<div class="wrap">{s.header(d)}<div class="body" style="flex-direction:row;gap:28px">{cells}</div></div>{s.foot(i, d)}'
        return s.page(i, d, inner)

    # ---------------------------------------------------------------- pricing
    def pricing(s, i, d):
        cells = ""
        for p in d["tiers"][:3]:
            f = p.get("featured")
            feats = "".join(f'<div style="display:flex;gap:16px;align-items:center;padding:12px 0"><div style="color:{"var(--on-accent)" if f else "var(--accent)"}">{icon("check",26,2.4)}</div><div class="t p" style="font-size:24px;{"color:var(--on-accent)" if f else "color:var(--text)"}">{md(x)}</div></div>' for x in p.get("features", [])[:5])
            st = "background:linear-gradient(165deg,var(--accent),{});border:none;transform:translateY(-18px);".format(rgba(s.t["accent2"], .95)) if f else ""
            cells += f'''<div class="card fit" style="flex:1;padding:48px 46px;display:flex;flex-direction:column;{st}">
              <div style="display:flex;justify-content:space-between;align-items:center"><div class="t h3" style="{"color:var(--on-accent)" if f else ""}">{esc(p["name"])}</div>
              {f'<span class="pill" style="background:rgba(255,255,255,.22);border:none;color:var(--on-accent);font-size:20px;padding:12px 20px"><span class="t" style="font-size:20px">Most popular</span></span>' if f else ""}</div>
              <div style="display:flex;align-items:baseline;gap:12px;margin:34px 0 10px"><div class="t num" style="font-size:96px;{"color:var(--on-accent)" if f else ""}">{esc(p["price"])}</div><div class="t p" style="{"color:var(--on-accent);opacity:.8" if f else ""}">{esc(p.get("period",""))}</div></div>
              <div class="t p" style="margin-bottom:26px;{"color:var(--on-accent);opacity:.85" if f else ""}">{md(p.get("for",""))}</div>
              <div style="border-top:1px solid {"rgba(255,255,255,.3)" if f else "var(--border)"};padding-top:18px">{feats}</div></div>'''
        inner = f'<div class="wrap">{s.header(d)}<div class="body" style="flex-direction:row;gap:28px;padding-top:18px">{cells}</div></div>{s.foot(i, d)}'
        return s.page(i, d, inner)

    # ---------------------------------------------------------------- table
    def table(s, i, d):
        cols, rows = d["columns"], d["rows"]; hl = d.get("highlight_col")
        th = "".join(f'<th style="{"background:var(--accent);color:var(--on-accent);border-top-left-radius:18px;border-top-right-radius:18px" if j==hl else ""}"><span class="t">{esc(c)}</span></th>' for j, c in enumerate(cols))
        trs = ""
        for r, row in enumerate(rows):
            tds = "".join(f'<td style="{"background:var(--soft);font-weight:700;color:var(--text)" if j==hl else ""}{"font-weight:600;color:var(--text)" if j==0 else ""}"><span class="t">{md(v)}</span></td>' for j, v in enumerate(row))
            trs += f"<tr>{tds}</tr>"
        fs = 26 if len(rows) <= 6 else 22
        tbl = f'''<style>.tb{{width:100%;border-collapse:separate;border-spacing:0}}.tb th{{text-align:left;font:600 20px/1 var(--body);letter-spacing:.14em;text-transform:uppercase;color:var(--muted);padding:26px 28px}}
          .tb td{{font-size:{fs}px;color:var(--muted);padding:24px 28px;border-top:1px solid var(--border)}}</style><table class="tb"><tr>{th}</tr>{trs}</table>'''
        inner = f'<div class="wrap">{s.header(d)}<div class="body"><div class="card fit" style="padding:10px 18px 4px">{tbl}</div></div></div>{s.foot(i, d)}'
        return s.page(i, d, inner)

    # ---------------------------------------------------------------- showcase (full-bleed photo, cinematic)
    def showcase(s, i, d):
        vis = media_el(d.get("_image"), d.get("_kind", "image"), "position:absolute;inset:0", 0, bake=True) or art_panel(s.t, i, show_icon=False)
        inner = f"""<div style="position:absolute;inset:0">{vis}</div>
          <div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.78) 0%,rgba(0,0,0,.45) 45%,rgba(0,0,0,0) 75%),linear-gradient(0deg,rgba(0,0,0,.55),transparent 45%)"></div>
          <div class="wrap" style="justify-content:flex-end;padding-right:760px;padding-bottom:130px;color:#fff">
          {f'<div class="kicker" style="color:#fff"><span class="kdot"></span><span class="t">{esc(d["kicker"])}</span></div>' if d.get("kicker") else ""}
          <div class="fit" style="max-height:380px;margin-top:26px"><div class="t num" style="font-size:96px;line-height:1.02;color:#fff">{md(d["title"])}</div></div>
          {f'<div class="t" style="font:400 32px/1.4 var(--body);color:rgba(255,255,255,.82);margin-top:30px">{md(d["body"])}</div>' if d.get("body") else ""}</div>
          {f'<div class="t" style="position:absolute;right:56px;bottom:40px;font:400 15px var(--body);color:rgba(255,255,255,.6);z-index:4">{esc(d["_credit"])}</div>' if d.get("_credit") else ""}"""
        return f'<section class="slide">{inner}</section>'

    # ---------------------------------------------------------------- gallery (2-4 images with captions)
    def gallery(s, i, d):
        its = d["items"][:4]; n = len(its)
        cells = ""
        for j, it in enumerate(its):
            vis = media_el(it.get("_image"), it.get("_kind", "image"), "position:absolute;inset:0", 0) or art_panel(s.t, i + j, ic=it.get("icon", "image"))
            cells += f"""<div style="flex:{1.4 if (n==3 and j==0) else 1};display:flex;flex-direction:column;gap:24px;min-width:0">
               <div class="card" style="flex:1;position:relative;border-radius:28px">{vis}</div>
               <div><div class="t h3" style="font-size:34px">{md(it.get("head",""))}</div>
               {f'<div class="t p" style="font-size:24px;margin-top:8px">{md(it["body"])}</div>' if it.get("body") else ""}</div></div>"""
        inner = f'<div class="wrap">{s.header(d)}<div class="body" style="flex-direction:row;gap:28px">{cells}</div></div>{s.foot(i, d)}'
        return s.page(i, d, inner)

    # ---------------------------------------------------------------- media (video / gif / screenshot in a browser frame)
    def media(s, i, d):
        vis = media_el(d.get("_image"), d.get("_kind", "image"), "position:absolute;left:0;right:0;bottom:0;top:52px", 0) or art_panel(s.t, i, ic=d.get("icon", "play"))
        frame = f"""<div class="card" style="position:relative;width:1060px;height:648px;border-radius:24px;flex:none">
            <div style="position:absolute;left:0;right:0;top:0;height:52px;display:flex;align-items:center;gap:10px;padding-left:22px;border-bottom:1px solid var(--border);background:var(--surface)">
            {''.join(f'<span style="width:14px;height:14px;border-radius:50%;background:{c}"></span>' for c in ['#FF5F57','#FEBC2E','#28C840'])}
            <span style="margin-left:24px;padding:6px 18px;border-radius:8px;background:var(--soft);font:500 16px var(--body);color:var(--muted)">{esc(d.get("url","app.yourproduct.com"))}</span></div>{vis}</div>"""
        pts = "".join(f'<div style="display:flex;gap:20px;align-items:flex-start;padding:22px 0;border-top:1px solid var(--border)"><div class="chip" style="width:56px;height:56px;border-radius:16px">{icon(b.get("icon","check"),28)}</div><div class="t p" style="color:var(--text);font-size:28px;padding-top:8px">{md(b["text"])}</div></div>' for b in d.get("bullets", [])[:4])
        inner = f'<div class="wrap">{s.header(d)}<div class="body" style="flex-direction:row;gap:64px;align-items:center">{frame}<div class="fit" style="flex:1;max-height:640px">{pts}</div></div></div>{s.foot(i, d)}'
        return s.page(i, d, inner)

    # ---------------------------------------------------------------- closing / CTA
    def closing(s, i, d):
        acts = "".join(f'''<div class="card" style="flex:1;padding:36px 36px;display:flex;flex-direction:column;gap:22px">
            <div class="t num" style="font-size:44px;color:var(--accent)">{j+1:02d}</div><div class="t h3" style="font-size:38px">{md(a)}</div></div>''' for j, a in enumerate(d.get("actions", [])[:3]))
        inner = f'''<div class="wrap" style="justify-content:center">
          {f'<div class="kicker"><span class="kdot"></span><span class="t">{esc(d["kicker"])}</span></div>' if d.get("kicker") else ""}
          <div class="fit" style="max-height:330px;margin-top:30px;max-width:1500px"><div class="t num" style="font-size:{int(100*s.t.get('title_scale',1))}px;line-height:1.02">{md(d["title"])}</div></div>
          <div style="display:flex;gap:26px;margin-top:64px">{acts}</div>
          {f'<div class="t" style="margin-top:52px;font:500 26px/1 var(--body);color:var(--muted)">{esc(d["contact"])}</div>' if d.get("contact") else ""}</div>'''
        return s.page(i, d, inner, strong=True)

# =====================================================================================
# SVG CHARTS
# =====================================================================================
def fmt(v, f):
    if f == "%": return f"{v:g}%"
    if f and "{" in f: return f.format(v)
    return f"{v:,.0f}" if isinstance(v, (int, float)) and abs(v) >= 100 else f"{v:g}"

def chart_svg(c, w, h, t):
    kind = c.get("type", "bar"); cats = c["categories"]; ser = c["series"]; f = c.get("fmt", "")
    vals = ser[0]["values"]; hl = c.get("highlight", len(vals) - 1)
    A, B, M = t["accent"], t["accent2"], "var(--chart-mute)"
    font = "font-family:var(--body)"
    if kind in ("bar", "hbar") and len(ser) == 1:
        n = len(vals); pad_b, pad_t = 70, 70; ch = h - pad_b - pad_t; mx = max(vals) * 1.05
        gap = w / n; bw = min(140, gap * 0.58); out = []
        for k, v in enumerate(vals):
            bh = ch * v / mx; x = k * gap + (gap - bw) / 2; y = pad_t + ch - bh; on = k == hl
            fill = "url(#gA)" if on else M
            out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="16" fill="{fill}"/>')
            out.append(f'<text x="{x+bw/2:.1f}" y="{y-22:.1f}" text-anchor="middle" style="{font};font-size:{34 if on else 28}px;font-weight:{700 if on else 500};fill:{"var(--text)" if on else "var(--muted)"}">{esc(fmt(v,f))}</text>')
            out.append(f'<text x="{x+bw/2:.1f}" y="{h-20}" text-anchor="middle" style="{font};font-size:24px;fill:var(--muted)">{esc(cats[k])}</text>')
        out.append(f'<line x1="0" x2="{w}" y1="{pad_t+ch}" y2="{pad_t+ch}" stroke="var(--border)" stroke-width="2"/>')
        body = "".join(out)
    elif kind in ("line", "area"):
        pad_l, pad_r, pad_t, pad_b = 20, 90, 70, 70; cw, ch = w - pad_l - pad_r, h - pad_t - pad_b
        allv = [v for s_ in ser for v in s_["values"]]; mx, mn = max(allv) * 1.08, min(0, min(allv))
        body = "".join(f'<line x1="{pad_l}" x2="{w-pad_r}" y1="{pad_t+ch*g/4:.0f}" y2="{pad_t+ch*g/4:.0f}" stroke="var(--border)" stroke-dasharray="{"0" if g==4 else "4 8"}"/>' for g in range(5))
        for si, s_ in enumerate(ser):
            pts = [(pad_l + cw * k / (len(s_["values"]) - 1), pad_t + ch - ch * (v - mn) / (mx - mn)) for k, v in enumerate(s_["values"])]
            dpath = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
            for k in range(1, len(pts)):
                p0 = pts[k - 2] if k > 1 else pts[k - 1]; p1, p2 = pts[k - 1], pts[k]; p3 = pts[k + 1] if k + 1 < len(pts) else p2
                c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6); c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
                dpath += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
            col = [A, B, t["muted"]][si % 3]
            if si == 0: body += f'<path d="{dpath} L{pts[-1][0]:.1f},{pad_t+ch} L{pts[0][0]:.1f},{pad_t+ch} Z" fill="url(#gArea)"/>'
            body += f'<path d="{dpath}" fill="none" stroke="{col}" stroke-width="{6 if si==0 else 4}" stroke-linecap="round"/>'
            lx, ly = pts[-1]
            body += f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="12" fill="var(--bg)" stroke="{col}" stroke-width="5"/>'
            body += f'<text x="{lx:.1f}" y="{ly-30:.1f}" text-anchor="middle" style="{font};font-size:32px;font-weight:700;fill:var(--text)">{esc(fmt(s_["values"][-1],f))}</text>'
            if len(ser) > 1: body += f'<text x="{lx+20:.1f}" y="{ly+10:.1f}" style="{font};font-size:22px;fill:{col}">{esc(s_["name"])}</text>'
        step = max(1, len(cats) // 6)
        body += "".join(f'<text x="{pad_l + cw*k/(len(cats)-1):.1f}" y="{h-20}" text-anchor="middle" style="{font};font-size:24px;fill:var(--muted)">{esc(cats[k])}</text>' for k in range(0, len(cats), step))
    elif kind == "donut":
        tot = sum(vals); r = min(w, h) / 2 - 40; cx, cy = r + 40, h / 2; circ = 2 * math.pi * r; off = 0; body = ""
        cols = [A, B, t["muted"], rgba(A, .5), rgba(B, .5)]
        for k, v in enumerate(vals):
            ln = circ * v / tot
            body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{cols[k%5]}" stroke-width="64" stroke-dasharray="{ln-6:.1f} {circ:.1f}" stroke-dashoffset="{-off:.1f}" transform="rotate(-90 {cx} {cy})"/>'
            off += ln
        body += f'<text x="{cx}" y="{cy+10}" text-anchor="middle" style="font-family:var(--display);font-size:86px;font-weight:700;fill:var(--text)">{esc(fmt(vals[0]/tot*100,"%").split(".")[0].rstrip("%")+"%")}</text>'
        body += f'<text x="{cx}" y="{cy+58}" text-anchor="middle" style="{font};font-size:24px;fill:var(--muted)">{esc(cats[0])}</text>'
        lx = cx + r + 110
        for k, cat in enumerate(cats):
            y = cy - (len(cats) - 1) * 40 + k * 80
            body += f'<rect x="{lx}" y="{y-14}" width="28" height="28" rx="8" fill="{cols[k%5]}"/><text x="{lx+48}" y="{y+10}" style="{font};font-size:28px;fill:var(--text)">{esc(cat)}</text><text x="{w-10}" y="{y+10}" text-anchor="end" style="{font};font-size:28px;font-weight:700;fill:var(--text)">{esc(fmt(vals[k],f))}</text>'
    else:   # grouped bars
        n = len(cats); m = len(ser); pad_b, pad_t = 110, 60; ch = h - pad_b - pad_t; mx = max(v for s_ in ser for v in s_["values"]) * 1.08
        gap = w / n; bw = min(70, gap * 0.7 / m); body = ""
        cols = [A, B, t["muted"]]
        for k in range(n):
            for j, s_ in enumerate(ser):
                v = s_["values"][k]; bh = ch * v / mx; x = k * gap + (gap - bw * m) / 2 + j * bw; y = pad_t + ch - bh
                body += f'<rect x="{x+3:.1f}" y="{y:.1f}" width="{bw-6:.1f}" height="{bh:.1f}" rx="10" fill="{cols[j%3]}"/>'
                body += f'<text x="{x+bw/2:.1f}" y="{y-14:.1f}" text-anchor="middle" style="{font};font-size:22px;fill:var(--muted)">{esc(fmt(v,f))}</text>'
            body += f'<text x="{k*gap+gap/2:.1f}" y="{pad_t+ch+44}" text-anchor="middle" style="{font};font-size:24px;fill:var(--muted)">{esc(cats[k])}</text>'
        body += "".join(f'<rect x="{j*260}" y="{h-34}" width="24" height="24" rx="6" fill="{cols[j%3]}"/><text x="{j*260+36}" y="{h-14}" style="{font};font-size:24px;fill:var(--text)">{esc(s_["name"])}</text>' for j, s_ in enumerate(ser))
    defs = f'''<defs><linearGradient id="gA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{A}"/><stop offset="1" stop-color="{B}"/></linearGradient>
      <linearGradient id="gArea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{A}" stop-opacity=".35"/><stop offset="1" stop-color="{A}" stop-opacity="0"/></linearGradient></defs>'''
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="overflow:visible">{defs}{body}</svg>'

# =====================================================================================
# BUILD PIPELINE
# =====================================================================================
FIT_JS = """() => {
  const rep=[];
  document.querySelectorAll('.fit').forEach(box=>{
    let guard=0;
    const tol=()=>{let m=0;box.querySelectorAll('.t').forEach(e=>m=Math.max(m,parseFloat(getComputedStyle(e).fontSize)));return Math.max(6,m*0.22)};
    while((box.scrollHeight>box.clientHeight+tol()||box.scrollWidth>box.clientWidth+6)&&guard<30){
      box.querySelectorAll('.t').forEach(el=>{const fs=parseFloat(getComputedStyle(el).fontSize);el.style.fontSize=(fs*0.95)+'px'});guard++}
    if(guard>=30) rep.push('Overflow not resolved: '+box.innerText.slice(0,60));
    else if(guard>6) rep.push('Text shrunk '+Math.round((1-Math.pow(.95,guard))*100)+'% to fit (cut words): '+box.innerText.slice(0,50).replace(/\\n/g,' '));
  });
  document.querySelectorAll('.t').forEach(el=>{const r=el.getBoundingClientRect(),fs=parseFloat(getComputedStyle(el).fontSize);
    if(r.right>1922||r.bottom>1082||r.left<-2) rep.push('Off-slide text: '+el.innerText.slice(0,40));
    if(fs<19 && el.innerText.trim().length>3 && !el.closest('.foot') && !el.classList.contains('src') && !el.classList.contains('tag')) rep.push('Tiny text ('+Math.round(fs/2)+'pt): '+el.innerText.slice(0,40));});
  return rep; }"""

EXTRACT_JS = """() => {
  const out=[];
  document.querySelectorAll('.t').forEach(el=>{
    const r=el.getBoundingClientRect(); if(r.width<1||r.height<1) return;
    const cs=getComputedStyle(el); const runs=[];
    const walk=(n,c)=>{ if(n.nodeType===3){ const tx=n.textContent.replace(/\\s+/g,' '); if(tx) runs.push({text:tx,color:c.fill||c.color,weight:c.fontWeight,italic:c.fontStyle==='italic',size:parseFloat(c.fontSize),family:c.fontFamily}); }
      else if(n.nodeType===1){ if(n.tagName==='BR'){runs.push({text:'\\n'});return;} const c2=getComputedStyle(n);
        let col=c2.color; if(c2.webkitTextFillColor&&c2.webkitTextFillColor.startsWith('rgba(0, 0, 0, 0')) col='GRAD';
        n.childNodes.forEach(k=>walk(k,{color:col,fontWeight:c2.fontWeight,fontStyle:c2.fontStyle,fontSize:c2.fontSize,fontFamily:c2.fontFamily})); } };
    walk(el,{});
    out.push({x:r.left,y:r.top,w:r.width,h:r.height,align:cs.textAlign,lh:parseFloat(cs.lineHeight)/parseFloat(cs.fontSize)||1.2,
      ls:parseFloat(cs.letterSpacing)||0,upper:cs.textTransform==='uppercase',runs});
  });
  return out; }"""

MEDIA_JS = """() => [...document.querySelectorAll('.media:not(.bake)')].map(m=>{const r=m.getBoundingClientRect();
  return {x:r.left,y:r.top,w:r.width,h:r.height,src:m.dataset.src,kind:m.dataset.kind,radius:parseFloat(getComputedStyle(m).borderTopLeftRadius)||0}})"""

def add_media(slide, m, px):
    from pptx.util import Emu
    from pptx.enum.shapes import MSO_SHAPE
    x, y, w, h = [Emu(int(v * px)) for v in (m["x"], m["y"], m["w"], m["h"])]
    src = m["src"]
    if m["kind"] == "video":
        pic = slide.shapes.add_movie(src, x, y, w, h, poster_frame_image=poster(src), mime_type="video/mp4")
        return
    pic = slide.shapes.add_picture(src, x, y, w, h)       # GIFs keep animating in PowerPoint
    try:
        from PIL import Image
        iw, ih = Image.open(src).size; ir, br = iw / ih, m["w"] / m["h"]
        if ir > br: c = (1 - br / ir) / 2; pic.crop_left = pic.crop_right = c
        else: c = (1 - ir / br) / 2; pic.crop_top = pic.crop_bottom = c
    except Exception: pass
    if m["radius"] > 1:
        pic.auto_shape_type = MSO_SHAPE.OVAL if m["radius"] >= min(m["w"], m["h"]) / 2 - 1 else MSO_SHAPE.ROUNDED_RECTANGLE
        if pic.auto_shape_type == MSO_SHAPE.ROUNDED_RECTANGLE:
            pic._element.spPr.prstGeom.avLst.getparent()  # ensure exists
            from lxml import etree
            av = pic._element.spPr.prstGeom.find("{http://schemas.openxmlformats.org/drawingml/2006/main}avLst")
            gd = etree.SubElement(av, "{http://schemas.openxmlformats.org/drawingml/2006/main}gd", name="adj", fmla=f"val {int(m['radius'] / min(m['w'], m['h']) * 100000)}")

HIDE_CSS = ".t,.t *{color:transparent!important;-webkit-text-fill-color:transparent!important;-webkit-text-stroke:0!important}"

def parse_color(c, t):
    if c == "GRAD": return t["accent"].lstrip("#"), 1.0
    m = re.match(r"rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)", c or "")
    if not m: return t["text"].lstrip("#"), 1.0
    r, g, b = [int(float(x)) for x in m.groups()[:3]]; a = float(m.group(4)) if m.group(4) else 1.0
    return f"{r:02X}{g:02X}{b:02X}", a

def _launch(p):
    """bundled Playwright Chromium first, then any installed Chrome/Edge"""
    try: return p.chromium.launch()
    except Exception as first:
        for ch in ("chrome", "msedge"):
            try: return p.chromium.launch(channel=ch)
            except Exception: pass
        for exe in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"):
            if os.path.exists(exe): return p.chromium.launch(executable_path=exe)
        raise RuntimeError("No browser found. Run: deckforge setup") from first

def build(spec, out_dir, pixel=False):
    from playwright.sync_api import sync_playwright
    from pptx import Presentation
    from pptx.util import Emu, Pt
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
    from pptx.oxml.ns import qn

    os.makedirs(out_dir, exist_ok=True)
    th = spec.get("theme", "aurora")
    t = dict(THEMES[th]) if isinstance(th, str) else {**THEMES["aurora"], **th}
    t.update(spec.get("theme_overrides", {}))
    meta = spec.get("meta", {}); slides = spec["slides"]; n = len(slides)
    media_issues = []
    def _res(obj, label):
        for kind in ("video", "gif", "image"):
            if obj.get(kind) or obj.get(kind + "_query"):
                p, info = resolve(obj.get(kind), obj.get(kind + "_query"), kind)
                if p: obj["_image"], obj["_kind"] = p, kind; obj["_credit"] = info if info and not obj.get(kind) else None
                else: media_issues.append(f"{label}: {kind} not found ({info}) — designed placeholder used")
                return
    for i, d in enumerate(slides, 1):
        _res(d, f"S{i}")
        for it in d.get("items", []) if isinstance(d.get("items"), list) else []:
            if isinstance(it, dict): _res(it, f"S{i} item")
        for p in d.get("people", []):
            if p.get("photo") or p.get("photo_query"):
                ph, info = resolve(p.get("photo"), p.get("photo_query"), "image")
                if ph: p["_photo"] = ph
        if d.get("_credit"): d["notes"] = (d.get("notes", "") + f"\n[{d['_credit']}]").strip()
    r = R(t, meta, n)
    style = font_faces({t["display"], t["body"]}) + css(t)
    pages = []
    for i, d in enumerate(slides, 1):
        fn = getattr(r, d.get("layout", "cards"))
        pages.append(fn(i, d))
    doc = lambda body, extra="": f'<!doctype html><html><head><meta charset="utf-8"><style>{style}{extra}</style></head><body>{body}</body></html>'

    issues = lint(spec) + media_issues
    prs = Presentation(); prs.slide_width, prs.slide_height = Emu(12192000), Emu(6858000)
    px = 12192000 / W   # EMU per CSS px
    blank = prs.slide_layouts[6]
    with sync_playwright() as p:
        br = _launch(p)
        pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1.5)
        fitted = []
        for i, html_s in enumerate(pages, 1):
            pg.set_content(doc(html_s)); pg.evaluate("document.fonts.ready")
            for msg in pg.evaluate(FIT_JS): issues.append(f"S{i}: {msg}")
            fitted.append(pg.evaluate("document.querySelector('.slide').outerHTML"))
            full = os.path.join(out_dir, f"slide_{i:02d}.jpg"); pg.screenshot(path=full, type="jpeg", quality=90)
            s = prs.slides.add_slide(blank)
            if pixel:
                s.shapes.add_picture(full, 0, 0, prs.slide_width, prs.slide_height)
            else:
                texts = pg.evaluate(EXTRACT_JS)
                medias = pg.evaluate(MEDIA_JS)
                pg.add_style_tag(content=HIDE_CSS + ".media:not(.bake){visibility:hidden!important}")
                bgp = os.path.join(out_dir, f"_bg_{i:02d}.jpg"); pg.screenshot(path=bgp, type="jpeg", quality=88)
                s.shapes.add_picture(bgp, 0, 0, prs.slide_width, prs.slide_height)
                for m in medias:
                    add_media(s, m, px)
                for tx in texts:
                    if not any(rn.get("text", "").strip() for rn in tx["runs"]): continue
                    slack = tx["w"] * 0.06 + 6
                    x = tx["x"] - (slack / 2 if tx["align"] == "center" else slack if tx["align"] in ("right", "end") else 0)
                    tb = s.shapes.add_textbox(Emu(int(x * px)), Emu(int(tx["y"] * px)), Emu(int((tx["w"] + slack) * px)), Emu(int(tx["h"] * px)))
                    tf = tb.text_frame; tf.word_wrap = True
                    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
                    tf.vertical_anchor = MSO_ANCHOR.TOP
                    para = tf.paragraphs[0]
                    para.alignment = {"center": PP_ALIGN.CENTER, "right": PP_ALIGN.RIGHT, "end": PP_ALIGN.RIGHT}.get(tx["align"], PP_ALIGN.LEFT)
                    para.line_spacing = max(0.8, min(tx["lh"], 2.0))
                    first = True
                    for rn in tx["runs"]:
                        txt = rn.get("text", "")
                        if txt == "\n": para = tf.add_paragraph(); para.alignment = tf.paragraphs[0].alignment; para.line_spacing = tf.paragraphs[0].line_spacing; continue
                        if first: txt = txt.lstrip(); first = False
                        if tx["upper"]: txt = txt.upper()
                        run = para.add_run(); run.text = txt
                        f = run.font; f.size = Pt(round(rn["size"] * 0.5 * 2) / 2)
                        f.bold = int(rn["weight"]) >= 600; f.italic = rn["italic"]
                        fam = re.split(r",", rn["family"])[0].strip().strip("'\"")
                        f.name = fam
                        col, a = parse_color(rn["color"], t); f.color.rgb = RGBColor.from_string(col)
                        if tx["ls"]: run._r.get_or_add_rPr().set("spc", str(int(tx["ls"] * 0.5 * 100)))
            if slides[i - 1].get("notes"): s.notes_slide.notes_text_frame.text = slides[i - 1]["notes"]
        # vector PDF + shareable HTML deck
        deck_html = doc("".join(fitted), "@page{size:1920px 1080px;margin:0}body{background:#fff}.grain{display:none}")
        pg2 = br.new_page(viewport={"width": W, "height": H})
        pg2.set_content(deck_html); pg2.evaluate("document.fonts.ready")
        pg2.pdf(path=os.path.join(out_dir, "deck.pdf"), width="1920px", height="1080px", print_background=True)
        br.close()
    prs.save(os.path.join(out_dir, "deck.pptx"))
    viewer = """<style>html,body{margin:0;height:100%;background:#0b0b0b;overflow:hidden}.slide{position:absolute;left:50%;top:50%;transform-origin:center;display:none}.slide.on{display:block}
      .bar{position:fixed;bottom:14px;left:50%;transform:translateX(-50%);color:#999;font:13px system-ui}</style>
      <script>let i=0;const S=()=>document.querySelectorAll('.slide');function show(){const s=S();s.forEach((e,k)=>e.classList.toggle('on',k===i));
      const k=Math.min(innerWidth/1920,innerHeight/1080);s.forEach(e=>e.style.transform=`translate(-50%,-50%) scale(${k})`);document.querySelector('.bar').textContent=(i+1)+' / '+s.length;
      s.forEach((e,k)=>e.querySelectorAll('video').forEach(v=>{if(k===i){v.play().catch(()=>{})}else v.pause()}))}
      addEventListener('keydown',e=>{if(['ArrowRight','PageDown',' '].includes(e.key))i=Math.min(i+1,S().length-1);if(['ArrowLeft','PageUp'].includes(e.key))i=Math.max(i-1,0);show()});
      addEventListener('click',e=>{i=e.clientX>innerWidth/2?Math.min(i+1,S().length-1):Math.max(i-1,0);show()});addEventListener('resize',show);addEventListener('load',show)</script>"""
    open(os.path.join(out_dir, "deck.html"), "w").write(doc("".join(fitted) + '<div class="bar"></div>', "").replace("</head>", viewer + "</head>"))
    for f in os.listdir(out_dir):
        if f.startswith("_bg_"): os.remove(os.path.join(out_dir, f))
    return issues

# =====================================================================================
# LINT — anti AI-slop checks
# =====================================================================================
SLOP = ["revolutionize", "cutting-edge", "seamless", "leverage", "unlock", "game-changer", "robust", "synergy", "in today's fast-paced",
        "delve", "empower", "holistic", "next-generation", "world-class", "innovative solution", "elevate"]
def lint(spec):
    iss = []; sl = spec["slides"]
    if sl[0].get("layout") != "cover": iss.append("Slide 1 should be a cover")
    if sl[-1].get("layout") not in ("closing", "statement"): iss.append("End on a closing/CTA slide, not 'Thank you'")
    for i, d in enumerate(sl, 1):
        ttl = re.sub(r"\*", "", d.get("title", d.get("quote", "")))
        if d.get("layout") not in ("cover", "section", "quote", "agenda", "closing") and len(ttl.split()) < 4:
            iss.append(f"S{i}: '{ttl}' is a topic label — write an action title (the takeaway as a sentence)")
        if len(ttl.split()) > 15: iss.append(f"S{i}: title {len(ttl.split())} words — cut to <= 14")
        blob = json.dumps({k: v for k, v in d.items() if k not in ("notes", "layout", "chart", "source", "image")}, ensure_ascii=False)
        words = len(re.findall(r"[A-Za-zऀ-෿]+", blob))
        if words > 70: iss.append(f"S{i}: ~{words} words on slide — move detail to notes")
        for w in SLOP:
            if w in blob.lower(): iss.append(f"S{i}: AI-slop word '{w}' — replace with a concrete claim")
        if not d.get("notes"): iss.append(f"S{i}: missing speaker notes")
    L = [d.get("layout") for d in sl]
    for i in range(len(L) - 1):
        if L[i] == L[i + 1] and L[i] not in ("statement",): iss.append(f"S{i+1}-{i+2}: same layout back-to-back — vary rhythm")
    return iss

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("spec"); ap.add_argument("out", nargs="?", default="deck_out")
    ap.add_argument("--assets", default=ASSETS); ap.add_argument("--pixel", action="store_true")
    a = ap.parse_args(); ASSETS = a.assets
    spec = json.load(open(a.spec))
    for x in build(spec, a.out, a.pixel): print("QA:", x)
    print("done ->", a.out, "(deck.pptx, deck.pdf, deck.html, slide_XX.jpg previews)")
```
