#!/usr/bin/env python3
"""Validate the three-edition desktop gallery, artwork, routes and host boundary."""
from pathlib import Path
import hashlib
import json
import re
import struct

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "desktops/gallery.js"
PAGE = ROOT / "desktops/index.html"
text = SOURCE.read_text(encoding="utf-8")
html = PAGE.read_text(encoding="utf-8")
hub = (ROOT / "apps/os-desktop-hub/index.html").read_text(encoding="utf-8")
ecosystem = (ROOT / "desktop-ecosystem.html").read_text(encoding="utf-8")
showcase = (ROOT / "apps/desktop-showcase/index.html").read_text(encoding="utf-8")
homepage = (ROOT / "index.html").read_text(encoding="utf-8")
homepage_section = re.search(r'<section class="desktop-showcase".*?</section>', homepage, re.S)
if not homepage_section:
    raise SystemExit("homepage desktop showcase section is missing")
homepage_grid = re.search(r'<div class="showcase-grid">(.*?)</div>\s*<p class="showcase-note">', homepage_section.group(0), re.S)
if not homepage_grid:
    raise SystemExit("homepage desktop showcase grid is not closed after its note")
homepage_cards = re.findall(r'<article class="showcase-card(?:\s+[^"]*)?"', homepage_grid.group(1))
if len(homepage_cards) != 6:
    raise SystemExit(f"homepage must place all six desktop cards inside one responsive grid; found {len(homepage_cards)}")
for asset in (
    "/assets/webui-desktop-wallpapers/previews/webui-03.jpg",
    "/assets/desktop-reference-previews/backgrounds/user-06-blue-sea-waves.webp",
    "/assets/desktop-reference-previews/backgrounds/user-01-retro-glitch.webp",
    "/assets/desktop-reference-previews/backgrounds/user-07-chimera-desktop-concept.webp",
    "/assets/webui-desktop-wallpapers/previews/webui-03.jpg",
    "/assets/desktop-reference-previews/backgrounds/user-04-blue-lake-sunrise.webp",
):
    if not (ROOT / asset.lstrip("/")).is_file() or asset not in homepage:
        raise SystemExit(f"homepage desktop showcase artwork is missing: {asset}")
if "Koronos native GUI · not yet verified" not in homepage:
    raise SystemExit("homepage must distinguish desktop previews from native GUI acceptance")
for surface in (
    "desktops/freewin11.html",
    "desktops/freexp.html",
    "apps/octavianos/aurora/index.html",
    "apps/octavianos/marine/index.html",
    "apps/chimera-ii-os/web/desktop_experiences.html",
):
    surface_text = (ROOT / surface).read_text(encoding="utf-8")
    if "/assets/desktop-reference-previews/desktop-tactile-controls.css" not in surface_text:
        raise SystemExit(f"shared tactile controls stylesheet is not linked by {surface}")
if not (ROOT / "assets/desktop-reference-previews/desktop-tactile-controls.css").is_file():
    raise SystemExit("shared tactile controls stylesheet is missing")
dashboard = (ROOT / "apps/chimera-ii-os/web/release-closure-dashboard.html").read_text(encoding="utf-8")
ids = re.findall(r'\{id:"([^"]+)"', text)
if len(ids) < 48:
    raise SystemExit(f"desktop gallery is incomplete: expected at least 48 profiles, found {len(ids)}")
if len(ids) != len(set(ids)):
    raise SystemExit("desktop gallery contains duplicate profile IDs")

required = {
    "chimera-aurora", "chimera-marine", "octavian-aurora", "octavian-marine",
    "linux-gnome", "linux-kde", "linux-xfce", "linux-ukui", "linux-trinity",
    "linux-sway", "linux-i3", "linux-hyprland", "linux-openbox", "linux-icewm",
    "linux-fluxbox", "linux-posix", "windows-modern", "macos-inspired",
    "octavian-aurora-wayland", "retro-desktop", "linuxkoronos-host-desktop",
    "chimera-aurora-reference-preview", "octavian-marine-reference-preview",
    "linuxkoronos-reference-preview",
}
missing = sorted(required - set(ids))
if missing:
    raise SystemExit("desktop gallery is missing registered profiles: " + ", ".join(missing))

def local_target(value: str) -> Path:
    value = value.split("#", 1)[0].split("?", 1)[0]
    target = ROOT / value.lstrip("/")
    return target / "index.html" if target.is_dir() else target

art = re.findall(r'art:"([^"]+)"', text)
previews = re.findall(r'preview:"([^"]+)"', text)
missing_art = sorted({value for value in art if not local_target(value).is_file()})
missing_previews = sorted({value for value in previews if not local_target(value).is_file()})
if missing_art:
    raise SystemExit("desktop gallery artwork is missing: " + ", ".join(missing_art))
if missing_previews:
    raise SystemExit("desktop gallery preview route is missing: " + ", ".join(missing_previews))

counts = {
    key: len(re.findall(r'\{id:"[^"]+",os:"' + key + r'"', text))
    for key in ("chimera", "octavian", "linuxkoronos")
}
if min(counts.values()) < 1:
    raise SystemExit(f"unexpected project edition profile counts: {counts}")
if 'data-os="linuxkoronos"' not in html or "Three project editions" not in html:
    raise SystemExit("desktop gallery is missing the LinuxKoronos host filter or three-edition heading")
if "Host-managed desktop" not in html or "existing Linux desktop session remains in control" not in html:
    raise SystemExit("LinuxKoronos host boundary must be explicit; do not claim a bundled shell")
if "LinuxKoronos · Hosted runtime" not in hub or "LinuxKoronos Host Runtime" not in ecosystem:
    raise SystemExit("secondary desktop launchpads are missing the LinuxKoronos host-runtime boundary")
if "id:'linuxkoronos'" not in showcase or "Hosted runtime adapter" not in showcase:
    raise SystemExit("interactive desktop showcase is missing its LinuxKoronos host profile")
disposition = (ROOT / "apps/chimera-ii-os/web/final-release-disposition.html").read_text(encoding="utf-8")
if "Reference-led desktop concept artwork" not in html:
    raise SystemExit("desktop gallery is missing the reference-led concept artwork section")
remaining_rows = (
    "Real architecture context switching", "Outstanding",
    "Timer-driven preemption", "Outstanding",
    "AP startup and SMP", "Outstanding",
    "Resident, kernel-owned PID 1", "Outstanding",
    "Persistent VFS and storage", "Outstanding",
    "Installer/recovery transactions", "Outstanding",
    "Windows-compatible runtime", "Outstanding",
    "Full tested source parity", "Outstanding",
    "Six-case production acceptance", "Not passed",
    "Production-certified Chimera ISO", "Not published",
)
if "Remaining implementation and release gates" not in dashboard or any(row not in dashboard for row in remaining_rows):
    raise SystemExit("release dashboard is missing the supplied remaining implementation and release gates")
if "Repository status updates are published" not in dashboard or "Successful hosted CI and firmware probes are not substitutes" not in dashboard:
    raise SystemExit("remaining-gates status is missing the final disposition")
if "PRODUCTION RELEASE BLOCKED" not in disposition or "Remaining implementation and release gates" not in disposition:
    raise SystemExit("authoritative final disposition must remain blocked and linked to the remaining gates")
if "Final execution ledger" in dashboard or "Final execution ledger" in disposition:
    raise SystemExit("stale final execution ledger must not remain")
for asset in (
    "aurora-glass-3840x2160.svg",
    "marine-blue-3840x2160.svg",
    "freexp-hills-3840x2160.svg",
    "freewin11-fluent-3840x2160.svg",
    "octavian-octopus-aurora.svg",
    "marine-desktop.svg",
):
    if asset not in html:
        raise SystemExit(f"artwork-led desktop showcase is missing {asset}")
for asset in (
    "chimera-aurora-glass-desktop.jpg",
    "octavian-marine-desktop.jpg",
    "linux-koronos-desktop.jpg",
    "SOURCES.md",
):
    if not (ROOT / "assets/desktop-reference-previews" / asset).is_file():
        raise SystemExit(f"reference-led desktop preview asset is missing: {asset}")
for needle, label in (
    ("Reference-led concept artwork", "interactive desktop showcase"),
    ("Reference-led desktop artwork", "desktop hub"),
    ("Reference-led desktop concept artwork", "desktop gallery"),
    ("Reference-led desktop previews are concept artwork", "desktop ecosystem page"),
):
    if needle not in (ROOT / "apps/desktop-showcase/index.html").read_text(encoding="utf-8") and label == "interactive desktop showcase":
        raise SystemExit(f"{label} is missing the reference artwork section")
    if needle not in (ROOT / "apps/os-desktop-hub/index.html").read_text(encoding="utf-8") and label == "desktop hub":
        raise SystemExit(f"{label} is missing the reference artwork section")
    if needle not in html and label == "desktop gallery":
        raise SystemExit(f"{label} is missing the reference artwork section")
    if needle not in (ROOT / "desktop-ecosystem.html").read_text(encoding="utf-8") and label == "desktop ecosystem page":
        raise SystemExit(f"{label} is missing the reference artwork note")
if len(re.findall(r'class="desktop-card(?:\s+[^\"]*)?"', html)) != 7:
    raise SystemExit("expected six visual desktop showcases and one LinuxKoronos host adapter card")
bg_manifest_path = ROOT / "assets/desktop-reference-previews/BACKGROUNDS.json"
if not bg_manifest_path.is_file():
    raise SystemExit("desktop background manifest is missing")
bg_manifest = json.loads(bg_manifest_path.read_text(encoding="utf-8"))
if bg_manifest.get("asset_count") != 30 or len(bg_manifest.get("images", [])) != 30:
    raise SystemExit("desktop background manifest must contain all 30 supplied images")
for record in bg_manifest["images"]:
    target = ROOT / record["asset"].lstrip("/")
    if not target.is_file():
        raise SystemExit(f"supplied background asset is missing: {record['asset']}")
    if len(record.get("source_sha256", "")) != 64:
        raise SystemExit(f"supplied background SHA-256 is missing: {record['id']}")
for rel, needle in (
    ("desktops/background-references.html", "30 supplied images"),
    ("desktops/index.html", "background-references.html"),
    ("apps/os-desktop-hub/index.html", "background-references.html"),
    ("apps/desktop-showcase/index.html", "background-references.html"),
    ("desktop-ecosystem.html", "background-references.html"),
    ("apps/chimera-ii-os/web/release-closure-dashboard.html", "background-references.html"),
    ("apps/chimera-ii-os/web/final-release-disposition.html", "background-references.html"),
):
    if needle not in (ROOT / rel).read_text(encoding="utf-8"):
        raise SystemExit(f"three-edition background reference link is missing: {rel}")
webui_manifest_path = ROOT / "assets/webui-desktop-wallpapers/MANIFEST.json"
if not webui_manifest_path.is_file():
    raise SystemExit("Web UI wallpaper manifest is missing")
webui_manifest = json.loads(webui_manifest_path.read_text(encoding="utf-8"))
if webui_manifest.get("asset_count") != 11 or len(webui_manifest.get("images", [])) != 11:
    raise SystemExit("Web UI wallpaper manifest must contain all eleven supplied images")
if not webui_manifest.get("concept_only"):
    raise SystemExit("Web UI wallpapers must remain concept-only")
expected_webui_digests = {
    "webui-01": "bae117b30b119ffbb2df786c68fe47e4a475e9eebb2fe52e927d3fa772a74a35",
    "webui-02": "24d832de2a8d190acddefbd5ece219aa7eebdd744017a1d10b50e7c5fdb50c22",
    "webui-03": "5bd9369a99246d348685f179df7152fdead7e5e7dcc19e48650bd228ebdf9cd0",
    "webui-04": "10e8be09c313bf4c8b4db3c9aebc1aee7c9e2ee2e19074960e2099b866303d25",
    "webui-05": "fffdb69a93b2cbc4f1cec28b1f725e2fb39463cbbd9b9db0503a1b1f690a9c8d",
    "webui-06": "74de519921e1c0fa32e3f63fd1afa2c57797214daa1949bd4d61c649548cf7b5",
    "webui-07": "1c7558adb9bae47b4ebdfc6bd6a759a9fc6f8225fe85b18d829d27170f7bb466",
    "webui-08": "1145e1b30515fbb1c7272e12dc90fce37b1e761d19d7f6722fbac46dc2f05c24",
    "webui-09": "554e95fe01cbde3b1335c69c47f47ef0e7031f9c57446dfabaf556b8068bb549",
    "webui-10": "03199b3507ce2bce6f106cd8356123148a064211c1397fe62f9a38bc01dee01f",
    "webui-11": "11ac569e3b1cea232c9c6fd35f33f083693eaef83b5f9020f8433fb35c01532a",
}
for record in webui_manifest["images"]:
    for key in ("asset", "source_asset"):
        target = ROOT / record[key].lstrip("/")
        if not target.is_file():
            raise SystemExit(f"Web UI wallpaper asset is missing: {record[key]}")
    if record.get("source_sha256") != expected_webui_digests.get(record["id"]):
        raise SystemExit(f"Web UI wallpaper SHA-256 changed: {record['id']}")
webui_usage = (
    "desktops/background-references.html",
    "apps/chimera-ii-os/web/desktop_experiences.html",
    "apps/chimera-ii-os/web/desktop_experiences.css",
    "apps/chimera-ii-os/web/desktop_experiences.js",
    "apps/chimera-ii-os/web/desktop_switcher.html",
    "desktops/freewin11.html",
    "desktops/freexp.html",
    "desktops/index.html",
    "apps/chimera-ii-os/web/release-closure-dashboard.html",
    "apps/chimera-ii-os/web/final-release-disposition.html",
)
for rel_usage in webui_usage:
    usage_text = (ROOT / rel_usage).read_text(encoding="utf-8")
    if rel_usage == "apps/chimera-ii-os/web/desktop_experiences.css":
        if "var(--wallpaper)" not in usage_text:
            raise SystemExit("desktop experience CSS is missing its runtime wallpaper variable")
    elif rel_usage == "apps/chimera-ii-os/web/desktop_experiences.js":
        if "BACKGROUND_DATA.forDesktop" not in usage_text:
            raise SystemExit("desktop experience runtime is not selecting edition-specific wallpaper records")
    elif "/assets/desktop-reference-previews/WEB_UI_BACKGROUNDS.js" not in usage_text and "/assets/webui-desktop-wallpapers/" not in usage_text:
        raise SystemExit(f"Web UI wallpaper runtime/provenance is not wired into {rel_usage}")
webui_map_path = ROOT / "assets/desktop-reference-previews/WEB_UI_BACKGROUNDS.js"
if not webui_map_path.is_file():
    raise SystemExit("Web UI background mapping is missing")
webui_map = webui_map_path.read_text(encoding="utf-8")
if "PRODUCTION RELEASE BLOCKED" not in webui_map or "concept_only" not in webui_map:
    raise SystemExit("Web UI background mapping lost its concept/release boundary")
for record in bg_manifest["images"]:
    if '"' + record["id"] + '"' not in webui_map:
        raise SystemExit(f"Web UI background mapping is missing record: {record['id']}")
for rel_surface, desktop_id in (
    ("apps/chimera-ii-os/web/desktop_experiences.html", "aurora"),
    ("desktops/freewin11.html", "freewin11"),
    ("desktops/freexp.html", "freexp"),
    ("apps/octavianos/aurora/index.html", "octavian-aurora"),
    ("apps/octavianos/marine/index.html", "octavian-marine"),
):
    surface_text = (ROOT / rel_surface).read_text(encoding="utf-8")
    if 'data-webui-desktop="' + desktop_id + '"' not in surface_text:
        raise SystemExit(f"Web UI desktop mapping attribute is missing: {rel_surface}")
    if "/assets/desktop-reference-previews/WEB_UI_BACKGROUNDS.js" not in surface_text:
        raise SystemExit(f"Web UI background mapping script is missing: {rel_surface}")
    if rel_surface != "apps/chimera-ii-os/web/desktop_experiences.html" and (
        "/assets/desktop-reference-previews/web-ui-wallpaper-picker.js" not in surface_text
        or "/assets/desktop-reference-previews/web-ui-wallpaper-picker.css" not in surface_text
    ):
        raise SystemExit(f"Web UI background picker is missing: {rel_surface}")
if "PRODUCTION RELEASE BLOCKED" not in disposition:
    raise SystemExit("authoritative release disposition changed while adding background references")
icon_assets = (
    "assets/desktop-icons/ICON_MAP.json",
    "assets/desktop-icons/beveled/BEVELED_MANIFEST.json",
    "assets/desktop-icons/SOURCES.md",
    "assets/desktop-icons/default-desktop-icon-a.png",
    "assets/desktop-icons/default-desktop-icon-b.png",
    "assets/desktop-icons/sources/e96b2253-fb69-4f33-a675-aa245fa5a9f5.png",
    "assets/desktop-icons/sources/4308a40a-64aa-403e-8eba-b586d1e911bf.png",
)
for rel_asset in icon_assets:
    if not (ROOT / rel_asset).is_file():
        raise SystemExit(f"sliced desktop icon asset is missing: {rel_asset}")
if not (ROOT / "scripts/build_beveled_desktop_icons.sh").is_file():
    raise SystemExit("deterministic beveled icon build script is missing")
icon_sources = (ROOT / "assets/desktop-icons/SOURCES.md").read_text(encoding="utf-8")
for digest in (
    "28d0203ccdbbcfddb52c5272d96a5ecad124cbe81f060edd7af2ab97e296f415",
    "a223d2e34fb83e2edc6f3e39421d334d0a115d9a72f8b370ff0b7eb6b4429c50",
):
    if digest not in icon_sources:
        raise SystemExit("sliced icon provenance is missing an original SHA-256")
if "not runtime evidence" not in icon_sources or "96 × 96" not in icon_sources:
    raise SystemExit("sliced icon provenance must state the concept-only boundary and crop geometry")
if "Derived beveled cells" not in icon_sources or "concept UI artwork only" not in icon_sources:
    raise SystemExit("sliced icon provenance must document the derived beveled set boundary")


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def png_dimensions(path: Path) -> tuple[int, int]:
    header = path.read_bytes()[:24]
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
        raise SystemExit(f"invalid PNG header: {path}")
    return struct.unpack(">II", header[16:24])


beveled_path = ROOT / "assets/desktop-icons/beveled/BEVELED_MANIFEST.json"
beveled_manifest = json.loads(beveled_path.read_text(encoding="utf-8"))
if beveled_manifest.get("schema") != "chimera-octavian-beveled-icon-set/v1":
    raise SystemExit("unexpected beveled icon manifest schema")
if not beveled_manifest.get("concept_only"):
    raise SystemExit("beveled icon set must remain concept-only")
if beveled_manifest.get("asset_count") != 100 or len(beveled_manifest.get("records", [])) != 100:
    raise SystemExit("beveled icon manifest must contain all 100 derived assets")
if beveled_manifest.get("source_set") != "/assets/desktop-icons/slices/":
    raise SystemExit("beveled icon manifest must name the source slice set")
if beveled_manifest.get("derived_set") != "/assets/desktop-icons/beveled/":
    raise SystemExit("beveled icon manifest must name the published derived set")
geometry = beveled_manifest.get("geometry", {})
if geometry.get("size") != "96x96" or geometry.get("corner_radius_px") != 20:
    raise SystemExit("beveled icon geometry must be 96x96 with a 20px corner radius")
if "dark outer ring" not in geometry.get("bevel", "") or "light inner ring" not in geometry.get("bevel", ""):
    raise SystemExit("beveled icon manifest must describe the light/dark bevel ring")
generation = beveled_manifest.get("generation", {})
if "deterministic ImageMagick" not in generation.get("method", "") or "no AI or random input" not in generation.get("method", ""):
    raise SystemExit("beveled icons must be generated deterministically without AI or random input")
if "roundrectangle 0,0 95,95 20,20" not in generation.get("command", ""):
    raise SystemExit("beveled icon manifest must record the 20px rounded-corner command")

source_root = ROOT / "assets/desktop-icons/slices"
derived_root = ROOT / "assets/desktop-icons/beveled"
source_files = {path.as_posix() for path in source_root.glob("sheet-*/*.png")}
derived_files = {path.as_posix() for path in derived_root.glob("sheet-*/*.png")}
if len(source_files) != 100 or len(derived_files) != 100:
    raise SystemExit("expected exactly 100 source slices and 100 derived icons on disk")
seen_sources: set[str] = set()
seen_derived: set[str] = set()
by_derived: dict[str, dict] = {}
for record in beveled_manifest["records"]:
    for key in ("id", "source_asset", "derived_asset", "source_sha256", "derived_sha256"):
        if not record.get(key):
            raise SystemExit(f"beveled icon record is missing {key}")
    source_asset = record["source_asset"]
    derived_asset = record["derived_asset"]
    if not source_asset.startswith("/assets/desktop-icons/slices/sheet-"):
        raise SystemExit(f"unexpected beveled source asset: {source_asset}")
    if not derived_asset.startswith("/assets/desktop-icons/beveled/sheet-"):
        raise SystemExit(f"unexpected beveled derived asset: {derived_asset}")
    expected_derived = "/assets/desktop-icons/beveled/" + source_asset[len("/assets/desktop-icons/slices/"):]
    if derived_asset != expected_derived:
        raise SystemExit(f"beveled asset does not mirror its source: {record['id']}")
    source = ROOT / source_asset.lstrip("/")
    derived = ROOT / derived_asset.lstrip("/")
    if not source.is_file() or not derived.is_file():
        raise SystemExit(f"beveled icon record references a missing file: {record['id']}")
    if sha256_file(source) != record["source_sha256"]:
        raise SystemExit(f"source slice SHA-256 changed: {record['id']}")
    if sha256_file(derived) != record["derived_sha256"]:
        raise SystemExit(f"derived icon SHA-256 changed: {record['id']}")
    if png_dimensions(source) != (96, 96) or png_dimensions(derived) != (96, 96):
        raise SystemExit(f"beveled icon record is not 96x96: {record['id']}")
    seen_sources.add(source.as_posix())
    seen_derived.add(derived.as_posix())
    by_derived[derived_asset] = record
if seen_sources != source_files or seen_derived != derived_files:
    raise SystemExit("beveled manifest must account for every source slice and derived icon")
if len({record["id"] for record in beveled_manifest["records"]}) != 100:
    raise SystemExit("beveled icon record IDs must be unique")

icon_map = json.loads((ROOT / "assets/desktop-icons/ICON_MAP.json").read_text(encoding="utf-8"))
if not icon_map.get("concept_only"):
    raise SystemExit("sliced icon map must remain concept-only")
if icon_map.get("source_slice_set") != "/assets/desktop-icons/slices/":
    raise SystemExit("sliced icon map lost its source-slice provenance")
if icon_map.get("derived_set") != "/assets/desktop-icons/beveled/":
    raise SystemExit("sliced icon map must point to the beveled set")
catalog_manifest = json.loads((ROOT / "assets/icons/chimera-octavian/manifest.json").read_text(encoding="utf-8"))
expected_icons = len(catalog_manifest["apps"])
if icon_map.get("mapped_icon_count") != expected_icons or len(icon_map.get("icons", {})) != expected_icons:
    raise SystemExit(f"sliced icon map must cover all {expected_icons} catalog icons")
if catalog_manifest.get("source_slice_set") != "/assets/desktop-icons/slices/":
    raise SystemExit("catalog manifest lost its source-slice provenance")
if catalog_manifest.get("derived_set") != "/assets/desktop-icons/beveled/":
    raise SystemExit("catalog manifest must point to the beveled set")
for app in catalog_manifest["apps"]:
    image_source = app.get("image_source", "")
    source_slice = app.get("source_slice", "")
    if not image_source.startswith("/assets/desktop-icons/beveled/"):
        raise SystemExit(f"catalog manifest app uses a non-beveled image: {app.get('id')}")
    if not source_slice.startswith("/assets/desktop-icons/slices/"):
        raise SystemExit(f"catalog manifest app lost source provenance: {app.get('id')}")
    mapped = icon_map["icons"].get(app["id"])
    if not mapped or mapped.get("asset") != image_source or mapped.get("source_asset") != source_slice:
        raise SystemExit(f"catalog manifest and icon map disagree for {app['id']}")
for record in icon_map["icons"].values():
    asset = record.get("asset", "")
    source_asset = record.get("source_asset", "")
    if not asset.startswith("/assets/desktop-icons/beveled/"):
        raise SystemExit(f"icon map contains a non-beveled asset: {asset}")
    if not source_asset.startswith("/assets/desktop-icons/slices/"):
        raise SystemExit(f"icon map is missing source-slice provenance: {source_asset}")
    if not (ROOT / asset.lstrip("/")).is_file():
        raise SystemExit(f"beveled icon asset is missing: {asset}")
    beveled_record = by_derived.get(asset)
    if not beveled_record or beveled_record["source_asset"] != source_asset:
        raise SystemExit(f"icon map asset is not in the beveled manifest: {asset}")
catalog_svg = (ROOT / "assets/icons/chimera-octavian/catalog.svg").read_text(encoding="utf-8")
beveled_refs = catalog_svg.count('<image href="/assets/desktop-icons/beveled/')
if beveled_refs < expected_icons:
    raise SystemExit(f"catalog sprite has only {beveled_refs} beveled icon references; expected {expected_icons}")
if '<image href="/assets/desktop-icons/slices/' in catalog_svg:
    raise SystemExit("catalog sprite must render beveled cells, not source slices")
if "/assets/desktop-icons/beveled/BEVELED_MANIFEST.json" not in catalog_svg:
    raise SystemExit("catalog sprite must retain beveled provenance")
if "default-desktop-icon-a.png" in catalog_svg or "default-desktop-icon-b.png" in catalog_svg:
    raise SystemExit("catalog sprite must use beveled cells, not representative full-sheet aliases")
icon_usage = (
    "desktops/gallery.js",
    "desktops/index.html",
    "apps/chimera-ii-os/web/desktop_experiences.html",
    "apps/chimera-ii-os/web/desktop_experiences.css",
    "desktops/freewin11.html",
    "desktops/freexp.html",
    "apps/chimera-ii-os/web/release-closure-dashboard.html",
    "apps/chimera-ii-os/web/final-release-disposition.html",
)
rendered_source = re.compile(r'(?:src|href)\s*=\s*["\']/assets/desktop-icons/slices/')
css_source = re.compile(r'url\(\s*["\']?/assets/desktop-icons/slices/')
for rel_usage in icon_usage:
    usage_text = (ROOT / rel_usage).read_text(encoding="utf-8")
    sprite_surfaces = {
        "apps/chimera-ii-os/web/desktop_experiences.html",
        "desktops/freewin11.html",
        "desktops/freexp.html",
    }
    if rel_usage in sprite_surfaces:
        if "catalog.svg#app-" not in usage_text:
            raise SystemExit(f"shared beveled icon sprite is not used in {rel_usage}")
    elif "/assets/desktop-icons/beveled/" not in usage_text:
        raise SystemExit(f"beveled icons are not used in {rel_usage}")
    if rendered_source.search(usage_text) or css_source.search(usage_text):
        raise SystemExit(f"source slices are still rendered in {rel_usage}")
    if "Attached concept desktop icon" in usage_text or "Concept A" in usage_text or "Concept B" in usage_text:
        raise SystemExit(f"stale concept placeholder remains in {rel_usage}")
if "PRODUCTION RELEASE BLOCKED" not in disposition or "Not published" not in dashboard:
    raise SystemExit("authoritative blocked disposition changed while beveling attached icons")
print(
    f"PASS: {len(ids)} profiles ({counts['chimera']} Chimera II OS, "
    f"{counts['octavian']} OctavianOS, {counts['linuxkoronos']} LinuxKoronos host); "
    "all local artwork and preview routes resolve."
)
