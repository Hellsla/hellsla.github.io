# Booklet cover illustrations and Canva trial: handover to the coordinator

Handover, 2026-12-06, from the teacher's own session "Laajennukset for Ruukkilab" (branch `claude/pensive-wright-xsd4ek`,
no pull request). The teacher asked for this to be transferred to the coordinator. Nothing here is on the site or in the
booklets: the covers below are mock-ups. This file is a report, not a queue item; the queue stays in `docs/tyojono.md`.

## 1. What exists

**Cover mock-ups, Finnish part 1 of every course FY1–FY8** (A5, the layout of `scripts/print_book.py` `FRONT_CSS` with one
change the teacher asked for, see 2):

| Course | Made with | Illustration | Where |
|---|---|---|---|
| FY1 | Canva | generated: graph with a fitted line, stopwatch, ruler, ball | Canva design `DAHc8HCetOc` |
| FY2 | Canva | generated: wind turbine, solar panel, light bulb | Canva design `DAHc8Ye5pcs` |
| FY4 | Canva | generated: cart on a ramp, spring scale, ball | Canva design `DAHc8aESh5U` |
| FY5 | Canva | generated: pendulum, sine wave, tuning fork | Canva design `DAHc8XsOy4w` |
| FY3 | drawn (SVG) | thermometer, beaker on a burner | `2026-12-06-vihkojen-kansikuvitus/FY3-kuvitus.svg` |
| FY6 | drawn (SVG) | battery, bulb, multimeter | `…/FY6-kuvitus.svg` |
| FY7 | drawn (SVG) | horseshoe magnet, coil, compass | `…/FY7-kuvitus.svg` |
| FY8 | drawn (SVG) | Bohr model of hydrogen, emitted photon, Balmer lines | `…/FY8-kuvitus.svg` |

Previews: `2026-12-06-vihkojen-kansikuvitus/fy1-fy2-fy4-fy5-canva.png` (Canva, small previews only) and
`…/fy3-fy6-fy7-fy8-piirretyt.png` (drawn). The drawn covers are rebuilt with
`node docs/audits/2026-12-06-vihkojen-kansikuvitus/covers.js <output folder>` (Playwright; writes PDF, PNG, HTML and the
SVG per course; it reads the site's fonts and logos from the repository and changes nothing in it).

**Ahjo poster in the Kiviruukin lukio brand** (navy `#012169`, pink `#FCA5C7`, Lato, the real Ahjo and school logos; text
from `jaksot/ahjo/jakso.json`): Canva design `DAHc8GBqlvk`, saved. An earlier off-brand version `DAHc8B7fSQ8` is to be
deleted by the teacher. Body text is not Work Sans: the Canva connector cannot change a font family.

The Canva designs are in the teacher's Canva account; the links are in the teacher's chat, not here (this repository is
public).

## 2. What the teacher said in this session (word for word)

- "what about the booklets? (these should be in ruukkilab colors)"
- "i would want the logo of ruukkilab be somewhere like in the original"
- "Kiviruukin lukio logo näyttää oudolta, liian löhellä" (the illustration was then made smaller and moved away from it)
- "Could you just lift these upwards?" with a picture circling the rule, the course code and part, the title, the chapter
  list and the illustration. They were lifted 55 px on the 794 px page (about 14,6 mm); the Ruukkilabra logo and the
  school logo stayed where `FRONT_CSS` puts them.
- "Ok tee nyt muut kurssit"
- "draw the rest witout canva" (after Canva's image quota ran out)
- "ok transfer this work to the coordinator"
- On Ahjo: "take these brandi materials into consideration, ahjo materials should follow these", then "save".

The teacher has seen every preview named in 1 in the chat. None of the above was said as an approval of a figure for the
booklets; the approvals are the answers in 3.

## 3. Decisions for the teacher (answered 2026-12-06, see below)

1. Are cover illustrations wanted in the real booklets (58 parts, `print_book.py`), or do the covers stay as they are?
2. If yes, one style for the series: redraw FY1, FY2, FY4 and FY5 as SVG like FY3, FY6, FY7 and FY8 (recommended: exact
   colours, transparent, usable by the script, no Canva needed), or keep the mix?
3. Does the lifted layout (the block 55 px ≈ 14,6 mm higher than now) go into `FRONT_CSS` for every cover?
4. One illustration per course on every part's cover, or a different one per part?
5. The physics of each drawing (FY7: the compass needle's copper end points at the magnet's green pole; FY8: Bohr model,
   Balmer lines at 410, 434, 486 and 656 nm in scale): the teacher approves figures as for any other figure.

**The teacher's answers, 2026-12-06, in the same session, word for word:** "1 yes, 2 yes, 3 yes, 4 one per part, 5 yes"
(to the five questions above, asked in this order in the chat).

What follows from them:

- 1 and 3: the real booklet covers get an illustration, and the lifted layout goes into `FRONT_CSS` for every cover.
- 2: one drawn SVG style for the whole series; the Canva-generated FY1, FY2, FY4 and FY5 illustrations are redrawn.
- 4: a different illustration on each part's cover. The published books have 29 parts per language (FY1 2, FY2 2, FY3–FY7
  4 each, FY8 5; `booklets/booklets.json`), so 29 drawings are needed; four exist. Each should show something from that
  part's own chapters. The drawings have no text, so the same file fits both languages. Told in the
  chat that this session assumed the English cover of each part uses the same drawing as the Finnish one, the teacher
  answered, word for word: "yes".
- 5: the four drawings that exist (FY3, FY6, FY7 and FY8, part 1) are approved by the teacher as drawn in commit 49fc39ed.
  The answer covers only these four: the 25 drawings still to be made have not been seen by the teacher.

## 4. What a worker would do

A shared change (`scripts/print_book.py`, and the SVG files under `assets/shared/`): alone, merged first (root `CLAUDE.md`
rule 3). Place each part's illustration on its front cover from an SVG file, apply the layout of decision 3, rebuild the
parts (`booklets/booklets.json` is shared), show the teacher every new drawing before the merge. The drawn SVGs use only
`#1a4b2e`, `#d76a10`, `#dfe6d5`, `#7d9a86` and the cover colour `#f7f3ec`; viewBox `0 0 220 180`.

Ready-to-paste queue item (Finnish), for the coordinator to add or drop:

> **16c. Vihkojen kansikuvitus (opettaja 2026-12-06 omassa istunnossaan; selvitys
> `docs/audits/2026-12-06-vihkojen-kansikuvitus.md`, opettajan vastaukset kohdassa 3).** Jaettu muutos
> (`scripts/print_book.py`, `assets/shared/`): yksin, yhdistetään ensin. Jokaisen osan etukanteen oma SVG-kuvitus (29 osaa,
> sama kuva fi- ja en-kannessa), kaikki samaa piirrostyyliä (FY1, FY2, FY4 ja FY5 piirretään uudelleen SVG:nä), sisältölohko
> 55 px ylemmäs, osat rakennetaan uudelleen. Valmiina ja hyväksyttynä FY3-, FY6-, FY7- ja FY8-osan 1 kuvat; muut 25 kuvaa
> opettajalle ennen yhdistämistä.

## 5. Also on this branch, a separate matter

Commit 962db278 adds `"mcp__Canva__*"` to `permissions.allow` in `.claude/settings.json` (teacher: "always allow canva, dont
want to click it all the time"). `.claude/` is a shared file: it needs its own pull request, alone, before it holds for
other sessions. Not opened; the teacher has not asked for one.

## 6. Limits of what was checked

- Canva covers were seen only as 424 × 600 px previews (the export host is blocked in cloud sessions); print resolution
  is not verified.
- The three Canva covers FY2, FY4 and FY5 do not have exactly `#f7f3ec` as their background: background removal needs paid
  Canva, so each page was matched to its generated image (`#f6f4e8`, `#f8f4ed`, `#faf8ed`). FY1's background is a generated
  image near `#f4f0e4`.
- Canva's image generation stopped with "quota exceeded" after four images; a FY3 image came out too yellow and is unused.
- Four unused copies named "A5 Finnish physics booklet cover" are left in the teacher's Canva; the connector cannot delete.
- Only Finnish part 1 covers exist. No English cover, no other part.
- The drawn covers were checked at 1120 × 1588 px: no text overlaps an illustration, every title fits on one line.
