# Episode 8 "Rev A" — photo list

Draft: `post.md` (same folder). This file is excluded from the Jekyll build in `_config.yml`. Gaps are marked `<!-- PHOTO: … -->` or `<!-- YOUR WORDS / CHECK -->` in the draft.
All assets were exported from `private/photos/*.HEIC` with `sips -s format jpeg -Z 1400` (keeps rotation).

## In the draft ✅

| Section | Asset | Source |
|---|---|---|
| Opening hook | `field-camp.jpg` | IMG_3495 (29 Nov, Limpopo) |
| Why a real board | `ground-split.svg` (real Rev A layout, hatched/solid planes) | `_tools/gnd_split_svg.py` on `daisy@aeb49e3:pcb/tone_trixter.kicad_pcb` |
| Then it played | `snr-journey.svg` (Ep 6 chart + Rev A bar) | `_tools/snr_journey.py` |
| Enclosure first | `enclosure-template-dremel.jpg` | IMG_3329 (22 Nov) |
| Enclosure first | `enclosure-rear-wall.jpg` | IMG_3331 |
| Enclosure first | `enclosure-oled-cable.jpg` | IMG_3333 |
| Enclosure first | `usb-panel-lead.jpg` | IMG_3327 |
| Factory | `placement-render.png` | `docs/manufacture/2026-11-05_mainboard-revA_5pcs/placement-confirmation.png` |
| Factory | `fuse-mismatch.png` | same folder, `jlc-F1-pkg-mismatch.png` |
| Zero power | `boards-arrived-top.jpg` / `-bottom.jpg` | IMG_3291 / IMG_3292 (17 Nov) |
| Zero power | `bench-bringup.jpg` | IMG_3296 (18 Nov) |
| SD card | `sot23-tape.jpg` | `1795719568639.jpg` |
| Then it played | `bench-playing.jpg` | IMG_3308 (20 Nov) |
| Then it played | `enclosure-board-in.jpg` | IMG_3335 |
| Then it played | `enclosure-lid-on.jpg` | IMG_3337 |
| Then it played | `enclosure-rear-plugged.jpg` | IMG_3338 |
| Out in the bush | `field-table.jpg` | IMG_3496 |
| Out in the bush | `field-lettered.jpg` | IMG_3498 |

## Still to shoot 📷 (staging on board #1 or #2 is fine)
1. **D3 close-up** — empty SMA pads + the lifted TVS beside them, cathode band visible. *Must-have:* it's the climax.
2. **SD power-switch bodge** on board #2 (the P-FET by J10, the cut via). *Must-have* for the SD section.
3. **K3599 jack + tip jumper** close-up (board #2 underside). Nice-to-have; IMG_3298 shows the jack but not the jumper.
4. Audio (optional): ~10 s idle + a few strums, or a clip from the field test → MP3 256k.

## Spare (not used)
- IMG_3297, 3307, 3309 (bench variants of the ones used) · 3328, 3330 (template/Dremel variants) · 3332, 3334, 3336 (enclosure variants) · 3497 (field variant). Swap in if you prefer them.
- IMG_3293/3294/3295 (crimping JST leads): could go in the enclosure section if you want a "hand-finished" beat.
- IMG_3341/3342/3343 (dark boot-screen shots): superseded by IMG_3337.
- Rev B renders: save for the Rev B episode.

## Before publishing
- Fill the `YOUR WORDS` field-test paragraphs + the `CHECK` note; set `date:`.
- Make `/assets/og/og-episode-8.jpg` (1200×630) from `field-camp.jpg`.
- Move `post.md` + `assets/` to `blog/_episodes/2026-12-rev-a/`, delete the `<!-- -->` notes.
- Confirm the costs ($204 / ~$50 a board) are OK to publish. The camp isn't named; keep it that way unless you want to.
