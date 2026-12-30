# Dronelabra – Lennä, ohjelmoi ja tutki: suunnitelmaluonnos (vain sisälento)

Laadittu 23.12.2026 lähdepuusta (`jaksot/ahjo/jakso.json`). Luonnos opettajalle: sivustoa tai tekstejä ei ole muutettu. Laajuus 2 op, 16 tuntia × 75 min; tunnit 17–18 ovat valinnainen pelivara (keskeneräiset työt, uusinta, esittelyt).

LOPS 2019 ei anna koulukohtaiselle opintojaksolle valtakunnallisia tavoitteita. Alla tavoitteet ovat kurssin omat, ja ne on kytketty LOPS 2019:n laaja-alaisen osaamisen alueisiin (`docs/lops2019/oph-laaja-alainen-osaaminen-fysiikassa.pdf`). Kytkentä on ehdotus.

Akkuja, vakuutusta ja koulun turvallisuushyväksyntää ei käsitellä tässä; ne on merkitty avoimiksi. Uusia turvallisuusohjeita ei ole kirjoitettu; ne tulevat käyttöön vain opettajan hyväksyminä.

Kaikki lentäminen on sisälentoa. Ulkolento ei kuulu opintojaksoon.

## Tavoitteet

| Kurssin tavoite (sivulta: opiskelija oppii …) | Laaja-alainen osaaminen (LOPS 2019) |
|---|---|
| lennättämään dronea turvallisesti ja toimimaan lentäjänä, tähystäjänä ja turvavastaavana | hyvinvointiosaaminen, vuorovaikutusosaaminen |
| selittämään voimien ja momenttien avulla, miksi nelikopteri leijuu, kallistuu ja kääntyy | monitieteinen ja luova osaaminen |
| kokoamaan ohjelmoitavan dronen ja tarkastamaan sen toiminnan ennen lentoa | monitieteinen ja luova osaaminen, hyvinvointiosaaminen |
| ohjelmoimaan ohjainkortin radio-ohjaimeksi ja lukemaan dronen ohjausohjelmaa | monitieteinen ja luova osaaminen |
| suunnittelemaan lentokokeen, toistamaan mittauksen ja arvioimaan virhelähteet | monitieteinen ja luova osaaminen |
| käsittelemään mittausdataa Pythonilla ja perustelemaan johtopäätökset kuvaajalla | monitieteinen ja luova osaaminen |
| suunnittelemaan, toteuttamaan ja dokumentoimaan oman teknisen ratkaisun | monitieteinen ja luova osaaminen, vuorovaikutusosaaminen, eettisyys ja ympäristöosaaminen |

## Tuntirunko

Runko on sivulla jo oleva; tasot ovat sivulla (Kokeile, Muokkaa, Haasta itsesi). Taulukkoon on lisätty opiskelijan oma päätös ja eriyttäminen. Lentämistä sisältävät tunnit toteutuvat vasta opettajan turvallisuushyväksynnän jälkeen.

| Tunti | Aihe | Tuotos | Opiskelijan päätös | Tuki | Lisähaaste |
|---|---|---|---|---|---|
| 1 | Droneihin tutustuminen ja lentoturvallisuus | Ryhmän tarkistuslista ja lentoalueen piirros, joita käytetään koko opintojakson ajan | turvaraja ja katsojien paikka | valmis tarkistuslistan runko | perustele raja piirroksella |
| 2 | Miksi drone lentää? Voimat ja momentit | Voimakuvio leijuvasta dronesta ja laskettu yhden potkurin nostovoima | lavan pituus: ennuste ja koe | valmis voimakuvio täydennettäväksi | laske momentti kallistuksessa |
| 3 | Dronen rakenne ja komponentit | Osakartta, johon on nimetty dronen osat ja niiden tehtävät | mistä virta ja ohjaus kulkevat | osalista valmiina | selitä signaalin reitti koko ketjuna |
| 4 | Dronen kokoaminen ja toimintakokeet | Koottu drone, joka käynnistyy ja läpäisee moottoritestin ilman potkureita | mitä testataan ja mikä tulos hyväksytään | valmis toimintakokeen lista | kirjoita testi, joka löytää väärin kytketyn moottorin ilman potkureita |
| 5 | Ohjainkortti, lohko-ohjelmointi ja radio-ohjaus | Ohjainohjelma, joka lähettää kallistuksen ja kaasun radiolla ryhmän omalla kanavalla | kaasun askel ja radioryhmä | lohkonäkymä ja aloitusohjelma | JavaScript-näkymä, oma ohjainohjelma |
| 6 | Dronen ohjausohjelman tutkiminen ja muokkaaminen | Lukukartta droneohjelman vaiheista ja turvatoiminnoista | mikä kohta muutetaan ja miten se todetaan | lukukartan runko | lue säätösilmukka ja selitä se |
| 7 | Ensimmäiset lentokokeet | Lentopöytäkirja kolmesta leijunnasta: kesto, ajautuminen ja havainnot | mistä ja millä ajautuminen mitataan | valmis lentopöytäkirja | keskihajonta ja virhelähde |
| 8 | Lentovakauden tutkiminen ja ohjelman kehittäminen | Vertailukokeen tulokset: ajautumisen keskiarvo ja vaihteluväli alkuperäisillä arvoilla | mikä yksi asia muuttuu | vertailu ilman ohjelmamuutosta | perusteltu ohjelmamuutos opettajan rajoissa |
| 9 | FPV-lentämisen perusteet | Yksi hallittu FPV-lento ja kokemus jokaisesta kolmesta roolista | reitti ja tähystäjän ohjeet | lentäminen ilman laseja | suunnittele reitti porteilla |
| 10 | Tarkkuuslentokoe ja lentoradan mittaaminen | Mittaustaulukko viidestä laskeutumisesta ja niiden keskiarvo | muutettava muuttuja ja toistot | valmis mittaustaulukko | videoanalyysi |
| 11 | Lentovideon ja mittausdatan analysointi Pythonilla | Kuvaaja omasta mittausdatasta sekä keskiarvo ja keskihajonta | mikä kuvaaja vastaa kysymykseen | valmis analyysiohjelma | muokkaa ohjelmaa, lisää keskihajonta |
| 12 | Dronen säätötekniikka ja lentokokeiden vertailu | Lohkokaavio dronen säätöpiiristä ja yhteenveto vakauskokeen tuloksista | mistä ryhmien erot johtuvat | valmis lohkokaavio täydennettäväksi | toinen säätökoe |
| 13 | Oman projektin ideointi ja suunnittelu | Opettajan hyväksymä projektisuunnitelma, jossa on mitattava onnistumiskriteeri | tutkimuskysymys ja onnistumiskriteeri | tarkkuuslaskeutumisen projektikortti | lentovakauden tai konenäön projekti |
| 14 | Projektin rakentaminen ja ohjelmointi | Projektin ensimmäinen versio ja kirjaus ensimmäisestä kokeesta | mikä osa tehdään ensin | yksi toiminto | automatisoi mittaus tai kirjaus |
| 15 | Projektin testaaminen ja parantaminen | Mittaustulokset ennen ja jälkeen yhden muutoksen. Myös epäonnistunut muutos hyväksytään, kun se on mitattu ja perusteltu | mikä muutos mittauksen perusteella | sama mittaus ennen ja jälkeen | toinen kehityskierros |
| 16 | Drone Challenge, esittely ja itsearviointi | Esitelty projekti, valmis projektipäiväkirja ja itsearviointi | mitä näytät ja mitä väität | lyhyt esittely yhdestä tuloksesta | väite, virhearvio ja jatkokysymys |

Roolit (lentäjä, tähystäjä, turvavastaava) kiertävät kaikilla. Jos joutuu odottamaan lentovuoroa, tekee kirjauksen, datan käsittelyn tai projektisuunnitelman.

## Arvioinnin luonnos

Suoritusmerkintä ja nelitasoinen palaute (alkava, kehittyvä, hyvä, erinomainen). Lentotaito ei yksin ratkaise.

| Kriteeri | Taso hyvä | Näyttö |
|---|---|---|
| Toiminta rooleissa | Toimit kaikissa kolmessa roolissa ohjeen mukaan. | lentopöytäkirja, opettajan havainto |
| Tekninen ymmärrys | Selität, mitä osa tai ohjelman kohta tekee. | tuntien 3–6 tuotokset |
| Kokeellinen työ | Kirjoitat mittaussäännön ennen koetta ja toistat. | tunnit 7, 8 ja 10 |
| Analyysi | Johtopäätös erottaa eron ja vaihtelun. | tunnin 11 kuvaaja |
| Kehittäminen | Mittaat ennen ja jälkeen yhden muutoksen. | tunti 15 |
| Dokumentointi ja ryhmätyö | Merkinnät päivätty, oma osuus näkyy. | päiväkirja |

Itsearviointi samalla taulukolla tunneilla 8 ja 16. Vertaispalaute: pari lukee kuvaajan ilman selitystä tunneilla 11 ja 16.

## Avoimet kysymykset opettajalle

1. Missä tilassa lennetään, kuka luvan antaa ja montako dronea saa olla ilmassa kerrallaan?
2. Koskeeko EU:n droneasetus sisälentoa koulun tilassa? Avaamiltani Traficomin ja EASAn sivuilta en löytänyt vahvistusta (tarkistus 22.12.2026), joten asiaa ei väitetä ennen uutta tarkistusta.
3. Käytetäänkö FPV-laseja sisällä?
4. Tunnin 8 sallitut säätöarvot ja rajat: kokeiletko tehtävän ensin itse?
5. Milloin ohjainohjelma ja analyysiohjelma koeajetaan, jotta "testaamaton"-merkinnät voidaan poistaa?
6. Saako tunneilla kuvata, ja miten tallenteet säilytetään ja poistetaan?
7. Mitkä projektikortit hyväksytään?
8. Onko laajuus 2 op (sivulla yhä alustava)?
9. Avoin, ei käsitelty: akut.
10. Avoin, ei käsitelty: vakuutus.
11. Avoin, ei käsitelty: koulun turvallisuushyväksyntä.
