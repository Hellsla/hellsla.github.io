VERDICT: FAIL
CONTENT-HASH: c261dd7d1d54da57

## Blocking
1. **A, arvoalueet (tiheys / neste).** 65/150 riviä antaa "nestenäytteelle" tiheyden 200–600 kg/m³ (esim. #tiheys#0001: 2,00 kg / 0,00998 m³ = 200 kg/m³). Tavallista nestettä ei ole tällä tiheydellä (bensiini ≈ 740, etanoli ≈ 790). Korjaus: rajoite `vastaus >= 650` kontekstiin neste tai m-alue noin 6,00–9,99 kg.
2. **A, arvoalueet (nopeus-min / juoksija).** 10/150 riviä on nopeampia kuin 1000 m:n maailmanennätys (2.11,96 eli 7,58 m/s), suurin 998 m / 2,00 min = 8,32 m/s. Myös käsin laskettu testi 998 m / 2,00 min osuu tähän. Korjaus: t-alueeksi esim. 2,50–4,00 min tai rajoite vastaus ≤ 7,0 m/s (testi vaihdetaan).
3. **A, arvoalueet (nopeus / juoksija).** #nopeus#0197: 396 m / 40,1 s = 9,88 m/s, mikä on nopeampaa kuin 400 m:n maailmanennätys (9,30 m/s). Myös testi 398 m / 40,0 s = 9,95 m/s. Korjaus: rajoite vastaus ≤ 9,0 m/s tälle kontekstille.
4. **A, arvoalueet (nopeus / kävelijä).** 8/100 riviä on yli 2,5 m/s, suurin 198 m / 51,0 s = 3,88 m/s (14 km/h). Se on juoksua eikä kävelyä. Korjaus: rajoite vastaus ≤ 2,2 m/s (tai t-alue ylöspäin).

## Polish
- massa-litra, Järkevyys (fi ja fi-easy): "painaa noin … kg" sekoittaa massan ja painon (FY1 opettaa myöhemmin, että paino G = mg on voima). Parempi: "on massaltaan noin". Vaihe myös päättyy itse vastaukseen ({{a}}), joten se ei tarkista mitään. Ehdotus: "V L on V/1000 m³, joten m ≈ ρ · V/1000".
- nopeus-min, Järkevyys: "$v\cdot60\,t\approx s$" on selkeämpi muodossa $v\cdot(60\,t)\,\text{s}$, jotta yksikkö näkyy.

## Checked
- `rutiini-hash` alussa ja lopussa sama: c261dd7d1d54da57.
- Laskin itse kaikki 20 käsin laskettua testiä (Decimal, ROUND_HALF_UP, 3 merkitsevää): kaikki täsmäävät. Laskin uudelleen kaikki 1200 riviä ja jokaisen virhearvon omilla kaavoillani (s/(60t), ρ·V·10⁻³, s/t ja 60s/t raaka-arvoista, ρV, ρV/100, V/m, t/s, st): 0 poikkeamaa.
- Virhepalautteet: jokainen kuvattu syy on se, joka tuottaa arvon (virheet lasketaan näytetyistä yksiköistä ilman muunnosta, todennettu riveistä).
- Yksikkötaulukko: min = 60, L = 1e-3 m³ ja etuliitteet ovat oikein.
- Merkitsevät numerot: noudattavat docs/rutiinit.md:n pudotussääntöä. Kaikki vastaukset ovat välillä 1–999 tai alle 1 kolmella merkitsevällä.
- Kontekstien fysikaaliset vaihteluvälit: pyöräilijä enintään 12 m/s ja kevyt aine 100–699 kg/m³ ovat kunnossa. Kappale 100–977 kg/m³ on kunnossa. Näistä ei löytynyt huomautettavaa.
- Ratkaisun seitsemän vaihetta, symbolit ensin ja sijoitus yksiköin kaikissa neljässä variantissa: kunnossa. Kaappaus fi-360 (tiheys) katsottu, ei leikkautumia.
- `physics_phrases.py`: ei osumia.
