<!-- Opettajan toimeksianto 2026-12-27, sanasta sanaan (työjono 119). -->

# Ruukkilabra – EN+FI-kalvojen uudistus: kaksikielinen sanastopalkki

## 1. Tavoite

Uudista Ruukkilabran EN+FI-oppituntikalvojen kielipedagoginen
ja visuaalinen toteutus.

https://ruukkilab.fi/kalvot/

Nykyisessä EN+FI-toteutuksessa lähes kaikki englanninkielinen
sisältö esitetään myös kokonaisina suomenkielisinä virkkeinä.

Tämä kasvattaa kalvojen tekstimäärää, pienentää kuville
käytettävissä olevaa tilaa ja lisää opiskelijan kognitiivista
kuormitusta.

Muuta EN+FI-tila englanninkieliseksi esitykseksi, jossa
suomenkielistä fysiikan käsitteistöä tuetaan kalvokohtaisella
sanastopalkilla.

Pedagoginen tavoite on tukea CLIL-opetusta,
kielitietoista fysiikan opetusta ja samanaikaisesti
suomen- ja englanninkielisistä opiskelijoista koostuvia
opetusryhmiä.

Englanti on ensisijainen opetuskieli.
Suomi toimii käsitteellisenä tukikielenä.

Osa opiskelijoista suorittaa fysiikan ylioppilaskokeen
suomeksi, joten fysiikan täsmällisen suomenkielisen
sanaston oppiminen on tärkeää.

## 2. Selvitä nykyinen toteutus

Tutustu ennen muutoksia:

- Nykyiseen EN+FI-generointiin
- kalvot_parit.py-tiedostoon ja vastaaviin komponentteihin
- Nykyiseen käsitteiden korostusjärjestelmään
- FI- ja EN-lähdetiedostoihin
- Yhteisiin kalvopohjiin ja CSS-tyyleihin
- Esitys- ja lukutilan toteutukseen
- Vaiheittaiseen paljastamiseen
- Nykyiseen fysiikan sanastoon ja käännöksiin
- PR #2169:n toteutukseen
- PR #2178:n kalvouudistukseen
- KALVOT_DESIGN_GUIDE.md-ohjeeseen, jos saatavilla

Varmista yhteensopivuus käynnissä olevan pedagogisen
kalvouudistuksen kanssa.

Hyödynnä nykyistä arkkitehtuuria ja olemassa olevia
käännöksiä mahdollisimman kattavasti.

## 3. Kieliversioiden toimintaperiaate

FI:
- Säilyy kokonaan suomenkielisenä.
- Ei muutoksia sisältöön tai ulkoasuun tämän työn vuoksi.

EN:
- Säilyy kokonaan englanninkielisenä.
- Ei muutoksia sisältöön tai ulkoasuun tämän työn vuoksi.

EN+FI:
- Käyttää lähtökohtaisesti EN-version sisältöä ja sommittelua.
- Englanninkielinen otsikko.
- Englanninkielinen leipäteksti.
- Englanninkieliset kuvat ja kuvamerkinnät.
- Yhteiset matemaattiset kaavat.
- Englanninkieliset avainkäsitteet korostetaan tekstissä.
- Suomenkieliset vastineet esitetään sanastopalkissa.
- Kokonaiset suomenkieliset käännökset ovat tarvittaessa
  saatavilla erillisellä toiminnolla.

Poista oletusarvoisesta esitystilasta englanninkielisten
virkkeiden alla toistuvat kokonaiset suomennokset.

Älä poista olemassa olevia suomennoksia lähdeaineistosta.

## 4. Sanastopalkin visuaalinen toteutus

Lisää EN+FI-kalvojen varsinaisen sisältöalueen alareunaan
yhteinen sanastopalkki.

Sanastopalkki kuuluu kalvoon ja näkyy myös
kokonäyttötilassa.

Se sijaitsee varsinaisen kalvosisällön alapuolella ja
navigointipalkin yläpuolella.

### Ulkoasu

- Ruukkilabran nykyiseen ilmeeseen sopiva
- Hyvin vaalea vihreä tai lämmin neutraali tausta
- Tarvittaessa ohut, hillitty yläreunan erotusviiva
- Ei voimakkaita varjoja
- Ei erillisiä kortteja jokaiselle käsitteelle
- Ei suuria värillisiä laatikoita
- Ei ylimääräisiä lippuikoneita
- Ei erillistä Vocabulary/Sanasto-otsikkoa, ellei sille
  havaita selvää tarvetta
- Ei tarpeettomia koristeita

Sanastopalkin tulee näyttää luonnolliselta osalta kalvoa.

Käytä nykyisiä fontteja ja CSS-värimuuttujia.

### Typografia

Englanninkielinen käsite:
- Lihavoitu
- Tumma ja hyvin erottuva
- Sama käsitekorostus kuin kalvon leipätekstissä

Suomenkielinen vastine:
- Normaali fonttipaino
- Hieman englanninkielistä käsitettä pienempi
- Tumma harmaa tai tumma vihreä
- Riittävä kontrasti projektorikäyttöön

Esitystapa esimerkiksi:

net force – kokonaisvoima
mass – massa
acceleration – kiihtyvyys

Sijoita sanaparit ensisijaisesti samalle vaakariville
tasapainoisesti koko kalvon leveydelle.

Erota sanaparit riittävällä tyhjällä tilalla tai hyvin
hillityllä pystysuuntaisella erotusviivalla.

Yksittäisen sanaparin tulee hahmottua yhdeksi kokonaisuudeksi.

Jos käsitteet ovat pitkiä, englanninkielinen termi voidaan
esittää suomenkielisen termin yläpuolella.

### Tilankäyttö

- Sanastopalkin tavoitekorkeus noin 7–10 % kalvosta.
- Tarvittaessa enintään noin 15 %.
- Ensisijaisesti yksi vaakarivi.
- Tarvittaessa kaksi tasapainoista riviä.
- Ei vaakasuuntaista vieritystä.
- Ei tekstin leikkautumista.
- Ei kolmea tai useampaa ahdasta tekstiriviä.
- Älä pienennä fonttia luettavuuden kustannuksella.

Jos kalvolla ei ole tarpeellisia sanastopareja,
jätä palkki kokonaan pois ja vapauta tila muulle sisällölle.

## 5. Käsitteiden korostaminen leipätekstissä

Säilytä nykyisen kaksikielisen toteutuksen onnistunut
avainsanojen korostaminen.

Käytä ensisijaisesti:

- Lihavointia
- Hillittyä vaaleankeltaista alleviivaavaa korostusta
  nykyisen toteutuksen mukaisesti

Korostuksen tulee yhdistää tekstissä esiintyvä käsite
sanastopalkissa olevaan käsitteeseen.

Esimerkiksi:

The NET FORCE acting on an object determines
its ACCELERATION.

Sanastopalkissa:

net force – kokonaisvoima
acceleration – kiihtyvyys

Älä käytä varsinaisessa toteutuksessa suuraakkosia
korostamiseen. Yllä oleva esimerkki havainnollistaa
ainoastaan korostettavia kohtia.

Korosta kokonainen fysiikan käsite:

- net force
- kinetic energy
- magnetic flux
- electric field strength
- specific heat capacity

Älä korosta käsitteen yksittäisiä sanoja erikseen.

Samaa käsitettä ei tarvitse korostaa jokaisessa
esiintymässä samalla kalvolla.

Erota tarvittaessa käsitteellinen sanastokorostus
muusta pedagogisesta lihavoinnista.

## 6. Sanaston valintaperiaatteet

Sanastopalkki on pedagogisesti kuratoitu fysiikan sanasto.

Tavoitteena on yleensä 2–4 käsitettä kalvoa kohden.

- Vähintään 0
- Tavallisesti 2–4
- Enintään 5 perustellusta syystä

Älä täytä palkkia tarpeettomilla sanoilla.

Valitse ensisijaisesti:

1. Uudet fysiikan käsitteet
2. Kalvon ymmärtämisen kannalta olennaiset käsitteet
3. Fysiikan suureet
4. Fysikaaliset ilmiöt
5. Mittalaitteet ja laboratoriovälineet
6. Kuvaajien tulkinnan keskeiset käsitteet
7. Matemaattisen mallintamisen käsitteet
8. Ylioppilaskokeessa tarvittava terminologia

Älä käännä tavallisia yleiskielen sanoja, ellei niillä
ole fysiikassa erityistä merkitystä.

Älä lisää sanastoon automaattisesti:

- kaikkia substantiiveja
- kaikkia verbejä
- kaikkia lihavoituja sanoja
- itsestään selviä yleiskielen ilmauksia
- matemaattisia symboleja sellaisenaan
- yksiköitä ilman pedagogista perustetta

Käsitteet esitetään sanastopalkissa lähtökohtaisesti
perusmuodossa, vaikka ne esiintyisivät leipätekstissä
monikossa tai muussa taivutusmuodossa.

## 7. Fysiikan terminologian täsmällisyys

Hyödynnä ensisijaisesti Ruukkilabran olemassa olevia
ja tarkistettuja FI- ja EN-käännöksiä.

Huomioi erityisesti monimerkityksiset käsitteet.

Esimerkkejä:

- speed – vauhti
- velocity – nopeus
- acceleration – kiihtyvyys
- net force – kokonaisvoima
- weight – paino
- mass – massa
- normal force – tukivoima (asiayhteyden mukaan)
- frictional force – kitkavoima
- momentum – liikemäärä
- impulse – impulssi
- torque – momentti
- work – työ
- power – teho
- energy – energia
- internal energy – sisäenergia
- specific heat capacity – ominaislämpökapasiteetti
- thermal equilibrium – lämpötasapaino
- phase transition – olomuodon muutos
- dew point – kastepiste
- relative humidity – suhteellinen kosteus
- electric current – sähkövirta
- voltage – jännite
- resistance – resistanssi
- magnetic flux – magneettivuo
- induced emf – induktiojännite
- wavelength – aallonpituus
- frequency – taajuus
- amplitude – amplitudi
- interference – interferenssi
- diffraction – diffraktio
- half-life – puoliintumisaika
- binding energy – sidosenergia
- uncertainty – epävarmuus
- measurement uncertainty – mittausepävarmuus
- systematic error – systemaattinen virhe
- random error – satunnaisvirhe

Tarkista asiat aina kyseisen luvun fysikaalisessa
asiayhteydessä.

Älä toteuta käännöksiä pelkällä merkkijonojen
automaattisella korvaamisella.

Huolehdi käsitteiden yhdenmukaisuudesta FY1–FY9-moduulien
välillä.

## 8. Kalvotyyppikohtaiset ratkaisut

### Otsikkokalvo

- Englanninkielinen pääotsikko
- Suomenkielinen luvun otsikko pienempänä alaotsikkona
- Englanninkieliset oppitunnin pääkohdat
- Sanastopalkissa tärkeimmät uuden luvun käsitteet

### Teoriakalvo

- Englanninkielinen sisältö
- Keskeiset käsitteet korostettuina
- Suomenkieliset vastineet sanastopalkissa
- Mahdollisimman paljon tilaa kuville ja kaavoille

### Ilmiö- ja havainnointikalvo

- Englanninkielinen kysymys
- Suuri kuva, animaatio tai simulaatio
- Vain ilmiön ymmärtämisen kannalta tarpeellinen sanasto

### Ennustustehtävä

- Kysymys ensisijaisesti englanniksi
- Vastausvaihtoehdot englanniksi
- Tarvittaessa keskeiset käsitteet sanastopalkissa

TÄRKEÄÄ:
Sanastopalkki ei saa paljastaa tehtävän oikeaa vastausta
tai käsitettä, joka opiskelijan pitäisi itse päätellä.

### Muistiinpanokalvo

- Säilytä ruutupaperitausta ja kynäsymboli
- Englanninkielinen määritelmä
- Keskeiset fysiikan käsitteet sanastopalkissa
- Mahdollisuus näyttää koko suomenkielinen määritelmä
  tarvittaessa
- Kaava ja kuva esitetään vain kerran

### Laskuesimerkki

- Tehtävänanto englanniksi
- Fysiikan kannalta tärkeät käsitteet sanastopalkissa
- Tarvittaessa mahdollisuus näyttää koko tehtävänanto
  suomeksi erillisellä toiminnolla
- Ei tarpeetonta numeeristen tietojen toistoa

### Ratkaisukalvo

- Englanninkieliset lyhyet perustelut
- Yhteiset suureyhtälöt ja laskutoimitukset
- Sanastopalkki vain, jos se tukee ratkaisun ymmärtämistä

### Koostekalvo

- Keskeiset opitut asiat englanniksi
- Luvun tärkeimmät fysiikan käsitteet sanastopalkissa

### Simulaatiokalvo

- Säilytä simulaation käytettävyys
- Älä pienennä simulaatiota merkittävästi
- Sanastopalkin voi tarvittaessa piilottaa
- Hyödynnä erityisesti simulaation säätimien ja suureiden
  keskeisiä käsitteitä

## 9. Vaiheittainen paljastaminen

Sanastopalkin tulee olla yhteensopiva nykyisen
fragmentti- ja paljastusjärjestelmän kanssa.

Älä paljasta sanastopalkissa etukäteen käsitteitä,
jotka kuuluvat vasta myöhempään opetuksen vaiheeseen.

Esimerkiksi:

Ensimmäinen näkymä:
- Opiskelijalle näytetään huurtunut lasi.
- Kysytään, mistä vesi on peräisin.

Sanastopalkissa ei vielä näytetä vastausta
"condensation – tiivistyminen", jos kyseinen käsite
on tarkoitus oivaltaa.

Seuraava vaihe:
- Tiivistyminen selitetään.
- Sanastopalkkiin ilmestyy vastaava käsitepari.

Huolehdi siitä, että:

- Sanastopalkki ei aiheuta muun sisällön hyppimistä.
- Sanastopalkin korkeus pysyy mahdollisuuksien mukaan
  samana kalvon eri vaiheissa.
- Taaksepäin siirtyminen palauttaa oikean sanaston.
- Sama käsite ei ilmesty palkkiin kahdesti.
- Sanasto ei vaadi ylimääräisiä klikkauksia.

## 10. Täydellisen suomennoksen näyttäminen

Säilytä mahdollisuus näyttää tarvittaessa koko
suomenkielinen sisältö EN+FI-esityksessä.

Toteuta kevyt valinnainen toiminto, esimerkiksi:

T = näytä/piilota suomennos

Tarkista ensin, ettei näppäin ole jo käytössä.

Lisää tarvittaessa hillitty kuvake nykyiseen
navigointipalkkiin.

Toiminnon tulee:

- Näyttää nykyisen kalvon suomenkielinen sisältö.
- Säilyttää nykyinen kalvo ja paljastusvaihe.
- Olla helposti suljettavissa samalla näppäimellä ja Escillä.
- Toimia kokonäyttötilassa.
- Olla käytettävissä myös ilman näppäimistöä.
- Välttää jo olemassa olevien kaavojen ja kuvien
  tarpeetonta kahdentamista.
- Säilyttää vastausten vaiheittainen paljastaminen.

Älä lisää pysyvää ylimääräistä tekstipalstaa
normaaliin esitystilaan.

## 11. Lukutila

Säilytä EN+FI-lukutilassa täydet suomenkieliset
käännökset itsenäistä opiskelua varten.

Lukutilassa voidaan näyttää:

- Englanninkielinen pääteksti
- Suomenkielinen vastine
- Yhteiset kaavat
- Yhteiset kuvat
- Keskeinen sanasto

Vältä tarpeetonta saman käsitteen moninkertaista
toistamista myös lukutilassa.

## 12. Tekninen toteutus

Toteuta ratkaisu yhteisenä komponenttina, joka toimii
kaikissa FY1–FY9-esityksissä.

Hyödynnä nykyistä käsitteiden tunnistus- ja
käännösjärjestelmää.

Mahdollista:

- Yhteinen fysiikan EN–FI-sanasto
- Kalvokohtaiset käsitteiden valinnat
- Kalvokohtaiset poikkeukset
- Käsitteiden priorisointi
- Paljastusvaiheeseen sidottu sanasto
- Tarvittaessa sanastopalkin poistaminen yksittäiseltä
  kalvolta
- Monisanaiset fysiikan käsitteet
- Asiayhteydestä riippuvat käännökset

Älä tee manuaalisesti ylläpidettävää erillistä kopiota
jokaisesta EN+FI-kalvosta, jos nykyinen generointiprosessi
mahdollistaa yhteisen toteutuksen.

Älä lisää ulkoisia API-riippuvuuksia tai ajonaikaista
automaattikääntämistä.

Säilytä sivuston nykyinen staattinen toimintaperiaate.

## 13. Konkreettiset esimerkit

### FY4 – Newton's second law

Kalvon sisältö:

The net force acting on an object determines
its acceleration.

ΣF = ma

Kuva:
Kaksi erimassaista kappaletta, joihin vaikuttaa
yhtä suuri kokonaisvoima.

Sanastopalkki:

net force – kokonaisvoima
mass – massa
acceleration – kiihtyvyys

### FY3 – Changes of state

Kalvon sisältö:

During melting, energy is absorbed while
the temperature remains constant.

Kuva:
Lämpenemiskäyrä ja olomuodon muuttuminen
hiukkastasolla.

Sanastopalkki:

melting – sulaminen
temperature – lämpötila
latent heat of fusion – ominaissulamislämpö

Tarkista viimeisen termin täsmällinen englanninkielinen
muoto käsiteltävän suureen mukaan.

### FY5 – Standing waves

Kalvon sisältö:

At a node, the displacement is always zero.
At an antinode, the amplitude is greatest.

Kuva:
Seisova aalto, jossa solmut ja kuvut merkittyinä.

Sanastopalkki:

standing wave – seisova aalto
node – solmu
antinode – kupu
amplitude – amplitudi

### FY7 – Electromagnetic induction

Kalvon sisältö:

A changing magnetic flux induces an emf in the coil.

Kuva:
Magneetti, käämi ja jännitemittari.

Sanastopalkki:

magnetic flux – magneettivuo
coil – käämi
induced emf – induktiojännite

## 14. Pilotointi

Toteuta ensin yhteinen komponentti ja testaa sitä
seuraavissa viidessä esityksessä:

- FY1.3 Mittaaminen ja mittauksen luotettavuus
- FY3.7 Olomuodon muutokset
- FY4.4 Newtonin toinen laki
- FY5.12 Aaltojen yhteisvaikutus
- FY7.5 Sähkömagneettinen induktio

Huomioi PR #2178:ssa uudistettujen pilottien
uusimmat versiot ja niiden yhteensopivuus.

Tee vertailukuvat nykyisestä ja uudesta EN+FI-tilasta.

Testaa erityisesti:

1. Lyhyet käsitteet
2. Pitkät fysiikan käsitteet
3. Neljä tai viisi sanastoparia
4. Matemaattisesti raskaat kalvot
5. Suuret havainnekuvat
6. Ennustustehtävät
7. Muistiinpanokalvot
8. Simulaatiot
9. Kalvot ilman sanastoa
10. Vaiheittain päivittyvä sanasto

## 15. Laadunvarmistus

Testaa oikeassa selaimessa vähintään:

- 1920 × 1080
- 1366 × 768
- 1280 × 720
- 1024 × 768
- Lukutila 390 px leveydellä

Tarkista myös kokonäyttötila.

Varmista:

- Ei ylivuotoja.
- Ei päällekkäisiä elementtejä.
- Ei leikkautuvia sanoja.
- Ei tarpeettoman pieniä fontteja.
- Ei kuvan tai kaavan merkittävää pienenemistä.
- Ei kalvon sisällön hyppimistä klikkausten aikana.
- Ei vastausten ennenaikaista paljastumista.
- Ei virheellisiä termipareja.
- FI- ja EN-versiot säilyvät ennallaan.
- Nykyinen navigointi ja näppäimistöohjaus toimivat.
- Sanastopalkki on luettavissa luokkahuoneen takaosasta.

Lisää mahdollisuuksien mukaan automaattiset tarkistukset
sanastopalkin ylivuodoille, puuttuville käännöksille,
päällekkäisille termeille ja liian täysille sanastopalkeille.

Tarkista lopputulos myös visuaalisesti kuvakaappauksista.

## 16. Arviointi ja raportointi

Pyydä toteutuksesta riippumaton arvio projektin
käytettävissä olevilta asiantuntija-agenteilta.

Arvioi erityisesti:

- Fysiikan terminologian oikeellisuus
- Kielipedagoginen toimivuus
- Englannin asema pääkielenä
- Suomenkielisen käsitetuen riittävyys
- Visuaalinen selkeys
- Luettavuus
- Opiskelijan kognitiivinen kuormitus

Raportoi ennen–jälkeen-vertailuna:

- Näkyvän tekstin määrä
- Suomenkielisen tekstin määrä
- Keskimääräinen sanastoparien määrä
- Kuville vapautunut tila
- Käytetyt fonttikoot
- Havaitut taitto-ongelmat
- Puuttuvat ja epävarmat käännökset
- Visuaalisten tarkistusten tulokset

Tavoittele nykyiseen EN+FI-versioon verrattuna noin
30–45 % vähennystä näkyvän tekstin määrään säilyttäen
englanninkielinen opetussisältö.

Tämä on tavoite, ei mekaaninen vaatimus.

Toteuta ensin viiden esityksen pilotti ja toimita
visuaaliset vertailukuvat arvioitavaksi ennen koko
128 esityksen laajennusta.

## 17. Lopullinen suunnitteluperiaate

EN+FI-kalvon tulee näyttää ensi silmäyksellä
selkeältä englanninkieliseltä fysiikan oppituntikalvolta.

Suomenkielinen sanastopalkki täydentää opetusta
rauhallisesti ja auttaa opiskelijaa yhdistämään
englanninkieliset fysiikan käsitteet niiden
suomenkielisiin vastineisiin.

Fysiikan ilmiö, havainnekuva ja keskeinen ajatus
ovat edelleen kalvon tärkeimmät elementit.
