# FY1–FY8:n simulaatiot: ongelma, korjaus, perustelu, testit, jäljelle jäävä

Koottu kurssien raporteista (tässä hakemistossa `FYn*.md`, lisäksi `../2026-12-25-korjauslista/selain.md`), haara `claude/juna-110`. Sarake ”Testit” kertoo, mitä kurssin raportti sanoo; yhteisajon tulos on alla. Jos raportti ei kerro, onko ehdotus toteutettu, tila on päätelty koodista tai merkitty avoimeksi.

Merkinnät: ”checks.txt: sims ok” on luvun `review/checks.txt`:n kirjaus, ei uusi ajo. ”Toteutus: git/teksti” = tarkistettu tiedostoista. Simulaatiota ei ole luvuissa fy3-12, -13, -15, -16, fy4-15, -16 eikä fy8-15.

Koskee kaikkia: selaintestaus 110.10 (`selain.md`) ajoi suomenkieliset simulaatiosivut (ääriarvot, reset, NaN, näppäimistö, kosketus, yksi itse laskettu arvo simulaatiota kohti). Puhelimen pienet nimiöt ja canvasin tekstivastine ovat siellä avoimia. Yhteiset lisät (CSV-vienti, demotila, kirjaston haku) on kuvattu tiedostossa `yhteiset.md`. Kosketusta ei kokeiltu oikealla laitteella.

## Yhteisajo yhdistetyssä haarassa

Muuttuneiden simulaatioiden `test_sims.py` kolmella kielellä yhdistetyssä haarassa (2026-12-26): 0 FAIL. 97 esikatselukuvaa ajan tasalla (`sim_esikatselu.py check`). Ei kokeiltu oikealla puhelimella eikä opiskelijoilla.

## FY1

| Simulaatio | Ongelma | Korjaus | Perustelu | Testit | Jäljelle jäävä |
|---|---|---|---|---|---|
| fy1-1 | P1: 360 px:llä valitun kohteen nimi puuttui kuvasta. P2: koetaulukossa eksponentti desimaaleilla (−10,0). | Lähimmän kohteen nimeä ei enää karsita. Palautteiden alut uusittu (B 1040). | Lukema nimesi toisen kohteen kuin kuva. | tests/sims/fy1-1.json: kaatui vanhalla, läpi uudella (kieliversiot). | P2: eksponentin desimaalit (inquiry.json ei saanut "decimals": 0 -kenttää). 320 px: avattuna vierii enintään 24 px (selain.md). |
| fy1-2 | P1: Voyager katosi päivää vaihdettaessa; otsikko 10^6,00 ja lukema 0 km; käyttöohjeen vieritys vaatii ensin napsautuksen. P2: tekstin tarkempia lukuja ei näy. | Näkymä seuraa luotainta; otsikko d < 10^6 km (3 kieltä). Valon kulkuaikaa ei kutsuta yksiköksi (B 1053). | Kohde katosi mittaushetkellä; samalla merkillä kaksi arvoa. | tests/sims/fy1-2.json: otsikkotesti läpi (vanha kaatui). Näkymän seuranta: testi lisätty, ajotulosta ei raportoitu. | Käyttöohjeen napsautuslause; vAU-sarakkeen ja Voyager-lukeman desimaali. Päivämääräkentässä ei näkyvää kohdistusrengasta. |
| fy1-3 | P1: T-viiva kulki t̄-tunnuksen läpi. P2: toistojen määrä "1,00"; lukema t̄ − T = −0,000 s. | T-viiva alkaa t̄-rivin alta ja näkyy keskiarvoviivan päällä; n kokonaislukuna (vary_decimals 0); erotussarake 3 desimaalia (B 1061). | Viivojen yhtyminen on kokeen 1 tulos ja sen pitää näkyä. | tests/sims/fy1-3.json: ensimmäinen korjaus läpi (vanha kaatui). Toisen erän testin ajotulosta ei raportoitu. | −0,000 (sim.js käyttää yhä samaa etumerkkiä). Ehdotettua avointa tehtävää ei ole B 1038:n listalla. |
| fy1-4 | Ei vikoja. Tarkistettu: d kuudessa tilassa omalla pienimmän neliösumman laskulla, kolme koetta, pisteiden pikselipaikat. | Ei mallikorjausta. Vain tekstimuutos: "kirjaa simulaation lukemat" (B 1040). | B 1040: simulaation lukemia ei kutsuta mittauksiksi. | Lukijan ajo; 30 väitettä testitiedostossa. Muutoksen jälkeistä ajoa ei raportoitu. | tests/sims/fy1-4.json:80:n selitteessä väärä luku 0,285 (ei näy opiskelijalle). |
| fy1-5 | P2: merkillä Δs kaksi arvoa lukemissa (16,0 m ja kulmakolmion 8,0 m). | Ehdotettua sanamuotoa "Kulmakolmio 2 s…6 s" ei ole tehty. Palautteiden alut ja johtopäätöksen tehtävänanto uusittu (B 1040, B 1061, B 1069). | Koe 2 pyytää kirjaamaan Δs:n hetkellä 8 s. | Lukijan omat laskut ja kokeiden 1–2 ajo; korjaukselle ei testiä. | Δs-lukema (opettajan teksti, 3 kieltä). Auton ja kuvaajan pikselipaikkoja ei testata automaattisesti. |
| fy1-6 | P1: tyhjiössä A:n viiva jäi B:n alle. P2: lesson.md:43 kutsuu mallin tulosta koetulokseksi. Oranssin "A":n kontrasti 2,86. | A leveämpänä B:n alle, isommat pisteet; "A" #b35400 (B 1037); avoin-1 lisätty (B 1038). | Kokeiden päähavainto: A ja B kulkevat samaa suoraa. | tests/sims/fy1-6.json: läpi (vanha kaatui). Kontrasti mitattu 4,81 (3 kieltä, 1280 ja 360 px). | lesson.md:43:n lause; nimi "Nopeus (toisto)". Koe 3:n Alkutila lukitsee t = 4 s, vaikka avoin-1 pyytää puolen sekunnin välein. |

## FY2

| Simulaatio | Ongelma | Korjaus | Perustelu | Testit | Jäljelle jäävä |
|---|---|---|---|---|---|
| fy2-1 | P0 (pieni): energian summa vaihteli 1 J kesken ajon (h₀ 1 ja 3 m). | Summa lasketaan mgh₀:sta, osat summautuvat siihen. Energiavärit ja lämpöalueen viivoitus (B 1039); avoin-1 (B 1038). | Luku opettaa, että summa säilyy. | tests/sims/fy2-1.json; test_sims.py PASS 3 kielellä (vanha koodi: 6 virhettä). Värimuutosten jälkeistä ajoa ei erikseen mainita. | Sim-raportti ei kirjaa avointa vikaa. |
| fy2-2 | P0 (pieni): "10 kertaa enemmän/vähemmän" ei ollut tasan ×10 kohteen valinnan jälkeen. | setL(L ± 1). | Luvun ydin: yksi askel on kymmenkertainen. | tests/sims/fy2-2.json; PASS 3 kielellä. Vanha testi odotti virheellistä arvoa ja päivitettiin. | Epävarma: ohjeen vastaisesti valittu pieni energia kirjautuu "0,00 EJ". 320 px: avattuna vierii enintään 24 px. |
| fy2-3 | Ei vikoja. Tarkistettu: E = Pt neljässä tilassa, kuvaajan pikselipaikat, molemmat kokeet, ennusteen vastaukset. | Vain tekstit: "simulaation lukemat" (B 1040), kokeen 1 ohjeen taivutus (B 1057), johtopäätöksen tehtävänanto (B 1069). | Simulaation lukemat ovat mallin arvoja. | Lukijan ajo; tekstimuutosten jälkeistä ajoa ei sim-raportissa. | Epävarma: puhelimella nimiölaatikot 3–7 px päällekkäin, kirjaimet eivät kosketa. 320 px: enintään 24 px vieritys. |
| fy2-4 | P1: 360 px:llä kokeen sisällä P_o-nimiö meni laitteen laatikon päälle. | Leveä nimiö nousee laatikon yläpuolelle. "Simulaation lukemat" (B 1040). | Nimiö on kokeen lähtöarvo. | tests/sims/fy2-4.json (229 px); PASS 3 kielellä; kuvapari. | Epävarma: kaksi nimiölaatikkoa 46 × 6 px päällekkäin. 320 px: enintään 24 px vieritys. |
| fy2-8 | P1: Alkutila ei palauttanut lämpötilaa. P2: annettuja lämpötiloja ei kerrottu kokeessa eikä sitä, ettei molekyylimäärä ole mittakaavassa. | Alkutila aloittaa +15 °C:sta; uusi kokeen johdanto ja mallilaatikon lause (B 1046, 3 kieltä). | Suunta näkyi päinvastaisena; annettu arvo ei voi vahvistaa ennustetta. | tests/sims/fy2-8.json; PASS 3 kielellä. Teksteille ei testiä. | Sim-raportti ei kirjaa avointa vikaa. 320 px: avattuna vierii enintään 24 px. |
## FY3

| Simulaatio | Ongelma | Korjaus | Perustelu | Testit | Jäljelle jäävä |
|---|---|---|---|---|---|
| fy3-1 | P1: painonuolesta näkyi alle noin 95 N:n painoilla vain kärki. P2: taulukon pyöristys antoi G/m = 9,80. | Tehty: nuoleen varsi; taulukkoon yksi desimaali. Kuva hyväksytty (B 1052). | Nuoli näytti merkiltä; oppilaan suhde erosi mallivastauksesta. | Uusi testi (varsi ≥ puolet); checks.txt: sims ok muutoksen jälkeen. | Pienet nimiöt puhelimella (selain.md, UX-02; pienin fy3-1). |
| fy3-2 | P0: säätimen muutos ei nollannut vetoa, "tehty työ" väärä. P2: F = 0 liikutti laatikkoa; pienen voiman nuolen kärki laatikon sisään. | Tehty: veto nollautuu; F = 0 laatikko paikallaan; kärki enintään puolet nuolesta. Sana "mittauksiisi" vaihdettu. | Lukema väitti tehdyksi työtä, jota ei ollut tehty. | Testejä lisätty; checks.txt (sims ok) on kirjattu ennen muutosta, ajoa sen jälkeen ei näy. | Ei muuta havaintoa. |
| fy3-3 | P2: teoria-arvoa kutsuttiin kokeen tulokseksi. Mitattu paine voi jäädä noin 1 % alle (selain.md). | Osin: palautteet alkavat "Mallissa käy juuri näin" (B 1040), perusteena yhä teoria-arvo. Painetta ei korjattu. | Kaava ei voi todistaa itseään. | checks.txt: sims ok (simulaatiota ei muutettu). | Ehdotettu lause törmäyksistä lasketusta paineesta toisessa palautteessa; noin 1 %:n alijäämä; Käyttöohje puuttuu. |
| fy3-4 | P2: kaavalukemia kutsuttiin mittauksiksi; kPa-pyöristys hylkäsi oikean vastauksen; nuolen pituus ei mittakaavassa eikä sitä kerrota. | Tehty: sanamuoto (B 1040) ja yksi desimaali. Nuolilausetta ei lisätty käyttöohjeeseen. | Simuloitu erotettava mitatusta; oikea vastaus kelpaa. | checks.txt: sims ok (sim.js:ää ei näissä korjauksissa muutettu). | Lause "nuolten pituus ei ole mittakaavassa". |
| fy3-5 | P0 (teksti): 330/329 K:n eron syy väärä. P1: ΔT pyöristyi väärin. P2: kaavasta v_x' = 2u − v_x puuttuu suunta; "mittaus"-sanat. Vihreän tekstin kontrasti. | Tehty: mäntäselitys, ΔT yksi desimaali, "simulaation lukemat", vihreä #237a34 (B 1037). Kaavaa ei muutettu. | Ero johtuu männän nopeudesta, ei vain hiukkasmäärästä. | Uusi ΔT-testi; checks.txt (sims ok) kirjattu ennen muutosta, ajoa sen jälkeen ei näy. | Kaavan 2u − v_x suuntaongelma. Epävarma: nopean työnnön työ vaihtelee alkutilan mukaan, ei kirjattu viaksi. |
| fy3-6 | Ei vikoja. Tarkistettu: T ja Q kolmessa tilassa energiataseesta, lämpenevä ja jäähtyvä tapaus, kokeet ja mallivastaukset. | Ei simulaatiokorjausta; palautteiden sanamuoto (B 1040). | Lukemat vastasivat omia laskuja. | checks.txt: sims ok. | Kuvaajan pisteen paikkaa ja koetaulukon arvoja ei testata. |
| fy3-7 | P1: käyttöohje ei kerro liukujen lukittumista. P2: "mittaus" ja kehäpäätelmä; mäntä ei liiku kuvassa. | Osin: mäntälause mallilaatikkoon (päätös), "simulaation lukemat". Käyttöohje ennallaan. | Harmaa liuku näyttää rikkinäiseltä; kuva näytti jäykältä astialta. | checks.txt: sims ok (sim.js:ää ei näissä korjauksissa muutettu). | Uusi käyttöohje; lause "ratkaisevaa on, että selitys ennustaa..." on yhä tekstissä. |
| fy3-8 | P1: taulukko antoi Δl:n metreinä ja suhteen lukuna, lukemat mm ja %. P2: ainetta ei vaihdeta missään tehtävässä. | Tehty: taulukkoon mm ja %; avoin tehtävä kahdesta metallista (B 1038). | Sama tulos näytti eri tulokselta. | Testi päivitetty; checks.txt (sims ok) kirjattu ennen sim.js-muutosta, ajoa sen jälkeen ei näy. | Ei muuta havaintoa. |
| fy3-9 | P1: ohjeen mukaan Tallenna mittaus lisää vain pisteen kuvaajaan, vaikka lisää myös rivin simulaation taulukkoon. | Ei tehty (teksti ennallaan); vain palautteiden sanamuoto (B 1040). | Oppilaalla on kaksi taulukkoa, ohje kertoo yhdestä. | checks.txt: sims ok. | Ohjelause. Epävarma: 360 px:llä taulukon viimeinen otsikko leikkautuu (vierii). |
| fy3-10 | P2: simulaation lukemalla kumottiin väite, vaikka mallin hiukkaset eivät törmää. | Osin: "mittaus" → "simulaation lukemat" (B 1040). Ehdotettua varaumaa (simulaatio ei yksin kumoa) ei lisätty. | Mallin oletus esitettiin kokeen tuloksena. | checks.txt: sims ok (simulaatiota ei muutettu). | Varaumalause. |
| fy3-11 | P0 (teksti): väite todellisen koneen hyötysuhteesta. P1: sinisellä kaksi merkitystä; kuvassa yksi punnus. P2: yleistys kahdesta mallikierroksesta. | Tehty: hyötysuhdeteksti, kaksi punnusta, avoin tehtävä; kuvan W → W_k. Ei tehty: värit, käyttöohje, yleistyslause. | η = 3,5–26 % mallissa, voimalaitoksessa noin 40 %. | Uusi punnustesti; checks.txt: sims ok muutoksen jälkeen. | Siniset (työ kaasuun / Q₂) ja ohje; "Toistuvasti toimiva kone..." -päätelmä. |
| fy3-14 | P0: kuva "jää: ei jäljellä", lukema 0,3 g. P1: vedenpinta nousi jo ennen sekoitusta; jään palkin luku väärällä korkeudella. | Tehty: kuva ja lukema samat, vedenpinta ja palkin luku korjattu. Kuvat hyväksytty (B 1052). | Kuva antoi väärän rajalämpötilan ja väärän vesimäärän. | Uudet testit; checks.txt: sims ok muutoksen jälkeen. | Ei muuta havaintoa. |

## FY4

| Simulaatio | Ongelma | Korjaus | Perustelu | Testit | Jäljelle jäävä |
|---|---|---|---|---|---|
| fy4-1 | P2: käyttöohje puhui radan pisteistä, radalla on pystyviivat. | Tehty: ohjeteksti. Lukemat täsmäsivät viidessä tilassa. | Oppilas etsi merkkiä, jota ei ole. | checks.txt: sims ok; raportin mukaan test_sims läpi muutetuille. | Ei muuta havaintoa. |
| fy4-2 | Ei löytynyt vikaa: x ja v viidessä tilassa, tangentti, pinta-ala, nuolet, tekstien luvut. | Myöhempi korjaus: nopeusnuoli siirtyy, ettei mene kuvan yli (B 973). | Nuolen pituus säilyy. | checks.txt: sims ok. | Valinnan nimi "Nopeus (toisto)" poikkeaa muista (tiedoksi). |
| fy4-3 | P1: taulukossa koodiavaimet, t:llä kaksi merkitystä, akseli loppui kesken, nuoli leikkautui. P2: s:n pyöristys, nuoli ei verrannollinen. | Kaikki tehty; kuvat ja tekstit hyväksytty (B 1054). | Taulukko, kuvaaja ja lukema olivat ristiriidassa. | Uudet testit; test_sims läpi (raportti). | Ei muuta havaintoa. |
| fy4-4 | P2: a-nuolen vähimmäispituus vääristi vertailua; "normaali"-tahtia ei kerrottu hidastukseksi. | Tehty: nuolen mittakaava ja ohjeteksti. | Kokeen 1 idea on kaksinkertainen kiihtyvyys. | Testit; test_sims läpi (raportti). | Ei muuta havaintoa. |
| fy4-5 | P2: ajo ei päättynyt, nuoli ja jään liike eivät enää vastanneet lukemaa. | Tehty: ajo pysähtyy, kun v = 12 m/s (päätös). | Kuva näytti tasaista liikettä, vaikka a = 5 m/s². | Testi muutettu päätöksen mukaan; test_sims läpi (raportti). | Ei muuta havaintoa. |
| fy4-6 | Liukumatka riippui laatikon koosta. P1: nuoli ulos kuvasta. P2: nuoli katkesi, selite, syykuvio, tahti, liian vahva aineistoväite. | Kaikki tehty; lisäksi avoin tehtävä (B 1038). Selite lyhennetty ehdotuksesta. | Loppunopeus riippui massasta ja näytön leveydestä. | Uudet testit; test_sims ja test_inquiry läpi (raportti). | Avoimen tehtävän kriteerit tekijän kirjoittamia (hyväksytty B 1054). |
| fy4-7 | P1: ohje "Oikealla", pylväät ovat leveällä ylhäällä. P2: s:n määritelmä väärä paluussa; tahti. Energiavärit ja oranssi teksti. | Kaikki tehty (B 1032, B 1039). | Määritelmä antoi paluussa väärän h:n. | checks.txt: sims ok; test_sims läpi (raportti). | Ei muuta havaintoa. |
| fy4-8 | Suoralla radalla E_mek muuttui ilman vastusta. Energiavärit, oranssi teksti. Korkeusasteikolta puuttuvat viivat 10, 15 ja 20 m. | Tehty: rata tarkasti, värit. Asteikkoviivoja ei korjattu (sim.js:147: lab() poistaa viivan). | Energian säilyminen rikkoutui jopa 40 J. | Testi (selain.md), todettu kaatuvan vanhalla koodilla; test_sims läpi. | Asteikon viivat 10–20 m. |
| fy4-9 | P1: puhelimella nopeusnuoli meni kuvan yli kimmahduksessa. Tiedossa: F-nuoli kärryn sisään; kaksi eri aikaa t. | Tehty: nuolen mittakaava. Kahta tiedossa olevaa ei korjattu. | Suunnan kääntyminen ei näkynyt. | Testit; test_sims läpi (raportti). | F-nuoli ja kaksi t:tä. |
| fy4-10 | Ei uutta vikaa: viisi törmäystilaa, energia ja liikemäärä säilyvät. Energialajien värit poikkesivat. | Värit tehty (B 1039). | Sama energialaji samalla värillä. | checks.txt: sims ok. | F₁- ja F₂-nuolet kappaleen yli (kysytty opettajalta); tahdin hidastusta ei kerrota. |
| fy4-11 | Ei uutta vikaa: 14 tilaa täsmäsi. Tiedossa: vähimmäispituus tekee lumen ja jään a-nuolet yhtä pitkiksi. | Simulaatiota ei korjattu; tekstien sanamuotoja (B 1040). | Lukemat ja käyrä vastasivat omia laskuja. | checks.txt: sims ok. | Lumen ja jään a-nuolet yhtä pitkät; painikkeessa "Jatka". |
| fy4-12 | P2: "kohtaamisia" laskettiin pisimmälle käydystä hetkestä eikä rivin hetkestä. | Tehty; pyöräilijän nopeusnuoli siirretty pään yläpuolelle (B 917). | Sama hetki antoi kaksi eri lukua. | Testi; test_sims läpi (raportti). | Ei muuta havaintoa. |
| fy4-13 | Simulaatioraportissa ei vikaa (10 tilaa). Myöhemmin: ΣF₁ ja ΣF₂ paljastivat vastauksen; a-nuolen kirjain. | Tehty (B 917, B 978). Kuva hyväksytty (B 1093). | Lukema näytti vastauksen ennen laskemista. | checks.txt: sims ok. | Kuva hyväksytty (B 1093); FY4.md kirjaa odottavaksi 7-4:n tekstivastineen); tahdin hidastusta ei kerrota. |
| fy4-14 | P1: a- ja v-nuoli katkesivat ilman merkkiä. Pää edellä avattu varjo: ei turvallisuushuomiota. | Nuolet tehty pienemmällä mittakaavalla. Turvallisuustekstiä ei muutettu. | Koe 2 pyytää seuraamaan juuri näitä nuolia. | Testit; test_sims läpi (raportti). | Turvallisuusteksti (opettaja); painikkeessa "Jatka"; tahti 4 × todellinen, ei kerrota. |
| fy4-17 | P0: nesteen vastus vaikutti nesteen yläpuolella. P1: F_v puuttui lukemista. P2: ohje ei vastannut lukemia. Voimanuolet pieniä. | Tehty: P0, F_v, ohje. Nuolet: vaihtoehto C, hyväksytty (B 1093). | Ilmassa ΣF oli −15,7 N, oikea −6,38 N. | P0-testi kaatuu vanhalla koodilla, test_sims läpi (raportti); checks.txt: sims ok. | Nuolet (opettaja); painikkeessa "Jatka"; tahdin hidastusta ei kerrota. |
## FY5

Lähteet: FY5.md (lukija ajoi vähintään kolme tilaa simulaatiota kohti; "Korjattu"-osan uudet väitteet kaatuvat vanhalla ja läpäisevät uudella koodilla), selain.md, korjauslista. Lukujen katselmointeja ei FY5.md:n mukaan ajettu. Palautteiden sanamuoto "Mallissa käy toisin / juuri näin" (B 1040) tehtiin kaikkiin FY5-lukuihin.

| Simulaatio | Ongelma | Korjaus | Perustelu | Testit | Jäljelle jäävä |
|---|---|---|---|---|---|
| fy5-1 | P1: suurennuspainike peitti otsikon "Yritykset". P2: mallin sääntö esitettiin havaintona mutterista. | Otsikko siirretty; lause "Mallin mutteri vaatii siis tietyn momentin…" | Otsikko oli osin peitossa; simulaatio ei todista oikeasta mutterista. | Nimiöt eivät leikkaa painiketta. | Ei raportoitua avointa kohtaa. |
| fy5-2 | P1: ohjeen lupaama punainen pallo ei näkynyt koskaan. P2: pyöristettyjen momenttien summa ei aina 0. | Viiva ja pallo piirretään myös kaatuneena; lisätty lause pyöristyksestä. | Opiskelija etsi merkkiä, jota ei ollut; ±1 Nm saattoi näyttää rikkovan tasapainoehdon. | x_pp-nimiö kaatuneessa tilassa. | Ei raportoitua avointa kohtaa. |
| fy5-3 | P1: r = 0,5 m:n nopeusnuoli ei mittakaavassa. P2: \|Δv\| putoaa heti nollaan katkeamisessa. | Nuolen alaraja korjattu; calc-kohtaan selittävä lause. | Koe 2 vertaa nuolten pituuksia (suhde 2). | pituus/v sama säteillä 0,5 ja 1,0 m. | Ei raportoitua avointa kohtaa. |
| fy5-4 | P0: liukuvan auton a_n näytti radan vaatimaa arvoa. P2: 20 m/s:n ja kitkan suunnan tekstit. Lisäksi oranssin tekstin kontrasti. | Nimeksi "radalla tarvittava" (B 1041), arvo yhä v²/r; μ0g calc-kohtaan; tekstit tarkennettu; sävy #a84300 (B 1037). | Lukema rikkoi F = ma:n samassa ruudussa. | Lukema pidon pettäessä ja pitäessä, sarakkeen nimi; kontrasti mitattu 4,66. | FY5.md:n "Ei tehty: B 1037" on vanhentunut (yhdistetty 7d4eb24e2c). "Jatka/Käynnistä"-ero yhä. |
| fy5-5 | Vikaa ei löytynyt: neljä tilaa, nuolten suhteet, kuvaaja, kokeiden 1–2 luvut ja mallin rajat tarkistettu. | Ei simulaatiokorjausta tässä kierroksessa (vain palautesanat). | – | Lukijan omat laskut = simState. | Ei raportoitua avointa kohtaa. |
| fy5-6 | P1: F/m Kuun etäisyydellä yhdellä numerolla; selain: väärä "ylin korkeus" näkymästä poistuvalla radalla. P2: Kokeen 2 F, Maan koko. | Viisi desimaalia alle 0,01; "ylin korkeus –"; kaksi tekstitarkennusta. | 0,003 oli 13 % liian suuri; näytetty korkeus oli leikkauskohta, ei lakipiste. | F/m 0,00270; tests/sims/fy5-6.json. | Tauon jälkeen "Jatka" vain tässä (muissa "Käynnistä"). |
| fy5-7 | P1: lukemarivi vertasi mittausta ja mallia eri hetkillä. P2: ei Alusta-painiketta. | Sama hetki molemmille; Alusta lisätty. | Täydellinenkin sovitus näytti poikkeavan. | Mittaus ja malli samalta hetkeltä; Alusta → t = 0. | Ei raportoitua avointa kohtaa. |
| fy5-8 | P2: Kokeen 3 ratkaisu vetosi kuvaajaan, jota ei synny. Yhteinen: energiavärit vaihtelivat. | Lause muutettu; E_p vihreä (B 1039), myös teoriakuva. | Opiskelija ei voinut tarkistaa väitettä; sama energia, sama väri. | Pikselivärit. | Ei raportoitua avointa kohtaa. |
| fy5-9 | P1: heilurin nuolet katkaistiin 90 px:iin, jousivoiman nuoli irti kappaleesta, n napin alla. Energiavärit. | Uusi mittakaava, F kappaleen pintaan (B 815, B 820), nimiö siirretty, värit; avoin tehtävä lisätty (B 1038). | Ohje lupasi saman mittakaavan; nuolisääntö; jousivakiota ei tutkinut mikään koe. | Sama px/arvo 20° ja 60°; nuoli pinnassa; nimiö; test_inquiry.py. | selain.md: linkki oikeaan heiluritutkimukseen on ehdotus, päätöstä ei raportoitu. |
| fy5-10 | P2: nopeusnuolen tunnus ilman vektoriviivaa. | Tunnus v:n päälle viiva. | Sama merkintä kuin luvun kuvissa (B 790). | labels sisältää \overline{v}. | Huomio (ei vika): "hidas" on 0,25×, muissa 0,5×. |
| fy5-11 | P2: pidempi aalto liikkui nopeammin; θ:n desimaalivirhe kun b/λ ≤ 1; ei Alusta-painiketta. | Vauhti 1,67 cm/s kaikilla λ; Alusta lisätty. | Väliaine määrää nopeuden. | Vauhti λ = 1 ja 3 cm; Alusta → t = 0. | θ:n tiheämpää jakoa ei tehty (37,4° vs. tarkka 37,1°; 54,4° vs. 53,6°). |
| fy5-12 | P2: mittausviiva y = L muuttuu mustaksi, kun solmuviivat näytetään. Δs sama x = ±3, vaikka amplitudi eri (k ≠ 0). | Viivan väriä ei korjattu; Δs:stä lisätty virke Laskennan selitykseen (korjauslista). | Sama viiva näyttää kahdelta; Δs:n itseisarvo ei kerro etumerkkiä. | Δs-virkettä ei ajettu selaimessa (laskettu kaavasta). | Viivan väri (FY5.md: "ei listalla"). |
| fy5-13 | Lukija: ei vikaa. selain.md: suurilla taajuuksilla solmuja näytettiin liian vähän (700 Hz: 26, oikea 36). Ei taukopainiketta. | Solmuluku korjattu; Tauko lisätty. | Väärä lukema; animaation on oltava pysäytettävissä. | tests/sims/fy5-13.json; Tauko pysäyttää, Käynnistä jatkaa. | selain.md:n kysymys 2 (36 solmua, kuvapari): hyväksyntäriviä en löytänyt. |
| fy5-14 | Fysiikkavikaa ei löytynyt (kuusi tilaa). P1: jatkuva animaatio ilman taukoa. | Tauko lisätty. | Sivuston sääntö ja WCAG 2.2.2. | Tauko pysäyttää, Käynnistä jatkaa. | Ei raportoitua avointa kohtaa. |
| fy5-15 | Fysiikkavikaa ei löytynyt (I ja L useassa tilassa). P1: jatkuva animaatio ilman taukoa. | Tauko lisätty. | Sivuston sääntö ja WCAG 2.2.2. | Tauko pysäyttää, Käynnistä jatkaa. | Ei raportoitua avointa kohtaa. |

## FY6

Lähteet: FY6.md (13 mallia oikein; test_sims.py 13/13 PASS ennen korjauksia; korjausten testit: vanha koodi hylätty). Lukuja fy6-7, -15, -16 ei ole simuloitu. Ei tarkistettu: selkosuomi, englanti, ruudunlukija, muut selaimet kuin Chromium. Palautesanat ja mallin arvot -kriteeri muutettiin (B 1043).

| Simulaatio | Ongelma | Korjaus | Perustelu | Testit | Jäljelle jäävä |
|---|---|---|---|---|---|
| fy6-1 | P2: johtopäätös pyysi selittämään "mittausten" avulla mallin omaa ominaisuutta. | "simulaation lukemien avulla"; kriteeri mallin arvoista lisätty. | Malli ei ole riippumaton todiste varauksen säilymisestä. | Laskut = simState; korjaukselle ei erillistä testiä raportoitu. | Ehdotettua kahden virtamittarin tarkistuslausetta mallivastaukseen ei lisätty sellaisenaan. |
| fy6-2 | Simulaatiovikaa ei löytynyt: tilat, kokeiden taulukot, virran suunta, napaisuus, mallivastausten luvut tarkistettu. | Vain palautteiden sanamuodot. | – | Laskut = simState. | Korjauslista: sulake palaa heti alueen ylittyessä; ehdotus nimellisvirran nostamisesta aluetta suuremmaksi. |
| fy6-3 | P1: merkityt pisteet jäivät, kun lanka vaihtui. P2: 8,3 Ω vs. taulukon 8,2 Ω; käyrä näkyi ennen mittauksia. | Pisteet lankakohtaisia; käyrä vasta 3 pisteestä; 8,2 Ω; ohjelause. | Pisteet näyttivät virheellisiltä; käyrä paljasti vastauksen. | tests/sims/fy6-3.json: vanha koodi hylätty. | Selite (lang) ei kerro 3 pisteen ehtoa eikä käyttöohje pisteiden lankakohtaisuutta. |
| fy6-4 | P2: kun I > 0,6 A, kaikkia pistenopeuksia skaalataan, joten nopeus ei vertaudu tilojen välillä. | Ei toteutettu (ehdotettua käyttöohjelausetta ei löydy). | Saman kytkennän haarojen suhde on silti oikea; kokeiden tiloissa ei skaalausta. | Laskut = simState. | Ehdotettu lause: "Hyvin suurilla virroilla kaikkien pisteiden liikettä hidastetaan samassa suhteessa." |
| fy6-5 | P1: kuvan kahden desimaalin virrat rikkoivat näennäisesti virtalain (26 % tiloista). | Kolme desimaalia kuten lukemissa. | Simulaation tarkoitus on näyttää virtalaki. | Kuvan arvo = lukema; vanha koodi hylätty. | Ei raportoitua avointa kohtaa. |
| fy6-6 | P1: kello ja lämpötilat jatkuivat, kun asetus vaihtui. P2: "P₂ ei kasvanut koko ajan". | Muutos nollaa ajan ja energian. Mallivastausta ei muutettu. | Koe 2:n lasit alkoivat eri lämpötiloista. | Aika ja energia 0 muutoksen jälkeen; vanha hylätty. | Mallivastauksen lause P₂:sta (ehdotus: 9,0 W → 5,8 W) yhä ennallaan. |
| fy6-8 | Simulaatiovikaa ei löytynyt: tilat, taulukot, virran suunta, kuvaaja ja sovitus, mallivastausten luvut tarkistettu. | Vain palautteiden sanamuodot ja kriteeri. | – | Laskut = simState. | Ei raportoitua avointa kohtaa. |
| fy6-9 | selain.md: purkautuvalle akulle "η = 0 %". FY6-lukija ei löytänyt muita vikoja. | "η = –"; avoin tehtävä puhelimen latauksesta lisätty (B 1038). | 0 % on väärä; malli toistaa vain toisen luvun alun väitteistä. | tests/sims/fy6-9.json; tehtävän luvut ajettu simulaatiossa. | Korjauslista: 4,2 V:n rajan virke mallin oletuksiin vain ehdotus (lähdettä ei luettu). |
| fy6-10 | P1: pieni voima ilman nuolta; r-akselin nimi peittyi 360 px:llä. P2: kenttäviivojen määrä; varauksen purkautuminen puuttui. | Lyhin nuoli 9; nimi siirretty; purkautumislause (n. 10 nC) ja ohjelause. | Näytti, ettei voimaa ole; näin pieni pallo ei pidä 40 nC:ta. | Nuoli kun F > 0; nimi 294 px; vanha hylätty. | Viivoja yhä vähintään 4 (5 ja 10 nC sama). Ehdotettua avointa tehtävää ei lisätty. |
| fy6-11 | P1: pallo peitti levyn puhelimessa; suuren voiman nuoli ulottui napaan. P2: "malli pätee" vs. yhtälö. | Pienempi pallo; nuolen mittakaava 0,3 → 0,2, kärki kankaalla. P2-tekstiä ei muutettu. | Pallo näytti koskettavan levyä; nuoli luettiin johdon osaksi. | Kaksi uutta testiä; vanha hylätty. | Pitkä nuoli kulkee yhä levyn ja johdon yli; pallo pieni. Mallivastauksen "malli pätee" -lause ennallaan. |
| fy6-12 | P0: hiukkanen väärässä kohdassa tasapotentiaaliviivoihin nähden (suurin ero 30 % U:sta). | Tasot levyjen sisäpinnoille; myöhemmin voimanuoli vakio, nopeusnuoli verrannollinen (B 1062). | Kuvasta luettu potentiaali antoi eri E_p:n kuin pylväs. | Piirretty potentiaali = E_p/q, myös 360 px; vanha hylätty. | E_p-pylväät skaalautuvat U:hun; kenttäviivat eivät riipu E:stä; selain.md: elektronin 40× hidastusta ei kerrota. |
| fy6-13 | P0 (lievä): eriste polarisoituneena ilman kenttää. P2: viivatiheys ∝ √E; kömpelö palaute. | Molekyylit neutraaleina, kun E = 0. P2-kohtia ei toteutettu. | Polarisaatio on kentän aiheuttama. | polar = 0 kun U0 = 0 ja purkamisen jälkeen; vanha hylätty. | Ohjelause viivatiheydestä ja "5,6-kertaisesti pienemmäksi" ennallaan; reunavaikutus suuri säädinten yläpäässä (arvio). |
| fy6-14 | Simulaatiovikaa ei löytynyt: tilat, taulukot, virran suunta, ominaiskäyrä, mallivastausten luvut tarkistettu. | Vain palautteiden sanamuodot ja kriteeri. | – | Laskut = simState. | Huomio (ei vika): 9 V estosuuntaan rikkoisi oikean LEDin; mallilaatikko kertoo. |
## FY7

| Simulaatio | Ongelma | Korjaus | Perustelu | Testit | Jäljelle jäävä |
|---|---|---|---|---|---|
| fy7-1 | P2: teksteissä "mittaustesi" ja "on mitattu", vaikka arvot ovat mallin | Sanamuodot vaihdettu (tarkistettu inquiry.json:stä) | Simuloitu ja mitattu pidetään erillään | Ei uutta testiä (vain teksti) | Tehtäväehdotusta (tulot B·r², B·r³) ei B 1038:n listalla. Kompassiruudukon ja kenttäviivojen suuntaa ei testata |
| fy7-2 | Ei vikoja. Tarkistettu rata, nopeudet, voimat, suunta ja nopeusvalitsin omalla integroinnilla | Ei muutosta | Lukemat vastasivat omaa laskua | Raportin mukaan 28 testiä; ei uusia | Ei raportoitu |
| fy7-3 | P0 (lievä): "satoja kertoja Maan kenttää voimakkaampia" | "kymmeniä kertoja tai noin sata"; avoin tehtävä mallin rajoista (B 1038) | 1–5 mT : 50 µT = 20–100 | Uusi palautetekstin testi läpäisee; tehtävän luvut ajettu uudelleen | Ei raportoitu |
| fy7-4 | P1: voiman tunnus F erottui huonosti ikeen päällä (magneetti B) | Vaalea tausta tunnukselle | Kontrasti oli 1,1–1,4 : 1 | Uusi pikselitesti läpäisee (kaatui vanhalla) | Ei raportoitu |
| fy7-5 | P1: nopeusnuoli aina yhtä pitkä | Pituus verrannollinen vauhtiin (80 px = 0,20 m/s) | Koe 1 muuttaa vain vauhtia | Uusi: nuoli 20/80 px; läpäisee | Ei raportoitu |
| fy7-6 | P2: howto "Kirjaa mittaus". Energiapalkkien värit eri kuin muualla (B 1039). Oranssin tekstin kontrasti | "Kirjaa tulos"; palkkien ja teoriakuvan värit vaihdettu; teksti #b84700 | B 1039, B 1032 | Uudet väritestit (palkit, teoriakuva) läpäisevät | Kuva hyväksytty. Korjauslista: kapea rako jarruttanee enemmän kuin mallin k/10 (ehdotus: mitataan) |
| fy7-7 | P1: θ ei alkanut nollasta säädön jälkeen; e-käyrä tuskin näkyi (±20 V) | Uusi pyyhkäisy θ = 0:sta; akseli ±8 V tai ±20 V | Kuva ja laskuohje olivat ristiriidassa; huippu pitää erottua | Uudet: θ = 360·f·t, asteikko, amplitudi ≥ 10 px; läpäisevät | Epävarma P1: sivujen nopeusnuoli ei ole verrannollinen taajuuteen; ei muutettu |
| fy7-8 | P0 (lievä): RI = U:lla "suurempi kuin", P_h > P. Taajaman nimiö aina 20 kV. Oranssin kontrasti | "vähintään yhtä suuri", P_h ≥ P; nimiö lasketaan häviöstä; teksti #b84700; avoin tehtävä | 20 kV, 100 MW, 100 km: P_h = P = 100 MW | Rajatapaus, mallilaatikko ja 19,9/10,4 kV läpäisevät | P2: lausetta kiinteästä muuntosuhteesta ei lisätty mallilaatikkoon |
| fy7-9 | P1: 800 K:ssa lukema "tummanpunainen", mutta ei hehkua. P2: "alle 0,01 %" ei riitä perusteluksi | Hehku alkaa 700 K:sta (noin 0,21 800 K:ssa) | Kuva ja lukema olivat ristiriidassa | Uusi: hehku ≥ 0,15 800 K:ssa; läpäisee | P2-mallivastausta ei muutettu. Akselin etuliitettä ei testata |
| fy7-10 | P1: sama aine molemmin puolin (R = 0), silti heijastunut säde ja β | Sädettä, kaarta ja β:aa ei piirretä | n₁ = n₂: säteessä ei ole valoa | Uusi: ei β:aa / β palaa; läpäisee | Ei raportoitu |
| fy7-11 | P0: varjostin valkoinen, väärä teksti kokonaisheijastuksessa. P1: säde kannan läpi; säde asteikon yli | Spektri omilla väreillään; "takaisin prismaan" ja oma teksti kun k = 0; säde katkaistu; asteikko siirretty | ADD-sekoitus leikkasi valkoiseksi; vedessä mikään väri ei pääse ulos | Uudet testit; test_sims PASS fi, en, fi-easy | A = 70°, α₁ = 50°: spektri menee varjostimen ohi. Flintin violetti n epävarma |
| fy7-12 | P1, epävarma: θ = 0°:lla "α = 90°", vaikka säde ei osu seinään | Ei muutosta (palaute ennallaan) | 90° on raja-arvo, joten luku ei ole väärä | Raportin mukaan 22 testiä; ei uusia | Opettajan ratkaistava. Vuotavan säteen suuntaa ei testata |
| fy7-13 | P0: "koska 2λ > d" kun 2λ = d. P1: yhden raon tilassa ei lukemaa; lukema ja käyrän huippu eri kohdissa | ≥; lukema ensimmäisestä tummasta kohdasta; avoin tehtävä (B 1038) | θ = 90° ei osu varjostimelle; arvo oli jo laskettu | 2λ ≥ d ja 34,4 cm; test_sims PASS fi, en, fi-easy | P1: huipun siirtymästä (31,5 vs 28,1 cm) ei lausetta mallilaatikossa |
| fy7-14 | P0: paljaalla lasilla "kääntäviä heijastuksia 2". Pinkin tekstin kontrasti | 1 pinta, 1 säde ja aalto; matkaerorivi pois; ½λ #c2255c | Yksi pinta antaa yhden heijastuksen | Uudet (1 heijastus; 100 nm: 2 aaltoa); test_sims PASS fi, en, fi-easy | Ei raportoitu |
| fy7-15 | P1: vaakavärähtely näkyy sivulta viivana amplitudista riippumatta | Lause käyttöohjeeseen (3 kieltä); kuva ennallaan | Opettajan päätös (paatokset.md) | Ei testiä (vain teksti); test_sims PASS 3 kielellä | Kuvan amplitudeja ei testata |
| fy7-16 | P0: kenttäviiva taittui kulmaksi (R₁ 35–40 mm). P1: irrallinen nuolenkärki | Hakuraja 70 → 1000 mm, 192 sädettä; nuolenkärjet viivoille | Vuovirhe jopa 50 %; nuoli oli irti kentästä | Uudet: vuovirhe < 1 %, nuolet viivoilla; test_sims PASS 3 kielellä | Tehtäväehdotusta (e₀z²) ei B 1038:n listalla |

## FY8

fy8-15:ssä ei ole simulaatiota. FY8:n uusien testikohtien ajotulosta lähteet eivät raportoi (fy8-5:n säderistikkokorjausta lukuun ottamatta).

| Simulaatio | Ongelma | Korjaus | Perustelu | Testit | Jäljelle jäävä |
|---|---|---|---|---|---|
| fy8-1 | P2: mikään koe ei käytä pysäytysjännitettä; mallilaatikosta puuttuu kosketuspotentiaali | Avoin tehtävä pysäytysjännitteestä (B 1038) | Teoria käsittelee pysäytysjännitteen | Ei uutta testiä; luvut ajettu uudelleen | Kosketuspotentiaalin virkettä ei lisätty. Virtaa ja jarrutusjännitettä ei testata |
| fy8-2 | P1: kokeen 2 viisi UV-viivaa sulautuvat kahdeksi | Lause käyttöohjeeseen; kuva ennallaan | Opettajan päätös (paatokset.md) | Ei uutta testiä | Viivojen erottuvuutta ei testata |
| fy8-3 | P1: spektrin kolmio puuttui osien välissä; alempi taso valittiin, ei lähin | Nuoli lähimmän osan viereen; lähin taso valitaan (13,55 eV → n = 17) | Teksti lupasi merkin; raportin "n = 16" oli virhe | Kaksi uutta testikohtaa; kuva FY8-kuvat/fy8-3.png | Ei raportoitu |
| fy8-4 | Ei vikoja. Tarkistettu jakauma omalla integraalilla, kokeiden fotonimäärät, Comptonin taulukko | Ei muutosta | Arvot hajonnan sisällä | Raportin mukaan 22 testiä; ei uusia | Histogrammin muotoa ei testata |
| fy8-5 | P0: palautteissa 82 ulkona ja 90,1–91,8 %. Selaintestaus: R:n viimeinen desimaali väärä | 80 ja 90,1–92,0 % (3 kieltä); tiheämpi säderistikko | k = 920, 901, 909, 903; tekstit jäivät R-korjauksen jälkeen vanhoiksi | Uusi: k = 920. R-testi läpäisi selaintestauksessa | Ei raportoitu |
| fy8-6 | P2: "Etsi virhe" kutsuu simuloituja kynnysjännitteitä mitatuiksi | Ei toteutettu (inquiry.json:306, 310 ennallaan) | Saman luvun lähdemerkintä: mallin arvoja | Raportin mukaan 30 testiä; ei uusia | Sanamuodon korjaus; aineistotehtävän sovitusta ei testata |
| fy8-7 | P1, epävarma: kaksitasoisessa pumppaus vihreä, emissio punainen. Oranssin kontrasti | Värit ennallaan (tunnusväri); teksti #b84700 | Opettajan päätös; B 1032 | Ei uusia | Hyötysuhdetehtävä ei B 1038:n listalla. Animaation värejä ei testata |
| fy8-8 | P1: hiukkanen katosi leveällä näytöllä; värejä ei selitetä | Leveällä näytöllä hiukkaset lähtevät alaspäin | Hiukkanen on kuvan päätapahtuma | Uusi: hiukkanen pysyy kuvassa; kuva fy8-8.png | Värien selitys puuttuu (vaatii uutta tekstiä) |
| fy8-9 | Ei vikoja. Tarkistettu arvonta ja kokeiden luvut omalla toteutuksella. Oranssin kontrasti | Teksti #b84700; avoin tehtävä näytekoosta (B 1038) | B 1032, B 1038 | Ei uusia; tehtävän luvut ajettu uudelleen | Sarjoja 4 (20 ydintä), 2 ja 5 (1600) ei testata |
| fy8-10 | Ei vikoja. Kaikki 32 ydintä laskettu itse | Ei muutosta | Ero enintään 0,0001 MeV | Raportin mukaan 22 testiä; ei uusia | Zr-90:n ja Th-232:n massat epävarmat (ei näy lukemissa); AME2020:aan ei verrattu |
| fy8-11 | P1 (lievä): fissiot ja absorptiot piirtyvät satunnaisiin kohtiin, eivät sauvoihin | Ei muutosta | Opettajan päätös: mallilaatikon maininta riittää | Raportin mukaan 19 testiä; ei uusia | F:ää, N_g : N_{g−1}, s = 100 %:a ja asteikkoa ei testata |
| fy8-12 | Ei vikoja. Vaimeneminen ja pulssimäärät toistettu omalla toteutuksella | Ei muutosta | Luvut Poisson-rajoissa | Raportin mukaan 26 testiä; ei uusia | Toistomittaustehtävä ei B 1038:n listalla. Pb 15 mm ja alfa/Al testaamatta |
| fy8-13 | P1: kuvan fotonit harvenevat hitaammin kuin 1/r²; Suurenna peitti nimiön (r = 4 m) | Lause mallilaatikkoon; nimiö siirretty | Kuva on 2D, lukemat oikein | Uusi: nimiö irti painikkeesta; kuva fy8-13.png | Epävarma: ikkuna piirtyy levyn reunan päälle (r = 1 m, d = 30 mm). Fotoneja ei testata |
| fy8-14 | P0: "noin kolmasosa janoista". P1: asteikkomerkit 0 ja 15 puuttuivat; säätimen teksti väärä yksittäisillä fotoneilla. Kontrasti; puhelimen y-asteikko | "hieman yli neljäsosa" (28 %); merkit piirretty; teksti #a84300; kuva siirretty alle 500 px:llä | N = 500–2000: 27,7–28,4 %; B 1037 | Uudet: osuus 27,7 ja asteikkomerkit; kuva fy8-14.png | Säätimen "Koinsidensseja" yksittäisten fotonien tilassa ennallaan (vaatii uuden tekstin) |
| fy8-16 | P2: mallivastaus "galaksit samassa paikassa". Korjauslista: Δλ = 3,9 nm ja z = 0,0060 eivät täsmää näytetyillä numeroilla | Ei toteutettu (teksti ja sim.js ennallaan) | Sanamuoto tukee keskipistekäsitystä | Raportin mukaan 28 testiä; ei uusia | Molemmat avoinna; galakseja 2, 5, 6, 7 ei testata |

Muut simulaatiokansiot (fy14/magnetic, fy14/photoelectric, csi/kuvamittari, transatlantic/space-timeline ja thermal-insulation) eivät löytyneet FY1–FY8-sivuilta, joten ne jätettiin pois.

## Opettajan päätettäväksi

### FY1–FY2

Näille ei löytynyt lähteistä päätöstä eikä toteutusta:
- fy1-6: lesson.md:43:n uusi lause (tulos kokeellisena tosiasiana, ei simulaation "koetuloksena").
- fy1-5: lukeman sanamuoto "Kulmakolmio 2 s…6 s".
- fy1-2: käyttöohjeeseen "Napsauta ensin kuvaa …".
- fy1-3: ehdotettu avoin tehtävä "Yksi osuma vai keskiarvo?".
- Kaikki simulaatiot: puhelimen pienet nimiöt 360 px:llä (selain.md, kysymys 1; ehdotus vähintään 12 px).

### FY3–FY4

- fy4-13: 7-4:n tekstivastine (FY4.md). fy4-13:n kuva ja fy4-17:n voimanuolet on hyväksytty (B 1093).
- fy4-14: turvallisuusteksti pää edellä avatusta varjosta.
- FY4: "Jatka" vai "Käynnistä" tauon jälkeen kaikissa; muutetaanko jaettu painike "Kirjaa mittaus".
- FY3, toteuttamattomat tekstiehdotukset: fy3-3, -4, -5 (kaava), -7 (käyttöohje, selityslause), -9, -10, -11 (yleistyslause, käyttöohje).
- fy3-11: sinisen kaksi merkitystä (väri, kuvapari).
- Puhelimen pienet simulaationimiöt (selain.md, kysymys 1; koskee mm. fy3-1:tä).

### FY5–FY6

- fy5-13: selain.md:n kysymys 2 (700 Hz, 36 solmua); hyväksyntäriviä ei löytynyt haulla.
- fy5-9 (ja fy5-13): lisätäänkö "Tee mittaus oikeasti" -linkki (selain.md, kysymys 3).
- fy6-10: otetaanko ehdotettu avoin tehtävä "Mahtuuko varaus palloon?" käyttöön (ei B 1038:n luettelossa).
- fy6-3: selain.md:n ehdottama avoin tehtävä (ei B 1038:n luettelossa).
- fy6-2: muutetaanko sulakkeen raja (korjauslista).
- fy6-9: 4,2 V:n rajan virke; lähde (Tukes tai datalehti) luettava ensin.
- Simulaatioiden pienet KaTeX-nimiöt puhelimessa (selain.md, kysymys 1; koskee myös FY5–FY6:ta yleisesti).

### FY7–FY8

1. fy7-6: kuvat on kirjattu hyväksytyiksi (`teacher-figures.tsv` 2026-12-25; putken nuoli B 1091 ja B 1093).
2. FY7:n uudet ja muuttuneet suomenkieliset tekstit: FY7-muutokset.md:n mukaan odottavat hyväksyntää (myöhempää kirjausta en selvittänyt).
3. fy7-13: lisätäänkö mallilaatikkoon lause yhden raon diffraktion siirtämistä huipuista?
4. fy7-12: θ = 0° -tilan lukema ja ennusteen palaute.
5. fy7-6: mitataanko rakoputken jarrutus ennen mallin k/10 muuttamista?
6. Toteuttamattomat tekstikorjaukset: fy7-8 (muuntosuhde), fy7-9 (näkyvän valon osuus), fy8-1 (kosketuspotentiaali), fy8-6 ("mitattu"), fy8-16 (mallivastaus).
7. Uutta tekstiä vaativat: fy8-8:n värien selitys, fy8-14:n säätimen teksti.
8. Kaikki simulaatiot: puhelimen pienet nimiöt (selain.md, kysymys 1).

Huom. FY7-muutokset.md: ryhmän A lukujen katselmoinnit vanhenivat muutoksista; selain.md sanoo saman fy8-5:stä. Myöhempää katselmointitilaa en tarkistanut.
