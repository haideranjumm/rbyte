# -*- coding: utf-8 -*-
"""Static site generator for xcode (German primary at /, English at /en/).
Run:  python3 build.py  (Windows: py build.py)  ->  writes ./dist
Change BASE / EMAIL in content.py before going live."""
import hashlib, html, json, os, re, shutil, sys
from content import *

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
SRC = os.path.join(ROOT, "src")

# Images made by images(); kept from the previous build if they cannot be regenerated.
GENERATED = ["assets/og-image.png", "assets/apple-touch-icon.png", "favicon.ico"]


# Public by design (served at /<key>.txt), not a secret
INDEXNOW_KEY = "bce2c56a90cc7e417a107fc798aaa5c0"


def asset_version(name):
    """Short content hash, appended as ?v= so long-cached assets refresh when they change."""
    with open(os.path.join(SRC, "assets", name), "rb") as f:
        return hashlib.md5(f.read()).hexdigest()[:10]


VER = {n: asset_version(n) for n in ("style.css", "main.js", "favicon.svg")}

THEME_LIGHT, THEME_DARK = "#f3efe6", "#15171c"

# Runs before first paint: applies a saved theme choice (no flash), and un-hides
# .reveal content if main.js never starts (blocked, failed to load).
HEAD_SCRIPT = ('<script>(function(d){var e=d.documentElement,t;e.className="js";'
               'try{t=localStorage.getItem("theme")}catch(x){}'
               'if(t==="dark"||t==="light")e.setAttribute("data-theme",t);'
               'var k=t?t==="dark":!!(window.matchMedia&&matchMedia("(prefers-color-scheme: dark)").matches),'
               'm=d.querySelector(\'meta[name="theme-color"]\');if(m&&k)m.content="' + THEME_DARK + '";'
               'setTimeout(function(){if(!window.rbReady)e.classList.remove("js")},2500)})(document)</script>')

THEME_BTN = ('<button class="theme-btn" type="button" aria-pressed="false" aria-label="{label}" title="{label}">'
             '<svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8 8 0 019.5 4a8 8 0 1010.5 10.5z"/></svg>'
             '<svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M18.7 5.3l-1.4 1.4M6.7 17.3l-1.4 1.4"/></svg>'
             '</button>')

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

ICONS = {
    "support": '<path d="M4 14v-2a8 8 0 0116 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/><path d="M19 20c0 1.4-2 2-5 2"/>',
    "web": '<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01"/><path d="M8 14h8M8 17h5"/>',
    "app": '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/><path d="M10 7h4M10 10h4"/>',
    "auto": '<circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M18.4 5.6l-2.1 2.1M7.7 16.3l-2.1 2.1"/>',
}

def icon(name, cls):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'

# xcode mark (from the logo project): two code chevrons, ">" and "<", meet to form the X.
# Colours come from CSS (.lg-t/.lg-a/.lg-b) so the mark follows the light and dark theme.
LOGO = ('<svg viewBox="0 0 100 100" aria-hidden="true">'
        '<rect class="lg-t" x="1.5" y="1.5" width="97" height="97" rx="22"/>'
        '<polyline class="lg-a" points="25,28 47,50 25,72" fill="none" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>'
        '<polyline class="lg-b" points="75,28 53,50 75,72" fill="none" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/></svg>')
BRAND = '<a class="brand" href="{href}" aria-label="xcode">' + LOGO + '<span class="wm"><b>x</b>code</span></a>'

E = html.escape


def mockup(k, m):
    """Decorative, made-up example screens for the 'In practice' section (aria-hidden)."""
    if k == "it":
        rows = "".join(f'<li class="m-anim" style="--i:{i + 1}"><span class="m-tick"></span><span>{E(t)}</span><span class="m-time">{E(tm)}</span></li>'
                       for i, (t, tm) in enumerate(m["rows"]))
        return (f'<div class="mock mock-ticket"><div class="m-top"><span class="mono">{E(m["ticket"])}</span>'
                f'<span class="m-badge m-anim" style="--i:5">{E(m["badge"])}</span></div>'
                f'<div class="m-title">{E(m["title"])}</div><ul class="m-checks">{rows}</ul>'
                f'<div class="m-backup m-anim" style="--i:6"><div class="m-bar"><span></span></div><small>{E(m["backup"])}</small></div></div>')
    if k == "web":
        chips = "".join(f'<span class="m-anim" style="--i:{i + 3}">{E(c)}</span>' for i, c in enumerate(m["chips"]))
        return (f'<div class="mock mock-web"><div class="m-browser"><div class="m-chrome"><i></i><i></i><i></i><span>{E(m["url"])}</span></div>'
                f'<div class="m-page"><div class="m-nav"><b></b><span>DE · EN</span></div>'
                f'<div class="m-line w70 m-anim" style="--i:1"></div><div class="m-line w50 m-anim" style="--i:1"></div>'
                f'<div class="m-line thin w80 m-anim" style="--i:2"></div><div class="m-line thin w60 m-anim" style="--i:2"></div>'
                f'<div class="m-cta m-anim" style="--i:2"></div><div class="m-tiles m-anim" style="--i:3"><i></i><i></i><i></i></div></div></div>'
                f'<div class="m-snippet m-anim" style="--i:4"><small>{E(m["url"])}</small><b>{E(m["snip_title"])}</b><p>{E(m["snip_desc"])}</p></div>'
                f'<div class="m-chips">{chips}</div></div>')
    if k == "app":
        n = len(m["steps"])
        steps = "".join(f'<li class="{"done" if i < 1 else ("now" if i == 1 else "")}"><span></span>{E(s)}</li>' for i, s in enumerate(m["steps"]))
        docs = "".join(f'<li class="m-anim" style="--i:{i + 3}"><span class="m-file"></span>{E(dname)}</li>' for i, dname in enumerate(m["docs"]))
        return (f'<div class="mock mock-app"><div class="m-phone"><div class="m-notch"></div>'
                f'<div class="m-apphead">{E(m["head"])}</div>'
                f'<div class="m-job m-anim" style="--i:1"><small class="mono">{E(m["job"])}</small><b>{E(m["jobdesc"])}</b>'
                f'<div class="m-prog" style="--n:{n}"><span></span></div><ol class="m-steps">{steps}</ol></div>'
                f'<div class="m-docs"><small class="mono m-anim" style="--i:2">{E(m["docs_h"])}</small><ul>{docs}</ul></div></div>'
                f'<div class="m-toast m-anim" style="--i:6"><span class="m-file"></span>{E(m["toast"])}</div></div>')
    if k == "auto":
        last = len(m["nodes"]) - 1
        nodes = "".join(
            f'<li class="m-anim{" wait" if i == last else ""}" style="--i:{i + 1}"><span class="m-node"></span><span>{E(t)}</span>'
            + (f'<span class="m-time">{E(tm)}</span>' if tm else f'<span class="m-approve">{E(m["btn"])}</span>') + '</li>'
            for i, (t, tm) in enumerate(m["nodes"]))
        return f'<div class="mock mock-auto"><div class="m-flow-wrap"><span class="m-pulse"></span><ol class="m-flow">{nodes}</ol></div></div>'
    raise KeyError(k)


def photo(key, lang, sizes, cls="", eager=False):
    """Responsive <img> for a photo from PHOTOS; width/height set so nothing jumps while loading."""
    ph = PHOTOS[key]
    big, big_h = ph["size"]
    srcset = ", ".join(f'/assets/photos/{ph["file"]}-{w}.webp {w}w' for w in ph["widths"])
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    cls = f' class="{cls}"' if cls else ""
    return (f'<img{cls} src="/assets/photos/{ph["file"]}-{ph["widths"][0]}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{big}" height="{big_h}" alt="{E(ph[lang])}" {load} decoding="async">')


def todo(s):
    return re.sub(r"\[\[(.+?)\]\]", r'<span class="todo">\1</span>', s)


TODO_COUNT = 0


def jsonld(data):
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "</script>"


def url(lang, key):
    return BASE + PATHS[lang][key]


def business(lang):
    h = HOME[lang]
    names = [SERVICES[k][lang]["name"] for k in SERVICE_ORDER]
    return {
        "@type": "ProfessionalService", "@id": BASE + "/#business", "name": "xcode", "url": BASE + "/",
        "description": h["biz_desc"], "email": EMAIL, "telephone": PHONE, "image": BASE + "/assets/og-image.png",
        "address": {"@type": "PostalAddress", "addressLocality": "Eschen", "postalCode": "9492", "addressCountry": "LI"},
        "logo": BASE + "/assets/apple-touch-icon.png",
        "areaServed": [{"@type": "Country", "name": n} for n in ("Liechtenstein", "Switzerland", "Austria", "Germany")]
                      + [{"@type": "Continent", "name": "Europe"}],
        "founder": {"@type": "Person", "name": "Haider Anjum"},
        "knowsLanguage": ["de", "en"],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "xcode", "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in names]},
    }


def head(lang, key, title, desc, schema, noindex=False):
    u = UI[lang]
    canon = url(lang, key)
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{url(l, key)}">' for l in ("de", "en"))
    alts += f'<link rel="alternate" hreflang="x-default" href="{url("en", key)}">'
    robots = "noindex,follow" if noindex else "index,follow,max-image-preview:large"
    return f'''<!doctype html>
<html lang="{u["lang_attr"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon}">
{alts}
<meta name="theme-color" content="{THEME_LIGHT}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="xcode">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{u["locale"]}">
<meta property="og:locale:alternate" content="{UI[u["other"]]["locale"]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg?v={VER["favicon.svg"]}" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
{HEAD_SCRIPT}
<link rel="preload" href="/assets/fonts/space-grotesk-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css?v={VER["style.css"]}">
{jsonld(schema)}
</head>
<body>'''


def header(lang, key):
    u = UI[lang]
    home = PATHS[lang]["home"]
    p = PATHS[lang]
    nav = "".join(f'<a href="{p[i] if i in p else home + "#" + i}"{" aria-current=" + chr(34) + "page" + chr(34) if i == key else ""}>{html.escape(t)}</a>'
                  for i, t in u["nav"])
    other = PATHS[u["other"]][key]
    return f'''<a class="skip" href="#main">{u["skip"]}</a>
<header class="site-header" id="top">
<div class="wrap bar">
{BRAND.format(href=home)}
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="{u["menu"]}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
<nav class="nav" id="nav" aria-label="{u["nav_label"]}">
{nav}
<a class="lang" href="{other}" hreflang="{u["other"]}" lang="{u["other"]}" title="{u["switch_title"]}">{u["switch"]}</a>
<a class="btn" href="{home}#contact">{u["cta"]}</a>
</nav>
{THEME_BTN.format(label=u["theme"])}
</div>
</header>
<main id="main">'''


def footer(lang):
    u = UI[lang]
    p = PATHS[lang]
    links = "".join(f'<li><a href="{p[k]}">{html.escape(SERVICES[k][lang]["name"])}</a></li>' for k in SERVICE_ORDER)
    return f'''</main>
<footer class="site-footer">
<div class="mega" aria-hidden="true"><div class="mega-track">{"<span>xcode — IT · Websites · Software — </span>" * 4}</div></div>
<div class="wrap">
<div class="foot">
<div>{BRAND.format(href=p["home"])}<p style="margin-top:16px;max-width:36ch">{u["foot_tag"]}</p></div>
<div><h4>{u["foot_services"]}</h4><ul>{links}<li><a href="{p["services"]}">{u["foot_all"]}</a></li><li><a href="{p["projects"]}">{u["foot_projects"]}</a></li></ul></div>
<div><h4>{u["foot_contact"]}</h4><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="tel:{PHONE}">{PHONE_SHOW}</a></li><li>Liechtenstein</li><li><a href="{PATHS[u["other"]]["home"]}" hreflang="{u["other"]}">{ "English" if lang == "de" else "Deutsch" }</a></li></ul></div>
</div>
<div class="legalbar"><span>© <span id="year">2026</span> xcode. {u["rights"]}</span><span><a href="{p["imprint"]}">{u["imprint"]}</a> · <a href="{p["privacy"]}">{u["privacy"]}</a> · {u["made"]}</span></div>
</div>
</footer>
<nav class="cbar" aria-label="{u["cta"]}"><a href="tel:{PHONE}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>{u["call"]}</a><a href="https://wa.me/{PHONE.lstrip("+")}" rel="noopener"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l1.7-4.6A9 9 0 1 1 8 19.6L3 21z"/></svg>{u["wa"]}</a><a class="cbar-cta" href="{p["home"]}#contact">{u["cta"]} {ARROW}</a></nav>
<script src="/assets/main.js?v={VER["main.js"]}" defer></script>
</body>
</html>
'''


def write(path, content):
    if path.endswith("/"):  # check the URL path: on Windows the joined path ends in "\"
        path += "index.html"
    full = os.path.join(DIST, *path.strip("/").split("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:  # same bytes on every OS
        f.write(content)


def crumb_schema(lang, items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + p} for i, (n, p) in enumerate(items)]}


def page_home(lang):
    global TODO_COUNT
    h, u, p = HOME[lang], UI[lang], PATHS[lang]
    faq_schema = {"@type": "FAQPage", "@id": url(lang, "home") + "#faq", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in h["faq"]]}
    website = {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": "xcode",
               "inLanguage": ["de", "en"], "publisher": {"@id": BASE + "/#business"}}
    schema = {"@context": "https://schema.org", "@graph": [website, business(lang), faq_schema]}
    out = head(lang, "home", h["title"], h["desc"], schema) + header(lang, "home")

    chips = "".join(f"<li>{html.escape(c)}</li>" for c in h["chips"])
    out += f'''
<section class="hero hero-photo hero-card" data-spot>
<div class="hero-bg" aria-hidden="true">{photo("hero", lang, "100vw", eager=True)}{re.sub(r'alt="[^"]*"', 'alt=""', photo("hero", lang, "100vw", cls="hero-lit", eager=True))}</div><div class="hero-shade" aria-hidden="true"></div>
<span class="hero-geo mono" aria-hidden="true">47.14° N · 9.52° E · Vaduz</span>
<div class="wrap">
<div class="hero-copy">
<span class="eyebrow">{h["eyebrow"]}</span>
<h1>{h["h1"]}</h1>
<div class="hero-side"><p class="lead">{h["lead"]}</p>
<div class="cta-row"><a class="btn" href="#contact">{u["cta_long"]} {ARROW}</a><a class="btn ghost" href="#services">{u["see_services"]}</a></div></div>
<ul class="chips">{chips}</ul>
</div>
</div>
<a class="hero-note" href="#contact"><span class="hn-dot" aria-hidden="true"></span><span><b>{u["cta_long"]}</b><small>{E(HERO_NOTE[lang])}</small></span>{ARROW}</a>
<a class="scroll-cue" href="#services" aria-label="{u["see_services"]}"><span></span></a>
</section>
<nav class="m-jump" aria-label="{u["jump_label"]}"><div class="wrap">{"".join(f'<a href="#{i}">{E(t)}</a>' for i, t in u["jump"])}</div></nav>
'''
    # One line of service keywords that keeps moving sideways (second copy makes the loop seamless)
    words = [t.strip() for k in SERVICE_ORDER for t in SERVICES[k][lang]["tags"].split("·")]
    pills = "".join(f"<li>{E(t)}</li>" for t in words)
    out += f'''
<div class="marquee" role="region" aria-label="{E(h["sv_eyebrow"])}"><div class="mq-track"><ul class="mq-list">{pills}</ul><ul class="mq-list" aria-hidden="true">{pills}</ul></div></div>
'''
    # Services: four photo cards. While the section scrolls in they move from a fanned stack into place
    # (a 2x2 grid on phones and tablets, one row on desktop), the same idea as the demo cards further down.
    tiles = ""
    for i, k in enumerate(SERVICE_ORDER):
        s_ = SERVICES[k][lang]
        name = E(s_["name"]).replace("Webentwicklung", "Web&shy;entwicklung").replace("Automatisierung", "Automati&shy;sierung")
        tiles += (f'<li style="--i:{i}"><a href="{p[k]}"><span class="st-img">{photo(k, lang, "(max-width: 980px) 46vw, 300px")}</span><span class="st-hero" aria-hidden="true" data-t="{E(h["sv_split"])}"></span>'
                  f'<span class="st-num mono">0{i + 1}</span><span class="st-txt"><b>{name}</b><span class="st-tag">{E(s_["tags"].split("·")[0].strip())}</span>'
                  f'<span class="st-p">{E(s_["card"])}</span></span><span class="st-go" aria-hidden="true">{ARROW}</span></a></li>')
    out += f'''
<section id="services" class="svc svc-pin" data-pin><div class="svc-stage"><div class="wrap"><div class="svc-panel">
<div class="svc-head reveal"><span class="eyebrow">{h["sv_eyebrow"]}</span><h2>{h["sv_h2"]}</h2></div>
<div class="split"><ul class="svc-tiles">{tiles}</ul></div>
</div></div></div></section>
<section class="statement" aria-label="{E(h["sv_eyebrow"])}"><div class="wrap"><p class="stmt" data-words>{E(h["sv_lead"])}</p></div></section>
'''
    # Concept demos: cards start fanned out and slide into one straight row as the section scrolls in
    wh = WORK_HEAD[lang]
    cards = ""
    home_work = [w for w in WORK if w.get("home")]
    for i, w in enumerate(home_work):
        t = w[lang]
        cards += (f'<li class="wk" style="--i:{i}"><a class="wk-card" href="{w["href"]}">'
                  f'<span class="wk-media"><img src="{w["poster"]}" alt="" loading="lazy" decoding="async" width="1920" height="1086">'
                  + (f'<video muted loop playsinline preload="none" data-src="{w["video"]}" aria-hidden="true"></video>' if w["video"] else "") + '</span>'
                  f'<span class="wk-meta"><span class="wk-tag mono">{E(t["tag"])}</span><b>{E(w["name"])}</b><span class="wk-t">{E(t["t"])}</span>'
                  f'<span class="wk-p">{E(t["p"])}</span><span class="wk-go">{wh["open"]} {ARROW}</span></span></a></li>')
    out += f'''
<section id="work" class="work" data-scroll><div class="wrap">
<div class="sec-head reveal"><span class="eyebrow">{wh["eyebrow"]}</span><h2>{wh["h2"]}</h2><p class="lead">{wh["lead"]}</p><p class="show-note">{wh["note"]}</p></div>
<ul class="wk-row{" wk-one" if len(home_work) == 1 else ""}" style="--n:{len(home_work)}">{cards}</ul>
<p class="wk-all reveal"><a class="btn ghost" href="{p["projects"]}">{PROJECTS_PAGE[lang]["eyebrow"]} {ARROW}</a></p>
</div></section>
'''
    out += usecases(lang)
    # "In practice": text steps on the left, a sticky stage with one example screen per service on the right.
    # Each step also carries its own copy of the screen, shown on small screens and without JavaScript.
    items, figs = "", ""
    for i, k in enumerate(SERVICE_ORDER):
        sh, name = h["show"][k], SERVICES[k][lang]["name"]
        cap = f'<figcaption class="m-cap">{E(h["show_tag"])} · {E(name)}</figcaption>'
        fig = mockup(k, sh["m"])
        items += (f'<li class="show-item" data-i="{i}"><span class="num">0{i + 1} · {E(name)}</span>'
                  f'<h3>{E(sh["t"])}</h3><p>{E(sh["p"])}</p><a class="more" href="{p[k]}">{u["more"]} {ARROW.replace("<svg", chr(60) + "svg width=16 height=16")}</a>'
                  f'<figure class="show-fig" aria-hidden="true">{fig}{cap}</figure></li>')
        figs += f'<figure class="show-fig{" is-active" if i == 0 else ""}" aria-hidden="true">{fig}{cap}</figure>'
    out += f'''
<section id="practice" class="show"><div class="wrap">
<div class="sec-head reveal"><span class="eyebrow">{h["show_eyebrow"]}</span><h2>{h["show_h2"]}</h2><p class="lead">{h["show_lead"]}</p><p class="show-note">{h["show_note"]}</p></div>
<div class="show-grid"><ol class="show-list">{items}</ol>
<div class="show-stage-col"><div class="show-stage"><div class="show-count mono" aria-hidden="true"><b>01</b> / 0{len(SERVICE_ORDER)}</div>{figs}</div></div></div>
</div></section>
'''
    why = "".join(f'<div class="why-item reveal" style="--d:{i*0.07:.2f}s"><span class="k">{i+1}</span><div><h3>{html.escape(t)}</h3><p>{html.escape(d)}</p></div></div>' for i, (t, d) in enumerate(h["why"]))
    out += f'''
<section class="why"><div class="wrap">
<div class="sec-head reveal"><span class="eyebrow">{h["why_eyebrow"]}</span><h2>{h["why_h2"]}</h2></div>
<div class="why-grid">{why}</div>
</div></section>
'''
    steps = "".join(f'<li class="step reveal" style="--d:{i*0.1:.2f}s"><h3>{html.escape(t)}</h3><p>{html.escape(d)}</p><div class="res"><b>{h["res"]}</b>{html.escape(r)}</div></li>' for i, (t, d, r) in enumerate(h["steps"]))
    out += f'''
<section id="process" class="dark"><div class="wrap">
<div class="sec-head reveal"><span class="eyebrow">{h["pr_eyebrow"]}</span><h2>{h["pr_h2"]}</h2><p class="lead">{h["pr_lead"]}</p></div>
<ol class="steps">{steps}</ol>
</div></section>
'''
    abp = "".join(f"<p>{html.escape(t)}</p>" for t in h["ab_p"])
    facts = "".join(f"<li><span>{html.escape(a)}</span><span>{html.escape(b)}</span></li>" for a, b in h["facts"])
    b = BAND[lang]
    out += f'''
<section class="band" data-scroll><div class="band-media">{photo("band", lang, "100vw")}</div>
<div class="wrap band-copy"><span class="eyebrow">{b["eyebrow"]}</span><h2>{b["h2"]}</h2><p>{b["p"]}</p></div>
</section>
'''
    out += f'''
<section id="about"><div class="wrap about-grid">
<div class="reveal"><span class="eyebrow">{h["ab_eyebrow"]}</span><h2>{h["ab_h2"]}</h2>{abp}</div>
<ul class="facts reveal" style="--d:.12s">{facts}</ul>
</div>
<div class="wrap"><ul class="stats">{"".join(f'<li class="reveal" style="--d:{i*0.08:.2f}s"><b data-count="{n}">{n}</b><span>{E(t)}</span></li>' for i, (n, t) in enumerate(STATS[lang]))}</ul></div>
</section>
'''
    faq = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in h["faq"])
    out += f'''
<section id="faq" style="padding-top:0"><div class="wrap">
<div class="sec-head reveal"><span class="eyebrow">{h["faq_eyebrow"]}</span><h2>{h["faq_h2"]}</h2></div>
<div class="faq reveal">{faq}</div>
</div></section>
'''
    rows = ""
    for a, b in h["ct_rows"]:
        val = (f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if b == "mail" else
               f'<a href="tel:{PHONE}">{PHONE_SHOW}</a> · <a href="https://wa.me/{PHONE.lstrip("+")}" rel="noopener">WhatsApp</a>' if b == "phone" else html.escape(b))
        rows += f"<li><span>{a}</span><span>{val}</span></li>"
    opts = "".join(f'<option>{html.escape(t)}</option>' for t in h["f_topics"])
    out += f'''
<section id="contact" class="dark"><div class="wrap contact-grid">
<div class="reveal"><span class="eyebrow">{h["ct_eyebrow"]}</span><h2>{h["ct_h2"]}</h2><p class="lead">{h["ct_lead"]}</p><ul class="contact-list">{rows}</ul></div>
<form class="contact reveal" id="contact-form" data-to="{EMAIL}" style="--d:.12s" action="mailto:{EMAIL}" method="post" enctype="text/plain">
<div class="row2"><label>{h["f_name"]}<input name="name" required autocomplete="name"></label><label>{h["f_company"]}<input name="company" autocomplete="organization"></label></div>
<label>{h["f_email"]}<input type="email" name="email" required autocomplete="email"></label>
<label>{h["f_topic"]}<select name="topic">{opts}</select></label>
<label>{h["f_msg"]}<textarea name="message" required></textarea></label>
<button class="btn" type="submit">{h["f_send"]} {ARROW}</button>
<p class="form-note">{h["f_note"]}</p>
</form>
</div></section>
'''
    out += footer(lang)
    write(p["home"], out)


def page_service(lang, k):
    s, u, p = SERVICES[k][lang], UI[lang], PATHS[lang]
    crumbs = [(u["home_crumb"], p["home"]), (s["name"], p[k])]
    svc = {"@type": "Service", "@id": url(lang, k) + "#service", "name": s["name"], "serviceType": s["svc_type"],
           "description": s["desc"], "url": url(lang, k), "inLanguage": lang,
           "provider": {"@id": BASE + "/#business"},
           "areaServed": [{"@type": "Country", "name": n} for n in ("Liechtenstein", "Switzerland", "Austria")]}
    schema = {"@context": "https://schema.org", "@graph": [business(lang), svc, crumb_schema(lang, crumbs)]}
    out = head(lang, k, s["title"], s["desc"], schema) + header(lang, k)
    inc = "".join(f"<li>{html.escape(t)}</li>" for t in s["includes"])
    use = "".join(f"<li>{html.escape(t)}</li>" for t in s["usecases"])
    others = ""
    for kk in SERVICE_ORDER:
        if kk == k:
            continue
        o = SERVICES[kk][lang]
        others += f'<a class="card" href="{p[kk]}">{icon(SERVICES[kk]["icon"], "ico")}<h3>{html.escape(o["name"])}</h3><p>{html.escape(o["card"])}</p><span class="more">{u["more"]} {ARROW.replace("<svg", chr(60)+"svg width=16 height=16")}</span></a>'
    out += f'''
<div class="page-hero hero-photo">
<div class="hero-bg" aria-hidden="true">{photo(k, lang, "100vw", eager=True)}</div><div class="hero-shade" aria-hidden="true"></div>
<div class="wrap"><div class="hero-copy">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{p["home"]}">{u["home_crumb"]}</a><span>/</span><a href="{p["services"]}">{u["services_crumb"]}</a><span>/</span>{html.escape(s["name"])}</nav>
{icon(SERVICES[k]["icon"], "ico-big")}
<h1>{html.escape(s["h1"])}</h1>
<p class="lead">{html.escape(s["lead"])}</p>
<div class="cta-row" style="margin-top:28px"><a class="btn" href="{p["home"]}#contact">{u["cta_long"]} {ARROW}</a></div>
</div></div>
</div>
<section style="padding-top:20px"><div class="wrap two-col">
<div><h2 style="font-size:1.8rem">{u["includes"]}</h2><ul class="checks">{inc}</ul></div>
<div class="panel"><h3>{u["usecases"]}</h3><ul>{use}</ul></div>
</div></section>
<section style="padding-top:0"><div class="wrap">
<div class="cta-band"><h2>{u["cta_band"]}</h2><a class="btn" href="{p["home"]}#contact">{u["cta_long"]} {ARROW}</a></div>
</div></section>
<section style="padding-top:0"><div class="wrap">
<h2 style="font-size:1.8rem;margin-bottom:24px">{u["other_services"]}</h2>
<div class="grid-3">{others}</div>
</div></section>
'''
    out += footer(lang)
    write(p[k], out)


def usecases(lang, head=True):
    """Grid of things xcode can build, each linking to its service page (homepage and services page)."""
    v, p = SVC_PAGE[lang], PATHS[lang]
    tiles = "".join(f'<li class="reveal" style="--d:{(i % 4) * 0.06:.2f}s"><a class="uc" href="{p[k]}">{icon(SERVICES[k]["icon"], "ico")}'
                    f'<b>{E(t)}</b><span>{E(d)}</span></a></li>' for i, (k, t, d) in enumerate(v["uc"]))
    tiles += (f'<li class="reveal" style="--d:.18s"><a class="uc uc-ask" href="{p["home"]}#contact"><b>{E(v["uc_other"])}</b>'
              f'<span>{E(v["uc_other_p"])}</span><span class="uc-go">{UI[lang]["cta_long"]} {ARROW}</span></a></li>')
    return f'''
<section id="build" class="uc-sec"><div class="wrap">
<div class="sec-head reveal"><span class="eyebrow">{v["uc_eyebrow"]}</span><h2>{v["uc_h2"]}</h2><p class="lead">{v["uc_lead"]}</p></div>
<ul class="uc-grid">{tiles}</ul>
</div></section>
'''


def cta_band(lang, h2, p_=""):
    u, p = UI[lang], PATHS[lang]
    sub = f'<p>{E(p_)}</p>' if p_ else ""
    return (f'<section style="padding-top:0"><div class="wrap"><div class="cta-band"><div><h2>{E(h2)}</h2>{sub}</div>'
            f'<a class="btn" href="{p["home"]}#contact">{u["cta_long"]} {ARROW}</a></div></div></section>')


def page_services(lang):
    v, u, p, h = SVC_PAGE[lang], UI[lang], PATHS[lang], HOME[lang]
    crumbs = [(u["home_crumb"], p["home"]), (v["eyebrow"], p["services"])]
    lst = {"@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": url(lang, k), "name": SERVICES[k][lang]["name"]} for i, k in enumerate(SERVICE_ORDER)]}
    schema = {"@context": "https://schema.org", "@graph": [business(lang), lst, crumb_schema(lang, crumbs)]}
    out = head(lang, "services", v["title"], v["desc"], schema) + header(lang, "services")
    blocks = ""
    for i, k in enumerate(SERVICE_ORDER):
        s = SERVICES[k][lang]
        inc = "".join(f"<li>{E(t)}</li>" for t in s["includes"][:4])
        blocks += (f'<article class="sv-block reveal{" flip" if i % 2 else ""}"><div class="sv-img">{photo(k, lang, "(max-width: 860px) 92vw, 540px")}</div>'
                   f'<div class="sv-txt"><span class="eyebrow">0{i + 1} · {E(s["tags"])}</span><h2>{E(s["name"])}</h2><p class="lead">{E(s["card"])}</p>'
                   f'<ul class="checks">{inc}</ul><a class="btn ghost" href="{p[k]}">{v["see"]} {ARROW}</a></div></article>')
    duo = "".join(f'<div class="duo-card reveal" style="--d:{i * 0.08:.2f}s"><span class="mono">0{i + 1}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>'
                  for i, (t, d) in enumerate(v["duo"]))
    steps = "".join(f'<li class="step reveal" style="--d:{i*0.1:.2f}s"><h3>{E(t)}</h3><p>{E(d)}</p><div class="res"><b>{h["res"]}</b>{E(r)}</div></li>'
                    for i, (t, d, r) in enumerate(h["steps"]))
    out += f'''
<div class="page-hero"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{p["home"]}">{u["home_crumb"]}</a><span>/</span>{E(v["eyebrow"])}</nav>
<span class="eyebrow">{v["eyebrow"]}</span><h1>{v["h1"]}</h1><p class="lead">{v["lead"]}</p>
</div></div>
<section style="padding-top:10px"><div class="wrap sv-list">{blocks}</div></section>
{usecases(lang)}
<section class="duo-sec" style="padding-top:0"><div class="wrap">
<div class="sec-head reveal"><span class="eyebrow">{v["duo_eyebrow"]}</span><h2>{v["duo_h2"]}</h2></div>
<div class="duo">{duo}</div>
</div></section>
<section class="dark"><div class="wrap">
<div class="sec-head reveal"><span class="eyebrow">{h["pr_eyebrow"]}</span><h2>{h["pr_h2"]}</h2><p class="lead">{h["pr_lead"]}</p></div>
<ol class="steps">{steps}</ol>
</div></section>
<section></section>
{cta_band(lang, u["cta_band"])}
'''
    out += footer(lang)
    write(p["services"], out)


def page_projects(lang):
    v, u, p = PROJECTS_PAGE[lang], UI[lang], PATHS[lang]
    crumbs = [(u["home_crumb"], p["home"]), (v["eyebrow"], p["projects"])]
    lst = {"@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": BASE + w["href"], "name": w["name"]} for i, w in enumerate(WORK)]}
    schema = {"@context": "https://schema.org", "@graph": [business(lang), lst, crumb_schema(lang, crumbs)]}
    out = head(lang, "projects", v["title"], v["desc"], schema) + header(lang, "projects")
    index = "".join(f'<li><a href="#{w["id"]}">{E(w["name"])}</a></li>' for w in WORK)
    arts = ""
    for i, w in enumerate(WORK):
        t = w[lang]
        built = "".join(f"<li>{E(x)}</li>" for x in t["built"])
        chips = "".join(f"<span>{E(c)}</span>" for c in t["chips"])
        host = w["href"].strip("/").replace("work/", "")
        arts += (f'<article class="pj reveal" id="{w["id"]}"><a class="pj-media" href="{w["href"]}" tabindex="-1" aria-hidden="true">'
                 f'<span class="pj-bar"><i></i><i></i><i></i><span>xcode.li/work/{E(host)}</span></span>'
                 f'<img src="{w["poster"]}" alt="" loading="{"eager" if i == 0 else "lazy"}" decoding="async" width="1920" height="1086"></a>'
                 f'<div class="pj-txt"><span class="eyebrow">{E(t["tag"])}</span><h2>{E(w["name"])}</h2><p class="lead">{E(t["p"])}</p>'
                 f'<h3>{v["built_h"]}</h3><ul class="checks">{built}</ul><div class="pj-chips">{chips}</div>'
                 f'<div class="pj-foot"><span class="pj-status"><span class="dot"></span>{v["status"]}</span>'
                 f'<a class="btn" href="{w["href"]}">{v["open"]} {ARROW}</a></div></div></article>')
    out += f'''
<div class="page-hero"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{p["home"]}">{u["home_crumb"]}</a><span>/</span>{E(v["eyebrow"])}</nav>
<span class="eyebrow">{v["eyebrow"]}</span><h1>{v["h1"]}</h1><p class="lead">{v["lead"]}</p>
<p class="show-note">{v["note"]}</p>
<ul class="pj-index">{index}</ul>
</div></div>
<section style="padding-top:10px"><div class="wrap pj-list">{arts}</div></section>
{cta_band(lang, v["cta_h2"], v["cta_p"])}
'''
    out += footer(lang)
    write(p["projects"], out)


def page_legal(lang, key):
    global TODO_COUNT
    L, u, p = LEGAL[lang][key], UI[lang], PATHS[lang]
    body = L["html"].replace("{email}", EMAIL)
    TODO_COUNT += len(re.findall(r"\[\[", body))
    crumbs = [(u["home_crumb"], p["home"]), (L["h1"], p[key])]
    schema = {"@context": "https://schema.org", "@graph": [crumb_schema(lang, crumbs)]}
    out = head(lang, key, L["title"], L["desc"], schema) + header(lang, key)
    out += f'''
<div class="page-hero"><div class="wrap"><h1 style="max-width:none">{L["h1"]}</h1></div></div>
<section style="padding-top:0"><div class="wrap legal">{todo(body)}</div></section>
'''
    out += footer(lang)
    write(p[key], out)


def page_404():
    lang = "de"
    u = UI[lang]
    t = f'{UI["de"]["nf_title"]} / {UI["en"]["nf_title"]}'
    out = head("de", "home", t + " | xcode", UI["de"]["nf_text"], {"@context": "https://schema.org"}, noindex=True)
    out = out.replace(f'<link rel="canonical" href="{url("de", "home")}">', "")
    out = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">', "", out)
    out += header("de", "home")
    out += f'''
<div class="page-hero"><div class="wrap"><span class="eyebrow">404</span><h1>{UI["de"]["nf_title"]}</h1><p class="lead">{UI["de"]["nf_text"]}</p>
<p class="lead" style="margin-top:-6px">{UI["en"]["nf_text"]}</p>
<div class="cta-row" style="margin-top:20px"><a class="btn" href="/">{UI["de"]["nf_btn"]} {ARROW}</a><a class="btn ghost" href="/en/">{UI["en"]["nf_btn"]}</a></div></div></div>
'''
    out += footer("de")
    write("/404.html", out)


def sitemap():
    keys = ["home", "services", "projects"] + SERVICE_ORDER + ["imprint", "privacy"]
    rows = []
    for key in keys:
        for lang in ("de", "en"):
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{url(l, key)}"/>' for l in ("de", "en"))
            alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{url("en", key)}"/>'
            prio = "1.0" if key == "home" and lang == "de" else ("0.9" if key == "home" else ("0.8" if key in SERVICE_ORDER + ["services", "projects"] else "0.3"))
            rows.append(f"<url><loc>{url(lang, key)}</loc><lastmod>{LASTMOD}</lastmod><priority>{prio}</priority>{alts}</url>")
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n"
    write("/sitemap.xml", xml)
    write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    # IndexNow (Bing and others): public file that proves the domain is ours. See tools/indexnow.py
    write(f"/{INDEXNOW_KEY}.txt", INDEXNOW_KEY)


FONTS = {
    "serif": ["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", r"C:\Windows\Fonts\georgiab.ttf",
              "/System/Library/Fonts/Supplemental/Georgia Bold.ttf", "DejaVuSerif-Bold.ttf"],
    "sans": ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", r"C:\Windows\Fonts\segoeui.ttf",
             "/System/Library/Fonts/Supplemental/Arial.ttf", "DejaVuSans.ttf"],
    "sansbold": ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", r"C:\Windows\Fonts\segoeuib.ttf",
                 "/System/Library/Fonts/Supplemental/Arial Bold.ttf", "DejaVuSans-Bold.ttf"],
    "display": [os.path.join(SRC, "fonts", "SpaceGrotesk-Bold.ttf"), r"C:\Windows\Fonts\segoeuib.ttf",
                "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "DejaVuSans-Bold.ttf"],
    "mono": ["/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", r"C:\Windows\Fonts\consola.ttf",
             "/System/Library/Fonts/Menlo.ttc", "DejaVuSansMono.ttf"],
}


def font(kind, size):
    """First font from FONTS[kind] that exists on this machine (Linux, Windows or macOS)."""
    from PIL import ImageFont
    for path in FONTS[kind]:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    print(f"warning: no {kind} font found, using Pillow's default font")
    try:
        return ImageFont.load_default(size)
    except TypeError:  # Pillow < 10.1
        return ImageFont.load_default()


def xmark(d, x0, y0, size, blue="#4a78ff", stroke=11):
    """Draw the xcode mark's two chevrons (cream ">" and blue "<", on the logo's 100-unit grid) in a size x size box."""
    u = size / 100.0
    w = stroke * u
    for pts, col in (([(25, 28), (47, 50), (25, 72)], "#f3efe6"), ([(75, 28), (53, 50), (75, 72)], blue)):
        p = [(x0 + x * u, y0 + y * u) for x, y in pts]
        d.line(p, fill=col, width=round(w), joint="curve")
        for cx, cy in (p[0], p[2]):  # round caps
            d.ellipse([cx - w / 2, cy - w / 2, cx + w / 2, cy + w / 2], fill=col)


def images():
    from PIL import Image, ImageDraw
    S = 2
    W, H = 1200 * S, 630 * S
    im = Image.new("RGB", (W, H), "#15171c")
    d = ImageDraw.Draw(im)
    # mountains
    d.polygon([(0, 470 * S), (160 * S, 300 * S), (260 * S, 380 * S), (430 * S, 190 * S), (540 * S, 330 * S), (700 * S, 150 * S), (860 * S, 360 * S), (960 * S, 270 * S), (1200 * S, 440 * S), (1200 * S, H), (0, H)], fill="#1f222a")
    d.polygon([(0, 540 * S), (200 * S, 420 * S), (380 * S, 500 * S), (600 * S, 380 * S), (820 * S, 500 * S), (1000 * S, 410 * S), (1200 * S, 520 * S), (1200 * S, H), (0, H)], fill="#2a2e38")
    # river
    pts = []
    import math
    for i in range(0, 1201, 8):
        y = 585 + 22 * math.sin(i / 120.0)
        pts.append((i * S, y * S))
    d.line(pts, fill="#2a56d6", width=26 * S, joint="curve")
    for x in (180, 470, 760, 1040):
        y = 585 + 22 * math.sin(x / 120.0)
        d.rounded_rectangle([(x - 8) * S, (y - 8) * S, (x + 8) * S, (y + 8) * S], radius=3 * S, fill="#f3efe6")
    d.ellipse([(930) * S, 90 * S, 1050 * S, 210 * S], fill="#4a78ff")
    sans = font("sans", 34 * S)
    mono = font("mono", 24 * S)
    # logo: outlined tile (the logo's "on dark" version) + "xcode" wordmark with a blue x
    m = 112
    d.rounded_rectangle([72 * S, 112 * S, (72 + m) * S, (112 + m) * S], radius=round(m * .22 * S), outline="#33363f", width=3 * S)
    xmark(d, 72 * S, 112 * S, m * S, blue="#5b86ff")
    word = font("display", 116 * S)
    top, bottom = d.textbbox((0, 0), "xcode", font=word)[1::2]
    ty = (112 + m / 2) * S - (top + bottom) / 2
    tx = (72 + m + 30) * S
    d.text((tx, ty), "x", font=word, fill="#7b9cff")
    d.text((tx + d.textlength("x", font=word) - 4 * S, ty), "code", font=word, fill="#f3efe6")
    d.text((76 * S, 270 * S), "IT-Support · Websites · Software", font=sans, fill="#f3efe6")
    d.text((76 * S, 320 * S), "Freelance IT aus dem Rheintal / Liechtenstein", font=sans, fill="#a9a69d")
    d.text((76 * S, 62 * S), "XCODE.LI", font=mono, fill="#7b9cff")
    im = im.resize((1200, 630), Image.LANCZOS)
    im.save(os.path.join(DIST, "assets", "og-image.png"), optimize=True)
    # icons
    ic = Image.new("RGB", (180 * 4, 180 * 4), "#15171c")  # iOS rounds the corners itself
    g = ImageDraw.Draw(ic)
    xmark(g, 0, 0, 180 * 4)
    ic = ic.resize((180, 180), Image.LANCZOS)
    ic.save(os.path.join(DIST, "assets", "apple-touch-icon.png"), optimize=True)
    ic.resize((32, 32), Image.LANCZOS).save(os.path.join(DIST, "favicon.ico"), format="ICO", sizes=[(32, 32)])


def minify_css(path):
    """Smaller stylesheet for the browser: drops comments and line breaks; the readable source stays in src."""
    with open(path, encoding="utf-8") as f:
        css = f.read()
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s*\n\s*", " ", css)
    css = re.sub(r"\s*([{};])\s*", r"\1", css).strip()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(css + "\n")


def main():
    # Keep the previous images so a failed images() step never leaves dist without them.
    previous = {}
    for rel in GENERATED:
        p = os.path.join(DIST, rel)
        if os.path.exists(p):
            with open(p, "rb") as f:
                previous[rel] = f.read()
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(os.path.join(DIST, "assets"))
    shutil.copytree(os.path.join(SRC, "assets"), os.path.join(DIST, "assets"), dirs_exist_ok=True)
    minify_css(os.path.join(DIST, "assets", "style.css"))
    # Hand-written demo pages (concept work), copied as they are
    shutil.copytree(os.path.join(SRC, "work"), os.path.join(DIST, "work"), dirs_exist_ok=True)
    # Hosting config (headers, caching) must ship inside dist, which is what gets deployed.
    # Without outputDirectory, so deploying the dist folder on its own still works.
    with open(os.path.join(ROOT, "vercel.json"), encoding="utf-8") as f:
        vercel = json.load(f)
    vercel.pop("outputDirectory", None)
    write("/vercel.json", json.dumps(vercel, indent=2) + "\n")
    for lang in ("de", "en"):
        page_home(lang)
        for k in SERVICE_ORDER:
            page_service(lang, k)
        page_services(lang)
        page_projects(lang)
        page_legal(lang, "imprint")
        page_legal(lang, "privacy")
    page_404()
    sitemap()
    try:
        images()
    except Exception as e:  # e.g. Pillow not installed
        missing = [rel for rel in GENERATED if rel not in previous]
        for rel, data in previous.items():
            with open(os.path.join(DIST, rel), "wb") as f:
                f.write(data)
        print(f"warning: could not generate images ({e}); kept the previous ones"
              + (f"; MISSING: {', '.join(missing)}" if missing else ""))
    n = sum(len(fs) for _, _, fs in os.walk(DIST))
    print(f"built {n} files into {DIST}; placeholders to fill: {TODO_COUNT}")


if __name__ == "__main__":
    main()
