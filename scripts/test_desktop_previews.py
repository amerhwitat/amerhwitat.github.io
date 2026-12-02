#!/usr/bin/env python3
"""Static regression checks for the hosted desktop preview surfaces."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class DesktopPreviewContracts(unittest.TestCase):
    def read(self, path):
        return (ROOT / path).read_text(encoding="utf-8")

    def test_freewin11_scroll_and_resize(self):
        page = self.read("desktops/freewin11.html")
        self.assertIn("html,body{overflow:auto", page)
        self.assertIn(".desktop{overflow:auto;overflow-x:auto;overflow-y:auto", page)
        self.assertIn(".window{resize:both", page)
        self.assertIn(".window-body{overflow:auto;overflow-x:auto;overflow-y:auto", page)

    def test_freewin11_window_close_and_minimize_are_id_resolved(self):
        page = self.read("desktops/freewin11.html")
        self.assertIn('document.getElementById(b.dataset.closeWindow)', page)
        self.assertIn('document.getElementById(b.dataset.minimize)', page)
        self.assertIn('target.classList.remove("open","active")', page)

    def test_freewin11_large_small_and_continuous_icon_sizes(self):
        page = self.read("desktops/freewin11.html")
        self.assertIn("--desktop-icon-size:48px", page)
        self.assertIn('data-icon-size="large"', page)
        self.assertIn('data-icon-size="small"', page)
        self.assertIn('id="iconSize" type="range"', page)
        self.assertIn('setProperty("--desktop-icon-size"', page)
        self.assertIn('width:calc(var(--desktop-icon-size)*.72)', page)

    def test_freewin11_click_and_drag_contract(self):
        page = self.read("desktops/freewin11.html")
        self.assertIn('if(e.detail===2)showWindow(icon.dataset.window)', page)
        self.assertIn('if(e.detail>=3)showPanel("controlPanel")', page)
        self.assertIn('icon.draggable=true', page)
        self.assertIn('e.dataTransfer.setData("text/plain","shortcut:"+id)', page)
        self.assertIn('desktop.append(copy)', page)

    def test_aurora_and_marine_scroll_contracts(self):
        aurora = self.read("apps/octavianos/aurora/index.html")
        marine = self.read("apps/octavianos/marine/index.html")
        self.assertIn(".window{resize:both", aurora)
        self.assertIn(".windowbody{min-width:0;max-height:", aurora)
        self.assertIn(".workspace{overflow:auto;overflow-x:auto;overflow-y:auto", marine)
        self.assertIn(".startmenu{max-height:calc(100vh - 105px);overflow:auto", marine)
        self.assertIn(".widget{max-height:calc(100vh - 110px);overflow:auto", marine)

    def test_all_pages_keep_preview_disclosure_and_wallpaper_picker(self):
        for path in ("desktops/freewin11.html", "apps/octavianos/aurora/index.html", "apps/octavianos/marine/index.html"):
            page = self.read(path)
            self.assertIn('data-wallpaper-target', page)
            self.assertIn('data-wallpaper-button', page)
            self.assertIn('web-ui-wallpaper-picker.js', page)
        self.assertIn("Browser desktop preview", self.read("desktops/freewin11.html"))
        self.assertIn("Browser Preview", self.read("apps/octavianos/aurora/index.html"))
        self.assertIn("Browser preview", self.read("apps/octavianos/marine/index.html"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
