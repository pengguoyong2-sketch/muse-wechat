"""1.0 release checks. SPDX-License-Identifier: AGPL-3.0-or-later"""
import json
import sys
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'engine'))
from blueprint import plate
from motion_kit import MARKS, get_palette, signal
from studio import build
from wechat_compiler import audit_fragment


class Blueprint(unittest.TestCase):
    def test_geometry(self):
        tree = ET.fromstring(plate())
        self.assertEqual(''.join(tree.itertext()), '')
        self.assertEqual(audit_fragment(plate()).animated_svg_count, 1)
        self.assertIn(plate(), (ROOT/'themes/blueprint-lab.md').read_text())

    def test_migration(self):
        self.assertEqual(get_palette('titanium-micro-cinema').theme_id, 'blueprint-lab')

    def test_example(self):
        sample = ROOT/'examples'
        plan = json.loads((sample/'blueprint-plan.json').read_text())
        self.assertEqual({x['kind'] for x in plan}, set(MARKS))
        html = build((sample/'blueprint.md').read_text(), plan, {'theme':'blueprint-lab'})
        self.assertIn('blueprintPlate', html)
        self.assertIn('Copyright (c) 2017 Matt DesLauriers', html)

    def test_label_integrity(self):
        for name in MARKS:
            svg=signal('特殊字段', name, get_palette('blueprint-lab'))
            self.assertEqual(''.join(ET.fromstring(svg).itertext()), '特殊字段')
            with self.assertRaises(ValueError):
                signal('<svg>', name, get_palette('blueprint-lab'))
