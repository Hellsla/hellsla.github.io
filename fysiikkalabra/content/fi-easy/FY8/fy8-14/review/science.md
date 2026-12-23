VERDICT: PASS
CONTENT-HASH: 05ca4711edaed81c

## Blocking

## Polish
- lesson.md:65 — "niiden massa muuttuu kahdeksi fotoniksi": the pair turns into photons and its rest energy becomes their energy — "niiden massaa vastaava energia siirtyy kahdelle fotonille" (carried).
- lesson.md:19 (figure rontgen, aria-label) — "Luihin osuvat fotonit pysähtyvät": part of them passes — "Suuri osa luihin osuvista fotoneista pysähtyy" (carried).
- inquiry.json:134 (simulaatio.calc) — the line share is counted for any tumour — "alle 1,0 cm:n päästä jonkin kasvaimen keskipisteestä" (carried).

## Checked
- Narrow delta, although the packet says full: against the version passed (hash c73239ed5cba5398, recomputed from the commit before 3bba3ef06ed) only two sentences changed. The packet's "simulation" category comes from one text in lang/fi-easy.json; assets/sims/fy8/fy8-14/ is unchanged, so the previous report's findings on the code stand. The unchanged parts were not reviewed again.
- lesson.md:40: 800 · 0,010 mSv = 8 mSv, and 8 : 0,1 = 80. One direction gives 0,010 : 0,1 = 1/10 of one X-ray picture, so "vain kymmenesosa" is right, and 800 · 1/10 = 80 explains why the difference is tens of times, not a thousand.
- lang/fi-easy.json, `lukemat_ei`: "Kasvainta ei ole. Siksi merkkiaine on jakautunut tasaisesti." The cause now runs the right way (the old text made even spreading the reason for having no tumour). It fits the model: sim.js shows this text only when the tumour list is empty, and the model text says the tracer is spread evenly.
- The placeholders n, x and y and the unit cm are unchanged, and sim.js fills them with the brightest pixel's coordinates as before.
