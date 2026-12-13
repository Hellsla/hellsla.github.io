VERDICT: PASS
CONTENT-HASH: a3fd142d367c2f16

## Blocking
None.

## Polish
None.

## Checked
- Kierros 2 (delta). `rutiini-hash` alussa ja lopussa sama: a3fd142d367c2f16.
- Kierroksen 1 Blocking 1 (ek-kmh, väite "kilojoulen kokoluokkaa") on korjattu kaikissa kolmessa kielessä. Uusi järkevyysrivi on todellinen paluulasku: $\dfrac{2E_\text{k}}{v^2}=\dfrac{2\cdot a\cdot1000\,\text{J}}{(v/3{,}6\,\text{m/s})^2}\approx m\,\text{kg}$. Yksiköt täsmäävät ($\text{J}/(\text{m/s})^2=\text{kg}$), ja kJ → J sekä km/h → m/s on tehty oikein. fi, fi-easy ja en sanovat nyt saman.
- ek-t (myös kierroksen 1 Polish) korvattu samalla tavalla: $\dfrac{2\cdot a\cdot1000\,\text{J}}{v^2}\approx m\cdot1000\,\text{kg}$; oikein, kun massa on tonneina.
- Laskin paluulaskun kaikille ek-t- ja ek-kmh-riveille: suurin suhteellinen poikkeama massasta on $0{,}43\,\%$ (pyöristyksestä), joten "≈" pitää joka rivillä.
- Laskin uudelleen kaikki 16 testiä ja, tuoreena otoksena, kaikki 900 riviä omilla kaavoillani ($\tfrac12mv^2$; $\tfrac12(1000m)v^2/1000$; $\tfrac12m(v/3{,}6)^2/1000$): poikkeamia 0, kaikki testit kontekstiensa alueilla. Malli ja rivit eivät muuttuneet kierroksesta 1.
- `physics_phrases.py` kolmelle kielelle: ei osumia.
