VERDICT: PASS
CONTENT-HASH: 6f2c0c55a2123028

## Blocking
None.

## Polish
- Tehtävä ei sano, että kattilan lämpenemistä ja lämpöhäviöitä ei oteta huomioon. Kysymys "Kuinka paljon energiaa lumi/jää tarvitsee?" tai lyhyt oletus poistaisi tulkinnan (vrt. `ominaislampo`).
- "Yleensä suurin osa" pitää aina: osuus on vähintään 60 %.

## Checked
- `rutiini-hash` alussa ja lopussa sama. Tuore `rutiini.py review` -paketti on sama kuin annettu.
- Oma skripti, omat SI-kaavat ja omat kuvasta luetut arvot: 4/4 testiä ja 300 riviä (600 virhearvoa) täsmäävät, 0 poikkeamaa.
- c(jää) 2,10 ja c(vesi) 4,19 kJ/(kg·K), s = 334 kJ/kg (sallittu ero MAFYn arvoon 333).
- Alueet: m 0,100–0,900 kg, jää −8,8…−25 °C, vesi 10,0–40,0 °C, Q 40,8–499 kJ; kaikki järkeviä.
- Virheet: sulaminen puuttuu ja jään lämmitys puuttuu vastaavat palautteita. Kolme vaihetta ja muutoksen nollakohta 0 °C ovat oikein kolmella kielellä.
