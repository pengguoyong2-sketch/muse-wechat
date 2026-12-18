"""Projected solids for a small subset of kinetic words. SPDX-License-Identifier: AGPL-3.0-or-later."""

from math import cos, sin, radians

if __package__:
    from .motion_kit import blend
else:
    from motion_kit import blend

DEPTH = frozenset(("pack", "press", "compress", "magnet", "unlock", "belt"))


def face(points, fill, edge="none", width=0.75, animation=""):
    return f'<path d="{points}" fill="{fill}" stroke="{edge}" stroke-width="{width}">{animation}</path>'


def prism(x, y, w, h, dx, dy, color, edge):
    """Oblique projection, front face remains parallel to the page."""
    top = blend(color, "#FFFFFF", 0.55)
    side = blend(color, edge, 0.33)
    return (
        face(f"M{x} {y}l{dx} {dy}h{w}l{-dx} {-dy}Z", top, edge)
        + face(f"M{x+w} {y}l{dx} {dy}v{h}l{-dx} {-dy}Z", side, edge)
        + face(f"M{x} {y}h{w}v{h}h{-w}Z", color, edge)
    )


def project(kind, w, n, p, letters, anim, travel):
    ink = p.ink
    main = p.primary
    alt = p.secondary
    light = blend(p.canvas, main, 0.16)
    shade = blend(p.canvas, ink, 0.16)
    grey = blend(p.canvas, ink, 0.48)
    q = w // 2
    under = over = ""
    if kind == "press":
        letters = letters.replace('font-size="15.5"', 'font-size="12.8"')
        letters = travel(letters, {0: "-.5 .5"})
        # Each key and its letter share the same displacement and rebound.
        under = face(f"M2 24l3 -3H{w-1}l-3 5H2Z", shade)
        for j in range(n):
            x = q - n * 8 + j * 16 - 0.2
            t = 0.25 + abs(j - (n - 1) / 2) * 0.024
            cap = prism(
                x, 6, 15.2, 15, 2.2, -2.1, light if j % 2 == 0 else p.surface, ink
            )
            cap += face(f"M{x} 21h15.2l2.2 -2.1v2.5l-2.2 2.1H{x}Z", main, ink)
            under += travel(
                cap,
                {
                    0.1: "0 0",
                    0.185: "0 -2.2",
                    t: "0 2",
                    t + 0.045: "0 -1.6",
                    t + 0.09: "0 .7",
                    t + 0.15: "0 0",
                },
            )
    elif kind == "pack":
        # Lid rotates around the far long edge. Project its moving near edge.
        letters = letters.replace('font-size="15.5"', 'font-size="13.3"')
        l = 5
        width = w - 12
        kraft = blend(p.canvas, main, 0.44)

        def lid(deg):
            a = radians(deg)
            dx = round(-4 * cos(a), 2)
            dy = round(2.8 * cos(a) - 4 * sin(a), 2)
            return f"M{l+4} 5h{width}l{dx} {dy}h{-width}Z"

        under = face(f"M2 24h{width+4}l5 -2v3l-5 1H2Z", shade)
        under += prism(l, 7.8, width, 16, 4, -2.8, kraft, ink)
        under += face(f"M{l} 7.8l4 -2.8h{width}l-4 2.8Z", blend(main, ink, 0.65), ink)
        under += face(
            lid(0),
            blend(kraft, p.canvas, 0.4),
            ink,
            0.8,
            anim(
                "d",
                {
                    0.16: lid(115),
                    0.23: lid(84),
                    0.31: lid(55),
                    0.39: lid(22),
                    0.45: lid(0),
                    0.49: lid(7),
                    0.53: lid(0),
                    0.81: lid(0),
                    0.93: lid(115),
                },
            ),
        )
        under += face(
            f"M{q-4} 7.9l4 -3h7l-4 3v5l-2 -1 -2 1 -3 -1Z",
            main,
            "none",
            0,
            anim("opacity", {0.49: 0, 0.55: 1, 0.79: 1, 0.84: 0}),
        )
        under += face(f"M{l+1} 8.4h{width-2}v14h{-width+2}Z", p.surface)
        letters = travel(
            letters, {0.08: "-1 2", 0.23: "-1 1.5", 0.46: "-1 2.5", 0.51: "-1 2"}
        )
    elif kind == "compress":
        for x, sign in ((1, 1), (w - 7, -1)):
            jaw = prism(x, 5, 4, 18, 1.8, -2, main, ink)
            for yy in (8, 15):
                jaw += face(f"M{x+.6} {yy}l2.7 -2v3l-2.7 2Z", ink)
            shift = round(2.8 + (n - 1) * 1.65, 2)
            shaft = path_line(f"M{x+2} 14h{sign*shift}", grey, 3.5)
            under += shaft + travel(
                jaw,
                {
                    0.11: "0 0",
                    0.34: f"{sign*shift} 0",
                    0.57: f"{sign*shift} 0",
                    0.69: "0 0",
                },
            )
    elif kind == "magnet":
        for x, sign, col in ((1, 1, main), (w - 8, -1, alt)):
            block = prism(x, 7, 5, 14, 1.7, -2, col, ink)
            block += path_line(
                f"M{x+1} 14h3" + (f"M{x+2.5} 12v4" if sign == 1 else ""), "#fff", 1.1
            )
            under += travel(
                block, {0.17: "0 0", 0.33: "0 0", 0.435: f"{sign*4} 0", 0.55: "0 0"}
            )
        over = face(
            f"M{q-4} 4l-2 -2M{q} 3v-2M{q+4} 4l2 -2M{q} 23v2",
            "none",
            main,
            1.8,
            anim("opacity", {0.4: 0, 0.44: 1, 0.50: 1, 0.57: 0}),
        )
    elif kind == "unlock":
        # Foreshortening of the curved shackle as it swings around its left post.
        def arch(angle, up):
            a = radians(angle)
            dx = round(7 * cos(a) - 1.3 * sin(a), 2)
            y = round(13.5 - up, 2)
            z = round(y - 1.5 * sin(a), 2)
            return f"M7.5 14V{y-4}C8 {y-10} {8+dx} {z-10} {8+dx} {z-4}V{z}"

        frames = {
            0.15: arch(0, 0),
            0.24: arch(0, 3),
            0.31: arch(32, 3),
            0.39: arch(64, 3),
            0.46: arch(128, 3),
            0.64: arch(128, 3),
            0.72: arch(45, 3),
            0.79: arch(0, 3),
            0.84: arch(0, 0),
        }
        for col, size in [(ink, 3.6), (grey, 2.2), (p.canvas, 0.7)]:
            under += path_line(frames[0.15], col, size, anim("d", frames))
        under += prism(2, 13, 12, 10, 2, -2, main, ink)
        under += face(
            "M2 13H14V23H2Z",
            main,
            "none",
            0,
            anim("fill", {0.22: main, 0.33: alt, 0.76: alt, 0.84: main}),
        )
        over += path_line("M8 17v2.8", ink, 1.6) + path_line("M8 16.6v.1", ink, 3.3)
    elif kind == "belt":
        letters = travel(letters, {0: "0 -1.5"})
        under = prism(1, 22, w - 5, 4, 3, -2, alt, ink)
        under += path_line(
            f"M3 20.9H{w-3}",
            ink,
            1,
            anim("stroke-dashoffset", {0.1: 0, 0.65: -24}),
            'stroke-dasharray="2 4"',
        )
        for x in range(5, w - 4, 7):
            under += f'<circle cx="{x}" cy="24" r="1.25" fill="{p.canvas}"/>'
            under += (
                f'<g transform="translate({x} 24)"><g>'
                + anim("rotate", {0.09: 0, 0.68: 540})
                + path_line("M-1 0h2", ink, 0.8)
                + "</g></g>"
            )
    return under, letters, over


def path_line(d, c, l, animation="", extra=""):
    return f'<path d="{d}" stroke="{c}" stroke-width="{l}" fill="none" {extra}>{animation}</path>'
