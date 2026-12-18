# SPDX-License-Identifier: AGPL-3.0-or-later
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "engine"))
from wechat_compiler import audit_fragment, compile_fragment
from preview_studio import build_preview_document


class ChecklistTest(unittest.TestCase):
    def test_independent_checklist(self):
        theme = (ROOT / "themes/cream-journal-list.md").read_text(encoding="utf-8")
        row = theme.split("### C07")[1].split("```html")[1].split("```")[0]
        html = compile_fragment(row * 2)
        self.assertEqual(html.count('begin="click"'), 2)
        self.assertEqual(html.count('restart="never"'), 2)
        self.assertNotIn('touchstart', html)
        self.assertTrue(audit_fragment(html).ok)
        self.assertIn('id="staticChecks"', build_preview_document(html))
