#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Muse WeChat Skill — Interactive Dual-Viewport Preview Studio Builder
Copyright (C) 2026 Apang (pengguoyong2-sketch)
SPDX-License-Identifier: AGPL-3.0-or-later

Wraps a clean WeChat <section>...</section> body fragment into a standalone
preview workbench with:
- Mobile (390px iPhone WeChat frame) / Desktop (677px editorial) live toggle
- SVG motion counter & audit badge
- One-click Rich-Text clipboard copy ready for WeChat Official Account editor
"""

from __future__ import annotations

import argparse
import html
from pathlib import Path

if __package__:
    from .wechat_compiler import audit_fragment
else:
    from wechat_compiler import audit_fragment


def build_preview_document(fragment_html: str, title: str = "Muse WeChat · 动态排版模拟工作台") -> str:
    report = audit_fragment(fragment_html)
    safe_title = html.escape(title)
    badge_text = f"◇ {report.svg_count} 处矢量图形 · {report.animated_svg_count} 处微动效"

    return f"""<!DOCTYPE html>
<!-- Muse WeChat 1.1.0 | Copyright 2026 Apang | AGPL-3.0-or-later | No warranty | Source, license and notices in muse-wechat-skill-1.1.0.zip -->
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="referrer" content="no-referrer">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{safe_title}</title>
<style>
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    background: #EFEDE7;
    color: #181715;
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
    -webkit-text-size-adjust: 100%;
  }}
  .mw-topbar {{
    position: fixed;
    top: 0; left: 0; right: 0;
    height: 54px;
    background: rgba(255, 255, 255, 0.96);
    backdrop-filter: blur(10px);
    border-bottom: 1px solid #E2DDD3;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 16px;
    z-index: 100;
    gap: 10px;
  }}
  .mw-brand {{
    display: flex;
    align-items: center;
    gap: 8px;
    min-width: 0;
  }}
  .mw-title {{
    font-size: 14px;
    font-weight: 700;
    font-family: "Songti SC", "Noto Serif SC", Georgia, serif;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }}
  .mw-stats {{
    font-size: 11.5px;
    color: #AE4D2E;
    background: #FBF3EF;
    border: 1px solid #E7C2B3;
    padding: 2px 9px;
    border-radius: 999px;
    white-space: nowrap;
  }}
  .mw-actions {{
    display: flex;
    align-items: center;
    gap: 8px;
    flex-shrink: 0;
  }}
  .mw-switch {{
    display: inline-flex;
    background: #F4F2EC;
    border: 1px solid #DFDBD0;
    border-radius: 8px;
    padding: 2px;
  }}
  .mw-switch button {{
    border: 0;
    background: transparent;
    color: #6E6A61;
    font-size: 12px;
    font-weight: 600;
    padding: 5px 10px;
    border-radius: 6px;
    cursor: pointer;
  }}
  .mw-switch button.active {{
    background: #FFFFFF;
    color: #181715;
    box-shadow: 0 1px 4px rgba(0, 0, 0, 0.08);
  }}
  .mw-copy-btn {{
    border: 0;
    background: #C86443;
    color: #FFFFFF;
    font-size: 13px;
    font-weight: 600;
    padding: 8px 15px;
    border-radius: 8px;
    cursor: pointer;
    white-space: nowrap;
  }}
  .mw-copy-btn:hover {{ opacity: 0.92; }}
  .mw-tip {{
    max-width: 677px;
    margin: 66px auto -52px;
    padding: 8px 14px;
    font-size: 12px;
    color: #7A4128;
    background: #FBF3EF;
    border: 1px solid #E7C2B3;
    border-radius: 10px;
    text-align: center;
  }}
  .mw-stage {{
    margin: 68px auto 56px;
    transition: max-width 0.22s ease;
    padding: 0 10px;
  }}
  .mw-stage.mode-desktop {{ max-width: 697px; }}
  .mw-stage.mode-mobile {{ max-width: 410px; }}
  .mw-shell {{
    background: #FFFFFF;
    border: 1px solid #E2DDD3;
    border-radius: 18px;
    box-shadow: 0 10px 32px rgba(24, 23, 21, 0.06);
    overflow: hidden;
  }}
  .mw-wx-chrome {{
    display: none;
    padding: 12px 16px 10px;
    border-bottom: 1px solid #F0EFEA;
    align-items: center;
    justify-content: space-between;
    font-size: 13px;
    font-weight: 600;
    color: #181715;
    background: #FFFFFF;
  }}
  .mw-stage.mode-mobile .mw-wx-chrome {{ display: flex; }}
  .mw-toast {{
    position: fixed;
    top: 66px;
    left: 50%;
    transform: translateX(-50%);
    background: #181715;
    color: #FFFFFF;
    font-size: 13px;
    font-weight: 600;
    padding: 10px 18px;
    border-radius: 10px;
    opacity: 0;
    pointer-events: none;
    transition: opacity 0.22s ease;
    z-index: 120;
  }}
  .mw-toast.visible {{ opacity: 1; }}
  @media (max-width: 640px) {{
    .mw-stats, .mw-switch {{ display: none; }}
    body {{ background: #FFFFFF; }}
    .mw-stage {{ margin: 56px auto 32px; padding: 0; max-width: 100% !important; }}
    .mw-shell {{ border: 0; border-radius: 0; box-shadow: none; }}
  }}
  @media(max-width: 860px) {{
    .mw-stats {{display:none}}
    .mw-copy-btn {{padding:8px 6px;font-size:12px}}
    .mw-topbar {{padding:0 6px;gap:2px}}
    .mw-actions {{gap:4px}}
  }}
  @media(max-width: 440px) {{.mw-brand {{display:none}}}}
</style>
</head>
<body>
<header class="mw-topbar">
  <div class="mw-brand">
    <span class="mw-title">{safe_title}</span>
    <span class="mw-stats">{badge_text}</span>
  </div>
  <div class="mw-actions">
    <div class="mw-switch">
      <button type="button" id="btnMobile" onclick="setViewport('mobile')">手机模拟</button>
      <button type="button" id="btnDesktop" class="active" onclick="setViewport('desktop')">宽屏审校</button>
    </div>
    <button type="button" class="mw-copy-btn" onclick="motionPanel(document.getElementById('mwArticlePayload'))">动图助手</button>
    <button type="button" hidden disabled class="mw-copy-btn" id="staticChecks" onclick="copyStaticChecks(document.getElementById('mwArticlePayload'),flashToast)">复制静态清单</button>
    <button type="button" class="mw-copy-btn" id="copyBtn" onclick="copyForWeChat()">一键复制到公众号</button>
  </div>
</header>
<div class="mw-toast" id="mwToast"></div>
<div class="mw-tip">建议用 Chrome 打开本页和公众号后台，保存草稿后用手机预览。自动生成 GIF 后即可复制。动图助手可下载单个 GIF。</div>
<main class="mw-stage mode-desktop" id="mwStage">
  <div class="mw-shell">
    <div class="mw-wx-chrome">
      <span>‹</span>
      <span>公众号模拟视口（390px）</span>
      <span>···</span>
    </div>
    <div id="mwArticlePayload">
{fragment_html.strip()}
    </div>
  </div>
</main>
<script>
  function setViewport(mode) {{
    var stage = document.getElementById('mwStage');
    stage.className = 'mw-stage mode-' + mode;
    document.getElementById('btnMobile').className = (mode === 'mobile') ? 'active' : '';
    document.getElementById('btnDesktop').className = (mode === 'desktop') ? 'active' : '';
  }}
  function flashToast(text) {{
    var el = document.getElementById('mwToast');
    el.textContent = text;
    el.classList.add('visible');
    clearTimeout(el._t);
    el._t = setTimeout(function() {{ el.classList.remove('visible'); }}, 2500);
  }}
  {(Path(__file__).resolve().parents[1] / "studio" / "clipboard.js").read_text(encoding="utf-8")}
  prepareWechat(document.getElementById("mwArticlePayload"),document.getElementById("copyBtn"));
  function copyForWeChat() {{
    const node = document.getElementById('mwArticlePayload');
    return copyWechat(node, node.innerText, flashToast);
  }}
</script>
</body>
</html>
"""


def main() -> int:
    ap = argparse.ArgumentParser(description="Build interactive WeChat preview workbench HTML")
    ap.add_argument("fragment", help="Path to clean WeChat HTML fragment")
    ap.add_argument("-o", "--output", help="Output preview HTML path")
    ap.add_argument("-t", "--title", default="Muse WeChat · 动态排版模拟工作台", help="Toolbar title")
    args = ap.parse_args()

    src = Path(args.fragment)
    out = Path(args.output) if args.output else src.with_name(src.stem + "_preview.html")
    doc = build_preview_document(src.read_text(encoding="utf-8"), title=args.title)
    out.write_text(doc, encoding="utf-8")
    print(f"✨ 已生成模拟双视图预览页：{out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
