#!/usr/bin/env python3
"""Keep website desktop-preview claims separate from native boot evidence."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = (
    "desktops/freewin11.html",
    "apps/octavianos/aurora/index.html",
    "apps/octavianos/marine/index.html",
)
for relative in PAGES:
    page = (ROOT / relative).read_text(encoding="utf-8")
    assert "Browser preview" in page, f"{relative}: missing preview status"
    assert "no native OS session or boot is claimed" in page, f"{relative}: native status is ambiguous"

root = (ROOT / "index.html").read_text(encoding="utf-8")
assert "Six browser desktop previews are available" in root
assert "Koronos native GUI · not yet verified" in root
assert "not native graphical-session acceptance evidence" in root

assets = (
    "assets/wallpapers/freewin11-fluent-3840x2160.svg",
    "apps/octavianos/aurora/assets/octavian-octopus-aurora.svg",
    "apps/octavianos/marine/assets/marine-desktop.svg",
)
for relative in assets:
    assert (ROOT / relative).is_file(), f"missing desktop wallpaper: {relative}"

print("Desktop preview labels and wallpaper sources are valid; native boot is not claimed.")
