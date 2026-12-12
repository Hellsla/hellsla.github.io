VERDICT: PASS
CONTENT-HASH: 50c0808159f42509

## Blocking
(none)

## Polish
- [Minor] Shared JS (not the template): in nm-um and um-mm the unit span beside the input shows upright "µm" (\text{µm}), while the task, question and solution show an italic \mu (\mu\text{m}) rendered slanted. Visible in the fi-easy 360 px capture (nm-um card); cause is the shared answer-unit span. Same-looking glyph would be consistent.
- [Minor] mg-g, nm-um etc. (fi/en/fi-easy): the "sata"/"miljoona" feedback texts say "Katso etuliitteiden kertoimet" without saying where; fine for the course page, but a link or table reference would help (for pedagogy).
- [Minor] Mixed units in tasks such as "Reaktioaika on 100 ms" (3 s.f.) display the answer "0,100 s"; trailing zeros are kept as the sig-fig rule says, which is correct typography, only checked that the span stays on one line at 360 px.
- [Minor] fi-easy heading "Etuliitteet" vs fi/en "Etuliitteet ja kymmenpotenssit" / "Prefixes and powers of ten": intended simplification, consistent within each language.

## Checked
- Rebuilt harness from current content; 20 random loads x 3 languages x six widths (360-1280), solutions open: no horizontal scroll, no clipped formula, no .katex-error, no raw placeholders in any variant (mm-m, m-km, nm-um, um-mm, ms-s, mg-g seen in all languages).
- Screenshots opened: fi 360 (um-mm card), fi 1280 (mm-m card), fi-easy 360 nm-um card (µm styling), feedback card fi (ms-s, same-number error) at 360.
- The longest rows ('Muunnos' with two equalities and conversions to µm) wrap at meaningful boundaries at 360 px without overflow.
- Thin space, decimal comma/point, upright units, LaTeX numbers with units in prose, question as own sentence, bold lead-ins: consistent across fi, en, fi-easy. No typos found.
