"""Generate index.html from tools/index.tpl.html.

    python tools/build.py            # write index.html
    python tools/build.py --check    # exit 1 if index.html is out of date, write nothing

Edit the REPOS / SHOTS lists below or the template, then run it. Icons are Phosphor
(regular), inlined as an SVG sprite. They are cached in tools/icons.json; only a name that is
not in the cache is fetched from api.iconify.design, so an unchanged build needs no network.
"""
import json, re, sys, urllib.request, html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECK = "--check" in sys.argv
_pos = [a for a in sys.argv[1:] if not a.startswith("--")]
OUT = Path(_pos[0]) if _pos else ROOT / "index.html"
TPL = Path(_pos[1]) if len(_pos) > 1 else ROOT / "tools" / "index.tpl.html"
GH = "https://github.com/alfindigital/"

ICONS = ["magnifying-glass","sun","moon","github-logo","envelope-simple","copy","check","arrow-up-right",
         "arrow-right","calendar-blank","clock","flag","hash","chart-line-up","calculator","check-square",
         "timer","note-pencil","receipt","qr-code","key","chat-text","cooking-pot","toolbox","file-text","file-code"]

ICON_CACHE = ROOT / "tools" / "icons.json"
_cache = json.loads(ICON_CACHE.read_text(encoding="utf-8")) if ICON_CACHE.exists() else {}

def fetch_icon(name):
    # Cached in tools/icons.json: a rebuild only touches the network for an icon that is new,
    # so adding one icon does not re-download the rest (Iconify rate-limits with HTTP 429).
    if name in _cache:
        return _cache[name]
    req = urllib.request.Request(f"https://api.iconify.design/ph/{name}.svg",
                                 headers={"User-Agent": "Mozilla/5.0"})
    svg = urllib.request.urlopen(req, timeout=20).read().decode()
    inner = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1)
    vb = re.search(r'viewBox="([^"]+)"', svg).group(1)
    _cache[name] = f'<symbol id="i-{name}" viewBox="{vb}">{inner}</symbol>'
    return _cache[name]

sprite = '<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">' + \
         "".join(fetch_icon(n) for n in ICONS) + "</svg>"
if not CHECK:
    ICON_CACHE.write_text(json.dumps(_cache, indent=1, ensure_ascii=False), encoding="utf-8")

def ic(name, cls="ic"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'

CHEV = ('<span class="t-learn-chevron"><svg viewBox="0 0 16 16" aria-hidden="true">'
        '<path class="t-learn-arm t-learn-arm-top" d="M6 4L10 8"/>'
        '<path class="t-learn-arm t-learn-arm-bot" d="M10 8L6 12"/></svg></span>')

# ---------- showcase (real screenshots of live sites that answered when checked) ----------
SHOTS = [
 dict(key="fokusin", tab="Fokusin", img="assets/fokusin.jpg", h=800,
      alt="Screenshot of Fokusin: a dark Pomodoro timer showing 25:00 with a Start button.",
      title="Fokusin",
      desc="A Pomodoro timer in Bahasa Indonesia. It works offline, needs no account, and the whole app is 154 KB of vanilla JavaScript.",
      live="https://fokusin.pages.dev", repo="fokusin"),
 dict(key="des", tab="DES", img="assets/des.jpg", h=808,
      alt="Screenshot of Daftar Efek Syariah: a chart of the number of IDX Sharia-compliant stocks from 2016 to 2026.",
      title="Daftar Efek Syariah",
      desc="A dashboard of the IDX Sharia-compliant securities list, 2016 to 2026, with a stock tracker you can search by ticker.",
      live="https://des.lotmetrik.my.id", repo="lotmetrik-des"),
 dict(key="makerheat", tab="MakerHeat", img="assets/makerheat.jpg", h=800,
      alt="Screenshot of MakerHeat: a dark page with a contract address scanner.",
      title="MakerHeat",
      desc="Paste a DEX contract and see which addresses carried the observed volume. Descriptive only, no verdicts.",
      live="https://makerheat.vercel.app", repo="makerheat"),
 dict(key="verdex", tab="Verdex", img="assets/verdex.jpg", h=808,
      alt="Screenshot of Verdex: a dark scanner page with verdict counts and recorded cases.",
      title="Verdex",
      desc="Paste a contract or ticker and get a verdict where every claim traces to a hashed CoinMarketCap receipt.",
      live="https://verdex-alpha.vercel.app", repo="verdex"),
]

tabs_html = "\n".join(
    f'          <button class="t-tab" role="tab" id="tab-{s["key"]}" aria-selected="{"true" if i==0 else "false"}" aria-controls="shot-{s["key"]}" data-i="{i}">{s["tab"]}</button>'
    for i, s in enumerate(SHOTS))

shots_html = "\n".join(
    f'''        <figure class="shot{" is-active" if i==0 else ""}" id="shot-{s["key"]}" role="tabpanel" aria-labelledby="tab-{s["key"]}"
          data-title="{html.escape(s["title"])}" data-desc="{html.escape(s["desc"])}" data-live="{s["live"]}" data-repo="{GH}{s["repo"]}">
          <img src="{s["img"]}" width="1280" height="{s["h"]}" alt="{html.escape(s["alt"])}"{"" if i==0 else ' loading="lazy"'} decoding="async">
        </figure>''' for i, s in enumerate(SHOTS))

first = SHOTS[0]

# ---------- project index ----------
# name, category, language, icon, description, live url (only if it answered)
REPOS = [
 ("adimology","markets","TypeScript","chart-line-up","Analyses IDX stock target prices from broker transaction data. Algorithm credit: Adi Sucipto's methodology.",""),
 ("right-issue","markets","TypeScript","calculator","Bilingual rights-issue (HMETD) calculator for IDX stocks.","https://lotmetrik.my.id"),
 ("lotmetrik-des","markets","HTML","chart-line-up","Dashboard of the IDX Sharia-compliant securities list, 2016 to 2026.","https://des.lotmetrik.my.id"),
 ("idx-avg","markets","Python","calculator","Averaging calculator for IDX stocks, built mobile-first as a PWA.",""),
 ("scalc","markets","TypeScript","calculator","Simple IDX stock calculator for lots, P&amp;L and break-even, as an offline PWA.",""),
 ("ddcal","markets","TypeScript","calculator","Drawdown recovery calculator for traders, as an offline PWA.",""),
 ("makerheat","markets","TypeScript","chart-line-up","Shows which addresses carried the observed volume of a DEX contract, descriptive only.","https://makerheat.vercel.app"),
 ("verdex","markets","TypeScript","check-square","Crypto token verdicts built from on-chain evidence, each claim tied to a hashed receipt.","https://verdex-alpha.vercel.app"),
 ("beres","daily","JavaScript","check-square","Indonesian to-do list that turns a typed sentence into a task, offline, with no account and zero dependencies.",""),
 ("fokusin","daily","JavaScript","timer","Indonesian Pomodoro timer that works offline with no account and no ads, in 154 KB of vanilla JS.","https://fokusin.pages.dev"),
 ("islamcal","daily","TypeScript","calculator","Islamic calculators in one place: zakat, inheritance, prayer times, Hijri calendar. Offline PWA.",""),
 ("qurbanq","daily","TypeScript","calculator","Group-purchase and savings calculator for qurban, with fiqh notes. PWA.",""),
 ("mbgcalc","daily","TypeScript","calculator","Converts a Rupiah amount into portions and duration of the free nutritious meals programme.",""),
 ("notaq","daily","TypeScript","note-pencil","Quick notes that stay local in the browser, with no login.",""),
 ("kuitansi-kilat","daily","TypeScript","receipt","Instant receipt maker that exports to PDF, with no login.",""),
 ("qr-ku","daily","TypeScript","qr-code","Free, private QR code generator for WiFi, WhatsApp, vCard and menus.",""),
 ("dot-mail","daily","TypeScript","envelope-simple","Gmail dot-trick generator that lists every variation, entirely in the browser.",""),
 ("genpass","daily","TypeScript","key","Password generator built as a PWA and optimised for search.",""),
 ("prompt","ai","TypeScript","chat-text","Promptly: a local-first AI prompt library with nested categories, drag and drop and variable filling.",""),
 ("dapurpintar","ai","TypeScript","cooking-pot","AI recipe suggestions from the ingredients you already have, free and with no login.",""),
 ("ga-kit","ai","TypeScript","toolbox","Free PWA toolkit for Google Advertisers that runs locally with no signup.",""),
 ("spec-kit","ai","Markdown","file-text","Spec-driven development kit for AI coding agents: three mega-spec templates, engineering standards and 11 operational guides.",""),
 ("pinescriptv6","ai","Markdown","file-code","Full Pine Script v6 reference as one markdown file, written for LLMs to ingest.",""),
]
CATS = [("all","All"),("markets","Markets"),("daily","Daily tools"),("ai","AI &amp; dev")]
VISIBLE = 8

def row(r):
    name, cat, lang, icon, desc, live = r
    live_html = (f'<a class="link row-live t-learn" href="{live}" rel="noopener" aria-label="Open {name} live">Live {CHEV}</a>'
                 if live else "")
    return f'''          <li class="row" data-cat="{cat}" data-repo="{name}">
            <a class="row-main" href="{GH}{name}" rel="noopener">
              <span class="row-icon">{ic(icon)}</span>
              <span class="row-body"><span class="row-name">{name}</span><span class="row-desc">{desc}</span></span>
              <span class="row-meta"><span class="lang"><i class="dot" data-lang="{lang}"></i>{lang}</span><time data-pushed></time>{ic("arrow-up-right","ic row-go")}</span>
            </a>
            {live_html}
          </li>'''

rows_a = "\n".join(row(r) for r in REPOS[:VISIBLE])
rows_b = "\n".join(row(r) for r in REPOS[VISIBLE:])
counts = {"all": len(REPOS)}
for r in REPOS: counts[r[1]] = counts.get(r[1], 0) + 1
filters_html = "\n".join(
    f'          <button class="t-tab" role="tab" aria-selected="{"true" if c=="all" else "false"}" data-filter="{c}">{l} <span class="count">{counts[c]}</span></button>'
    for c, l in CATS)

tpl = TPL.read_text(encoding="utf-8")
rep = {
 "{{SPRITE}}": sprite, "{{TABS}}": tabs_html, "{{SHOTS}}": shots_html,
 "{{CAP_TITLE}}": html.escape(first["title"]), "{{CAP_DESC}}": html.escape(first["desc"]),
 "{{CAP_LIVE}}": first["live"], "{{CAP_REPO}}": GH + first["repo"],
 "{{FILTERS}}": filters_html, "{{ROWS_A}}": rows_a, "{{ROWS_B}}": rows_b,
 "{{MORE_COUNT}}": str(len(REPOS) - VISIBLE), "{{CHEV}}": CHEV,
 "{{I_SEARCH}}": ic("magnifying-glass"), "{{I_SUN}}": ic("sun"), "{{I_MOON}}": ic("moon"),
 "{{I_GH}}": ic("github-logo"), "{{I_COPY}}": ic("copy"), "{{I_CHECK}}": ic("check"),
}
for k, v in rep.items(): tpl = tpl.replace(k, v)
assert "{{" not in tpl, re.findall(r"\{\{[A-Z_]+\}\}", tpl)
if CHECK:
    # Compare ignoring line-ending differences (git may check the file out with CRLF on Windows).
    current = OUT.read_text(encoding="utf-8").splitlines() if OUT.exists() else None
    if current != tpl.splitlines():
        print("index.html is OUT OF DATE: run python tools/build.py")
        sys.exit(1)
    print("index.html is up to date")
else:
    OUT.write_text(tpl, encoding="utf-8", newline="\n")
    print("wrote", OUT.name, "| rows", len(REPOS), "| icons", len(ICONS))
