#!/usr/bin/env python3
"""Regression checks for FreeWin11 browser-preview window controls."""
from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "desktops" / "freewin11.html"


class ControlsParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.control_targets = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if "id" in values:
            self.ids.add(values["id"])
        for attribute in ("data-close-window", "data-minimize"):
            if attribute in values:
                self.control_targets.append((attribute, values[attribute]))


class FreeWin11WindowControlsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = PAGE.read_text(encoding="utf-8")
        cls.parser = ControlsParser()
        cls.parser.feed(cls.html)

    def test_every_close_and_minimize_target_exists(self):
        self.assertTrue(self.parser.control_targets)
        for attribute, target in self.parser.control_targets:
            with self.subTest(attribute=attribute, target=target):
                self.assertIn(target, self.parser.ids)

    def test_handlers_resolve_dom_ids_not_short_app_keys(self):
        self.assertIn('document.getElementById(b.dataset.closeWindow)', self.html)
        self.assertIn('document.getElementById(b.dataset.minimize)', self.html)
        self.assertNotIn('windows[b.dataset.closeWindow]', self.html)
        self.assertNotIn('windows[b.dataset.minimize]', self.html)


if __name__ == "__main__":
    unittest.main()
