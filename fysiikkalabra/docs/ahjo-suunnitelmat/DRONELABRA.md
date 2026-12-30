# Dronelabra – Lennä, ohjelmoi ja tutki: suunnitelma

Laadittu 22.12.2026 lähdepuusta (`jaksot/ahjo/jakso.json`, `jaksot/ahjo/kohteet/`, `docs/DRONELABRA_PLAN.md`). Ehdotus opettajalle; mitään ei ole muutettu.

## 1. Nykytila

Dronelabra on kolmesta kurssista pisimmällä: 16 tuntia viidessä kokonaisuudessa, sivut `dronelabra.html` ja `dronelabra-tunti-N.html`, kuusi omaa ohjetta, kahdeksan projektikorttia, kahdeksan turvallisuusaihetta, viisi aloitusaineistoa ja käännökset. Jokaisella tunnilla on tasot, päiväkirjakirjaukset ja opettajan ajankäyttö ja valmistelut. Tila `plan_status: draft`, rekisterissä `planning`. Kurssi ei edellytä Ahjo 1:tä.

Tunnin oma merkintä sivulla: "valmis" = onnistuu ilman lentämistä; "hyväksyntä" = vaatii opettajan turvallisuushyväksynnän. Alla sama tieto ja lisäksi puutteet.

| Tunti | Aihe | Tila | Huomio (tiedosto) |
|---|---|---|---|
| 1 | Droneihin tutustuminen ja lentoturvallisuus | puutteellinen | `ahjo-drone-perehdytys.md`; opettajan esittelylento vaatii hyväksynnän |
| 2 | Miksi drone lentää? Voimat ja momentit | valmis | fy4-5, fy5-1; dronen massa opettajalta tai vaa'alta |
| 3 | Air:bit 2:n rakenne ja komponentit | valmis | `ahjo-airbit-kokoaminen.md` |
| 4 | Dronen kokoaminen ja toimintakokeet | valmis | ilman potkureita |
| 5 | micro:bit, MakeCode ja radio-ohjaus | puutteellinen | `ahjo-airbit-ohjaus.md`; `airbit-ohjain.ts` on testaamaton luonnos |
| 6 | Ohjausohjelman tutkiminen ja muokkaaminen | valmis | ilman potkureita |
| 7 | Ensimmäiset lentokokeet | puutteellinen | `ahjo-drone-lentokokeet.md`, `lentopoytakirja.csv`; vaatii hyväksynnän |
| 8 | Lentovakauden tutkiminen | puutteellinen | sallittuja säätöarvoja ja rajoja ei ole päätetty; tehtävä ei ole valmistajan ohjeesta; vaatii hyväksynnän |
| 9 | FPV-lentämisen perusteet | puutteellinen | `ahjo-fpv-lento.md`; vaatii hyväksynnän |
| 10 | Tarkkuuslentokoe | puutteellinen | vaatii hyväksynnän |
| 11 | Data-analyysi Pythonilla | puutteellinen | `ahjo-drone-data.md`; `lentoanalyysi.py`: kuvaaja testaamatta; `lentodata-esimerkki.csv` on keksitty aineisto |
| 12 | Säätötekniikka ja kokeiden vertailu | puutteellinen | riippuu tunnista 8; vaatii hyväksynnän, jos lennetään |
| 13 | Projektin ideointi ja suunnittelu | valmis | `ahjo-projektipaivakirja.md` |
| 14–15 | Projektin rakentaminen, testaus ja parantaminen | puutteellinen | vaatii hyväksynnän, jos lennetään |
| 16 | Drone Challenge, esittely ja itsearviointi | puutteellinen | tarvikkeissa "itsearviointilomake", jota ei ole aloitusaineistoissa; vaatii hyväksynnän |

**Toimii:** lentokoe on mittaus eikä näytös (toistot, keskiarvo, vaihteluväli); kolme roolia ja yhteiset huudot; kiertopisteet ja "Jos joudut odottamaan" jokaisella lentotunnilla; potkurit kiinnitetään vasta toimintakokeiden jälkeen; lista asioista, joita laitteista ei saa väittää.

**Puuttuu tai on vanhentunut:** kaikki kahdeksan drone-turvallisuusaihetta ovat "valmisteilla"; kaikki kahdeksan projektikorttia ovat "ehdotus"; selkosuomen ohjeet puuttuvat; havaittavat arviointikriteerit puuttuvat. `docs/DRONELABRA_PLAN.md` on kahdessa kohdassa jäljessä lähdepuusta: ohjeet ovat jo englanniksi (`en/kohteet/`), ja jokaisella tunnilla on oma kuva (`assets/shared/ahjo/dronelabra-1…16.svg`).

## 2. Osaamistavoitteet ja eteneminen

- **Tunnin 1 jälkeen:** toimii lentoalueella lentäjän, tähystäjän ja turvavastaavan roolissa ilman dronea; laatii ryhmän tarkistuslistan ja piirtää lentoalueen; perustelee, mihin turvaraja vedetään.
- **Puolivälissä (tunnin 8 jälkeen):** piirtää leijuvan dronen voimakuvion ja laskee potkurin nostovoiman; nimeää osat ja niiden tehtävät; kokoaa dronen ja tekee itse kirjoittamansa toimintakokeen ilman potkureita; ohjelmoi radio-ohjaimen omalla kanavalla; näyttää ohjelmasta, missä moottorit pysäytetään; lentää kolme hallittua leijuntaa ja kirjaa ne; tekee vertailukokeen, jossa yksi asia muuttuu.
- **Lopussa:** suunnittelee lentokokeen, toistaa sen ja nimeää suurimman virhelähteen; käsittelee mittaukset Pythonilla ja perustelee johtopäätöksen kuvaajalla; kuvaa vakautuksen takaisinkytkentänä; toteuttaa projektin, jolla on mitattava onnistumiskriteeri, ja näyttää tuloksen ennen ja jälkeen yhden muutoksen.

**Ohjeen seuraamisen riski** on suurin tunneilla 3–5 (valmistajan kokoamisohje, valmis ohjainohjelma). Jokaiselle tunnille kirjataan oma päätös, joka on tunnin näyttö:

| Tunti | Opiskelijan oma suunnittelupäätös |
|---|---|
| 1 | turvarajan ja katsojien paikka omassa luokassa; mitä tarkistuslistaan kuuluu |
| 2 | paperihelikopterin lavan pituus: ennuste ja koe |
| 3 | osakartta: mistä virta ja ohjaus kulkevat, ennen kuin ohje avataan |
| 4 | oma toimintakoe: mitä testataan, missä järjestyksessä, mikä on hyväksytty tulos |
| 5 | kaasun askelkoko ja radioryhmä: miksi juuri nämä |
| 6 | mikä ohjelman kohta muutetaan ja miten muutos todetaan ilman potkureita |
| 7 | mittaussääntö: mistä pisteestä ja millä välineellä ajautuminen mitataan |
| 8 | mikä yksi asia muutetaan ja mikä pidetään vakiona |
| 9 | reitti ja tähystäjän ohjeet ennen lentoa |
| 10 | muutettava muuttuja ja toistojen määrä |
| 11 | mikä kuvaaja vastaa ryhmän kysymykseen |
| 12 | mistä ryhmien väliset erot johtuvat: väite ja sitä tukeva mittaus |
| 13–16 | tutkimuskysymys, onnistumiskriteeri, varasuunnitelma; mikä muutos tehdään mittauksen perusteella |

## 3. Tuntirunko (16 × 75 min)

Runko ja tuntikohtainen ajankäyttö ovat jo sivulla (kenttä `teacher`). Muutosehdotukset ovat pieniä: tunnille 8 päätös säätökokeesta (ks. PAATOKSET.md); jokaiselle tunnille rivi "Päätä ja perustele".

| Kokonaisuus | Tunnit | Projekti ja tuotos |
|---|---|---|
| Tutustu ja lennä turvallisesti | 1–2 | tarkistuslista ja lentoalueen piirros; voimakuvio ja laskettu nostovoima |
| Rakenna ja ohjelmoi | 3–6 | osakartta; koottu drone, joka läpäisee moottoritestin ilman potkureita; ohjainohjelma; lukukartta ohjelmasta |
| Lentokokeet ja lentovakaus | 7–8 | lentopöytäkirja kolmesta leijunnasta; vertailukoe |
| FPV, mittaaminen ja data | 9–12 | hallittu FPV-lento kaikissa kolmessa roolissa; viiden laskeutumisen mittaus; kuvaaja omasta datasta; säätöpiirin lohkokaavio |
| Oma droneprojekti | 13–16 | hyväksytty suunnitelma; ensimmäinen versio; mittaus ennen ja jälkeen; esittely ja Drone Challenge |

Lentotunnit ovat kiertopisteitä: lento, mittaus ja kirjaus, datan käsittely, suunnittelu.

**Eriyttäminen.** *Aloittelija:* MakeCoden lohkonäkymä ja aloitusohjelma; valmis lentopöytäkirja ja analyysiohjelma; projektiksi tason 1 kortti (tarkkuuslaskeutuminen); lentämisen voi aina tehdä ilman laseja; arvioinnissa lentotaito ei ratkaise. *Kokenut:* MakeCoden JavaScript-näkymä ja oma ohjainohjelma; ohjelman säätöosan lukeminen ja tunnin 12 toinen säätökoe; videoanalyysi Pythonilla; tason 3 projekti (lentovakauden tutkimus, konenäkömerkki); mittauksissa keskihajonta ja virhelähteen arvio. Roolit kiertävät kaikilla, myös kokeneilla lentäjillä.

## 4. Arviointi

| Kriteeri | Havaittava osaaminen (taso hyvä) | Näyttö |
|---|---|---|
| Turvallinen toiminta rooleissa | käy tarkistuslistan läpi ennen jokaista lentoa; pysäyttää heti Seis-huudosta; on toiminut kaikissa kolmessa roolissa | lentopöytäkirjan roolisarake, opettajan havainto |
| Tekninen ymmärrys | selittää osakartasta ja lukukartasta, mitä osa tai ohjelman kohta tekee; muuttaa ohjainohjelmaa ja kertoo vaikutuksen | tuntien 3–6 tuotokset, suullinen kysymys |
| Kokeellinen työskentely | kirjoittaa mittaussäännön ennen lentoa; toistaa; muuttaa yhtä asiaa kerrallaan | lentopöytäkirjat tunneilta 7, 8 ja 10 |
| Analyysi ja perustelu | kuvaaja yksiköineen; johtopäätös, joka erottaa eron ja vaihtelun | tunnin 11 kuvaaja, projektin tulokset |
| Kehittäminen | mittaus ennen ja jälkeen yhden muutoksen; myös epäonnistunut muutos perusteltuna | tunti 15, päiväkirja |
| Dokumentointi ja ryhmätyö | päivätyt merkinnät; oma osuus näkyy | projektipäiväkirja |

- **Itsearviointi:** sama taulukko tunnilla 8 ja 16; lisäksi turvallisuuden oma tarkistus ennen ensimmäistä lentoa (tunti 7): osaan pysäyttää dronen, tiedän roolini, tiedän, milloin potkurit saa kiinnittää.
- **Vertaisarviointi:** turvavastaava kuittaa lentäjän tarkistuslistan jokaisella lennolla (tämä on jo roolin tehtävä; kuittaus lisätään lentopöytäkirjaan); tunneilla 11 ja 16 pari lukee kuvaajan ilman selitystä ja kirjoittaa, mitä siitä päättelee (tunnilla 11 jo Yhdessä-tehtävänä).
- Linjaus säilyy: hyvä lentotaito ei yksin ratkaise arviointia.

## 5. Fysiikan yhteydet

Sivulla on nyt fy4-5 ja fy5-1 (tunti 2), TVT-ohjeet kuvaaja ja videoanalyysi sekä projektikorteissa FY2 ja FY4.

| Tunti | Luku | Tila |
|---|---|---|
| 2 | fy4-5 Voimakuvio, fy5-1 Momentti | linkitetty |
| 2 | fy3-1 Paino $G = mg$, fy4-4 Newtonin toinen laki (nousu ja lasku), fy5-2 Kappaleen tasapaino | lisätään |
| 3–4 | fy7-4 Sähkömoottori, fy6-9 Akut ja latauspiiri | lisätään |
| 5 | fy7-9 Sähkömagneettinen säteily (radio-ohjaus) | lisätään |
| 7, 10 | fy1-3 Mittaaminen ja mittauksen luotettavuus | lisätään |
| 8, 12 | fy5-7 Värähtelyn suureet (liian suuri vahvistus saa dronen värähtelemään) | lisätään |
| 11 | fy1-4 Graafinen esitys, fy4-1 Paikka ja nopeus kuvaajina (nopeus videolta) | lisätään |
| projekti: lentoaika | fy2-3 Teho, fy2-4 Hyötysuhde, fy6-6 Sähköteho | lisätään |
| 13–16 | fy1-8 Oma kokeellinen tutkimus | lisätään |

FY8:aan ei ole luontevaa yhteyttä.

## 6. Turvallisuus ja säännöt

**Sivulla on:** perehdytysohje (`ahjo-drone-perehdytys.md`: potkurit, akut, lentoalue, hätäpysäytys laitteittain, FPV, säännöt ja kuvaaminen); kahdeksan drone-aihetta turvallisuussivulla, kaikki "valmisteilla" ja otsikkotasolla; tuntien turvallisuushuomautukset; projektikorttien turvallisuusrajat. Ohje sanoo itse olevansa luonnos, joka ei korvaa koulun riskinarviota.

**Puuttuu:** koulun hyväksyntä kaikille kahdeksalle aiheelle; lentotilan nimeäminen ja sen käyttölupa; akkujen latauspaikka ja valvonta; kuvaamisen luvat; tunnin 8 säätörajat.

**Säännöt: tarkistettu 22.12.2026.** Sivun tekstit on kirjoitettu 12.11.2026 luetuista lähteistä. Traficomin sivuja on sen jälkeen päivitetty, ja Traficomin etusivulla on uutinen EASAn AMC/GM-aineiston päivityksestä (26.11.2026). Avasin tänään alla olevat sivut. Sivun nykyiset väitteet, jotka löytyivät niistä sellaisinaan:

- Avoin kategoria, yleiset: enintään 120 m, suora näköyhteys, ei ihmisjoukkojen yläpuolella. C0 (alle 250 g): ei koulutusvaatimusta, A1/A3-verkkoteoriakoe suositeltava; rekisteröityminen pakollinen, jos dronessa on kamera; lelut vapautettu; operaattorin oltava täysi-ikäinen; kauko-ohjaajan ikäraja Suomessa 12 vuotta. Lähde: [Traficom, Avoin kategoria](https://www.traficom.fi/fi/miehittamaton-ilmailu/avoin-kategoria) (päivitetty 30.11.2026).
- Rekisteröityminen: velvollisuus koskee dronea, jossa on kamera tai muu tietoja keräävä anturi; organisaatio voi rekisteröityä; operaattoritunnus kiinnitetään droneen. Lähde: [Traficom, Rekisteröityminen ja teoriakoe](https://www.traficom.fi/fi/miehittamaton-ilmailu/rekisteroityminen-ja-teoriakoe) (päivitetty 21.12.2026).
- Ilmatilan rajoitukset tarkistetaan aina ennen lentoa virallisista lähteistä. Lähde: [Traficom, Missä ei saa lennättää](https://www.traficom.fi/fi/miehittamaton-ilmailu/missa-ei-saa-lennattaa) (päivitetty 20.11.2026).
- Kuvaaminen: ihmisiä ei kuvata tunnistettavasti eikä sisätiloissa ilman lupaa. Lähde: [Traficom, Yksityisyys ja tietosuoja](https://traficom.fi/fi/miehittamaton-ilmailu/yksityisyys-ja-tietosuoja) (päivitetty 20.11.2026).
- FPV-lasit: lentäjän vieressä on oltava tähystäjä, joka pitää droneen suoran näköyhteyden ja voi heti antaa ohjeita (viittaus asetuksen (EU) 2019/947 4 artiklaan). Lähde: [EASA, FPV-lentäminen avoimessa kategoriassa](https://www.easa.europa.eu/en/the-agency/faqs/i-am-drone-racing-andor-flying-drones-goggles-fpv-open-category).
- C0: lentokorkeus alle 120 m, ei ihmisjoukkojen yli, käyttöohje luettava. Vähimmäisikä sivulla "16*" (alaviitettä ei näkynyt haetussa tekstissä; Traficomin mukaan Suomessa 12). Lähde: [EASA, Open category](https://www.easa.europa.eu/en/domains/drones-air-mobility/operating-drone/open-category-low-risk-civil-drones).

**En löytänyt avaamiltani sivuilta, joten en vahvista:** (1) että sisälento jää EU:n droneasetuksen ulkopuolelle, kun drone ei voi päästä ulos (sivulla viitataan EASAn kohtaan GM1 Article 1; mikään avaamani sivu ei käsittele sisälentoa); (2) vakuutusvaatimuksen raja; (3) että rakennussarjasta koottu drone ei ole "yksityisesti rakennettu"; (4) mitä 26.11.2026 päivitetty AMC/GM-aineisto muutti. Nämä tarkistetaan alkuperäislähteestä ennen kuin sivun tekstit hyväksytään (rivi D1).

Uudet tai tarkennettavat ohjeet:

- **OPETTAJA PÄÄTTÄÄ:** lennetäänkö vain sisällä. Ulkolento kameradronella edellyttää koulun rekisteröitymistä operaattoriksi, tunnuksia droneihin ja vyöhyketarkistusta lentopäivänä.
- **OPETTAJA PÄÄTTÄÄ:** lentotila, sen käyttölupa (rehtori, kiinteistö), samaan aikaan ilmassa olevien dronejen määrä ja se, kattaako koulun vastuuvakuutus lennättämisen.
- **OPETTAJA PÄÄTTÄÄ:** käytetäänkö FPV-laseja sisällä. Valmistaja kehottaa erityiseen varovaisuuteen sisätiloissa ja ilmoittaa, ettei tuotetta ole tarkoitettu lapsille (plan-tiedoston mukaan; luettu 12.11.2026).
- **OPETTAJA PÄÄTTÄÄ:** tunnin 8 sallitut säätöarvot ja rajat; opettaja kokeilee tehtävän ensin itse.
- **OPETTAJA PÄÄTTÄÄ:** akkujen latauspaikka, valvonta ja säilytys paloturvallisuudesta vastaavan kanssa.
- **OPETTAJA PÄÄTTÄÄ:** suojalasit lentotunneilla (tarvikelistoissa on, käytäntöä ei ole päätetty) ja kuvatallenteiden säilytys ja poisto.

## 7. Tarvikkeet (yleisellä tasolla)

Ohjelmoitavat rakennussarjadronet potkurisuojineen ja micro:bit-ohjaimet; kevyet kameradroonit FPV-laseineen ja liikeohjaimineen; ladatut akut ja turvallinen latauspaikka; lentoalueen merkintä (teippi, kartiot, pehmeä alusta), laskeutumismerkit ja kevyet portit; mittanauha, sekuntikello, vaaka, suojalasit; opiskelijan oma tietokone, jossa on Python; konenäköprojektiin pienoistietokone ja kamera (sivun mukaan vaatii lisähankinnan). Määrät, mallit ja hankinnat eivät kuulu tähän suunnitelmaan.

## 8. Toteutus työjonon riveinä

Yhteiset rivit S1–S3 ovat Ahjo 1:n suunnitelmassa. Dronelabra on työjärjestyksessä kolmas (sama `jakso.json`), mutta rivit D0 ja opettajan laitetestit eivät koske sivuston tiedostoja ja voivat alkaa heti.

| Rivi | Sisältö | Laji | Riippuu |
|---|---|---|---|
| D0 | `docs/DRONELABRA_PLAN.md` ajan tasalle (englanninkieliset ohjeet, kuvitus, sääntöjen tarkistuspäivä ja avoimet kohdat) | docs | – |
| D1 | Sääntötekstien uusi tarkistus alkuperäislähteistä (sisälento, vakuutus, rakennussarja, AMC/GM 26.11.2026); perehdytysohjeen ja aiheen drone-saannot korjaukset ja lähdepäivät; fi ja en | sisältö | D0; tekijä avaa lähteet itse |
| D2 | Rivit "Päätä ja perustele" tunneille 1–16, FY-linkit | sisältö | S2 |
| D3 | Arvioinnin kriteeritaulukko, itsearviointi, turvavastaavan kuittaus lentopöytäkirjaan | sisältö | S2, S3 |
| D4 | `airbit-ohjain.ts` ja `lentoanalyysi.py` korjattuina opettajan kokeilun jälkeen; "testaamaton"-merkinnät pois; oikea mittausaineisto esimerkiksi | sisältö | opettajan laitetesti |
| D5 | Tunnit 8 ja 12 opettajan päättämillä säätörajoilla, tai vaihtoehtoinen vertailukoe ilman ohjelmamuutosta | sisältö | opettajan kokeilu ja päätös |
| D6 | Selkosuomen ohjeet (`fi-easy/kohteet/`), kuusi drone-ohjetta | sisältö | D1, D4 |
| D7 | Kahdeksan drone-turvallisuusaihetta ja valitut projektikortit tilaan "hyväksytty" (hyväksyjä, päivämäärä) | sisältö | koulun hyväksyntä |
| D8 | `plan_status: approved`, laajuuden teksti | sisältö | opettajan ja koulun hyväksyntä |
