# Agile implementation backlog — desktop website

## Sprint 0 — truthful product boundaries (P0)
- Label browser previews as previews; never claim they are native OS sessions or live hardware snapshots.
- Remove stale “no native session claim” assumptions only when an authenticated native session protocol actually exists.
- Keep Pages build, runtime preview and OS boot acceptance as distinct statuses.

## Sprint 1 — desktop preview stability (P0)
- FreeWin11, Aurora and Marine layouts must fit SVGA 800×600 and common responsive viewports.
- Add independent horizontal/vertical scrolling to overflowing windows, desktop workspaces, panels and menus.
- Verify keyboard focus, click/double/triple-click, icon selection, context menus and taskbar behavior.
- Preserve existing wallpaper assets; no generated artwork in this sprint.

## Sprint 2 — assets and icons (P1)
- Validate icon manifest IDs, asset paths, pixel dimensions and SHA-256.
- Verify large/medium/small icon presentation without stretching or blurry raster upscaling.
- Ensure every app option has a corresponding icon or intentional fallback.
- Keep the source sprite/slice mapping auditable.

## Sprint 3 — native-session integration boundary (P1)
- Define authenticated session handshake, origin policy, capability negotiation and explicit user consent.
- Show a clear “preview” state when no native session is connected.
- Do not fabricate native runtime telemetry, process lists or screenshots.

## Sprint 4 — deployment and screenshots (P0)
- Run Pages validation and deploy workflow.
- Capture real browser screenshots from the deployed URLs at SVGA and desktop viewport sizes.
- Capture native desktop screenshots only from a real booted target with ISO SHA, firmware and session evidence.

Every deployment report must include commit SHA, Pages workflow result, deployed URL, screenshot viewport, and whether the screenshot is browser preview or native runtime.
