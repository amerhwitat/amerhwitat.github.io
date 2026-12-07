# Reference-led desktop preview sources

The three JPEG files in this directory are original concept compositions produced for the website from the five supplied desktop reference images. They are 1600 × 900 visual artwork for gallery and dashboard use only.

| Output | Main reference material | Visual interpretation |
| --- | --- | --- |
| `chimera-aurora-glass-desktop.jpg` | `Aurora Wayland Desktop - boot background.jpg`, `Aurora-Wayland-Glass-Desktop.png(1).jpg`, and the dark-blue supplied reference | Aurora-navy glass desktop: translucent menu bar, left dock, terminal glass panel, theme palette. |
| `octavian-marine-desktop.jpg` | dark-teal supplied reference plus the cooler supplied composition | Ocean-glass desktop: right-side icons, settings panel, centered launcher, teal/cyan grading. |
| `linux-koronos-desktop.jpg` | warm supplied composition graded to slate, plus Aurora source structure | Engineering desktop: slate/cyan/amber terminal layout, system monitor, host-managed boundary note. |

All five supplied reference files were consulted for composition, palette, panel treatment, dock/taskbar geometry and icon rhythm:

- `I-kyN8gEPI_CDGk_nLPwa40wO2DVlqDrCRhYJtlK5ZM0Pt5SrhOT0WfGVrNZxdZ5xmYWeYruH74mM54e5zXIbKkN3h5dpCyge1as7iiLQuOA3BMiUdMb_U1Mrv4qcC-C_xTrgJrTOUVh49C8G4Ao85JIeMt_EvVL6_aNxW2hFp2VEDcl34IYx-L6A0hYUnJ4.jpg`
- `JmgHwX10-gm3zjJmnP4ouzHYtC0A2YzF6GuA8eCOvrIwM1BshoCBwPmPTOmQ9y6Q6nfJkrrbwT0jhzJ_RgpxJTIeyW3SwHLgW4i3eQm71zf2HznWW2A4NAuVmo3dgmZfq8HtBweiMJa1zHl7PMy4TerX6bafLzB_u6g7V-tSKRNsvAcsvE7njX-wBh6I6AtW.jpg`
- `Qf40NcoMsHyZtrmdpvN9-o9riTD1q61KWUfLOYdqYdWWB51zpqcXhw8J4iuHtlVEp5Ziegf9PHuGIw0MAD8s6d4CHxgXy_ueFffokNcdC2nM5lNjnUEalFnguFrXf42mD4S_c1c3lELO0U0Ql-0ScNQKf_Kh-lifuZQE2s1YIRhCGZyBDKOHKQNHbqkBubao.jpg`
- `Aurora Wayland Desktop - boot background.jpg`
- `Aurora-Wayland-Glass-Desktop.png(1).jpg`

These images are **concept artwork**, not boot traces, compositor evidence, input-stack evidence, installed-wallpaper evidence or production certification. Native Koronos GUI acceptance is tracked in the release dashboard; these browser captures are not that evidence.

## December 2026 desktop captures and sliced icon library

| Output | What it is | Provenance |
| --- | --- | --- |
| `chimera-aurora-shell-20261207.jpg` | Chromium capture of the shipped Chimera II OS Aurora shell with the new sliced application icons, dock, taskbar and wallpaper. | Captured from `desktop/aurora-shell/index.html` served locally on 2026-12-07. 1200 × 873 pixels. |
| `octavian-aurora-shell-20261207.jpg` | Chromium capture of the shipped OctavianOS Aurora shell with the same icon system. | Captured from `desktop/aurora-shell/index.html` served locally on 2026-12-07. 1200 × 873 pixels. |
| `sliced-icon-library.png` | Contact sheet of 60 unique app labels (100 tiles total, duplicates retained in the repos). | Sliced by `tools/assets/slice_desktop_icons.py`; OCR labels and box geometry are recorded in `desktop/aurora-shell/assets/icons/sliced/manifest.json`. |

The two icon source sheets are identified by SHA-256:

- `e96b2253-fb69-4f33-a675-aa245fa5a9f5.png` — `28d0203ccdbbcfddb52c5272d96a5ecad124cbe81f060edd7af2ab97e296f415` (50 labels)
- `4308a40a-64aa-403e-8eba-b586d1e911bf.png` — `a223d2e34fb83e2edc6f3e39421d334d0a115d9a72f8b370ff0b7eb6b4429c50` (50 labels)

Each sliced tile is 120 × 120 RGBA with rounded, feathered corners. The slicer refuses to run when a source hash does not match, and the repository test `tests/desktop/test_desktop_icon_assets.py` verifies every manifest hash, label, shipped reference and icon size.


## Supplied background images (30)

The 30 supplied images are published as web-sized 16:9 background assets under `backgrounds/` and `../webui-desktop-wallpapers/previews/`. Every image is available behind all three edition concepts; `primary_edition` in `BACKGROUNDS.json` records the first visual family it was associated with. Original filenames, source dimensions, byte sizes and SHA-256 digests are preserved in the manifest.

Open `/desktops/background-references.html` for the three-edition background picker. All eleven supplied attachments are represented: webui-03 through webui-06 and the byte-identical Duck-ai variants at ref-10/ref-11 were already present, and webui-07 through webui-11 were added in this update. The same 30 records are generated into `WEB_UI_BACKGROUNDS.js` and offered in the interactive Web UI pickers: Chimera-primary images on Aurora Glass and FreeWin11/FreeXP, Octavian-primary images on the Octavian shells, shared images on every surface, and all 30 on the LinuxKoronos concept because every record lists `linuxkoronos` in `used_by`. Generated defaults preserve the already-published Web UI wallpaper assignments. These images remain concept artwork; they do not change installed wallpapers or prove a native desktop session.
