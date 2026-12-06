# Sticky stage bar (`nav.toc`) – investigation, 2026-12-05

Trigger: the teacher (coordinator chat 2026-12-05, screenshot of an FY3 chapter page at about 1690 × 940, side panel open):
"tuo sticky edistymispalkki ei tunnu toimivan" / "se ei päivity tai päivittyy erikoisesti". No code or content was changed.
Measured on a local build of `fy3-9` (also `fy3-4` *Paine ja hydrostaattinen paine*, `fy1-1`), Playwright + the pre-installed
Chromium, widths 390, 768, 1100, 1127, 1280, 1352, 1690 and 1920, heights 700–2000, with the side panel ("Avaa tehtävät teorian
viereen", from 1100 px) closed and open. Pictures: `2026-12-05-sticky-palkki/`.

## Summary

The bar **is** sticky and the active stage **is** updated at every width and in both modes. The mark follows the 35 % line of the
window, a deliberate design. What the teacher sees is a set of smaller faults, almost all of them in the *side-panel* mode (≥ 1100 px,
`html.tasks-split`), where the bar is cut down to one pill:

| # | Finding | Where | Severity |
|---|---|---|---|
| 1 | The bar is nearly transparent (`color-mix(var(--bg) 92 %, transparent)` + 8 px blur, border 1 px) and has **no shadow**. Content scrolls under it and is **cut hard at the bar's bottom edge** (self-assessment buttons, task card borders, figures), faintly visible through it. In the side-panel mode the bar is only a pill, so the rest of the bar looks empty and the cut looks like a bug. | tasks-split (and all widths, less visible) | main cause of "leikkautunut / peittyy" |
| 2 | The "viiva" under the bar is the **progress line** (`background-image` 3 px, `--p` = done stages / 7, width 0–100 % of the bar), drawn only in the side-panel mode, on top of the 1 px bottom border. It starts at the left edge, has no label and moves only when a stage becomes done, so it reads as a stray underline of the pill. | tasks-split | cosmetic, confusing |
| 3 | In the side-panel mode the stage **Tehtävät (6/7) is never marked** (`lesson.js` leaves `#exercises` out of `live`), so the pill jumps 5/7 → 7/7 while the panel on the right says "6 Tehtävät". Answering tasks in the panel changes nothing visible on the left: the done ticks exist only inside the closed list, the pill carries no tick. | tasks-split | "ei päivity" |
| 4 | **Stale mark after a click on Tehtävät in the side-panel mode.** `links.forEach … click → pinned = id; mark(id); setTimeout(() => pinned = null, 900)`. The click scrolls nothing (the panel scrolls), the page's own scroll event never comes, so `update()` is not run after the pin ends: the pill says "6/7 Tehtävät" while the left shows Teoria (y 4851), until the next scroll. Picture 4. Non-split mode: clicking "Tehtävät" at ≥ 1100 px opens the panel and the pill flips Tehtävät → Tutki when the reflowed left column shows another stage. | tasks-split and ≥ 1100 px | "päivittyy erikoisesti" |
| 5 | **A stage with no required answer is marked done as soon as its end enters the window** (`inside(r)`: `r.bottom` between 0 and `innerHeight`; `check(true)` on scroll), not when it has been read: Esimerkit (about 900 px) gets its tick at the first scroll after it becomes the current stage; Pohdinta at y 800, before Ennusta starts. Ticks therefore appear "too early" and skipping with the scrollbar ticks stages that were never read. | all widths | moderate |
| 6 | The mark lags/leads what is on screen by up to 35 % of the window (see the table). Sub-section hand-over (`inView` wins over the stage) gives one-sample jumps. | all widths | by design, noticeable on a tall window |
| 7 | The stage with most pixels on screen is not the marked one over short stretches (table). On a short last stage the mark is correct (`tarkista` is marked at the page end at heights 940–2000, tested on fy3-9, fy3-4 and fy1-1; its top is above the 35 % line). | all | none found |

Not faults (checked, all fine): bar stays at `top:0` after the scroll passes its natural place (y > ~160) at every width and height
in both modes; Kuuntele and the ⌄ button are never outside the bar (390–1920, 1100 and 1127 included); the bar's height changes
(54 px chips/pill, 58 px in the side-panel mode) but `--sticky-top: 4.5rem` still leaves 14–18 px under it, so a link to a stage heading
(`scroll-margin-top`) lands the heading 18 px under the bar (measured: heading top 75–76 px, bar bottom 54–58 px); the mark after a
click is right in every case except 4; `aria-current` is set on exactly one link at a time; the done mark appears immediately after
an answer (`setTimeout 0` after click/submit/`fl:attempt`; `ruukkilabra:fy3-9` has the answered key within 600 ms).

## Root cause

1. Design: from 1100 px with the panel open the bar is one pill + Kuuntele + ⌄ on a nearly transparent strip (rule at
   `templates/site.css` ~2504–2516, added 2026-12-01). The 8 % bleed-through, no shadow and a progress hairline make a *cut* of the content under it look like
   a defective bar; the real defects are the three state faults 3, 4, 5.
2. State: `lesson.js` part 2 – `update()` excludes `#exercises` while `tasks-split`; the click pin has no re-evaluation when it ends;
   the "done by scrolling" rule has no "read" condition.

## Scroll position → marked stage → expected stage

fy3-9, 1690 × 940, no side panel, step 100 px; "most" = stage with most visible pixels under the bar. (The side-panel run gives the same, plus no Tehtävät.)

| scroll y (px) | marked | most visible | note |
|---|---|---|---|
| 0–600 | 1 Pohdinta | Pohdinta | title and goals above the stage; 1/7 is right |
| 800–1000 | 1 Pohdinta | 2 Ennusta | Ennusta heading in view, 35 % line still in Pohdinta |
| 1200–1600 | 2 Ennusta | Ennusta | |
| 1800–1900 | 2 Ennusta | 3 Tutki | lag about 150–200 px |
| 2000–3400 | 3 Tutki | Tutki | |
| 3500 | 3 Tutki | 4 Teoria | lag, one sample |
| 3600–7300 | 4 Teoria | Teoria | |
| 7400 | 4 Teoria | 5 Esimerkit | Esimerkit already done by now (finding 5, y 7600) |
| 8100–8200 | 5 Esimerkit | 6 Tehtävät | |
| 8400–10600 | 6 Tehtävät | Tehtävät | |
| 10700–10800 | 6 Tehtävät | 7 Testaa ja arvioi | lag 100–200 px |
| 11200–end | 7 Testaa ja arvioi | Testaa ja arvioi | 7/7 also at the page end |

Going up the table is mirrored (the change comes 100–200 px later in the other direction). Side-panel mode, y 9900–10000 going down and 10000 going up: the mark is
4 Teoria while Esimerkit is on screen (gap between sections: the line fallback picks the last section whose top passed the line).

## Widths and modes

| Width | no panel | panel open |
|---|---|---|
| 390, 768 (one "N/7" button under 700 px, chips from 700) | sticky, marks right (1 sample off at one boundary) | – (panel from 1100 px) |
| 1100, 1127, 1352 (also browser zoom 125–150 % of a 1690 screen) | sticky, marks right | sticky, findings 1–4 |
| 1280, 1690, 1920 | sticky, marks right; finding 5 | sticky, findings 1–4; the pill is the only bar content |

FY1: `fy1-1` checked at 390–1920 (no panel and 1280/1690 panel): same behaviour, no extra fault. FY3: `fy3-9` and `fy3-4` as above. FY2, FY4–FY8 use the same
templates and the same markup (`nav.toc` generated by `scripts/build.py`); not rebuilt one by one.

## Proposals

**Option 1 – CSS only, no new text (smallest; recommended first step).** In `html.tasks-split nav.toc.has-now` give the bar an
opaque background (`background-color: var(--bg)`), a soft bottom shadow (the open list already has `box-shadow:0 10px 24px rgba(20,23,30,.12)`; use a
lighter one), and either remove the 3 px progress line from the closed pill or draw it under the *pill only* with its own 3 px radius. Fixes findings 1 and 2.
Changes only the compact bar (≥ 1100 px with the panel open, and < 700 px if the same shadow is wanted there).

**Option 2 – `lesson.js`, state only, no new text.** (a) After the 900 ms pin call `update()` (finding 4); in the side-panel mode do not pin `#exercises`
(the click only scrolls the panel). (b) A "no required answer" stage becomes done when its end has passed the 35 % line (or the stage below has begun), not when
its end enters the window (finding 5). (c) Mark Tehtävät in the side-panel mode when the panel has focus/scroll (`focusin` or panel scroll) and return to the left
stage when the left column is read; or show the done tick on the pill itself when the *current* stage is done (a tick in the existing pill, no new words).
(c) is a visible change and needs the teacher's word (general UI line, 2026-11-14).

**Option 3 – (1) + (2) together.** One shared PR touching `templates/site.css` and `templates/lesson.js`; add checks to `scripts/test_inquiry.py` or a new
`test_stagebar.py` (bar stays at top 0, `aria-current` follows the 35 % line, click on Tehtävät in the panel leaves the mark equal to the left stage after 1 s,
done tick not before the stage's end passes the line). Recommended order: 1 → 2(a), (b) → 2(c) after the teacher's approval.

## Effect on other pages

All three options are in shared files (`templates/site.css`, `templates/lesson.js`); every lesson page, module page with a stage bar and the exam/Sovella pages
that load `lesson.js` are affected, and `ci_scope.py` runs the browser checks in full for a change to a shared file. The visible change is limited to ≥ 1100 px with the panel open (Option 1) and
to the timing of the marks (Option 2); no page text, no content, no review hash changes (templates never stale a review).

## Estimate

Shared-file PR, runs alone and merges first (root CLAUDE.md rule 3 and 4): Option 1 about 10 CSS lines; Option 2 a-b about 15 lines of JS; a new browser test
about 80 lines. Size: small, one worker, one PR; the merge order is before any content pull request.

## Method

`scripts/build.py fy3-9 | fy3-4 | fy1-1` → `preview/`; Playwright scripts (outside the repository) scrolled in 100–400 px steps down and up, read `aria-current`, the 35 % line, the
visible-pixel share of each stage, `getBoundingClientRect` of the bar, `elementFromPoint` on the bar, `a.is-done`, `--p`, and the localStorage key; clicks on the bar's links.

## Pictures (before)

1. `2026-12-05-sticky-palkki/1-ilman-sivunakymaa-1690.png` – no panel, bar working.
2. `…/2-sivunakyma-7-7-1690.png` – panel open, 7/7, self-assessment/task card cut at the bar; right panel numbered 6.
3. `…/3-sivunakyma-teoria-kuva-palkin-alla-1690.png` – panel open, figure cut at the bar, the green progress line.
4. `…/4-klikkaus-tehtavat-palkki-6-7-vasemmalla-teoria-1690.png` – after a click on Tehtävät in the list: pill "6/7 Tehtävät", left shows Teoria.
