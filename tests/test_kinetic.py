"""Regression and coverage tests for the shared typography pipeline."""

import sys
import unittest
from pathlib import Path
import xml.etree.ElementTree as ET
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engine"))
import prose
from kinetic_type import EFFECTS, kinetic, matches
from motion_kit import PALETTES, register_palettes
from wechat_compiler import parse_html_fragment, compile_fragment, audit_fragment


class KineticTests(unittest.TestCase):
    theme = "warm-cotta-craft"

    def test_all_themes(self):
        self.assertGreaterEqual(len(PALETTES), 6)
        self.assertEqual(len(EFFECTS), 32)
        for theme, palette in PALETTES.items():
            for kind, (_, triggers) in EFFECTS.items():
                word = triggers.split()[0]
                result = kinetic(word, kind, theme_id=theme)
                self.assertIn(palette.ink, result)
                self.assertEqual(audit_fragment(result).errors, [])
                root = ET.fromstring(result)
                self.assertEqual("".join(root.itertext()), word)
                for element in root.iter():
                    if "keyTimes" in element.attrib:
                        times = list(map(float, element.get("keyTimes").split(";")))
                        self.assertEqual(times, sorted(set(times)))
                        self.assertEqual((times[0], times[-1]), (0, 1))
                        self.assertEqual(
                            len(times), len(element.get("values").split(";"))
                        )

    def test_every_trigger(self):
        for kind, (_, triggers) in EFFECTS.items():
            for t in triggers.split():
                self.assertEqual(matches(t)[0], (0, t, kind))
                result = compile_fragment(f"<p>这一步{t}。</p>", theme_id=self.theme)
                self.assertIn("viewBox=", result)
                self.assertIn("attributeName=", result)
                self.assertEqual(audit_fragment(result).animated_svg_count, 1)
                self.assertEqual(
                    "".join(ET.fromstring(result).itertext()), f"这一步{t}。"
                )

    def test_future_theme(self):
        with patch.dict(PALETTES):
            register_palettes(
                {
                    "themes": [
                        dict(
                            id="future",
                            primary_color="#993355",
                            secondary_color="#2F875E",
                        )
                    ]
                }
            )
            self.assertIn("#993355", compile_fragment("<p>打包</p>", theme_id="future"))

    def test_collision(self):
        raw = (
            "<p><strong>上手</strong>"
            + kinetic("打包", "pack")
            + '<span style="border-bottom:2px solid red">专属</span><mark>技能</mark>'
            + kinetic("踩过坑", "pit")
            + "</p>"
        )
        out = compile_fragment(raw, theme_id=self.theme)
        self.assertEqual(
            "".join(ET.fromstring(out).itertext()), "上手打包专属技能踩过坑"
        )
        self.assertNotIn("border-bottom", out)
        self.assertNotIn("<strong", out)
        self.assertEqual(audit_fragment(out).svg_count, 1)
        self.assertEqual(
            len(list(prose.accents(parse_html_fragment(out).children[0]))), 1
        )

    def test_nested_and_static(self):
        for raw in [
            "<p><b>打包</b><u>解锁</u></p>",
            '<p><span style="color:red"><strong>打包</strong><em>解锁</em></span></p>',
        ]:
            out = compile_fragment(raw, theme_id=self.theme)
            self.assertEqual(
                len(list(prose.accents(parse_html_fragment(out).children[0]))), 1
            )
            self.assertNotIn("<svg", out)

    def test_preserve(self):
        src = '<p>不打包，普通的说明。</p><p data-motion="off">一键启动</p><p><code>打包</code></p><p><a href="https://example.org">解锁</a></p><pre>压缩</pre><p>普通的说明。</p>'
        out = compile_fragment(src, theme_id=self.theme)
        self.assertNotIn("data-motion", out)
        self.assertNotIn("<svg", out)
        self.assertIn("https://example.org", out)
        self.assertIn("<code>", out)

    def test_manual_and_repeat(self):
        out = compile_fragment(
            "<p>一键启动，再打包</p><p>一键启动</p><p>打包</p>", theme_id=self.theme
        )
        self.assertEqual(audit_fragment(out).svg_count, 2)
        self.assertIn("animateTransform", out)
        self.assertEqual(out, compile_fragment(out, theme_id=self.theme))
        self.assertNotIn("<svg", compile_fragment("<p>一键启动</p>"))

    def test_protect_irreplaceable_assets(self):
        with self.assertRaises(ValueError):
            compile_fragment("<p><svg><path/></svg><svg><path/></svg></p>")

    def test_depth_variants(self):
        from kinetic_depth import DEPTH

        self.assertEqual(len(DEPTH), 6)
        for kind in DEPTH:
            word = EFFECTS[kind][1].split()[0]
            for theme in PALETTES:
                flat = kinetic(word, kind, theme_id=theme, depth=False)
                volume = kinetic(word, kind, theme_id=theme)
                self.assertNotEqual(flat, volume)
                self.assertEqual("".join(ET.fromstring(flat).itertext()), word)
                self.assertTrue(audit_fragment(flat).ok)

    def test_components_compile(self):
        import re

        folder = Path(__file__).resolve().parents[1] / "themes"
        for f in folder.glob("*.md"):
            for s in re.findall(
                r"```html\s*\n(.*?)```", f.read_text(encoding="utf-8"), re.S
            ):
                if "<span" not in s:
                    continue
                out = compile_fragment(s, theme_id=f.stem)
                self.assertTrue(audit_fragment(out).ok, f.name)
                for p in prose.paragraphs(parse_html_fragment(out)):
                    self.assertLessEqual(len(list(prose.accents(p))), 1, f.name)

    def test_prose_section(self):
        out = compile_fragment(
            '<section data-motion="auto">今天要压缩文件。</section>',
            theme_id=self.theme,
        )
        self.assertEqual(audit_fragment(out).svg_count, 1)

    def test_manual_badge(self):
        badge = '<span style="padding:4px;background-color:#ffffff"><svg width="16"><rect/></svg><strong>任务</strong></span>'
        out = compile_fragment(
            "<p>" + badge + "与" + badge + "</p>", theme_id=self.theme
        )
        self.assertEqual(audit_fragment(out).svg_count, 1)
        self.assertEqual("".join(ET.fromstring(out).itertext()), "任务与任务")
