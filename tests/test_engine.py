#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import unittest
from pathlib import Path

ENGINE_DIR = Path(__file__).resolve().parent.parent / "engine"
sys.path.insert(0, str(ENGINE_DIR))

from wechat_compiler import audit_fragment, compile_fragment  # noqa: E402
from preview_studio import build_preview_document  # noqa: E402
from theme_doctor import inspect_repository  # noqa: E402
from motion_kit import (  # noqa: E402
    PALETTES,
    get_palette,
    MARKS, signal, field_table, figure_card, detail_notes,
)


class TestWeChatCompiler(unittest.TestCase):
    def test_auto_compile_wraps_leaves_and_rewrites_div(self) -> None:
        raw = '<div class="card" id="hero"><p style="margin:0;">你好,世界!这是一段"测试"文本.</p></div>'
        compiled = compile_fragment(raw)
        self.assertNotIn("<div", compiled)
        self.assertNotIn("class=", compiled)
        self.assertNotIn("id=", compiled)
        self.assertIn("你好，世界！这是一段“测试”文本。", compiled)
        report = audit_fragment(compiled)
        self.assertTrue(report.ok, report.errors)
        self.assertEqual(report.warnings, [])
        self.assertGreaterEqual(report.leaf_count, 1)

    def test_inline_animated_svg_passes_strict_audit(self) -> None:
        frag = (
            '<section style="background-color:#FFFFFF;">'
            '<p style="margin:0;"><span leaf="">动效词</span>'
            '<span data-ignore-width="" style="display:inline-block;">'
            '<svg xmlns="http://www.w3.org/2000/svg" width="42" height="24" viewBox="0 0 42 24">'
            '<circle cx="12" cy="12" r="5" fill="#C86443">'
            '<animate attributeName="opacity" values="0.4;1;0.4" dur="2s" repeatCount="indefinite" />'
            '</circle></svg></span></p></section>'
        )
        rep = audit_fragment(frag)
        self.assertTrue(rep.ok, rep.errors)
        self.assertEqual(rep.warnings, [])
        self.assertEqual(rep.svg_count, 1)
        self.assertEqual(rep.animated_svg_count, 1)

    def test_rejects_svg_inside_span_leaf_and_compile_auto_unwraps(self) -> None:
        bad = (
            '<section style="background-color:#FFFFFF;">'
            '<p style="margin:0;"><span leaf="">动效词</span>'
            '<span leaf="" style="display:inline-block;">'
            '<svg xmlns="http://www.w3.org/2000/svg" width="42" height="24" viewBox="0 0 42 24">'
            '<circle cx="12" cy="12" r="5" fill="#C86443" /></svg></span></p></section>'
        )
        bad_rep = audit_fragment(bad)
        self.assertFalse(bad_rep.ok)
        self.assertTrue(any("#2.2 span[leaf]" in e for e in bad_rep.errors))

        fixed = compile_fragment(bad)
        fixed_rep = audit_fragment(fixed)
        self.assertTrue(fixed_rep.ok, fixed_rep.errors)
        self.assertEqual(fixed_rep.warnings, [])
        self.assertIn("background-color:#FFFFFF", fixed)

    def test_rejects_banned_starburst_and_css_grid(self) -> None:
        bad = '<section style="display:grid;"><span leaf="">✳ 违规图标</span></section>'
        rep = audit_fragment(bad)
        self.assertFalse(rep.ok)
        self.assertTrue(any("display:grid" in e for e in rep.errors))
        self.assertTrue(any("✳" in e for e in rep.errors))


    def test_v082_smil_whitelist_xmlns_begin_and_styled_leaf_auto_repair(self) -> None:
        bad = (
            '<section style="background-color:#FFFFFF;">'
            '<span leaf="" style="display:block;max-height:440px;overflow-y:auto;">'
            '<img src="https://mmbiz.qpic.cn/demo/0?wx_fmt=png" style="display:block;width:100%;" />'
            '</span>'
            '<span data-ignore-width="" style="display:block;">'
            '<svg viewBox="0 0 100 40">'
            '<g opacity="0"><animate attributeName="opacity" from="0" to="1" dur="0.2s" begin="click" fill="freeze" />'
            '<rect x="0" y="0" width="100" height="40" fill="#2E7D5B" /></g>'
            '</svg></span></section>'
        )
        bad_rep = audit_fragment(bad)
        self.assertFalse(bad_rep.ok)
        self.assertTrue(any("xmlns=" in e for e in bad_rep.errors))
        self.assertTrue(any("touchstart" in e for e in bad_rep.errors))
        self.assertTrue(any("块级或滚动样式" in e for e in bad_rep.errors))

        fixed = compile_fragment(bad)
        fixed_rep = audit_fragment(fixed)
        self.assertTrue(fixed_rep.ok, fixed_rep.errors)
        self.assertIn('xmlns="http://www.w3.org/2000/svg"', fixed)
        self.assertIn('begin="touchstart; click"', fixed)
        self.assertNotIn('<span leaf="" style=', fixed)

        non_wl = (
            '<section style="background-color:#FFFFFF;"><svg xmlns="http://www.w3.org/2000/svg" width="40" height="20" viewBox="0 0 40 20">'
            '<rect x="0" y="0" width="10" height="10" fill="#000">'
            '<animate attributeName="width" values="2;10;2" dur="2s" repeatCount="indefinite" />'
            '</rect></svg></section>'
        )
        wl_rep = audit_fragment(non_wl)
        self.assertFalse(wl_rep.ok)
        self.assertTrue(any("无限循环" in e for e in wl_rep.errors))

    def test_preview_studio_embeds_stats_and_payload(self) -> None:
        frag = '<section style="background-color:#FFFFFF;"><p><span leaf="">正文测试</span></p></section>'
        html_doc = build_preview_document(frag, title="测试工作台")
        self.assertIn("测试工作台", html_doc)
        self.assertIn("公众号模拟视口（390px）", html_doc)
        self.assertIn("一键复制到公众号", html_doc)


class TestSharedMotionKitAcrossAllThemes(unittest.TestCase):
    def test_every_palette_renders_zero_error_components(self) -> None:
        self.assertGreaterEqual(len(PALETTES), 2)
        for theme_id in PALETTES:
            pal = get_palette(theme_id)
            marks = ''.join(signal("测试", key, pal) for key in MARKS)
            composite = (
                f'<section style="background-color:{pal.canvas};"><p>{marks}</p>'
                f'{detail_notes("彩蛋", "测试说明", ["第一条技巧", "第二条技巧"], pal)}'
                f'{field_table("成绩单", "场景", ["稳定性", "耗时"], [("科普图解", [("● 极稳", True), ("2m", False)])], pal)}'
                f'{figure_card("workbuddy://demo", "https://mmbiz.qpic.cn/demo/0?wx_fmt=png", pal, "测试窗口")}'
                f'</section>'
            )
            rep = audit_fragment(composite)
            self.assertTrue(rep.ok, f"[{theme_id}] Errors: {rep.errors}")
            self.assertEqual(rep.warnings, [], f"[{theme_id}] Warnings: {rep.warnings}")
            self.assertEqual(rep.animated_svg_count, len(MARKS))
            self.assertIn("overflow-y:auto", composite)
            self.assertIn("overflow-x:auto", composite)


class TestThemeDoctor(unittest.TestCase):
    def test_all_registered_themes_are_zero_error(self) -> None:
        repo_root = Path(__file__).resolve().parent.parent
        issues = inspect_repository(repo_root)
        self.assertEqual(issues, [], f"Theme doctor found issues: {issues}")


if __name__ == "__main__":
    unittest.main()
