VERDICT: PASS
CONTENT-HASH: e15ef3257003db34

## Blocking
None.

## Polish
None.

## Checked
- Delta 7ab19d66..f4a2cd24. Kieli fi-easy; vertailtu muuttuneet rivit fi-lähteeseen.
- Ennen/jälkeen-kuva T1 avattu (fi) ja uusi kaavio renderöity 350 px:n leveydellä tällä kielellä KaTeXilla: silmukka- ja sisäisen resistanssin korteissa $E$ ja $R_\text{s}$ mahtuvat, ei päällekkäisyyksiä tai leikkautumista, nuolenkärjet ja viivat ehjät. `units.py figures --check`: ajan tasalla. aria-label vastaa kuvaa.
- Tekstit: virhearvo 0,6114 (ei näkyvää tekstiä), ”runsaan sadan watin teho”ja vihjeen ”jaettuna lähdeteholla”. Vanhaa merkintää $\varepsilon$ tai $r$ ei jäänyt jaksoon.
- Muut muutokset katselmoitu lähdetekstistä (sivua ei rakennettu eikä niistä otettu kuvakaappauksia); merkinnät, desimaalierotin, oikeinkirjoitus ja JSON kunnossa.
- Toinen delta f4a2cd24..0b27a439, vain lähdetekstistä (ei renderöintiä): virhearvo 0,5203 palautettu 0,6114:n rinnalle; palaute, desimaalierotin, $-merkinnät ja JSON kunnossa. Aiemmin kirjattu kaavion tarkastus koskee edelleen samaa kuvaa (unit.md ei muuttunut).
- Kolmas delta 0b27a439..10354317 (tiivis asettelu, korvaa aiemman kaaviotarkastuksen): kartta (350 px), kartta-2 (702 px) ja kartta-3 (1000 px) renderöity tällä kielellä KaTeXilla ja avattu, koko sivua ei rakennettu; silmukan $E$ sekä sisäisen resistanssin kortin $R_\text{s}$, $E$, $R$ ja $I$ erottuvat, ei päällekkäisyyksiä. Nimiöiden bbox-tarkistus (päällekkäisyys, ylitys) tyhjä; `units.py figures --check` ajan tasalla; kolmen asettelun aria-label on sama ja vastaa kuvaa.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
