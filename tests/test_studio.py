"""Studio integration tests. SPDX-License-Identifier: AGPL-3.0-or-later"""

import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "engine"))
from studio import checked_plan, build, local_images
from wechat_compiler import compile_fragment, audit_fragment


class Studio(unittest.TestCase):
    def test_links(self):
        raw = '<p><u>测试</u><strong><a href="https://example.org/?x=1&amp;y=2">链接</a></strong><a href="/2">二</a><code>1</code><code>2</code>打包, 5.2!</p>'
        result = compile_fragment(raw, theme_id="warm-cotta-craft", preserve_text=True)
        self.assertEqual(result.count("<a "), 2)
        self.assertEqual(result.count("<code>"), 2)
        self.assertIn("打包, 5.2!", result)
        self.assertNotIn("<svg", result)
        self.assertNotIn("<u>", result)
        self.assertIn("&amp;y=2", result)
        self.assertTrue(audit_fragment(result).ok)

    def test_source_entry(self):
        proc = subprocess.run(
            [
                sys.executable,
                str(ROOT / "engine/wechat_compiler.py"),
                str(ROOT / "examples/demo-article.md"),
            ],
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("studio.py", proc.stderr)

    def test_semantics(self):
        item = dict(line=1, word="叠在一起", kind="compress")
        source = "把四张纸叠在一起。"
        self.assertEqual(checked_plan(source, [item]), [item])
        for bad in (
            [item, item],
            [dict(item, kind="bad")],
            [dict(item, word="不存在")],
            [dict(item, line=2)],
        ):
            self.assertRaises(ValueError, checked_plan, source, bad)
        self.assertRaises(ValueError, checked_plan, "`叠在一起`", [item])
        self.assertRaises(
            ValueError, checked_plan, "```\n叠在一起\n```", [dict(item, line=2)]
        )

    def test_direct_preview(self):
        page = build("种子发芽了。")
        self.assertNotIn("data-mode=", page)
        self.assertNotIn("config.mode", page)
        self.assertIn("静态 HTML", page)
        self.assertIn("本段静态", page)

    def test_embedding(self):
        text = "</script><script>alert(1)</script>"
        page = build(text)
        self.assertNotIn(text, page)
        self.assertEqual(page.count("</script>"), 2)
        self.assertNotIn("/*RENDER*/", page)
        with tempfile.TemporaryDirectory() as root:
            self.assertRaises(ValueError, local_images, "![](../file.png)", root)
            Path(root, "a.gif").write_bytes(b"GIF89a")
            self.assertIn("a.gif", local_images("![](a.gif)", root))

    @unittest.skipUnless(shutil.which("node"), "optional JS checks require Node")
    def test_render(self):
        page = build((ROOT / "examples/letter.md").read_text())
        payload = re.search(r'id="data">(.*?)</script>', page, re.S)[1]
        result = subprocess.run(
            ["node", str(ROOT / "tests/studio.cjs")],
            input=payload,
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr[:800])
        for fragment in json.loads(result.stdout):
            rep = audit_fragment(fragment)
            self.assertTrue(rep.ok, rep.errors)
            self.assertEqual(rep.warnings, [], rep.warnings)
            self.assertIsNone(re.search(r'<span[^>]*\bleaf\b[^>]*>\s*<svg\b', fragment, re.I))
