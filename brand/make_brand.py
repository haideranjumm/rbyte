#!/usr/bin/env python3
"""Generate the xcode logo kit (SVG, PNG, ICO) into brand/.

Based on the xcode logo project: two code chevrons, ">" and "<", meet to form the X.
Wordmark "xcode" in Space Grotesk Bold, converted to outlines so the SVGs need no font.

Run:  py brand/make_brand.py      (needs Pillow and fontTools)
"""
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TTF = os.path.join(ROOT, "src", "fonts", "SpaceGrotesk-Bold.ttf")

# Brand colours (from the logo project)
INK, PAPER = "#15171c", "#f3efe6"
RHINE, SIGNAL = "#2a56d6", "#4a78ff"
SIGNAL_DK, X_DK, LINE_DK = "#5b86ff", "#7b9cff", "#33363f"
WHITE = "#ffffff"

# Mark geometry on a 100-unit grid (as in the logo project)
MARK = {"a": [(25, 28), (47, 50), (25, 72)], "b": [(75, 28), (53, 50), (75, 72)], "w": 11, "rx": 22}
FAV = {"a": [(24, 26), (46, 50), (24, 74)], "b": [(76, 26), (54, 50), (76, 74)], "w": 15, "rx": 20}   # 32 px drawing
AVATAR = {"a": [(28, 31), (47, 50), (28, 69)], "b": [(72, 31), (53, 50), (72, 69)], "w": 10}

# Icon variants: tile fill, tile outline, chevron a, chevron b
ICONS = {
    "icon-dark":       dict(tile=INK,   line=None,    a=PAPER, b=SIGNAL),
    "icon-blue":       dict(tile=RHINE, line=None,    a=WHITE, b=INK),
    "icon-outline-on-dark": dict(tile=None, line=LINE_DK, a=PAPER, b=SIGNAL_DK),
    "icon-mono-ink":   dict(tile=None,  line=None,    a=INK,   b=INK),
    "icon-mono-white": dict(tile=None,  line=None,    a=WHITE, b=WHITE),
}
# Full logo / wordmark variants: icon style + word colour + x colour
LOGOS = {
    "light":      dict(icon="icon-dark",            word=INK,   x=RHINE),
    "dark":       dict(icon="icon-outline-on-dark", word=PAPER, x=X_DK),
    "mono-ink":   dict(icon="icon-mono-ink",        word=INK,   x=INK),
    "mono-white": dict(icon="icon-mono-white",      word=WHITE, x=WHITE),
}

WORD, TRACK = "xcode", -0.05        # letter-spacing -0.05em, as in the design
FONT_RATIO, GAP_RATIO = 0.886, 0.25  # wordmark size and gap relative to icon size (156/176, 44/176)


# ---------- font outlines ----------
font = TTFont(TTF)
GS, CMAP, UPM = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm
HMTX = font["hmtx"]


def word_layout():
    """Per-glyph SVG path + x offset (font units), and the word's bounding box."""
    x, glyphs = 0.0, []
    xmin = ymin = float("inf")
    xmax = ymax = float("-inf")
    for ch in WORD:
        g = CMAP[ord(ch)]
        pen = SVGPathPen(GS)
        GS[g].draw(pen)
        bp = BoundsPen(GS)
        GS[g].draw(bp)
        if bp.bounds:
            b = bp.bounds
            xmin, ymin = min(xmin, x + b[0]), min(ymin, b[1])
            xmax, ymax = max(xmax, x + b[2]), max(ymax, b[3])
        glyphs.append((ch, pen.getCommands(), x))
        x += HMTX[g][0] + TRACK * UPM
    return glyphs, (xmin, ymin, xmax, ymax)


GLYPHS, WBOX = word_layout()


def fmt(v):
    return ("%.2f" % v).rstrip("0").rstrip(".")


# ---------- SVG ----------
def svg_mark(style, geo=MARK, size=100, ox=0, oy=0):
    k = size / 100.0
    out = []
    if style.get("tile") or style.get("line"):
        inset = 1.5 if style.get("line") else 0
        out.append('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"%s/>' % (
            fmt(ox + inset * k), fmt(oy + inset * k), fmt((100 - 2 * inset) * k), fmt((100 - 2 * inset) * k),
            fmt(geo.get("rx", 22) * k), style.get("tile") or "none",
            ' stroke="%s" stroke-width="%s"' % (style["line"], fmt(3 * k)) if style.get("line") else ""))
    for key in ("a", "b"):
        pts = " ".join("%s,%s" % (fmt(ox + x * k), fmt(oy + y * k)) for x, y in geo[key])
        out.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"/>'
                   % (pts, style[key], fmt(geo["w"] * k)))
    return "".join(out)


def svg_word(word, xcol, ox, baseline, fsize):
    k = fsize / UPM
    parts = []
    for ch, d, gx in GLYPHS:
        col = xcol if ch == "x" else word
        parts.append('<path fill="%s" transform="translate(%s 0)" d="%s"/>' % (col, fmt(gx), d))
    return '<g transform="translate(%s %s) scale(%s %s)">%s</g>' % (fmt(ox), fmt(baseline), fmt(k), fmt(-k), "".join(parts))


def svg_doc(w, h, body, title):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %s %s" width="%s" height="%s" role="img" aria-label="%s">'
            '<title>%s</title>%s</svg>\n' % (fmt(w), fmt(h), fmt(w), fmt(h), title, title, body))


def logo_geometry(icon=100):
    """Positions for icon + wordmark, wordmark centred on the icon."""
    fsize = icon * FONT_RATIO
    k = fsize / UPM
    xmin, ymin, xmax, ymax = WBOX
    wx = icon + icon * GAP_RATIO - xmin * k
    baseline = icon / 2 + (ymax + ymin) / 2 * k
    width = wx + xmax * k
    return fsize, wx, baseline, width


def word_geometry(fsize=100):
    k = fsize / UPM
    xmin, ymin, xmax, ymax = WBOX
    return -xmin * k, ymax * k, (xmax - xmin) * k, (ymax - ymin) * k   # ox, baseline, w, h


# ---------- PNG (Pillow, 4x supersampled) ----------
SS = 4


def png_mark(d, style, size, ox=0, oy=0, geo=MARK, circle=False):
    k = size / 100.0
    if circle:
        d.ellipse([ox, oy, ox + size, oy + size], fill=style["tile"])
    elif style.get("tile") or style.get("line"):
        inset = 1.5 * k if style.get("line") else 0
        d.rounded_rectangle([ox + inset, oy + inset, ox + size - inset, oy + size - inset], radius=geo.get("rx", 22) * k,
                            fill=style.get("tile"), outline=style.get("line"), width=round(3 * k) if style.get("line") else 0)
    w = geo["w"] * k
    for key in ("a", "b"):
        p = [(ox + x * k, oy + y * k) for x, y in geo[key]]
        d.line(p, fill=style[key], width=round(w), joint="curve")
        for cx, cy in p:
            d.ellipse([cx - w / 2, cy - w / 2, cx + w / 2, cy + w / 2], fill=style[key])


def png_word(d, word, xcol, ox, baseline, fsize):
    f = ImageFont.truetype(TTF, round(fsize))
    k = fsize / UPM
    for ch, _, gx in GLYPHS:
        d.text((ox + gx * k, baseline), ch, font=f, fill=xcol if ch == "x" else word, anchor="ls")


def canvas(w, h, bg=None):
    im = Image.new("RGBA", (round(w * SS), round(h * SS)), bg or (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def save_png(im, w, h, path):
    im.resize((round(w), round(h)), Image.LANCZOS).save(path, optimize=True)


# ---------- build ----------
def main():
    dirs = {n: os.path.join(HERE, n) for n in ("icon", "logo", "wordmark", "favicon", "social")}
    for p in dirs.values():
        os.makedirs(p, exist_ok=True)
    made = []

    def out(folder, name):
        p = os.path.join(dirs[folder], name)
        made.append(os.path.relpath(p, HERE))
        return p

    # Icons
    for name, st in ICONS.items():
        with open(out("icon", name + ".svg"), "w", encoding="utf-8") as f:
            f.write(svg_doc(100, 100, svg_mark(st), "xcode"))
        for px in (512, 1024):
            im, d = canvas(px, px)
            png_mark(d, st, px * SS)
            save_png(im, px, px, out("icon", "%s-%d.png" % (name, px)))

    # Full logo (icon + wordmark) and wordmark only
    fsize, wx, baseline, width = logo_geometry(100)
    for name, v in LOGOS.items():
        body = svg_mark(ICONS[v["icon"]]) + svg_word(v["word"], v["x"], wx, baseline, fsize)
        with open(out("logo", "xcode-logo-%s.svg" % name), "w", encoding="utf-8") as f:
            f.write(svg_doc(width, 100, body, "xcode"))
        for h in (200, 800):
            s = h / 100.0
            im, d = canvas(width * s, h)
            png_mark(d, ICONS[v["icon"]], h * SS)
            png_word(d, v["word"], v["x"], wx * s * SS, baseline * s * SS, fsize * s * SS)
            save_png(im, width * s, h, out("logo", "xcode-logo-%s-%d.png" % (name, h)))

        ox, bl, ww, wh = word_geometry(100)
        with open(out("wordmark", "xcode-wordmark-%s.svg" % name), "w", encoding="utf-8") as f:
            f.write(svg_doc(ww, wh, svg_word(v["word"], v["x"], ox, bl, 100), "xcode"))
        for h in (200, 800):
            s = h / wh
            im, d = canvas(ww * s, h)
            png_word(d, v["word"], v["x"], ox * s * SS, bl * s * SS, 100 * s * SS)
            save_png(im, ww * s, h, out("wordmark", "xcode-wordmark-%s-%d.png" % (name, h)))

    # Favicon: the thicker 32 px drawing
    fav = dict(tile=INK, line=None, a=PAPER, b=SIGNAL)
    with open(out("favicon", "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(svg_doc(100, 100, svg_mark(fav, FAV), "xcode"))
    im, d = canvas(256, 256)
    png_mark(d, fav, 256 * SS, geo=FAV)
    big = im.resize((256, 256), Image.LANCZOS)
    big.save(out("favicon", "favicon.ico"), format="ICO", sizes=[(16, 16), (32, 32), (48, 48)])
    for px in (16, 32, 48):
        big.resize((px, px), Image.LANCZOS).save(out("favicon", "favicon-%d.png" % px))
    # Apple touch icon: full-bleed square, iOS rounds the corners itself
    im, d = canvas(180, 180, INK)
    png_mark(d, dict(tile=None, line=None, a=PAPER, b=SIGNAL), 180 * SS)
    save_png(im, 180, 180, out("favicon", "apple-touch-icon.png"))

    # Social: round avatar, profile picture, share/cover image
    av = dict(tile=INK, a=PAPER, b=SIGNAL)
    with open(out("social", "avatar-round.svg"), "w", encoding="utf-8") as f:
        body = '<circle cx="50" cy="50" r="50" fill="%s"/>' % INK + svg_mark(dict(a=PAPER, b=SIGNAL), dict(AVATAR, rx=0))
        f.write(svg_doc(100, 100, body, "xcode"))
    im, d = canvas(400, 400)
    png_mark(d, av, 400 * SS, geo=AVATAR, circle=True)
    save_png(im, 400, 400, out("social", "avatar-round-400.png"))
    im, d = canvas(400, 400, INK)
    png_mark(d, dict(tile=None, line=None, a=PAPER, b=SIGNAL), 400 * SS)
    save_png(im, 400, 400, out("social", "profile-square-400.png"))

    W, H = 1200, 630
    icon = 150
    fsize, wx, baseline, width = logo_geometry(icon)
    ox, oy = (W - width) / 2, (H - icon) / 2 - 20
    im, d = canvas(W, H, INK)
    png_mark(d, ICONS["icon-outline-on-dark"], icon * SS, ox * SS, oy * SS)
    png_word(d, PAPER, X_DK, (ox + wx) * SS, (oy + baseline) * SS, fsize * SS)
    tag = ImageFont.truetype(TTF, 26 * SS)
    d.text((W / 2 * SS, (oy + icon + 70) * SS), "IT  ·  WEBSITES  ·  SOFTWARE", font=tag, fill="#bdb9ae", anchor="mm")
    save_png(im, W, H, out("social", "share-1200x630.png"))

    print("\n".join(sorted(made)))
    print(len(made), "files")


if __name__ == "__main__":
    main()
