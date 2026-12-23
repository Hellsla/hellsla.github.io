VERDICT: FAIL
CONTENT-HASH: 20fa442a3c0264b1

## Blocking
1. **A, uusi virhe** (`kuva`, ratkaisun Annettu ja kysytty; fi, en, fi-easy): suureet ovat vaihtuneet keskenään. Nyt: "Kysytty: ΔV = 4,0 l − 1,0 l = 3,0 l. Annettu: kuvasta Q = … kJ ja p = 250 kPa, lisäksi ΔU." Kysytty on kuitenkin ΔU, Q annetaan tekstissä, ja kuvasta luetaan p ja ΔV. Korjaus: "Kysytty: ΔU. Annettu: Q = … kJ, kuvasta p = 250 kPa ja ΔV = 4,0 l − 1,0 l = 3,0 l."
2. **A, suuruusluokka** (`puristus`, `diesel`; fi, en, fi-easy): suuren laivadieselin sylinterissä puristustyö on satoja kilojouleja tai megajouleja (tilavuus satoja litroja tai enemmän), ei 0,50–5,0 kJ. Korjaus: "Kuorma-auton dieselmoottorin sylinterissä" (noin 2 l, puristustyö noin 1–3 kJ).

## Polish
- Pienillä erotuksilla (esim. 1,25 − 1,05 = 0,200) kolmas numero on lähtöarvoja tarkempi.

## Checked
- Kierros 2 (delta kierroksesta 1). `rutiini-hash` alussa ja lopussa sama; tuore paketti on sama kuin annettu.
- Uudet rivit laskettu: 12 testiä (muutettu: Q = 1,90 → 1,15 kJ) ja 900 riviä (1800 virhearvoa) täsmäävät omiin kaavoihini.
- Kierroksen 1 kohdat: `kuva` Q ≥ 1,90 kJ, 0 mahdotonta riviä 300:sta (raja 1,875 kJ), korjattu. Ilmapallo → höyrykone, korjattu: paine ei ole vakio, joten W/Q-raja ei koske sitä. ΔU ≥ 0,200 kJ joka rivillä, korjattu. Pumppu poistettu, mutta uusi konteksti on Blocking 2.
