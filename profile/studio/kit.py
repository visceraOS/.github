"""What every drawing shares: outlined text, the backdrop with its veins, the panel, and the still copy."""
import base64
import io
import math
import random
from html import escape
from pathlib import Path

from fontTools import subset
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

HERE = Path(__file__).parent
W = 1120
RED, ROSE, DEEP = "#ff2a4b", "#f9657e", "#7d1024"
INK, TEXT, MUTE = "#eceff4", "#c5c8cd", "#929498"
COOL, AMBER, BG, PANEL = "#a9b4c6", "#ffb05c", "#050609", "#0a0b0f"


class Face:
    def __init__(self, name):
        self.font = TTFont(HERE / "fonts" / f"{name}.woff2")
        self.glyphs, self.cmap = self.font.getGlyphSet(), self.font.getBestCmap()
        self.key = "".join(w[0] for w in name.split("-"))

    def width(self, s, size, gap=0):
        return sum(self.glyphs[self.cmap[ord(c)]].width for c in s) * size / 1000 + gap * len(s)


FACES = {"sans": Face("geist"), "mono": Face("geist-mono"), "dot": Face("doto")}


class Sheet:
    """One drawing. Letters are outlines, each stored once, so it looks the same on every machine."""

    def __init__(self, w, h, title, desc):
        self.w, self.h, self.title, self.desc = w, h, title, desc
        self.defs, self.css, self.body, self.used = [], [], [], {}

    def add(self, *parts):
        self.body += parts

    def text(self, x, y, s, size=17, fill=TEXT, face="sans", gap=0, anchor="start", extra=""):
        f = FACES[face]
        wide = f.width(s, size, gap)
        x -= {"start": 0, "middle": wide / 2, "end": wide}[anchor]
        out, at = [], 0
        for c in s:
            name = f.cmap[ord(c)]
            if c != " ":
                key = f"{f.key}{ord(c):x}"
                if key not in self.used:
                    pen = SVGPathPen(f.glyphs, lambda v: f"{v:.0f}")
                    f.glyphs[name].draw(pen)
                    self.used[key] = f'<path id="{key}" d="{pen.getCommands()}"/>'
                out.append(f'<use href="#{key}" x="{at:.0f}"/>')
            at += f.glyphs[name].width + gap * 1000 / size
        k = size / 1000
        self.add(f'<g fill="{fill}" transform="translate({x:.1f} {y:.1f}) scale({k:.4f} {-k:.4f})"{extra}>{"".join(out)}</g>')
        return x + wide

    def rect(self, x, y, w, h, fill="none", stroke="none", extra=""):
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}"{" " + extra if extra else ""}/>')

    def path(self, d, stroke=RED, width=1.5, fill="none", extra=""):
        self.add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{" " + extra if extra else ""}/>')

    def pulse(self, d, seconds, delay=0, width=2.5, color=ROSE, size=6):
        """A short bright stretch that travels along a path. It is absent from the still copy."""
        self.path(d, color, width, extra=f'class="move run" pathLength="100" stroke-linecap="round" stroke-dasharray="{size} 200" '
                  f'style="animation-duration:{seconds}s;animation-delay:{delay - seconds:.2f}s"')

    def svg(self, still=False):
        css = "".join(self.css) + ("*{animation:none!important}.move{display:none}" if still else
                                   "@media(prefers-reduced-motion:reduce){*{animation:none!important}.move{display:none}}")
        base = (f"@keyframes run{{from{{stroke-dashoffset:8}}to{{stroke-dashoffset:-104}}}}.run{{animation:run linear infinite}}"
                f"@keyframes beat{{0%,28%,100%{{opacity:.55}}8%,20%{{opacity:1}}14%{{opacity:.7}}}}.beat{{animation:beat 2.4s ease-in-out infinite}}"
                f"@keyframes blink{{50%{{opacity:0}}}}.blink{{animation:blink 1.1s steps(1) infinite}}")
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img" aria-labelledby="t d">'
                f'<title id="t">{escape(self.title)}</title><desc id="d">{escape(self.desc)}</desc>'
                f'<defs>{"".join(self.defs)}{"".join(self.used.values())}</defs><style>{base}{css}</style>{"".join(self.body)}</svg>\n')


def veins(sheet, seed, roots, opacity=.8, pulses=5):
    """Vessels that branch and thin out. `roots` = (x, y, angle in degrees, thickness, length)."""
    rnd = random.Random(seed)
    by_width, runs = {}, []

    def grow(x, y, a, thick, left, trail):
        pts = [(x, y)]
        for _ in range(rnd.randint(3, 6)):
            a += rnd.uniform(-.42, .42)
            step = rnd.uniform(16, 34)
            x, y = x + math.cos(a) * step, y + math.sin(a) * step
            pts.append((x, y))
            left -= step
        d = f"M{pts[0][0]:.0f} {pts[0][1]:.0f}"
        for p, q in zip(pts[1:], pts[2:]):
            d += f"Q{p[0]:.0f} {p[1]:.0f} {(p[0] + q[0]) / 2:.0f} {(p[1] + q[1]) / 2:.0f}"
        d += f"L{pts[-1][0]:.0f} {pts[-1][1]:.0f}"
        by_width.setdefault(round(thick, 1), []).append(d)
        trail = trail + " " + d if trail else d
        if left <= 0 or thick < .7:
            runs.append(trail.replace(" M", " L"))
            return
        side = rnd.choice((-1, 1))
        grow(x, y, a + side * rnd.uniform(.05, .25), thick * .82, left, trail)
        if rnd.random() < .85:
            grow(x, y, a - side * rnd.uniform(.5, .95), thick * .6, left * .7, trail)

    for x, y, a, thick, length in roots:
        grow(x, y, math.radians(a), thick, length, "")
    sheet.add(f'<g opacity="{opacity}" stroke-linecap="round" stroke-linejoin="round">')
    for thick, ds in sorted(by_width.items()):
        sheet.path("".join(ds), DEEP, thick)
        if thick > 2.5:                        # a lit edge gives the thick ones a body
            sheet.path("".join(ds), "#b3203a", thick * .3, extra='opacity=".7"')
    rnd.shuffle(runs)
    for d in runs[:pulses]:
        sheet.pulse(d, rnd.uniform(4, 8), rnd.uniform(0, 5), 2)
    sheet.add("</g>")


def backdrop(sheet, seed, roots, opacity=.8, pulses=5):
    w, h = sheet.w, sheet.h
    sheet.defs += [
        f'<radialGradient id="warm" cx=".95" cy="1" r=".85"><stop stop-color="{RED}" stop-opacity=".55"/><stop offset=".45" stop-color="{RED}" stop-opacity=".22"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>',
        f'<radialGradient id="cool" cx="0" cy="0" r=".6"><stop stop-color="{COOL}" stop-opacity=".24"/><stop offset="1" stop-color="{COOL}" stop-opacity="0"/></radialGradient>',
        f'<pattern id="dots" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M19 19h2v2h-2z" fill="{INK}" fill-opacity=".2"/></pattern>']
    sheet.rect(0, 0, w, h, BG)
    for f in ("cool", "warm", "dots"):
        sheet.rect(0, 0, w, h, f"url(#{f})")
    veins(sheet, seed, roots, opacity, pulses)


def ticks(sheet, x, y, w, h, color=MUTE, n=9):
    x0, y0, x1, y1 = x + .5, y + .5, x + w - .5, y + h - .5
    sheet.path("".join(f"M{a} {b + sb * n}V{b}H{a + sa * n}" for a, b, sa, sb in
                       ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1))), color, 1)


def chip(sheet, right, y, s, color=RED, tone=ROSE, size=14):
    w = FACES["sans"].width(s, size) + 18
    sheet.rect(right - w, y, w, 23, color, color, 'fill-opacity=".16"')
    sheet.text(right - w + 9, y + 16.5, s, size, tone)
    return right - w


def panel(title, count, note, h, desc, seed):
    """A window like those of the desktop: head, counter, note, and vessels behind the glass."""
    s = Sheet(W, h, title.capitalize(), desc)
    backdrop(s, seed, ((W + 10, h * .72, 195, 7, 560), (-10, h * .4, -20, 5, 380)), .7, 4)
    x, y, w, ph = 26, 26, W - 52, h - 52
    s.rect(x, y, w, ph, PANEL, RED, 'fill-opacity=".9" stroke-opacity=".55"')
    s.rect(x, y, w, 2, RED)
    s.rect(x, y + 2, w, 43, INK, extra='fill-opacity=".035"')
    s.path(f"M{x} {y + 45.5}H{x + w}", INK, 1, extra='stroke-opacity=".12"')
    ticks(s, x + 5, y + 5, w - 10, ph - 10)
    s.rect(x + 22, y + 19, 9, 9, RED, extra='class="beat"')
    end = s.text(x + 44, y + 30, title.upper(), 18, INK, "mono", 3.2)
    s.text(end + 8, y + 30, str(count), 18, MUTE)
    chip(s, x + w - 14, y + 12, note)
    return s


def film(sheet, frames, seconds, key):
    """Show the frames one after the other. The first one is what a still shows."""
    n = len(frames)
    sheet.css.append(f".{key}{{visibility:hidden;animation:{key} {seconds}s step-end infinite}}.{key}0{{visibility:visible}}"
                     f"@keyframes {key}{{0%{{visibility:visible}}{100 / n + .06:.3f}%,to{{visibility:hidden}}}}")
    for i, f in enumerate(frames):
        sheet.add(f'<g class="{key}{f" {key}0" if i == 0 else " move"}" style="animation-delay:{i * seconds / n - seconds:.3f}s">{f}</g>')


def small_font(chars):
    """Geist Mono with only these characters, for the drop, whose letters are too many to outline."""
    font = TTFont(HERE / "fonts/geist-mono.woff2")
    opts = subset.Options()
    opts.flavor, opts.layout_features = "woff2", []
    cut = subset.Subsetter(opts)
    cut.populate(text=chars)
    cut.subset(font)
    font["head"].modified = font["head"].created    # the same bytes on every run
    font.recalcTimestamp = False
    out = io.BytesIO()
    font.flavor = "woff2"
    font.save(out)
    return base64.b64encode(out.getvalue()).decode()
