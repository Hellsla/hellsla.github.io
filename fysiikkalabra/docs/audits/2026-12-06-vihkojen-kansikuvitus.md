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
booklets; what goes into `print_book.py` still needs the teacher's decision (3).

## 3. Open decisions for the teacher

1. Are cover illustrations wanted in the real booklets (58 parts, `print_book.py`), or do the covers stay as they are?
2. If yes, one style for the series: redraw FY1, FY2, FY4 and FY5 as SVG like FY3, FY6, FY7 and FY8 (recommended: exact
   colours, transparent, usable by the script, no Canva needed), or keep the mix?
3. Does the lifted layout (the block 55 px ≈ 14,6 mm higher than now) go into `FRONT_CSS` for every cover?
4. One illustration per course on every part's cover, or a different one per part?
5. The physics of each drawing (FY7: the compass needle's copper end points at the magnet's green pole; FY8: Bohr model,
   Balmer lines at 410, 434, 486 and 656 nm in scale): the teacher approves figures as for any other figure.

## 4. If the teacher says yes: what a worker would do

A shared change (`scripts/print_book.py`, and the SVG files under `assets/shared/`): alone, merged first (root `CLAUDE.md`
rule 3). Place `<course>` illustration on the front cover from an SVG file, apply the layout of decision 3, rebuild the
parts (`booklets/booklets.json` is shared), show the teacher one cover per course before the merge. The drawn SVGs use only
`#1a4b2e`, `#d76a10`, `#dfe6d5`, `#7d9a86` and the cover colour `#f7f3ec`; viewBox `0 0 220 180`.

Ready-to-paste queue item (Finnish), for the coordinator to add or drop:

> **16c. Vihkojen kansikuvitus (opettaja 2026-12-06 omassa istunnossaan; selvitys
> `docs/audits/2026-12-06-vihkojen-kansikuvitus.md`).** Odottaa opettajan päätöksiä 1–5 (selvityksen kohta 3). Jaettu muutos
> (`scripts/print_book.py`, `assets/shared/`): yksin, yhdistetään ensin. Kurssikohtainen SVG-kuvitus etukanteen, sisältölohko
> 55 px ylemmäs, osat rakennetaan uudelleen; yksi kansi per kurssi opettajalle ennen yhdistämistä.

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

## 7. FY1, FY2, FY4 and FY5 drawn (2026-12-06, worker)

Teacher's request: "tee fy1,fy2,fy4,fy5 s.e. värit täsmäävät fy3, fy6, fy7, fy8". FY1 (graph with fitted line, stopwatch,
ruler, ball), FY2 (wind turbine, solar panel, light bulb), FY4 (cart on a ramp, spring balance with a hanging mass, ball)
and FY5 (pendulum, sine wave, tuning fork) are now SVG with the same four colours, stroke widths, 220 × 180 viewBox and
placement as FY3, FY6, FY7 and FY8; subjects follow the Canva versions. No text, people or labels in the pictures. All
eight covers now build from `ILLU` in `covers.js` (`node covers.js <folder>` also writes `fy1-fy8-kuvitukset.png`, copied
here). The Canva preview is kept for comparison only. Physics for the teacher to check: the cart sits on an incline of
about 28°; the pendulum is drawn displaced with the vertical equilibrium line dashed; the fitted line passes through the
middle of scattered points. Not done: `print_book.py`, `.claude/settings.json` and the queue (item 16c is not in
`tyojono.md`, so nothing was marked `Varattu`).
