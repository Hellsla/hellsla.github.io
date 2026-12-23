VERDICT: FAIL
CONTENT-HASH: 02a114085dad4f89

## Blocking
- [Major] inquiry.json Tutki (lab-1280, stage-tutki-390-2) — only Koe 1 and Johtopäätös are in view. Koe 1 varies only $\theta_1$ and records $I_1$, but Johtopäätös asks, "taulukkosi perusteella", how intensity depends on the angle between the films. That experiment (Koe 2, `koe-1`, which `johtopaatos.after` waits for) is now inside the closed "Lisää tutkittavaa" box, so the core conclusion cannot be answered from the visible path and its model answer waits for measurements in a box labelled as extra — the main investigation reads as optional — keep the analyser experiment in view before Johtopäätös: e.g. let `tutki_split` in scripts/inquiry.py keep the experiments a core conclusion waits for (shared change), or restructure so Koe 1 and Koe 2 form one visible path to the conclusion. Making only `koe-1` core is not enough: it would push Johtopäätös into the box.

## Polish
- [Minor] inquiry.json johtopaatos model — "pieneni $12{,}5$ prosenttiyksikköä alkuperäisestä" reads oddly; write "... se pieneni $12{,}5$ prosenttiyksikköä lampun valon intensiteetistä, mutta välillä $30^\circ$–$60^\circ$ $25$ prosenttiyksikköä."
- [Minor] inquiry.json tarkistus-3 prompt (open-tarkista-1280-2) — "ensin" suggests a sequence, and "toista linssiä" is slightly vague; write "Hän katsoo ... seinää tutkittavan linssin ja sen takana olevan varmasti polaroidun linssin läpi ja kiertää sitten toista linsseistä."
- [Minor] sim canvas (sim in stage-tutki-390-1) — the short arms of the unpolarised-light stars still merge into blobs at 390 px; use smaller arrowheads.

## Checked
- stage-tutki-390-1 to -4, lab-1280, exp-koe-kalvo-390-1 and -2, open-tarkista-1280-1 and -2, stage-selita-390-4.
- New Koe 1 card, its simulation state and the Koe 2 and 3 titles render cleanly; the new Selitystehtävä 3 prompt and its KaTeX are fine.
- The changed model answers (johtopaatos, tarkistus-3) are locked in the captures; their wording was read from the source.

## Scores
illustrations 4 · typography 5 · Finnish 4 · accessibility 3
