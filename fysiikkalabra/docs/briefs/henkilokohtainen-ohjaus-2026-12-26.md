# Henkilökohtainen oppimisen ohjaus: opettajan toimeksianto (2026-12-26)

Työjonon rivi 115. Opettaja 2026-12-26: "laita muistiin". Toteutusta ei ole aloitettu. Alla teksti sanatarkasti.

## Koordinaattorin huomiot (eivät ole osa toimeksiantoa)

Tarkista vaiheessa 1 ainakin nämä valmiit osat, jotta rinnakkaista järjestelmää ei synny:

- `templates/omaarvio.js`: Oma itsearvio -matriisi moduulisivulla (lause tavoite-1, -2, … lukua kohti)
- `templates/selfassess.js`: Sovella-tehtävien pisteytys ja linkit lukuihin
- `templates/valmentaja.js`: FY9-valmentaja (yritysten loki, osaamismalli ja suositukset; `docs/FY9_ADAPTIVE_PLAN.md`)
- `templates/kortit.js`: Käsitetakomon kortit ("Osasin" / "Kertaa myöhemmin", kertauksen portaat)
- `templates/edistyminen.js`, `siirto.js`, `qr-siirto.js`: varmuuskopio ja QR-siirto
- työjonon rivi 25 (yksilöllinen oppimispolku, pilotti FY1) sekä rivit 82.4 ja 86.11–86.12: sama aihe, yhdistetään tähän tai suljetaan opettajan päätöksellä

Uudet käyttöliittymätekstit ja ulkoasu hyväksytetään opettajalla ennen julkaisua.

## Toimeksianto

````text
Toimi kokeneena frontend-kehittäjänä, oppimisteknologian
asiantuntijana ja LOPS 2019 -lukiofysiikan pedagogisena
suunnittelijana.

PROJEKTI: Ruukkilab.fi

TAVOITE

Toteuta Ruukkilabiin henkilökohtainen oppimisen ohjaus,
joka yhdistää kolme ominaisuutta:

1. Tehtävien suorittamisen ja osoitetun osaamisen erottaminen.
2. Automaattinen hajautettu kertaus (spaced repetition).
3. Interaktiivinen itsearviointimatriisi, joka ohjaa opiskelijan
   suoraan sopivaan harjoitteluun.

Toteuta nämä yhtenä johdonmukaisena järjestelmänä, joka hyödyntää
nykyistä oppimateriaalia ja nykyisiä käyttöliittymäkomponentteja.

Aloita FY4-moduulin luvuista 1–3 pilottina. Suunnittele kuitenkin
arkkitehtuuri niin, että ominaisuudet voidaan myöhemmin ottaa
käyttöön kaikissa FY1–FY8-moduuleissa ilman ohjelmalogiikan
kopioimista.

============================================================
VAIHE 1 – NYKYISEN TOTEUTUKSEN ANALYYSI
============================================================

Tutki ensin projektin lähdekoodi, dokumentaatio ja mahdolliset
AGENTS.md- ja CLAUDE.md-ohjeet.

Selvitä erityisesti:

- Miten moduulit ja oppitunnit muodostetaan?
- Miten tehtävät ja niiden tunnisteet määritellään?
- Miten oppimistavoitteet tallennetaan?
- Miten tehtävien tarkistaminen toimii?
- Miten monivalinnat ja numeeriset tehtävät käsitellään?
- Miten vihjeiden avaaminen toimii?
- Miten vastausten ja malliratkaisujen näyttäminen toimii?
- Miten itsearviointimatriisi muodostetaan?
- Miten tehtävien etenemisseuranta toimii?
- Miten tiedot tallennetaan selaimeen?
- Miten tiedostotallennus, palautus ja QR-siirto toimivat?
- Onko järjestelmässä jo osaamiseen perustuvaa harjoittelua,
  kertausalgoritmeja tai henkilökohtaisia suosituksia?
- Mitä yhteisiä komponentteja, tyylejä ja tietorakenteita
  voidaan hyödyntää?

Älä oleta minkään ominaisuuden puuttuvan ennen lähdekoodin
tarkistamista.

Jos jokin pyydetyistä ominaisuuksista on jo toteutettu,
hyödynnä, täydennä tai yhdistä nykyistä toteutusta.

Älä rakenna rinnakkaista järjestelmää olemassa olevan tilalle.

Esitä lyhyt analyysi nykyisestä arkkitehtuurista ja
toteutussuunnitelma. Jatka sen jälkeen suoraan toteutukseen.

============================================================
VAIHE 2 – YHTEINEN OPPIMISTAVOITEMALLI
============================================================

Hyödynnä nykyisiä "Tällä tunnilla opit" -oppimistavoitteita.

Jokaisella oppimistavoitteella tulee olla pysyvä yksilöllinen
tunniste.

Yhdistä tehtävät yhteen tai useampaan oppimistavoitteeseen
pedagogisen sisällön perusteella.

Esimerkiksi FY4:n ensimmäisessä luvussa:

fy4-1-t1
Paikka ajan funktiona.

fy4-1-t2
Siirtymän ja nopeuden laskeminen etumerkkeineen.

fy4-1-t3
Nopeuden määrittäminen paikan ja ajan kuvaajan
kulmakertoimesta.

Käytä todellisia nykyisiä oppimistavoitteita, tehtäviä,
tunnisteita ja sisältöjä. Yllä olevat tunnisteet ovat
havainnollistavia esimerkkejä.

Mahdollista oppimistavoitteelle seuraavat yhteydet:

- oppitunti
- teoriaosio
- simulaatio
- soveltuva esimerkki
- perustehtävät
- ydintehtävät
- soveltavat tehtävät
- kertaamiseen soveltuvat tehtävät
- mahdolliset aikaisemmat pohjatiedot

Esimerkkitietorakenne:

{
  "id": "fy4-1-t2",
  "lesson": "fy4-1",
  "title": "Siirtymä ja nopeus etumerkkeineen",
  "theoryAnchor": "...",
  "simulationAnchor": "...",
  "exampleIds": [],
  "taskIds": [],
  "reviewTaskIds": []
}

Sovita tietorakenne nykyiseen arkkitehtuuriin.

Älä kopioi oppimateriaalia uuteen tietorakenteeseen, jos
olemassa olevaan sisältöön voidaan viitata tunnisteella.

Älä luokittele tehtäviä pelkästään niiden järjestysnumeron
tai otsikon perusteella. Tutki tehtävien fysikaalinen sisältö.

Tee tarkistus, joka löytää puuttuvat tunnisteet, rikkinäiset
viittaukset ja päällekkäiset ID:t.

============================================================
VAIHE 3 – SUORITTAMISEN JA OSAAMISEN EROTTAMINEN
============================================================

Säilytä nykyinen tehtävälaskuri, tehtävätavoite,
etenemiskuvaaja ja tehtävien suorituslogiikka ennallaan.

Lisää niiden rinnalle erillinen harjoittelutulosten seuranta.

Seuraa mahdollisuuksien mukaan seuraavia tapahtumia:

- tehtävään vastaaminen
- vastauksen oikeellisuus
- väärien yritysten määrä
- vihjeiden avaaminen
- avatun vihjeen taso
- oikean vastauksen näyttäminen
- malliratkaisun näyttäminen
- ensimmäinen itsenäinen onnistuminen
- tehtävän uusi harjoittelukerta
- viimeisin harjoitteluajankohta

Luokittele tehtäväsuoritukset seuraavasti:

1. Itsenäisesti oikein
   Opiskelija ratkaisi tehtävän oikein ilman vihjeitä tai
   oikean vastauksen katsomista kyseisellä harjoittelukerralla.

2. Vihjeiden avulla oikein
   Opiskelija ratkaisi tehtävän oikein vihjeiden avaamisen
   jälkeen.

3. Vastauksen tai malliratkaisun avulla
   Opiskelija avasi vastauksen tai malliratkaisun ennen
   itsenäistä onnistumista.

4. Vielä harjoiteltavaa
   Opiskelija vastasi väärin eikä ole vielä onnistunut.

5. Ei arvioitu
   Opiskelija on tallentanut oman ratkaisunsa, mutta
   automaattista oikeellisuustietoa ei ole saatavilla.

6. Ei aloitettu
   Tehtävästä ei ole suoritustietoja.

TÄRKEÄT PEDAGOGISET SÄÄNNÖT:

- Vihjeiden käyttämisestä ei rangaista.
- Tehtävätavoitteeseen laskeminen ei muutu.
- Malliratkaisun avaaminen oikean vastauksen jälkeen ei
  heikennä aiempaa itsenäistä suoritusta.
- Pelkkä malliratkaisun katsominen ei osoita osaamista.
- Vanhojen suoritusten oikeellisuutta ei saa keksiä.
- Avoimia tehtäviä ei tulkita automaattisesti oikeiksi.
- Yksi onnistuminen ei yksin osoita koko oppimistavoitteen
  hallintaa.
- Aikaisempi avuntarve ei saa lukita opiskelijaa pysyvästi
  alempaan luokkaan.
- Pelkkä sivun päivittäminen ei saa nollata avattuja vihjeitä
  tai muodostaa uutta itsenäistä suoritusta.
- Saman vastauksen välitön uudelleen syöttäminen ei saa
  muodostaa harhaanjohtavaa näyttöä osaamisesta.
- Suosi uutta vastaavaa tehtävää osaamisen vahvistamisessa.

Lisää nykyisen etenemisen yhteyteen hillitty, tarvittaessa
avattava yhteenveto:

Harjoittelun tulokset

28  Itsenäisesti oikein
10  Vihjeiden avulla oikein
 4  Malliratkaisun avulla
 3  Vielä harjoiteltavaa
 2  Ei arvioitu

[ Harjoittele uudelleen ]

Käytä todellisia tietoja. Älä näytä esimerkkilukuja
tuotantokäyttöliittymässä.

Käytä värejä, symboleita ja tekstiä yhdessä.
Älä välitä tietoa pelkästään värillä.

============================================================
VAIHE 4 – INTERAKTIIVINEN ITSEARVIOINTIMATRIISI
============================================================

Säilytä nykyinen itsearviointimatriisi, sen visuaalinen ilme,
rakenne, värit ja opiskelijan antamat arviot.

Tee matriisin jokaisesta oppimistavoitetta vastaavasta ruudusta
interaktiivinen tai täydennä jo olemassa olevaa toimintoa.

Ruudun valitseminen avaa matriisin alapuolelle tai sen
yhteyteen oppimistavoitekohtaisen harjoittelupaneelin.

Esimerkki:

--------------------------------------------------

FY4 · Luku 1 · Oppimistavoite 2

Siirtymän ja nopeuden laskeminen etumerkkeineen

Oma arviosi: Tarvitsen harjoitusta

Harjoittelun tulokset:
2 itsenäisesti oikein
1 vihjeiden avulla
2 vielä harjoiteltavaa

Kertaa aihe

[ Lue teoria ]
[ Tutki simulaatiolla ]
[ Katso esimerkki ]

Harjoittele

[ Aloita perustehtävä ]
[ Harjoittele lisää ]
[ Testaa osaaminen uudelleen ]

--------------------------------------------------

Kaikkien toimintojen tulee johtaa todellisiin kyseiseen
oppimistavoitteeseen liittyviin sisältöihin.

Suosi suoraa siirtymistä oikeaan sisältökohtaan, ei pelkästään
oppitunnin alkuun.

Jos sopivaa sisältöä ei ole, älä näytä toimimatonta painiketta.

Opiskelijan itsearvio on aina opiskelijan oma arvio.

Järjestelmä ei saa muuttaa itsearviointiruudun väriä tai
arvoa automaattisesti tehtäväsuoritusten perusteella.

Näytä opiskelijan oma arvio ja tehtäväsuorituksiin perustuva
harjoittelutieto erillisinä.

Mahdollista myös harjoittelu sen jälkeen, kun opiskelija
valitsee oppitunnin lopussa itsearviointivaihtoehdon, joka
ilmaisee harjoittelun tarvetta.

============================================================
VAIHE 5 – HENKILÖKOHTAISET HARJOITTELUSUOSITUKSET
============================================================

Yhdistä opiskelijan itsearviointi ja arvioitavissa olevat
tehtäväsuoritukset.

Käytä läpinäkyvää sääntöpohjaista logiikkaa.

Esimerkkitilanteet:

OMA ARVIO: Osaan
TEHTÄVÄT: Useita itsenäisiä onnistumisia
SUOSITUS:
"Voit siirtyä eteenpäin."

OMA ARVIO: Osaan
TEHTÄVÄT: Toistuvia vaikeuksia
SUOSITUS:
"Varmista osaamisesi vielä yhdellä tehtävällä."

OMA ARVIO: Tarvitsen harjoitusta
TEHTÄVÄT: Useita itsenäisiä onnistumisia
SUOSITUS:
"Olet ratkaissut tehtäviä itsenäisesti. Kokeile vielä yhtä."

OMA ARVIO: Tarvitsen harjoitusta
TEHTÄVÄT: Toistuvia vaikeuksia
SUOSITUS:
"Kertaa esimerkki ja harjoittele perustehtävällä."

OMA ARVIO: Ei annettu
TEHTÄVÄT: Ei riittävästi tietoa
SUOSITUS:
"Voit aloittaa oppitunnista."

Älä tee vahvoja päätelmiä yksittäisestä tehtävästä.

Käytä vähintään kolmea erillistä arvioitavaa
tehtävähavaintoa ennen vahvaa osaamista koskevaa suositusta.

Tee raja-arvoista keskitetysti määriteltäviä.

Älä esitä keinotekoisen tarkkoja osaamisprosentteja,
arvosanaennusteita tai diagnooseja.

Opiskelijan tulee voida ymmärtää, miksi tiettyä harjoitusta
suositellaan.

============================================================
VAIHE 6 – HAJAUTETTU KERTAUS
============================================================

Toteuta automaattinen hajautettu kertaus otsikolla:

"Muistatko vielä?"

Perusta kertaus oppimistavoitteisiin ja tehtäväsuorituksiin.

Käytä aluksi seuraavaa konfiguroitavaa kertausaikataulua:

1. itsenäinen onnistuminen → 1 päivä
2. itsenäinen onnistuminen → 3 päivää
3. itsenäinen onnistuminen → 7 päivää
4. itsenäinen onnistuminen → 14 päivää
5. itsenäinen onnistuminen → 30 päivää
6. itsenäinen onnistuminen → 60 päivää

Vihjeen avulla ratkaistu tehtävä:
- aikaista kertausta
- laske tarvittaessa kertaustasoa yhdellä

Väärä vastaus:
- tarjoa korjaavaa palautetta
- ajoita uusi kertaus seuraavalle päivälle

Malliratkaisun avulla suoritettu tehtävä:
- tarjoa seuraavaksi vastaavaa perustehtävää

Toteutuksen vaatimukset:

- Kertausaikataulu perustuu oppimistavoitteeseen.
- Kertaustaso ei nouse monta kertaa saman harjoittelukerran
  aikana.
- Käytä paikallisia kalenteripäiviä.
- Huomioi aikavyöhykkeet ja kesäajan vaihtuminen.
- Älä muodosta päällekkäisiä kertauksia.
- Älä tarjoa opiskelijalle aiheita, joita hän ei ole vielä
  opiskellut.
- Suosi eri tehtävää samasta oppimistavoitteesta.
- Suosi lyhyitä käsitteellisiä ja numeerisia tehtäviä.
- Älä muuta alkuperäisten tehtävien tietoja.
- Älä laske samaa tehtävää kahdesti moduulin tehtävätavoitteeseen.
- Keskeytetty kertaus voidaan jatkaa myöhemmin.
- Kertaus on vapaaehtoinen.
- Kertauksen ohittaminen ei heikennä osaamistietoja.
- Älä muodosta stressaavaa rästitehtävälistaa.
- Näytä enintään kolme päivittäistä kertaustehtävää.

Priorisoi seuraavasti:

1. Aiemmin vaikeuksia aiheuttaneet oppimistavoitteet.
2. Kertausajankohdan saavuttaneet oppimistavoitteet.
3. Epävarmaksi itsearvioidut aiheet.
4. Pidempään kertaamatta olleet aiheet.

Huolehdi siitä, etteivät samat vaikeat aiheet syrjäytä
kaikkea muuta kertausta jatkuvasti.

============================================================
VAIHE 7 – KÄYTTÖLIITTYMÄ
============================================================

Säilytä Ruukkilabin nykyinen visuaalinen identiteetti.

- Nykyinen typografia.
- Nykyiset värit.
- Nykyiset reunukset.
- Nykyiset painiketyylit.
- Nykyiset välit ja korttirakenteet.
- Nykyinen rauhallinen, oppikirjamainen ilme.

Hyödynnä olemassa olevia CSS-muuttujia ja komponentteja.

Älä muuta sivustoa pelimäiseksi.
Älä lisää pisteitä, mitaleita, tulostauluja, päivittäisiä
suoritusputkia tai ylimääräistä animaatiota.

Älä luo erillistä raskasta hallintanäkymää.

Lisää nykyisten "Oma eteneminen" ja "Oma itsearvio"
-näkymien yhteyteen yksi hillitty kokonaisuus:

--------------------------------------------------

Tänään sinulle

Harjoittele siirtymän etumerkkiä
Kertaa kiihtyvyyden käsite
Palauta mieleen kuvaajan kulmakerroin

[ Aloita harjoittelu ]

--------------------------------------------------

Näytä vain opiskelijan todellisiin tietoihin perustuvat
suositukset.

Oppitunnin alkuun voidaan lisätä pienikokoinen avattava
"Muistatko vielä?" -osio.

Vältä samojen suositusten tarpeetonta toistamista eri
näkymissä.

Jos kerrattavaa ei ole, älä näytä tyhjää tai tarpeettoman
suurta korttia.

Älä peitä oppitunnin varsinaista sisältöä.

Jos aika-arvioita käytetään, niiden on oltava perusteltuja
ja selvästi arvioita.

============================================================
VAIHE 8 – TIETOJEN TALLENNUS JA YHTEENSOPIVUUS
============================================================

Hyödynnä Ruukkilabin nykyistä paikallista tallennusratkaisua.

Älä lisää:

- kirjautumispakkoa
- palvelintietokantaa
- pilvitallennusta
- analytiikkapalvelua
- ulkoista tekoälyrajapintaa
- henkilötietojen keräämistä

Vaatimukset:

- Kaikki nykyiset opiskelijatiedot säilyvät.
- Vanha tallennusmuoto toimii edelleen.
- Vanhoja suorituksia ei tulkita virheellisesti vääriksi
  tai itsenäisesti oikeiksi.
- Uusi tietomalli on versioitu.
- Migraatio on turvallinen ja idempotentti.
- Uudet tiedot säilyvät sivun päivityksen jälkeen.
- Uudet tiedot huomioidaan nykyisessä tiedostotallennuksessa
  ja palautuksessa tarkoituksenmukaisesti.
- Tarkista yhteensopivuus nykyisen QR-siirron kanssa.
- Huomioi QR-koodien kapasiteettirajoitukset.
- Älä kasvata siirrettävää tietomäärää hallitsemattomasti.
- Älä siirrä kirjoitettuja ratkaisuja tai muita tietoja,
  joita nykyinen edistymisen siirto ei sisällä.
- Älä tallenna tarpeettomia raakavastauksia.
- Tallenna ensisijaisesti yhteenvetotietoja ja tarpeellinen
  rajattu harjoitteluhistoria.
- Käsittele tallennustilan täyttyminen ja vioittuneet tiedot
  turvallisesti.

Älä muuta nykyisiä tietosuojalupauksia huomaamatta.
Päivitä käyttöliittymän tallennusta koskevat selitteet,
jos uusi toteutus sitä edellyttää.

============================================================
VAIHE 9 – SAAVUTETTAVUUS JA MOBIILIKÄYTTÖ
============================================================

Toteuta ominaisuudet WCAG 2.2 AA -periaatteiden mukaisesti.

- Kaikki toiminnot toimivat näppäimistöllä.
- Matriisin ruuduilla on kuvaavat saavutettavat nimet.
- Ruudunlukija tunnistaa luvun, oppimistavoitteen ja arvion.
- Kohdistus näkyy selvästi.
- Avattavat paneelit ilmoittavat tilansa.
- Väri ei ole ainoa tiedonvälityskeino.
- Kosketuskohteet ovat riittävän suuria.
- Käyttöliittymä toimii kapealla mobiilinäytöllä.
- Sisältö toimii 200 prosentin suurennuksella.
- Matemaattiset merkinnät säilyvät oikein renderöityinä.
- Nykyiset simulaatiot ja tehtävät toimivat edelleen.

============================================================
VAIHE 10 – TESTAUS
============================================================

Toteuta soveltuvat automaattiset testit projektin nykyisillä
testityökaluilla ja testaa käyttöliittymä myös selaimessa.

Testaa vähintään seuraavat tilanteet:

1. Täysin uusi opiskelija.
2. Vanha opiskelija, jolla on aiempia suorituksia.
3. Oikea vastaus ensimmäisellä yrityksellä.
4. Väärä vastaus ja sen jälkeen itsenäisesti oikea vastaus.
5. Oikea vastaus vihjeen jälkeen.
6. Malliratkaisun avaaminen ennen vastaamista.
7. Malliratkaisun avaaminen oikean vastauksen jälkeen.
8. Pelkkä oman ratkaisun tallentaminen.
9. Sivun päivittäminen kesken tehtävän.
10. Uusi itsenäinen harjoittelukerta.
11. Itsearviointiruudun valitseminen.
12. Siirtyminen oikeaan teoriaosioon.
13. Siirtyminen oikeaan simulaatioon.
14. Siirtyminen oikeaan tehtävään.
15. Päivittäisen kertauksen muodostaminen.
16. Kertauksen ohittaminen.
17. Kertauksen jatkaminen.
18. Kertausaikataulun muuttuminen onnistumisen jälkeen.
19. Päivämäärän ja aikavyöhykkeen vaihtuminen.
20. Tiedostoon tallentaminen ja palauttaminen.
21. Vanhan tallennustiedoston avaaminen.
22. Nykyisen QR-siirron toiminta.
23. Mobiilinäkymä.
24. Näppäimistökäyttö.
25. Puuttuva tai vioittunut tallennustieto.
26. Tehtävätavoitteen laskennan säilyminen ennallaan.
27. Muiden FY-moduulien toiminta ilman uusia metatietoja.

Testaa selaimessa vähintään FY4:n moduulisivu ja
oppitunnit 1–3.

Käytä testaukseen erillisiä testitietoja.
Älä ylikirjoita todellisen opiskelijan tietoja.

Korjaa testauksessa löytyvät virheet.

============================================================
VAIHE 11 – LOPPURAPORTTI
============================================================

Raportoi suomeksi:

1. Mitä ominaisuuksia projektissa oli jo valmiina?
2. Mitä uusia ominaisuuksia toteutit?
3. Mitä tiedostoja muutit?
4. Miten oppimistavoitteet ja tehtävät yhdistettiin?
5. Miten harjoittelutulokset luokitellaan?
6. Miten kertausalgoritmi toimii?
7. Miten opiskelijan aiemmat tiedot säilyvät?
8. Mitkä testit suoritettiin ja mitkä läpäistiin?
9. Mitä ei voitu testata?
10. Miten toteutus laajennetaan kaikkiin FY1–FY8-moduuleihin?

Näytä mahdollisuuksien mukaan kuvakaappaukset uusista
käyttöliittymänäkymistä työpöydällä ja mobiilissa.

Luo ylläpitäjälle lyhyt tekninen dokumentaatio uusien
oppimistavoitteiden, tehtäväyhteyksien ja kertaustehtävien
lisäämisestä.

============================================================
YLEISET TOTEUTUSPERIAATTEET
============================================================

- Toteuta toimiva koodi, älä jää suunnitteluvaiheeseen.
- Säilytä projektin nykyinen teknologia ja arkkitehtuuri.
- Vältä tarpeettomia uusia riippuvuuksia.
- Säilytä nykyinen oppimateriaali muuttumattomana.
- Älä muuta fysiikan tehtävien oikeita vastauksia.
- Älä muuta nykyistä arviointia tai tehtävätavoitteita.
- Älä tee asiaan liittymättömiä refaktorointeja.
- Älä lisää toimimattomia esimerkkipainikkeita.
- Älä käytä tuotantokäyttöliittymässä tekaistuja tietoja.
- Älä ylikirjoita käyttäjän muita keskeneräisiä muutoksia.
- Älä julkaise tuotantoon tai pushaa etärepositorioon.
- Tee toteutuksesta kevyt, ylläpidettävä ja laajennettava.

Tärkein pedagoginen tavoite:

Opiskelija saa Ruukkilabissa vastauksen kolmeen kysymykseen:

1. Mitä osaan jo itsenäisesti?
2. Mitä minun kannattaa palauttaa mieleen?
3. Mitä minun kannattaa harjoitella seuraavaksi?

Aloita nyt tutkimalla nykyinen lähdekoodi ja toteuta
ominaisuudet FY4:n lukuihin 1–3.
````
