VERDICT: FAIL
CONTENT-HASH: cf92bc13ef42eca1

## Blocking
1. **B, ehto puuttuu** (`ratkaisu`, Periaate; fi, en, fi-easy): "Kaasun ainemäärä pysyy samana, joten pV/T on vakio." Tämä seuraa vasta, kun kaasu on ideaalikaasu; sitä ei sanota tehtävässä eikä ratkaisussa. Korjaus esim. "Kaasu käyttäytyy kuin ideaalikaasu ja sen ainemäärä pysyy samana, joten …" kolmella kielellä.
2. **A, konteksti ei sovi arvoihin** (`ruisku`): kaasuruiskun tilavuus on 1,00–5,00 l, alkupaine jopa 300 kPa, ja loppupaine nousee jopa 994 kPa:iin. Kaasuruiskut ovat enintään joitakin satoja millilitroja ja toimivat lähellä ilmanpainetta. Korjaus: vaihda konteksti (esim. kompressorin sylinteri) tai anna ruiskulle omat alueet (esim. 0,050–0,100 l, p₁ noin 100 kPa ja loppupaine rajattu).

## Polish
None.

## Checked
- `rutiini-hash` alussa ja lopussa sama. Tuore `rutiini.py review` -paketti on sama kuin annettu.
- Oma skripti, omat SI-kaavat ja omat kuvasta luetut arvot: 4/4 testiä ja 300 riviä (900 virhearvoa) täsmäävät, 0 poikkeamaa.
- Vaihteluvälit: p₂ 108–995 kPa, V₂/V₁ 0,4–0,9, t₁ 10,0–25,0 °C, t₂ 40,0–150 °C; sylinterikonteksteille mahdollisia.
- Virheet: celsiusasteet kaavassa, käännetty tilavuussuhde ja puuttuva lämpötilan muutos vastaavat palautteita.
- Litrat ja kilopascalit supistuvat; muunnos 273,15 oikein. p₂ > p₁ joka rivillä.
