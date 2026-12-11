# Pedagogy review: TSC Lesson 1 interactive timeline

VERDICT: PASS (no blocker; two Major points to fix before the teacher publishes)

Checked: sim.js, sim.css, the `sim-timeline` block, all 8 screenshots (closed, Apollo 11, Mars, Artemis at 390 and 1280 px). Not run in a browser; behaviour read from the code and captures.

## Blocking
None. Seven large buttons (min 52 px), clear "+" / "−" cue, one open at a time, a static fallback, and the page works at 390 and 1280 px.

## Major
1. **The timeline does not help with the task it serves.** The activity asks the student to pick the most important event and say why. The panels give only dates and facts (what, when). Nothing says what changed or why it mattered, and only one event can be open, so events cannot be compared. Suggest one short "why it mattered" sentence per event (for example "first time people stood on another world", "science above the blurring air") and allow several rows open, or at least make that choice explicit.
2. **Apollo 11 text can plant a misconception.** "It carried three people, and it was the first crewed landing" reads as if three people landed. Two walked on the Moon; the third stayed in orbit. Say so ("three astronauts flew, two walked on the Moon"). Please have the science reviewer check it.
3. **Layout jump on a phone** (from the code; there is no scrolling logic). Opening a lower row while a panel above is open collapses that panel and shifts the tapped row up by a whole panel, about 350 px at 390 px. The student can lose their place. Scroll the new row into view after the change (`behavior:'auto'` under reduced motion) or keep the earlier panels open.

## Polish
- On a phone the credit line (up to 6 lines for the NASA photos) sits between the picture and the text, so the explanation falls below the fold. Put the text before the caption or shorten the licence sentence. Keep the full credit.
- The Käyttöohje / Mallin oletukset / Laskennan selitys boxes are Finnish on the English page (known shared limitation). The only keyboard hint is hidden there, and English-speaking students will not open it. The visible lead covers the touch use.
- Ingenuity row shows Perseverance (honestly explained, but the first impression is wrong). The ISS photo is reused for 1998 and 2000. Both are acceptable; the caption on 2000 could say "same photo".
- `loading="lazy"` on images in `hidden` panels: the first open on a slow phone may show an empty frame. Use `eager`, or preload on hover and focus.
- Keyboard: arrows work and focus stays on the button (good). Home and End are missing. Seven `role="region"` landmarks are noisy for a screen reader; drop the role.
- At 1280 px the "+" sits far from the text (about 560 px gap) and the right third of the card is empty. This fits the reading column, but a shorter button would be easier to follow.
- Hubble: "a telescope with instruments that orbits Earth" is awkward. Say "a space telescope that orbits Earth".
- In the Apollo 11 and Mars 390 captures, the sticky stage bar covers the top of the first row. Check that opening never scrolls a row under it.

## Good
- Real accessibility: `aria-expanded` and `aria-controls`, a focus-visible outline, state shown by sign and border and not only colour, drawing alt texts that do not give answers, and the not-to-scale model note.
- Reduced motion: the fade is 0.18 s and only under `no-preference`.
- Short English texts (one or two sentences), honest sourcing, drawings labelled as drawings, and the "calc" box shows the uneven gaps.
