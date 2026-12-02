VERDICT: PASS
CONTENT-HASH: 93843ccef9323d8d

## Blocking

## Polish
- lesson.md:120 (Compton figure, momentum triangle): the label sets a vector equal to a scalar, $\overline{p} = \dfrac{h}{\lambda}$. Fix: label the arrow $\overline{p}$ only (the magnitude $p = \tfrac{h}{\lambda}$ is already in the text), or write $p = \tfrac{h}{\lambda}$ beside it.
- lesson.md:193 (Yleinen virhekäsitys): "kun osumia lasketaan yhtä monta yhteensä" and the parenthesis "(jos lähde lähettää yhtä monta kvanttia sekunnissa yhtä kauan)" describe two different comparisons in one sentence. The ball-model claim (the fraction stays the same) also needs the two single-slit patterns to practically overlap, which holds in the far field (C). Fix: keep one condition (same total number of hits), as ennuste-1 does.
- inquiry.json:116 (koe-1 intro): "Seuraa ensin muutamaa yksittäistä fotonia *Käynnistä*-painikkeella" uses up random draws and adds hits before *+1000 osumaa*. The student's first row is then about $N \approx 1005$ with $n$ near 43 but not always 43, while the feedback in ennuste-1 and johtopaatos quotes exactly "$43$ fotonia $1000$:sta". The physics holds (about $4{,}3\,\%$ against $0{,}3\,\%$). Fix: tell the student to press *Tyhjennä* before *+1000 osumaa*, or quote the share rather than the counts.

## Checked
- Recomputed in one script with my own formulas, all matching lesson-answers.py: the worked example ($hf = 3{,}138\cdot10^{-19}$ J, $3{,}19\cdot10^5$ 1/s, $d = 941$ m, 0,0013 photons in 1,2 m, 1 mW → $3{,}2\cdot10^{15}$ 1/s); $p$ for 500 nm and 0,0711 nm (ratio 7032); the Compton table from $\Delta\lambda = \tfrac{h}{m_ec}(1-\cos\theta)$; virhe; tarkistus-2 794,9 eV (Δλ 2,4 pm ↔ θ ≈ 89°, physically consistent) and its mistakes 1,273e-16 J and 5,17e5 eV; siirto $2IA/c = 290{,}5\,\mu$N, 145 µN, 9,08 µN, 29,6 mg; pysähdy √N figures; exit ticket 1,56.
- Sim window fractions by direct integration: 4,27 % (one slit) and 0,28 % (both slits, dark fringe at $x_0 = 1{,}0$ mm). The replayed Park–Miller counts 43/3 (and 43 with the path measured) match the JS `draw1` (four draws per hit, same bin search, reseed on every reset).
- Sim model: $\cos^2(\pi x/s)\,\mathrm{sinc}^2$ with fringes, the envelope alone for one slit or a measured path. Its limits (same scale for both particles, idealised path measurement, enlarged slits, model values) are stated in `model`.
- koe-1 and koe-2 isolate `raot` and `reitti`; simState gives N, n and osuus at the locked $x_0$.
- Every choice has exactly one correct option, and each distractor's feedback is right (kertaus, ennuste-1, ennuste-2, compton-data, virhe, tarkistus-1).
- Compton: energy and vector momentum conservation, and the Thomson-type wave-model argument. Tonomura 1989 is correctly called "kaksoisrakoa vastaavaa laitetta".
- Scope: the four photon models, Compton and single-quantum double slit match the slot. No de Broglie wavelength appears (teacher 2026-11-03).
- Theory, summary, glossary, explain model answers and exit ticket agree with one another.
