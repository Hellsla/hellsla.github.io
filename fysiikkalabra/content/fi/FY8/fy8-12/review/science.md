VERDICT: FAIL
CONTENT-HASH: 90cdbd43b3c1ed35

## Blocking
- lesson.md:57 — A (quantitative, internal consistency): the line says "enintään-arvo pyöristetään alas" and then gives "noin $4{,}8 \cdot 10^{3}$". That rounds the upper limit up: $4761 \to 4{,}8\cdot10^3$ is more than the maximum. It breaks the limit-value rule in the guardrails, and it contradicts the version passed before ($4{,}7\cdot10^3$). $4761$ also has four figures, but $60\,\text{keV}$ has two. — Fix: "… joten enintään-arvo pyöristetään alas: fotoni voi ionisoida enintään noin $4{,}7 \cdot 10^{3}$ molekyyliä". Drop the four-figure $4761$, or keep it only as the unrounded intermediate.
- lesson.md:61 — A (causality): the new clause says the electrons' kinetic energy "kuluu vasta myöhemmin toisiin ionisaatioihin ja virityksiin". That is the reason given for why $W$ is larger than the ionisation energy. But secondary ionisations are already counted in $n_\text{i}$. Energy spent on them does not raise $W$ above the ionisation energy. Only the excitations, and the electron energy that ends up too small to ionise, do. — Fix: "… ja osa jää lopulta elektronien liike-energiaksi, joka ei enää riitä ionisaatioon vaan muuttuu sisäenergiaksi". Alternatively, restore the earlier wording.

## Polish
- lesson.md:266 (Yleinen virhekäsitys) — the bound "alle noin $10\,\text{MeV}$" fits electrons. For photons, $(\gamma,n)$ thresholds in heavy nuclei are about $7$–$8\,\text{MeV}$ (Pb-208 $7{,}4\,\text{MeV}$). Deuterium and beryllium have even lower thresholds. That is why X-ray irradiation is limited to $5$–$7{,}5\,\text{MeV}$. With "noin" and the contexts named (Co-60, röntgenkuvaus), this is level-C. "muutaman MeV:n" would be safer. Replacing "lääketieteessä" with "röntgenkuvauksessa" is a good fix, because radiotherapy accelerators can activate.
- exit-ticket.json — "Lyijyn puoliintumispaksuus on gammasäteilylle $5{,}5\,\text{mm}$" holds for $662\,\text{keV}$ (the lesson table). Consider "cesium-137:n gammasäteilylle", matching the lesson table.
- inquiry.json ennuste-1 correct-option feedback — "tausta on noin $4$ pulssia" matches the sim's model mean (sim.js: 4 per 10 s). The background readings the student sees are $5$ and $3$, so "noin 4" is fair. This addresses my earlier polish point.

## Checked
- Recomputed: $6{,}0\cdot10^4/12{,}6 = 4761{,}9$, floor $4761$, two-figure limit $4{,}7\cdot10^3$. Exit ticket: $11/5{,}5 = 2$ half-value thicknesses, $(1/2)^2 = 0{,}25$. Correct.
- Exit-ticket alpha/gamma mechanism (dense ionisation, charge $2e$, heavy particle; neutral photon, constant fraction per layer, no finite range): agrees with the theory.
- sim.js background mean of $4$ per $10\,\text{s}$: consistent with the new feedback.
- GM caption "kalibroinnin avulla": correct (counts are converted to dose rate by calibration, dependent on energy).
- Narrow vs broad beam: buildup grows with thickness and beam width. The new sentence is correct.
- Hash identical at start and end.
