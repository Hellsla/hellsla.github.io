# Ruukkilabra – oppituntikalvojen pedagoginen ja visuaalinen uudistus

## 1. Tehtävä

Tee Ruukkilabran oppituntikalvoille pedagoginen ja visuaalinen
uudistuskierros.

Nykyiset kalvot:
https://ruukkilab.fi/kalvot/

Kalvot perustuvat Ruukkilabran digitaaliseen oppimateriaaliin.
Paikoitellen ne ovat liian lähellä tiivistettyjä oppikirjan sivuja.

Tavoitteena on tehdä niistä erinomaisia lukion fysiikan
opetuksessa käytettäviä esityksiä, jotka tukevat opettajan
kerrontaa, kokeellisuutta, opiskelijoiden aktiivista ajattelua
ja muistiinpanojen tekemistä.

Kohderyhmä on 16–19-vuotiaat lukiolaiset.

Opetus tapahtuu tyypillisesti 75 minuutin oppitunneilla,
joissa yhdistyvät opettajan opetus, demonstraatiot,
simulaatiot, yhteiset laskuesimerkit ja opiskelijoiden
itsenäinen työskentely Ruukkilabrassa.

## 2. Selvitä ensin nykyinen toteutus

Tutustu ennen muutoksia seuraaviin asioihin:

- Kalvojen lähdetiedostot ja generointiprosessi
- Yhteiset CSS-tyylit ja kalvopohjat
- JavaScript-toiminnallisuudet
- SVG-kuvitukset ja muut kuvaresurssit
- Vaiheittainen sisällön paljastaminen
- Esitystila
- Lukutila
- Opettajan muistiinpanot
- FI-, EN- ja EN+FI-kieliversiot
- Simulaatioiden upotukset
- Nykyiset automaattiset laaduntarkistukset
- Projektin AGENTS.md ja muut soveltuvat ohjeet

Tee muutokset ensisijaisesti lähdetiedostoihin ja yhteisiin
komponentteihin projektin nykyisen arkkitehtuurin mukaisesti.

Älä muokkaa pelkästään generoituja HTML-tiedostoja, jos niiden
taustalla on erillinen lähdemateriaali.

## 3. Säilytettävät ominaisuudet

Nykyinen visuaalinen identiteetti on onnistunut.

Säilytä:

- Ruukkilabran nykyinen värimaailma
- Kalvojen yläreunan väripalkki
- Nykyinen typografinen identiteetti
- Vaalea ja rauhallinen tausta
- Muistiinpanokalvojen ruutupaperitausta
- Kynäsymboli
- Kalvotyyppien tunnisteet ja ikonit
- Nykyinen navigointi
- Näppäimistöohjaus
- Kokonäyttötila
- Lukutila
- Opettajan muistiinpanot
- Vaiheittainen paljastaminen
- Kieliversiot
- Olemassa olevat toimivat simulaatiot
- Kalvojen suorat linkit ja tunnisteet mahdollisuuksien mukaan

Älä tee kokonaan uutta visuaalista teemaa.

Älä lisää tarpeettomia koristeita, kortteja, varjostuksia,
liukuvärejä tai käyttöliittymäelementtejä.

## 4. Pedagoginen pääperiaate

Jokaisella kalvolla tulee olla selkeä pedagoginen tehtävä.

Kysy jokaisen kalvon kohdalla:

1. Mitä opiskelijan tulisi havaita?
2. Mitä opiskelijan tulisi ajatella?
3. Mitä opiskelijan tulisi ennustaa?
4. Mitä opiskelijan tulisi ymmärtää?
5. Mitä opiskelijan tulisi kirjoittaa vihkoon?
6. Mitä opiskelijan tulisi osata tehdä tämän jälkeen?

Kaikkien kysymysten ei tarvitse toteutua samalla kalvolla.

Yksi kalvo käsittelee lähtökohtaisesti yhtä keskeistä
fysikaalista ajatusta.

Jos kalvolla käsitellään useita toisistaan erillisiä käsitteitä,
jaa se tarvittaessa useammaksi kalvoksi.

Kalvojen kokonaismäärää saa kasvattaa perustellusti.

Älä poista opetussuunnitelman kannalta olennaista sisältöä.

## 5. Tekstin määrän vähentäminen

Tavoittele tekstipainotteisilla teoria- ja ilmiökalvoilla
noin 30–40 % vähennystä näkyvän tekstin määrään.

Tämä ei ole mekaaninen vaatimus jokaiselle kalvolle.

Suuntaa antavat sanamäärät:

- Herättely: 5–15 sanaa
- Ennusta: 10–20 sanaa
- Havainnoi: 10–25 sanaa
- Teoria: 20–35 sanaa
- Muistiinpano: 20–40 sanaa
- Kooste: 15–30 sanaa
- Laskuesimerkit ja ratkaisut: tarpeen mukaan

Älä laske sanamääriin matemaattisia kaavoja,
kuvien merkintöjä tai käyttöliittymätekstejä.

Periaatteet:

- Vältä pitkiä tekstikappaleita.
- Suosi lyhyitä ja selkeitä virkkeitä.
- Enintään 2–4 keskeistä asiaa yhdelle teoriakalvolle.
- Korosta vain olennaiset käsitteet.
- Poista kuvan ja tekstin tarpeeton päällekkäisyys.
- Siirrä laajemmat perustelut opettajan muistiinpanoihin.
- Siirrä syventävä sisältö tarvittaessa lukutilaan.
- Älä ratkaise tilanpuutetta pienentämällä fonttia.
- Säilytä fysiikan käsitteiden täsmällisyys.
- Säilytä olennaiset oletukset ja voimassaoloehdot.

Opettajan tulee voida täydentää kalvoa omalla puheellaan.

## 6. Kuvien pedagoginen käyttö

Arvioi jokaisen kuvan tarkoituksenmukaisuus.

Pelkkä kuvan olemassaolo ei riitä.

Kuvan tulee auttaa opiskelijaa esimerkiksi:

- havaitsemaan fysikaalinen ilmiö
- muodostamaan mielikuva tilanteesta
- tunnistamaan vuorovaikutukset
- ymmärtämään fysikaalinen malli
- vertailemaan tilanteita
- tulkitsemaan suureiden välisiä riippuvuuksia
- ennustamaan ilmiön käyttäytymistä
- ratkaisemaan tehtävä

Käytä tilanteen mukaan:

1. Valokuvia todellisista ilmiöistä ja laitteista
2. Selkeitä fysikaalisia havainnekuvia
3. Voimakuvioita
4. Kytkentäkaavioita
5. Suureiden välisiä kuvaajia
6. Hiukkasmalleja
7. Energiavirtojen kaavioita
8. Vaiheittain rakentuvia SVG-kuvia
9. Opettajan hallitsemia animaatioita
10. Ruukkilabran olemassa olevia simulaatioita

Hyödynnä ensisijaisesti Ruukkilabran nykyisiä kuvia,
kuvaajia, SVG-komponentteja ja simulaatioita.

Tee tarvittaessa uusia laadukkaita SVG-havainnekuvia.

Kuvien tulee olla yhtenäisiä nykyisen materiaalin kanssa.

Vältä geneerisiä koristekuvia ja kuvia, jotka eivät auta
ymmärtämään käsiteltävää asiaa.

### Kuvien koko

Kun kalvon keskeinen sisältö on kuva tai kuvaaja,
anna sille riittävästi tilaa.

Suuntaa antavia tavoitteita:

- Ilmiökalvo: kuva 65–85 % sisältöalueesta
- Havainnollistava teoriakalvo: kuva 50–70 %
- Kuvaajan tulkinta: kuvaaja 65–85 %
- Vertailukalvo: kuvat 60–80 %
- Ennustustehtävä: kuvat 60–85 %

Varmista, että kuvan varsinainen sisältö täyttää sille
varatun alueen. Tarkista erityisesti SVG-kuvien viewBoxit
ja tarpeettomat sisäiset tyhjät marginaalit.

## 7. Fysiikan kuvien laadunvarmistus

Noudata yhtenäistä fysiikan värikoodausta:

- Voima: punainen
- Nopeus: sininen
- Kiihtyvyys: vihreä

Säilytä projektin muut vakiintuneet värikoodaukset.

Tarkista erityisesti:

- Voimavektorien suunnat ja vaikutuspisteet
- Voimavektorien suhteelliset pituudet
- Painon merkintä G
- Nopeuden ja kiihtyvyyden erottuminen voimista
- Vektorimerkintöjen yhdenmukaisuus
- Kuvaajien akselit, suureet ja yksiköt
- Kuvaajien fysikaalinen oikeellisuus
- Virtapiirien standardinmukaiset piirrosmerkit
- Sähkö- ja magneettikenttien suunnat
- Aaltojen etenemisen ja värähtelyn suunnat
- Hiukkasmallien fysikaalinen mielekkyys
- Tekstien, symbolien ja nuolten päällekkäisyydet

Älä käytä väriä ainoana informaation välittäjänä.

## 8. Lisää vaihtelua kalvojen sommitteluun

Nykyisissä kalvoissa toistuu melko usein rakenne,
jossa vasemmalla on tekstiä ja oikealla kuva.

Hyödynnä nykyisiä kalvotyyppejä ja kehitä tarvittaessa
seuraavat yhteiset sommitteluvaihtoehdot.

### A. ILMIÖ

- Yksi kiinnostava kysymys
- Suuri valokuva tai havainnekuva
- Hyvin vähän tekstiä
- Ei valmista vastausta ensimmäisessä näkymässä

### B. ENNUSTA

- Yksi selkeä kysymys
- 2–4 kuvallista vaihtoehtoa
- Vaihtoehdoissa huomioidaan tyypillisiä virhekäsityksiä
- Oikea vastaus paljastetaan opettajan klikkauksella
- Lyhyt fysikaalinen perustelu

### C. HAVAINNOI

- Suuri simulaatio, animaatio tai demonstraatiokuva
- Yksi havainnointia ohjaava kysymys
- Mahdollisuus pysäyttää ja tarkastella tilannetta

### D. OIVALLA

- Suuri havainnekuva
- Yksi keskeinen fysikaalinen johtopäätös
- Tarvittaessa yksi suureyhtälö

### E. VERTAA

- Kaksi tai kolme rinnakkaista tilannetta
- Sama mittakaava silloin, kun vertailu sitä edellyttää
- Yhdenmukainen värikoodaus
- Muuttuva ominaisuus selkeästi havaittavissa

### F. MUISTIINPANO

- Nykyinen ruutupaperitausta ja kynäsymboli
- Täsmällinen määritelmä
- Keskeinen kaava
- Tarvittavat suureet ja yksiköt
- Yksinkertainen vihkoon piirrettävä havainnekuva

### G. RATKAISE

- Selkeä tilannekuva
- Tehtävänanto
- Fysikaalisen mallin valinta
- Suureyhtälö
- Ratkaiseminen
- Sijoitukset yksiköineen
- Vastaus ja tarvittaessa järkevyyden arviointi

Paljasta ratkaisu vaiheittain.

### H. SOVELLA

- Opittu asia uudessa tilanteessa
- Avoin kysymys tai lyhyt ongelma
- Opiskelijan oma päättely keskiössä

### I. KUVAJAN TULKINTA

- Kuvaaja hallitsee kalvoa
- Selkeät akselit, yksiköt ja asteikot
- Yksi kysymys kerrallaan
- Kulmakerroin, pinta-ala tai muu tulkittava ominaisuus
  korostetaan vaiheittain

Kaikkia pohjia ei tarvitse käyttää jokaisessa esityksessä.

## 9. Vaiheittainen paljastaminen

Hyödynnä nykyistä paljastusmekanismia nykyistä
pedagogisemmin.

Pelkkä tekstikappaleiden ilmestyminen yksi kerrallaan
ei aina riitä.

Mahdollista myös:

- Voimien lisääminen kuvaan yksitellen
- Nopeus- ja kiihtyvyysvektorien paljastaminen
- Kuvaajan rakentuminen vaiheittain
- Kuvaajan yhden aikavälin korostaminen
- Kahden kuvaajan synkronoitu korostaminen
- Säteiden eteneminen vaiheittain
- Virtapiirin täydentäminen komponenteittain
- Hiukkasmallin muuttuminen
- Kaavan muodostaminen vaiheittain
- Oikean vastausvaihtoehdon korostaminen
- Ennusteen ja havainnon vertaaminen

Opettaja hallitsee etenemistä.

Vältä automaattisesti käynnistyviä tai jatkuvasti liikkuvia
animaatioita, jotka häiritsevät opetusta.

Huomioi myös taaksepäin siirtyminen ja animaatioiden
palautuminen oikeaan tilaan.

Ensimmäisen näkymän tulee olla pedagogisesti mielekäs.
Älä jätä kalvolle suurta tyhjää aluetta vain siksi,
että kaikki olennainen sisältö on vielä piilotettu.

## 10. Esitystila, lukutila ja opettajan muistiinpanot

Hyödynnä kolmea olemassa olevaa käyttötapaa eri tarkoituksiin.

### Esitystila

- Tiivis
- Visuaalinen
- Suuret kuvat
- Lyhyet määritelmät
- Keskeiset kaavat
- Opiskelijaa aktivoivat kysymykset

### Lukutila

- Säilyttää tarvittavat selitykset
- Toimii itsenäisen opiskelun tukena
- Näyttää kuvien ja ratkaisujen lopulliset vaiheet
- Sisältää tarvittaessa esitystilaa laajemman tekstin

### Opettajan muistiinpanot

Lisää tarkoituksenmukaisiin kohtiin:

- Fysikaalinen taustaselitys
- Opettajan esittämät jatkokysymykset
- Tyypilliset virhekäsitykset
- Demonstraatioideat
- Simulaation käyttövinkit
- Odotetut opiskelijoiden vastaukset
- Tarvittaessa syventävät huomiot

Hyödynnä näitä tekstin karsimisen yhteydessä.

Vältä saman sisällön tarpeetonta monistamista lähdekoodissa.

## 11. Oppitunnin pedagoginen rytmitys

Tavoittele soveltuvin osin seuraavaa rakennetta:

1. Kiinnostava ilmiö tai arkielämän tilanne
2. Opiskelijan ennuste
3. Havainto, demonstraatio tai simulaatio
4. Havainnon selittäminen
5. Fysikaalisen mallin muodostaminen
6. Keskeiset muistiinpanot
7. Yhteinen laskuesimerkki
8. Soveltava tehtävä
9. Ymmärtämisen tarkistus

Vältä pitkiä peräkkäisten tekstipainotteisten
teoriakalvojen jaksoja.

Pyri siihen, että muutaman kalvon välein opiskelija joutuu
tekemään jotakin aktiivisesti:

- ennustamaan
- vertailemaan
- keskustelemaan
- tulkitsemaan kuvaajaa
- laskemaan
- piirtämään
- perustelemaan

Hyödynnä myös kysymyksiä, joissa opiskelija joutuu
korjaamaan yleisen arkikäsityksen.

Älä pakota kaikkia oppitunteja identtiseen rakenteeseen.

## 12. Kieliversiot

Säilytä nykyiset FI-, EN- ja EN+FI-toiminnot.

Huolehdi siitä, että uudet kalvopohjat soveltuvat
myös englanninkieliseen ja kaksikieliseen opetukseen.

EN+FI-tilassa:

- Englanti on pääkieli.
- Suomi tukee keskeisten käsitteiden oppimista.
- Säilytä nykyinen avainsanojen korostaminen.
- Korosta toisiaan vastaavat käsitteet molemmilla kielillä.
- Vältä pitkien tekstikappaleiden esittämistä kahteen kertaan.
- Hyödynnä yhteisiä kuvia ja kaavoja.
- Harkitse pitkien suomenkielisten lisäselitysten
  valinnaista paljastamista.

Älä muuta nykyistä kieliversioiden saatavuutta tai
poista olemassa olevia käännöksiä.

## 13. Konkreettiset pilottikohteet

Toteuta ensimmäinen uudistuskierros seuraaviin
kolmeen esitykseen kokonaisuudessaan.

### PILOTTI 1 – FY1.3 Mittaaminen ja mittauksen luotettavuus

https://ruukkilab.fi/kalvot/fy1-3

Painopisteet:

- Tekstin vähentäminen
- Kuvalliset ennustustehtävät
- Mittausaineiston tulkinta
- Virhekäsitysten käsitteleminen
- Selkeät vihkoon kirjoitettavat määritelmät

Erityisesti kalvo "Karkea virhe":

Aloita nykyisellä pistekuviolla ja kysymyksellä:

"Voiko tämän mittaustuloksen poistaa?"

Näytä pisteet aluksi samanvärisinä.
Korosta poikkeava piste seuraavassa vaiheessa.

Paljasta lopuksi tiivis määritelmä sekä muistutus siitä,
että poikkeavaa tulosta ei hylätä automaattisesti.

Siirrä pitkät esimerkkiluettelot opettajan muistiinpanoihin.

Hyödynnä myös satunnaisvirheen, systemaattisen virheen,
toistettavuuden ja oikeellisuuden käsittelyssä nykyisiä
kuvia mahdollisimman tehokkaasti.

### PILOTTI 2 – FY3.7 Olomuodon muutokset

https://ruukkilab.fi/kalvot/fy3-7

Painopisteet:

- Makrotason ilmiön ja hiukkasmallin yhdistäminen
- Lämpenemiskäyrän vaiheittainen rakentaminen
- Energian siirtymisen havainnollistaminen
- Käsitteellisesti raskaiden kalvojen jakaminen
- Arkielämän havaintojen hyödyntäminen

Erityisesti kalvo "Miksi kylmä lasi huurtuu?":

Jaa aihe vähintään kahteen pedagogiseen vaiheeseen.

Ensimmäinen kalvo:

- Suuri kuva kylmästä vesilasista
- Kysymys: "Mistä lasin ulkopinnalle tuleva vesi on peräisin?"
- Ennustaminen
- Vesihöyryn tiivistymisen havainnollistaminen

Toinen kalvo:

- Suhteellinen kosteus
- Nykyisen esimerkin lasku
- Kylläisen vesihöyryn paineen kuvaaja lämpötilan funktiona
- Vesihöyryn osapaineen merkitseminen kuvaajaan
- Kastepisteen määrittäminen graafisesti

Säilytä nykyisen esimerkin fysikaalisesti oikeat lukuarvot.

Tarkista myös, että olomuodon muutosten aikana tapahtuva
energian sitoutuminen ja vapautuminen ymmärretään
kuvien ja kuvaajien avulla.

### PILOTTI 3 – FY7.5 Sähkömagneettinen induktio

https://ruukkilab.fi/kalvot/fy7-5

Painopisteet:

- Dynaamiset havainnekuvat
- Kuvaajien välisten yhteyksien ymmärtäminen
- Fysikaalisen ilmiön ja matemaattisen mallin yhdistäminen
- Ennustaminen ennen vastauksen paljastamista

Erityisesti kalvo "Jännite riippuu vuon kuvaajan jyrkkyydestä":

- Suurenna nykyistä kuvaajaparia.
- Näytä ensin magneettivuon kuvaaja.
- Kysy, millä aikaväleillä syntyy induktiojännite.
- Paljasta jännitteen kuvaaja aikaväli kerrallaan.
- Korosta vastaavat aikavälit molemmissa kuvaajissa.
- Havainnollista kulmakertoimen ja jännitteen yhteys.
- Paljasta lopuksi induktiolaki.

Varmista, että jännitteen etumerkki, suuruus ja yksiköt
ovat yhdenmukaisia valitun positiivisen suunnan,
magneettivuon kuvaajan ja käämin kierrosluvun kanssa.

## 14. Käytä onnistuneita nykyisiä kalvoja esikuvina

Tutustu erityisesti seuraaviin olemassa oleviin kalvoihin.

FY4.4 – Laskeva laatikko hidastuu. Mikä kuvio?
https://ruukkilab.fi/kalvot/fy4-4?tila=lue#ennuste-lasku

Hyvä esimerkki kuvallisesta ennustustehtävästä ja
tyypillisten virhekäsitysten hyödyntämisestä.

FY5.12 – Pulssien kohtaaminen
https://ruukkilab.fi/kalvot/fy5-12?tila=lue#pulssit

Hyvä esimerkki kuvan, kysymyksen ja lyhyen laskun
yhdistämisestä.

FY6.2 – Näin mittarit kytketään
https://ruukkilab.fi/kalvot/fy6-2?tila=lue#kytkenta

Hyvä lähtökohta rinnakkaiselle visuaaliselle vertailulle.

FY9 – Voimat, virhekäsityksiä käsittelevät kalvot
https://ruukkilab.fi/kalvot/fy9-voimat

Hyvä esimerkki käsitteellisen ymmärtämisen tarkistamisesta.

## 15. Automaattinen laadunvarmistus

Kehitä nykyisiä tarkistustyökaluja tai tee niitä täydentävä
tarkistusskripti, joka tunnistaa mahdollisuuksien mukaan:

- Poikkeuksellisen tekstipainotteiset kalvot
- Pitkät tekstikappaleet
- Liian pienet fontit
- Kuvattomat teoria- ja ilmiökalvot
- Liian pieneksi jäävät havainnekuvat
- Tarpeettoman suuret tyhjät alueet
- Sisällön ylivuodot
- Kuvien ja tekstien päällekkäisyydet
- Kaavojen leikkautumisen
- SVG-kuvien leikkautumisen
- Pitkät peräkkäiset teoriaosuudet
- Puuttuvat kuvat ja resurssit
- Rikkinäiset simulaatiot
- Puuttuvat vaihtoehtoiset kuvatekstit
- Kieliversioiden taitto-ongelmat

Laske tekstimäärät todellisesta opetustekstistä.

Älä laske KaTeXin tai muun matematiikkakirjaston
rinnakkaisia saavutettavuus- ja esitysrakenteita
kahteen kertaan.

Pedagogiset raja-arvot ovat ensisijaisesti varoituksia.
Sisällön ylivuodot, leikkautumiset ja rikkinäinen
toiminnallisuus ovat korjattavia virheitä.

## 16. Visuaalinen testaus

Testaa kaikki pilottikalvot oikeassa selaimessa.

Käytä vähintään seuraavia näkymiä:

- 1920 × 1080
- 1366 × 768
- 1280 × 720
- 1024 × 768
- 390 px leveä mobiilinäkymä lukutilassa

Tarkista:

- Esitystila
- Kokonäyttötila
- Lukutila
- Opettajan muistiinpanot
- Kaikki saatavilla olevat kieliversiot
- Ensimmäinen paljastusvaihe
- Välivaiheet
- Viimeinen paljastusvaihe
- Eteen- ja taaksepäin siirtyminen
- Suorat linkit yksittäisiin kalvoihin

Ota kuvakaappaukset kaikista pilottikalvoista ja arvioi
ne myös visuaalisesti.

Älä luota pelkästään automaattisten testien läpäisemiseen.

Arvioi erityisesti, pystyykö opiskelija luokan takaosasta
lukemaan tekstit, erottamaan suureiden tunnukset ja
tulkitsemaan kuvat.

## 17. Riippumaton arviointi

Hyödynnä projektin nykyisiä asiantuntija-agentteja,
jos ne ovat käytettävissä.

Pyydä toteutuksen jälkeen erilliset arviot:

1. Fysiikan asiantuntija
   - Fysikaalinen oikeellisuus
   - Suureet, yksiköt ja kaavat
   - Kuvien ja mallien oikeellisuus
   - Virhekäsitysten välttäminen

2. Pedagoginen asiantuntija
   - Kognitiivinen kuormitus
   - Opiskelijan aktiivinen ajattelu
   - Käsitteiden muodostuminen
   - Oppitunnin eteneminen
   - Muistiinpanojen tarkoituksenmukaisuus

3. Visuaalisen suunnittelun asiantuntija
   - Luettavuus
   - Sommittelu
   - Visuaalinen hierarkia
   - Kuvien koko ja tarkoituksenmukaisuus
   - Yhtenäisyys

4. Lukiolaisen näkökulma
   - Mitä 17-vuotias ymmärtää ensimmäisellä katsomisella?
   - Mihin huomio kiinnittyy?
   - Mitä pitäisi kirjoittaa vihkoon?
   - Missä kohdassa opiskelija putoaa kärryiltä?
   - Mitkä kalvot tuntuvat liian täysiltä?
   - Mitkä kalvot jäävät mieleen?

Korjaa arvioinneissa esiin nousevat olennaiset ongelmat.

## 18. Lopputulos ja raportointi

Toteuta kaikki kolme pilottiesitystä valmiiksi.

Laadi lisäksi yhteinen dokumentti esimerkiksi
KALVOT_DESIGN_GUIDE.md, joka sisältää:

- Pedagogiset suunnitteluperiaatteet
- Kalvotyyppien käyttötarkoitukset
- Tekstimäärien tavoitteet
- Kuvituksen periaatteet
- Värikoodaukset
- Vaiheittaisen paljastamisen periaatteet
- Kieliversioiden periaatteet
- Laadunvarmistuksen
- Esimerkit onnistuneista toteutuksista

Raportoi jokaisesta pilotista ennen–jälkeen-vertailu:

- Kalvojen määrä
- Näkyvän opetustekstin määrä
- Keskimääräinen sanamäärä
- Tekstipainotteisten kalvojen määrä
- Uusien ja uudistettujen kuvien määrä
- Ennustustehtävien määrä
- Uudet animaatiot ja vaiheittaiset havainnollistukset
- Pedagogisesti merkittävimmät muutokset
- Havaitut ja korjatut fysiikan ongelmat
- Visuaalisten testien tulokset

Tee muutokset projektin normaalin Git- ja PR-käytännön
mukaisesti.

Rajaa varsinainen sisältöuudistus tässä vaiheessa kolmeen
pilottiesitykseen. Yhteisiä komponentteja saa kehittää,
kunhan muiden esitysten toimivuus säilyy.

Älä vielä massamuokkaa kaikkia FY1–FY9-esityksiä.

Toteuta työ kokonaisuudessaan suunnittelusta testaukseen.

## 19. Lopullinen laatutavoite

Hyvän Ruukkilabran oppituntikalvon tulee olla:

- ymmärrettävä
- visuaalisesti selkeä
- fysikaalisesti täsmällinen
- pedagogisesti tarkoituksenmukainen
- riittävän väljä
- opiskelijan ajattelua aktivoiva
- opettajan kerrontaa tukeva
- tarvittaessa helposti vihkoon kopioitava

Parhaimmillaan opettaja voi pysähtyä yhden hyvin
suunnitellun kuvan äärelle useaksi minuutiksi ja rakentaa
sen ympärille laadukkaan fysiikan opetuskeskustelun.
