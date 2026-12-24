# FY9:n vastausruudut: 15 tehtävää (NYT → UUSI)

Opettaja hyväksyi 23.12.2026: rivi B 884 (`docs/hyvaksynnat.md`). Viety sivuille PR:ssä #2016. Haara `claude/fy9-vastausrajat` jatkaa jo yhdistetystä yhteisjunasta #1946. Kaikki muutokset ovat kolmella kielellä (suomi, englanti, helppo suomi).

"Hyväksyy ±" on poikkeama, jolla ruutu hyväksyy vastauksen. Se on vähintään 2 % ja vähintään puolet näytetyn vastauksen viimeisen numeron yksiköstä.

## A. Vain hyväksymisraja muuttuu, tehtävä ei (11)

| Tehtävä | NYT ± | UUSI ± | Miksi |
|---|---|---|---|
| Tehtäväpankki, liike 20 | 2 % | 2,5 % | oikein pyöristetty 23 ei kelvannut |
| Tehtäväpankki, kokeellisuus 28 | 2 % | 2,5 % | sama, 23 |
| Tehtäväpankki, säilymislait 6 | 2 % | 3 % | kuvaajan toinen ruudukkopiste antaa 1,99 kg, joka hylättiin |
| Tehtäväpankki, liike 23 | 2 % | 4 % | tarkka lukema kuvaajasta antaa 2,65 m/s, joka hylättiin |
| Tehtäväpankki, magnetismi ja valo 18 | 3 % | 5 % | laakean huipun lukemat 1,15 ja 1,25 µm hylättiin |
| Tehtäväpankki, kaasut 12 | 2 % | 4,5 % | kahteen numeroon pyöristetty 120 kPa hylättiin |
| Tehtäväpankki, lämpö 21 | 2 % | 4,5 % | kahteen numeroon pyöristetty 100 kJ hylättiin |
| Kaasut, Sovella 11 b | 3 % | 2 % | väärän tavan tulos 44,86 t kelpasi |
| Moderni fysiikka, Sovella 8 d | 3 % | 2 % | väärä 23 cm kelpasi |
| Voimat, Sovella 7 c | 3 % | 2 % | väärä 47,3 m/s kelpasi |
| Moderni fysiikka, Sovella 5 a | 4 % | 2 % | väärä 157,1 s kelpasi. Pisteytys: "tulokset 147–159 s hyväksytään" → "150–156 s" |

## B. Ruutuun kysytään muuta tai oikea vastaus muuttuu (2)

**Voimat, Sovella 1 c.** Kysytään pienintä kulmaa, jolla vene lähtee liukumaan. 19° kelpasi, vaikka vene silloin vielä pysyy.
- NYT: oikea 19,29° ± 3 %. Vastaus "vähintään noin 19°".
- UUSI: kelpaavat rajakulma 19,3° ja ylöspäin pyöristetty 20°, mutta 19° ei. Vastaus "vähintään noin 20°. Rajakulma on 19,3°, ja se pyöristetään kahteen merkitsevään numeroon ylöspäin, koska 19°:n kulmassa vene vielä pysyisi paikallaan."
- Vihjeen loppuun: "Kumpaan suuntaan tulos pyöristetään, jotta vene varmasti lähtee liukumaan?"

**Sähkökenttä, Sovella 8 c.** Kysytään pienintä vastusta, jolla virta ei ylitä rajaa. Liian pieni vastus kelpasi.
- NYT: oikea 126,7 Ω ± 4 %, joten 122 Ω kelpasi.
- UUSI: kelpaavat 127 Ω, ylöspäin pyöristetty 130 Ω ja käyrän lukematarkkuuden vuoksi 125 Ω, mutta 122 Ω ei. Tekstit eivät muutu.

## C. Lähtöluku tai ratkaisun luku muuttuu (2)

**Säilymislait, pyöräilijä.** Alkunopeuden unohtaminen antoi lähes oikean vastauksen.
- NYT: alkunopeus 3,0 m/s, vastaus 13 m/s (49 km/h). UUSI: 5,0 m/s, vastaus 14 m/s (51 km/h).
- Uusi virhepalaute: "Unohdit alkunopeuden. Pyöräilijällä on jo mäen päällä liike-energiaa ½mv₁², ja se kuuluu energiaperiaatteeseen."

**Tehtäväpankki, ympyräliike 21 (hyllyn kaatumiskulma).** Oikea vastaus on 12,5°, mutta ratkaisun lopussa luki 13°, jota ruutu ei hyväksy.
- NYT: "Kulma on pieni, α ≈ 13°." UUSI: "Kulma on pieni, α ≈ 12,5°." Hyväksymisraja pysyy 2 %:ssa, koska väljempi raja päästäisi läpi väärän kaavan (12,84°).

## Avoin kysymys opettajalle

**Ympyräliike, Sovella 3 c.** Tehtävässä annettu punnittu massa 0,200 kg kelpaa ruutuun, koska laskettu massa on 0,1976 kg.
Kokeilin kysyä kulmakerrointa, mutta silloin kysymys paljastaisi b-kohdan vastauksen (minkä suureen funktiona kuvaaja on suora). Tehtävä on siksi ennallaan.
Suositus: jätetään näin, koska vertailu punnittuun massaan on tehtävän tarkoitus ja pisteytys vaatii laskun.

## Jää tekemättä

- Aallot, Sovella 1 c ja 2 c, ympyräliikkeen puhelintehtävä ja säilymislait, Sovella 5 a: ne korjataan PR:ssä #1985 opettajan jo hyväksymällä tavalla (B 856).
- `fy9-magnetismi-valo-s15` a: vaatii muutoksen tarkistimeen, joka on kaikkien kurssien yhteinen.
- `fy9-sahkokentta`n koko Sovella-sarjalla ei ole fysiikan eikä pedagogiikan katselmointia. Tässä katsottiin vain kohta 8 c.
