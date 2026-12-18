"""Limit prose to one inline accent per paragraph, independent of viewport.
SPDX-License-Identifier: AGPL-3.0-or-later
"""

import re
from dataclasses import replace

if __package__:
    from .kinetic_type import kinetic, matches
    from .motion_kit import get_palette
else:
    from kinetic_type import kinetic, matches
    from motion_kit import get_palette

STYLE = re.compile(
    r"(?:^|;)\s*(?:border(?:-bottom)?(?:-color)?|background(?:-color|-image)?|color|text-decoration(?:-line)?|text-shadow|box-shadow|font-weight|font-style)\s*:",
    re.I,
)
MARKS = {
    "b",
    "strong",
    "mark",
    "u",
    "em",
    "i",
    "s",
    "del",
    "sup",
    "sub",
    "code",
    "a",
    "svg",
    "ins",
    "strike",
}
SKIP = {
    "svg",
    "pre",
    "code",
    "a",
    "img",
    "table",
    "math",
    "button",
    "script",
    "style",
    "textarea",
}


def tag(node):
    return node.tag.lower()


def children(node):
    for c in node.children:
        yield c
        if tag(c) != "svg":
            yield from children(c)


def marked(node):
    return tag(node) in MARKS or (
        tag(node) == "span" and STYLE.search(node.attr_dict().get("style") or "")
    )


def badge(c):
    # Existing themes use a miniature instrument plus its HTML label as a unit.
    if (
        tag(c) != "span"
        or not marked(c)
        or "padding" not in (c.attr_dict().get("style") or "")
    ):
        return False
    nodes = list(children(c))
    return (
        sum(tag(n) == "svg" for n in nodes) == 1
        and any(tag(n) == "strong" for n in nodes)
        and not any(tag(n) in ("a", "code", "img", "del", "sup", "sub") for n in nodes)
    )


PROTECTED = {"a", "code", "del", "s", "strike", "sup", "sub", "img"}


def accents(p):
    # One decorated wrapper (e.g. a pill containing a number and its unit)
    # is a single emphasis. SVG inside a styled span takes precedence.
    for c in p.children:
        if c.kind != "element":
            continue
        if tag(c) in PROTECTED:
            continue
        if tag(c) == "svg" or badge(c):
            yield c
            continue
        nested = list(accents(c))
        if nested:
            yield from nested
        elif marked(c):
            yield c


def plain(node):
    if node.kind == "text":
        return node.text
    if tag(node) == "br":
        return "<br>"
    return "".join(map(plain, node.children))


def unwrap(node):
    """Demote styling only. Never guess the text of a drawing, or discard a link."""
    name = tag(node)
    if badge(node):
        # Preserve the actual label, not the SVG scales or sample numbers.
        content = "".join(
            c.text for c in children(node) if c.kind == "text" and c.text.strip()
        )
        node.kind = "text"
        node.text = content
        node.tag = ""
        node.children = []
        node.attrs = []
        return
    if name in ("a", "img", "code", "sup", "sub", "del", "s", "strike") or any(
        tag(c) in ("img", "a", "code", "svg", "sup", "sub", "del", "s", "strike")
        for c in children(node)
    ):
        raise ValueError(
            f"第 {node.line} 行含多处不可自动移除的标注，请将它们拆到不同段落"
        )
    if name == "svg":

        def texts(n):
            if tag(n) == "text":
                yield plain(n)
            else:
                for c in n.children:
                    yield from texts(c)

        labels = list(texts(node))
        # The original stopwatch morph stores clock digits after its full label.
        if (
            len(labels) == 3
            and labels[1].isdigit()
            and labels[2] in ("min", "sec")
            and labels[0].endswith(("分钟", "秒"))
        ):
            labels = labels[:1]
        if not labels or (len(labels) > 1 and not all(len(x) == 1 for x in labels)):
            raise ValueError(f"第 {node.line} 行有多个插图，无法安全还原文字，请分段")
        content = "".join(labels)
    else:
        content = plain(node)
    node.kind = "text"
    node.text = content
    node.tag = ""
    node.children = []
    node.attrs = []


def paragraphs(root):
    if tag(root) in SKIP:
        return
    if tag(root) == "p" or (
        tag(root) in ("li", "section", "div")
        and not any(
            tag(n) in ("p", "ul", "ol", "section", "div", "table")
            for n in children(root)
        )
        and (
            tag(root) == "li"
            or "data-motion" in root.attr_dict()
            or (
                not re.search(
                    r"display:\s*(flex|grid)", root.attr_dict().get("style") or ""
                )
                and any(c.kind == "text" and c.text.strip() for c in children(root))
                and len(list(accents(root))) > 1
            )
        )
    ):
        yield root
        return
    for c in root.children:
        if c.kind == "element":
            yield from paragraphs(c)


def plan(root, theme_id, parse):
    """Called before leaf wrapping. Auto motion is opt-in via --theme."""
    if theme_id:
        get_palette(theme_id)
    used = {}
    last = None
    serial = 0
    for p in paragraphs(root):
        mode = p.attr_dict().get("data-motion", "auto")
        p.attrs = [(k, v) for k, v in p.attrs if k != "data-motion"]
        if mode not in ("auto", "off"):
            raise ValueError("data-motion must be auto or off")
        # Links, images, code and semantic annotations must coexist. Demote
        # styling in place so nested protected elements survive unchanged.
        if any(tag(c) in PROTECTED for c in children(p)):
            for c in children(p):
                if tag(c) == "svg" and not any(tag(k) == "text" for k in children(c)):
                    # A drawing can have no textual equivalent. Retain it.
                    continue
                if tag(c) == "svg" or badge(c):
                    unwrap(c)
                elif marked(c) and tag(c) not in PROTECTED:
                    c.tag = "span"
                    c.attrs = [(k, v) for k, v in c.attrs if k != "style"]
            continue
        cues = list(accents(p))
        if cues:
            # A styled phrase around another mark (e.g. underlined SVG)
            # must not add a second highlight. Retain the leaf structure.
            for outer in children(p):
                if (
                    tag(outer) in {"span", "strong", "b", "em", "i", "mark", "u"}
                    and marked(outer)
                    and not badge(outer)
                    and any(accents(outer))
                ):
                    outer.tag = "span"
                    outer.attrs = [(k, v) for k, v in outer.attrs if k != "style"]

            def rank(c):
                if tag(c) in ("a", "code", "del", "sup", "sub", "s", "strike"):
                    return 0
                if tag(c) == "svg" or any(tag(n) == "svg" for n in children(c)):
                    return 1
                return 2

            keep = min(cues, key=rank)
            if tag(keep) == "svg":
                kept_word = plain(keep)
                for _, word, kind in matches(kept_word):
                    if word == kept_word:
                        used[kind] = used.get(kind, 0) + 1
                        last = kind
                        serial += 1
                        break
            for cue in cues:
                if cue is not keep:
                    unwrap(cue)
                    # Drop inline-block spacing that only surrounded a demoted SVG.
                    for outer in children(p):
                        if (
                            tag(outer) == "span"
                            and len(outer.children) == 1
                            and outer.children[0] is cue
                            and (
                                outer.is_leaf_span()
                                or "display:inline-block" in (outer.attr_dict().get("style") or "")
                            )
                        ):
                            outer.attrs = [("leaf", "")]
            continue
        if not theme_id or mode == "off" or any(tag(c) in SKIP for c in children(p)):
            continue
        style = p.attr_dict().get("style") or ""
        if re.search(
            r"font-weight:\s*(?:[6-9]00|bold)|font-size:\s*(?:1[0-3]|[2-9]\d)(?:\.\d+)?px|monospace",
            style,
            re.I,
        ):
            continue
        options = []
        for c in children(p):
            if c.kind != "text" or "://" in c.text:
                continue
            for at, word, kind in matches(c.text):
                if used.get(kind, 0) >= 2 or kind == last:
                    continue
                options.append((used.get(kind, 0), -len(word), c, at, word, kind))
        if not options:
            continue
        _, _, node, at, word, kind = min(options, key=lambda x: x[:2])
        svg = kinetic(word, kind, serial, theme_id)
        parent = next(
            x for x in [p, *children(p)] if any(k is node for k in x.children)
        )
        slot = next(j for j, x in enumerate(parent.children) if x is node)
        # Preserve original escaped text nodes and offsets without parsing prose as markup.
        parts = parse(svg).children
        if at:
            parts.insert(0, replace(node, text=node.text[:at]))
        if at + len(word) < len(node.text):
            parts.append(replace(node, text=node.text[at + len(word) :]))
        if parent.is_leaf_span():
            parent.attrs = [(k, v) for k, v in parent.attrs if k != "leaf"]
        parent.children[slot : slot + 1] = parts
        used[kind] = used.get(kind, 0) + 1
        last = kind
        serial += 1
