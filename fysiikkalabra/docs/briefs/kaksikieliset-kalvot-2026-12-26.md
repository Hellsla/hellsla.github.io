# Kaksikieliset oppituntikalvot EN+FI: opettajan toimeksianto (2026-12-26)

Työjonon rivi 116. Alla teksti sanatarkasti.

## Koordinaattorin huomiot (eivät ole osa toimeksiantoa)

- Voimassa olevat kalvopäätökset (`docs/hyvaksynnat.md`): B 748 ja B 757 (ei linkkiä opiskelijan sivuilta, noindex), B 760 (Vihko-tyyli), B 772 ja B 773 (kynä enintään kolmasosalla kalvoista, enintään viisi, ei kolmea peräkkäin), B 815, B 820 ja B 920 (voimanuolet kiinni kappaleessa; työntö, paine ja vastus koskettavat kärjellä; ΣF viereen), B 825 (ei valkoista taustaa kuviin), B 1003 (litra L).
- Työ koskee jaettuja tiedostoja, joten se yhdistetään yksin.
- Järjestys: pilotti (kolme lukua) ja kuvaparit opettajalle, korjaukset, sitten laajennus. Uudet näkyvät tekstit, uusi ennustekalvo ja ulkoasu hyväksytetään opettajalla ennen julkaisua.
- Pilotin aiheet haetaan lähteistä; luvun numero ei välttämättä vastaa toimeksiannon kurssia.

## Toimeksianto

````text
Toteuta Ruukkilabran oppituntikalvoihin uusi kaksikielinen
EN+FI-esitystila. Englanti on kaksikielisen esityksen pääkieli
ja suomi sitä täydentävä kieli.

Tavoitteena on mahdollistaa fysiikan opettaminen samanaikaisesti
suomen- ja englanninkielisille opiskelijoille samassa
opetusryhmässä Kiviruukin lukiossa.

Kyseessä on pedagoginen ja tekninen kehitystehtävä.

Tutustu ensin nykyiseen toteutukseen, erityisesti:

- fysiikkalabra/scripts/oppituntikalvot.py
- fysiikkalabra/assets/shared/oppituntikalvot/
- fysiikkalabra/assets/shared/esitykset/kalvot.js
- fysiikkalabra/assets/shared/esitykset/kalvot.css
- content/fi/ ja content/en/ -hakemistojen kalvot.json-tiedostot
- FY9:n units-rakenne
- docs/briefs/oppituntikalvot-2026-12-23.md
- nykyiset kalvojen tarkistus- ja auditointityökalut

Säilytä nykyinen Ruukkilabran visuaalinen ilme, typografia,
värimaailma, kuvitukset, animaatiot ja pedagoginen rakenne.

1. OPPITUNTIKALVOJEN LUETTELO

Muuta /kalvot/-hakemiston Oppituntikalvot-luettelon jokaisen
oppitunnin kielivalinnat.

Nykyinen:
Suomi   English

Uusi:
FI   EN   EN+FI

Järjestys on aina FI, EN, EN+FI.

- FI avaa nykyisen suomenkielisen esityksen.
- EN avaa nykyisen englanninkielisen esityksen.
- EN+FI avaa uuden kaksikielisen esityksen.
- Oppitunnin otsikon klikkaaminen toimii kuten nykyisin.
- EN+FI näkyy jokaisella oppitunnilla, jolla on molemmat
  kieliversiot ja toimiva kaksikielinen esitys.
- Toteuta kielivalinnat selkeinä, kompakteina ja keskenään
  yhdenmukaisina linkkeinä tai painikkeina.
- Säilytä nykyinen kolmen sarakkeen asettelu työpöydällä.
- Älä pienennä oppituntien otsikoiden kirjasinkokoa.
- Pitkät otsikot saavat rivittyä.
- Kielivalinnat eivät saa rivittyä keskenään eri riveille.
- Pienillä näytöillä kielivalinnat voivat siirtyä otsikon alle.
- Lisää saavutettavat nimet ja selittävät tooltipit.

Älä muuta yleistä /esitykset/-esittelymateriaalien luetteloa
tämän tehtävän yhteydessä. Kohteena ovat FY1–FY9-oppituntikalvot.

2. KAKSIKIELISEN ESITYKSEN PERIAATE

EN+FI-tilassa molemmat kielet ovat näkyvissä yhtä aikaa.

Englanti:
- Pääkieli.
- Näkyy aina ensin.
- Normaali esityksen tekstiväri.
- Hieman suurempi kirjasinkoko.

Suomi:
- Englanninkielisen tekstin alapuolella.
- Noin 85–90 % englanninkielisen tekstin koosta.
- Hieman hillitympi mutta riittävän tumma tekstiväri.
- Säilytä hyvä luettavuus myös luokkahuoneen takaosasta.
- Ei pitkiä kursivoituja tekstikappaleita.

Pidä saman asian englannin- ja suomenkieliset vastineet
lähellä toisiaan.

Älä rakenna kahta kokonaista rinnakkaista kielipalstaa.
Älä myöskään näytä ensin koko englanninkielistä sisältöä ja
sen jälkeen koko suomenkielistä sisältöä.

Kieliversiot yhdistetään merkitykseltään vastaaviksi pareiksi.

Esimerkiksi:

Newton's second law
Newtonin II laki

How does acceleration change when the net force doubles?
Miten kiihtyvyys muuttuu, kun kokonaisvoima kaksinkertaistuu?

3. AVAINSANOJEN KOROSTAMINEN

Tämä on keskeinen pedagoginen ominaisuus.

Fysiikan tärkeimpien käsitteiden tulee erottua molempien
kielten tekstistä niin, että opiskelija pystyy helposti
yhdistämään englannin- ja suomenkielisen käsitteen.

Esimerkiksi:

How does **acceleration** change when the **net force** doubles?
Miten **kiihtyvyys** muuttuu, kun **kokonaisvoima** kaksinkertaistuu?

Explain your answer to a partner. Use the terms **mass**
and **net force**.
Perustele vastauksesi parillesi. Käytä käsitteitä
**massa** ja **kokonaisvoima**.

Toteuta avainsanoille yhteinen semanttinen merkintä ja CSS-tyyli,
esimerkiksi .key-term.

Visuaalinen tavoite:

- Selkeä lihavointi, font-weight noin 700.
- Lisäksi hienovarainen vaaleankeltainen tai Ruukkilabran
  brändiväreihin sopiva korostuskynämäinen tausta sanan
  alaosassa.
- Vaihtoehtoisesti hienovarainen paksuhko alleviivaus.
- Korostus ei saa näyttää hyperlinkiltä.
- Ei erillisiä laatikoita tai pillereitä sanojen ympärille.
- Korostus ei muuta rivikorkeutta.
- Sama korostustapa molemmilla kielillä.
- Korostuksen on erotuttava myös tummilla kalvoilla.
- Korostuksen pitää toimia myös tulosteessa lihavoinnin avulla.

Korosta erityisesti:

- Fysiikan keskeiset käsitteet.
- Uudet suureet.
- Käsitteet, jotka helposti sekoitetaan keskenään.
- Fysiikan keskeiset riippuvuudet ja ilmaisut.

Esimerkkejä:

mass — massa
weight — paino
net force — kokonaisvoima
acceleration — kiihtyvyys
velocity — nopeus
speed — vauhti (nopeuden itseisarvo)
displacement — siirtymä
work — työ
power — teho
momentum — liikemäärä
electric field — sähkökenttä
directly proportional — suoraan verrannollinen
inversely proportional — kääntäen verrannollinen
remains constant — pysyy vakiona
is conserved — säilyy

Käytä fysiikan vakiintunutta suomen- ja englanninkielistä
terminologiaa sekä Ruukkilabran olemassa olevaa sanastoa.

Huomioi suomen kielen taivutusmuodot ja englannin monisanaiset
käsitteet.

Älä korosta jokaista substantiivia tai kokonaisia virkkeitä.
Tavoitteena on yleensä 1–3 korostettua käsitettä yhdessä
tekstikokonaisuudessa.

Hyödynnä nykyistä **bold**-merkintää ja olemassa olevaa
sisältörakennetta mahdollisuuksien mukaan.

Älä toteuta korostuksia pelkällä globaalilla merkkijonojen
korvaamisella, joka voi rikkoa matemaattisia merkintöjä,
HTML-rakenteita tai muuttaa käsitteen merkitystä.

4. ERI KALVOTYYPPIEN TOTEUTUS

A. Otsikkokalvot

- Englanninkielinen otsikko suurimpana.
- Suomenkielinen otsikko sen alla hieman pienempänä.
- Keskeiset käsitteet kielipareina.
- Yksi yhteinen kuvitus.

Esimerkiksi:

Force and motion
Voima ja liike

force – voima
mass – massa
acceleration – kiihtyvyys

B. Teoriakalvot

- Määritelmät ja keskeiset johtopäätökset molemmilla kielillä.
- Englanti ensin, suomi heti alla.
- Keskeiset käsitteet korostettuina.
- Yhteinen kuva ja matemaattinen malli.
- Vältä tarpeetonta tekstin toistamista.

C. Ennusta- ja pohdintakalvot

- Kysymys molemmilla kielillä.
- Vastausvaihtoehdot molemmilla kielillä silloin, kun ne
  sisältävät luonnollista kieltä.
- Yhteisiä matemaattisia tai kuvallisia vastausvaihtoehtoja
  ei kahdenneta.
- Vastaus ei saa paljastua ennen nykyistä paljastusvaihetta.

D. Esimerkkilaskut

- Tehtävänanto molemmilla kielillä.
- Tunnetut suureet vain kerran.
- Malliyhtälöt vain kerran.
- Yhtälön ratkaiseminen vain kerran.
- Lukuarvojen ja yksiköiden sijoitukset vain kerran.
- Numeerinen vastaus vain kerran.
- Fysikaaliset perustelut ja sanalliset johtopäätökset
  molemmilla kielillä.

Säilytä nykyinen fysiikan ratkaisukäytäntö ja KaTeX-renderöinti.

E. Kokeelliset työt ja simulaatiot

- Työskentelyohjeet molemmilla kielillä.
- Erityisesti turvallisuusohjeet kokonaisuudessaan molemmilla
  kielillä.
- Yksi yhteinen simulaatio, mittaus tai animaatio.
- Simulaation ensisijainen käyttöliittymä englanniksi.
- Tarvittaessa keskeiset käyttöliittymän käsitteet
  suomeksi simulaation yhteydessä.
- Älä upota kahta simulaatiota samalle kalvolle.
- Säilytä simulaation nykyinen toimintalogiikka.

F. Muistiinpanokalvot

- Säilytä nykyinen kynäsymboli.
- Tee selväksi, mitä opiskelijan tulee kirjoittaa vihkoon.
- Opiskelija voi tehdä muistiinpanonsa omalla
  opiskelukielellään.
- Kaavat ja piirrokset esitetään vain kerran.

5. KUVITUKSET JA FYSIIKAN MERKINNÄT

Kuvat, kuvaajat, voimakuviot ja animaatiot ovat yhteisiä.

Älä monista samaa kuvaa kahteen kieliversioon.

Säilytä nykyiset fysiikan värikoodit:

- Voima punaisella.
- Kiihtyvyys vihreällä.
- Nopeus sinisellä.

Pidä käsitteiden tekstikorostukset erillään näistä
fysikaalisten suureiden värikoodeista.

Säilytä vektorimerkinnät, suureiden tunnukset, yksiköt,
alaindeksit ja matemaattinen täsmällisyys.

Kuvien sisäiset pitkät tekstiselitteet ovat ensisijaisesti
englanniksi. Lisää keskeinen suomenkielinen vastine vain,
jos se voidaan tehdä kuvan luettavuutta heikentämättä.

6. ANIMAATIOT JA VAIHEITTAINEN PALJASTAMINEN

Nykyiset vaiheittaiset paljastukset ovat pedagogisesti tärkeitä.

Englannin- ja suomenkielinen vastine paljastuvat samalla
klikkauksella.

Esimerkiksi:

Klikkaus 1:
- Englanninkielinen kysymys.
- Suomenkielinen kysymys.

Klikkaus 2:
- Yhteinen voimakuvio.

Klikkaus 3:
- Yhteinen yhtälö.

Klikkaus 4:
- Englanninkielinen johtopäätös.
- Suomenkielinen johtopäätös.

Älä kaksinkertaista klikkausten määrää.

Säilytä nykyiset näppäimistökomennot, koko näytön tila,
lukutila, diojen numerointi, muistiinpanot ja mahdollisuus
siirtyä suoraan tiettyyn diaan.

7. TEKNINEN ARKKITEHTUURI

Toteuta EN+FI ensisijaisesti nykyisten FI- ja EN-lähteiden
pohjalta generoitavana esitystilana.

Älä luo kolmatta kokonaan erikseen ylläpidettävää
kalvot.json-sisältökokoelmaa.

Nykyiset FI- ja EN-lähteet ovat sisällön ensisijaiset lähteet.

Tarkista, miten nykyisten kieliversioiden kalvot,
sisältölohkot, kuvat ja paljastusvaiheet vastaavat toisiaan.

Älä oleta, että kaikki kieliversiot voidaan yhdistää
turvallisesti pelkän taulukkoindeksin perusteella.

Hyödynnä pysyviä tunnisteita ja lisää tarvittaessa
sisältölohkojen vastaavuustunnisteita.

Mahdollista kaksikieliselle esitykselle tarvittaessa
kalvokohtaiset tiivistykset ja asettelupoikkeukset ilman
koko sisältökokoelman kopioimista.

Esimerkiksi generoitu osoiterakenne voisi olla:

/kalvot/fy4-5.html
/kalvot/fy4-5-en.html
/kalvot/fy4-5-en-fi.html

Sovita ratkaisu nykyiseen build.py- ja
oppituntikalvot.py-arkkitehtuuriin.

EN+FI on esitystila, ei uusi luonnollinen kieli.
Käytä dokumentin pääkielenä englantia ja merkitse
suomenkieliset tekstiosuudet lang="fi"-attribuutilla.

Lisää myös esityksen sisälle kompakti mahdollisuus vaihtaa
FI-, EN- ja EN+FI-tilojen välillä.

Kielenvaihdossa säilytetään mahdollisuuksien mukaan:

- Nykyinen dia.
- Nykyinen paljastusvaihe.
- Esitys- tai lukutila.
- Muut olemassa olevat URL-parametrit.

Säilytä sivuston staattinen toimintaperiaate.
Ei ulkoisia käännöspalveluita, palvelinriippuvuuksia,
kirjautumista tai ajonaikaista tekoälykääntämistä.

8. LUETTAVUUS JA VISUAALINEN SUUNNITTELU

Tärkein suunnitteluperiaate on, että kaksikielinen kalvo
toimii luokkahuoneessa projektorilla esitettynä.

- Säilytä 16:9-kuvasuhde.
- Säilytä riittävä tyhjä tila.
- Kuvitusten on pysyttävä riittävän suurina.
- Englannin ja suomen on oltava luettavissa luokan takaosasta.
- Saman kieliparin sisäinen väli on pienempi kuin kahden
  eri asiakokonaisuuden väli.
- Älä ratkaise tilanpuutetta pienentämällä koko kalvon
  kirjasinkokoa.
- Tiivistä tarvittaessa sanallista sisältöä säilyttäen
  fysikaalinen täsmällisyys.
- Käytä tarvittaessa vaiheittaista esittämistä.
- Jos sisältö ei edelleenkään mahdu, mahdollista hallittu
  jakaminen useammalle dialle ja säilytä vastaavuus
  yksikielisiin esityksiin.

Älä lisää tarpeettomia kielilippuja, FI/EN-tunnisteita
jokaisen virkkeen eteen, uusia korttirakenteita tai
koriste-elementtejä.

9. PILOTTI

Toteuta ensin toimiva EN+FI-pilotti nykyisten kalvojen
pohjalta seuraavista aiheista:

- FY3: massa ja paino.
- FY4: Newtonin II laki.
- FY5: voiman momentti.

Etsi aiheita vastaavat todelliset luvut lähdekoodista.

Pilotissa on oltava mukana ainakin:

- Otsikkokalvo.
- Käsitteitä sisältävä teoriakalvo.
- Ennustekysymys.
- Kuvallinen fysiikan malli.
- Vaiheittain avautuva esimerkkilasku.
- Simulaatiokalvo, jos aiheessa on sellainen.
- Johtopäätös tai yhteenveto.

Tee erityisesti seuraavan kaltainen ennustekalvo:

Newton's second law
Newtonin II laki

How does **acceleration** change when the **net force** doubles?
Miten **kiihtyvyys** muuttuu, kun **kokonaisvoima** kaksinkertaistuu?

Yhteinen kuva kahdesta samanmassaisesta vaunusta.

Vaunu A:
m = 2 kg
ΣF = 4 N
a = 2 m/s²

Vaunu B:
m = 2 kg
ΣF = 8 N
a = ?

Voimanuolet punaisella ja oikeassa mittasuhteessa.
Kiihtyvyydet vihreällä.

Explain your answer to a partner. Use the terms **mass**
and **net force**.
Perustele vastauksesi parillesi. Käytä käsitteitä
**massa** ja **kokonaisvoima**.

Seuraavalla paljastusvaiheella näytetään laskennallinen
ratkaisu ja kaksikielinen johtopäätös.

10. LAADUNVARMISTUS JA LAAJENNUS

Tarkista pilotti visuaalisesti selaimessa.

Ota kuvakaappaukset vähintään seuraavissa resoluutioissa:

- 1920 × 1080
- 1366 × 768
- 1280 × 720

Tarkista lisäksi lukutila ja mobiilinäkymä.

Varmista automaattisesti ja visuaalisesti:

- Ei päällekkäisiä tekstejä.
- Ei kalvon ulkopuolelle meneviä sisältöjä.
- Ei katkenneita kaavoja.
- Ei kahdennettuja kuvia tai simulaatioita.
- Ei puuttuvia kielipareja.
- Ei eri merkityksisiä käännöspareja.
- Avainsanat korostuvat molemmilla kielillä.
- Paljastusvaiheet toimivat synkronoidusti.
- Nykyiset FI- ja EN-esitykset säilyvät toimivina.
- Oppituntikalvojen luettelossa näkyvät FI, EN ja EN+FI.
- Kaikki kielilinkit johtavat oikeisiin esityksiin.

Tee pilotista visuaalinen vertailu FI-, EN- ja EN+FI-tilojen
välillä.

Korjaa havaitut ongelmat ennen laajennusta.

Laajenna tämän jälkeen toimiva ratkaisu kaikkiin
FY1–FY9-oppituntikalvoihin, joista on olemassa molemmat
kieliversiot.

Raportoi erikseen kaksikielisten esitysten kattavuus,
mahdolliset puuttuvat kieliversiot, poikkeavat kalvorakenteet
ja manuaalista sisällöllistä tarkistusta vaativat kohdat.

Tavoitteena on ylläpidettävä, pedagogisesti toimiva
kaksikielinen esitysjärjestelmä, jossa englanti on opetuksen
pääkieli ja suomi tukee fysiikan käsitteiden ymmärtämistä.
````
