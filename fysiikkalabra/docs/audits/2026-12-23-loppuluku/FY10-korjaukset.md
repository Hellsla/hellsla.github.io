# FY10: loppuluvun korjaukset opettajalle (NYT/UUSI)

Raportti on `FY10.md` (PR #1976). Vain suomi: korjatuilla sivuilla ei ole en- eikä fi-easy-versioita. Muutokset odottavat
opettajan hyväksyntää.

## Opettajan päätettäväksi

Kuvat 1 ja 2 rinnakkain: `FY10-kuvat-nyt-uusi.png`.

1. **Hypyn mallikuvaaja (`fy10-hyppy`, kuva `model`).** Kuva muuttui, joten se tarvitsee hyväksynnän.
   - NYT: miinusmerkki on vain ensimmäisessä notkossa.
   - UUSI: myös ponnistuksen lopun alue, jossa voima on painoa pienempi, on väritetty ja merkitty miinuksella. Ilman sitä kuvan
     käyrästä laskettu hyppykorkeus olisi noin 48 % liian suuri. Notkon miinusmerkki on pienempi, jotta se ei osu käyrään.
2. **Hissin nopeuskuvaaja (`fy10-hissi`, kuva `ryominta`).** Kuva muuttui, joten se tarvitsee hyväksynnän.
   - NYT: $v_\text{loppu}$ on merkitty mittauksen loppuun.
   - UUSI: se on merkitty hissin pysähtymishetkeen, kuten teksti sen määrittelee.
3. **Jäähtymisen aloituslämpötila (`fy10-jaahtyminen`), ei muutettu, koska kuuma vesi on turvallisuusasia.** Hieman yli 60-asteinen
   vesi jäähtyy lasissa noin 53–56 asteeseen. Noin 70-asteisella vedellä päästäisiin suunniteltuun 60 asteeseen.
4. **Mikroaaltouunin käyttö (raportin kohta 43)**: kuka uunia saa käyttää.
5. **Raportin neljä turvallisuusehdotusta** (`FY10.md`, oma osio).
6. **Kaksi kuvaluonnosta omassa commitissaan** (voi jättää pois): `FY10-kuvaluonnokset-nyt-uusi.png`.
   - `fy10-vesivoima`, aloituskuva (raportin kohta 41): virtamittari on sarjassa ja jännitemittari kuorman rinnalla.
   - `fy10-kaasu`, laitteistokuva: statiivin koura pitää kolvia kaulasta, kuten teksti vaatii.
7. **`fy10-kaasu`, aloituskuva, luonnos omassa commitissaan:** `FY10-kaasu-aloituskuva-nyt-uusi.png`. Statiivi pitää kolvia ja toisen paineanturin johto ulottuu tietokoneeseen. Samalla laitteistokuvan nimiö "vesihaude" siirtyi irti kolvista.
8. **Laskutarkistuksen FY10-kohdat** (`2026-12-23-hyvaksyntanippu-5/LASKUTARKISTUS.md`, B 873): laserin turvallisuuslause (`fy10-hiuksen-paksuus`), ajanotto (`fy10-heiluri`), virtaaman säätö ja opettajan sivu (`fy10-vesivoima`), viisi riviä taulukoihin ja opettajan sivu (`fy10-hyppy`).

## Ei tehty muista syistä

- Raportin kohta 73: yhteinen `lang/`-tiedosto tarvitsee oman PR:n.
- Pienet (23) ja epävarmat (3) kohdat eivät kuuluneet tehtävään.
- Katselmoijien pienet sanamuotoehdotukset, jotka eivät estä julkaisua, ovat sivujen `review/`-raporteissa.
- `fy10-valaistus`: valaistusvoimakkuudelle ei löytynyt lukua, joten linkkiä ei ole; väite FY7-luvusta poistettiin.

## Esitietolinkit

"Luku puuttuu" -merkinnän tilalla on nyt linkki julkaistuun lukuun:

| Tutkimus | Uudet linkit |
|---|---|
| fy10-aanennopeus | fy5-14, fy5-16 |
| fy10-heiluri | fy5-7, fy5-9, fy5-9 |
| fy10-hitausmomentti | fy5-1 |
| fy10-hiuksen-paksuus | fy7-13, fy5-11, fy5-12 |
| fy10-induktio | fy7-5, fy7-1, fy7-6, fy6-2 |
| fy10-jousivakio | fy5-8, fy5-9 |
| fy10-kondensaattori | fy6-3, fy6-13, fy6-2 |
| fy10-lammonjohtuminen | fy7-9 |
| fy10-mikroaaltouuni | fy5-10, fy5-13, fy7-9 |
| fy10-muuntaja | fy6-6, fy6-2, fy7-5, fy7-8, fy7-7, fy6-15 |
| fy10-paristo | fy6-1, fy6-3, fy6-2 |
| fy10-planck | fy6-2, fy6-14, fy8-1, fy7-9, fy6-12, fy8-6, fy7-13 |
| fy10-resonanssi | fy5-10, fy5-13, fy5-14, fy5-16 |
| fy10-taitekerroin | fy7-10, fy7-12 |
| fy10-tuulivoimala | fy6-6, fy6-2 |
| fy10-uppokuumennin | fy6-6, fy6-2 |
| fy10-valaistus | fy5-15 |
| fy10-vesivoima | fy6-6, fy6-2 |

## Tekstimuutokset (70)

"(ei tekstiä)" tarkoittaa lisäystä.

### fy10-aanennopeus

**1.** `investigation.md`
- NYT: (ei tekstiä)
- UUSI: Muunna ajat ennen sovitusta sekunneiksi ($1\,\text{ms} = 0{,}001\,\text{s}$), niin kulmakertoimen yksikkö on $\text{m/s}$.

### fy10-heiluri

**2.** `investigation.md`
- NYT: Suurella kulmalla heilahdus vaimenee nopeammin, joten mittaa harvempien heilahdusten aika.
- UUSI: Suurella kulmalla heilahdus vaimenee nopeammin, joten aloita ajanotto heti ensimmäisestä alimman kohdan ohituksesta. Mittaa silti kymmenen heilahduksen aika, jotta pieni ero jaksonajoissa erottuu ajanoton epävarmuudesta.

### fy10-hissi

**3.** `investigation.md`
- NYT: **Vihjeitä mittaukseen.** Selvitä ennen hissimatkaa, kumpaan suuntaan anturin pystysuora akseli osoittaa: nosta puhelinta pöydältä nopeasti ylöspäin ja katso, kasvaako vai pieneneekö pystyakselin etumerkillinen lukema (ei pelkkä lukeman suuruus).
- UUSI: **Vihjeitä mittaukseen.** Selvitä ennen hissimatkaa, kumpaan suuntaan anturin pystysuora akseli osoittaa: nosta puhelinta pöydältä nopeasti ylöspäin ja katso, kasvaako vai pieneneekö pystyakselin etumerkillinen lukema (ei pelkkä lukeman suuruus) aivan noston alussa. Kun nosto pysähtyy, lukema muuttuu vastakkaiseen suuntaan.

**4.** `investigation.md`
- NYT: Mikä on laskemasi nopeus lopussa, kun hissi on taas pysähtynyt?
- UUSI: Mikä on laskemasi nopeus hetkellä, jolloin hissi pysähtyy?

**5.** `investigation.md`
- NYT: Loppulepojakson aikana sarake voi vielä kasvaa nopeuden nollakohdan virheen vuoksi, joten sen viimeistä arvoa ei käytetä.
- UUSI: Loppulepojakson aikana sarake voi vielä muuttua nopeuden nollakohdan virheen vuoksi, joten sen viimeistä arvoa ei käytetä.

**6.** `investigation.md`
- NYT: Kun laskennan kesto alusta hissin pysähtymishetkeen on $t_\text{loppu}$ ja $v_\text{loppu}$ on nopeus siinä hetkessä, virhe on $\delta a = \dfrac{v_\text{loppu}}{t_\text{loppu}}$, ja matkaan sen aiheuttama virhe on $\tfrac{1}{2} \cdot \delta a \cdot t_\text{loppu}^2 = \tfrac{1}{2} \cdot |v_\text{loppu}| \cdot t_\text{loppu}$.
- UUSI: Kun laskennan kesto alusta hissin pysähtymishetkeen on $t_\text{loppu}$ ja $v_\text{loppu}$ on nopeus samalla hetkellä, virhe on $\delta a = \dfrac{v_\text{loppu}}{t_\text{loppu}}$, ja matkaan sen aiheuttama virhe on $\tfrac{1}{2} \cdot \delta a \cdot t_\text{loppu}^2 = \tfrac{1}{2} \cdot |v_\text{loppu}| \cdot t_\text{loppu}$.

### fy10-hitausmomentti

**7.** `investigation.md`
- NYT: Jos osa sylinterin energiasta muuttuu matkalla lämmöksi, esimerkiksi vierimisvastuksen takia, tuleeko mittaamastasi hitausmomentista liian suuri vai liian pieni?
- UUSI: Jos osa sylinterin mekaanisesta energiasta muuttuu matkalla sisäenergiaksi, esimerkiksi vierimisvastuksen takia, tuleeko mittaamastasi hitausmomentista liian suuri vai liian pieni?

**8.** `investigation.md`
- NYT: Sylinterin ja tason kosketuskohta on silloin joka hetki levossa tason suhteen, joten lepokitka ei tee työtä eikä muuta mekaanista energiaa lämmöksi.
- UUSI: Sylinterin ja tason kosketuskohta on silloin joka hetki levossa tason suhteen, joten lepokitka ei tee työtä eikä muuta mekaanista energiaa sisäenergiaksi.

**9.** `investigation.md`
- NYT: - Suureen $\dfrac{2g}{a}$ suhteellinen epävarmuus on sama kuin kulmakertoimen, $\dfrac{\Delta a}{a}$.
- UUSI: - Kaikki korkeudet $h$ on laskettu samoista mitoista $H$ ja $L$, joten niiden virhe muuttaa kulmakerrointa mutta ei näy pisteiden hajonnassa. Lisää se kulmakertoimen suhteelliseen epävarmuuteen: $\dfrac{\Delta a}{a} + \dfrac{\Delta H}{H} + \dfrac{\Delta L}{L}$. Tämä summa on suureen $\dfrac{2g}{a}$ suhteellinen epävarmuus.

**10.** `investigation.md`
- NYT: Erotuksen suhteellinen epävarmuus on siksi selvästi suurempi kuin kulmakertoimen suhteellinen epävarmuus.
- UUSI: Erotuksen suhteellinen epävarmuus on siksi selvästi suurempi kuin suureen $\dfrac{2g}{a}$ suhteellinen epävarmuus.

**11.** `teacher.md`
- NYT: FY5 käsittelee pyörimisestä vain momentin ja tasapainon sekä ympyräliikkeen kulmanopeuden.
- UUSI: Ruukkilabran FY5-luvut käsittelevät pyörimisestä vain momentin ja tasapainon sekä ympyräliikkeen jaksonajan ja ratanopeuden; kulmanopeus selitetään tällä sivulla.

### fy10-hiuksen-paksuus

**12.** `investigation.md`
- NYT: (ei tekstiä)
- UUSI: ::: tuki O Ohjatussa työtavassa arvioi kulmakertoimen epävarmuus jyrkimmän ja loivimman suoran menetelmällä. :::

**13.** `teacher.md`
- NYT: **Eriyttäminen.** Työ on fysiikaltaan vaativa, koska diffraktiota ei ole vielä käsitelty julkaistuissa luvuissa; sivu selittää tarvittavan mallin lyhyesti.
- UUSI: **Eriyttäminen.** Työ on fysiikaltaan vaativa. Valon diffraktiota käsitellään luvussa *Valon interferenssi ja diffraktio* (FY7); sivu selittää tarvittavan mallin lyhyesti.

### fy10-hyppy

**14.** `investigation.md`
- NYT: (ei tekstiä)
- UUSI: Negatiivista pinta-alaa on kahdessa kohdassa: kyykistymisen alussa ja aivan ponnistuksen lopussa, kun voima putoaa painon alapuolelle ja edelleen nollaan. Laske pinta-ala irtoamishetkeen asti, älä vain siihen, missä kuvaaja viimeksi leikkaa painon viivan.

**15.** `teacher.md`
- NYT: - Painon alapuolelle jäävä pinta-ala (kyykistymisen alku) jätetään pois tai lasketaan positiiviseksi.
- UUSI: - Painon alapuolelle jäävä pinta-ala (kyykistymisen alku ja ponnistuksen loppu) jätetään pois tai lasketaan positiiviseksi.

### fy10-induktio

**16.** `investigation.json`
- NYT: "tarvittaessa muoviputki ja pehmeä alusta magneetille"
- UUSI: "tarvittaessa muoviputki, statiivi ja pidikkeet putken ja käämin kiinnittämiseen sekä pehmeä alusta magneetille"

**17.** `investigation.md`
- NYT: Määritä jokaisesta kokeesta pulssin **huippuarvo** $U_\text{max}$ ja ensimmäisen pulssin **pinta-ala** $S$ eli jännitteen ja ajan kuvaajan ja aika-akselin väliin jäävä pinta-ala, ja selvitä, miten kumpikin riippuu tutkimastasi tekijästä.
- UUSI: Magneetin kulkiessa käämin läpi voi syntyä useampi pulssi. Määritä jokaisesta kokeesta ensimmäisen pulssin **huippuarvo** $U_\text{max}$ ja **pinta-ala** $S$ eli jännitteen ja ajan kuvaajan ja aika-akselin väliin jäävä pinta-ala, ja selvitä, miten kumpikin riippuu tutkimastasi tekijästä.

### fy10-jaahtyminen

**18.** `investigation.md`
- NYT: Kaada kuuma vesi astiaan, aseta anturi paikalleen ja odota hetki, että anturi ja astia ovat lämmenneet veden lämpöisiksi, ennen kuin aloitat ajanoton.
- UUSI: Sekoita kuumaan veteen viileää vettä niin, että lämpötila on hieman yli $60\,{}^\circ\text{C}$. Kaada vesi astiaan, aseta anturi paikalleen ja odota hetki, että anturi ja astia ovat lämmenneet veden lämpöisiksi, ennen kuin aloitat ajanoton.

### fy10-kaasu

**19.** `investigation.json`
- NYT: (ei tekstiä)
- UUSI: "statiivi ja koura, jotka pitävät lasiastian veden alla",

**20.** `investigation.md`
- NYT: (ei tekstiä)
- UUSI: Ilmaa täynnä oleva astia kelluu, joten kiinnitä se kaulastaan statiivin kouraan.

**21.** `investigation.md`
- NYT: Saman voi tutkia celsiusasteikolla jatkamalla suoraa nollapaineeseen. Tapa on esitetty luvussa [[apua:fy3-13|Absoluuttisen nollapisteen määrittäminen]].
- UUSI: Saman voi tutkia celsiusasteikolla jatkamalla suoraa nollapaineeseen. [[apua:fy3-13|Absoluuttisen nollapisteen määrittäminen]]

**22.** `investigation.md`
- NYT: Laske suure $\dfrac{pV}{T}$ kummankin sarjan mittauksille.
- UUSI: Laske suure $\dfrac{pV}{T}$ kummankin ruiskusarjan mittauksille.

### fy10-kondensaattori

**23.** `investigation.md`
- NYT: Sähköopin kurssin FY6 luvut eivät ole vielä tällä sivustolla, joten tässä on se, mitä tarvitset.
- UUSI: Sähköoppia käsitellään tarkemmin moduulin FY6 luvuissa. Tässä on se, mitä tarvitset.

**24.** `investigation.md`
- NYT: Varautumisessa linearisoidaan erotus $U_0 - u$, ei jännitettä $u$; käytä jännitteenä $U_0$ mitattua loppujännitettä, jota kondensaattorin jännite ei enää ylitä. (Eksponenttimallin sovituksessa vakiotermi $D$ hoitaa tämän itse.) Jätä pois lopun pienet jännitteet, joissa mittarin lukematarkkuus on jo suuri osa jännitteestä.
- UUSI: Varautumisessa linearisoidaan erotus $U_0 - u$, ei jännitettä $u$; käytä jännitteenä $U_0$ mitattua loppujännitettä, jota kondensaattorin jännite ei enää ylitä. (Eksponenttimallin sovituksessa vakiotermi $D$ hoitaa tämän itse.) Jätä pois lopun pisteet, joissa logaritmoitava jännite (purkautumisessa $u$, varautumisessa erotus $U_0 - u$) on niin pieni, että mittarin lukematarkkuus on jo suuri osa siitä. Nollasta ei voi ottaa logaritmia.

**25.** `investigation.md`
- NYT: Kummallakaan tavalla ei ole väliä, mihin kohtaan valitset hetken $t = 0$: eksponenttifunktio pienenee samassa suhteessa jokaisen yhtä pitkän ajan kuluessa, joten aikavakio ei riipu alkuhetken valinnasta.
- UUSI: Sovita malli vain purkautumisen (tai varautumisen) aikaisiin pisteisiin: jätä sovituksesta pois alun tasainen osa, joka on mitattu ennen kytkimen kääntämistä. Kummallakaan tavalla ei ole väliä, mihin purkautumisen tai varautumisen kohtaan valitset hetken $t = 0$: eksponenttifunktio pienenee samassa suhteessa jokaisen yhtä pitkän ajan kuluessa, joten aikavakio ei riipu alkuhetken valinnasta.

**26.** `investigation.md`
- NYT: Ilmoita kapasitanssi muodossa $C = (C \pm \Delta C)\,\mu\text{F}$ ja perustele, miten arvioit epävarmuuden.
- UUSI: Laske jokaisesta mittauksesta kapasitanssi ja sen epävarmuus. Jos eri resistansseilla saadut arvot ovat epävarmuuksien rajoissa samat, ilmoita lopputuloksena niiden keskiarvo muodossa $C = (C \pm \Delta C)\,\mu\text{F}$ ja perustele, miten arvioit epävarmuuden. Jos arvot poikkeavat toisistaan enemmän, ilmoita ne erikseen ja pohdi syytä.

**27.** `teacher.md`
- NYT: Sähköopin moduuli FY6 ei ole vielä julkaistu, joten sivun teoriaosa on kirjoitettu niin, että työn voi tehdä ennen sitä.
- UUSI: Sivun teoriaosa on kirjoitettu niin, että työn voi tehdä ennen sähköopin moduulia FY6.

### fy10-lammonjohtuminen

**28.** `investigation.md`
- NYT: (ei tekstiä)
- UUSI: Jätä kuitenkin yhteen metallisauvaan lyhyt kohta ilman teippiä mittauskohdan ulkopuolelle: sen avulla testaat ennusteesi 2.

**29.** `investigation.md`
- NYT: Ota lämpökamerakuva heti, kun kappaleet on laskettu veteen, ja sen jälkeen minuutin välein noin kymmenen minuutin ajan.
- UUSI: Ota ensimmäinen lämpökamerakuva juuri ennen kuin lasket kappaleet veteen: siitä saat kunkin kappaleen alkulämpötilan $T_0$, joka kirjataan riville $t = 0$. Käynnistä ajanotto, kun lasket kappaleet veteen, ja ota sen jälkeen kuva minuutin välein noin kymmenen minuutin ajan.

**30.** `investigation.md`
- NYT: Kun mittaus on valmis ja kappaleet ovat jäähtyneet huoneen lämpötilaan, toista mittaus niin, että kappaleiden järjestys astiassa on vaihdettu.
- UUSI: Kun mittaus on valmis ja kappaleet ovat jäähtyneet huoneen lämpötilaan, lämmitä vesi samaan alkulämpötilaan kuin ensimmäisellä kerralla ja toista mittaus niin, että kappaleiden järjestys astiassa on vaihdettu.

### fy10-leikkiauto

**31.** `investigation.md`
- NYT: Jos häviävä osuus on sama kaikilla korkeuksilla, malli on $v^2 = kh$, missä kulmakerroin $k$ on pienempi kuin $2g$.
- UUSI: Jos osuus, joka ei näy nopeudessa, on sama kaikilla korkeuksilla, malli on $v^2 = kh$, missä kulmakerroin $k$ on pienempi kuin $2g$.

**32.** `investigation.md`
- NYT: Silloin kulmakertoimen yksikkö on $\dfrac{\text{m}^2/\text{s}^2}{\text{m}} = \text{m/s}^2$, kiihtyvyyden yksikkö, ja häviöttömässä tilanteessa kulmakerroin olisi $2g$. Jos kulmakerroin $k$ on pienempi, osuus $\dfrac{k}{2g}$ potentiaalienergiasta näkyy auton nopeudessa.
- UUSI: Silloin kulmakertoimen yksikkö on $\dfrac{\text{m}^2/\text{s}^2}{\text{m}} = \text{m/s}^2$, kiihtyvyyden yksikkö, ja jos kaikki energia näkyisi auton nopeudessa, kulmakerroin olisi $2g$. Jos kulmakerroin $k$ on pienempi ja suora kulkee origon kautta, osuus $\dfrac{k}{2g}$ potentiaalienergiasta näkyy auton nopeudessa. Jos suoralla on vakiotermi, selvitä ensin sen syy. Jos korkeus on mitattu auton eri kohdista, osuus on edelleen $\dfrac{k}{2g}$. Jos auto menettää vaakasuoralla radalla energiaa saman verran joka korkeudelta, osuus riippuu korkeudesta: laske se silloin mittauspisteestä lausekkeella $\dfrac{v^2}{2gh}$. Kulmakertoimesta saatu $\dfrac{k}{2g}$ kertoo tällöin vain, kuinka suuri osa lisäkorkeuden tuomasta energiasta näkyy nopeudessa.

**33.** `investigation.md`
- NYT: Kuvaajan sovitukseen ja $v^2$-sarakkeen laskemiseen käytä Graphical Analysis Pro -ohjelmaa.
- UUSI: Kuvaajan sovitukseen ja laskettujen sarakkeiden tekemiseen käytä Graphical Analysis Pro -ohjelmaa.

**34.** `investigation.md`
- NYT: (ei tekstiä)
- UUSI: Jos osuus riippuu korkeudesta, ilmoita, mille lähtökorkeudelle laskit sen.

**35.** `investigation.md`
- NYT: (ei tekstiä)
- UUSI: Jos laskit osuuden mittauspisteestä, sen suhteellinen epävarmuus on enintään $2\cdot\dfrac{\Delta v}{v} + \dfrac{\Delta h}{h}$.

**36.** `investigation.md`
- NYT: Onko kulmakerroin epävarmuuksineen sopusoinnussa häviöttömän mallin kanssa, vai näkyykö tuloksissa energiahäviöitä, ja mihin auton potentiaalienergia silloin joutui?
- UUSI: Onko kulmakerroin epävarmuuksineen sopusoinnussa johtamasi mallin kanssa, vai jääkö osa energiasta näkymättä auton nopeudessa, ja mihin auton potentiaalienergia silloin joutui?

**37.** `investigation.md`
- NYT: - **Johtopäätökset ja luotettavuus:** tukivatko mittaukset hypoteesia, ja mitkä konkreettiset epävarmuuden lähteet ja energiahäviöt selittävät poikkeamat mallista.
- UUSI: - **Johtopäätökset ja luotettavuus:** tukivatko mittaukset hypoteesia, ja mitkä konkreettiset epävarmuuden lähteet, energiahäviöt ja pyörien pyörimisen energia selittävät poikkeamat mallista.

**38.** `investigation.md`
- NYT: Jos kulmakertoimet eroavat, mikä energiahäviö voisi selittää eron?
- UUSI: Jos kulmakertoimet eroavat, mikä voisi selittää eron: energiahäviöt vai pyörien pyörimisen energian erilainen osuus?

**39.** `teacher.md`
- NYT: Häviöttömässä mallissa massa supistuu; laajennuksessa mahdolliset erot johtuvat häviöistä, joiden osuus voi riippua autosta.
- UUSI: Häviöttömässä mallissa massa supistuu; laajennuksessa mahdolliset erot johtuvat häviöistä ja pyörien pyörimisen energiasta, joiden osuus voi riippua autosta.

### fy10-liikemaara

**40.** `investigation.md`
- NYT: Kirjoita nopeuksiin etumerkki, joka vastaa yhteistä positiivista suuntaa.
- UUSI: Tee kaksi samanlaista taulukkoa: kirjaa ensimmäiseen nopeudet sellaisina kuin anturit ne näyttävät ja toiseen nopeudet, joiden etumerkki vastaa yhteistä positiivista suuntaa. Merkitse sarakkeeseen "törmäys" myös törmäyksen tyyppi.

**41.** `investigation.md`
- NYT: Lisää taulukkoon sarakkeet $p_\text{kok} = m_1 v_1 + m_2 v_2$, $p_\text{kok}' = m_1 v_1' + m_2 v_2'$ ja niiden erotus $p_\text{kok}' - p_\text{kok}$.
- UUSI: Lisää jälkimmäiseen taulukkoon, jossa nopeuksilla on yhteinen positiivinen suunta, sarakkeet $p_\text{kok} = m_1 v_1 + m_2 v_2$, $p_\text{kok}' = m_1 v_1' + m_2 v_2'$ ja niiden erotus $p_\text{kok}' - p_\text{kok}$.

### fy10-liukukitka

**42.** `investigation.md`
- NYT: Jos suora ei kulje origon kautta, syynä voi olla esimerkiksi se, että alkunopeus on luettu ennen kuin työntö on loppunut tai eri hetkeltä kuin paikka $x_0$.
- UUSI: Jos suora ei kulje origon kautta, syynä voi olla esimerkiksi se, että alkunopeus on luettu ennen kuin työntö on loppunut tai eri hetkeltä kuin vaunun paikka, josta pysähtymismatka alkaa.

### fy10-mikroaaltouuni

**43.** `investigation.md`
- NYT: Etsi ainakin kolme riviä, joissa on vähintään neljä sulanutta kohtaa samalla suoralla, ja mittaa jokaisesta rivistä ensimmäisen ja viimeisen kohdan keskikohtien välinen etäisyys $L$.
- UUSI: Etsi ainakin kolme riviä, joissa on vähintään kolme sulanutta kohtaa samalla suoralla, mieluiten neljä, jos lautaselle mahtuu, ja mittaa jokaisesta rivistä ensimmäisen ja viimeisen kohdan keskikohtien välinen etäisyys $L$.

**44.** `investigation.md`
- NYT: (ei tekstiä)
- UUSI: Jos toleranssia ei ole ilmoitettu ja kilvessä on noin $2{,}45\,\text{GHz}$, käytä arviota $\Delta f = 0{,}05\,\text{GHz}$: uunien taajuusalue on $2{,}4\text{–}2{,}5\,\text{GHz}$.

### fy10-muotokerroin

**45.** `investigation.json`
- NYT: "kevyt ja kooltaan suuri pallo, esimerkiksi ilmapallo tai kevyt jumppapallo",
- UUSI: "kevyt ja kooltaan suuri pallo, esimerkiksi täytetty ilmapallo",

**46.** `investigation.md`
- NYT: Painava jumppapallo tarvitsee usean metrin pudotuksen.
- UUSI: Täysikokoinen jumppapallo ei yleensä ehdi saavuttaa rajanopeutta edes usean metrin pudotuksessa.

### fy10-muuntaja

**47.** `investigation.md`
- NYT: Ensiökäämille tulo $U_1 I_1$ ei kuitenkaan ole aivan sama kuin käämiin tuleva teho: osa ensiövirrasta vain magnetoi rautasydäntä, ja sen kuljettama energia palaa jännitelähteeseen saman jakson aikana.
- UUSI: Ensiökäämille tulo $U_1 I_1$ ei kuitenkaan ole sama kuin käämiin tuleva teho, ja ero voi olla suuri, kun kuormitus on pieni: osa ensiövirrasta vain magnetoi rautasydäntä, ja sen kuljettama energia palaa jännitelähteeseen saman jakson aikana.

**48.** `investigation.md`
- NYT: Mittaa ensin toisiojännite ilman kuormaa.
- UUSI: Mittaa ensin ensiöjännite $U_1$ ja toisiojännite $U_2$ ilman kuormaa.

**49.** `investigation.md`
- NYT: **Osa B.** Kirjaa taulukon yläpuolelle käämien kierrosluvut ja toisiojännite ilman kuormaa.
- UUSI: **Osa B.** Kirjaa taulukon yläpuolelle käämien kierrosluvut sekä ensiö- ja toisiojännite ilman kuormaa.

**50.** `investigation.md`
- NYT: (ei tekstiä)
- UUSI: Vertaa myös suhdetta $U_2/U_1$ ilman kuormaa ja kuormitettuna: jos ensiöjännite muuttui, osa toisiojännitteen muutoksesta johtuu siitä eikä muuntajasta.

**51.** `teacher.md`
- NYT: Koska induktiota ja sähkötehoa käsittelevät luvut (FY6, FY7) eivät ole vielä julkaistuja, sivu selittää tarvittavat periaatteet lyhyesti; käy ne tarvittaessa läpi ennen työtä.
- UUSI: Induktiota ja sähkötehoa käsitellään moduuleissa FY6 ja FY7. Sivu selittää tarvittavat periaatteet lyhyesti; käy ne tarvittaessa läpi ennen työtä.

### fy10-planck

**52.** `investigation.json`
- NYT: "tasajännitelähde (pienjännite)",
- UUSI: "säädettävä tasajännitelähde (pienjännite)",

**53.** `investigation.md`
- NYT: Tämän työn fysiikkaa käsitellään tarkemmin moduuleissa FY6–FY8, joita ei ole vielä julkaistu Ruukkilabrassa.
- UUSI: Tämän työn fysiikkaa käsitellään tarkemmin moduuleissa FY6–FY8.

**54.** `investigation.md`
- NYT: **Ohjattu.** Mittaat jokaisesta LEDistä sarjan, jossa muutat LEDin jännitettä $U$ säätämällä virtalähdettä tai säädettävää vastusta ja luet joka kerta jännitteen $U$ ja sähkövirran $I$.
- UUSI: **Ohjattu.** Mittaat jokaisesta LEDistä sarjan, jossa muutat LEDin jännitettä $U$ säätämällä virtalähteen jännitettä nollasta ylöspäin ja luet joka kerta jännitteen $U$ ja sähkövirran $I$. Säädettävällä vastuksella voit hienosäätää virtaa, mutta pelkästään sillä LEDin jännitettä ei saa nollaan.

**55.** `investigation.md`
- NYT: Kynnysjännitteen epävarmuuden voit arvioida sovittamalla jyrkkään osaan jyrkimmän ja loivimman sopivan suoran ja katsomalla, kuinka paljon niiden leikkauskohdat eroavat.
- UUSI: Kynnysjännitteen epävarmuuden voit arvioida sovittamalla jyrkkään osaan jyrkimmän ja loivimman sopivan suoran: epävarmuus $\Delta U_\text{k}$ on niiden leikkauskohtien erotuksen puolikas.

**56.** `investigation.md`
- NYT: Ohjatussa työtavassa käytä kulmakertoimen epävarmuutena jyrkimmän ja loivimman suoran menetelmää.
- UUSI: Ohjatussa työtavassa arvioi kulmakertoimen epävarmuus jyrkimmän ja loivimman suoran menetelmällä.

### fy10-resonanssi

**57.** `teacher.md`
- NYT: Ruukkilabran FY5-luvut eivät ole vielä julkaistuja, joten sivun lyhyt teoria korvaa ne; seisova aalto kannattaa tarvittaessa näyttää ennen työtä esimerkiksi köydellä tai jousella.
- UUSI: Seisovaa aaltoa ja ääntä käsitellään moduulissa FY5; sivun lyhyt teoria riittää, jos moduulia ei ole vielä opiskeltu. Seisova aalto kannattaa tarvittaessa näyttää ennen työtä esimerkiksi köydellä tai jousella.

### fy10-taitekerroin

**58.** `investigation.md`
- NYT: (ei tekstiä)
- UUSI: ::: tuki O Ohjatussa työtavassa arvioi kulmakertoimen epävarmuus jyrkimmän ja loivimman suoran menetelmällä. :::

**59.** `teacher.md`
- NYT: Moduuli FY7 ei ole vielä Ruukkilabrassa, joten sivun lyhyt teoriaosuus korvaa sen tässä työssä.
- UUSI: Taittumista käsitellään moduulissa FY7; sivun lyhyt teoriaosuus riittää, jos moduulia ei ole vielä opiskeltu.

### fy10-tuulivoimala

**60.** `investigation.md`
- NYT: Generaattoriin kytketty kuorma, tässä kuormitusvastus, muuntaa sähköenergian lämmöksi.
- UUSI: Generaattoriin kytketty kuorma, tässä kuormitusvastus, muuntaa sähköenergian sisäenergiaksi, joka siirtyy lämpönä ympäristöön.

**61.** `investigation.md`
- NYT: Roottorin läpi virtaavan tuulen teho on
- UUSI: Häiriötön tuuli, jota roottori ei ole vielä hidastanut, kuljettaisi roottorin pyyhkäisemän pinta-alan läpi tehon

**62.** `investigation.md`
- NYT: Edes ihanteellinen roottori ei voi muuttaa käyttökelpoiseksi kuin noin $59\ \%$ läpi virtaavan tuulen tehosta, koska ilman on päästävä virtaamaan pois roottorin takaa.
- UUSI: Edes ihanteellinen roottori ei voi muuttaa käyttökelpoiseksi kuin noin $59\ \%$ häiriöttömän tuulen tehosta $P_\text{tuuli}$, koska ilman on päästävä virtaamaan pois roottorin takaa.

### fy10-uppokuumennin

**63.** `investigation.md`
- NYT: Se ei ole itsestään selvää: lämmin vesi luovuttaa ympäristöön sitä enemmän lämpöä, mitä suurempi on sen ja huoneilman lämpötilaero, ja lämmityksen alussa kuumennin ja astia lämpenevät ennen kuin vesi ehtii lämmetä.
- UUSI: Se ei ole itsestään selvää: lämmin vesi luovuttaa ympäristöön sitä enemmän lämpöä, mitä suurempi on sen ja huoneilman lämpötilaero, ja lämmityksen alussa kuumennin lämpenee ennen kuin vesi ehtii lämmetä.

**64.** `investigation.md`
- NYT: **Kuvaajan alku ja loppu.** Lämmityksen alussa kuumennin, astia ja lämpömittari lämpenevät, ennen kuin vesi ja lämpömittarin lukema ehtivät seurata. Siksi ensimmäiset pisteet voivat jäädä suoran alapuolelle, ja suora voi leikata akselin muualla kuin origossa. Tämä ei muuta suoran osan kulmakerrointa.
- UUSI: **Kuvaajan alku ja loppu.** Lämmityksen alussa kuumennin lämpenee ensin, ja vesi ja lämpömittarin lukema seuraavat viiveellä. Siksi $Q$ kasvaa aluksi hitaammin kuin myöhemmin, ja vasta sen jälkeen pisteet asettuvat suoralle. Kun $Q$ piirretään $E$:n funktiona, suoraan osaan sovitettu suora leikkaa silloin pystyakselin origon alapuolella, ja aivan ensimmäiset pisteet voivat jäädä tämän suoran yläpuolelle. Viive ei muuta suoran osan kulmakerrointa.

**65.** `investigation.md`
- NYT: (ei tekstiä)
- UUSI: Puhtaimmin eristyksen vaikutusta voit tutkia, kun poistat vain kannen. Jos vaihdat kalorimetrin dekantterilasiin, myös astian lämpökapasiteetti muuttuu: lasin lämpenemiseen kuluu eri määrä energiaa kuin kalorimetrin sisäastian lämpenemiseen, joten eristys selittää erosta vain osan.

### fy10-vesivoima

**66.** `investigation.json`
- NYT: "vesiastia, jonka voi asettaa turbiinia korkeammalle, ja letku",
- UUSI: "vesiastia, jonka voi asettaa turbiinia korkeammalle, ja letku, jossa on hana tai vaihdettavia suuttimia virtaaman säätämiseen",

**67.** `investigation.json`
- NYT: "kuormavastus tai pienoislamppu (ei LEDiä eikä moottoria) sekä johtimia",
- UUSI: "kuormavastus tai pienoislamppu (ei LEDiä eikä moottoria) sekä johtimia; laajennukseen usea erisuuruinen vastus",

**68.** `investigation.md`
- NYT: Tee mittaus ainakin viidellä eri arvolla.
- UUSI: Huomaa, että kun nostat ylempää astiaa, vesi virtaa samasta letkusta nopeammin: jos muutat putouskorkeutta, säädä virtaama joka korkeudella samaksi suuttimen koolla (mitä korkeammalla astia on, sitä pienempi suutin) ja tarkista se mittaamalla $\dfrac{\Delta m}{\Delta t}$. Älä säädä sitä hanalla: silloin lisäkorkeuden energia muuttuisi hanassa sisäenergiaksi eikä päätyisi turbiinille. Jos suuttimia ei voi vaihtaa, anna virtaaman muuttua, mittaa se joka korkeudella ja kerro raportissa, että molemmat muuttuivat. Tee mittaus ainakin viidellä muutettavan suureen arvolla.

### tvt-taulukkolaskenta

**69.** `guide.md`
- NYT: Trigonometriset funktiot käyttävät radiaaneja, joten muunna asteina mitattu kulma ensin radiaaneiksi.
- UUSI: Trigonometriset funktiot käyttävät radiaaneja, joten muunna asteina mitattu kulma ensin radiaaneiksi kertomalla se luvulla $\tfrac{\pi}{180^\circ}$. Jos kulmasarakkeen nimi on `a` ja kulmat ovat asteina, sinin lauseke on `sin("a"*3.14159/180)`. Tarkista: kulman $30^\circ$ sini on $0{,}5$.

**70.** `guide.md`
- NYT: (ei tekstiä)
- UUSI: Kokeile yhdellä luvulla, hyväksyykö taulukko pisteen vai pilkun, ja vaihda erotin kaikkiin lukuihin ennen liittämistä.
