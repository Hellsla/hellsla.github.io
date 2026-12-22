VERDICT: FAIL
CONTENT-HASH: 89e33683c209d5e2

## Blocking
- [Major] figure "transducers" (fy5-16-fig-8-390; assets/pics/fy5/fy5-16-transducers.webp with the labels in lesson.md): every arrow in the two energy chains is drawn twice. The picture has arrows baked in, and the labels `\text{...} \to \text{...}` draw them again, offset. They read as garbled symbols, and under "mikrofoni" they strike into "ääni" and "liike". This blurs the figure's main point, the order of the energy changes. Fix: keep one set, either by removing the four arrows from the webp (preferred if the label boxes are kept) or by removing `\to` from the two labels and aligning the words to the baked arrows. Check fi-easy and en, which use the same `\to` labels. The figure is teacher-approved, so the change needs new approval.

## Polish

## Checked
batch delta review: Pohjatiedot opened at 390 and 1280 px in my own render of a scratch build (the listed captures do not show the open rows): rows, KaTeX, wrapping, links, no overflow; fy5-16-fig-1…8-390, the transducers webp and a hi-res render of figure 8.
