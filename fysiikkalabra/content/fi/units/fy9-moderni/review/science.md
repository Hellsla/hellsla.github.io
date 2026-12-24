VERDICT: PASS
CONTENT-HASH: a5a3ad3554cdc58c

Delta-katselmointi 2026-12-24 (muutokset origin/main 291637f6db → efa7904ce5 + suojan kaavan eksponentti d/d₁⸝₂); muuta sisältöä ei arvioitu uudelleen.

## Blocking
- Ei huomautettavaa.

## Polish
- `unit.md` rivi 646: samassa kappaleessa $d$ on nyt väliaineen paksuus ja lauseessa $v = H_0 d$ galaksin etäisyys. Lisää viimeiseen lauseeseen ”missä $d$ on galaksin etäisyys”.
- Kalvot (`kalvot.json` rivi 130, `lessons/units/fy9-moderni/kalvot_figures.py` rivi 34) käyttävät yhä muotoa $I = I_0 e^{-\mu x}$. Vaihda sinnekin $d$.

## Checked
- Heikennyslaki I = I₀e^(−μd): kaavalohko, muuttujaluettelo, tunnistuskaavion kolme kokoa (kaava, mitta ja aria-label) pitävät yhtä; μ:n yksikkö 1/m ja d₁⸝₂ = ln 2/μ oikein.
- vaimennuskerroin ja heikennyskerroin ovat sama suure; tehtävät käyttävät nimeä vaimennuskerroin ja tunnusta d.
- Haettu kaikki jäljelle jääneet x-tunnukset yksiköstä: ei yhtään paksuutena tekstissä tai tehtävissä.
- Katselmoinnin aikana korjattu suojan kaava (rivi 648): annosnopeus on alkuarvo kertaa (1/2)^(d/d₁⸝₂). Se on sama kuin e^(−μd), koska μ = ln 2/d₁⸝₂, ja d on määritelty edellisessä kappaleessa. Muutos on oikein ja poistaa määrittelemättömän x:n.
