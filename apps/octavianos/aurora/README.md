# Aurora Wayland Glass Desktop

Aurora's exact product name remains **Aurora Wayland Glass Desktop**. This directory contains a browser-based layout prototype for the macOS-inspired organization requested for the OctavianOS desktop. It is not the native Wayland compositor or the imported production Aurora implementation.

## Layout principles

- A slim global top menu/status bar.
- Glass-style windows and translucent surfaces.
- A centered dock for pinned/running applications.
- Finder-like file navigation and an application launcher.
- A clear distinction between application windows and the desktop background.
- Keyboard navigation, focus indicators, readable contrast, and a fallback wallpaper.

## Wallpaper

The prototype now uses the edition-owned, repository-hosted wallpaper `assets/octavian-octopus-aurora.svg` as its default background. It is loaded locally (no third-party image host required), scales with `cover`, and remains available offline. The shared wallpaper picker also offers the supplied concept backgrounds. The native compositor/session integration is still separate from this browser preview.

## Runtime status

Buttons demonstrate prototype interactions only. Native application launch, window management, compositor integration, and session readiness must be connected to OctavianOS userspace and verified before this desktop can be called production-ready.
