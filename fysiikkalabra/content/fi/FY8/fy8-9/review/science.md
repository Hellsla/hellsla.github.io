VERDICT: FAIL
CONTENT-HASH: 3a0d9ecff56ab2ae

## Blocking
- A — inquiry.json:378 (sovitus, solution, Vastaus) — "se riittää, koska hajoamisen satunnaisuuden vuoksi sovituksen tulos voi poiketa todellisesta arvosta prosentin tai kaksi" — the scatter is far larger. For this data set (Poisson counts, 21 points, model A, C, B) the fitted half-life has a standard deviation of about 7 % (covariance of the fit 6,8 %; 4000 simulated series: 68 % within ±7 %, only 23 % within ±2 %). The small 1,6 % difference here is chance, and the scatter is no reason for three figures — "$68{,}4\,\text{s}$ eli noin $68\,\text{s}$. Sovituksen tulos kirjataan kolmella numerolla, mutta hajoamisen satunnaisuuden vuoksi se voi poiketa todellisesta arvosta useita prosentteja (tällaisessa aineistossa tyypillisesti noin $7\,\%$)." Same sentence in en and fi-easy.

## Polish
- lesson.md, Esimerkki, Tulos — the reason for three figures names 8,02 d and 20,0 d but not 550 MBq, which has an integer's trailing zero — add how 550 MBq was read (three figures).

## Checked
- Round: 1.
- All other numbers recomputed: 97,6 MBq (2,4938; 0,17754), 19,7 d, λ 3,20·10⁻⁵ 1/s, 1,0·10²² nuclei, siirto 15,5 h (10,8; 36,1; 10,0), virhe 4,3·10¹⁰ and 6,2·10¹⁰ (31 %), tarkistus-3 44 000 and 1460.
- Own fits: Pa-234m C = 0,01013 1/s, B 5,56, 68,4 s; without B 71,8 s; Ba-137m 152 s.
- Simulation generator run separately: koe 1 1600/792/399/208; koe 2 7, 12, 13, 7, 10; koe 3 792–815; the table of avoin-1 right.
- sim.js change is a text colour only; lifetimes, N(t) and the dashed law right; experiments lock the controlled variables.
- Changed figures: 1/8 mark at the right height; 52 and 28 undecayed nuclei counted in the picture, the later set inside the earlier.
- Half-life table, memoryless nucleus, conditions (λΔt ≪ 1, large number) right.
- One correct option in every choice; feedback right.
