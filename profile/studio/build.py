#!/usr/bin/env python3
"""Draws every picture of the organisation page. Needs `pip install fonttools brotli numpy`.

    python3 profile/studio/build.py            write them
    python3 profile/studio/build.py --check    fail when one on disk is out of date

kit.py is shared with xcycx/spectra-blood. A part that starts to work moves from "planned" to
"works" in PARTS, and the anatomy is drawn again.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import heart
from kit import AMBER, BG, COOL, FACES, INK, MUTE, PANEL, RED, ROSE, TEXT, W, Sheet, backdrop, chip, film, panel, small_font, ticks

OUT = Path(__file__).resolve().parents[1] / "assets"
LETTERS = {
    "v": ("00000", "00000", "10001", "10001", "10001", "01010", "00100"),
    "i": ("00100", "00000", "01100", "00100", "00100", "00100", "01110"),
    "s": ("00000", "00000", "01111", "10000", "01110", "00001", "11110"),
    "c": ("00000", "00000", "01111", "10000", "10000", "10000", "01111"),
    "e": ("00000", "00000", "01110", "10001", "11111", "10000", "01111"),
    "r": ("00000", "00000", "10111", "11000", "10000", "10000", "10000"),
    "a": ("00000", "00000", "01110", "00001", "01111", "10001", "01111"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
}
# name, what it is, its place in the body, state
PARTS = (("nu11.ux", "draws our windows", "the skin", "works"),
         ("nu11.sh", "shell: bar, dock, launcher", "the fluid", "works"),
         ("nu11.wire", "how the two talk", "the nerves", "works"),
         ("nu11.wm", "compositor, endless canvas", "the vessels", "works"),
         ("nu11.gate", "lock and login screen", "the clot", "works"),
         ("nu11.os", "system tool", "the pump", "works"),
         ("linux-nu11void", "two tuned kernels", "the drive", "planned"),
         ("Void Linux", "glibc, runit, xbps", "the bones", "base"))
TONE = {"works": RED, "planned": AMBER, "base": COOL}


def pixels(word, x0, y0, cell, size):
    return "".join(f"M{x0 + (i * 6 + k) * cell:g} {y0 + r * cell:g}h{size}v{size}h-{size}z"
                   for i, c in enumerate(word) for r, row in enumerate(LETTERS[c]) for k, bit in enumerate(row) if bit == "1")


def banner():
    h = 500
    s = Sheet(W, h, "nu11void", "A Linux distribution on Void with a desktop written in Blood. A human heart drawn in characters beats beside the name, which drips.")
    backdrop(s, 8, ((W + 10, 330, 195, 14, 760), (W + 10, 70, 165, 9, 520), (-10, 380, -10, 9, 600), (470, h + 10, -70, 7, 420)), .85, 10)
    s.defs.append(f'<linearGradient id="fade"><stop stop-color="{BG}" stop-opacity=".92"/><stop offset=".5" stop-color="{BG}" stop-opacity=".62"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></linearGradient>'
                  f'<radialGradient id="halo"><stop stop-color="#2a0710" stop-opacity=".95"/><stop offset=".6" stop-color="{BG}" stop-opacity=".8"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient>')
    s.rect(0, 0, W, h, "url(#fade)")
    # the bar of the desktop
    s.rect(0, 0, W, 36, PANEL, extra='fill-opacity=".82"')
    s.path(f"M0 36.5H{W}", INK, 1, extra='stroke-opacity=".12"')
    s.path(f"M0 1H{W}", RED, 2)
    for i in range(4):
        s.rect(16 + i % 2 * 8, 11 + i // 2 * 8, 6.5, 6.5, RED if i == 0 else MUTE)
    s.text(46, 23.5, "NU11VOID", 13, MUTE, "mono", 1.8)
    s.text(W - 20, 23.5, "PRE-ALPHA", 13, ROSE, "mono", 1.8, "end")
    # the name, and what runs out of it
    cell, size, x0, y0 = 13, 11.5, 44, 84
    name = pixels("nu11void", x0, y0, cell, size)
    s.add(f'<path d="{name}" fill="{RED}" opacity=".35" transform="translate(0 3)"/><path d="{name}" fill="{RED}"/>')
    s.add(f'<path d="{pixels("OS", x0 + 42 * cell, y0, cell, size)}" fill="{INK}"/>')
    foot = y0 + 6 * cell
    for j, (k, run) in enumerate(((7, 2), (9, 4), (12, 3), (15, 7), (20, 2), (23, 5), (26, 3), (28, 1), (30, 5), (37, 6), (40, 3))):
        px = x0 + k * cell
        for q in range(run):
            s.add(f'<path d="M{px} {foot + (q + 1) * cell}h{size}v{size}h-{size}z" fill="{RED}" opacity="{.62 * (1 - q / run) + .08:.2f}"/>')
        s.add(f'<path class="move drip" style="animation-delay:-{j * 1.7 % 5:.1f}s" d="M{px} {foot + run * cell}h{size}v{size}h-{size}z" fill="{RED}"/>')
    s.css.append("@keyframes drip{0%,40%{transform:translateY(0);opacity:.7}75%{opacity:.6}95%,100%{transform:translateY(34px);opacity:0}}.drip{animation:drip 5s cubic-bezier(.6,0,.9,.6) infinite}")
    end = s.text(44, 316, "Written in Blood.", 31, INK)
    s.text(end + 11, 316, "Void to the bone.", 31, MUTE)
    s.text(44, 352, "A LINUX DISTRIBUTION, OPENED UP", 15, ROSE, "mono", 2.6)
    # the heart
    cw, ch, cols, rows, cx = 6.2, 10.4, 58, 34, 930
    s.add(f'<ellipse cx="{cx}" cy="222" rx="215" ry="205" fill="url(#halo)"/>')
    s.css.append(f"@font-face{{font-family:gm;src:url(data:font/woff2;base64,{small_font(heart.RAMP)})}}"
                 f"text{{font:10.4px gm,ui-monospace,monospace;white-space:pre}}.g0{{fill:#8a1429}}.g1{{fill:#c91d3b}}.g2{{fill:{RED}}}.g3{{fill:#ffd3da}}"
                 "@keyframes lub{0%,32%,100%{transform:scale(1)}8%{transform:scale(1.045)}15%{transform:scale(1.005)}22%{transform:scale(1.03)}}"
                 f".lub{{transform-origin:{cx}px 250px;animation:lub 1.2s ease-in-out infinite}}")
    s.add('<g class="lub">')
    film(s, heart.frames(cols, rows, 32, cw, ch, cx - cols * cw / 2, 58), 7.2, "f")
    s.add("</g>")
    facts = (("BASE", "Void: glibc, runit, xbps"), ("DESKTOP", "nu11.de"), ("CANVAS", "windows without edges"), ("LANGUAGE", "Blood"))
    gap, m = 12, 24
    w = (W - 2 * m - 3 * gap) / 4
    for i, (k, v) in enumerate(facts):
        x, y = m + i * (w + gap), 410
        s.rect(x, y, w, 70, PANEL, RED, 'fill-opacity=".88" stroke-opacity=".45"')
        s.rect(x, y, w, 2, RED)
        ticks(s, x + 4, y + 4, w - 8, 62)
        s.rect(x + 18, y + 19, 7, 7, RED)
        s.text(x + 34, y + 27, k, 13, MUTE, "mono", 2)
        s.text(x + 18, y + 52, v, 17, INK)
    return s


def organ(name, c):
    """What is drawn on a plate, on a square of 200."""
    line = f'fill="none" stroke="{c}" stroke-width="3"'
    if name == "nu11.ux":
        return f'<path {line} d="M30 34H112V104H30zM30 52H112M128 70H172V160H128zM128 86H172M46 122H110V166H46z"/><path fill="{c}" fill-opacity=".45" d="M42 64H86V72H42zM42 80H100V88H42z"/>'
    if name == "nu11.sh":
        return (f'<path {line} d="M20 22H180V42H20zM60 156H140V178H60z"/><path fill="{c}" d="M27 28h8v8h-8zM84 28h32v8H84zM164 28h8v8h-8zM68 162h10v10H68zM86 162h10v10H86zM104 162h10v10h-10zM122 162h10v10h-10z"/>'
                f'<path {line} stroke-opacity=".5" d="M132 56H180V104H132zM20 56H84V92H20z"/>')
    if name == "nu11.wire":
        return f'<path {line} d="M14 100H60L70 74L86 140L104 52L118 116L126 100H186"/><path fill="{c}" d="M6 92h16v16H6zM178 92h16v16h-16z"/>'
    if name == "nu11.wm":
        dots = "".join(f"M{x} {y}h4v4h-4z" for x in range(18, 190, 26) for y in range(18, 190, 26))
        return f'<path fill="{c}" fill-opacity=".6" d="{dots}"/><path fill="{PANEL}" stroke="{c}" stroke-width="3" d="M32 40H92V84H32zM92 40H140V84H92zM112 116H176V166H112z"/><path {line} d="M62 84C62 130 90 140 112 140"/>'
    if name == "nu11.gate":
        return f'<path {line} d="M64 92H136V152H64zM78 92V70A22 22 0 0 1 122 70V92"/><path fill="{c}" d="M94 112h12v20H94z"/>'
    if name == "nu11.os":
        return f'<path {line} d="M52 160V74A24 24 0 0 1 100 74V126A24 24 0 0 0 148 126V44M132 62L148 42L164 62"/>'
    if name == "linux-nu11void":
        pins = "".join(f"M{p} 30V54M{p} 146V170M30 {p}H54M146 {p}H170" for p in (72, 100, 128))
        return f'<path {line} d="M54 54H146V146H54z{pins}"/><path fill="{c}" fill-opacity=".5" d="M80 80h40v40H80z"/>'
    return f'<circle cx="100" cy="100" r="62" {line} stroke-dasharray="290 100"/><circle cx="100" cy="100" r="34" {line}/>'


def anatomy():
    gap = 76
    h = 206 + gap * len(PARTS)
    s = panel("anatomy", len(PARTS), "opened up, top to bottom", h, "The parts of nu11void from the skin to the bones: "
              + "; ".join(f"{n}, {what}, {st}" for n, what, _, st in PARTS) + ".", 21)
    cx, k = 330, .74
    s.css.append("@keyframes hover{50%{transform:translateY(-5px)}}.plate{animation:hover 6s ease-in-out infinite}")
    spine = f"M{cx} {h - 80}V98"
    for i in reversed(range(len(PARTS))):
        name, what, place, state = PARTS[i]
        c, y = TONE[state], 122 + i * gap
        dash = ' stroke-dasharray="8 6"' if state == "planned" else ""
        m = f"matrix({k * 1.25:.3f} {k * .4:.3f} {-k * 1.25:.3f} {k * .4:.3f} {cx} {y - 80 * k * .5:.1f})"
        s.add(f'<g class="plate" style="animation-delay:-{i * .55:.2f}s"><g transform="{m}">'
              f'<path d="M0 0H200V200H0z" fill="{BG}" transform="translate(9 9)" opacity=".7"/>'
              f'<path d="M0 0H200V200H0z" fill="#12070b" fill-opacity=".93" stroke="{c}" stroke-width="2.5"{dash}/>'
              f'<g opacity="{1 if state == "works" else .75}">{organ(name, c)}</g></g></g>')
        ly = y + 32
        s.path(f"M{cx + 185 * .98:.0f} {ly - .5}H622", c, 1, extra=f'stroke-opacity=".55"{dash and chr(32) + "stroke-dasharray=" + chr(34) + "4 4" + chr(34)}')
        s.rect(622, ly - 4.5, 8, 8, c, extra='class="beat"' if state == "works" else "")
        s.text(644, ly - 1, name, 21, INK)
        s.text(644, ly + 20, what, 16, MUTE)
        s.text(1070, ly + 6, {"works": "works", "planned": "planned", "base": "base"}[state], 16, {RED: ROSE}.get(c, c), "mono", anchor="end")
        s.text(890, ly + 6, place, 16, TEXT)
    s.path(spine, RED, 7, extra='stroke-opacity=".16"')
    s.path(spine, RED, 1.5, extra='stroke-opacity=".55"')
    s.pulse(spine, 4, 0, 4, "#ffd3da", 6)
    s.pulse(spine, 4, 2, 4, ROSE, 6)
    s.text(48, h - 46, "works: runs in our tests on virtual screens and machines, not yet on a real computer", 15, MUTE)
    return s


def canvas():
    h = 500
    s = panel("nu11.wm", "canvas", "your screen is a view", h, "Windows lie on a canvas without edges, joined in groups where they snap together. A frame, the screen, moves and zooms over it.", 33)
    x, y, w, ph = 40, 84, W - 80, h - 124
    s.defs.append(f'<clipPath id="in"><rect x="{x}" y="{y}" width="{w}" height="{ph}"/></clipPath>'
                  f'<pattern id="grid" width="26" height="26" patternUnits="userSpaceOnUse"><path d="M12 12h2v2h-2z" fill="{INK}" fill-opacity=".28"/></pattern>')
    s.add('<g clip-path="url(#in)">')
    s.rect(x, y, w, ph, "#08090d")
    s.rect(x, y, w, ph, "url(#grid)")
    wins = ((92, 128, 190, 124, "foot", "term"), (282, 128, 150, 124, "files", "list"), (92, 252, 340, 86, "vitals", "wave"),
            (520, 210, 236, 150, "editor", "code"), (756, 210, 120, 150, "chat", "list"), (560, 382, 150, 66, "music", "bars"), (900, 116, 150, 92, "clock", "clock"),
            (926, 356, 124, 84, "notes", "list"), (232, 380, 170, 66, "mail", "list"))
    for d in ("M432 230C470 230 480 280 520 280", "M756 240C840 200 830 160 900 160", "M640 360V382", "M876 320C910 330 900 396 926 396", "M330 338C330 360 318 360 318 380", "M402 412C470 420 500 414 560 414"):
        s.path(d, RED, 6, extra='stroke-opacity=".14"')
        s.path(d, "#b3203a", 1.8)
        s.pulse(d, 3.6, len(d) * .37 % 3, 3, "#ffd3da", 14)
    for i, (a, b, ww, wh, title, kind) in enumerate(wins):
        s.rect(a + 2, b + 2, ww - 4, wh - 4, PANEL, RED if i in (0, 3) else MUTE, f'stroke-opacity="{.9 if i in (0, 3) else .45}"')
        s.rect(a + 2, b + 2, ww - 4, 20, INK, extra='fill-opacity=".07"')
        s.rect(a + 10, b + 9, 6, 6, RED)
        s.text(a + 22, b + 17, title, 13, TEXT)
        ix, iy, iw = a + 14, b + 36, ww - 28
        if kind in ("term", "code", "list"):
            for r in range(int((wh - 44) // 13)):
                c = (ROSE, MUTE, MUTE, INK)[(r * 5 + i) % 4]
                off = (0, 14, 28, 14)[r % 4] if kind == "code" else 0
                s.rect(ix + off, iy + r * 13, (iw - off) * (.35 + (r * 37 + i * 23) % 60 / 100), 4, c, extra='fill-opacity=".6"')
        elif kind == "wave":
            d = f"M{ix} {iy + 24}" + "h26l5 -5l5 5h8l4 6l6 -30l7 38l5 -14h12" * 4 + f"H{ix + iw}"
            s.path(d, RED, 1.5, extra='stroke-opacity=".6"')
            s.pulse(d, 3, 0, 2.5, "#ffd3da", 10)
        elif kind == "bars":
            for r in range(15):
                bh = 4 + (r * 29) % 19
                s.rect(ix + r * 8, iy + 20 - bh, 5, bh, ROSE, extra=f'class="beat" style="animation-delay:-{r * .33 % 2.4:.2f}s"')
        else:
            s.text(ix, iy + 34, "07", 40, INK, "dot")
            s.text(ix + 62, iy + 34, "50", 40, RED, "dot")
    # the screen: everything outside it is dim. It is drawn around 0 0 and moved.
    vw, vh = 380, 220
    stops = ((0, 262, 232, 1), (14, 262, 232, 1), (30, 692, 286, 1), (44, 692, 286, 1), (58, 560, 272, 1.68), (72, 560, 272, 1.68), (86, 975, 190, .72), (95, 975, 190, .72), (100, 262, 232, 1))
    s.css.append("@keyframes cam{" + "".join(f"{p}%{{transform:translate({a}px,{b}px) scale({z})}}" for p, a, b, z in stops)
                 + "}.cam{transform:translate(262px,232px);animation:cam 18s cubic-bezier(.6,0,.2,1) infinite}")
    s.add(f'<g class="cam"><path fill="{BG}" fill-opacity=".62" fill-rule="evenodd" d="M-2400 -2400H2400V2400H-2400zM{-vw / 2} {-vh / 2}V{vh / 2}H{vw / 2}V{-vh / 2}z"/>'
          f'<path d="M{-vw / 2} {-vh / 2}H{vw / 2}V{vh / 2}H{-vw / 2}z" fill="none" stroke="{ROSE}" stroke-width="2.5" vector-effect="non-scaling-stroke"/>'
          f'<path d="M{-vw / 2} {-vh / 2}H{vw / 2}v8H{-vw / 2}z" fill="{RED}"/></g></g>')
    s.rect(x, y, w, ph, "none", INK, 'stroke-opacity=".14"')
    return s


def vitals():
    """From the READMEs of nu11.wm and nu11.sh, 2026-12-28."""
    h = 486
    s = panel("vital signs", "Rust, then Blood", "one virtual machine, no GPU", h, "Memory of the compositor with 0, 10, 25 and 50 terminals: 114, 130, 141 and 155 MB in Rust, "
              "8, 15, 23 and 30 MB in Blood. At rest neither compositor wakes up.", 45)
    s.text(48, 108, "MEMORY OF THE COMPOSITOR", 14, MUTE, "mono", 1.8)
    x0, wide = 206, 420
    for i, (n, old, new) in enumerate(((0, 114, 8), (10, 130, 15), (25, 141, 23), (50, 155, 30))):
        y = 134 + i * 62
        s.text(180, y + 24, f"{n} terminals" if n else "empty", 17, TEXT, anchor="end")
        s.rect(x0, y, wide * old / 155, 14, COOL, extra='fill-opacity=".38"')
        s.text(x0 + wide * old / 155 + 10, y + 13, f"{old} MB", 15, MUTE, "mono")
        s.rect(x0, y + 19, wide * new / 155, 18, RED)
        s.pulse(f"M{x0} {y + 28}H{x0 + wide * new / 155:.0f}", 3.2, i * .5, 4, "#ffd3da", 12)
        s.text(x0 + wide * new / 155 + 10, y + 34, f"{new} MB", 18, INK, "mono")
    s.rect(206, 390, 10, 10, COOL, extra='fill-opacity=".5"')
    end = s.text(224, 400, "xcywm, in Rust", 15, MUTE)
    s.rect(end + 24, 390, 10, 10, RED)
    s.text(end + 42, 400, "nu11.wm, in Blood", 15, TEXT)
    s.text(48, h - 46, "nu11.wm drew on the CPU here, and xcywm's GPU is imitated: a real computer will narrow the gap", 15, MUTE)
    # at rest: a flat line, and that is the good news
    bx, by, bw = 752, 92, 320
    s.defs.append(f'<pattern id="ecg" x="{bx}" y="{by}" width="16" height="16" patternUnits="userSpaceOnUse"><path d="M16 0H0V16" fill="none" stroke="{RED}" stroke-opacity=".11"/></pattern>')
    for f in ("#000", "url(#ecg)"):
        s.rect(bx, by, bw, 176, f, RED, 'fill-opacity=".6" stroke-opacity=".35"' if f == "#000" else "")
    s.text(bx + 18, by + 30, "AT REST", 14, MUTE, "mono", 1.8)
    d = f"M{bx + 1} {by + 66}h34l4 7l6 -38l7 50l5 -19h{bw - 58}"
    s.path(d, RED, 1.8, extra='stroke-opacity=".55"')
    s.pulse(d, 4, 0, 3, "#ffd3da", 12)
    s.text(bx + 18, by + 150, "0", 78, INK, "dot")
    s.text(bx + 76, by + 128, "wakeups in 5 seconds.", 17, INK)
    s.text(bx + 76, by + 150, "Here a flat line is healthy.", 15, MUTE)
    for i, (big, a, b) in enumerate((("1", "thread in the bar", "17 in the Rust one"), ("2.8", "MB, the bar as a program", "14.0 in Rust, with more in it"))):
        y = by + 188 + i * 62
        s.rect(bx, y, bw, 52, INK, extra='fill-opacity=".04"')
        s.rect(bx, y, 3, 52, RED)
        s.text(bx + 18, y + 39, big, 38, INK, "dot")
        s.text(bx + 100, y + 23, a, 16, INK)
        s.text(bx + 100, y + 42, b, 14, MUTE)
    return s


def defib():
    h = 400
    s = panel("defib", 5, "tested in a virtual machine", h, "For updates that go wrong: nu11.os takes a snapshot and updates; when two boots fail, defib starts the last good snapshot, and the pulse is back. "
              "Planned: coldpack, a kernel of Void, stays in the boot menu.", 57)
    y, sx = 190, 722
    beat = "h16q5 -9 10 0h6l4 7l6 -54l8 70l5 -23h5q6 -12 12 0h16"          # 88 wide
    d = f"M48 {y}{beat}{beat}h10{beat}h84l6 -20l6 32l5 -12h120l6 -14l6 22l5 -8H{sx}"
    s.path(d, COOL, 1.8, extra='stroke-opacity=".6" stroke-linejoin="round"')
    shock = f"M{sx} {y}l8 -88l10 150l12 -128l10 92l8 -26h20"
    s.path(shock, AMBER, 2.4, extra='stroke-linejoin="round"')
    after = f"M{sx + 68} {y}{beat}{beat}{beat}H1072"
    s.path(after, RED, 2.4, extra='stroke-linejoin="round"')
    s.pulse(d + shock[len(f"M{sx} {y}"):] + after[len(f"M{sx + 68} {y}"):], 7, 0, 3.2, "#ffd3da", 7)
    s.add(f'<ellipse class="beat" cx="{sx + 24}" cy="{y}" rx="62" ry="80" fill="{AMBER}" fill-opacity=".09"/>')
    for x, a, b, c in ((106, "snapshot", "the good state", COOL), (276, "update", "nu11.os update", COOL), (412, "boot 1", "fails", AMBER), (549, "boot 2", "fails", AMBER),
                       (sx + 24, "defib", "shocks it back", AMBER), (940, "pulse", "last good snapshot", RED)):
        s.path(f"M{x} {y + 74}V{y + 86}", c, 2)
        s.text(x, y + 108, a, 18, INK, anchor="middle")
        s.text(x, y + 130, b, 15, {RED: ROSE, COOL: MUTE}.get(c, c), anchor="middle")
    s.text(48, h - 46, "planned, if all else fails: coldpack, Void's own kernel, kept on ice in the boot menu", 15, MUTE)
    return s


# name, what it is, what it does best, its drawing on a square of 100
APPS = (("autopsy", "files and disks", "25 graphs of what fills a disk", "M50 12A38 38 0 1 1 12 50H30A20 20 0 1 0 50 30zM42 6A38 38 0 0 0 6 42H24A20 20 0 0 1 42 24z"),
        ("optics", "pictures", "24 megapixels in 14.7 MB", "M6 50Q50 4 94 50Q50 96 6 50zM50 32a18 18 0 1 0 .1 0zM50 44a6 6 0 1 0 .1 0z"),
        ("scrape", "screenshots, films, text", "there 0.11 s after the key", "M10 32V10H32M68 10H90V32M90 68V90H68M32 90H10V68M28 40H72M28 52H60M28 64H68"),
        ("tokenbleed", "a meter for coding agents", "1.2 GB of logs in 2.4 s", "M28 8H72V46Q72 60 50 62Q28 60 28 46zM28 30H72M50 62V76M50 80q-7 9 0 12q7 -3 0 -12z"),
        ("endlessvein", "walls made of characters", "13 patterns, 0.9 ms a frame", "M6 30Q20 10 34 30T62 30T94 30M6 52Q20 32 34 52T62 52T94 52M6 74Q20 54 34 74T62 74T94 74"),
        ("suture", "web sites", "a blog in 79 KB, it was 280", "M6 50Q50 14 94 50Q50 86 6 50zM26 28L32 72M42 22L48 78M58 22L64 78M74 28L78 70"))


def apps():
    w, hh, gap = 330, 136, 17
    s = panel("apps", len(APPS), "all in Blood", 412, "Our programs: " + "; ".join(f"{n}, {a}, {b}" for n, a, b, _ in APPS) + ".", 67)
    for i, (n, a, b, d) in enumerate(APPS):
        x, y = 48 + i % 3 * (w + gap), 88 + i // 3 * (hh + 14)
        s.rect(x, y, w, hh, "#0d0e13", RED, 'stroke-opacity=".5"')
        s.rect(x, y, 3, hh, RED)
        ticks(s, x + 6, y + 4, w - 10, hh - 8)
        s.add(f'<g class="beat" style="animation-delay:-{i * .4:.1f}s" transform="translate({x + 20} {y + 20}) scale(.62)"><path d="{d}" fill="none" stroke="{RED}" stroke-width="4" stroke-linejoin="round"/></g>')
        s.text(x + 98, y + 44, n, 22, INK)
        s.text(x + 98, y + 68, a, 16, MUTE)
        s.path(f"M{x + 20} {y + 95.5}H{x + w - 16}", INK, 1, extra='stroke-opacity=".1"')
        s.text(x + 20, y + 119, b, 16, TEXT)
    return s


def logo():
    """The mark: a V whose two vessels meet and drip. Square, and readable at 20 pixels."""
    n = 512
    s = Sheet(n, n, "nu11void", "A V made of red pixels, dripping.")
    s.defs.append(f'<radialGradient id="g" cx=".5" cy="1.05" r=".95"><stop stop-color="{RED}" stop-opacity=".5"/><stop offset=".55" stop-color="{RED}" stop-opacity=".14"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>')
    s.rect(0, 0, n, n, BG)
    s.rect(0, 0, n, n, "url(#g)")
    rows = ("1100011", "1100011", "0110110", "0110110", "0011100", "0001000")
    c, z = 54, 48
    x0, y0 = (n - 7 * c + c - z) / 2, 52
    for r, row in enumerate(rows):
        for k, b in enumerate(row):
            if b == "1":
                s.rect(x0 + k * c, y0 + r * c, z, z, RED)
    for k, r, seen in ((0, 2, .45), (0, 3, .16), (6, 2, .22), (3, 7, 1)):       # what runs off it, and the drop
        s.rect(x0 + k * c, y0 + r * c, z, z, RED, extra=f'opacity="{seen}"')
    return s


def main():
    out = {"logo.svg": logo().svg(still=True)}
    for name, draw in (("banner", banner), ("anatomy", anatomy), ("canvas", canvas), ("apps", apps), ("vitals", vitals), ("defib", defib)):
        s = draw()
        out[f"{name}.svg"], out[f"still/{name}.svg"] = s.svg(), s.svg(still=True)
    stale = [p for p, text in out.items() if not (OUT / p).exists() or (OUT / p).read_text() != text]
    if "--check" in sys.argv:
        print("\n".join(f"out of date: {p}" for p in stale) or f"{len(out)} pictures are up to date")
        sys.exit(bool(stale))
    for p in stale:
        (OUT / p).parent.mkdir(parents=True, exist_ok=True)
        (OUT / p).write_text(out[p])
    print(f"{len(stale)} of {len(out)} pictures written")


main()
