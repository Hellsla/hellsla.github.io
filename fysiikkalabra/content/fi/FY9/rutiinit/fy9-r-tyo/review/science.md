VERDICT: PASS
CONTENT-HASH: b9019660db0b94f1

## Blocking
None.

## Polish
- tyo-cm, konteksti laatikko: työpöydän vetolaatikon matka on yhä enintään $95\,\text{cm}$ (ennallaan kierroksesta 1). Yläraja $50$–$60\,\text{cm}$ olisi uskottavampi.
- Järkevyys $W/s\approx F$ toistaa sijoituksen takaperin; ei väärin.

## Checked
- Kierros 2 (delta). `rutiini-hash` alussa ja lopussa sama: b9019660db0b94f1.
- Muutokset kierroksesta 1: testi tyo-m $F=15{,}0\,\text{N}$, $s=10{,}2\,\text{m}$, vastaus $153\,\text{J}$ (laskin itse: $15{,}0\cdot10{,}2=153$). Syöte on nyt kontekstin kelkka alueella, joten kierroksen 1 Polish-huomio on korjattu. Tekstit: "matkan" (fi, fi-easy) ja fi-easy-otsikko "Onko järkevä?"; fysiikka ei muuttunut.
- Laskin uudelleen kaikki 10 testiä omilla kaavoillani ($Fs$, $Fs/100$; Decimal, ROUND_HALF_UP, pienimmän sn:n mukaan) ja tarkistin, että jokainen syöte on jonkin kontekstin alueella: poikkeamia 0.
- Tuoreena otoksena rakensin taulukon uudelleen ja laskin kaikki 600 riviä omilla kaavoillani: poikkeamia 0 (vastaus ja sn).
- `physics_phrases.py` kolmelle kielelle: ei osumia.
