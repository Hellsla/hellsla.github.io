VERDICT: PASS
CONTENT-HASH: 1dc42d69e974dacb

## Blocking

## Polish
- lesson.md:94 — "Aaltoliikkeen perusyhtälö on $c = f\lambda$. Sijoitetaan siihen $f = \tfrac{c}{\lambda}$": "siihen" points to the wrong equation, the substitution belongs in $E = hf$ (the result is right; also in the previous report) — write "Siitä saadaan $f = \tfrac{c}{\lambda}$. Kun tämä sijoitetaan yhtälöön $E = hf$, saadaan".
- lesson.md:186 — "Silloin yhä harvempi elektroni pääsee anodille" is tied to connecting the voltage — write "Kun jännitettä kasvatetaan, yhä harvempi elektroni pääsee anodille".
- lesson.md:195 — 0,6 eV and 3,6 eV give a ratio of six — write "kuusinkertaiseksi" for "yli viisinkertaiseksi".
- lesson.md:264 — the summary drops the theory's condition — write "Samanvärisen valon intensiteetti määrää irtoavien elektronien määrän".
- inquiry.json:285 — the step "Kuvaajan lukeminen" reads a table, not a graph — write "Taulukon lukeminen"; inquiry.json:108 "elektronin irrotustyö" — write "metallin irrotustyö".

## Checked
- Every number of the lesson, inquiry.json and the exit ticket recomputed from the data with own formulas: all agree. E.g. E(405 nm) = 3.062 eV, worked example 0.702 eV, λ0 = 525.4 nm (Na) and 285.7 nm (Zn), transfer 652.6 nm, LED 2.756 eV, wave-model delay 6.9·10³ s.
- Definitions and conditions: work function, threshold, "maximum" kinetic energy, one photon to one electron "in ordinary light" are right.
- Stopping voltage: eU_s = E_k,max; slope h/e, zero at f0; brighter light raises the current only. The contact potential is left out (C).
- Simulation run in the built preview: 168 states (λ, I, U, metal) match my own E, E_k,max, n, I and U_s; no page errors.
- New retarding voltage: plate +, collector −, I = I_sat(1 − eU/E_k,max) follows from the evenly spread energies the model box states; I = 0 from U_s on. At 0.75 V (U_s = 0.70 V) the electrons turn back.
- Experiments: U = 0 is locked in all three; each varies only I or λ; the measured keys E, Ek, n exist. Titles run 1, 2, 3 on the page.
- Choices: exactly one right option each; the distractor feedback is right.
- Figures: diagram proportions, both lines, thresholds 5.71 and 10.49·10¹⁴ Hz and the slope triangle are to scale; labels are right.
- Scope: within "energian kvantittuminen aineen ja säteilyn vuorovaikutuksessa"; UV-C safety is stated.
- Hash the same at the start and the end.
