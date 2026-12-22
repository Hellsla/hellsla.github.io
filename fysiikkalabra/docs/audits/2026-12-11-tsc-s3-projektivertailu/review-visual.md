VERDICT: PASS

## Blocking
(none)

## Polish
- [Minor] .kr-chips: a chip's label has no `cursor`/state difference between "checked" and "focused and checked" other than the 3 px ring; it is visible (confirmed at 1280), so keep as is. No change needed.
- [Minor] .kr-filter-status: reserves 1.4 em of empty line without JS (status text is filled by script only). Harmless; could be hidden with `:empty{display:none}`.
- [Minor] Mission intro paragraph keeps hyphenation of "go-ing", "ro-bot" in a ~800 px column: existing house style, not new.
- [Minor] In the 1280/1440 px view the three cards of a mission fill about 810 px of the 1090 px content width and leave an empty right strip; same as before 75.S3, not caused by it.

## Checked
- Own Playwright run (chromium via scripts/_browser.launch) at 360, 390, 768, 1280, 1440 px, with JavaScript on and off: scrollWidth - innerWidth = 0 everywhere; chip labels 44 px high (touch target OK).
- Opened docs/audits/.../filter-b-390.png, filter-all-1280.png, and my own focus capture (1280, chip C checked and focused) and no-JS 390 capture (chip C clicked).
- No JS: the radio and :has() filter works (one mission shown after choosing C), the table is closed, the focus ring on the closed table summary is visible.
- Selected chip: white on rgb(1,33,105), contrast about 15:1. Focus ring is a 3 px outline offset 3 px, clearly visible.
- Card pictures: on top of the card, tinted background, centred, max 15 rem, nothing clipped; the pictures are consistent with the navy and pink palette. Alt text is on each picture (role=img, aria-label). Table rows on a phone are readable blocks with row labels (Mission, Research question), no sideways scroll.
- CSS and code read: scripts/jaksot.py (_projects, _pic), templates/projektit.js, end of templates/site.css.
- Not covered: I did not open each of the 12 card images individually at 390 px; the image content was approved in 75.C2.

## Scores
illustrations 4 · typography 4 · Finnish n/a (English page; text not changed) · accessibility 4
