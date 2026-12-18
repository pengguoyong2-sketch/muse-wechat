#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Muse WeChat Skill — Shared Parametric SVG Motion & Interactive Component Kit
Copyright (C) 2026 Apang (pengguoyong2-sketch)
SPDX-License-Identifier: AGPL-3.0-or-later

Palette helpers, editorial signs and flow-based figures.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
import json
from html import escape
import re
from pathlib import Path
from typing import Dict


@dataclass(frozen=True)
class ThemePalette:
    theme_id: str
    primary: str          # Main brand accent (#C86443 terracotta / #2563EB cobalt)
    secondary: str        # Secondary positive accent (#4E735A sage / #0DA77D emerald)
    highlight_tint: str   # Selection / highlight fill (#F5E1D8 / #DBEAFE)
    positive_cell: str    # Table highlight cell (#EDF4EF / #ECFDF5)
    warn_accent: str      # Warning / contrast accent (#D97706 / #F59E0B)
    danger_accent: str    # Outtake / strike accent (#DC2626 / #EF4444)
    ink: str              # Deep primary text (#181715 / #111827)
    body: str             # Comfortable reading gray (#3B3834 / #374151)
    muted: str            # Caption / unit gray (#8C857B / #6B7280)
    surface: str          # Card surface (#F7F5F0 / #F8FAFC)
    chrome: str           # Window / header bar (#EFECE6 / #F3F4F6)
    border: str           # Hairline border (#E6DFD5 / #E5E7EB)
    border_mid: str       # Medium stroke (#D5CCC0 / #D1D5DB)
    canvas: str = "#FFFFFF"
    font_text: str = "PingFang SC,Microsoft YaHei,sans-serif"
    font_cond: str = "DIN Alternate,SF Pro Display,PingFang SC,sans-serif"
    font_mono: str = "Menlo,Consolas,monospace"


PALETTES: Dict[str, ThemePalette] = {
    "warm-cotta-craft": ThemePalette(
        theme_id="warm-cotta-craft",
        primary="#C86443",
        secondary="#4E735A",
        highlight_tint="#F6E3DA",
        positive_cell="#EEF5F0",
        warn_accent="#C97A2B",
        danger_accent="#C85243",
        ink="#181715",
        body="#3B3834",
        muted="#8C857B",
        surface="#F7F5F0",
        chrome="#F2EEE7",
        border="#E6DFD5",
        border_mid="#D5CCC0",
        font_text="Songti SC,Noto Serif SC,PingFang SC,serif",
    ),
}


def blend(a, b, ratio):
    """Linear sRGB interpolation, inputs #RRGGBB."""
    return '#' + ''.join(f'{round(int(a[i:i+2],16)*(1-ratio)+int(b[i:i+2],16)*ratio):02X}' for i in (1,3,5))


def register_palettes(registry):
    for entry in registry["themes"]:
        key=entry["id"]
        base=PALETTES.get(key, PALETTES["warm-cotta-craft"])
        main,alt=entry["primary_color"],entry["secondary_color"]
        paper=entry.get("canvas_color","#FFFFFF")
        surface=entry.get("card_surface",paper)
        ink=entry.get("ink",base.ink if key in PALETTES else ("#181715" if int(paper[1:3],16)>127 else "#F7F7F7"))
        if not all(re.fullmatch(r'#[0-9a-fA-F]{6}',v) for v in (main,alt,paper,surface,ink)):
            raise ValueError(f"Invalid palette for {key}")
        colors=dict(primary=main,secondary=alt,canvas=paper,surface=surface,ink=ink)
        if key not in PALETTES:
            colors.update(highlight_tint=blend(paper,main,.16),positive_cell=blend(paper,alt,.13),
                body=blend(ink,paper,.17),muted=blend(ink,paper,.44),border=blend(surface,ink,.12),
                border_mid=blend(surface,ink,.22),chrome=blend(surface,ink,.06),
                font_text=ThemePalette.font_text)
        PALETTES[key]=replace(base,theme_id=key,**colors)


_registry_path=Path(__file__).resolve().parents[1]/'themes'/'registry.json'
if _registry_path.is_file():
    register_palettes(json.loads(_registry_path.read_text(encoding="utf-8")))


def get_palette(theme_id: str) -> ThemePalette:
    if theme_id == "titanium-micro-cinema":
        theme_id = "blueprint-lab"
    if theme_id not in PALETTES:
        raise KeyError(f"Unknown theme_id: {theme_id}. Available: {list(PALETTES)}")
    return PALETTES[theme_id]


# Independent inline marks. Keep letters fixed and motion in a separate 24-unit cell.
MARKS = {
    "splice": ("滑轨拼接", "拼接 合并片段 拼合"),
    "orbit": ("分段计时", "时间预算 倒数 计时"),
    "branch": ("节点生长", "分支 扩建 衍生"),
    "fold": ("折页收纳", "收拢 归档 折叠"),
    "prism": ("棱镜分流", "分流 分轨 分解"),
    "locate": ("坐标定位", "定位 锚点 找准"),
    "relay": ("路由接力", "转交 中转 交接"),
}


def signal(word, kind, palette, index=0):
    """Animated marginal signs for 2–7 Chinese characters."""
    if not re.fullmatch(r"[一-鿿]{2,7}", word) or kind not in MARKS:
        raise ValueError("请检查动作名称与词长")
    c, d, ink = palette.primary, palette.secondary, palette.ink
    duration = ("3.25s", "4s", "3.5s", "2.75s", "3s", "2.5s", "3.75s")[list(MARKS).index(kind)]
    timing = f'dur="{duration}" repeatCount="indefinite" begin="-{index % 7 * .53:.2f}s"'

    def move(body, values, mode="translate"):
        return f'<g><animateTransform attributeName="transform" type="{mode}" values="{values}" {timing}/>{body}</g>'

    def line(path, color=c, fill="none"):
        return f'<path d="{path}" stroke="{color}" fill="{fill}"/>'

    def bead(x, y, r=2, color=d):
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'

    def pulse(body, delay):
        vals = ["0.2"] * 10
        for j in range(delay, min(9,delay+3)):
            vals[j] = "1"
        return f'<g><animate attributeName="opacity" values="{";".join(vals)}" {timing}/>{body}</g>'

    if kind == "splice":
        mark = line("M2 20H22M12 4V6", ink)
        mark += move(line("M3 9H7L10 13 7 17H3Z", c, c), "0 0;0 0;2 0;2 0;0 0")
        mark += move(line("M13 9H21V17H13L16 13Z", d, d), "0 0;-1 0;-2 0;-2 0;0 0")
    elif kind == "orbit":
        mark = bead(12,13,2.3,c)
        for j in range(8):
            mark += f'<g transform="rotate({45*j} 12 13)">'+pulse(line("M12 4V7",d if j%2 else c),j+1)+'</g>'
    elif kind == "branch":
        mark = line("M12 22V14M4 7L12 15 20 7M12 15V4", c)
        mark += bead(12,15,2,c)+''.join(pulse(bead(x,y,2.6),j) for j,(x,y) in enumerate([(4,7),(12,4),(20,7)],2))
    elif kind == "fold":
        mark = line("M3 15V21H21V15M9 18H15",ink)
        mark += move(line("M5 5L12 9 19 5V10L12 14 5 10Z",c,palette.highlight_tint)+line("M12 9V14",d),"0 0;0 -2;0 2;0 2;0 0")
    elif kind == "prism":
        mark = line("M1 13H7M7 19L11 6 16 19Z",c,palette.highlight_tint)
        for j,y in enumerate((6,13,20)):
            mark += pulse(line(f"M14 13L22 {y}",d if j!=1 else c),2+j*2)
    elif kind == "locate":
        mark = line("M3 10V5H8M16 21H21V16M3 16V21H8M16 5H21V10",c)
        mark += move(bead(12,13,3),"-5 4;3 -4;0 0;0 0;0 0;-5 4")
    else:
        mark = line("M2 18H9V7H21M17 3L21 7 17 11",c)
        mark += move(bead(2,18,2.3),"0 0;7 0;7 -11;18 -11;7 -11;7 0;0 0")
    w = 16*len(word)+27
    return (f'<span data-ignore-width="" style="display:inline-block;vertical-align:-7px;line-height:0">'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="26" viewBox="0 0 {w} 26" style="display:block;letter-spacing:0">'
            f'<g stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{mark}</g>'
            f'<text x="26" y="18.4" fill="{ink}" font-family="{palette.font_text}" font-size="15.5" font-weight="700">{escape(word)}</text></svg></span>')


def field_table(badge, key, columns, rows, p):
    """One document-flow row per record, no overlay, no tracking ruler."""
    def cell(value, active=False):
        color = p.secondary if active else p.ink
        return (f'<span style="display:inline-block;vertical-align:top;width:116px;padding:9px;color:{color};'
                f'white-space:normal;overflow-wrap:anywhere"><span leaf="">{escape(value)}</span></span>')
    def row(values, bg):
        return f'<section style="white-space:nowrap;background-color:{bg}">{values}</section>'
    labels = row(cell(key)+''.join(cell(k) for k in columns),p.highlight_tint)
    data = ''.join(row(cell(label)+''.join(cell(v,active) for v,active in items),
                       p.surface if i%2 else p.canvas) for i,(label,items) in enumerate(rows))
    return (f'<section style="margin:20px 0;font-size:14px;line-height:1.6"><p><span leaf="">{escape(badge)}</span></p>'
            f'<section style="overflow-x:auto"><section style="min-width:{134*(1+len(columns))}px">{labels}{data}</section></section></section>')


def figure_card(address, img_url, p, caption=""):
    return (f'<section style="padding:10px;border:1px solid {p.border};margin:20px 0">'
            f'<section style="border-left:5px solid {p.primary};padding-left:10px;font-size:12px;color:{p.body}"><span leaf="">{escape(address)}</span></section>'
            f'<p style="margin:10px 0"><span leaf=""><img src="{escape(img_url,quote=True)}" style="max-width:100%;height:auto" alt="{escape(caption,quote=True)}"/></span></p>'
            f'<p style="margin:0;font-size:13px;color:{p.muted}"><span leaf="">{escape(caption)}</span></p></section>')


def detail_notes(badge, title, lines, p):
    """Visible notes with native scrolling when space runs out."""
    items = "".join(f'<p style="margin:0 0 9px"><span leaf="">{escape(item)}</span></p>' for item in lines)
    return (f'<section style="padding:14px;background-color:{p.surface};margin:18px 0">'
            f'<section style="font-size:12px;color:{p.primary}"><span leaf="">{escape(badge)}</span></section>'
            f'<p style="font-size:17px;font-weight:700;color:{p.ink}"><span leaf="">{escape(title)}</span></p>'
            f'<section style="max-height:440px;overflow-y:auto;line-height:1.8;color:{p.body}">{items}</section></section>')
