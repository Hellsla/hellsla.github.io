# FY3: simulaatioiden lukijan raportti (työjono 111.1)

Kaksitoista simulaatiota (fy3-12:ssa, fy3-13:ssa, fy3-15:ssä ja fy3-16:ssa ei ole simulaatiota). Luettu haaran `claude/korjauslista-fy3` tila (48d1b445e). Haara `claude/korjauslista-selain` ei muuta näitä simulaatioita. Vain suomenkieliset tekstit luettiin, ellei toisin sanota.

**Tulos:** P0 4 · P1 9 · P2 14. Kaikkien kahdentoista laskentamallit (yhtälöt, yksiköt, etumerkit, energian säilyminen) ovat oikein. P0-viat ovat tilan käsittelyssä (fy3-2), näytössä (fy3-14) ja teksteissä (fy3-5, fy3-11). Koodia tai lukemia koskevat havainnot on toistettu kahdesti (lukijan ajo ja erillinen tarkistusajo tai -lasku), tekstit luettu lähteestä. P0-viat ovat taulukossa ensin.

## Havainnot

| Simulaatio | Havaittu ongelma (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|---|
| fy3-2 | `lessons/FY3/fy3-2/sim.js:34, 52–53`: säätimen muutos ei keskeytä eikä nollaa vetoa, joten "Tehty työ tähän mennessä" on väärä. Toisto: F = 20 N, s = 10 m, t = 4 s; kohdassa 4,79 m tehty työ on 95,8 J; F → 100 N → lukema heti 521 J (kohta 5,21 m). Oma lasku: 20 N · 4,79 m + 100 N · 0,42 m = 137 J. Toinen toisto: 60 N, 10 m vedetty loppuun (600 J), sitten s → 20 m ilman uutta vetoa → "1200 J, aikaa kulunut 1,0 s". Kokeen *Alkutila* jättää laatikon loppuun ja 600 J tehdyksi. | P0 | Kun F, s tai t muuttuu tai *Alkutila* painetaan: u = 0, running = false. | Lukema väittää tehdyksi työtä, jota ei ole tehty, ja Koe 1 neuvoo juuri muuttamaan matkaa. | Veto loppuun, s → 20 m: u = 0, Wdone = 0, running = false. | korjaus |
| fy3-14 | `lessons/FY3/fy3-14/sim.js:97, 158–159`: Koe 1:ssä pyydetyssä rajatilassa kuva sanoo jään loppuneen, lukema ei. Toisto: vettä 0,30 kg, 26,5 °C, jäätä 0,10 kg, 0 °C, *Sekoita*, animaatio loppuun → kuvassa "jää: ei jäljellä" ja "jäätä 0 g", lukemassa "jäätä jäljellä 0,3 g", taulukossa 0,268 g. Oma lasku: 100 g − 33 311 J/(334 J/g) = 0,27 g. | P0 | "ei jäljellä" vain, kun jää todella loppui (tapaus 1); alle 10 g yhdellä desimaalilla; jääpalalle pienin näkyvä koko. | Tehtävä pyytää etsimään lämpötilat, joiden välissä jää loppuu; kuva antaa väärän rajan. | 26,5 °C, animaation loppu: nimiöissä ei ole "ei jäljellä". | korjaus, kuvapari |
| fy3-11 | `content/fi/FY3/fy3-11/inquiry.json:254` (mallivastaus; sama väite myös kieliversioissa en ja fi-easy): "malli on kitkaton, joten todellisen koneen hyötysuhde on pienempi", heti kun mallin η on laskettu 15 %:ksi. Oma lasku ja ajo: η riippuu valituista arvoista, 3,5 % (200 J, 180 kPa) … 25,8 % (1000 J, 40 kPa: 320/1240). Saman luvun voimalaitos: 400/1000 = 40 %, automoottori 30 %. | P0 (teksti) | "Malli on kitkaton, joten samanlaisen todellisen kierroksen hyötysuhde olisi pienempi. Toisenlaisella kierroksella hyötysuhde voi olla suurempi: lauhdevoimalaitoksessa se on noin 40 %." | Teksti opettaa, että todellinen kone jää alle 15 %:n, mikä on ristiriidassa saman luvun lukujen kanssa. | ei (teksti) | teksti opettajalle, 3 kieltä |
| fy3-5 | `content/fi/FY3/fy3-5/inquiry.json:113` (mallilaatikko): "Pieni ero johtuu lähinnä siitä, että hiukkasia on vain 40" (330 K, ihannearvo 329 K). Syy on väärä. Oma erillinen malli samalla säännöllä, 20 000 hiukkasta: männän nopeus 4 / 2 / 1 px/s → W = 13,3 / 13,0 / 12,9 J, ihannearvo 12,8 J. Ero ei siis katoa hiukkasia lisäämällä vaan mäntää hidastamalla. | P0 (pieni, teksti) | "Pieni ero johtuu lähinnä siitä, että mallin hidaskin mäntä liikkuu noin viideskymmenesosan hiukkasten nopeudesta eikä äärettömän hitaasti. Lisäksi hiukkasia on vain 40: toisella satunnaisella alkutilalla työ vaihtelisi hitaalla työnnöllä noin 11–15 J." | 40 hiukkasta selittää vaihtelun, ei keskimääräistä eroa. | ei (teksti) | teksti opettajalle, 3 kieltä |
| fy3-1 | `lessons/FY3/fy3-1/sim.js:112–115`: painonuolesta näkyy oletustilassa (98,1 N) vain kärki. Oma lasku: nuoli 110 · 98,1/750 = 14,4 px, kärki 14 px, vartta 0,4 px. Sama kaikilla alle noin 95 N:n painoilla, myös Kuussa kaikilla massoilla. | P1 | Kärki `Math.min(14, 0.45 * aLen)`; nuolen koko pituus ei muutu. | Nuoli näyttää merkiltä kappaleen kyljessä, ei voimanuolelta. Kiinnitys ja suunta ovat oikein. | G = 98,1 N → vartta vähintään puolet nuolesta. | kuvapari opettajalle |
| fy3-1 | `content/fi/FY3/fy3-1/inquiry.json:134, 202`: mallivastaus "G/m oli jokaisella massalla sama, 9,81 m/s²", mutta taulukko pyöristää: 10, 20 ja 30 kg → 98,1, 196 ja 294 N → 9,81, 9,80 ja 9,80. | P2 | G:n mittaukseen `"decimals": 1` (196,2 ja 294,3). | Opiskelija laskee suhteen omista luvuistaan ja saa eri tuloksen kuin malli. | 30 kg:n rivillä 294,3. | korjaus |
| fy3-2 | `lessons/FY3/fy3-2/sim.js:52`: kun F = 0 N, *Vedä* liikuttaa levossa olevaa laatikkoa tasaisesti. Toisto: F = 0, s = 10 m, t = 1 s → puolivälissä 0,5 s:n jälkeen. | P2 | F:n alaraja 10 N, tai laatikko pysyy paikallaan, kun F = 0. | Kuva näyttää, että veto ilman voimaa siirtää laatikon. | F = 0, Vedä → u = 0. | valinta opettajalle |
| fy3-2 | `lessons/FY3/fy3-2/sim.js:76, 142–146`: alle 20 N:n voimalla nuoli on lyhyempi kuin kärkensä (5 N: nuoli 2,5 px, kärki 9,2 px), joten kärki menee laatikon sisään. | P2 | Kärki enintään puolet nuolesta (ratkeaa myös F:n alarajalla 20 N). | 5 N:n ja 15 N:n nuolet näyttävät samoilta. Kokeissa F = 60 N, joten vaikutus on pieni. | F = 5 N: kärjen kanta on laatikon ulkopuolella. | korjaus edellisen kanssa |
| fy3-3 | `content/fi/FY3/fy3-3/inquiry.json:59, 90`: "Kokeen tulokset tukevat tätä: teoria-arvo kasvaa 50:stä 100:aan". Teoria-arvo on kaava 100 · (T/300)/V eikä kokeen tulos. Ajossa törmäyksistä laskettu paine oli 45,0 → 102. | P2 (mallin tulos todisteena) | Rivi 90: "Kokeen tulokset tukevat tätä: törmäyksistä laskettu paine kasvaa noin 50:stä noin 100:aan, kuten teoria ennustaa, ja keskinopeus pysyy lukemassa 1,00." Rivi 59 samoin (noin 100 → noin 200). | Kaava ei voi todistaa itseään; simulaatiossa on sen rinnalla törmäyksistä laskettu paine. | ei (teksti) | teksti opettajalle, 3 kieltä |
| fy3-4 | `content/fi/FY3/fy3-4/inquiry.json:167, 185, 235, 258`: kaavasta lasketut lukemat ovat "mittauksia" ("Lue se mittauksistasi", "mittaukset kahdella syvyydellä", "mittaustesi perusteella", "mittauksiisi"). Mallilaatikko: "eivät mittauksia oikeasta järvestä". | P2 (simuloitu mitattuna) | "taulukostasi", "simulaation lukemat kahdella syvyydellä", "taulukkosi perusteella", "simulaation lukemiin". | Arviointikohta vaatii erottamaan mallin arvot mittauksista. Sama sana on jo korjattu fy3-2:ssa. | ei (teksti) | teksti opettajalle, 3 kieltä |
| fy3-4 | `content/fi/FY3/fy3-4/inquiry.json:160, 167`: taulukko pyöristää paineen kokonaisiksi kPa:ksi, ja vastaus vaatii 9,81 ± 2 %. Oma lasku: 2 m ja 3 m → 120,6 ja 130,4 kPa, taulukossa 121 ja 130 → 9 kPa/m, hylätään. Ehdotetut syvyydet 5–20 m toimivat. | P2 | `"decimals": 1` molempiin mittauksiin. | Oikein laskettu vastaus omasta taulukosta hylätään. | 10 m → 199,1. | korjaus |
| fy3-4 | `lessons/FY3/fy3-4/sim.js:80`: painenuolen pituus on 8 + 20p/360 px. Paine 101 → 356 kPa kasvaa 3,5-kertaiseksi, nuoli 13,6 → 27,8 px vain 2,0-kertaiseksi, eikä sitä kerrota. Nuolten kärjet koskettavat mittaria oikein. | P2 | Käyttöohjeeseen: "Punaiset nuolet pitenevät, kun paine kasvaa, mutta niiden pituus ei ole mittakaavassa." | Ennuste 1 kysyy juuri suhdetta. fy3-1:ssä on vastaava lause. | ei (teksti) | teksti opettajalle, 3 kieltä |
| fy3-5 | `lessons/FY3/fy3-5/sim.js:150`: koetaulukon ΔT pyöristetään kokonaisiksi mutta näytetään kolmella numerolla: 37,0 ja 53,0 K, malli 36,6 ja 53,1 K. | P1 | `dT: r(S.dT, 1)`. | Desimaali on väärä, ja opiskelija jakaa juuri näitä lukuja. | Taulukon ΔT poikkeaa mallista enintään 0,05 K. | korjaus |
| fy3-5 | `content/fi/FY3/fy3-5/inquiry.json:114`: kaavasta v_x' = 2u − v_x puuttuu positiivinen suunta. Jos v_x = 100 on positiivinen mäntää kohti ja mäntä tulee vastaan nopeudella 15, kaava antaa −70, vaikka vauhti kasvaa 130:een, kuten sama virke lupaa. | P2 | "…hiukkasen vauhti männän suunnassa kasvaa 2u:n verran: ennen v, jälkeen v + 2u." | Kaavaa luvuilla kokeileva saa väärän tuloksen. | ei (teksti) | teksti opettajalle, 3 kieltä |
| fy3-5 | `content/fi/FY3/fy3-5/inquiry.json:224` ja kriteeri 3, `activities[2].choices[1]`: "Minkä ennusteen 1 selityksistä mittauksesi kumoavat", "Perustelin mittauksella", "Kokeet tukevat tätä". Lukemat ovat mallin laskemia. | P2 (simuloitu mitattuna) | "Mitkä ennusteen 1 selityksistä ovat ristiriidassa mallin lukemien kanssa, ja millä lukemilla?", "Perustelin mallin lukemilla …", "Mallin lukemat tukevat tätä." | Mallilaatikko tekee eron, ohje ja kriteeri eivät. fy3-6 ja fy3-8 sanovat "Mallin arvot". | ei (teksti) | teksti opettajalle, 3 kieltä |
| fy3-7 | `content/fi/FY3/fy3-7/inquiry.json:141`: Käyttöohje on pelkkä kysymys. Se ei kerro, että liu'ut ovat lukossa lämmityksen ajan (oletusajo 1557,5 s/60 = 26 s) ja että *Alusta* vapauttaa ne. | P1 | "Valitse massa ja teho ja paina *Lämmitä*. Lämmityksen aikana liu'ut ovat lukossa; *Alusta* keskeyttää ja palauttaa jään −20 °C:seen. Kuvaajan harmaa käyrä on koko ajo, punainen kuljettu osa, ja vaakasuorien osien vieressä on niiden kesto. *Nopeus* muuttaa vain animaation tahtia." | Harmaa liuku näyttää muuten rikkinäiseltä. | ei (teksti) | teksti opettajalle, 3 kieltä |
| fy3-7 | `content/fi/FY3/fy3-7/inquiry.json:244, 128`: "Vertaa ennusteitasi mittauksiin", vaikka taulukko lasketaan samasta kaavasta (334 000 · 0,25/1000 = 83,5 s); ja "ratkaisevaa on, että selitys ennustaa vakio-osan pituuden oikein", vaikka pituus tulee koodiin annetusta s:n arvosta. | P2 (mallin tulos todisteena) | "Vertaa ennusteitasi kokeiden mallin arvoihin ja kaavoihin Q = sm ja Q = rm." ja "… Simulaation malli on rakennettu tämän selityksen varaan, joten se ei todista sitä; todisteeksi tarvitaan mittaus oikealla jäällä." | Kehäpäätelmä. | ei (teksti) | teksti opettajalle, 3 kieltä |
| fy3-7 | `lessons/FY3/fy3-7/sim.js:153–155` ja `content/fi/FY3/fy3-7/inquiry.json:142`: piirretty mäntä ei liiku lainkaan, vaikka tekstin mukaan se liikkuu vapaasti ja höyry työntää sitä. Kuva (kiehuminen, 900 s) katsottu: tyhjä tila männän alla on valmiina. | P2 | Pienin: mallilaatikkoon "Kuvassa mäntä pysyy paikallaan, vaikka oikeasti se nousisi korkealle: höyryn tilavuus on noin 1700-kertainen." Parempi: mäntä nousee, lyhennys merkitty. | Kuva näyttää jäykältä astialta, jossa tekstin mukaan tasannetta ei olisi. | Jos mäntä liikkuu: sen paikka nousee kiehuessa. | valinta opettajalle |
| fy3-8 | `content/fi/FY3/fy3-8/inquiry.json:180, 218, 222`: koetaulukko antaa Δl:n metreinä (0,00600) ja suhteen pelkkänä lukuna (0,000600), lukemat ja palautteet 6,00 mm ja 0,0600 %. | P1 | Sovittimen `get`: `dLmm` ja `relPct`; sarakkeet "Δl (mm)" ja "Δl/l₀ (%)". | Sama tulos näyttää eri tulokselta. | Teräs, 10 m, 70 °C: 6,00 ja 0,0600. | korjaus |
| fy3-8 | `content/fi/FY3/fy3-8/inquiry.json` (tavoite 2, kummankin kokeen `locked`): tavoite on tutkia, mistä pituuden muutos riippuu, mutta aine on molemmissa kokeissa lukittu teräkseen eikä mikään tehtävä pyydä vaihtamaan sitä. | P2 | Alla ehdotettu avoin tehtävä, tai lyhyt koe, jossa vain aine muuttuu (10 m, 70 °C: teräs 6,00, alumiini 11,5, kupari 8,50 mm). | Aine on yksi kaavan kolmesta tekijästä. | ei | opettajan valinta |
| fy3-9 | `content/fi/FY3/fy3-9/inquiry.json` (exp-1 ja exp-2, `intro`): "*Tallenna mittaus* lisää vain pisteen simulaation kuvaajaan." Se lisää myös rivin simulaation omaan taulukkoon (1/V ja pV mukana). | P1 | "Painike *Tallenna mittaus* lisää mittauksen vain simulaation omaan kuvaajaan ja taulukkoon, ei kokeen taulukkoon." | Opiskelijalla on kaksi taulukkoa, eikä ohje kerro toista. Laskenta on oikein kaikissa kolmessa tilanmuutoksessa. | ei (teksti) | teksti opettajalle, 3 kieltä |
| fy3-10 | `content/fi/FY3/fy3-10/inquiry.json:67` (sama sana riveillä 58, 63 ja 71): väite "hiukkaset ovat toistensa tiellä" kumotaan sanoilla "Mittauksissa paine kasvoi samassa suhteessa". Mittaukset ovat simulaatiosta, jossa hiukkaset eivät törmää toisiinsa. | P2 (simuloitu mitattuna) | "Simulaatiossa paine kasvoi samassa suhteessa kuin hiukkasmäärä. Simulaatio ei kuitenkaan yksin kumoa ajatustasi, koska mallissa hiukkaset on oletettu pistemäisiksi eivätkä ne törmää toisiinsa. Oletus sopii harvoihin oikeisiin kaasuihin: niissä kaksinkertainen hiukkasmäärä antaa mittauksissakin lähes kaksinkertaisen paineen. Hyvin tiheässä kaasussa hiukkasten koko alkaa vaikuttaa." Muille riveille "Simulaation mittauksissa". | Mallin oletus esitetään kokeen tuloksena. | ei (teksti) | teksti opettajalle, 3 kieltä |
| fy3-11 | `lessons/FY3/fy3-11/sim.js:23` ja Käyttöohje: "sininen kaasuun tehty työ; palkeissa sama väri tarkoittaa samaa energiaa". Palkissa sininen on lämpö Q₂. Tilassa 500 J, 100 kPa sininen ala on 100 J ja sininen palkki 550 J. | P1 | Ohjeeseen: "Palkeissa oranssi on työtä, sininen on kylmään veteen siirtynyt lämpö Q₂ ja punainen kuumalta levyltä tullut lämpö." Viivoitukselle selvästi muu väri. | Kokeen 2 väärä vaihtoehto on juuri "ala = Q₂", ja ohje tukee sitä. | Won:n ja Q₂:n värit eroavat selvästi. | teksti ja kuvapari opettajalle |
| fy3-11 | `lessons/FY3/fy3-11/sim.js:204–208`: oletustilassa ja koko Koe 1:ssä kuvassa on yksi punnus; tekstit puhuvat kahdesta. Kuva katsottu. | P1 | Piirrä myös tavassa A kaksi lohkoa päällekkäin (p₂ ja p₁ − p₂). | Punnukset näyttävät vaihtuvan, kun paluutapa vaihdetaan. Sama on jo luvun katselmoinnissa, mutta sitä ei ole korjattu. | Lohkoja on 2 molemmissa tavoissa. | kuvapari opettajalle |
| fy3-11 | `content/fi/FY3/fy3-11/inquiry.json:254`: "Toistuvasti toimiva kone ei siis voi muuttaa kaikkea lämpöä työksi" päätellään kahdesta mallikierroksesta. Teoriateksti (`lesson.md:65`) perustelee oikein kokemuksella. | P2 (mallin tulos todisteena) | "Kummassakaan tavassa kaikki lämpö ei muuttunut työksi. Kaksi mallin kierrosta ei vielä todista, että se on aina mahdotonta. Yleinen tulos, termodynamiikan toinen pääsääntö, perustuu kokemukseen oikeista koneista (ks. teoria)." | Kaksi esimerkkiä ei todista yleistä mahdottomuutta. | ei (teksti) | teksti opettajalle, 3 kieltä |
| fy3-14 | `lessons/FY3/fy3-14/sim.js:114–116`: vedenpinta lasketaan massasta m_v + m_j jo ennen kuin jää on vedessä. Oma lasku koodin kaavasta: m_v = 0,30 kg, m_j 0,05 → 0,50 kg nostaa pintaa 90 · 0,45/0,85 = 48 px, vaikka jää on lautasella. Sekoitettaessa pinta ei nouse. | P1 | Ennen sekoitusta pelkkä m_v, jään pudotessa m_v + m_j. Sulaessa pinta pysyy, kuten nyt. | Kuva näyttää veden määrän väärin. | Ennen sekoitusta pinta on sama kaikilla m_j:n arvoilla. | kuvapari opettajalle |
| fy3-14 | `lessons/FY3/fy3-14/sim.js:189`: jään palkin luku piirretään veden palkin korkeudelle. Toisto: 0,50 kg, 80 °C, jäätä 0,05 kg → "16,7" on 168 kJ:n kohdalla, vaikka palkki on 16,7 kJ (kuva katsottu). Koe 1:n tilassa 40 °C sama. | P1 | Luku oman palkin yläpuolelle; siirto vain, jos se osuu katkoviivaan. | Palkkien vertailu on simulaation ydin. | Kun Qv ≥ 1,5 · Qj, nimiö on enintään 25 px palkin yläreunasta. | korjaus, kuvapari |
| fy3-6 | Ei vikoja. Tarkistettu: T ja Q kolmessa tilassa energiataseesta (Q sama molemmin puolin), lämpenevä ja jäähtyvä tapaus, molemmat kokeet ja mallivastaukset. | – | – | – | – | – |

## Yhdenmukaisuus (kohta 5)

- Laatikot: Käyttöohje puuttuu fy3-3:sta. Laskennan selitys puuttuu fy3-1:stä, fy3-2:sta, fy3-7:stä ja fy3-8:sta; niissä kaavat ovat lukemissa, joten puute on lievä.
- Nopeusvalinnan kertoimet: 0,5 · 1 · 2 seitsemässä. Poikkeavat fy3-5 (0,5 · 1 · 3), fy3-10 (0,25 · 0,5 · 1) ja fy3-11 (0,4 · 1 · 2). Lukemat eivät riipu niistä missään, joten muutosta ei suositella.
- Alusta-painike on vain fy3-5:ssä, fy3-7:ssä ja fy3-11:ssä. fy3-2:ssa sen puute kuuluu P0-vikaan. fy3-6:ssa ja fy3-14:ssä arvon muutos palauttaa alkutilan, mikä on selvää.
- Voima- ja painenuolet ovat punaisia fy3-1:ssä, fy3-2:ssa ja fy3-4:ssä. Painonuoli alkaa kappaleesta, vetävä nuoli laatikon kyljestä, ja painenuolten kärjet koskettavat mittaria. Poikkeamat ovat vain pienissä nuolissa (fy3-1, fy3-2).
- Sinisen kaksi merkitystä fy3-11:ssä on ainoa väripoikkeama, joka johtaa opiskelijaa harhaan.

## Epävarmat

- fy3-5: nopean työnnön työ vaihtelee satunnaisella alkutilalla paljon (300 alkutilaa: 8,8–29,5 J). Näytetty 19,1 J on lähellä suuren hiukkasmäärän arvoa (oma malli, 20 000 hiukkasta: 19,1 J), joten sitä ei kirjattu viaksi. Mallilaatikko kertoo vaihtelun vain hitaalle työnnölle.
- fy3-9: 360 px:ssä simulaation oman taulukon viimeinen otsikko leikkautuu, mutta taulukko vierii sivusuunnassa.
- fy3-3: mitatun paineen pieni alijäämä suurissa lämpötiloissa on jo kirjattu (`selain.md`); tässä 600 K:n keskiarvo oli 197–198, teoria 200.

## Kysymykset opettajalle

1. fy3-11 ja fy3-5: hyväksytäänkö P0-tekstien uudet lauseet (taulukossa)?
2. fy3-2: nostetaanko voiman alaraja 20 N:iin (poistaa sekä liikkeen ilman voimaa että liian lyhyen nuolen), vai pysyykö laatikko paikallaan, kun F = 0?
3. fy3-3, fy3-4, fy3-5, fy3-7, fy3-10 ja fy3-11: hyväksytäänkö sana "mittaus" vaihdettavaksi muotoon "mallin arvot" tai "simulaation lukemat" ehdotetulla tavalla?
4. fy3-7: riittääkö lause paikallaan pysyvästä männästä, vai piirretäänkö mäntä nousemaan?
5. fy3-1, fy3-11 ja fy3-14: saako kuvaparit tehdä (painonuolen kärki, kaksi punnusta, sininen väri, vedenpinta, palkin luku)?
6. Mitkä ehdotetuista tehtävistä otetaan käyttöön? Suositus: fy3-8 ja fy3-11 ensin; fy3-3:sta ja fy3-10:stä korkeintaan toinen.

## Inventaario

Lukemat ja ohjaimet on luettu ajetulta sivulta, väitteiden määrä tiedostosta `tests/sims/<luku>.json`.

| Simulaatio | Ohjaimet · lukemat · kuvaaja · vienti · laatikot · testit |
|---|---|
| fy3-1 | ohjaimet: taivaankappale (Kuu, Mars, Maa, Jupiter), m 1–30 kg (askel 1) · lukemat: m, g, G, palkkikaavion asteikko · kuvaaja: palkkikaavio G neljällä taivaankappaleella · vienti: Kopioi taulukko (kokeissa), ei CSV:tä · laatikot: Käyttöohje, Mallin oletukset · testit: 31 väitettä; ei testata taulukon pyöristystä eikä nuolen varren näkyvyyttä. |
| fy3-2 | ohjaimet: F 0–100 N (1), s 1–20 m (0,5), t 1–20 s (0,5), Vedä, Nopeus (hidas, normaali, nopea) · lukemat: W, P, tehty työ, kulunut aika · kuvaaja: (s, F), pinta-ala täyttyy · vienti: Kopioi taulukko (kokeissa), ei CSV:tä · laatikot: Käyttöohje, Mallin oletukset · testit: 23 väitettä; ei testata säätimen muutosta vedon aikana tai jälkeen, Alkutila-nappia vedon jälkeen eikä liikettä, kun F = 0. |
| fy3-3 | ohjaimet: T 100–600 K (10), V 0,5–2,0 dm³ (0,1), Nopeus (hidas, normaali, nopea) · lukemat: T (K ja °C), keskinopeus, mitattu paine, teoria · kuvaaja: nopeusjakauma (pylväät) · vienti: Kopioi taulukko (kokeissa), ei CSV:tä · laatikot: Mallin oletukset, Laskennan selitys · testit: 19 väitettä; mitatun paineen testit ovat väljiä (30 %, "yli kaksinkertainen"), keskiarvoa ja hajontaa ei testata. |
| fy3-4 | ohjaimet: h 0–20 m (0,5), ρ 700–1300 kg/m³ (5), ruutu Näytä vain ylipaine · lukemat: h, ρ, ρgh, p · kuvaaja: (h, p)-suora ja mittarin piste · vienti: Kopioi taulukko (kokeissa), ei CSV:tä · laatikot: Käyttöohje, Mallin oletukset, Laskennan selitys · testit: 29 väitettä; ei testata nuolten pituutta eikä koetaulukon pyöristystä. |
| fy3-5 | Työnnä mäntää, Vedä ulos, Alusta; Männän nopeus (hidas, nopea), Seinät (eristetty, johtava), Nopeus (0,5×, 1×, 3×) · lukemat W, Q, ΔU, T, ΔT, V, p/p0 · kuvaaja: energiapylväät Q, W, ΔU · vienti: Kopioi taulukko koetaulukossa, ei CSV:tä · laatikot: Käyttöohje, Mallin oletukset, Laskennan selitys · testit 48 väitettä; ei testata taulukon ΔT:n pyöristystä eikä vetoa johtavan työnnön jälkeen. |
| fy3-6 | Upota (ei Alusta-painiketta; arvon muutos palauttaa alkuun, kerrottu Käyttöohjeessa); m_v 0,10–1,00 kg, T_v 5–60 °C, aine (vesi, alumiini, hiekka, rauta, kupari), m_k 0,05–1,00 kg, T_k 0–100 °C, Nopeus (0,5; 1; 2) · lukemat T, C, Q, ΔT, lämpötilat nyt, asteikko · kuvaaja: (t, T) kyllä · vienti: Kopioi taulukko, ei CSV:tä · laatikot: Käyttöohje, Mallin oletukset, Laskennan selitys · testit 48 väitettä; ei testata kuvaajan pisteen paikkaa eikä koetaulukon arvoja. |
| fy3-7 | Lämmitä, Alusta; m 0,10–1,00 kg, P 500–3000 W, Nopeus (0,5; 1; 2) · lukemat vaihe, T, Q, t, tasanteiden kestot, asteikko · kuvaaja: (t, T) kyllä · vienti: Kopioi taulukko, ei CSV:tä · laatikot: Käyttöohje, Mallin oletukset (ei Laskennan selitystä; kaavat ovat lukemissa) · testit 65 väitettä; ei testata männän paikkaa eikä pisteen paikkaa kuvaajassa. |
| fy3-8 | Aine (5), l0 1–100 m, T −40…120 °C, Pysäytä värähtely, Nopeus (0,5; 1; 2); ei Alusta-painiketta · lukemat α, ΔT, Δl, l, Δl/l0, asteikko · kuvaajat: (T, Δl) ja sidoksen potentiaalienergia · vienti: Kopioi taulukko, ei CSV:tä · laatikot: Käyttöohje, Mallin oletukset (ei Laskennan selitystä; kaavat ovat lukemissa) · testit 45 väitettä; ei testata keskietäisyyden kasvua, pisteen paikkaa eikä koetaulukon yksiköitä. |
| fy3-9 | ohjaimet Tilanmuutos (3), V 20–100 ml (1), θ −50…150 °C (1), "Piirrä p 1/V:n funktiona", Nopeus 0,5/1/2, Tallenna mittaus, Tyhjennä · lukemat p, V, θ, T, vakio, akselit, rivimäärä · kuvaaja kyllä: (V, p), (1/V, p), (T, V), (T, p) · vienti: Kopioi taulukko kokeissa, ei CSV:tä; simulaation omalla taulukolla ei vientiä · laatikot kaikki 3 · testit 72; testaamatta mm. pisteiden pikselipaikat ja kokeen tekstin väite painikkeesta |
| fy3-10 | ohjaimet N 20–200 (10), T 100–600 K (10), V 25–100 % (5), Nopeus 0,25/0,5/1, Nollaa mittaus · lukemat p/p_ref ja keskiarvon aika, osumia/s · kuvaaja: yksi pylväs, asteikko mukautuu · vienti: Kopioi taulukko, ei CSV:tä · laatikot kaikki 3 · testit 47; testaamatta mm. taulukon "Mikä pysyy samana?" luvut |
| fy3-11 | ohjaimet Q 200–1000 J (50), Männän paluu (2), p₂ 40–180 kPa (10, vain B), Nopeus 0,4/1/2, Lämmitä/Palauta mäntä/Uusi kierros, Alusta · lukemat p, ΔV, Q, ΔU, Q₁, Q₂, W, η · kuvaaja kyllä: (V, p) ja energiapalkit · vienti: Kopioi taulukko, ei CSV:tä · laatikot kaikki 3 · testit 83; testaamatta mm. punnusten määrä ja värien merkitys |
| fy3-14 | ohjaimet m_v 0,10–0,50 kg (0,01), T_v 0–80 °C (0,5), m_j 0,05–0,50 kg (0,01), T_j −40–0 °C (1), Nopeus 0,5/1/2, Sekoita · lukemat lopputilan T, jäljellä oleva jää, Q_v, jään lämmitys, sulatus (näkyvät jo ennen sekoitusta) · kuvaaja: energiapalkit, asteikko 50/100/250 kJ · vienti: Kopioi taulukko, ei CSV:tä · laatikot kaikki 3 · testit 64; testaamatta vedenpinta, jään palkin nimiön paikka ja jäänimiö rajalla |

## Tarkistukset simulaatioittain

Tilat on laskettu itse ja verrattu `simState`-arvoihin ajamalla sivua Chromiumissa. Koordinaattorin pyytämät kohdat 2, 4, 5 ja 7.

### fy3-1 Voima vuorovaikutuksen mittana

**Malli.** G = mg; g vakio pinnalla: Kuu 1,62, Mars 3,71, Maa 9,81, Jupiter 24,8 m/s². m 1–30 kg. Jousen venymä = 190 px · G/750 N, painonuoli = 110 px · G/750 N (vähintään 3 px), palkit suhteessa m · 24,8 m/s²:iin. Tila on staattinen: jousen vaimeneva heilahdus on vain piirros, eikä se muuta lukemia. Pätee pinnalla, kun jousi on lineaarisella alueella.

**Omat laskut.**

| tila | oma lasku | simState |
|---|---|---|
| Maa, 10 kg | G 98,1 N; venymä 24,852 px; nuoli 14,388 px | 98,1; 24,852; 14,388 |
| Jupiter, 30 kg | 744 N; 188,48 px; 109,12 px | 744; 188,48; 109,12 |
| Kuu, 1 kg | 1,62 N; 0,410 px; 0,238 px | 1,62; 0,410; 0,238 |

**Animaatio, kuvaaja ja lukemat.** Viivaimen osoitin, palkki, palkin lukema ja tekstilukema näyttävät saman painon (oletus 98,1 N ja Jupiter 30 kg = 744 N, jälkimmäinen myös leveydellä 360). Palkkien suhde 87,0/220 = 9,81/24,8. Painonuoli alkaa kappaleesta ja osoittaa alas. Oletustilassa nuolesta näkyy vain kärki (ks. Havainnot).

**Tekstit ja kokeet.** Kokeet 1 ja 2 ajettu sivun omilla napeilla. Koe 1: 98,1 / 196 / 294 N; koe 2: 98,1 / 248 / 16,2 / 37,1 N. Ennusteiden 1 ja 2 palautteet täsmäävät (98,1 → 294 N; 98,1 → 248 N, 2,53-kertainen). "Palkkien korkeus ei muutu" pitää paikkansa. Lukitukset sallivat mittaukset. Johtopäätöksen mallivastaus: ks. Havainnot.

**Todiste ja aineisto.** Kunnossa. Palautteissa "mallin arvot tukevat", ja mallivastaus sanoo, että simulaatio laskee kaavasta G = mg. Kalibrointitaulukko on merkitty esimerkkiarvoiksi.

### fy3-2 Työ ja energia

**Malli.** W = Fs, P = W/t; F vakio ja liikkeen suuntainen, vauhti vakio s/t. Kuljettu osuus u kasvaa simuloidussa ajassa: u += dt · nopeus/t; tehty työ = W · u. F 0–100 N, s 1–20 m, t 1–20 s. Nopeusvalinta muuttaa vain tahtia, W ja P eivät riipu aika-askeleesta. Lepokitkaa tai kiihdytystä ei mallinneta.

**Omat laskut.**

| tila | oma lasku | simState |
|---|---|---|
| F 60 N, s 10 m, t 5 s | W 600 J, P 120 W | 600; 120 |
| F 100 N, s 20 m, t 20 s, u = 0,25068 | W 2000 J, P 100 W, tehty 501,36 J, aika 5,0136 s | 2000; 100; 501,36; 5,0136 |
| F 0 N, s 10 m, t 1 s | W 0, P 0 | 0; 0 |

**Animaatio, kuvaaja ja lukemat.** Kun säätimiin ei kosketa vedon aikana, laatikon paikka, kuvaajan pinta-ala, palkki ja lukema täsmäävät (F 100 N, 20 m, 20 s: laatikko 5,2 m, tehty 519,7 J). Säätimen muutos vedon aikana tai sen jälkeen rikkoo tämän (ks. Havainnot). Vetävän voiman nuoli lähtee laatikon kyljestä liikkeen suuntaan, 0,5 px/N. Kuvat katsottu: F 100 N, F 0 N leveydellä 360, F 5 N.

**Tekstit ja kokeet.** Kokeet 1 ja 2 ajettu: W 300 / 600 / 1200 J (5, 10, 20 m); W 600 J ja P 120 / 60,0 / 30,0 W (5, 10, 20 s). Ennusteiden 1 ja 2 palautteet ja johtopäätöksen mallivastaus täsmäävät. Lukitukset sallivat mittaukset. Ennuste 3 sanoo oikein, ettei simulaatio testaa sitä.

**Todiste ja aineisto.** Kunnossa. Esittelyteksti ja mallivastaus sanovat, että luvut lasketaan kaavasta eivätkä todista sitä. Joulen kokeen taulukko on merkitty keksityksi (source_note).

### fy3-3 Kaasun mikromalli

**Malli.** 80 törmäilemätöntä hiukkasta 2D-astiassa. Nopeudet kiinteästä Rayleigh-jakaumasta, skaalaus v ∝ √(T/300 K). Mitattu paine = seinille annettu liikemäärä / (aika · seinän pituus) viimeiseltä 1,5 s:lta, suhteutettuna tilaan 300 K ja 1,0 dm³. Teoria = 100 · (T/300 K)/V. Kiinteä aika-askel 1/60 s simuloitua aikaa, joten nopeusvalinta ei muuta painetta. Kineettinen energia säilyy (msq = 1,000). Pätee harvalle ideaalikaasulle.

**Omat laskut.**

| tila | oma lasku | simState |
|---|---|---|
| 300 K, 1,0 dm³ | θ 26,85 °C; v 1; teoria 100 | 26,85; 1; 100; mitattu 8 lukeman keskiarvo 100,0 |
| 600 K, 1,0 dm³ | v 1,414; teoria 200 | 1,41; 200; mitattu keskiarvo 197,1 |
| 100 K, 2,0 dm³ | v 0,577; teoria 16,67 | 0,58; 16,67; mitattu keskiarvo 16,8 |

Oma Python-malli: 300 K 99,3–99,7, hajonta 4,9; 600 K 198,3, hajonta 6,9; muutokset 2,0 → 1,0, 1,0 → 2,0 ja 1,0 → 0,5 dm³ eivät vääristä ensimmäistä täyttä 1,5 s:n lukemaa.

**Animaatio, kuvaaja ja lukemat.** Mäntä, tilavuusteksti, lämpömittari, nopeusjakauman keskinopeusviiva ja lukemat näyttävät saman tilan (100 K ja 2,0 dm³; leveydellä 360: 100 K ja 0,5 dm³). Säädön jälkeen lukema on "mittaus tasaantuu…", eikä Kirjaa ota keskeneräistä lukemaa. Voimanuolia ei ole.

**Tekstit ja kokeet.** Koe 1 ajettu 150 / 300 / 600 K: v 0,707 / 1,00 / 1,41; mitattu 45,0 / 102 / 202; teoria 50 / 100 / 200. Lisätutkimus 2,0 / 1,0 / 0,5 dm³: mitattu 45,0 / 102 / 189, teoria 50 / 100 / 200, v aina 1,00. Ennusteiden luvut ja mallivastaus (noin 100 → 200, nopeus 1,41-kertainen) täsmäävät. Tarkistuksen 3 taulukko (50, 100, 150) on sama kuin teoria-arvot. Yksittäinen lukema poikkeaa teoriasta tavallisesti noin 5 %, pienillä paineilla enemmän (100 K ja 2,0 dm³: 14–20, teoria 17); teksti sanoo, että lukema vaihtelee.

**Todiste ja aineisto.** Laskennan selitys ja mallivastaus erottavat mallin oletukset ja simuloidut törmäykset oikein. Kaksi palautetta perustelee silti "kokeen tuloksilla", vaikka luku on kaavasta laskettu teoria-arvo (ks. Havainnot).

### fy3-4 Paine ja hydrostaattinen paine

**Malli.** P = p₀ + ρgh, p₀ = 101 kPa, g = 9,81 m/s², neste levossa ja kokoonpuristumaton. h 0–20 m, ρ 700–1300 kg/m³. Kuvaajan kulmakerroin ρg, leikkauskohta p₀ (tai 0, kun näytetään vain ylipaine). Ei aikakehitystä.

**Omat laskut.**

| tila | oma lasku | simState |
|---|---|---|
| 10 m, 1000 kg/m³ | ρgh 98,1 kPa; p 199,1 kPa; piste y 152,49 px; mittari y 200 px | 98,1; 199,1; piste 152,49 |
| 20 m, 1300 kg/m³ | 255,06; 356,06 kPa; piste y 90,21 px | 255,06; 356,06; 90,21 |
| 0 m, 700 kg/m³ | 0; 101 kPa; piste y 223,9 px | 0; 101; 223,9 |
| 5,5 m, 720 kg/m³ | 38,85; 139,85 kPa | 38,85; 139,85 |

**Animaatio, kuvaaja ja lukemat.** Mittarin syvyys, kuvaajan piste ja lukemat täsmäävät kaikissa neljässä tilassa. Ylipaineruutu vaihtaa kuvaajan suoran ja lukeman (98 kPa) mutta ei fysiikkaa. Nuolten kärjet koskettavat mittaria ja nuolet ovat joka suunnassa yhtä pitkät; pituus ei ole verrannollinen paineeseen (ks. Havainnot). Kuvat katsottu: 20 m ja 1300 kg/m³ leveydellä 360, 0 m ja 700 kg/m³.

**Tekstit ja kokeet.** Koe 1 ajettu 5 / 10 / 15 / 20 m: ρgh 49,1 / 98,1 / 147 / 196 kPa, p 150 / 199 / 248 / 297 kPa. Lisätutkimus 720 / 1000 / 1240 kg/m³: 70,6 / 98,1 / 122 kPa ja 172 / 199 / 223 kPa. Ennusteiden 1 ja 2 palautteet täsmäävät (1,33-kertainen; +24 % ja +12 %). Tiheydet 720, 1025 ja 1240 ovat säätimellä valittavissa. Kokeen 1 numerokysymys: ks. Havainnot.

**Todiste ja aineisto.** Mallin oletukset ja palautteet puhuvat mallin arvoista, ja mallivastaus sanoo simulaation laskevan kaavasta. Neljä kohtaa kutsuu samoja lukuja mittauksiksi (ks. Havainnot).

### fy3-5 Sisäenergia, lämpömäärä ja energian säilyminen

**Malli.** 40 törmäämätöntä hiukkasta tasossa, lisäksi sisäinen (pyörimis)energia, f = 5, γ = 1,4. Mäntä: v' = 2w − v, W = hiukkasten näin saama energia; kiinteä seinä palauttaa hiukkasen satunnaiseen suuntaan, johtava seinä skaalaa energian kertoimella T0/T, siitä Q. T = T0·E/E0, ΔU = C(T − T0), C = 0,359 J/K (0,50 g ilmaa), p/p0 = (T/T0)/(V/V0). W > 0 kaasuun tehty työ, Q > 0 kaasuun.
Kiinteä askel 1/240 s ja kiinteä siemen: animaation nopeus ei muuta lukemia. Askel 1/960 s muuttaa yksittäistä ajoa satunnaisesti (13,1 → 12,6 J), mutta 40 siemenen keskiarvo pysyy (13,1 ± 0,9 J ja 13,5 ± 1,0 J). Pätee ideaalikaasulle; mäntä on paljon oikeaa nopeampi molekyyleihin verrattuna (kerrottu laatikossa).

**Omat laskut.**

| tila | oma lasku | simState |
|---|---|---|
| hidas, eristetty, V 75 % | adiabaatti T = 293,15·(4/3)^0,4 = 328,9 K; W = 12,8 J; p = 1,50 p0 | 329,7 K; 13,1 J; 1,50 |
| hidas, johtava, tasaantunut | isotermi W = nRT ln(4/3) = 12,1 J; Q = −W; p = 1,33 p0; 293 K | 12,4 J; −12,4 J; 1,33; 293 K |
| nopea, eristetty | erillinen ajo samalla säännöllä, N = 20 000: W = 19,0 J; ΔT = W/C = 53 K | 19,1 J; 53,1 K; p = 1,57 |
| johtava työntö, sitten eristetty hidas veto | T = 293,15·(3/4)^0,4 = 261 K, ΔU = −11,4 J | 260–266 K, −9,8…−12,0 J (odotusajan mukaan) |

**Animaatio, kuvaaja ja lukemat.** ΔU = Q + W toteutuu myös, kun männän nopeus vaihdetaan kesken työnnön (17,8 J, 343 K; pylväs, lukema ja T samat). Pylvään W = 19,06 J yläreuna laskettu y = 148,1, kuvassa 148. Alusta palauttaa 293 K, W = Q = 0. Q-nuolet ulos, kun kaasu on huonetta kuumempi; W-nuoli männän liikkeen suuntaan. Kuvat 1280 ja 360 px: ei päällekkäisyyksiä.

**Tekstit ja kokeet.** Molemmat kokeet ajettu sivun Alkutila- ja Kirjaa-painikkeilla: 13,1 / 19,1 / 12,4 / −12,4 J, 330 ja 293 K, 1,33, noin 2,8 K/J pitävät. Lukot oikein. Ennusteiden palautteet, kysymyksen palautteet ja mallivastaus vastaavat lukemia. Laatikon "noin 11–15 J" pitää (40 siementä: 11,2–15,6 J). Numerotehtävät laskettu (5,4 J; 25 J).

**Todiste ja aineisto.** Mallilaatikko ja mallivastaus sanovat, että luvut ovat mallin laskemia. Johtopäätöksen ohje ei: ks. Havainnot.

### fy3-6 Aineen lämpeneminen ja jäähtyminen

**Malli.** T = (C_v T_v + C_k T_k)/(C_v + C_k), C = cm, c_v = 4190 J/(kg·K); Q = C_k(T_k − T) = C_v(T − T_v). Animaatio: T(t) = T + (T_alku − T)e^(−t/1,5 s), lopussa (10 s) tasan T. Ei häviöitä, ei olomuodon muutosta, 0–100 °C. Lasku on suljettu kaava, joten askel ja nopeusvalinta eivät vaikuta tulokseen.

**Omat laskut.**

| tila (m_v, T_v, c, m_k, T_k) | oma lasku T; Q | simState |
|---|---|---|
| 0,30; 20; 385; 0,20; 100 | 24,618 °C; 5804 J | 24,618; 5804 (vesi 5804) |
| 0,10; 5; 4190; 1,00; 100 | 91,364 °C; 36 186 J | samat |
| 1,00; 60; 385; 0,05; 0 | 59,726 °C; −1150 J | samat |
| 0,10; 60; 900; 1,00; 0 | 19,060 °C; −17 154 J | samat |
| edellinen, t = 1,818 s | vesi 31,24 °C; kappale 13,39 °C | samat |

**Animaatio, kuvaaja ja lukemat.** Loppupiste laskettu (510; 257,6) px, pikseli on kappaleen väri. Lukema, kuvan arvot ja piste samat lopussa (19,1 °C). Lämpönuolet osoittavat kuumasta kylmään, pituus seuraa lämpötilaeroa. Liu'un muutos aloittaa alusta. Kuvat 1280 ja 360 px luettavia.

**Tekstit ja kokeet.** Molemmat kokeet ajettu sivun painikkeilla. Koe 1: hiekka 26,8 °C ja 160 J/K, vesi 44,0 °C ja 838 J/K. Koe 2: 0,20 / 0,50 / 0,80 kg → 40,0 / 55,0 / 63,1 °C. Kaikki ennusteiden palautteet, Q-arvot (8,5 ja 30 kJ) ja mallivastaus täsmäävät, ja pyydetyt arvot saa liu'uilla. Lukot oikein. Teorian 24,6 °C (lesson.md:185) on oletustila. Etsi virhe (6,6 ja 30,0 °C) ja numerotehtävät (29,1 kg; 891) sekä niiden virhevastaukset laskettu: oikein.

**Todiste ja aineisto.** kunnossa. Tekstit sanovat "Mallin arvot tukevat / kumoavat", mallivastaus "Arvot ovat mallin laskemia", laatikko "eivät mittauksia".

### fy3-7 Olomuodon muutokset

**Malli.** Q = Pt; jää −20 → 0 °C (2100), sulaminen s = 334 kJ/kg, vesi 0 → 100 °C (4190), höyrystyminen r = 2260 kJ/kg, höyry 100 → 130 °C (2000 J/(kg·K)). Paine 101 kPa, ei häviöitä. T lasketaan suoraan Q:sta, joten askel ja nopeusvalinta eivät muuta arvoja; aika pysähtyy 130 °C:seen.

**Omat laskut.**

| tila (m, P, t) | oma lasku | simState |
|---|---|---|
| 0,50 kg; 1000 W; 100 s | 0 °C, sulaa; tasanteet 167 s ja 1130 s | samat |
| 0,50 kg; 1000 W; 300 s | 53,46 °C | 53,46 °C |
| 1,00 kg; 500 W; 3000 s | 100 °C, kiehuu; 668 s ja 4520 s; loppu 6230 s | samat |
| 0,10 kg; 3000 W; 150 s | loppu 103,8 s, 130 °C | t = 103,83 s, 130 °C |

**Animaatio, kuvaaja ja lukemat.** Tilassa 53,46 °C, 300 s piste laskettu (369,5; 190,1) px, pikseli on käyrän punainen. Lämpömittari ja käyrä samalla asteikolla. Lukemat, vaihe ja kuva samat myös lopussa. Kuvat 1280 ja 360 px luettavia. Mäntä: ks. Havainnot.

**Tekstit ja kokeet.** Molemmat kokeet ajettu sivun painikkeilla. Koe 1: 1000 / 2000 W → 167 / 83,5 s ja 1130 / 565 s. Koe 2: 0,25 / 0,50 kg → 83,5 / 167 s ja 565 / 1130 s; suhde 6,77. Ennusteiden palautteet ja mallivastaus täsmäävät, arvot saa liu'uilla, lukot oikein. Numerotehtävät ja virhevastaukset laskettu (188 W; 0,597 kg): oikein.

**Todiste ja aineisto.** Mallilaatikko ja mallivastaus kunnossa ("havainnollistaa mallia mutta ei mittaa"). Kaksi kohtaa ei: ks. Havainnot.

### fy3-8 Lämpölaajeneminen

**Malli.** Δl = α l0 (T − 20 °C), l = l0 + Δl; α vakio (teräs 12, alumiini 23, kupari 17, lasi 9, borosilikaatti 3,3 · 10⁻⁶ 1/K). Hila ja sauva piirretään kertoimella 1 + 100αΔT, värähtelyn laajuus ∝ √T (kelvineinä). Sidoksen kuvaaja: epäsymmetrinen (Morse) potentiaali, keskietäisyys laskettu numeerisesti; laadullinen ja sama kaikille aineille. Arvot eivät riipu ajasta.

**Omat laskut.**

| tila | oma lasku | simState |
|---|---|---|
| teräs, 10 m, 20 °C | Δl = 0 | 0; l = 10 m |
| alumiini, 100 m, 120 °C | 23·10⁻⁶·100·100 = 0,230 m; piirtokerroin 1,23 | 0,230 m; 1,23 |
| borosilikaatti, 1 m, −40 °C | 3,3·10⁻⁶·(−60) = −0,198 mm; 0,9802 | −0,198 mm; 0,9802 |
| teräs, 23 m, 70 °C ja alumiini, 12 m, 70 °C | 13,8 mm kumpikin | 13,8 mm kumpikin |

**Animaatio, kuvaaja ja lukemat.** Alumiini 100 m, 120 °C: piste laskettu (575; 183,8) px, kuvassa pisteen väri; sauvan pää laskettu 550,6 px, kuvassa väri vaihtuu 547,6 ja 553,6 px:n välissä. Keskietäisyys kasvaa: 0,217 (−30 °C), 0,271 (20 °C), 0,330 (70 °C), 0,394 (120 °C) eli noin 18 px välillä 20–120 °C, joten siirtymä näkyy. Kuvat 1280 ja 360 px luettavia.

**Tekstit ja kokeet.** Molemmat kokeet ajettu sivun painikkeilla. 70 / 120 / −30 °C → 6,00 / 12,0 / −6,00 mm; 10 / 20 / 40 m → 6,00 / 12,0 / 24,0 mm, suhteellinen muutos 0,0600 %. Palautteet ja mallivastaus täsmäävät, arvot saa liu'uilla. "Alle 0,3 %" pitää (suurin 0,23 %). Taulukon 0,36 / 2,1 / 11 / 34 cm³ ja numerotehtävät (44 mm, lasin kanssa 43 mm; 23) laskettu: oikein.

**Todiste ja aineisto.** kunnossa. "Mallin arvot tukevat", mallivastaus "Simulaatio laskee Δl:n kaavasta", taulukko "mallin arvoja, eivät mittauksia"; laatikko kertoo, että hiukkasväli asetetaan suoraan kaavasta.

### fy3-9 Kaasujen tilanmuutokset ja Boylen laki

**Malli.** Suljettu ideaalikaasu, pV/T = vakio, alkutila 50 ml, 100 kPa, 293,15 K. Isoterminen p = p₀V₀/V, isobaarinen V = V₀T/T₀, isokoorinen p = p₀T/T₀. Paine lasketaan kaavasta, ei törmäyksistä. 40 hiukkasta, nopeus 120 px/s·√(T/T₀) (kaikilla sama), kimmoiset seinäosumat, kiinteä askel 1/240 s.
Pätevyys: V 20–100 ml, −50…150 °C, harva kaasu. Lukemat eivät riipu askeleesta eivätkä Nopeudesta (Nopeus näkyy vain hiukkasissa).

**Omat laskut.**

| tila | oma lasku | simState |
|---|---|---|
| isot. 50 ml (oletus) | 100 kPa, pV 5,00 J | 100,000 kPa, 5,0000 J |
| isot. 20 ml | 5000/20 = 250 kPa | 250,000 |
| isot. 100 ml | 50 kPa | 50,000 |
| isob. 80 °C | 50·353,15/293,15 = 60,234 ml | 60,234 |
| isob. −50 °C | 38,061 ml | 38,061 |
| isok. 150 °C | 144,346 kPa | 144,346 |
| isok. −50 °C | 76,121 kPa | 76,121 |

**Animaatio, kuvaaja ja lukemat.** isob. 80 °C: nykytilan piste laskettu X = 345 + 230·353,15/500 = 507,4 ja Y = 320 − 270·60,23/80 = 116,7; kuvassa samassa kohdassa. Mäntä y = 330 − 2,5·V täsmää (205; 267,5; 80; 280; 179,4). Mittarin neula = p. Osumataajuus kerrottuna nopeudella seinän pituutta kohti on isobaarisessa sama −50 ja 150 °C:ssa (15,6 ja 15,4), ja isotermisessä puristus 50 → 25 ml noin kaksinkertaistaa osumat pituutta kohti (0,127 → 0,274 1/(s·px)). Mikromalli tukee siis tekstiä. Voimanuolia ei ole. Kuvat 1280 ja 360 px katsottu.

**Tekstit ja kokeet.** Kokeet 1 ja 2 ajettu sivun omilla painikkeilla. Koe 1: 50/25/100 ml → 100000/200000/50000 Pa, pV 5,00. Koe 2: 20/80/150/−50 °C → 50,0/60,2/72,2/38,1 ml, V/T 0,171. Ennusteet 1–3, kysymys γ (0,1706/50 = 3,41·10⁻³) ja johtopäätös täsmäävät. Ruiskutaulukon tulot 5040, 5050, 5040, 5430, 5040 täsmäävät. Lukitukset sallivat mittaukset.

**Todiste ja aineisto.** kunnossa. Ennuste 3 ja johtopäätös sanovat suoraan, että simulaatio ei todista lakia; ruiskuaineisto on merkitty keksityksi.

### fy3-10 Ideaalikaasun tilanyhtälö

**Malli.** 2D-laatikko, N pistemäistä hiukkasta, vain kimmoiset seinäosumat. Osuman impulssi 2m|v⊥|, p = ΣJ/(t·piiri), liukuva keskiarvo 2 s. Tasomallissa pA = NkT, joten p/p_ref = (N/100)(T/300 K)(100 %/V). ⟨vx²⟩ = ⟨vy²⟩ = kT/m asetetaan tarkasti, joten odotusarvo on tarkka: Σ(2vx²/Lx + 2vy²/Ly)/(2(Lx+Ly)) = NkT/(LxLy).
Askel 1/240 s, tulos ei riipu ruudunpäivityksestä eikä nopeudesta. V:n muutos ei muuta nopeuksia (kerrottu mallilaatikossa).

**Omat laskut.** (keskiarvo 150 peräkkäisestä 2,1 s:n jaksosta):

| tila | oma lasku | simState |
|---|---|---|
| 100/300 K/100 % | 1,000 | 1,002 (hajonta 0,023) |
| 20/100 K/100 % | 0,0667 | 0,0667 (suhteellinen hajonta 8,8 %) |
| 200/600 K/25 % | 16,00 | 16,00 (0,5 %) |
| 150/450 K/75 % | 3,000 | 3,000 (1,4 %) |
| 50/600 K/100 % | 1,000 | 1,002 (2,4 %) |

**Animaatio, kuvaaja ja lukemat.** Mittari, pylväs ja lukema näyttävät saman keskiarvon; pylväs 2,99 osuu asteikon kohtaan 3. Seinän paikka vastaa V:tä (75 % ja 25 %). Osumataajuus 50/100/200 hiukkasella 48/94/185 1/s, eli verrannollinen N:ään; 600 K:ssä 132 eli √2-kertainen. Voimanuolia ei ole. Kuvat 1280 ja 360 px katsottu.

**Tekstit ja kokeet.** Kokeet 1 ja 2 ajettu. N = 50/100/200 → 0,51/0,97/2,05 (toisella ajolla 0,514/0,996/1,96); 600 K: N = 100 → 2,00 ja N = 50 → 0,94. Haasteen vastaus 50 erottuu selvästi (N = 40 → 0,80 ja 60 → 1,20). Odotusohje noin 4 s pitää (4,3 s → 2,1 s:n keskiarvo). Taulukko "Mikä pysyy samana?" toistuu täsmälleen: 1,05; 2,00; 3,91; 0,98; 5,11 ja 1,05; 1,00; 0,98; 0,98; 0,99. "N noin 20: noin ±10 %" pitää (hajonta 5,2 %, eli kaksi hajontaa on 10 %). Testaa 3: 3,0, simulaatio 2,99–3,04. Punnituksen m/M-luvut ja R = 8,302 laskettu, oikein.

**Todiste ja aineisto.** Punnitus on merkitty keksityksi, ja johtopäätös erottaa mallin ja aineiston. Ennusteen palautteessa puute, ks. Havainnot.

### fy3-11 Kaasun tekemä työ ja lämpövoimakone

**Malli.** Yksiatominen ideaalikaasu, U = (3/2)pV. Lämmitys p₁ = 200 kPa: ΔV = 2Q/(5p₁), W_k = p₁ΔV, ΔU = (3/2)p₁ΔV. Paluu A paineessa p₁: Q₂ = Q, W = 0. Paluu B: jäähdytys (3/2)V₂(p₁−p₂), paluu (5/2)p₂ΔV, lämmitys alhaalla (3/2)V₁(p₁−p₂); W = (p₁−p₂)ΔV, η = W/Q₁.
Merkit: W_k ja W kaasun tekemää työtä. Aikakehitys on suljettu lauseke vaiheen osuudesta, joten tulos ei riipu askeleesta eikä nopeudesta (0,4 ja 2: 650/550/100 J). Energia säilyy myös kesken vaiheen (Q − ΔU − W_k = 0 ja Q₁ − Q₂ − W − ΔU = 0).

**Omat laskut.**

| tila | oma lasku | simState |
|---|---|---|
| 500 J, A | ΔV 1,00 l, W_k 200, ΔU 300, Q₂ 500, W 0 | samat |
| 500 J, B, 100 kPa | Q₁ 650, Q₂ 550, W 100, η 15,38 % | 650, 550, 100, 15,385 |
| 1000 J, B, 40 kPa | Q₁ 1240, Q₂ 920, W 320, η 25,81 % | 1240, 920, 320, 25,806 |
| 200 J, B, 180 kPa | Q₁ 230, Q₂ 222, W 8, η 3,48 % | 230, 222, 8, 3,478 |

**Animaatio, kuvaaja ja lukemat.** Tilapiste (1 l, 200 kPa) lasketussa kohdassa (372,9; 79,2). Palkki Q₁ = 650 J on 126,9 px, kuvassa sama. Pinta-alat = W_k ja W. Lämpönuolet: levystä kaasuun ylös, kaasusta veteen alas, oikein. Männän korkeus vastaa V:tä. Liu'un muutos palauttaa alkutilaan. Kaksi eroa tekstiin, ks. Havainnot. Kuvat 1280 ja 360 px katsottu.

**Tekstit ja kokeet.** Kokeet 1 ja 2 ajettu sivun painikkeilla: ΔV 1,00/1,50/2,00 l, ΔU 300/450/600 J; A 500/500/0/0, B 650/550/100/15,4 %. Ennen lämmitystä ja kesken kierroksen rivi ei kirjaudu (oikein). Ennusteiden 1 ja 2 palautteet, kysymysten 400 J ja 100 J sekä johtopäätöksen luvut täsmäävät. Johtopäätöksen viimeinen virke on väärin.

**Todiste ja aineisto.** "Luvut ovat simulaation mallin arvoja" sanotaan. Yleinen johtopäätös vedetään kuitenkin kahdesta mallikierroksesta, ks. Havainnot.

### fy3-14 Lämpötasapaino olomuodon muuttuessa

**Malli.** Eristetty astia, Q_v = c_v m_v T_v, Q_lämm = c_j m_j(0 − T_j), Q_sul = s m_j (4190, 2100, 334 000). Neljä tapausta: kaikki sulaa; jäätä jää 0 °C:ssa; osa vedestä jäätyy 0 °C:ssa; kaikki jäätyy (T < 0 °C).
Lämpö q kasvaa eksponentiaalisesti (τ = 1,8 s, 8 s, sanottu havainnollistukseksi). Tila lasketaan q:sta, joten lopputila ei riipu askeleesta eikä nopeudesta.

**Omat laskut.**

| tila (m_v/T_v/m_j/T_j) | oma lasku | simState |
|---|---|---|
| 0,30/20/0,10/0 | jäätä 100 − 25140/334 = 24,73 g, 0 °C | 24,73 g, 0 |
| 0,30/40/0,10/0 | (50280 − 33400)/1676 = 10,07 °C | 10,072 |
| 0,10/0/0,50/−40 | (33400 − 42000)/(2100·0,6) = −6,825 °C | −6,825; 600 g |
| 0,50/80/0,05/0 | (167600 − 16700)/2304,5 = 65,48 °C | 65,481 |
| 0,10/20/0,50/−20 | jäätyy (21000 − 8380)/334 = 37,78 g → 537,8 g | 537,78 g, 0 °C |

**Animaatio, kuvaaja ja lukemat.** Energia säilyy kesken ajon (Nopeus 0,5: q = 7399,8 J, veden luovuttama 7399,8, jään saama 7399,8; Nopeus 2: 20522,9 kaikissa). Palkit mittakaavassa (33,4 kJ asteikolla 50: y = 147, kuvassa sama). Lämpönuolet vedestä jään alapintaan, oikein. Liu'un muutos nostaa jään pois. Kolme eroa, ks. Havainnot. Kuvat 1280 ja 360 px katsottu.

**Tekstit ja kokeet.** Kokeet 1 ja 2 ajettu sivun painikkeilla: 10/20/40 °C → 62,4/24,7/0 g ja 0/0/10,1 °C; raja 26,5 °C (0,268 g) ja 27,0 °C (0,322 °C); koe 2: 5,91 ja 18,5 g, ero 12,6 g. Ennusteiden, kysymysten, vääriä vastauksia koskevien palautteiden (239 ja 53) ja johtopäätöksen luvut täsmäävät. Tarkistus 3: 40,06 °C, simulaatio 40,057. Lukitukset sallivat mittaukset.

**Todiste ja aineisto.** kunnossa. "Mallin arvot", "eivät mittauksia" ja oikean kalorimetrin ero sanotaan.

## Ehdotukset (tekstit opettajan hyväksyttäviksi)

**fy3-5, avoin tehtävä: Huonetta kylmempi kaasu** (ajettu)

> Kaasu on aluksi huoneenlämpöistä, 293 K. Etsi simulaatiolla tapa saada kaasu selvästi huonetta kylmemmäksi, vaikka mikään simulaatiossa ei ole huonetta kylmempää. Saat vaihtaa seiniä ja männän nopeutta milloin haluat. Kirjoita vaiheet, lue lopusta W, Q, ΔU ja T ja selitä yhtälöllä ΔU = Q + W, mihin energia joutui. Mitä yhteistä tällä on venttiilistä purkautuvan ilman kanssa, ja mitä malli jättää pois?

*Mallivastaus.* Valitse johtavat seinät ja hidas mäntä, paina *Alusta* ja *Työnnä mäntää*. Kun mäntä on pysähtynyt, odota, kunnes T = 293 K. Silloin W = +12,4 J, Q = −12,4 J ja ΔU ≈ 0. Vaihda seinät eristetyiksi ja paina *Vedä ulos*. Lopussa V = 100 %, W on lähellä nollaa, Q = −12,4 J, ΔU on noin −12…−10 J ja T noin 260 K, yli 25 K huonetta kylmempi. Vedon aikana kaasu teki mäntään työtä. Lämpöä ei tullut tilalle, joten sisäenergia pieneni. Seinien läpi lähtenyt lämpö on huoneessa, ja vedon työ siirtyi männälle: energia ei kadonnut. Myös venttiilistä purkautuva ilma laajenee, tekee työtä ja jäähtyy. Malli jättää pois kitkan, virtauksen ja lämmön siirtymisen oikean seinän läpi.

*Ajettu:* lopputila riippuu odotusajasta; yhdeksässä ajossa T oli 259–266 K. Ihannearvo on 293 · (3/4)^0,4 = 261 K.

**fy3-8, avoin tehtävä: Kaksi sauvaa, sama piteneminen** (ajettu)

> Vanhoissa heilurikelloissa käytettiin kahta metallia, jotta heilurin pituus ei muuttuisi lämpötilan mukana. Etsi simulaatiolla terässauvan ja alumiinisauvan alkupituudet, joilla sauvat pitenevät yhtä paljon, kun lämpötila nousee 20 °C:sta 70 °C:seen. Kirjaa kummankin Δl. Ennusta sitten, ovatko muutokset yhtä suuret myös −30 °C:ssa, ja tarkista. Mikä ehto alkupituuksien on täytettävä, ja miksi lämpötila ei vaikuta siihen? Mikä mallin oletus tähän tarvitaan?

*Mallivastaus.* Esimerkiksi teräs l₀ = 23 m ja alumiini l₀ = 12 m pitenevät 70 °C:ssa kumpikin 13,8 mm. Lämpötilassa −30 °C kumpikin lyhenee 13,8 mm. Muutokset ovat yhtä suuret, kun α₁l₁ΔT = α₂l₂ΔT. Sama ΔT supistuu pois, joten ehto on α₁l₁ = α₂l₂ eli l₁/l₂ = α₂/α₁ = 23/12 ≈ 1,9. Terässauvan on oltava noin 1,9 kertaa niin pitkä kuin alumiinisauvan. Päättely toimii, koska malli pitää kertoimet α vakioina. Oikeilla metalleilla α muuttuu hieman lämpötilan mukana, joten muutokset ovat yhtä suuret vain likimain. Jos sauvat kiinnitetään niin, että toinen pidentää heiluria ja toinen lyhentää sitä yhtä paljon, heilurin pituus ei muutu.

*Miksi juuri tähän:* korjaa sen, ettei ainetta nyt vaihdeta missään tehtävässä.

**fy3-11, avoin tehtävä: Miten hyötysuhdetta voi parantaa?** (laskettu ja ajettu)

> Valitse *jäähdytä ensin* ja Q = 500 J. Aja kierros, kun p₂ on 160 kPa, 100 kPa ja 40 kPa, ja kirjaa Q₁, Q₂, W ja η. Miten hyötysuhde riippuu paineesta p₂? Kuinka kylmää kaasu on alhaalla (V = 1,0 l) paineessa 40 kPa, jos sen lämpötila on alkutilassa 300 K? Mikä mallissa on epärealistista?

*Mallivastaus.* p₂ = 160 kPa: Q₁ = 560 J, Q₂ = 520 J, W = 40 J, η = 7,1 %. p₂ = 100 kPa: 650 J, 550 J, 100 J ja 15 %. p₂ = 40 kPa: 740 J, 580 J, 160 J ja 22 %. Mitä pienempi p₂ on, sitä pienemmällä työllä mäntä palaa ja sitä suurempi hyötysuhde on. Kylmään veteen siirtyy silti aina lämpöä. Samassa tilavuudessa paine on verrannollinen kelvinlämpötilaan, joten T = 300 K · 40/200 = 60 K. Vesi ei ole nestettä näin kylmänä, joten hyötysuhdetta 22 % ei tällä kierroksella saa vedellä jäähdyttäen. Hyötysuhdetta rajoittaa se, kuinka kylmää jäähdytystä on tarjolla.

*Miksi juuri tähän:* p₂-liukua ei käytetä missään kokeessa, ja tehtävä oikoo samalla P0-tekstin käsitystä hyötysuhteesta.

**fy3-14, avoin tehtävä: Milloin kaikki vesi jäätyy?** (ajettu)

> Aseta vettä 0,10 kg (0 °C) ja jäätä 0,50 kg. Muuta vain jään alkulämpötilaa. Miten jään määrä muuttuu, kun jää on alussa −10 °C ja −20 °C? Etsi kaksi peräkkäistä lämpötilaa, joiden välissä kaikki vesi jäätyy, ja laske raja. Miksi oikeassa kokeessa raja olisi eri?

*Mallivastaus.* −10 °C: jäätä on lopussa 531 g, −20 °C: 563 g, ja lopputila on 0 °C. Jäätä tulee lisää, koska vesi luovuttaa lämpöä jäätymällä ja tämä lämpö lämmittää kylmän jään. −31 °C: 597 g ja 0,0 °C; −32 °C: 600 g ja −0,2 °C. Raja: c_j m_j ΔT_j = s m_v, joten ΔT_j = 334 000 · 0,10/(2100 · 0,50) K ≈ 31,8 K eli jää on alussa noin −32 °C. Oikeassa kokeessa astia ja huoneilma luovuttavat lämpöä jäälle, joten vettä jäätyy vähemmän ja jään pitäisi olla vielä kylmempää.

*Miksi juuri tähän:* simulaatiossa on tapaukset, joissa vesi jäätyy, mutta mikään koe ei käytä niitä.

**fy3-10, aineiston analyysi: Miksi lukema heiluu?** (lukijan ajo, satunnaiset luvut)

> Aseta T = 300 K ja V = 100 %. Valitse N = 20, paina *Nollaa mittaus*, odota 2 s:n keskiarvo ja kirjoita paine vihkoon. Toista kahdeksan kertaa. Tee sama, kun N = 200. Laske kummallekin keskiarvo ja vaihteluväli (suurin miinus pienin) prosentteina keskiarvosta. Kummassa kaasussa paine heiluu suhteellisesti enemmän, ja miksi pullon ilman paine ei heilu huomattavasti?

*Mallivastaus.* N = 20: 0,21; 0,21; 0,19; 0,21; 0,20; 0,19; 0,20; 0,20. Keskiarvo on 0,20 ja vaihteluväli 0,02 eli noin 10 %. N = 200: 2,00; 1,98; 2,06; 1,93; 2,04; 2,00; 2,01; 1,99. Keskiarvo on 2,00 ja vaihteluväli 0,13 eli noin 7 %. Kun hiukkasia on vähän, osumia on vähän (noin 20 sekunnissa, 200 hiukkasella noin 190), joten yksittäinen osuma näkyy keskiarvossa. Suuri hiukkasmäärä tasoittaa vaihtelun. Litran pullossa on noin 2,5 · 10²² hiukkasta, joten heilunta on aivan liian pientä mitattavaksi. Omat lukusi ovat erilaiset, koska vaihtelu on satunnaista. Luvut ovat simulaation tuloksia, eivät mittauksia oikeasta kaasusta.

*Varaus:* pitkän sarjan hajonnat ovat 5,2 % ja 1,6 %, mutta kahdeksan lukeman sarjassa ero voi jäädä pieneksi, ja N = 20:n lukema näkyy vain kahdella desimaalilla.

**fy3-3, aineiston analyysi: Kuinka paljon yhteen lukemaan voi luottaa?** (lukijan ajo, satunnaiset luvut; vaihtoehto fy3-10:n tehtävälle, molempia ei tarvita)

> Aseta tilavuudeksi 1,0 dm³ ja lämpötilaksi 300 K. Lue mitattu paine kahdeksan kertaa ja odota lukemien välillä vähintään kaksi sekuntia. Kirjoita lukemat vihkoon. Tee sama lämpötilassa 600 K. a) Laske kummankin sarjan keskiarvo. b) Kuinka monikertaiseksi paine kasvaa keskiarvojen mukaan? c) Mikä on pienin ja suurin suhde, jonka voisit saada, jos ottaisit kummastakin sarjasta vain yhden lukeman? d) Miksi keskiarvo on parempi perustelu kuin yksi lukema?

*Mallivastaus.* 300 K: 104, 94, 96, 94, 107, 104, 96, 105. 600 K: 208, 200, 189, 191, 194, 193, 198, 204. Omat lukusi ovat hieman erilaiset. a) Keskiarvot ovat 800/8 = 100 ja 1577/8 ≈ 197. b) 197/100 ≈ 1,97, eli paine noin kaksinkertaistuu, kun kelvinlämpötila kaksinkertaistuu. c) Pienin suhde on 189/107 ≈ 1,77 ja suurin 208/94 ≈ 2,21. d) Paine lasketaan törmäyksistä 1,5 sekunnin ajalta, ja törmäysten määrä vaihtelee sattumalta. Keskiarvossa satunnaiset poikkeamat ylös ja alas kumoavat toisiaan, joten se on lähempänä mallin teoria-arvoa. Lukemat ovat simulaation tuloksia, eivät mittauksia oikeasta kaasusta.

Muihin (fy3-1, fy3-2, fy3-4, fy3-6, fy3-7, fy3-9): ei ehdotusta.
