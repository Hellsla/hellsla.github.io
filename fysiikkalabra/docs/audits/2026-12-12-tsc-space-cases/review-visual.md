# Visual review: Space industry cases (390 and 1280 px)
No horizontal scroll (scrollWidth = innerWidth at both widths). Heading hierarchy fine: h2 per case, same style as neighbours.

## P0
- Varda (a): `$20\,^\circ\text{C}$` and `$100\,^\circ\text{C}$` render as RAW RED KaTeX error text ("20\,^\circ\text{C} to 100\,^\circ\text{C}") at 1280 (same source at 390). Fix: use `20\,^{\circ}\text{C}` / `100\,^{\circ}\text{C}` (or `20\,\text{°C}`), or whatever form other lessons use that renders; \circ after \, needs a base, `^\circ` with empty base fails under this renderer's strict mode. Re-check for red text.

## P1
- Varda prose: "enter the atmosphere at about 8 km/s (18,000 miles per hour...)" and Isar/ICEYE prose "under 100 kg", "1000 kg" are plain text; project rule is units in LaTeX, also in prose (Major in new text). Fix: `$8\,\text{km/s}$`, `$100\,\text{kg}$`, `$1000\,\text{kg}$`; "18,000 miles per hour" is a quote, may stay. Also "8 / km/s" breaks across lines at 1280 because of the plain space; math fixes this.
- Source line for SpaceX: "22 December 2015" vs body "21 December 2015 (US time)": intended (UTC date of article) but reads as a contradiction; add "(article dated)" or use "Space.com, ... , published 22 December 2015".

## P2
- Hyphenation splits "SES-10" ("SES-/10") and "trade-/off", "satel-/lite" via CSS hyphens; wrap SES-10 with a non-breaking hyphen (U+2011) or `white-space:nowrap`.
- Link list at 390: when a link wraps ("ICEYE: press release... / ICEYE-X1 (2018)", "Space.com: SpaceX lands an orbital / rocket (2015)") the bullet sits on the last line instead of the first (first line sits above the bullet). Likely list-item/link inline layout; compare "Programme pages" list; if same, it is a site-wide quirk, otherwise shorten titles to one line.
- SpinLaunch source: "a company statement, read 2026-12-12. Status checked 2026-12-12." redundant; drop "read 2026-12-12".
- Style: straight quotes 'ICEYE Launches...' inside the Source lines; typographic quotes are nicer. "Status checked 2026-12-12." ISO date vs "12 January 2018" elsewhere: pick one format ("12 December 2026").
- Source lines are same size/colour as body; a small muted style would separate facts from questions (optional).
No typos found otherwise; (a)/(b) paragraphs readable, no raw $ outside the Varda error.
