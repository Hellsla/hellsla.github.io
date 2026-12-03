VERDICT: PASS
CONTENT-HASH: c59cf6896e93b44b

# Tiedeauditointi: fy10-kaasu (Kaasun tilanyhtälön kokeellinen tutkiminen)

Tila: audit (full), kierros 1. Tiedostot: `content/fi/tutkimukset/fy10-kaasu/{investigation.json,investigation.md,teacher.md}` ja SVG-kuvat `boyle`, `isokoori` ja `setup`. Hash tarkistettiin alussa ja lopussa (`investigations.py hash`): c59cf6896e93b44b.

## Blocking
Ei yhtään. [Critical] 0, [Major] 0.

## Polish
1. [Minor] **Kelvinmuunnoksen merkintä ei ole yksikköjen osalta johdonmukainen** (investigation.md, Teoriaa lyhyesti). Lainaus: "$T = \theta + 273{,}15\,\text{K}$, missä $\theta$ on celsiuslämpötilan lukuarvo". Jos $\theta$ on paljas luku, oikealla puolella lasketaan yhteen luku ja kelvineinä annettu suure. Kukaan ei luultavasti ymmärrä tätä väärin (luokka C), mutta merkintä on täsmällisempi muodossa $T = (\theta + 273{,}15)\,\text{K}$. Toinen tapa on poistaa sana "lukuarvo" ja kirjoittaa muunnos samoin kuin FY3:n luvussa.

## Checked
- **Mallit ja ehdot.** Boylen ja isokoorisen tilanmuutoksen laeissa on ehtona vakiona pysyvä ainemäärä ja joko $T$ tai $V$, ja ehdot on kerrottu käyttökohdassa. Ideaalikaasumallin rajat (suuri paine, matala lämpötila), kokonaispaine ylipaineen sijaan ja vesihöyryn vaikutus noudattavat suojakaidetta "$p \propto T$ vain harvalle kaasulle, joka on kaukana tiivistymisestä". Mikromallin selitys on mekanismiltaan oikein.
- **Uudelleenlaskenta omalla skriptillä.** Ennusteessa 2 suhde $313{,}15/293{,}15 = 1{,}068$, joten paine ei kaksinkertaistu. $1\,\text{kPa}\cdot\text{ml} = 10^{-3}\,\text{J}$ pitää. Ylipaineen lukemista saadaan vakiotermi $-101{,}3\,\text{kPa}$, kuten tekstissä sanotaan. Kun mukana on letkun tilavuus $V_0 = 1$–$2\,\text{ml}$ ja $V = 20 \to 10\,\text{ml}$, $(1/V, p)$-suoran vakiotermiksi tulee $+9{,}7$ tai $+17{,}8\,\text{kPa}$. Jäännökset ovat negatiivisia päissä, joten pisteet kaartuvat alaspäin, ja asteikolta luettu $pV$ pienenee, kun $V$ pienenee. Kuvaajan $V = \text{vakio}\cdot(1/p) - V_0$ vakiotermi on täsmälleen $-V_0$. Paine on puolitetussa tilavuudessa noin $2\,p_0$ ($202\,\text{kPa}$), ja letku pienentää sitä, joten turvallisuusohje on turvallisella puolella. Hetkellinen adiabaattinen kerroin $2^{1{,}4} \approx 2{,}64$ tukee ohjetta muuttaa tilavuutta rauhallisesti.
- **Virheen suunta isokoorisessa sarjassa.** Kun huoneenlämpöisen kuolleen tilavuuden osuus on 3/125 tai 10/125, kulmakerroin pienenee arvosta $0{,}346$ arvoon $0{,}336$ tai $0{,}316\,\text{kPa/K}$. Nollapaine saavutetaan $-8$ tai $-28\,\text{K}$:ssa, siis alle $0\,\text{K}$:n, kuten teksti ja opettajan ohje sanovat.
- **Epävarmuus.** Suhteelliset epävarmuudet $\Delta(1/V)/(1/V) = \Delta V/V$ ja $pV$:n ja $pV/T$:n suhteellisten epävarmuuksien summa täsmäävät ensimmäiseen kertalukuun. Tarkka ääriarvo poikkeaa alle $0{,}1\,\%$. Myös $\Delta T = \Delta\theta$ pitää. Jyrkin ja loivin suora tuottavat arvion, ja päällekkäiset välit "sopusoinnussa, ei todistettu samoiksi" vastaavat suojakaiteita. Ekstrapoloinnin perusteena on malli, ja epävarmuus pyydetään ilmoittamaan.
- **Kuvat.** `isokoori` on mittakaavassa: vaaka-akselin skaalat ovat $0{,}9505$ ja $0{,}9504$ px/K, ja korkeuksien suhde $1{,}366$ vastaa suhdetta $373/273$. Suora kulkee origon kautta, ja jatke on katkoviivaa. `boyle` on origon kautta kulkeva suora, jonka kulmakerroin on $pV$. `setup` vastaa tekstiä.
- **Johdonmukaisuus.** Teoria, tuki-osat, Laajennus ($pV/T = nR$, $n \approx 8{,}3 \cdot 10^{-4}\,\text{mol}$ $20\,\text{ml}$:ssa, $R = 8{,}31$) ja teacher.md:n virhekäsitykset kertovat saman. Korkeuskorjaus on noin $1{,}2\,\text{kPa}$ 100 metriä kohden, joten "hieman pienempi" pitää. Taso F2/E3 on rehellinen, ja turvallisuusohjeet ovat asianmukaiset.

## Scores
| Ulottuvuus | Pisteet | Peruste |
|---|---|---|
| 1 Fysiikka ja matematiikka | 5 | Jokainen väite, etumerkki ja virheen suunta toistui uudelleenlaskennassa, ja ehdot on kerrottu käyttökohdassa. Ainoa huomautus on pieni merkintäseikka kelvinmuunnoksessa. |
| 6 Kokeellinen päättely (fysiikan malli ja epävarmuus) | 5 | Vakiona pidettävät suureet ja niiden varmistaminen, linearisointi, kuolleen tilavuuden korjausmenetelmä, systemaattisten virheiden suunnat ja epävarmuuden eteneminen ovat oikein ja konkreettisia. |
