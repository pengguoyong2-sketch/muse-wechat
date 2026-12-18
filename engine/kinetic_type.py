"""Shared kinetic type. SPDX-License-Identifier: AGPL-3.0-or-later"""

import re

if __package__:
    from .kinetic_depth import DEPTH, project
    from .motion_kit import get_palette, blend, signal, MARKS
else:
    from kinetic_depth import DEPTH, project
    from motion_kit import get_palette, blend, signal, MARKS

I = "#302820"
C = "#C86443"
G = "#4E735A"
W = "#FFFEFB"
Y = "#EABA64"
M = "#DCE9DE"
D = 8


def anim(prop, keys, dur=None):
    keys = dict(keys)
    if 0 not in keys:
        keys[0] = keys[min(keys)]
    if 1 not in keys:
        keys[1] = keys[max(keys)]
    ts = sorted(keys)
    times = ";".join(f"{t:.4f}".rstrip("0").rstrip(".") for t in ts)
    values = ";".join(str(keys[t]) for t in ts)
    name = "animate"
    if prop in ("translate", "rotate", "scale", "skewX"):
        name = "animateTransform"
        prop = f'transform" type="{prop}'
    return f'<{name} attributeName="{prop}" values="{values}" keyTimes="{times}" dur="{dur or D}s" repeatCount="indefinite"/>'


def g(body, at="", a=""):
    return f"<g {at}>{a}{body}</g>"


def pos(x, y, b, extra=""):
    return g(b, f'transform="translate({x} {y}) {extra}"')


def travel(body, keys):
    return g(body, a=anim("translate", keys))


def box(x, y, w, h, f=W, r=4, s=I, l=1.5, a=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{l}">{a}</rect>'


def dot(x, y, r, f, s="none", a=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="1.4">{a}</circle>'


def path(d, s=I, l=1.5, f="none", a="", extra=""):
    return (
        f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{l}" {extra}>{a}</path>'
    )


R = "#AA4324"
E = "#305E47"


def shape(body, prop, keys):
    return g(body, a=anim(prop, keys))


def tint(i, n, color=R):
    t = 0.13 + 0.31 * i / max(1, n - 1)
    return anim("fill", {t: I, t + 0.06: color, t + 0.18: color, t + 0.30: I})


def ink(d, n, color=C, thick=1.5, start=0.12, stop=0.5):
    return path(
        d,
        color,
        thick,
        a=anim("stroke-dashoffset", {start: n, stop: 0, 0.76: 0, 0.91: -n}),
        extra=f'stroke-dasharray="{n} {n}"',
    )


EXTRA = "launch compress magnet align voice unlock balance timer grow ripple link film speed".split()


def kinetic(word, kind, index=0, theme_id="warm-cotta-craft", *, depth=True):
    """Animate a short Chinese phrase. The foreground glyphs never fade out."""
    if not re.fullmatch(r"[一-鿿]{2,7}", word):
        raise ValueError("Expected 2 to 7 Chinese characters")
    if kind in MARKS:
        return signal(word, kind, get_palette(theme_id), index)
    if kind not in EFFECTS:
        raise ValueError(kind)
    n = len(word)
    pad = {
        "code": 10,
        "press": 6,
        "lens": 7,
        "pack": 7,
        "crop": 7,
        "pit": 5,
        "select": 5,
        "pencil": 6,
    }.get(kind, 4)
    pad = {
        "launch": 13,
        "magnet": 10,
        "timer": 19,
        "unlock": 16,
        "compress": 9,
        "speed": 12,
        "grow": 10,
        "link": 7,
    }.get(kind, pad)
    if depth and kind in DEPTH:
        pad = {"press": 4, "pack": 9, "unlock": 18, "magnet": 15}.get(kind, pad)
    w = 16 * n + pad * 2
    q = w / 2
    letters = ""
    under = ""
    over = ""
    for i, char in enumerate(word):
        t = 0.12 + i * 0.05
        x = pad + 8 + i * 16
        c = tint(i, n, E if kind in ("lens", "code", "select", "run", "crop") else R)
        b = f'<text x="0" y="5.35" font-size="15.5" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-weight="700" fill="{I}" text-anchor="middle">{c}{char}</text>'
        if kind == "rock":
            b = shape(
                b,
                "rotate",
                {
                    t: 0,
                    t + 0.09: -10,
                    t + 0.22: 9,
                    t + 0.35: -6,
                    t + 0.45: 3,
                    t + 0.53: 0,
                },
            )
            b = travel(
                b,
                {
                    t: "0 0",
                    t + 0.09: "-1.7 -2.8",
                    t + 0.22: "1.7 1.5",
                    t + 0.35: "-1.1 -1.6",
                    t + 0.45: ".6 .6",
                    t + 0.53: "0 0",
                },
            )
        elif kind == "press":
            t = 0.25 + abs(i - (n - 1) / 2) * 0.024
            b = shape(
                b,
                "scale",
                {
                    0.14: "1 1",
                    t - 0.04: ".96 1.08",
                    t: "1.04 .72",
                    t + 0.045: ".96 1.12",
                    t + 0.09: "1 .93",
                    t + 0.15: "1 1",
                },
            )
            b = travel(
                b,
                {
                    0.1: "0 0",
                    0.185: "0 -3",
                    t: "0 3",
                    t + 0.045: "0 -1.8",
                    t + 0.09: "0 1",
                    t + 0.15: "0 0",
                },
            )
        elif kind == "pit":
            if i == n - 1:
                b = shape(b, "rotate", {0.23: 0, 0.3: 9, 0.37: -11, 0.47: 6, 0.57: 0})
                b = travel(
                    b,
                    {
                        0.2: "0 0",
                        0.27: "0 -2",
                        0.335: "0 4.7",
                        0.38: "0 2.3",
                        0.44: "0 4",
                        0.63: "0 4",
                        0.71: "0 -2",
                        0.79: "0 0",
                    },
                )
            else:
                b = travel(b, {t: "0 0", t + 0.06: "0 -2.6", t + 0.13: "0 0"})
        elif kind == "lens":
            t = 0.16 + i * 0.4 / max(n - 1, 1)
            b = shape(b, "scale", {t - 0.075: 1, t: 1.12, t + 0.075: 1})
        elif kind == "run":
            b = travel(b, {t: "0 0", t + 0.05: "0 -3", t + 0.12: "0 0"})
            b = shape(b, "rotate", {t: 0, t + 0.06: 8, t + 0.12: 0})
        elif kind == "belt":
            b = travel(
                b, {t: "0 0", t + 0.04: "0 -1.6", t + 0.09: "0 .4", t + 0.12: "0 0"}
            )
        elif kind == "crop":
            b = shape(b, "scale", {0.2: "1 1", 0.37: ".91 .91", 0.45: "1 1"})
        elif kind == "pack":
            b = shape(b, "rotate", {0.14: 0, 0.24: (-6 if i < n / 2 else 6), 0.42: 0})
            b = travel(
                b, {0.14: "0 0", 0.24: f"{(x-q)*.13} -2", 0.42: "0 .7", 0.48: "0 0"}
            )
        elif kind == "snap":
            b = shape(
                b,
                "scale",
                {t: "1 1", t + 0.06: ".92 1.14", t + 0.13: "1.03 .87", t + 0.20: "1 1"},
            )
        elif kind in EXTRA:
            side = 2 * i / (n - 1) - 1
            t = 0.10 + 0.32 * i / (n - 1)
            if kind == "launch":
                b = shape(
                    b, "scale", {0.10: 1, 0.22: "1 .82", 0.31: ".96 1.10", 0.44: 1}
                )
                b = travel(
                    b,
                    {
                        0.10: "0 0",
                        0.22: "0 2",
                        0.31: "0 -3.6",
                        0.58: "0 -2.6",
                        0.74: "0 0",
                    },
                )
            elif kind == "compress":
                b = shape(
                    b,
                    "scale",
                    {
                        0.11: 1,
                        0.34: ".77 1.04",
                        0.57: ".77 1.04",
                        0.69: "1.04 .98",
                        0.77: 1,
                    },
                )
                b = travel(
                    b,
                    {
                        0.11: "0 0",
                        0.34: f"{(q-x)*.21} 0",
                        0.57: f"{(q-x)*.21} 0",
                        0.69: f"{(x-q)*.035} 0",
                        0.77: "0 0",
                    },
                )
            elif kind == "magnet":
                b = travel(
                    b,
                    {
                        0.09: "0 0",
                        0.25: f"{side*6} 0",
                        0.37: f"{side*5} 0",
                        0.435: "0 0",
                        0.47: f"{side*1.7} 0",
                        0.52: "0 0",
                    },
                )
            elif kind == "align":
                b = shape(
                    b, "rotate", {0.07: 0, 0.18: (-8 if i % 2 else 8), t + 0.26: 0}
                )
                b = travel(
                    b,
                    {
                        0.07: "0 0",
                        0.18: f"0 {3 if i%2 else -3}",
                        t + 0.19: f"0 {3 if i%2 else -3}",
                        t + 0.26: "0 0",
                    },
                )
            elif kind == "voice":
                b = shape(
                    b,
                    "scale",
                    {
                        t: 1,
                        t + 0.055: ".96 1.18",
                        t + 0.095: "1 .88",
                        t + 0.14: 1,
                        t + 0.22: "1 1.11",
                        t + 0.29: 1,
                    },
                )
            elif kind == "unlock":
                b = travel(
                    b,
                    {0.27: "0 0", 0.36: "2 -2", 0.42: "3 0", 0.65: "3 0", 0.74: "0 0"},
                )
            elif kind == "balance":
                b = travel(
                    b,
                    {
                        0.1: "0 0",
                        0.24: f"0 {side*3}",
                        0.41: f"0 {-side*2.5}",
                        0.55: f"0 {side*1.2}",
                        0.66: "0 0",
                    },
                )
            elif kind == "timer":
                b = shape(b, "rotate", {t: 0, t + 0.025: -7, t + 0.06: 2, t + 0.09: 0})
                b = travel(b, {t: "0 0", t + 0.025: "0 -2", t + 0.09: "0 0"})
            elif kind == "grow":
                b = shape(
                    b,
                    "scale",
                    {0.05: 1, 0.16: "1 .80", 0.26 + t: ".96 1.12", 0.37 + t: 1},
                )
                b = travel(
                    b, {0.05: "0 0", 0.16: "0 2", 0.26 + t: "0 -2", 0.37 + t: "0 0"}
                )
            elif kind == "ripple":
                b = travel(
                    b,
                    {
                        t: "0 0",
                        t + 0.08: "0 2.2",
                        t + 0.17: "0 -2.6",
                        t + 0.25: "0 .9",
                        t + 0.35: "0 0",
                    },
                )
                b = shape(b, "rotate", {t: 0, t + 0.09: 6, t + 0.19: -5, t + 0.31: 0})
            elif kind == "link":
                b = travel(b, {0.13: "0 0", 0.25: f"{side*3} 0", 0.48: "0 0"})
            elif kind == "film":
                b = shape(b, "scale", {t: 1, t + 0.07: "1 .81", t + 0.12: 1})
            elif kind == "speed":
                b = shape(b, "skewX", {0.11: 0, 0.21: 6, 0.32: -13, 0.55: -10, 0.66: 0})
                b = travel(
                    b, {0.1: "0 0", 0.21: "-2 0", 0.34: "3 0", 0.57: "3 0", 0.69: "0 0"}
                )
        letters += pos(x, 13, b)
    if kind == "rock":
        under = ink(f"M{w-3} 24H4l4 -2", w + 4, G, 1.3, 0.25, 0.47) + ink(
            f"M3 3H{w-4}l-4 -2", w + 4, C, 1.3, 0.07, 0.28
        )
    elif kind == "press":
        under = path(f"M5 24H{w-5}", I, 1.3)
        over = shape(
            path(f"M6 20l-4 -4M5 23H1M{w-6} 20l4 -4M{w-5} 23h4", C, 1.7),
            "opacity",
            {0.24: 0, 0.27: 1, 0.32: 1, 0.42: 0},
        )
    elif kind == "pit":
        d = w - pad - 16
        under = path(f"M1 21H{d-1}l2 5h15l2 -5h2", G, 1.45)
        under += path(f"M{d} 22l2 3h13l2 -3Z", "none", 0, "#f8d2b6")
    elif kind == "code":
        under = travel(
            path("M7 8L2 13 7 18", G, 1.8),
            {0.13: "0 0", 0.23: "-1.5 0", 0.72: "-1.5 0", 0.8: "0 0"},
        )
        under += path(f"M{w-7} 8l5 5 -5 5", G, 1.8)
        stops = {0: "8 0"}
        for j in range(n):
            tick = 0.12 + 0.34 * j / n
            stops[tick] = f"{pad+16*j-1} 0"
            stops[tick + 0.009] = f"{pad+16*(j+1)-1} 0"
        stops[0.76] = f"{w-pad} 0"
        stops[0.77] = "8 0"
        under += travel(box(0, 5, 1.35, 16, C, 0, "none"), stops)
    elif kind == "pack":
        under = box(
            3,
            3,
            w - 6,
            20,
            "#f9e7c6",
            3,
            "none",
            0,
            anim("opacity", {0.1: 0, 0.4: 1, 0.69: 1, 0.81: 0}),
        )
        over = ink(f"M{q} 2H3V24H{q}", w + 26, I, 1.2, 0.23, 0.48) + ink(
            f"M{q} 2H{w-3}V24H{q}", w + 26, I, 1.2, 0.23, 0.48
        )
        over += shape(
            path(f"M{q-4} 2h8M{q-4} 24h8", C, 3),
            "opacity",
            {0.43: 0, 0.5: 1, 0.74: 1, 0.82: 0},
        )
    elif kind == "lens":
        lens = (
            dot(0, 0, 10.5, "#e3efe5", "#92b29b")
            + path("M7 8l5 5", I, 2.7)
            + path("M-6 -6l3 -2", W, 2)
        )
        under = travel(
            lens,
            {
                0.10: "13 13",
                0.16: "15 13",
                0.56: f"{w-15} 13",
                0.68: f"{w-15} 13",
                0.9: "13 13",
            },
        )
    elif kind == "select":
        for j in range(n):
            start = .09 + .055*j
            under += shape(box(5+16*j, 3, 15, 20, M, 3, "none", 0),
                           "opacity", {0:0,start:0,start+.11:1,.72:1,.93:0})
            under += shape(path(f"M{8+16*j} 24h9",G,2), "opacity",
                           {0:0,start:0,start+.12:1,.72:1,.93:0})
    elif kind == "pencil":
        under = ink(f"M3 23Q{q} 21 {w-6} 23", w - 8, C, 1.7, 0.1, 0.49)
        pen = (
            path("M0 0L2 3H-2Z", I, 1, I)
            + box(-2, 3, 4, 6, Y, 0.6, I, 1)
            + path("M-2 8H2", C, 1.8)
        )
        pen = pos(0, 0, pen, "rotate(-70)")
        over = shape(
            travel(pen, {0.1: "3 23", 0.30: f"{q} 22", 0.49: f"{w-8} 23"}),
            "opacity",
            {0.06: 0, 0.1: 1, 0.49: 1, 0.55: 0},
        )
    elif kind == "crop":
        over = travel(
            path("M1 5H6V1", C, 1.8),
            {0.11: "0 0", 0.34: "2 -2", 0.5: "2 -2", 0.72: "0 0"},
        )
        over += travel(
            path(f"M{w-1} 21H{w-6}V25", G, 1.8),
            {0.11: "0 0", 0.34: "-2 2", 0.5: "-2 2", 0.72: "0 0"},
        )
        under = box(5, 4, w - 10, 18, "#f2ebda", 0, "none")
    elif kind == "run":
        under = ink(f"M1 24H{w-9}l2 2 6 -6", w + 3, G, 1.8, 0.12, 0.48)
        under += travel(
            dot(0, 24, 2.1, C),
            {0.12: "3 0", 0.48: f"{w-10} 0", 0.74: f"{w-10} 0", 0.91: "3 0"},
        )
    elif kind == "belt":
        under = box(1, 21, w - 2, 5, "#fff8e5", 2.5, I, 1)
        for x in range(5, w - 3, 8):
            under += pos(
                x,
                23.5,
                shape(path("M-1.5 0H1.5", C, 1.5), "rotate", {0.09: 0, 0.62: 540}),
            )
    elif kind == "snap":
        under = ink(f"M2 22Q{q*.5} 25 {q} 22T{w-2} 22", w + 1, C, 1.9, 0.11, 0.38)
    elif kind == "launch":
        rocket = (
            path("M6 2Q12 8 9 17L3 17Q0 8 6 2Z", I, 1.1, W)
            + dot(6, 10, 1.7, C)
            + path("M3 13L.8 19 4 17M9 13L11 19 8 17", C, 1.2, C)
        )
        fire = shape(
            path("M5 18l1 5 1 -5", Y, 1.6, C),
            "opacity",
            {0.14: 0, 0.21: 1, 0.3: 0.4, 0.36: 1, 0.59: 0.9, 0.71: 0},
        )
        under = travel(
            rocket + fire,
            {0.1: "0 1", 0.22: "0 3", 0.32: "0 -1", 0.59: "0 -1", 0.74: "0 1"},
        )
        under += ink(f"M{pad} 24L{w-pad} 21l-4 -2", w, G, 1.4, 0.26, 0.6)
    elif kind == "compress":
        delta = round(3 + (n - 1) * 1.6, 1)
        for x0, sign in [(2, 1), (w - 2, -1)]:
            plate = path(f"M{x0} 4v18M{x0} 13h{sign*3}", C, 2)
            under += travel(
                plate,
                {
                    0.11: "0 0",
                    0.34: f"{sign*delta} 0",
                    0.57: f"{sign*delta} 0",
                    0.69: "0 0",
                },
            )
    elif kind == "magnet":
        for x0, sign, color in [(1, 1, C), (w - 1, -1, G)]:
            pole = path(f"M{x0} 8h{sign*2}v10h{-sign*2}", color, 2)
            under += travel(
                pole, {0.17: "0 0", 0.33: "0 0", 0.435: f"{sign*4} 0", 0.55: "0 0"}
            )
        over = shape(
            path(f"M{q-5} 4l-2 -2M{q} 3v-2M{q+5} 4l2 -2M{q} 23v2", Y, 1.8),
            "opacity",
            {0.4: 0, 0.44: 1, 0.50: 1, 0.57: 0},
        )
    elif kind == "align":
        under = path(f"M2 23H{w-2}", G, 1.25, extra='stroke-dasharray="3 2"')
        under += travel(
            path("M0 2V24", C, 1) + dot(0, 23, 2, C),
            {0.25: "2 0", 0.62: f"{w-2} 0", 0.81: f"{w-2} 0", 0.93: "2 0"},
        )
    elif kind == "voice":
        for j in range(2 * n + 1):
            t = 0.1 + 0.32 * j / (2 * n)
            under += pos(
                pad + 8 * j,
                23,
                shape(
                    path("M0 -1v2", G if j % 2 else C, 1.8),
                    "scale",
                    {
                        t: 1,
                        t + 0.06: "1 2.7",
                        t + 0.13: 1,
                        t + 0.19: "1 1.9",
                        t + 0.25: 1,
                    },
                ),
            )
    elif kind == "unlock":
        u = path("M3 13V9a4 4 0 0 1 8 0v4", I, 1.6)
        over = travel(u, {0.18: "0 0", 0.30: "0 -3", 0.61: "0 -3", 0.75: "0 0"})
        over += box(
            1, 12, 12, 10, C, 2, I, 1, anim("fill", {0.2: C, 0.32: G, 0.68: G, 0.75: C})
        ) + path("M7 16v2", W, 2)
    elif kind == "balance":
        under = path(f"M{q} 22l-3 4h6Z", I, 0.8, G)
        under += pos(
            q,
            22,
            shape(
                path(f"M{-q+4} 0H{q-4}", C, 1.6),
                "rotate",
                {0.1: 0, 0.24: 165 / q, 0.41: -138 / q, 0.55: 64 / q, 0.66: 0},
            ),
        )
    elif kind == "timer":
        under = path("M2 5H15M2 22H15", I, 1.4)
        for j in range(3):
            t = .1+j*.15
            under += shape(box(4,8+j*4,9,2.7,G if j!=1 else C,1,"none",0),
                           "opacity",{0:1,t:1,t+.08:.12,.75:.12,.9:1})
    elif kind == "grow":
        under = ink(
            f"M3 25L{q-4} 23l4 1L{w-7} 21L{w-3} 15l-4 1", w + 6, G, 1.7, 0.16, 0.59
        )
        leaf = path("M0 0Q-1 -6 6 -7Q7 -1 0 0Z", G, 1, M)
        over = pos(
            w - 9,
            12,
            shape(leaf, "scale", {0.43: 0.14, 0.6: 1.04, 0.68: 0.93, 0.85: 0.14}),
        )
    elif kind == "ripple":
        for k in range(2):
            t = 0.13 + 0.13 * k
            wave = path("M-12 0Q-12 -2 0 -2T12 0Q12 2 0 2T-12 0Z", G, 1)
            under += pos(
                q,
                23,
                shape(
                    shape(wave, "scale", {t: ".2 .35", t + 0.38: f"{(w-5)/24} 1"}),
                    "opacity",
                    {t: 0, t + 0.045: 1, t + 0.38: 0},
                ),
            )
    elif kind == "link":
        under = dot(4, 23, 2.4, C) + dot(w - 4, 23, 2.4, G)
        under += ink(f"M4 23H{w-4}", w - 8, G, 1.45, 0.23, 0.52)
        under += travel(
            dot(0, 23, 2, C),
            {0.23: "4 0", 0.52: f"{w-4} 0", 0.69: f"{w-4} 0", 0.85: "4 0"},
        )
    elif kind == "film":
        for y in (2, 24):
            under += path(f"M3 {y}H{w-3}", I, 3.5)
            under += path(
                f"M4 {y}H{w-4}",
                W,
                1.5,
                a=anim("stroke-dashoffset", {0.14: 0, 0.61: -30}),
                extra='stroke-dasharray="1 4"',
            )
    elif kind == "speed":
        for j in range(3):
            under += ink(
                f"M1 {8+j*5}h{8 if j!=1 else 5}",
                10,
                C,
                1.4,
                0.14 + j * 0.045,
                0.37 + j * 0.045,
            )
    else:
        raise ValueError(kind)
    if depth and kind in DEPTH:
        under, letters, over = project(
            kind, w, n, get_palette(theme_id), letters, anim, travel
        )
    body = (under + letters + over).replace(
        'dur="8s"', f'dur="{4.6+index%4*.41:.2f}s" begin="{-0.83*index:.2f}s"'
    )
    p = get_palette(theme_id)
    colors = {
        I: p.ink,
        C: p.primary,
        G: p.secondary,
        M: p.positive_cell,
        Y: p.warn_accent,
        W: p.canvas,
        R: blend(p.ink, p.primary, 0.68),
        E: blend(p.ink, p.secondary, 0.68),
        "#f8d2b6": p.highlight_tint,
        "#fff8e5": p.surface,
        "#e3efe5": p.positive_cell,
        "#92b29b": blend(p.canvas, p.secondary, 0.57),
        "#577c65": p.secondary,
        "#f9e7c6": p.highlight_tint,
        "#f2ebda": p.surface,
    }
    body = re.sub(r"#[a-fA-F0-9]{6}", lambda m: colors.get(m[0], m[0]), body)
    return (
        f'<span data-ignore-width="" style="display:inline-block;vertical-align:-8px;line-height:1;">'
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="27" viewBox="0 0 {w} 27" style="display:block;letter-spacing:0;" stroke-linecap="round" stroke-linejoin="round">{body}</svg></span>'
    )


# Entries are kept in display order. The first trigger is the gallery sample.
# No substring fallback on single characters. Context can veto a match.
EFFECTS = {
    **MARKS,
    "belt": ("传送带", "自动干活 自动执行 批量生产 流水线 自动生成"),
    "code": ("光标步进", "一行代码 写代码 代码片段 编写脚本"),
    "snap": ("弹性划线", "红线 硬指标 禁止事项"),
    "pack": ("封箱", "打包 封装 打个包"),
    "lens": ("放大镜", "一翻记录 放大镜 搜索关键词 局部放大 查找文件"),
    "rock": ("往复摆动", "来来回回 反反复复 左右摇摆 来回纠正"),
    "press": ("落地回弹", "啪一下 砸下来 重重落下 拍桌子"),
    "pencil": ("铅笔批注", "记下来了 记下来 做笔记 手写批注 划重点"),
    "run": ("流程接力", "整个流程跑通 跑通流程 跑通了 走完流程"),
    "pit": ("踩空", "踩过坑 踩坑 掉坑 坑里"),
    "select": ("逐字着色", "空白任务 全选 选中文本 拖选"),
    "crop": ("裁切框", "裁成 裁剪图片 裁切 截取画面"),
    "launch": ("火箭点火", "一键启动 发射 升空 起飞 启动程序"),
    "compress": ("夹板压缩", "压缩文件 精简 压缩 缩小体积"),
    "magnet": ("磁吸归位", "自动吸附 吸附 磁吸 聚拢"),
    "align": ("基线校正", "自动对齐 对齐 排整齐 校准"),
    "voice": ("声波振动", "语音输入 声波 配音 口播稿 音频 录音"),
    "unlock": ("锁扣弹开", "解锁 解密 打开锁"),
    "balance": ("天平回正", "权衡 取舍 找到平衡 平衡点"),
    "timer": ("倒计时格", "倒计时 计时器 定时执行 定时任务 限时"),
    "grow": ("破土发芽", "生根发芽 自生长 增长率 发芽 茁壮成长"),
    "ripple": ("涟漪扩散", "水波 扩散 涟漪 波纹 荡开"),
    "link": ("接点传输", "串起来 连接器 数据传输 接通 连接起来"),
    "film": ("胶片走帧", "逐帧 视频剪辑 剪视频 动画视频 分镜 成片"),
    "speed": ("加速前倾", "加速 提速 高速运转 飞快 快进"),
}


def matches(text):
    """Prefer longer literal matches, then earlier ones. A phrase is never rewritten."""
    options = []
    for kind, (_, examples) in EFFECTS.items():
        for phrase in examples.split():
            for hit in re.finditer(phrase, text):
                start = hit.start()
                if re.search(
                    r"(?:没有|无需|不再|禁止|不要|无法|未能|并非|不能|没|不)$",
                    text[:start],
                ):
                    continue
                options.append((start, phrase, kind))
    return sorted(options, key=lambda v: (-len(v[1]), v[0]))
