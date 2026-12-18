#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Muse WeChat Skill — DOM Compiler & WeChat ProseMirror Structural Auditor
Copyright (C) 2026 Apang (pengguoyong2-sketch)
SPDX-License-Identifier: AGPL-3.0-or-later

Provides two core capabilities built on Python's standard HTMLParser DOM builder:
1. compile_fragment(): Auto-sanitizes HTML into paste-ready WeChat Official Account
   fragments (converts <div> to <section>, strips class/id, normalizes CSS background
   shorthand to background-color, normalizes CJK half-width punctuation outside
   code/SVG nodes, unwraps/hoists illegal or styled <span leaf> per WeChat Spec
   #2.2, ensures xmlns="http://www.w3.org/2000/svg" & width on <svg>, upgrades SMIL
   click triggers to `touchstart; click` per #1.7, and auto-wraps bare text/<img>
   leaf nodes in clean <span leaf="">).
2. audit_fragment(): Deterministic compliance audit checking WeChat #2.2 span[leaf]
   and #2.3 [nodeleaf] rules, inline CSS redlines, #1.7 SMIL begin compatibility,
   T/CASME 1609-2024 20-item SMIL attributeName whitelist, width/height loop ban,
   SVG xmlns & XML validity, and brand-neutrality.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from typing import Dict, List, Optional, Tuple

if __package__:
    from . import prose
else:
    import prose

SVG_NS = "http://www.w3.org/2000/svg"

# HTMLParser normalizes names but SMIL and XML require their original case.
_SVG_CASE = {name.lower(): name for name in (
    "animateTransform", "animateMotion", "viewBox", "preserveAspectRatio",
    "attributeName", "attributeType", "repeatCount", "repeatDur", "keyTimes",
    "keyPoints", "keySplines", "calcMode", "pathLength", "textLength",
    "lengthAdjust", "gradientUnits", "gradientTransform", "linearGradient",
    "radialGradient", "clipPath", "patternUnits", "patternTransform",
    "markerWidth", "markerHeight", "refX", "refY", "startOffset", "textPath"
)}

VOID_ELEMENTS = frozenset({
    "area", "base", "br", "col", "embed", "hr", "img",
    "input", "link", "meta", "param", "source", "track", "wbr",
})

# Official WeChat Spec #2.2 span[leaf] whitelist (matches verify-article-structure-spec/cli/engine/rules/span-leaf.ts)
SPAN_LEAF_ALLOWED_TAGS = frozenset({"a", "img", "br"})
SPAN_LEAF_ALLOWED_PREFIX = "mp-common-"

# WeChat 20-item SMIL whitelist (T/CASME 1609-2024)
WECHAT_ALLOWED_ANIMATE_ATTRS = frozenset({
    "x", "y", "width", "height", "opacity", "d", "points",
    "cx", "cy", "r", "stroke-width", "stroke-dasharray", "stroke-dashoffset", "fill",
})
WECHAT_ALLOWED_TRANSFORM_TYPES = frozenset({"translate", "scale", "rotate", "skewX", "skewY"})

BANNED_TAGS = frozenset({"script", "style", "link", "iframe", "object", "form", "div"})
BANNED_ATTRS = frozenset({"class", "id", "onclick", "onload", "onerror"})
BANNED_STARBURSTS = ("✳", "✴", "✻", "✺")

BLOCK_BOX_STYLE_RE = re.compile(
    r"\b(?:display\s*:\s*(?:block|flex|inline-flex|table)|overflow(?:-[xy])?\s*:|(?:max-|min-)?height\s*:)",
    re.I,
)

FORBIDDEN_CSS_PATTERNS: List[Tuple[re.Pattern[str], str]] = [
    (re.compile(r"\bposition\s*:\s*(?:fixed|absolute|sticky)\b", re.I), "禁止使用 position:fixed/absolute/sticky"),
    (re.compile(r"\bdisplay\s*:\s*grid\b", re.I), "微信公众号不支持 display:grid，请改用 display:flex"),
    (re.compile(r"\bfloat\s*:\s*(?:left|right)\b", re.I), "禁止使用 float 浮动布局"),
    (re.compile(r"\bwhite-space\s*:\s*pre\b(?![-\w])", re.I), "禁止使用 white-space:pre（会导致公众号渲染多余缩进与空行）"),
    (re.compile(r"var\s*\(\s*--", re.I), "微信公众号会剥离 CSS 变量 var(--*)，请直接写明色值"),
    (re.compile(r"@(?:media|keyframes|import)", re.I), "内联样式中不支持 @media/@keyframes/@import"),
]

SOLID_BG_SHORTHAND_RE = re.compile(
    r"(^|;)\s*background\s*:\s*(#[0-9a-fA-F]{3,8}|rgba?\([^)]+\)|transparent|white|black|inherit)\s*(?=;|$)",
    re.I,
)
BARE_BG_SHORTHAND_RE = re.compile(r"(?:^|;)\s*background\s*:", re.I)
GRADIENT_PATTERN = re.compile(r"(?:linear|radial|conic|repeating-linear|repeating-radial)-gradient\s*\(", re.I)
CJK_CHAR_RE = re.compile(r"[\u4e00-\u9fff]")

# Safe CJK punctuation normalization: only converts half-width punctuation adjacent to CJK characters
HALFWIDTH_PUNCT_RULES: List[Tuple[re.Pattern[str], str]] = [
    (re.compile(r"(?<=[\u4e00-\u9fff]),\s*"), "，"),
    (re.compile(r"(?<=[\u4e00-\u9fff])\.(?!\d)"), "。"),
    (re.compile(r"(?<=[\u4e00-\u9fff])!\s*"), "！"),
    (re.compile(r"(?<=[\u4e00-\u9fff])\?\s*"), "？"),
    (re.compile(r"(?<=[\u4e00-\u9fff]):\s*(?!//)"), "："),
    (re.compile(r"(?<=[\u4e00-\u9fff]);\s*"), "；"),
]


@dataclass
class DomNode:
    kind: str  # "root" | "element" | "text" | "comment"
    tag: str = ""
    attrs: List[Tuple[str, Optional[str]]] = field(default_factory=list)
    text: str = ""
    children: List["DomNode"] = field(default_factory=list)
    line: int = 1

    def attr_dict(self) -> Dict[str, Optional[str]]:
        return {k.lower(): v for k, v in self.attrs}

    def is_leaf_span(self) -> bool:
        return self.kind == "element" and self.tag.lower() == "span" and "leaf" in self.attr_dict()


def _illegal_span_leaf_child(node: DomNode) -> Optional[str]:
    """Check WeChat #2.2 span[leaf] child whitelist; returns first illegal child tag or comment."""
    for child in node.children:
        if child.kind == "text":
            continue
        if child.kind != "element":
            return f"#{child.kind}"
        c_tag = child.tag.lower()
        if c_tag == "span" and "textstyle" in child.attr_dict():
            continue
        if c_tag in SPAN_LEAF_ALLOWED_TAGS or c_tag.startswith(SPAN_LEAF_ALLOWED_PREFIX):
            continue
        return child.tag
    return None


def _illegal_nodeleaf(node: DomNode) -> Optional[str]:
    """Check WeChat #2.3 [nodeleaf] single-child rule."""
    real: List[DomNode] = []
    for child in node.children:
        if child.kind == "text":
            if child.text.strip():
                real.append(child)
        elif child.kind == "element":
            c_tag = child.tag.lower()
            if c_tag == "br":
                continue
            real.append(child)
        else:
            real.append(child)
    if len(real) != 1 or real[0].kind != "element":
        return "子节点数量或类型不合规"
    c_tag = real[0].tag.lower()
    if c_tag == "img" or c_tag.startswith(SPAN_LEAF_ALLOWED_PREFIX):
        return None
    return real[0].tag


def _normalize_inline_style(style_val: str) -> str:
    """Expand solid-color `background:` shorthand to `background-color:` so WeChat paste keeps fills."""
    return SOLID_BG_SHORTHAND_RE.sub(r"\1background-color:\2", style_val)


def _single_fill_click(attrs):
    # A one-shot checklist must not fire when a reader begins scrolling.
    a = {k.lower(): v for k, v in attrs}
    return (a.get("attributename") == "fill" and a.get("restart") == "never"
            and a.get("begin") == "click")


def _upgrade_smil_begin(begin_val: str) -> str:
    """Ensure interactive SMIL triggers include both touchstart and click (#1.7)."""
    low = begin_val.lower()
    has_click = bool(re.search(r"\bclick\b", low))
    has_touch = bool(re.search(r"\btouchstart\b", low))
    if has_click and not has_touch:
        parts = [p.strip() for p in begin_val.split(";") if p.strip()]
        out: List[str] = []
        for p in parts:
            if re.search(r"\bclick\b", p, re.I):
                out.append(re.sub(r"\bclick\b", "touchstart", p, flags=re.I))
            out.append(p)
        return "; ".join(out)
    if has_touch and not has_click:
        parts = [p.strip() for p in begin_val.split(";") if p.strip()]
        out = []
        for p in parts:
            out.append(p)
            if re.search(r"\btouchstart\b", p, re.I):
                out.append(re.sub(r"\btouchstart\b", "click", p, flags=re.I))
        return "; ".join(out)
    return begin_val


class _FragmentTreeBuilder(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.root = DomNode(kind="root")
        self._stack: List[DomNode] = [self.root]

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        line, _ = self.getpos()
        node = DomNode(kind="element", tag=tag, attrs=list(attrs), line=line)
        self._stack[-1].children.append(node)
        if tag.lower() not in VOID_ELEMENTS:
            self._stack.append(node)

    def handle_startendtag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        line, _ = self.getpos()
        node = DomNode(kind="element", tag=tag, attrs=list(attrs), line=line)
        self._stack[-1].children.append(node)

    def handle_endtag(self, tag: str) -> None:
        t_low = tag.lower()
        for idx in range(len(self._stack) - 1, 0, -1):
            if self._stack[idx].tag.lower() == t_low:
                del self._stack[idx:]
                break

    def handle_data(self, data: str) -> None:
        line, _ = self.getpos()
        self._stack[-1].children.append(DomNode(kind="text", text=data, line=line))

    def handle_entityref(self, name: str) -> None:
        line, _ = self.getpos()
        self._stack[-1].children.append(DomNode(kind="text", text=f"&{name};", line=line))

    def handle_charref(self, name: str) -> None:
        line, _ = self.getpos()
        self._stack[-1].children.append(DomNode(kind="text", text=f"&#{name};", line=line))

    def handle_comment(self, data: str) -> None:
        line, _ = self.getpos()
        self._stack[-1].children.append(DomNode(kind="comment", text=data, line=line))


def parse_html_fragment(raw_html: str) -> DomNode:
    parser = _FragmentTreeBuilder()
    parser.feed(raw_html)
    parser.close()
    return parser.root


def normalize_cjk_text(text: str) -> str:
    out = text
    for pattern, replacement in HALFWIDTH_PUNCT_RULES:
        out = pattern.sub(replacement, out)
    out = re.sub(r'"([^"\n]*[\u4e00-\u9fff][^"\n]*)"', r"“\1”", out)
    return out


def _is_monospace_context(node: DomNode) -> bool:
    if node.tag.lower() in {"code", "pre", "svg", "text", "tspan"}:
        return True
    style = (node.attr_dict().get("style") or "").lower()
    return "monospace" in style or "sf mono" in style or "courier" in style


def _contains_svg_or_block(node: DomNode) -> bool:
    """Check whether subtree contains <svg> or block elements ineligible for span[leaf]."""
    for child in node.children:
        if child.kind == "element":
            c_low = child.tag.lower()
            if c_low not in SPAN_LEAF_ALLOWED_TAGS and not c_low.startswith(SPAN_LEAF_ALLOWED_PREFIX):
                if not (c_low == "span" and "textstyle" in child.attr_dict()):
                    return True
            if _contains_svg_or_block(child):
                return True
    return False


def _transform_tree(node: DomNode, inside_leaf: bool = False, inside_svg: bool = False, inside_mono: bool = False) -> None:
    if node.kind != "element" and node.kind != "root":
        return

    if node.kind == "element":
        t_low = node.tag.lower()
        if t_low == "div" and not inside_svg:
            node.tag = "section"
            t_low = "section"

        if inside_svg or t_low == "svg":
            node.tag = _SVG_CASE.get(t_low, node.tag)
            node.attrs = [(_SVG_CASE.get(k.lower(), k), v) for k, v in node.attrs]

        # Strip forbidden attributes, normalize background shorthand, upgrade SMIL begin
        cleaned_attrs: List[Tuple[str, Optional[str]]] = []
        for k, v in node.attrs:
            k_low = k.lower()
            if k_low in BANNED_ATTRS:
                continue
            if k_low == "style" and v and not (inside_svg or t_low == "svg"):
                v = _normalize_inline_style(v)
            if (inside_svg or t_low == "svg") and t_low in {"animate", "animatetransform", "animatemotion"} and k_low == "begin" and v:
                if not _single_fill_click(node.attrs):
                    v = _upgrade_smil_begin(v)
            cleaned_attrs.append((k, v))
        node.attrs = cleaned_attrs

        # Ensure root <svg> always declares xmlns="http://www.w3.org/2000/svg" and explicit width
        if t_low == "svg":
            ad_now = node.attr_dict()
            if "xmlns" not in ad_now:
                node.attrs.insert(0, ("xmlns", SVG_NS))
            if "width" not in ad_now and "viewbox" in ad_now:
                node.attrs.append(("width", "100%"))

        # Keep <span leaf=""> 100% bare & free of block/scroll styles or illegal children (#2.2)
        if node.is_leaf_span():
            style_val = node.attr_dict().get("style") or ""
            has_illegal = _contains_svg_or_block(node)
            has_block_style = bool(style_val and BLOCK_BOX_STYLE_RE.search(style_val))
            if has_illegal or has_block_style or style_val.strip():
                node.attrs = [(k, v) for (k, v) in node.attrs if k.lower() != "leaf"]
                if has_block_style and not inside_leaf:
                    node.tag = "section"
                    t_low = "section"

        inside_leaf = inside_leaf or node.is_leaf_span()
        inside_svg = inside_svg or (t_low == "svg")
        inside_mono = inside_mono or _is_monospace_context(node)

    new_children: List[DomNode] = []
    for child in node.children:
        if child.kind == "comment":
            continue
        if child.kind == "text":
            if not child.text.strip():
                new_children.append(child)
                continue
            if not inside_svg and not inside_mono:
                child.text = normalize_cjk_text(child.text)
            if not inside_leaf and not inside_svg:
                wrapper = DomNode(kind="element", tag="span", attrs=[("leaf", "")], children=[child], line=child.line)
                new_children.append(wrapper)
            else:
                new_children.append(child)
        elif child.kind == "element":
            c_low = child.tag.lower()
            if c_low == "img" and not inside_leaf and not inside_svg:
                _transform_tree(child, inside_leaf=True, inside_svg=False, inside_mono=inside_mono)
                wrapper = DomNode(kind="element", tag="span", attrs=[("leaf", "")], children=[child], line=child.line)
                new_children.append(wrapper)
            elif c_low == "svg":
                # Never wrap <svg> in <span leaf=""> (violates WeChat #2.2 and strips SVG on paste)
                _transform_tree(child, inside_leaf=False, inside_svg=True, inside_mono=inside_mono)
                new_children.append(child)
            else:
                _transform_tree(child, inside_leaf=inside_leaf, inside_svg=inside_svg, inside_mono=inside_mono)
                new_children.append(child)

    node.children = new_children


def serialize_node(node: DomNode) -> str:
    if node.kind == "root":
        return "".join(serialize_node(c) for c in node.children)
    if node.kind == "text":
        return node.text
    if node.kind == "comment":
        return f"<!--{node.text}-->"

    t_low = node.tag.lower()
    attr_parts: List[str] = []
    for k, v in node.attrs:
        if v is None:
            attr_parts.append(f'{k}=""')
        else:
            escaped_v = html.escape(v, quote=True)
            attr_parts.append(f'{k}="{escaped_v}"')
    attr_str = (" " + " ".join(attr_parts)) if attr_parts else ""

    if t_low in VOID_ELEMENTS and not node.children:
        return f"<{node.tag}{attr_str}>"

    inner = "".join(serialize_node(c) for c in node.children)
    return f"<{node.tag}{attr_str}>{inner}</{node.tag}>"


def compile_fragment(raw_html: str, *, theme_id: Optional[str] = None, preserve_text: bool = False) -> str:
    """Compiles raw or semi-structured HTML into strict WeChat-ready ProseMirror HTML."""
    body_match = re.search(r"<body[^>]*>(.*)</body>", raw_html, flags=re.I | re.S)
    working = body_match.group(1).strip() if body_match else raw_html.strip()
    working = re.sub(r"<!DOCTYPE[^>]*>", "", working, flags=re.I).strip()
    tree = parse_html_fragment(working)
    prose.plan(tree, theme_id, parse_html_fragment)
    _transform_tree(tree, inside_mono=preserve_text)
    return serialize_node(tree)


@dataclass
class AuditReport:
    ok: bool
    leaf_count: int
    svg_count: int
    animated_svg_count: int
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, object]:
        return {
            "ok": self.ok,
            "leaf_count": self.leaf_count,
            "svg_count": self.svg_count,
            "animated_svg_count": self.animated_svg_count,
            "errors": self.errors,
            "warnings": self.warnings,
        }


def audit_fragment(raw_html: str) -> AuditReport:
    errors: List[str] = []
    warnings: List[str] = []

    if re.search(r"<!DOCTYPE|<html[\s>]|<head[\s>]|<body[\s>]", raw_html, re.I):
        errors.append("检测到完整 HTML 文档外壳（DOCTYPE/html/head/body），公众号正文仅接受顶层 <section> 片段")

    for sym in BANNED_STARBURSTS:
        if sym in raw_html:
            errors.append(f"检测到禁用星芒符号 '{sym}'（违反品牌中性化设计规范，请改用空心几何菱形 ◇ 或圆点）")

    tree = parse_html_fragment(raw_html)
    leaf_count = 0
    svg_nodes: List[DomNode] = []

    def walk(node: DomNode, in_leaf: bool = False, in_svg: bool = False, in_mono: bool = False) -> None:
        nonlocal leaf_count
        if node.kind == "element":
            t_low = node.tag.lower()
            if t_low in BANNED_TAGS and not in_svg:
                errors.append(f"第 {node.line} 行：使用了微信禁用标签 <{node.tag}>")

            ad = node.attr_dict()
            for k, v in node.attrs:
                k_low = k.lower()
                if k_low in BANNED_ATTRS:
                    errors.append(f"第 {node.line} 行 <{node.tag}>：包含会被公众号剥离的属性 {k}=")
                if k_low == "style" and v:
                    for rx, msg in FORBIDDEN_CSS_PATTERNS:
                        if rx.search(v):
                            errors.append(f"第 {node.line} 行 <{node.tag}>：{msg}")
                    if GRADIENT_PATTERN.search(v):
                        warnings.append(f"第 {node.line} 行 <{node.tag}>：包含 CSS 渐变，可能触发公众号深色模式告警")
                    elif not in_svg and t_low != "svg" and BARE_BG_SHORTHAND_RE.search(v):
                        warnings.append(f"第 {node.line} 行 <{node.tag}>：使用了 background 简写，公众号粘贴会丢底色，请改用 background-color")

            # Official WeChat Spec #1.7 & T/CASME 1609-2024 SMIL whitelist checks
            if in_svg and t_low in {"animate", "animatetransform", "animatemotion", "set"}:
                begin_val = (ad.get("begin") or "").lower()
                if "touchstart" in begin_val and "click" not in begin_val:
                    errors.append(f"第 {node.line} 行 <{node.tag}>：begin 仅含 touchstart 未含 click（违反微信 #1.7 规范）")
                elif "click" in begin_val and "touchstart" not in begin_val and not _single_fill_click(node.attrs):
                    errors.append(f"第 {node.line} 行 <{node.tag}>：begin 仅含 click 未含 touchstart，请写为 begin=\"touchstart; click\" 兼容手机与电脑预览")

                attr_name = (ad.get("attributename") or "").strip()
                rep_count = (ad.get("repeatcount") or "").strip().lower()
                if t_low == "animate":
                    if attr_name not in WECHAT_ALLOWED_ANIMATE_ATTRS:
                        errors.append(
                            f"第 {node.line} 行 <animate attributeName=\"{attr_name}\">：不在微信公众号 20 项 SMIL 白名单内，保存时会被静默剥离"
                        )
                    elif attr_name in {"width", "height"} and rep_count == "indefinite":
                        errors.append(
                            f"第 {node.line} 行 <animate attributeName=\"{attr_name}\" repeatCount=\"indefinite\">："
                            f"微信公众号不支持 width/height 无限循环，请改用 animateTransform scale/translate 或 stroke-dashoffset"
                        )
                elif t_low == "set":
                    if attr_name != "visibility":
                        errors.append(f"第 {node.line} 行 <set attributeName=\"{attr_name}\">：微信仅支持 visibility")
                elif t_low == "animatetransform":
                    tf_type = (ad.get("type") or "").strip()
                    if attr_name != "transform" or tf_type not in WECHAT_ALLOWED_TRANSFORM_TYPES:
                        errors.append(
                            f"第 {node.line} 行 <animateTransform type=\"{tf_type}\">：type 必须属于 {sorted(WECHAT_ALLOWED_TRANSFORM_TYPES)}"
                        )
                    if not (ad.get("dur") or "").strip():
                        errors.append(f"第 {node.line} 行 <animateTransform>：缺少 dur 时长属性")

            # Official WeChat Spec #2.2 span[leaf] check
            if node.is_leaf_span():
                leaf_count += 1
                bad_child = _illegal_span_leaf_child(node)
                if bad_child:
                    errors.append(
                        f"第 {node.line} 行：<span leaf> 内禁止包裹 <{bad_child}>"
                        f"（违反微信 #2.2 span[leaf] 节点规范，会导致结构检测弹窗并剥离 SVG 动效）"
                    )
                leaf_style = ad.get("style") or ""
                if leaf_style and BLOCK_BOX_STYLE_RE.search(leaf_style):
                    errors.append(
                        f"第 {node.line} 行：<span leaf> 禁止携带块级或滚动样式（{leaf_style[:40]}），请将盒模型样式移至外层 <section>"
                    )
                in_leaf = True

            # Official WeChat Spec #2.3 [nodeleaf] check
            if "nodeleaf" in ad:
                bad_nl = _illegal_nodeleaf(node)
                if bad_nl:
                    errors.append(f"第 {node.line} 行：<{node.tag} nodeleaf> 子节点不合规（{bad_nl}，违反微信 #2.3 规范）")

            if t_low == "svg":
                if (ad.get("xmlns") or "").strip() != SVG_NS:
                    errors.append(f"第 {node.line} 行 <svg>：缺少 xmlns=\"{SVG_NS}\" 命名空间声明，跨端粘贴与保存易失效")
                svg_nodes.append(node)
                in_svg = True
            if _is_monospace_context(node):
                in_mono = True

        elif node.kind == "text":
            txt = node.text.strip()
            if txt and not in_leaf and not in_svg:
                preview = txt[:18].replace("\n", " ")
                errors.append(f"第 {node.line} 行：裸露文本未包裹 <span leaf=\"\">（片段：{preview}）")
            if txt and not in_svg and not in_mono and CJK_CHAR_RE.search(txt):
                for rx, _ in HALFWIDTH_PUNCT_RULES:
                    if rx.search(txt):
                        preview = txt[:20].replace("\n", " ")
                        warnings.append(f"第 {node.line} 行：中文语境混入半角标点（片段：{preview}）")
                        break

        for child in node.children:
            walk(child, in_leaf=in_leaf, in_svg=in_svg, in_mono=in_mono)

    walk(tree)

    if leaf_count == 0 and len(svg_nodes) == 0:
        errors.append("全文未检测到任何 <span leaf=\"\"> 或 <svg> 节点，粘贴至公众号将丢失排版样式")

    animated_svg_count = 0
    for s_node in svg_nodes:
        svg_markup = serialize_node(s_node)
        xml_ready = html.unescape(svg_markup)
        try:
            ET.fromstring(xml_ready)
        except ET.ParseError as exc:
            errors.append(f"第 {s_node.line} 行 <svg> XML 结构非法：{exc}")
        if "<animate" in svg_markup:
            animated_svg_count += 1
        if "url(#" in svg_markup:
            errors.append(f"第 {s_node.line} 行 <svg> 使用了 url(#id) 引用（公众号剥离 id 后会导致图形失效）")

    return AuditReport(
        ok=(len(errors) == 0),
        leaf_count=leaf_count,
        svg_count=len(svg_nodes),
        animated_svg_count=animated_svg_count,
        errors=errors,
        warnings=warnings,
    )


def main() -> int:
    ap = argparse.ArgumentParser(description="Muse WeChat DOM Compiler & Compliance Auditor")
    ap.add_argument("input", help="Input HTML file path, or '-' for stdin")
    ap.add_argument("-c", "--compile", metavar="OUT_HTML", help="Auto-compile & sanitize into OUT_HTML")
    ap.add_argument("--preserve-text", action="store_true", help="Keep original punctuation")
    ap.add_argument("--theme", help="Select motion by content using a registered theme id")
    ap.add_argument("--json", action="store_true", help="Output audit report as JSON")
    ap.add_argument("--strict-warnings", action="store_true", help="Treat warnings as non-zero exit")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8")

    if Path(args.input).suffix.lower() in {".md", ".markdown", ".txt"} or not re.search(r"<[a-zA-Z][^>]*>", raw):
        ap.error("此入口需要 HTML。Markdown 或文本请使用 python3 engine/studio.py 原稿.md -o 预览.html")
    punctuation_changed = False
    if args.compile:
        try:
            compiled = compile_fragment(raw, theme_id=args.theme, preserve_text=args.preserve_text)
        except (ValueError, KeyError) as exc:
            ap.error(str(exc))
        if not args.preserve_text:
            punctuation_changed = compiled != compile_fragment(raw, theme_id=args.theme, preserve_text=True)
        Path(args.compile).write_text(compiled + "\n", encoding="utf-8")
        raw = compiled

    report = audit_fragment(raw)
    if punctuation_changed:
        report.warnings.append("已自动规范中文标点，请核对原稿。使用 --preserve-text 可保留原文")
    if args.theme:
        for p in prose.paragraphs(parse_html_fragment(raw)):
            if len(list(prose.accents(p))) > 1:
                report.errors.append(f"第 {p.line} 行存在多处行内强调，请改为每段最多一处")
        report.ok = not report.errors
    if args.json:
        print(json.dumps(report.to_dict(), ensure_ascii=False, indent=2))
    else:
        status = "✅ PASS（结构检查通过，粘贴后请点公众号右下角【预览】查看真机动效）" if report.ok else "❌ FAIL（存在平台不兼容项）"
        print(f"🔎 Muse WeChat 合规审计 | {status}")
        print(f"   • 叶子节点 <span leaf>：{report.leaf_count} 处")
        print(f"   • 内联矢量 <svg>：{report.svg_count} 处（含动态微交互 {report.animated_svg_count} 处）")
        for err in report.errors:
            print(f"   [ERROR] {err}")
        for warn in report.warnings:
            print(f"   [WARN]  {warn}")

    if not report.ok or (args.strict_warnings and report.warnings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
