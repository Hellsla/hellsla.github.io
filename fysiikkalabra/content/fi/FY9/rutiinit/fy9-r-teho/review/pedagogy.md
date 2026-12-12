VERDICT: PASS
CONTENT-HASH: 14958d5d42286b44

## Blocking
None.

## Polish
- Neljä varianttia (J/s, kJ/s, kJ/min, kWh/min) tekevät pohjasta laajan; teho-kwh (kWh/(min/60)) on selvästi vaikein ja kuuluu loppuun, jos järjestys on valittavissa. Taito pysyy yhtenä (P = ΔE/Δt + yksikkömuunnos), joten ei estä.
- teho-kwh: ratkaisussa jakaja on kaksikerroksinen murtoluku; selkeämpi: ensin Δt = t/60 h erikseen.
- Järkevyys (P·Δt ≈ ΔE) palauttaa annetun eikä anna suuruusluokkaa; kodinkoneiden tehoista (kiuas 4-9 kW, valaisin 5-17 W) saisi uskottavuustarkistuksen.
- fi-easy: muutos on vain "Laskeminen"-rivi ja sulkuselitys merkitsevistä numeroista (hyvä), mutta otsikko "Onko järkevä?." sisältää kaksi välimerkkiä (kysymysmerkki + piste), ja muu teksti (Periaate-rivit) on sama kuin fi.

## Checked
- Yksi taito, kontekstit vaihtelevat (LED, moottori, laturi, vedenkeitin, hissi, kiuas); lukualueet antavat uskottavat tehot (valaisin 5-17 W, polynimuri 250-1000 W, keitin 0,9-3 kW, kiuas 4-9 kW).
- Virheet nimeävät yhden lipsahduksen: tulo vs osamäärä, käänteisluku, ei kilo, ei minuutteja, 60 väärin päin; palaute ei paljasta lukua.
- Muunnosrivi näyttää kaikki muunnokset ennen sijoitusta (1 kJ/s = 1 kW, 1 min = 60 s, 1 min = 1/60 h).
- Rajoitteet (≥1,00 kW, ≥2,00 W) estävät pienten tulosten sn-ongelmat.
