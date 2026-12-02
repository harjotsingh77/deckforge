"""deckforge command-line interface.

  deckforge setup                    install browser + fonts + icons (one time)
  deckforge new deck.json --type pitch   start from a template (pitch|sales|board|lecture|blank)
  deckforge build deck.json [-o out] [--theme aurora] [--pixel] [--open]
  deckforge themes | layouts         list design themes / slide layouts
  deckforge skill [--install]        print or install the Claude skill (SKILL.md)
  deckforge doctor                   check that everything is ready
"""
import argparse, io, json, os, shutil, subprocess, sys, tarfile, urllib.request, webbrowser
from importlib import resources
from . import __version__
from . import engine

HOME = os.path.join(os.path.expanduser("~"), ".deckforge")
ASSETS = os.path.join(HOME, "assets", "node_modules")
PKGS = ["lucide-static", "@fontsource/inter", "@fontsource/inter-tight", "@fontsource/fraunces", "@fontsource/space-grotesk",
        "@fontsource/manrope", "@fontsource/instrument-serif", "@fontsource/plus-jakarta-sans", "@fontsource/jetbrains-mono"]
LAYOUTS = {
    "cover": "Deck opener: split art/photo or type-only", "statement": "One bold claim / problem / why now",
    "section": "Chapter divider with giant outline number", "agenda": "Numbered agenda (long decks)",
    "stats": "1-4 big numbers with labels", "kpi": "One hero metric + 3 supporting facts",
    "chart": "Bar / line / area / donut / grouped chart + 'So what' panel", "cards": "Bento grid of 2-6 cards (hero highlight)",
    "features": "3-6 icon features", "compare": "Us vs them / before-after", "process": "3-5 steps with connectors",
    "timeline": "Roadmap / milestones", "matrix": "2x2 positioning map", "market": "TAM / SAM / SOM circles",
    "quote": "Customer testimonial", "image": "Half-bleed photo + text", "showcase": "Full-bleed cinematic photo",
    "media": "Video / GIF / screenshot in a browser frame", "gallery": "2-4 images with captions",
    "team": "People cards with photos or initials", "pricing": "Pricing tiers with featured plan",
    "table": "Styled data table with highlighted column", "closing": "The ask: 1-3 numbered next steps",
}

def _c(t, code): return f"\033[{code}m{t}\033[0m" if sys.stdout.isatty() else t

def cmd_setup(a):
    os.makedirs(ASSETS, exist_ok=True)
    print(_c("1/2 Browser engine (Playwright Chromium)…", "1"))
    r = subprocess.run([sys.executable, "-m", "playwright", "install", "chromium"])
    if r.returncode: print("   ! could not install Chromium; DeckForge will try your installed Chrome/Edge instead")
    print(_c("2/2 Fonts + 2,400 icons (from the npm registry, no Node needed)…", "1"))
    for pkg in PKGS:
        dest = os.path.join(ASSETS, *pkg.split("/"))
        if os.path.isdir(dest) and not a.force: print("   ✓", pkg); continue
        meta = json.loads(urllib.request.urlopen(f"https://registry.npmjs.org/{pkg.replace('/', '%2F')}/latest", timeout=30).read())
        data = urllib.request.urlopen(meta["dist"]["tarball"], timeout=120).read()
        shutil.rmtree(dest, ignore_errors=True); os.makedirs(dest)
        with tarfile.open(fileobj=io.BytesIO(data)) as tf:
            for m in tf.getmembers():
                name = m.name.split("/", 1)[1] if "/" in m.name else m.name
                if not name or ".." in name or not m.isfile(): continue
                if pkg == "lucide-static" and not name.startswith("icons/"): continue
                if pkg.startswith("@fontsource") and not (name.startswith("files/") and "-latin-" in name and name.endswith(".woff2")): continue
                out = os.path.join(dest, name); os.makedirs(os.path.dirname(out), exist_ok=True)
                with open(out, "wb") as f: f.write(tf.extractfile(m).read())
        print("   ✓", pkg)
    print(_c("Ready. Try:  deckforge new mydeck.json --type pitch && deckforge build mydeck.json --open", "32"))

def cmd_new(a):
    if os.path.exists(a.file) and not a.force: sys.exit(f"{a.file} exists (use --force)")
    tpl = json.loads(resources.files("deckforge").joinpath(f"templates/{a.type}.json").read_text())
    if a.theme: tpl["theme"] = a.theme
    json.dump(tpl, open(a.file, "w"), indent=1, ensure_ascii=False)
    print(f"created {a.file} ({a.type}, {len(tpl['slides'])} slides). Edit it, then:  deckforge build {a.file} --open")

def cmd_build(a):
    spec_path = os.path.abspath(a.file)
    spec = json.load(open(spec_path))
    if a.theme: spec["theme"] = a.theme
    out = os.path.abspath(a.out or os.path.splitext(spec_path)[0] + "_out")
    engine.ASSETS = a.assets or (ASSETS if os.path.isdir(ASSETS) else engine.ASSETS)
    if not os.path.isdir(engine.ASSETS): print(_c("! fonts/icons missing — run `deckforge setup` for the full look", "33"))
    cwd = os.getcwd(); os.chdir(os.path.dirname(spec_path))      # media paths are relative to the deck file
    try: issues = engine.build(spec, out, a.pixel)
    finally: os.chdir(cwd)
    for x in issues: print(_c("QA: ", "33") + x)
    print(_c(f"✓ {len(spec['slides'])} slides → {out}/deck.pptx · deck.pdf · deck.html", "32"))
    if a.open: webbrowser.open("file://" + os.path.join(out, "deck.html"))

def cmd_themes(a):
    for k, t in engine.THEMES.items():
        print(f"  {k:<10} {'dark ' if t['dark'] else 'light'}  accent {t['accent']}  {t['display']} / {t['body']}")

def cmd_layouts(a):
    for k, v in LAYOUTS.items(): print(f"  {k:<10} {v}")

def cmd_skill(a):
    md = resources.files("deckforge").joinpath("SKILL.md").read_text()
    if a.install:
        d = os.path.join(os.path.expanduser("~"), ".claude", "skills", "deckforge"); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "SKILL.md"), "w").write(md); print("installed →", d, "(Claude Code picks it up automatically)")
    else: print(md)

def cmd_doctor(a):
    ok = True
    for mod in ("pptx", "playwright", "PIL"):
        try: __import__(mod); print("  ✓", mod)
        except ImportError: print("  ✗", mod, "→ pip install deckforge again"); ok = False
    print("  ✓ assets" if os.path.isdir(ASSETS) else "  ✗ fonts/icons → deckforge setup")
    print("  ✓ ffmpeg (video posters)" if shutil.which("ffmpeg") else "  · ffmpeg not found (optional, for video poster frames)")
    for k in ("PEXELS_API_KEY", "UNSPLASH_ACCESS_KEY", "GIPHY_API_KEY"):
        print(f"  {'✓' if os.environ.get(k) else '·'} {k} {'set' if os.environ.get(k) else '(optional; Openverse/Wikimedia work without keys)'}")
    sys.exit(0 if ok else 1)

def main(argv=None):
    p = argparse.ArgumentParser(prog="deckforge", description="Agency-grade presentations from a JSON storyline.")
    p.add_argument("--version", action="version", version=f"deckforge {__version__}")
    sp = p.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("setup", help="install browser, fonts and icons"); s.add_argument("--force", action="store_true"); s.set_defaults(f=cmd_setup)
    s = sp.add_parser("new", help="create a deck.json from a template"); s.add_argument("file")
    s.add_argument("--type", default="pitch", choices=["pitch", "sales", "board", "lecture", "blank"]); s.add_argument("--theme"); s.add_argument("--force", action="store_true"); s.set_defaults(f=cmd_new)
    s = sp.add_parser("build", help="render deck.json to PPTX + PDF + HTML"); s.add_argument("file"); s.add_argument("-o", "--out")
    s.add_argument("--theme", choices=list(engine.THEMES)); s.add_argument("--pixel", action="store_true", help="image-only PPTX (100%% faithful, not editable)")
    s.add_argument("--assets"); s.add_argument("--open", action="store_true", help="open the HTML deck when done"); s.set_defaults(f=cmd_build)
    sp.add_parser("themes", help="list themes").set_defaults(f=cmd_themes)
    sp.add_parser("layouts", help="list slide layouts").set_defaults(f=cmd_layouts)
    s = sp.add_parser("skill", help="print or install the Claude skill"); s.add_argument("--install", action="store_true"); s.set_defaults(f=cmd_skill)
    sp.add_parser("doctor", help="check setup").set_defaults(f=cmd_doctor)
    a = p.parse_args(argv); a.f(a)

if __name__ == "__main__": main()
