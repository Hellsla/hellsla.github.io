# TSC:n julkaistut sivut: opettajan toimeksianto 2026-12-09 (sanatarkasti)

Opettajan viesti koordinaattorille 2026-12-09, sanatarkasti. Päätökset: opettaja (B 340 `docs/hyvaksynnat.md`).
Työjonon kohdat 71.4 (sisältö, A) ja 71.5 (jaetut muutokset, B). Ei sisällä hakemusta tai henkilötietoja.

---

Tehtävä: Transatlantic Space Campin (TSC) julkaistut sivut vastaamaan hankehakemusta
paremmin ja puhuttelemaan 16–19-vuotiasta. Olen opettaja, ja tämän viestin päätökset
ovat minun.

TAUSTA
Sivuja ruukkilab.fi/TSC, transatlantic-flight-plan, -mission-projects, -book-club ja
-lesson-2 verrattiin 9.12.2026 OPH:lle lähetettyyn hakemukseen (Transatlantic Classroom
Program) ja Pluris Academyn infopakettiin. Runko vastaa hakemusta. Ongelma on kaksiosainen:
hakemuksen vetävimmät asiat puuttuvat sivuilta, ja varaumat ("nothing promises", "(?)",
"No drones") hallitsevat sävyä. Sivut lukevat kuin kurssiesite ja käyttöehdot, eivät kutsu.
Rahoituspäätöstä ei vielä ole.

ENNEN ALOITUSTA
Lue CLAUDE.md, fysiikkalabra/CLAUDE.md ja
fysiikkalabra/docs/audits/transatlantic-space-camp/COURSE_BLUEPRINT.md. Tarkista mainin CI.
Katso avoimet PR:t, jotka koskevat tiedostoa fysiikkalabra/jaksot/transatlantic/jakso.json;
jos sellainen on auki, kerro se ja kysy järjestys ennen kuin muutat mitään. Lisää
työjonoon seuraava vapaa 71.x-kohta ja varaa se ensimmäisessä commitissa.

A. SISÄLTÖ (jakso.json; sama tarkastusportti kuin muissa 71.x-kohdissa)
1. Mission Control alkaa valokuvalla ja yhdellä lauseella, joka kertoo mitä tehdään ja
   kenen kanssa. Johdanto kirjoitetaan uudelleen opiskelijalle; nyt se on hakemustekstiä.
2. * Orlandon matka näkyviin lyhyesti: suunnitteilla joulukuussa 2027, kuusi opiskelijaa
   ja kaksi opettajaa, noin 10 päivää, valinta avoimin ja etukäteen ilmoitetuin perustein,
   toteutuu vain jos rahoitus myönnetään. Mahdollinen vastavierailu keväällä 2028.
3. Pluris ja Garage: yksityinen koulu Orlandossa, Kennedy Space Center noin tunnin päässä.
   Garage-ajatus: luokka on paja, jossa opiskelijat keksivät, rakentavat, testaavat ja
   esittelevät, ja opettaja ohjaa kysymyksillä. Rinnasta se Ahjoon.
4. Varaumat sanotaan kerran ja myönteisesti. Mission Projects -sivun osiot "Safety and
   limits" ja "Before you plan on either" tiivistetään yhdeksi lyhyeksi kappaleeksi.
   * CanSat: "tiimi voi jatkaa kurssin jälkeen CanSat-kilpailuun", ei "the course does not
   build a CanSat". Droonit: kerro mitä tehdään (maarobotit, simulaatiot), älä mitä ei.
5. Projektien nimet ja kysymykset kirjoitetaan tehtäviksi, joihin halutaan tarttua.
   Fysiikka ja mitattava kysymys säilyvät. Missio A:han tulee näkyviin yritysnäkökulma
   (Pluris: suunnittele asumus tai mönkijä, rakenna malli, pitchaa se yrityksenä).
6. B2:sta Suomi–Florida-vertailu avoimella satelliittidatalla: lumi ja metsät vastaan
   hurrikaanit ja rannikko. Tämä on Pluriksen oma ehdotus.
7. Pitch nostetaan päätuotosten joukkoon projektin, kirjan ja lehden rinnalle.
8. * Transatlantic Voices mainitaan nimeltä lehden suunniteltuna julkaisupaikkana.
9. * Urat ja jatko-opinnot näkyviin: koulupäivän esittelyt, haastattelut jatko-
   opintotoiveista, Aalto-yliopiston satelliittilaboratorion asiantuntijatapaaminen.
   Lisäksi 1. periodi 2027–28 ja yhteys diplomipolkuihin.
10. Poista kehotus aloittaa oppitunnista 1, kunnes sivu on olemassa; ohjaa Flight Planiin
    ja Lesson 2:een.
11. Päivitä blueprint niiltä osin kuin tähdellä merkityt kohdat muuttavat sitä (rivit
    28–29, Q5, Q11) ja kirjaa päätökset päivämäärällä.

B. JAETUT MUUTOKSET (oma PR, yksin, yhdistetään ensin; sääntö 3)
1. Virhe: ruukkilab.fi/transatlantic-lesson-2 (lang="fi") tavuttaa englannin sanat suomen
   säännöillä ("atmosp-here", "ra-diation", "shiel-ding"; 75 pehmeää tavuviivaa).
   /en/transatlantic-lesson-2 on kunnossa. Selvitä juurisyy ja korjaa niin, ettei
   englanninkielinen kurssi saa suomen tavutusta, ja lisää tarkistus.
2. "Suunnitteilla"-huomautus ja kielihuomautus eivät saa viedä ensimmäistä näkymää
   puhelimella; siirrä ne kuvan ja johdannon alle tai yhdistä yhdeksi riviksi.
3. Valokuvien lähdeviite: näkyviin lyhyt rivi (esim. "Image: NASA/JPL-Caltech"), koko
   lähde, lisenssi ja tekijä avattavaksi. Tiedot eivät saa kadota.
4. local-courses.json: TSC:n kuvaus samaan sävyyn kuin uusi johdanto.

RAJAT
Älä lupaa mitään, mikä ei ole varmaa: matka, vastavierailu, CanSat ja Voices ovat
"planned". Ei tunnistettavia henkilöitä, ei henkilökunnan nimiä, ei logoja. Ahjon säännöt
ja fysiikkalabra/CLAUDE.md:n Never-lista sitovat. Älä kirjoita uusia oppitunteja tai
projektisivuja. Älä lyhennä Lesson 2:ta tässä työssä.

VALMIS, KUN
CI on vihreä ja Mission Controlin ensimmäisessä näkymässä (390 px ja 1280 px) näkyy kuva
ja lause, josta ymmärtää mitä kurssilla tehdään ja kenen kanssa.

PALAUTA
Ennen–jälkeen jokaisesta muutetusta tekstistä, kuvakaappaukset ensimmäisestä näkymästä
molemmilla leveyksillä, tavutusvirheen juurisyy sekä lista siitä, mitä jätit tekemättä ja
miksi. Pysähdy hyväksyntääni varten ennen yhdistämistä.

---

Koordinaattorin muistiinpanot: tähdellä (*) merkityt kohdat A2, A4 (CanSat), A8, A9 ja A11 ovat uutta, hakemuksesta
nousevaa sisältöä; kaikki "planned": matka, vastavierailu, CanSat-jatko ja Voices eivät ole varmoja (rahoituspäätöstä ei
vielä ole). Hakemusta ei kopioida repositorioon; sivuille tuleva teksti kirjoitetaan opiskelijalle (16–19-vuotias).
