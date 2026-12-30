## FY2

| Osoite | Luku | Varmoja virheitä | Todennäköisiä ongelmia | Uudelleen laskettu | Väärä näkyvä lopputulos |
|---|---|---|---|---|---|
| /fy2-1 | Energialajit ja energian säilyminen | 4 | 12 | 3 esimerkkiä, Pomppiva pallo -tehtävä, 24 tehtävää, 2 testilaskua | ei |
| /fy2-2 | Energian muuntuminen ja yksikkö joule | 5 | 16 | esimerkit 1 ja 3, koe, 24 tehtävää, 4 testitehtävää | ei (välituloksissa kaksi epätarkkuutta: 2-11, 2-23) |
| /fy2-3 | Teho: P = ΔE/Δt | 2 | 11 | 3 esimerkkiä, kokeet, 25 tehtävää, testitehtävät 1, 2 ja 5 | ei |
| /fy2-5 | Polttoaineet ja lämpöarvo E = Hm | 2 | 15 | 3 esimerkkiä, 24 tehtävää, testitehtävät 1, 3, 5 ja 6 | ei (5-8: tulos 40 kWh oikein, tarkkuuden perustelu väärä) |
| /fy2-6 | Energiantuotantotavat ja niiden vertailu | 6 | 16 | 3 esimerkkiä, Tutki-tehtävät, 23 tehtävää, testitehtävä 5 | ei laskuvirhettä; 6-10: pyöristetty 8800 h on pidempi kuin vuosi (8760 h), laskettu arvo 8750 h |
| /fy2-7 | Energian siirtäminen: sähkö ja lämpö | 6 | 16 | 3 esimerkkiä, Tutki-tehtävä, 25 tehtävää, testitehtävä 4 | ei |
| /fy2-8 | Energiantuotanto, ympäristö ja ilmastonmuutos | 2 | 12 | esimerkit 1, 2, 4 ja 5, Tutki-tehtävä, 27 tehtävää, testitehtävät 1 ja 5 | ei |

### Kurssin vakavimmat havainnot

1. **/fy2-7, tehtävä 7-15, ratkaisu (varma virhe).** "Häviöteho pienenee k-kertaiseksi jännitteen kaksinkertaistuessa" (k = 4,0) ja "-kertaiseksi. Tulos on pienempi" (edellä 16 MW : 0,0625 MW = 256). Suure ei voi pienentyä 4- tai 256-kertaiseksi; teksti sanoo päinvastaista kuin tarkoittaa. Korjaus: "pienenee neljäsosaan" ja "pienenee 256. osaan".
2. **/fy2-6, tehtävä 6-10 (varma virhe).** "joten tulos on lähes koko vuosi" ja väite, että yksi yksikkö "tuottaisi täydellä teholla koko Suomen vesivoiman vuosienergian". Lasku 14 TWh : 1,6 GW = 8750 h on oikein, mutta näytetty vastaus 8800 h on pidempi kuin samassa kappaleessa mainittu vuosi 8760 h. Sivun omalla taulukkoarvolla 14,1 TWh aika on 8813 h, ja 1,6 GW · 8784 h = 14,05 TWh < 14,1 TWh, eli johtopäätös ei päde ilmoitetulla tarkkuudella. Korjaus: vaihda lähtöarvo (esimerkiksi 13 TWh) tai kirjoita "8750 h ≈ 8,8 · 10³ h eli käytännössä koko vuosi; aivan ei riitä".
3. **/fy2-6, tehtävät 6-19 ja 6-22 b (varma virhe).** "Kaksi merkitsevää numeroa kuten tuulivoiman nimellistehossa 9,0 GW". Molemmat ovat erotuksia (11 − 3,5 − 0,36 = 7,14 GW ja 10,6 − 3,5 − 0,4 = 6,7 GW), ja erotuksen tarkkuus määräytyy desimaaleista, kuten sivu itse toteaa Tutki-osassa: "sillä erotus on yhtä tarkka kuin luvut, joista se lasketaan". Kulutus 11 GW on annettu ilman desimaalia, joten sivun säännöllä 6-19:n tulos olisi 7 GW; 6-22 b:ssä nimellistehoa 9,0 GW ei käytetä lainkaan. Korjaus: anna 6-19:ssä kulutus muodossa 11,0 GW ja perustele molemmissa "yhden desimaalin tarkkuudella kuten annetut tehot".
4. **/fy2-8, Teoria, Ydinajatus (todennäköinen ongelma).** "yhtä paljon energiaa kuin se saa Auringosta". Jos mukaan lasketaan kaikki Maan saama säteily (340 W/m²), tasapainolämpötila on noin 278 K eli +5 °C. Sivun −18 °C (255 K) saadaan vain imeytyneestä osasta, kun 30 % heijastuu: (0,70 · 340 : 5,67 · 10⁻⁸)^(1/4) ≈ 255 K. Korjaus: "kuin se imee Auringon säteilystä (noin 30 % heijastuu takaisin avaruuteen)".
5. **/fy2-7, Teoria ja tehtävät 7-15, 7-25 (todennäköinen ongelma).** "Jännitteen, virran ja häviön tarkka yhteys kuuluu myöhempiin sähkökursseihin", mutta Tutki-osan oikea vaihtoehto on "häviö pienenee paljon enemmän kuin jännite kasvaa", 7-15 edellyttää kerrointa 4 ja 7-25 tarvitsee vihjeen "kun virta kaksinkertaistuu, häviöteho kasvaa noin nelinkertaiseksi". Neliöllistä riippuvuutta käytetään, mutta sitä ei opeteta. Korjaus: yksi virke teoriaan ("häviöteho on verrannollinen virran neliöön: puolet virrasta, neljäsosa häviöstä") ja taulukko 20/110/400 kV sen havainnollistukseksi.
6. **/fy2-3, Taso 3 (todennäköinen ongelma).** Sivu linkittää ylioppilastehtävään "aurinkovoimalan suurin päivätuotanto tehokuvaajasta", mutta teoria näyttää vain suorakulmion ("Kuvassa suorakulmion pinta-ala on energia") eikä yksikään tehtävä pyydä energiaa muuttuvan tehon P(t)-kuvaajan alta. Tehtävät 3-20–3-22 ovat kaksivaiheisia E = Pt -laskuja. Korjaus: yksi Tason 3 tehtävä paloittain muuttuvasta tai kaarevasta P(t)-kuvaajasta (ruutujen laskeminen tai puolisuunnikkaat) ja teoriaan virke, että pinta-alasääntö pätee myös tehon muuttuessa.
7. **/fy2-5, tehtävät 5-20, 5-23 ja 5-24 (todennäköinen ongelma).** Kevyen polttoöljyn lämpöarvona on 40,6 MJ/kg (lähteeksi merkitty MAFY-taulukko). Tilastokeskus ja IPCC antavat kevyelle polttoöljylle noin 42,7–43 MJ/kg; 40,4–41 MJ/kg on raskaan polttoöljyn alue. Ratkaisut ovat sisäisesti johdonmukaisia arvolla 40,6. Korjaus: tarkista, ettei taulukon rivi ole vaihtunut, ja korjaa arvo kaikkiin kolmeen tehtävään.
8. **Käsitelistat eivät vastaa lukujen sisältöä (varma virhe luvuissa 6, 7 ja 8; todennäköinen ongelma luvussa 1).** /fy2-8 "Tämän luvun käsitteet (13)" sisältää käsitteet "Takaisinkytkentä" ja "Hiilinielu", jotka eivät esiinny muualla sivulla; /fy2-6:n listassa on "Maalämpö" (ei muualla sivulla), mutta perusvoima, nimellisteho ja keskiteho puuttuvat; /fy2-7:n listassa on "Energiajärjestelmä", jota ei määritellä eikä käytetä; /fy2-1:n listasta puuttuvat lämpöenergia ja eristetty systeemi. Korjaus: käy listat ja kortit läpi niin, että jokainen käsite opetetaan teoriassa ja luvun keskeiset käsitteet ovat mukana.
9. **Suuruusluokkatehtävät 1-11 ja 2-12 (todennäköinen ongelma).** "Kerroin 6,5 on yli 3" (1-11) ja "Kerroin 8 on yli 3" (2-12). Oikea vaihtoehto perustellaan säännöllä, jota näillä sivuilla ei opeteta (se on luvussa /fy1-1) (kerroin yli √10 ≈ 3,16 pyöristyy ylöspäin). Opiskelija, joka laskee 6,5 · 10⁷ J ja valitsee 10⁷ J, päättelee puolustettavasti. Korjaus: kerro sääntö tehtävässä tai tee vaihtoehdoista ei-vierekkäisiä (10⁴, 10⁶, 10⁸, 10¹⁰).
10. **Merkitsevien numeroiden käytäntö vaihtelee (varma virhe luvuissa 1 ja 5, todennäköinen ongelma luvuissa 2, 6 ja 7).** Tehtävässä 1-5 lukua 600 J pidetään kolmen ja tehtävässä 1-13 lukua 2400 J kahden merkitsevän numeron lukuna; 5-8:ssa "Kaksi merkitsevää numeroa kuten energiassa 144 MJ", vaikka luvussa on kolme; Olkiluoto 3:n teho on /fy2-6:ssa kerran kolmen (1600 MW) ja kerran kahden (1,6 GW) numeron tarkkuudella; 7-2 ja 7-18 perustelevat kaksi merkitsevää numeroa syyllä, joka puoltaa yhtä. Lisäksi erotuksia perustellaan merkitsevillä numeroilla, vaikka sivut muualla käyttävät desimaalisääntöä. Korjaus: anna nollaan päättyvät lähtöarvot yksiselitteisessä muodossa (0,60 kJ; 1,60 GW; 9,0 %) ja perustele erotukset desimaalien tarkkuudella.

### /fy2-1 Energialajit ja energian säilyminen

**Varmat virheet**

- Tehtävät 1-5 ja 1-13: "Kolme merkitsevää numeroa kuten potentiaalienergiassa" (600 J) ja "Kaksi merkitsevää numeroa kuten liike-energiassa" (2400 J). Samanlaista nolliin päättyvää kokonaislukua kohdellaan kahdella tavalla. Tehtävässä 1-5 merkitsevät numerot ovat lisäksi väärä sääntö erotukselle 600 J − 90 J = 510 J; muualla sivu käyttää oikein desimaalisääntöä. Korjaus: perustele 1-5 "kymmenen joulen tarkkuudella" ja anna lähtöarvot muodossa 0,60 kJ ja 2,4 kJ.
- Esimerkki 1, otsikko: "Skeittari half-pipessa". Muualla sivulla taivutus on "half-pipessä". Korjaus: "Skeittari half-pipessä".
- Teoria, potentiaalienergian kuva: kuvan vaihtoehtoinen teksti sanoo "kallion reunalla", kuvassa pallo on pienen hyllyn päällä ja taulukossa lukee "Hyllyn" reunalla oleva pallo. Korjaus: muuta vaihtoehtoinen teksti muotoon "hyllyn reunalla".
- Luvun avaus: "Ensimmäinen pomppu nousee melkein yhtä korkealle". Avauskuvassa ensimmäinen pomppu nousee noin kahteen kolmasosaan pudotuskorkeudesta, ja sivun omat luvut (0,60 J → 0,48 J; tehtävässä 1-21 viidesosa häviää) antavat 80 %. Korjaus: "nousee selvästi matalammalle kuin mistä pallo pudotettiin".

**Todennäköiset ongelmat**

- Tehtävä 1-11: "on yli 3". Tulos on 4 · 1,0 kg · 16,2 MJ/kg = 64,8 MJ = 6,5 · 10⁷ J, ja oikeaksi merkitään 10⁸ J pyöristyssäännöllä, jota tällä sivulla ei opeteta (se on luvussa /fy1-1); 10⁷ J on yhtä puolustettava. Tehtävänannon "Arvioi ensin päässä" jää ilman jatkoa. Korjaus: kerro sääntö tehtävässä tai käytä ei-vierekkäisiä vaihtoehtoja.
- Tehtävä 1-23 c: "on vähintään korvattava" yhdessä ehdon "alle kolmannekseen" kanssa. 470 PJ − 400 PJ = 70 PJ on raja, jota ei saavuteta, joten vähimmäisarvoa ei ole. Mallivastauksen alku "Energian säilymislaki ei selitä, miksi kokonaiskulutus pysyy samana" osoittaa, että säilymislakia koskeva osa on väkinäinen. Korjaus: "enintään kolmannekseen" (vastaus tasan 70 PJ) ja poista tai muotoile uudelleen "energian säilymislain avulla".
- Teoria: "Kitka ei siis luo energiaa". Edeltävä kappale osoittaa mekaanisen energian pienenevän; luonteva virhekäsitys on, että kitka hävittää energiaa. Korjaus: "Kitka ei siis hävitä energiaa: se muuttaa mekaanista energiaa lämpöenergiaksi".
- Tehtävä 1-6, mallivastaus: "(ei potentiaalienergiaa)". Pöydällä olevalla puhelimella on potentiaalienergiaa lattian suhteen (sivun oma esimerkki on hyllyllä oleva esine). Korjaus: "akun energia ei riipu puhelimen korkeudesta".
- Etuliitteet M, G ja P: vain kilo esitellään; MJ esiintyy tehtävissä 1-10, 1-11 ja 1-24 ja GJ tehtävässä 1-16 ilman määritelmää, ja 1-10:n tarkistuksessa on selittämättä 1 kWh = 3,6 MJ. Korjaus: yksi rivi pohjatietoihin tai tehtävään.
- Tehtävät 1-3 ja 1-19: sama kuva ja samat luvut. 1-3:n ratkaisu toteaa "sen kohdalla on muuttunut lämpöenergiaksi vasta" 100 J, mikä on 1-19:n ensimmäinen vaihe (100 J : 700 J = 14,3 %). Korjaus: eri pylväsarvot tehtävään 1-19 tai B-huomautus pois 1-3:sta.
- Taso 3 (1-20–1-24): pelkkää annettujen energioiden yhteen- ja vähennyslaskua ja prosentteja; kaavoja E_p = mgh ja E_k = ½mv² ei käytetä, eikä sanaa hyötysuhde mainita, vaikka 1-18 ja 1-24 ovat hyötysuhdetehtäviä. Korjaus: nimeä hyötysuhde tehtävässä 1-24 ennakkona tai kerro, että ylempi taso tulee myöhemmissä luvuissa.
- "Tämän luvun käsitteet (13)": listasta puuttuvat lämpöenergia ja eristetty systeemi, vaikka "eristetty" esiintyy seitsemässä kohdassa. Korjaus: lisää molemmat.
- Esimerkki 1: "Kysytään sitä mekaanista energiaa" E_lämpö. Mekaaninen energia merkitään lämpöenergian tunnuksella. Korjaus: "Kysytään lämpöenergiaa E_lämpö, joksi kitka muuttaa mekaanista energiaa".
- Tehtävä 1-4 b: "suurin osa siitä muuttuu kuitenkin paneelissa". Sana "siitä" viittaa kieliopillisesti juuri mainittuun sähköenergiaan, vaikka tarkoitetaan säteilyä. Korjaus: "suurin osa säteilyenergiasta".
- Tehtävä 1-17: "kitka ja sähkö muuttavat". Sähkö ei ole tekijä, joka muuttaa energiaa lämmöksi. Korjaus: "kitka ja johtimien resistanssi".
- Teoria: "renkaat, ramppi". Rullalaudassa on pyörät. Korjaus: "pyörät, ramppi".

**Makuasiat**

- Testitehtävä 4: "osa siitä lähtee lampusta lämpösäteilynä" luetaan lämpöenergiaksi, vaikka sivun taulukon mukaan se on säteilyenergiaa.
- Ääni rajataan pois ("ääntä ei oteta huomioon") kertomatta, että se kuljettaa energiaa, ja 1-6:ssa se on energialaji; tehtävän 1-21 "riittävän korkeita" jää perustelematta.
- Termit vaihtelevat (muuttua/muuntua, valo/säteilyenergia); 1-10:n vihjeessä on selittämätön lyhenne "LHV".

Ei arvioitu: simulaatiota ei ajettu; sen mallivastauksen luvut tarkistettiin vain keskinäisen johdonmukaisuuden osalta.

### /fy2-2 Energian muuntuminen ja yksikkö joule

**Varmat virheet**

- Tehtävä 2-11, Järkevyys: "vaatii noin 90 kJ". Veden (0,25 kg) lämmittäminen "huoneenlämmöstä kiehumispisteeseen" vaatii 0,25 · 4,19 · 80 = 84 kJ; 90 kJ edellyttäisi noin 15 °C:n alkulämpötilaa. Korjaus: "noin 80 kJ" tai "kylmästä hanavedestä".
- Tehtävä 2-23, Sijoitus: "18 · 3,6 GJ = 65 GJ". Tulo on 64,8 GJ; pyöristetty arvo on kirjoitettu yhtäsuuruusmerkillä ja viety suhteeseen (lopputulos 49 000 ei muutu). Sama yhtäsuuruusmerkki pyöristetyn arvon edessä on tehtävissä 2-2, 2-16, 2-17, 2-20, 2-21 ja 2-22. Korjaus: "= 64,8 GJ" tai "≈ 65 GJ".
- Tehtävä 2-12, Järkevyys: "ja luvun Energian muuntuminen ja yksikkö joule mukaan päivän ruoka on noin". Luku viittaa itseensä otsikolla kuin toiseen lukuun. Korjaus: "tämän luvun mukaan".
- Tehtävä 2-24, Järkevyys: "Viiden prosentin toleranssi kattaa vajeen". Tarkistimen asetusta koskeva tekijän huomautus on jäänyt opiskelijan tekstiin. Korjaus: poista virke.
- Tehtävien 2-5 ja 2-11 asteikkokuva: salaman viiteviiva kulkee puhelimen leveydellä tekstin "teeveden kiehautus" läpi. Korjaus: siirrä tekstiä vasemmalle tai porrasta korkeudet.

**Todennäköiset ongelmat**

- Koe "Energiaketju voimalasta vedenkeittimeen": "Kaksi merkitsevää numeroa kuten tiedoissa 34 MJ". Erotus 100 − 34 = 66 MJ perustellaan merkitsevillä numeroilla vastoin sivun omaa desimaalisääntöä. Korjaus: "megajoulen tarkkuudella".
- Testitehtävä 4: "kaksi merkitsevää numeroa kuten tiedoissa 1,0 GJ ja 10 MJ" vastaukselle 100. Muodossa 100 kaksi merkitsevää numeroa ei näy. Korjaus: poista huomautus tai kirjoita 1,0 · 10².
- Tehtävä 2-12: "Kerroin 8 on yli 3". Pyöristyssääntöä ei kerrota sivulla; 8,4 · 10⁶ J:n lukeminen miljooniksi puolustaa vaihtoehtoa 10⁶ J. Tehtävänanto "Arvioi ensin päässä, minkä suuruusluokan energia vuorokaudessa on jouleina." jää ilman jatkoa. Korjaus: lisää sääntö yhdellä sivulauseella.
- Tehtävä 2-19: "josta s = E : k". Sovitettu suora ei kulje origon kautta (pienimmän neliösumman sovitus: k = 250,5 kJ/km, vakiotermi 7,7 kJ), mutta laskussa käytetään origosuoraa; vastaus 6,0 km pätee kummallakin. Korjaus: yksi virke siitä, että vakiotermi on merkityksetön.
- Tehtävä 2-9: "Pellettikattilan lämpöenergia on 1 MJ". Kattilalla ei "ole" 1 MJ:n lämpöenergiaa. Korjaus: "Pellettikattila tuottaa lämpöenergiaa 1 MJ."
- Tehtävä 2-21: Muunnokset-kohta muuntaa arvon 230 TJ ennen kuin se on laskettu Sijoituksessa (370 − 140). Korjaus: vaihda järjestys.
- Kilowattitunti puuttuu teoriasta ja tavoitteista; MWh, toe ja PJ tulevat vasta Tasolla 3 ("1 toe = 42 GJ") ja kcal vain tehtävissä 2-10 ja 2-12. Korjaus: kerro tässä, että kWh tulee Teho-luvussa.
- Taso 3 (2-20–2-24) on monivaiheista yksikkökirjanpitoa: ei hyötysuhdetta, lähteen arviointia eikä avointa mallinnusvalintaa. Korjaus: varmista, että myöhemmät luvut kantavat tämän tason, tai lisää yksi arvioiva tehtävä.
- Ratkaisupohja on liian raskas yksivaiheisiin muunnoksiin: 2-1:ssä on kahdeksan otsikoitua kohtaa muunnokselle 54 kJ → J, mukana täytevirke "Muunnos on itse tehtävä". Korjaus: lyhyt ratkaisumuoto Tason 1 muunnoksiin.
- Kaksiosaiset tehtävät tarkistavat vain yhden luvun (2-17; selitysosat 2-18, 2-23, 2-24). Korjaus: toinen vastauskenttä tai itsearviointi toiselle osalle.
- Termit: "Oppilas laskee aamupalan" mutta "Opiskelija muuntaa energian"; "Tuulipuisto tuottaa" mutta "Tuulivoimapuisto tuottaa"; "tikkailla" mutta "tikapuiden alla". Korjaus: opiskelija, tuulivoimapuisto ja yksi sana tikkaille.
- Koe: "Vaiheiden lämmöt ovat" rikkoo sivun oman lämpö/lämpöenergia-erottelun. Korjaus: "Vaiheissa lämpöenergiaksi muuttuneet energiat ovat".
- Tehtävä 2-18: "Oikea summa on suurempi kuin kumpikaan kahdesta suurimmasta osasta" on kömpelö tarkistus. Korjaus: "suurempi kuin suurin yksittäinen ateria".
- Käsitekortti Lämpöenergia: "johon osa energiasta muuttuu jokaisessa muuntumisen vaiheessa" on määritelmään liitetty havainto. Korjaus: jätä vain määritelmä.
- Energiaketjun kuva: oranssi nuoli lähtee myös viimeisestä vaiheesta "Ympäristö / lämpö" kohti tekstiä "lämpöä ympäristöön", ja "kasvi" on ilman omaa vaihetta, vaikka vaihtoehtoinen teksti luettelee sen vaiheena. Korjaus: poista kolmas nuoli ja nimeä vilja "Kasvi / kemiallinen".
- Tehtävien 2-5 ja 2-11 asteikkokuva: pienet jakoviivat ovat puhelimella hyvin haaleat, vaikka tehtävät perustuvat niiden laskemiseen; kuvatekstissä "jokainen väli", tehtävässä "pieni väli". Korjaus: tummemmat viivat ja sama sana.

**Makuasiat**

- Koe: 34 MJ päätyy vedenkeittimen veteen (noin 100 litraa kiehuvaksi); skaalaa ketju 1 MJ:ään.
- "ja energia on additiivinen" on turhaa ammattikieltä; "jokainen pieni väli on kymmenkertainen" on epätarkka ilmaus.
- Testitehtävä: "Tankki tyhjenee, koska energia on muuttunut muotoon" kääntää syyn ja seurauksen.

### /fy2-3 Teho: P = ΔE/Δt

**Varmat virheet**

- Tehtävä 3-8: tehtävä pyytää "Laske moottorin keskiteho kilowatteina", mutta ratkaisu sanoo "Moottori muuntaa energiaa tasaisesti, joten teho on energia jaettuna ajalla". Tehtävä ei kerro muunnoksen olevan tasaista, eikä keskiteho sitä vaadi. Korjaus: "Keskiteho on muuntunut energia jaettuna ajalla; energian ei tarvitse muuntua tasaisesti."
- Teorian tuulivoimalakuva: vaihtoehtoinen teksti "Neljä tuulivoimalaa meressä", kuvassa voimaloita on ainakin viisi. Korjaus: "Useita tuulivoimaloita meressä".

**Todennäköiset ongelmat**

- Tehtävä 3-13: "Yksiköiden pitää olla jouleja ja sekunteja, jotta tulos on wateissa". Liian vahva: 0,40 kWh : (1/3) h = 1,2 kW on lyhyempi reitti, ja ratkaisun oma Järkevyys käyttää sitä. Korjaus: "Yksi tapa on muuntaa jouleiksi ja sekunneiksi" ja kWh/h-reitti rinnalle.
- Tehtävä 3-16: "puolentoista tunnin aikana kuluu hieman enemmän" (3,0 kWh). 3,0 kWh on 50 % enemmän kuin 2,0 kWh. Korjaus: "puolitoistakertaisesti, 3,0 kWh".
- Tehtävä 3-23: kysytään "kuinka suuri säätövoiman teho vähintään tarvitaan", vaikka johdannon mukaan vaje katetaan "sähkön tuonnilla ja säätövoimalla"; säätövoiman vähimmäisteho ei silloin määräydy. Vastaus väistää: "joten säätövoimaa ja tuontia tarvitaan vähintään" 800 MW. Korjaus: kysy tuonnin ja säätövoiman yhteistehoa.
- Testitehtävä 2: "Yhtä paljon, koska molempien teho kertaa aika on 1500." Laitteelle A tulo on 500 · 4 = 2000, joten harhautin kaatuu heti. Korjaus: "Yhtä paljon, koska suurempi teho ja lyhyempi aika kumoavat toisensa."
- Taso 3 ei yllä sivun linkittämään ylioppilastehtävään "aurinkovoimalan suurin päivätuotanto tehokuvaajasta": muuttuvan tehon kuvaajan pinta-alaa ei opeteta eikä harjoitella (ks. kurssin vakavimmat havainnot, kohta 6).
- Tehtävät 3-4 ja 3-10 käyttävät samaa kuvaa, ja 3-4:n ratkaisu kertoo jo B:n tehon ja suhteen ("kolmasosa A:n tehosta"), mikä on koko tehtävä 3-10. Korjaus: eri kuvaaja tehtävään 3-10 tai B-virke pois 3-4:stä.
- Tasojako: 3-9 (hevosvoima, taulukkohaku, MJ) on Tasolla 1, mutta 3-12 ("Ilmoita energia jouleina.", yksi muunnos) ja yhden rivin monivalinta 3-18 Tasolla 2. Korjaus: vaihda paikat.
- Tehtävät 3-9 ja 3-19 antavat kaavan tehtävänannossa (3-9: "Teho on P = ΔE/Δt. Hae hevosvoiman …"), mikä poistaa ainoan mallinnusvaiheen juuri tätä kaavaa käsittelevässä luvussa. Korjaus: poista virke.
- Yksiköiden sijamuoto: "Voimalaitosten teho mitataan megawateissa" ja "jotta tulos on wateissa". Korjaus: megawatteina, watteina (kuten sivulla muualla).
- Erisnimi ja lähdeviite tehtävässä 3-25: "Vaasan sähkö käsittelee negatiivisen tuntihinnan nollana" (yhtiö on Vaasan Sähkö) ja "Yle kertoi artikkelissa Yle:" toistaa lähteen nimen. Korjaus: "Vaasan Sähkö"; "Ylen artikkelissa …".
- Konemaisia ilmauksia: "Vertaa ennustettasi lukuihin" E = Pt (kaava ei ole lukuja); "Yksi kilowattitunti kattaa" 80 W:n television noin 12 tunniksi; "sähköä tuottava joutuu maksamaan siitä, että sähkö otetaan verkosta". Korjaus: "Vertaa ennustettasi kaavan E = Pt antamaan tulokseen"; "Yhdellä kilowattitunnilla 80 W:n televisio toimii noin 12 h"; "että joku ottaa sähkön vastaan".

**Makuasiat**

- Pyöristys: 3-17:ssä "kaksi merkitsevää numeroa" mutta Sijoituksessa 1,80 kW ja kentässä 1800 W; 3-24:ssä pyöristetty 350 kWh antaisi (350 − 130) · 0,20 = 44 €, ei 43 €, joten kerro säästön tulevan pyöristämättömästä arvosta 346 kWh.
- Ennusteessa vain yhdellä vaihtoehdolla on perustelu ("koska energian pitää kertyä samassa ajassa."), mikä paljastaa sen harhauttimeksi.
- Lämpö ja lämpöenergia vaihtelevat samassa merkityksessä ("muuntaa sähköenergiaa lämmöksi hyvin nopeasti"); yksikköä "a" (€/a) ei esitellä.

Ei arvioitu: simulaatio ei käynnistynyt tarkastelussa (sivulla teksti "jota tämä selain ei voinut käynnistää"), joten kahden kokeen taulukot jäivät tyhjiksi; Tilastokeskuksen hintaa, Ylen artikkelin sisältöä, ylioppilastehtävien numeroita ja MAFY-taulukon arvoa ei voitu tarkistaa.

### /fy2-5 Polttoaineet ja lämpöarvo E = Hm

**Varmat virheet**

- Tehtävä 5-8, Vastaus: "Kaksi merkitsevää numeroa kuten energiassa 144 MJ". Luvussa 144 MJ on kolme merkitsevää numeroa, ja tarkalla kertoimella 3,6 johdonmukainen vastaus on 40,0 kWh (144 : 3,6 = 40,0). Lisäksi Annettu-kohta kirjoittaa "maakaasun massa m = 3,0 kg", vaikka tehtävässä lukee "Kolmesta kilogrammasta maakaasua" eikä massaa käytetä. Korjaus: vastaus 40,0 kWh (tai energia muotoon "noin 140 MJ") ja keksitty 3,0 kg pois.
- Käsitekortti Palamisenergia: "Polttoaineesta vapautuva määrä voidaan laskea massan ja lämpöarvon avulla." Substantiivi puuttuu, eikä virke määrittele kortin käsitettä. Korjaus: "Palamisenergia on polttoaineen palaessa vapautuva energia, E = Hm."

**Todennäköiset ongelmat**

- Teoria, Ydinajatus: "varastoituna aineen atomien ja molekyylien väliseen rakenteeseen". Kemiallinen energia liittyy atomien välisiin sidoksiin; "molekyylien väliseen" viittaa olomuodonmuutoksiin. Korjaus: "atomien välisiin sidoksiin".
- Teoria ja ratkaisut: "Tästä saadaan laki, jolla vapautuva energia lasketaan." E = Hm on lämpöarvon määritelmä, ei luonnonlaki; tehtävässä 5-2 sivu itse sanoo "käytetään lämpöarvon määritelmää". Korjaus: käytä kaikkialla sanaa "määritelmä" tai "yhtälö".
- Tehtävät 5-20, 5-23 ja 5-24: kevyen polttoöljyn lämpöarvo 40,6 MJ/kg on raskaan polttoöljyn alueella; kevyelle tavallinen arvo on noin 42,7–43 MJ/kg. Korjaus: tarkista taulukon rivi.
- Tehtävä 5-15: "kaksi merkitsevää numeroa kuten tiedoissa 200 MJ". Luku 200 MJ on tarkkuudeltaan epäselvä, ja taulukon arvoissa on kolme numeroa. Teorian taulukossa ilmakuivan puun arvo on 15 MJ/kg, tässä 14,7 MJ/kg 20 %:n kosteudessa. Korjaus: kirjoita 2,0 · 10² MJ ja lisää yhden rivin huomautus arvojen erosta.
- Tehtävä 5-17: "luetaan sen kulmakerroin suoran päistä, jotka osuvat pisteisiin". Kulmakerroin otetaan ensimmäisestä ja viimeisestä mittauspisteestä, ei sovitetulta suoralta; tämä opettaa väärän menetelmän (tässä tulos sattuu olemaan sama kuin pienimmän neliösumman −0,0650 kg/min). Korjaus: lue kaksi pistettä piirretyltä suoralta ja sano, että ne ovat suoran pisteitä.
- Avauskysymys: "vaikka molemmat ovat vain palavaa ainetta?" Miksi-kysymykseen ei vastata; teoria vain toistaa sen. Korjaus: yksi kappale (puu on jo osin hapettunutta ja sisältää vettä) tai kysymys muotoon "kuinka paljon".
- Taso 3 (5-20–5-24): pitkiä mutta puhtaasti aritmeettisia E = Hm- ja η-ketjuja; ei arvioitavaa kirjallista perustelua, energiaa tilavuutta kohti, CO₂-päästöä energiayksikköä kohti eikä lähteen arviointia. 5-23:n neljästä kohdasta tarkistetaan vain b. Korjaus: lisää yksi perustelutehtävä ja tarkistus muille kohdille.
- Kolme nimeä samalle asialle: kaavalaatikossa "Palamisessa vapautuva lämpö", tunnuksen selityksessä "vapautuva energia", käsitelistassa "Palamisenergia". Korjaus: valitse yksi.
- Teoria: "Kaksi polttopuukiloa on yhtä suuria". Korjaus: "Kaksi yhtä painavaa polttopuuerää".
- Tehtävä 5-17: "palavan massan nopeus" on keksitty termi. Korjaus: "palamisnopeus" tai "massan kulutus minuutissa".
- Tehtävä 5-8 ja testitehtävä: "megajoulejen lukumäärä" ja "joten lukua tulee vähemmän kuin megajoulea". Korjaus: "lukuarvo on pienempi kuin megajouleina".
- Tehtävä 5-8: "Muunnos tehdään sijoittamalla yksikkö" 1 kWh = 3,6 MJ. Yhtälö ei ole yksikkö. Korjaus: "sijoittamalla yhteys 1 kWh = 3,6 MJ".
- Pylväskuva (tehtävät 5-2 ja 5-19): arvoakseli on vaakasuora, mutta otsikko "H (MJ/kg)" on pystyakselin yläpuolella, ja ratkaisut sanovat "Vaaka-akselin yksikkö on". Pylvään nimi on "polttopuu", tekstissä "polttopuu (ilmakuiva)". Korjaus: siirrä akseliotsikko vaaka-akselin päähän ja yhtenäistä nimi.
- Avauskuva: vaihtoehtoinen teksti sanoo "joiden lukemat ovat samat", mutta vaakojen näytöissä ei ole luettavaa lukua, joten kuvan ydin (sama massa) ei näy. Bensiinin poltto kulhossa keittiön tasolla on myös huono malli. Korjaus: lukemat näkyviin.
- Tutki-osan lähderivi katkeaa: "IPCC 2006 Guidelines, osa…". Korjaus: koko lähde näkyviin (kuten teoriassa).

**Makuasiat**

- Bensiinin tiheys on 0,75 ja 0,74 kg/l ja lämpöarvo 43 ja 43,4 MJ/kg eri kohdissa; esimerkissä "ostettiin huoltoasemalta 2,0 kg bensiiniä", vaikka bensiini myydään litroina.
- Tasolla 1 on kahdeksan lähes samanlaista yksivaiheista tehtävää, ja koko ratkaisupohja on raskas ("Ei tarvita" toistuu noin 15 kertaa).
- "oppikirjan omassa taulukossa" (kyse on verkkosivusta); "Kysytty suure E on jo yhtälön vasemmalla puolella" on konemainen.

Ei arvioitu: MAFY-taulukon arvoa 40,6 MJ/kg ei voitu tarkistaa lähteestä.

### /fy2-6 Energiantuotantotavat ja niiden vertailu

**Varmat virheet**

- Tehtävä 6-22 b: "kaksi merkitsevää numeroa kuten tuulivoiman nimellistehossa 9,0 GW". Kohta b on erotus 10,6 − 3,5 − 0,4 = 6,7 GW, jossa nimellistehoa ei käytetä, ja erotus pyöristetään desimaalien mukaan. Korjaus: "yhden desimaalin tarkkuudella kuten taulukon tehot".
- Tehtävä 6-19: "Kaksi merkitsevää numeroa kuten tuulivoiman nimellistehossa 9,0 GW". Sivun oman säännön mukaan ("sillä erotus on yhtä tarkka kuin luvut, joista se lasketaan") 11 − 3,5 − 0,36 antaa 7 GW, koska kulutus on annettu muodossa 11 GW. Arvo 7,14 GW on laskettu oikein; perustelu on väärä. Korjaus: kulutus 11,0 GW ja perustelu desimaaleilla.
- Tehtävä 6-10: "joten tulos on lähes koko vuosi". Näytetty vastaus 8800 h (laskettu 8750 h) ylittää vuoden 8760 h, ja sivun arvolla 14,1 TWh väite koko vesivoiman vuosienergian tuottamisesta ei päde (1,6 GW · 8784 h = 14,05 TWh). Korjaus: ks. kurssin vakavimmat havainnot, kohta 2.
- Termit: tehtävässä 6-19 "sääriippuvan ja tasaisen tuotannon teho", muualla "sääriippuvainen"; "Oppilas sanoo" mutta "Opiskelija laskee". Korjaus: sääriippuvaisen; opiskelija.
- Ennusteen ja testin voimalakuvakkeet: vaihtoehtoinen teksti sanoo "vihreällä maalla", piirros on mustaa viivaa valkoisella. Korjaus: poista väri vaihtoehtoisesta tekstistä.
- "Tämän luvun käsitteet (14)": listassa on "Maalämpö" ja geoterminen energia, joita ei käsitellä muualla sivulla, mutta perusvoima, nimellisteho, keskiteho ja sääriippuvainen puuttuvat listasta ja korteista. Korjaus: vaihda käsitteet luvun keskeisiin.

**Todennäköiset ongelmat**

- Tehtävä 6-16, Järkevyys: "3 · 2,30 GW ≈ 6,9 GW" on ristiriidassa sivun oman tiedon kanssa ("nimellisteho oli vuoden 2024 lopussa noin 8 GW"; 2,30 : 8 = 0,29). Lisäksi 6900 MW : 5 MW ≈ 1400 voimalaa ei ole "tuhansien voimaloiden suuruusluokkaa". Korjaus: vertaa 8 GW:iin ja sano "reilu tuhat voimalaa".
- Olkiluoto 3:n tarkkuus: Esimerkissä 3 "Kolme merkitsevää numeroa kuten tehossa 1600 MW", tehtävissä 6-3, 6-10 ja 6-12 "Kaksi merkitsevää numeroa kuten tehossa 1,6 GW". Korjaus: valitse 1,60 GW tai 1,6 GW.
- Teoria: "Putoavan veden ja tuulen liike-energia". Vesivoiman energialähde on padotun veden potentiaalienergia. Korjaus: "veden potentiaalienergia ja tuulen liike-energia".
- Tehtävä 6-17: "luetaan väärin kymmenesosaksi". Harhautin 200 syntyy osuudesta 0,033 (173 taloa) eli kymmenesosasta oikeaa osuutta; kirjoitettuna se luetaan arvoksi 0,1, joka antaisi 526. Korjaus: "kun 33 % muunnetaan väärin luvuksi 0,033".
- Tehtävä 6-18: "eri taulukoiden arvot poikkeavat hieman, ja vastaus hyväksytään noin" ±4 %. Turpeen lämpöarvot eroavat taulukoissa selvästi enemmän kuin 4 %. Korjaus: anna H tehtävässä tai laajenna hyväksymisväliä.
- Tehtävä 6-23: pelkkä diskonttaamaton rakennuskustannus (25 a ja 60 a) johtaa tulokseen "kustannuksen perusteella ydinvoima on edullisempi" (16,6 ja 10,6 €/MWh, laskettu oikein), mikä on todellisten tuotantokustannusvertailujen vastainen. Korjaus: virke rahoitus- ja käyttökustannuksista tai aineisto, jossa vertailu on aito.
- Toisto: 6-16 on Tutki-tehtävä 1 uudelleen (20,2 TWh, 8784 h, vastaus 2,30 GW; "Lue kuvasta tuulivoiman tuotanto." tarkoittaa pylvään luvun kopiointia), ja Tason 3 tehtävä 6-19 on Tutki-tehtävän 3 vähennyslasku yhdellä prosentilla. Korjaus: uudet luvut ja tehtävätyypit.
- Taso 3 on E = Pt -laskuja, suhteita ja vähennyslaskuja; sivun linkittämät ylioppilastehtävät vaativat sisältöä, jota ei opeteta (tehon riippuvuus pyyhkäisypinta-alasta, hyötysuhde, hajonnan syyt). Korjaus: yksi tehtävä tästä sisällöstä tai linkkien karsiminen.
- Nimeämättömät käsitteet: keskitehon ja nimellistehon suhdetta (käyttökerroin) ja 6-8:n 2750 tuntia (huipunkäyttöaika) lasketaan toistuvasti nimeämättä. Korjaus: nimeä ne kerran.
- Teorian pohdinta: "jos ydinvoima poistuisi eikä mikään säädettävä tuotanto korvaisi sitä" sekoittaa perusvoiman ja säädettävän tuotannon, eikä kysymyksellä ole mallivastausta. Korjaus: muotoile uudelleen ja lisää mallivastaus.
- Testi: "ja tasaista perusvoimaa." esittää perusvoiman välttämättömänä (fysiikan vaatimus on säädettävä teho tai varasto), ja testitehtävän 6 mallivastaus "Tuulivoima ei tuota hiilidioksidia käytössä, ja ydinvoima synnyttää radioaktiivista jätettä" on yksipuolinen, vaikka sivu antaa molemmille 12 g/kWh. Korjaus: tasapuolinen muotoilu.
- Voimalatermit: "Vaihtoehto: polttovoimala", "polttoainevoimala" ja taulukon "Polttoaineita käyttävä lämpövoima" samasta asiasta. Korjaus: lämpövoimala tai polttoaineita käyttävä voimalaitos.
- Konemaisia ilmauksia: "Esimerkkinä oleva …" kahdeksan kertaa (esim. "Esimerkkinä oleva pakkasilta"); vastauskatkelma "Tuulivoimalaa, kaksi merkitsevää numeroa". Korjaus: kirjoita kokonaisiksi virkkeiksi.
- Vaikeasti luettavia virkkeitä: 6-15 a "säästyisi elinkaaren päästöistä vuoden sähköntuotannolle kuuluvana osuutena"; yhteenveto "on yli kolmesataa tuulivoimalan nimellistehoa"; "montako kertaa kymmenen teho kasvaa". Korjaus: esimerkiksi "yli 300-kertainen tuulivoimalan nimellistehoon verrattuna".
- Energiavirtakaavio: oranssit lämpönuolet päättyvät seuraavan laitoksen laatikon yläreunaan, joten lämpö näyttää siirtyvän laitoksesta toiseen; vaihtoehtoisen tekstin mukaan "jokaisesta laitoksesta lähtee alaspäin oranssi nuoli". Korjaus: siirrä nuolet sivuun tai nimeä jokainen.
- Ydinvoimalan kuvake (vaihtoehtoinen teksti "jäähdytystorni"): Suomen ydinvoimaloissa ei ole jäähdytystorneja, eikä sivun Olkiluoto-kuvassa näy sellaista. Korjaus: kuvake ilman tornia.

**Makuasiat**

- Tavoite "luokittelemaan voimaloita", vaikka teoria korostaa, että ominaisuudet ovat "eivät toisensa poissulkevia luokkia".
- Pylväskuva esiintyy kolmesti ja jättää pois muut lähteet (0,8 TWh), joten pylväiden summa on 79,1 eikä 79,9 TWh.
- Uusiutuvan määritelmä "Aurinko ja veden kiertokulku täydentävät sitä jatkuvasti" sulkee pois geotermisen ja vuorovesienergian.

Ei arvioitu: Tilastokeskuksen vuoden 2024 lukuja, kotitalouksien määrää (2,86 miljoonaa), MAFY-taulukon turpeen lämpöarvoa (6-18) ja ylioppilastehtävien numeroita ei voitu tarkistaa lähteistä.

### /fy2-7 Energian siirtäminen: sähkö ja lämpö

**Varmat virheet**

- Tehtävä 7-15, ratkaisu: "Häviöteho pienenee k-kertaiseksi jännitteen kaksinkertaistuessa" ja Järkevyydessä 256 "-kertaiseksi. Tulos on pienempi". Pieneneminen 4- tai 256-kertaiseksi on mahdoton ilmaus. Samassa ratkaisussa "puolet pienempi virta antaa neljäsosan häviöstä" on puhekieltä. Korjaus: "pienenee neljäsosaan", "pienenee 256. osaan", "puolet virrasta".
- Tehtävä 7-19: "useampaan numeroon luotettaminen ei ole perusteltua". Sana ei ole suomea. Korjaus: "luottaminen".
- Tehtävä 7-20: "kymmeniä gigajoulea". Taivutus on väärä, ja 4380 kWh = 1,58 · 10¹⁰ J on noin 16 GJ. Korjaus: "parikymmentä gigajoulea".
- Testitehtävä 2, vaihtoehto: "Kumpikaan putki ei häviä, koska vesi pysyy putkessa." Virke sanoo, ettei putki katoa. Korjaus: "Kummassakaan putkessa ei ole häviötä, koska vesi pysyy putkessa."
- Teoria, Siirtohäviö: "asiakkaille käytettiin noin" 32,7 TWh on kieliopin vastainen. Korjaus: "asiakkaat käyttivät noin 32,7 TWh".
- "Tämän luvun käsitteet (4)": listassa on "Energiajärjestelmä", jota ei määritellä eikä käytetä muualla sivulla. Korjaus: poista tai opeta käsite.

**Todennäköiset ongelmat**

- Tehtävät 7-2 ja 7-18: "kaksi merkitsevää numeroa, koska kuvan prosenttiluku on pyöristetty täysiin prosentteihin" (7-18: luvut 9 % ja 4 %). Perustelu puoltaa yhtä merkitsevää numeroa, ei kahta; sivun oman epätarkimman tiedon säännön mukaan tulokset olisivat 3 · 10¹ MWh ja 1 · 10¹ MWh. 7-18 pyöristää lisäksi arvon 12,5 MWh ylöspäin 13:een. Korjaus: anna prosentit muodossa 9,0 % ja 4,0 % tai sano, että niitä pidetään tehtävässä tarkkoina, ja hyväksy 12,5.
- Sama luku kahdessa roolissa: virhekäsityslaatikossa "ja perille tulee 245 MWh", Esimerkissä 1 "siirtää lämpölaitokselta kaupunginosaan 245 MWh lämpöenergiaa viikossa", jossa 245 MWh onkin lähtevä energia. Korjaus: Esimerkkiin 1 "Lämpölaitos syöttää verkkoon 245 MWh" ja laatikkoon eri luku.
- Häviön neliöllistä riippuvuutta käytetään (Tutki, 7-15, 7-25), mutta teoria sivuuttaa sen: "Jännitteen, virran ja häviön tarkka yhteys kuuluu myöhempiin sähkökursseihin". Korjaus: ks. kurssin vakavimmat havainnot, kohta 5.
- Teoria: "Jännite kertoo, kuinka paljon energiaa kukin varausmäärä kuljettaa mukanaan". "Kukin varausmäärä" on epämääräinen (tarkoitetaan varausyksikköä kohti), eikä malli vastaa tavalliseen vastaväitteeseen, että suurempi jännite lämmittäisi johdinta enemmän. Korjaus: virke, joka erottaa linjan jännitteen ja johtimessa tapahtuvan pienen jännitehäviön.
- Teoria ja verkkokaavio: "0,4 kV:iin, josta kodin pistorasiat saavat 230 V". Oikein, mutta selittämättömänä näyttää ristiriidalta. Korjaus: "(vaiheiden välillä 400 V, pistorasiassa 230 V)" tai 0,4 kV pois.
- Tehtävä 7-20, perusteluvaihtoehto: "ja tulo on suoraan jouleja." Tarkoitettu vääräksi (kW · s = kJ), mutta opiskelijalla, joka laski oikein 500 W · 3,15 · 10⁷ s = 1,6 · 10¹⁰ J, ei ole valittavaa vaihtoehtoa. Korjaus: kirjoita virhe näkyviin ("0,5 · 3,2 · 10⁷ = 1,6 · 10⁷ J").
- Tehtävä 7-19 a: 52 MW:n ero selitetään sanoilla "reaaliaikaisten mittausten pieniä eroja", mutta taulukossa on myös sähkövarastot 71 MW, ja tuotannon osat summautuvat arvoon 11 299 MW ilman varastoja ja 11 370 MW niiden kanssa; kumpikaan ei ole taulukon 11 341 MW. Korjaus: sano, että on epäselvää, lasketaanko varastot tuotantoon.
- Taso 3 (7-21–7-25) on prosenttilaskua ja painotettuja keskiarvoja; linkitetty ylioppilastehtävä "häviöttömän sähkönsiirron hyödyt suprajohteilla" vaatii päättelyä resistanssista, jota sanaa sivulla ei ole lainkaan. Korjaus: yksi avoin perustelutehtävä häviön riippuvuudesta johtimen resistanssista, pituudesta ja poikkipinta-alasta.
- 24 tehtävää 25:stä käyttää samaa kahta kaavaa; energian varastoinnista (teoriassa oma jaksonsa) ei ole yhtään tehtävää. Korjaus: 1–2 varastointitehtävää.
- Virhekäsityslaatikko: "Häviöprosentti kerrotaan aina lähtevästä energiasta." Verbi luetaan kertolaskuksi tai kertomiseksi; yhteenvedossa on oikea "lasketaan lähtevästä energiasta". Korjaus: "lasketaan".
- Käsitekortti: "osa energiasta muuntuu hyödyntämättömään muotoon". Tarkoitetaan muotoa, jota ei voi hyödyntää; leipätekstin verbi on "muuttuu". Korjaus: "muuttuu muotoon, jota ei voi hyödyntää".
- Teoria, pumppuvoimala: "alas valuva vesi pyörittää voimalaitoksen koneita". Korjaus: "alas virtaava vesi pyörittää turbiineja".
- Termit vaihtelevat: kuvassa menovesi/paluuvesi, tekstissä menoputki/paluuputki; häviöosuus, häviön osuus, häviöprosentti ja tunnus p (esitellään vain ratkaisuissa). Korjaus: yksi termi ja tunnus teoriaan.
- Jännitekuva: molemmissa nuolissa on sama merkintä "virta I", vaikka kuvan ydin on virtojen ero. Korjaus: I₁ (suuri) ja I₂ (pieni).
- Verkkokaavio: vaihtoehtoinen teksti mainitsee kodin ja 230 V, joita kuvassa ei ole; "sähköasema" on eri rivillä kuin muut nimet. Korjaus: yhtenäistä kuva ja teksti.
- Tehtävä 7-9: "vastaus hyväksytään noin" ±4 %:n tarkkuudella on tarkistimen asetus malliratkaisussa; missään muussa tehtävässä ei mainita hyväksymisväliä. Korjaus: poista.

**Makuasiat**

- Muunnokset-kohta muuntaa luvun ennen kuin se on laskettu (Tutki-tehtävä, 7-3, 7-7).
- 7-9:n tarkistus "hieman pienennettynä" on kömpelö, ja 7-24:n Järkevyys ei tarkista mitään.
- Kaksi jaksoa on otsikoitu "Siirtohäviö"; pumppuvoimalan kuvan vaihtoehtoinen teksti lupaa "putki, jossa vesi virtaa alas", mutta virtaussuuntaa ei ole piirretty.

### /fy2-8 Energiantuotanto, ympäristö ja ilmastonmuutos

**Varmat virheet**

- "Tämän luvun käsitteet (13)": listassa ovat "Takaisinkytkentä" ja "Hiilinielu", jotka eivät esiinny muualla sivulla (nielut vain tehtävässä 8-26); "Hukkalämpö" esiintyy vain 8-13:n ja "päästövähennys" vain 8-22:n ratkaisussa. Neljää kolmestatoista käsitteestä ei opeteta teoriassa. Korjaus: lyhyt kappale nieluista ja takaisinkytkennästä tai neljä korttia pois.
- Tehtävä 8-27 c: "tuotantoosuuksien avulla" (kahdessa kohdassa). Yhdyssanan osien rajalla sama vokaali vaatii yhdysmerkin. Korjaus: "tuotanto-osuuksien".

**Todennäköiset ongelmat**

- Teoria, Ydinajatus: "yhtä paljon energiaa kuin se saa Auringosta". −18 °C edellyttää imeytynyttä säteilyä (30 % heijastuu); kaikella saadulla säteilyllä tulos olisi noin +5 °C. Korjaus: ks. kurssin vakavimmat havainnot, kohta 4.
- Tehtävä 8-21, Periaate: "Kattila muuttaa vain osan siitä lämmöksi". Kaikki palamisenergia muuttuu lämmöksi; vain osa päätyy taloon. Korjaus: "Vain osa siitä saadaan talon lämmitykseen; loppu poistuu savukaasujen mukana."
- Tehtävä 8-26 d: "miksi ilmakehän hiilidioksidipitoisuus voi silti jatkaa kasvuaan" vaatii varasto–virta-päättelyä (pitoisuus kasvaa niin kauan kuin päästöt ylittävät nielut), jota teoria ei opeta. Korjaus: kappale teoriaan; tämä on aiheen yleisin virhekäsitys.
- "Koe: kasvihuonekaasujen määrä": "Testaa ennuste 1. Muuta kasvihuonekaasujen määrää", vaikka sivu itse sanoo "Simulaatio on havainnollistus, ei laskumalli". Ennustetta testataan neljää kiinteää lukua vastaan, joten koe ei voi olla eri mieltä teorian kanssa. Korjaus: otsikoi "Tutustu arvoihin" tai pyydä lukemaan ja selittämään 33 asteen ero.
- Kuormitus ja toisto: noin 15 tehtävää 27:stä sekä esimerkit 1 ja 4, Tutki-tehtävä ja testitehtävät 1 ja 5 ovat yksi tulo m = e · E, jokaisella koko kahdeksanosainen ratkaisupohja ja usein toinen lasku Järkevyydessä (8-1, 8-10). Korjaus: lyhyt ratkaisumuoto Tasolle 1 ja vähemmän samanlaisia tehtäviä.
- Teoria: "pylväät ovat kapeita mutta eivät nollia". Vaakapylväskuvassa pylväät ovat yhtä leveitä; ne ovat lyhyitä. Korjaus: "pylväät ovat lyhyitä mutta eivät nollan pituisia".
- Tehtävä 8-6, Periaate: "ei imaise kaikkea Auringon säteilyä". Sivun termi on imeä. Korjaus: "ei ime".
- Tehtävä 8-7: "Oulussa oli tiistaina aamulla pakkasta" −10 °C on kaksoiskielto. Korjaus: "pakkasta 10 astetta" tai "lämpötila oli −10 °C".
- Esimerkki 3: kysymykseen "Kumpi hankintapaikka on ilmaston kannalta parempi" vaihtoehto alkaa "Ei kummallakaan, koska". Sijamuoto ei sovi kysymykseen. Korjaus: "Ei kumpikaan, koska".
- Tehtävä 8-24, Vastaus: "Kertaa, kaksi merkitsevää numeroa kuten kulutuksissa". Yksikkösana on jäänyt virkkeen alkuun. Korjaus: "Suhde on 4,1; kaksi merkitsevää numeroa kuten kulutuksissa".
- Lämpötilakartta (GISTEMP), kuvateksti: "Punainen tarkoittaa vertailujaksoa lämpimämpää ja sininen kylmempää". Puhelimella väriasteikon luvut ja englanninkielinen otsikko ovat liian pieniä luettaviksi. Korjaus: asteikon vaihteluväli sanoina kuvatekstiin (noin −4…+4 °C).
- Tehtävä 8-9, Muunnokset: 5170 g = 5,17 kg esitetään ennen Sijoitusta, jossa 5170 g vasta lasketaan. Korjaus: siirrä muunnos Sijoituksen jälkeen.

**Makuasiat**

- Sivulla on kolme "nykyistä" CO₂-pitoisuutta (420, 424 ja 414 ppm), kukin oikein lähteistetty; yksi selittävä virke kuvaajan viereen.
- 8-21:n Järkevyys: "noin tuhat kiloa", vaikka 20 000 kWh : 13 kWh/kg ≈ 1500 kg ja vastaus on 1,7 · 10³ kg; 8-14:n "Kulmakertoimeen käytetään ääripisteitä" kannattaa nimetä pika-arvioksi.
- Esimerkki 5: 100 GWh vuodessa on 11 MW:n keskiteho, joten ydinvoimala vaihtoehtona on sata kertaa liian suuri; 8-19 ja 8-27 antavat päästökertoimet neljällä numerolla (57,47 g/kWh).

Ei arvioitu: tehtävien 8-19, 8-20 ja 8-27 taulukkoarvoja (OWID/Ember, Fingrid) ei voitu tarkistaa lähteestä, vain keskinäinen johdonmukaisuus.

### Tarkistuksessa kumoutuneet väitteet

Ei hylättyjä havaintoja: kaikki lukuarvoja koskevat väitteet pitivät uudelleen laskettaessa, ja kaikki lainaukset löytyivät sivuilta.
