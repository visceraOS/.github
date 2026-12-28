"""A beating heart in characters: a solid made of round shapes, seen by marching rays into it."""
import math
from html import escape

import numpy as np

RAMP = " .:-=+*#%@"


def _capsule(p, a, b, ra, rb):
    a, b = np.array(a), np.array(b)
    ab = b - a
    h = np.clip(((p - a) @ ab) / (ab @ ab), 0, 1)
    return np.linalg.norm(p - a - h[..., None] * ab, axis=-1) - (ra + (rb - ra) * h)


def _join(a, b, k):
    h = np.clip(.5 + .5 * (b - a) / k, 0, 1)
    return b + (a - b) * h - k * h * (1 - h)


def _pipe(p, pts, r):
    return np.min([_capsule(p, a, b, r, r) for a, b in zip(pts, pts[1:])], axis=0)


ARCH = [(.02, .30, 0), (.06, .62, -.02), (.0, .84, -.05), (-.16, .95, -.12), (-.34, .90, -.2), (-.42, .72, -.26)]
TRUNK = [(-.12, .26, .24), (-.17, .52, .22), (-.32, .68, .10), (-.56, .74, .0)]
CAVA = [(.40, .20, -.06), (.42, .56, -.1), (.42, .98, -.12)]
CORONARY = [[(-.08, .30, .5), (-.02, .05, .62), (.07, -.2, .6), (.17, -.45, .5), (.24, -.72, .3)],
            [(-.02, .05, .62), (-.2, -.12, .58), (-.28, -.34, .45)],
            [(.07, -.2, .6), (.3, -.24, .5), (.44, -.36, .34)],
            [(.30, .22, .4), (.46, .04, .36), (.52, -.16, .2)]]


def _solid(p):
    body = _join(_capsule(p, (-.1, .0, 0), (.22, -.66, .06), .56, .2), _capsule(p, (.26, .02, .04), (.24, -.5, .06), .42, .24), .16)
    body = _join(body, _capsule(p, (.42, .28, -.02), (.5, .1, -.02), .2, .2), .1)
    body = _join(body, _capsule(p, (-.44, .32, -.06), (-.5, .18, -.04), .19, .16), .1)
    pipes = np.minimum(_pipe(p, ARCH, .125), _pipe(p, TRUNK, .11))
    pipes = np.minimum(pipes, _pipe(p, CAVA, .095))
    for x, z in ((.03, -.06), (-.12, -.1), (-.26, -.17)):         # the three that leave the arch
        pipes = np.minimum(pipes, _capsule(p, (x, .88, z), (x + .02, 1.13, z), .05, .045))
    return _join(body, pipes, .07)


def frames(cols, rows, n, cw, ch, ox, oy):
    """The heart sways from side to side; every frame is a list of coloured text lines."""
    ys, xs = np.mgrid[0:rows, 0:cols]
    span = 2.12
    u = (xs + .5 - cols / 2) * cw / (rows * ch) * span
    v = 1.17 - (ys + .5) / rows * span
    lamp = np.array([-.42, .4, .81])
    out = []
    for f in range(n):
        a = .55 * math.sin(f / n * math.tau)
        turn = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
        o = np.stack([u, v, np.full_like(u, 1.4)], -1) @ turn
        ray = np.array([0, 0, -1.]) @ turn
        t = np.zeros_like(u)
        for _ in range(60):
            t = np.minimum(t + _solid(o + t[..., None] * ray) * .85, 3)
        p = o + t[..., None] * ray
        hit = t < 2.9
        e = .012
        nrm = np.stack([_solid(p + np.eye(3)[i] * e) - _solid(p - np.eye(3)[i] * e) for i in range(3)], -1)
        nrm /= np.linalg.norm(nrm, axis=-1, keepdims=True) + 1e-9
        l = lamp @ turn
        b = .3 + .5 * np.clip(nrm @ l, 0, 1) + .5 * np.clip(nrm @ ((l - ray) / np.linalg.norm(l - ray)), 0, 1) ** 24
        flat = p * [1, 1, 0]                                            # vessels lie on the front, whatever its depth
        vessel = np.min([_pipe(flat, [(x, y, 0) for x, y, _ in c], 0) for c in CORONARY], axis=0) + (p[..., 2] < .05)
        tone = np.select([b > 1.02, b > .66, b > .42], [3, 2, 1], 0)
        lit = np.clip((b * 10).astype(int), 2, 9)
        art = vessel < .026
        tone[art] = 3
        lit[art] = np.maximum(lit[art], 7)
        parts = []
        for k in range(4):
            spans = ""
            for y in range(rows):
                at = np.flatnonzero(hit[y] & (tone[y] == k))
                if len(at):
                    line = "".join(RAMP[lit[y, x]] if hit[y, x] and tone[y, x] == k else " " for x in range(at[0], at[-1] + 1))
                    spans += f'<tspan x="{ox + at[0] * cw:.1f}" y="{oy + y * ch:.1f}">{escape(line)}</tspan>'
            if spans:
                parts.append(f'<text class="g{k}">{spans}</text>')
        out.append("".join(parts))
    return out
