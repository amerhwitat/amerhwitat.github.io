#!/usr/bin/env python3
"""Fail-closed checks for edition-specific browser desktop wallpapers."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

surfaces = {
    "freewin11": {
        "path": "desktops/freewin11.html",
        "wallpaper": "/assets/wallpapers/freewin11-fluent-3840x2160.svg",
        "target": ".wallpaper",
    },
    "octavian-aurora": {
        "path": "apps/octavianos/aurora/index.html",
        "wallpaper": "/apps/octavianos/aurora/assets/octavian-octopus-aurora.svg",
        "target": "body",
    },
    "octavian-marine": {
        "path": "apps/octavianos/marine/index.html",
        "wallpaper": "/apps/octavianos/marine/assets/marine-desktop.svg",
        "target": "body",
    },
}

picker = (ROOT / "assets/desktop-reference-previews/web-ui-wallpaper-picker.js").read_text(encoding="utf-8")
mapping = (ROOT / "assets/desktop-reference-previews/WEB_UI_BACKGROUNDS.js").read_text(encoding="utf-8")
for desktop, spec in surfaces.items():
    page_path = ROOT / spec["path"]
    page = page_path.read_text(encoding="utf-8")
    if f'data-webui-desktop="{desktop}"' not in page:
        raise SystemExit(f"{desktop}: missing desktop identity")
    if "data-wallpaper-target" not in page:
        raise SystemExit(f"{desktop}: missing wallpaper target")
    for asset in (
        "/assets/desktop-reference-previews/WEB_UI_BACKGROUNDS.js",
        "/assets/desktop-reference-previews/web-ui-wallpaper-picker.js",
        "/assets/desktop-reference-previews/web-ui-wallpaper-picker.css",
    ):
        if asset not in page:
            raise SystemExit(f"{desktop}: missing wallpaper runtime asset {asset}")
    asset_path = ROOT / spec["wallpaper"].lstrip("/")
    if not asset_path.is_file():
        raise SystemExit(f"{desktop}: wallpaper asset does not exist: {spec['wallpaper']}")
    if spec["wallpaper"] not in page and spec["wallpaper"] not in picker:
        raise SystemExit(f"{desktop}: correct wallpaper is not referenced by page or picker")
    stale_session_copy = (
        "native Koronos disconnected",
        "native Koronos launch is not connected",
        "native Koronos provider is not connected",
        "not a native Koronos session",
        "native Koronos session not yet accepted",
    )
    if any(message in page.lower() for message in stale_session_copy):
        raise SystemExit(f"{desktop}: stale native-session error wording remains")
    if desktop not in mapping or desktop not in picker:
        raise SystemExit(f"{desktop}: mapping/picker has no edition-specific record")
    if desktop == "freewin11" and "freewin11-fluent-3840x2160" not in picker:
        raise SystemExit("FreeWin11 default wallpaper is not selected explicitly")
    if desktop == "octavian-aurora" and "octavian-aurora-brand" not in picker:
        raise SystemExit("Aurora edition wallpaper is not selected explicitly")
    if desktop == "octavian-marine" and "octavian-marine-brand" not in picker:
        raise SystemExit("Marine edition wallpaper is not selected explicitly")
    if spec["wallpaper"] not in page and spec["wallpaper"] not in picker:
        raise SystemExit(f"{desktop}: CSS background fallback is missing")

if "no native session claim" in picker.lower():
    raise SystemExit("wallpaper picker still displays the misleading 'no native session claim' message")
if "function apply(record,announce)" not in picker or "target.style.backgroundImage=" not in picker:
    raise SystemExit("wallpaper picker does not apply the selected image to the visible target")

gallery = (ROOT / "desktops/gallery.js").read_text(encoding="utf-8")
if 'preview:"/desktops/freewin11.html"' not in gallery:
    raise SystemExit("FreeWin11 desktop gallery destination is stale")
print("Edition wallpaper contract: PASS (FreeWin11, Octavian Aurora, Octavian Marine)")
