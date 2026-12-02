#!/usr/bin/env python3
"""Fail fast when desktop wallpaper routing or the homepage hero regresses."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

checks = {
    "FreeWin11": (
        ROOT / "desktops/freewin11.html",
        "/assets/wallpapers/freewin11-fluent-3840x2160.svg",
    ),
    "Octavian Aurora": (
        ROOT / "apps/octavianos/aurora/index.html",
        "/apps/octavianos/aurora/assets/octavian-octopus-aurora.svg",
    ),
    "Octavian Marine": (
        ROOT / "apps/octavianos/marine/index.html",
        "/apps/octavianos/marine/assets/marine-desktop.svg",
    ),
}

for edition, (page, asset_url) in checks.items():
    source = page.read_text(encoding="utf-8")
    asset = ROOT / asset_url.lstrip("/")
    assert asset.is_file(), f"{edition}: missing wallpaper asset {asset_url}"
    assert "data-wallpaper-target" in source, f"{edition}: wallpaper target missing"
    assert asset_url in source, f"{edition}: edition wallpaper is not referenced"
    assert "Checking web providers" not in source, f"{edition}: stale provider probe label"
    assert "localLinks=" not in source and "providerState" not in source, (
        f"{edition}: stale HEAD preflight can disable working local navigation"
    )

freewin = (ROOT / "desktops/freewin11.html").read_text(encoding="utf-8")
assert "Provider not connected" not in freewin and "demo session" not in freewin, "FreeWin11 still shows stale disconnected-provider messaging"
assert "Local browser workspace" in freewin, "FreeWin11 preview status copy missing"

picker = (ROOT / "assets/desktop-reference-previews/web-ui-wallpaper-picker.js").read_text(encoding="utf-8")
assert "probe.onload" in picker and "probe.onerror" in picker, "Wallpaper load/fallback handling missing"

home = (ROOT / "index.html").read_text(encoding="utf-8")
hero_url = "/apps/chimera-ii-os/web/chimera-hero-3840x2160.svg"
assert hero_url in home and (ROOT / hero_url.lstrip("/")).is_file(), "Homepage hero artwork missing"
studio = (ROOT / "landing-studio.css").read_text(encoding="utf-8")
assert ".landing-hero-art" in studio, "Homepage hero artwork styling missing"

print("Desktop wallpaper and homepage hero checks passed for all three editions.")
