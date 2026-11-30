VERDICT: PASS
CONTENT-HASH: 3dc160f22d876a08

# Tiedeauditointi: fy10-induktio (Sähkömagneettisen induktion tutkiminen)

Tiedostot: `content/fi/tutkimukset/fy10-induktio/{investigation.json,investigation.md,teacher.md}`, kuvat `fy10-induktio-flux.webp` ja `fy10-induktio-setup.webp` sekä SVG `pulse`. Hash tarkistettu alussa ja lopussa: 3dc160f22d876a08.

## Critical
Ei yhtään.

## Major
Ei yhtään.

## Minor
1. **Opettajan ohjeesta puuttuvat odotetut tulokset** (teacher.md). Lainaus: "Pulssin huippuarvon ja pinta-alan riippuvuudet sekoitetaan. Pyydä opiskelijaa perustelemaan kumpikin induktiolailla". Ohje ei kerro, mitkä riippuvuudet ovat oikeat, joten opettaja ei voi verrata johtopäätöksiä niihin. Korjaus: lisää lause "Odotettu tulos: $U_\text{max}$ kasvaa likimain suoraan verrannollisesti nopeuteen $v$ ja kierroslukuun $N$. Pinta-ala $S = N\Delta\Phi$ ei riipu nopeudesta, mutta kasvaa suoraan verrannollisesti kierroslukuun $N$. Pienillä pudotuskorkeuksilla pisteet poikkeavat suorasta."
2. **Mallissa $U_\text{max} = cv$ jää yksi ehto sanomatta** (investigation.md, tuki O OO, rivit 68–80). $v = \sqrt{2gh}$ on nopeus sillä hetkellä, kun magneetin keskikohta on käämin yläreunan tasolla, koska $h$ mitataan siihen. Ensimmäisen pulssin huippu syntyy kuitenkin hieman eri kohdassa. Siksi suora ei välttämättä kulje origon kautta, ja pienet korkeudet poikkeavat suorasta. Sivu kysyy tätä vain vihjeenä ("Miksi pudotuskorkeuksien kannattaa olla selvästi suurempia …"). Luokka on B/C, eikä tämä estä julkaisua. Korjaus: lisää mallin oletuksiin "ja pudotuskorkeus on selvästi suurempi kuin magneetin ja käämin pituus".
3. **Vaihteluvälin puolikas kiinnitetään keskiarvoon** (Epävarmuus, rivi 193). Lainaus: "Laske … keskiarvo $\bar{U}_\text{max}$ ja arvioi epävarmuus vaihteluvälin puolikkaana". Suojakaiteiden mukaan vaihteluvälin puolikas on yksinkertainen hajonnan arvio, ei keskiarvon epävarmuus. Korjaus: "arvioi toistojen hajontaa vaihteluvälin puolikkaana ja käytä sitä pisteen epävarmuutena".
4. **Lause, joka vanhenee** (rivi 42). Lainaus: "moduulissa FY7, jonka sivut eivät ole vielä valmiina". Lause on väärä heti, kun FY7 julkaistaan. Korjaus: poista sivulause.

## Tarkistettu
- $\Phi = BA$ ehtoineen, $1\,\text{Wb} = 1\,\text{T·m}^2$, $e = -N\,\Delta\Phi/\Delta t$, Lenzin laki, kahden pulssin erimerkkisyys ja väite "levossa oleva magneetti ei synnytä jännitettä" ovat oikein. Myös mittarin suuren resistanssin seuraus (pieni virta, ei jarrutusta) on oikein.
- $S = \int e\,dt = N\Delta\Phi$ pitää. Pinta-ala ei siis riipu nopeudesta, ja huippuarvo on verrannollinen arvoon $(d\Phi/dz)\,v$, kun asema on sama. Ehdot on kerrottu.
- `pulse`-kuvan pulssien pinta-alat integroitiin polylinestä: $4094$ ja $4101\,\text{px}^2$, eli ne ovat yhtä suuret, kuten pitääkin. Toinen huippu on 1,08-kertainen ja kapeampi, ja tämä vastaa putoavan dipolin mallia (oma laskuni antoi suhteen 1,05 ja yhtä suuret pinta-alat). Kuvateksti kertoo oikein, että kuvaaja on malli eikä mittaus.
- $v = \sqrt{2gh}$: $h = 0{,}10$–$0{,}80\,\text{m}$ antaa $v = 1{,}40$–$3{,}96\,\text{m/s}$. $\Delta v/v = \tfrac12\,\Delta h/h$ on oikein. Kun magneetti kulkee $2\,\text{cm}$ korkeudelta $0{,}10\,\text{m}$, nopeus kasvaa noin 9 %. Ehto "nopeus muuttuu vain vähän" on siis aiheellinen.
- Rivin 136 huomio napaisuudesta ja maksimityökalusta on oikein. Samoin teacher.md:n väitteet: metalliputken pyörrevirrat, systemaattinen virhe pienestä näytteenottotaajuudesta (suurin suurilla nopeuksilla) ja $N$ verrattuna pohjoisnapaan N.
- `flux`-kuva: kenttäviivat lähtevät punaisesta (N) päästä ja kulkevat käämin läpi kaaviomaisesti. `setup`-kuva: $h$ on merkitty magneetin keskikohdasta käämin yläreunaan, kuten tekstissä. Turvallisuusohjeet (neodyymimagneetit, tahdistin, ei virtalähdettä) ovat asianmukaiset.

## Scores
| Ulottuvuus | Pisteet | Peruste |
|---|---|---|
| 1 Fysiikka ja matematiikka | 4 | Kaikki on oikein. Mallin $U_\text{max} = cv$ korkeusehto jää vihjeen varaan. |
| 6 Kokeellinen päättely (fysiikan malli ja epävarmuus) | 4 | Vahva: huippuarvo ja pinta-ala on eroteltu ja suureet muunnettu mitattaviksi. Opettajan ohjeesta puuttuu odotettu tulos, ja hajonnan sanoitus on epätarkka. |
