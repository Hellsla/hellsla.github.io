VERDICT: PASS
CONTENT-HASH: 0456cc0dbea969e5

## Blocking
None.

## Polish
- jousi-m, dynamometri (ennallaan): venymä enintään $0{,}300\,\text{m}$, joka on pidempi kuin koulun dynamometrin asteikko (noin $10$–$15\,\text{cm}$). Yläraja $0{,}150\,\text{m}$ olisi uskottavampi.
- Hooken lain ehto puuttuu periaatteesta (C, hyväksyttävä tällä tasolla).

## Checked
- Kierros 2 (delta). `rutiini-hash` alussa ja lopussa sama: 0456cc0dbea969e5.
- Kierroksen 1 Blocking 1 on korjattu. Dynamometrin tilanne (fi, fi-easy) sanoo nyt "Jousi venytetään $x$ pidemmäksi kuin sen lepopituus" (m- ja cm-variantti), joten $x$ on venymä, kuten kaava $E_\text{p}=\tfrac12kx^2$ vaatii. en: "longer than its rest length". Kielet ovat johdonmukaiset.
- Kierroksen 1 Polish "puristuma" on korjattu: periaate, muunnokset ja virhepalautteet sanovat "venymä tai puristuma" (fi, fi-easy; en "extension or compression"). Palautteet kuvaavat yhä oikean virheen.
- Laskin uudelleen kaikki 10 testiä ja, tuoreena otoksena, kaikki 600 riviä omilla kaavoillani ($\tfrac12kx^2$, $\tfrac12k(x/100)^2$): poikkeamia 0, testit kontekstiensa alueilla. Pohja ei muuttunut.
- Järkevyys $2E_\text{p}/x^2\approx k$: oikea paluulasku, yksiköt täsmäävät.
- `physics_phrases.py` kolmelle kielelle: ei osumia.
