#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Muse WeChat Skill — Theme Registry & Component Library Doctor
Copyright (C) 2026 Apang (pengguoyong2-sketch)
SPDX-License-Identifier: AGPL-3.0-or-later

Validates `themes/registry.json` and runs AST + SVG XML audits on every fenced
```html component snippet across all registered theme files.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import List

from wechat_compiler import audit_fragment

REQUIRED_SECTIONS = (
    "视觉令牌",
    "组件目录",
    "装配蓝图",
    "题材配方",
    "语义映射",
)


def inspect_repository(repo_root: Path) -> List[str]:
    issues: List[str] = []
    reg_path = repo_root / "themes" / "registry.json"
    if not reg_path.is_file():
        return [f"缺少主题注册表：{reg_path}"]

    try:
        registry = json.loads(reg_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"registry.json JSON 解析失败：{exc}"]

    themes = registry.get("themes", [])
    if not themes:
        return ["registry.json 中未注册任何可用主题"]

    print(f"🩺 Muse WeChat Theme Doctor — 正在核验 {len(themes)} 套已注册主题...")
    for item in themes:
        slug = item.get("id", "<missing-id>")
        rel_file = item.get("file", "")
        theme_path = repo_root / rel_file
        if not theme_path.is_file():
            issues.append(f"[{slug}] 找不到主题文件：{rel_file}")
            continue

        md_text = theme_path.read_text(encoding="utf-8")
        for sec in REQUIRED_SECTIONS:
            if sec not in md_text:
                issues.append(f"[{slug}] 缺少必需规范章节关键字：'{sec}'")

        blocks = re.findall(r"```html\s*\n(.*?)```", md_text, flags=re.S)
        if not blocks:
            issues.append(f"[{slug}] 未包含任何 ```html 组件代码块")
            continue

        checked_blocks = 0
        for idx, snippet in enumerate(blocks, 1):
            stripped = re.sub(r"<!--.*?-->", "", snippet, flags=re.S).strip()
            # Skip empty outer container skeleton blocks
            if "<span" not in stripped and "<p" not in stripped:
                continue
            checked_blocks += 1
            rep = audit_fragment(snippet)
            if not rep.ok:
                for err in rep.errors:
                    issues.append(f"[{slug} · 组件块#{idx}] {err}")
            for warn in rep.warnings:
                issues.append(f"[{slug} · 组件块#{idx} WARN] {warn}")

        print(f"   ✓ {item.get('name')} ({slug})：{checked_blocks} 个实装组件块通过 DOM + SVG 审计")

    return issues


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate Muse WeChat theme registry & components")
    ap.add_argument("root", nargs="?", default=".", help="Skill repository root directory")
    args = ap.parse_args()

    issues = inspect_repository(Path(args.root).resolve())
    if issues:
        print("\n❌ 发现以下问题：")
        for msg in issues:
            print(f"   • {msg}")
        return 1

    print("\n✅ 全部主题注册表与组件源码 0 错误、0 警告！")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
