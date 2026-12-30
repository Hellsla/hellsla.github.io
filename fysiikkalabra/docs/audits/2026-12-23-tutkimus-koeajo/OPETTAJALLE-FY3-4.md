# Opettajalle: FY3:n ja FY4:n lukukohtaiset muutokset puhelinkoeajosta

2026-12-23. 24 ehdotusta, virheet ensin. Mitään ei ole vielä muutettu eikä muutettuja sivuja ole kokeiltu. Yhteiset koodiviat (ajon pysähtyminen, tyhjät mittausrivit, punainen yksikkö, "3,91e − 7") korjataan erikseen, joten ne eivät ole tässä. Kaikki havainnot: `FY3-4.md` samassa kansiossa.

**Näin hyväksyt:** vastaa numeroilla, esimerkiksi "Hyväksyn 1–10 ja 12, 11 ei". Kohdat 3 ja 12 tarvitsevat valinnan. Tekstit ovat tiedostossa `content/fi/<kurssi>/<luku>/inquiry.json`, ellei toisin sanota. Hyväksytyistä muutoksista tarkistetaan myös en- ja selkoversiot.

## Virheet

### 1. fy3-5 · Kokeiden järjestys
- **NYT:** Koe 1 on "vain männän nopeus muuttuu" ja testaa ennusteen 2. Koe 2 on "vain seinät muuttuvat" ja testaa ennusteen 1. Ennuste 2 ja koe 2 ovat suljetuissa laatikoissa.
- **UUSI:** Seinäkoe ensin, otsikko "Koe 1: vain seinät muuttuvat"; nopeuskoe toiseksi, "Koe 2: vain männän nopeus muuttuu". Ennusteen 1 palautteissa "Kokeen 2" → "Kokeen 1" ja "Kokeessa 2" → "Kokeessa 1". Seinäkokeen ohjeen loppuun: "Hidas työntö kestää noin $19\,\text{s}$; *Nopeus: nopea* nopeuttaa katselua muuttamatta lukemia."
- **MIKSI:** Oppilas vastaa ainoaan näkyvään ennusteeseen ja tekee ainoan näkyvän kokeen, mutta palautetta ei tule, koska koe testaa piilossa olevan ennusteen.

### 2. fy3-16 · Tehtävä "Kaksi energian kohdetta" (check-2)
- **NYT:** Vastaus 210 kJ.
- **UUSI:** Vastaus 213 kJ (12,6 kJ + 200,4 kJ). Pyöristetty 210 hyväksytään yhä. Ratkaisun teksti ei muutu.
- **MIKSI:** Oppilas, joka unohtaa jään lämpenemisen, saa 200 kJ. Sivu vastaa "Lähellä – tarkista pyöristys", vaikka laskusta puuttuu kokonainen vaihe. Valmis palaute "Laskit vain sulamisen" ei tule näkyviin. Kokeiltu sivulla.

### 3. fy4-13 · Voimanuolet kokeessa 1 (valitse a tai b)
- **NYT:** "…ja katso joka kerta, miten nuolten $\overline{T}_1$ ja $\overline{G}_2$ pituudet muuttuvat."
- **UUSI a (vain teksti):** "…ja vertaa joka kerta punnuksen voimakuviossa nuolta $\overline{T}_2$ nuoleen $\overline{G}_2$: kuinka suuri osa painosta jännitysvoima on? Kuvion mittakaava vaihtuu, kun massa vaihtuu, joten vertaa vain saman kuvion nuolia ja lue voimien suuruudet taulukosta." Mallin oletuksiin: "Voimakuvioiden nuolet ovat keskenään samassa mittakaavassa, mutta mittakaava vaihtuu, kun massat vaihtuvat."
- **UUSI b (simulaatio):** Kiinteä mittakaava suurimman kärryn (1,5 kg) mukaan. $\overline{G}_2$ pysyy samana ja $\overline{T}_1$ kasvaa, mutta nuolet ovat lyhyitä, noin 10 → 14 → 16 px.
- **MIKSI:** Kun kärryn massa kasvaa, $T$ kasvaa taulukossa 2,45 → 3,27 → 3,68 N, mutta nuoli lyhenee 31 → 21 → 16 px. Myös painon $G_2$ nuoli lyhenee, vaikka paino ei muutu. **Suositus: a**, koska b:n nuolet jäävät puhelimella pieniksi.
- Kuva (massat 0,50, 1,0 ja 1,5 kg): ![fy4-13, voimanuolet kolmella massalla](kuvat-fy3-4/fy4-13-nuolet.png)

## Vastaus näkyy ennen ennustetta

### 4. fy3-13 · Pohdinta ja tavoite
- **NYT:** "…ja silti fysiikassa tiedetään, missä lämpötilassa kaasun paine olisi nolla." Tavoite: "muuttamaan mittausaineiston suoraksi ja jatkamaan suoraa nollapaineeseen."
- **UUSI:** "…ja silti fysiikassa tiedetään, mikä on alin mahdollinen lämpötila." Tavoite: "käsittelemään mittausaineistoa graafisesti ja tekemään siitä päätelmiä mittausalueen ulkopuolelle."
- **MIKSI:** Ennuste 1 kysyy, mitä paineelle tapahtuu hyvin kylmässä. Alku hylkää yhden vaihtoehdon valmiiksi.

### 5. fy3-15 · Tavoite
- **NYT:** "selittämään, miksi yhteistuotannossa kokonaishyötysuhde nousee mutta sähköä saadaan vähemmän."
- **UUSI:** "vertaamaan yhteistuotantoa ja pelkkää sähköntuotantoa sähkötehon ja kokonaishyötysuhteen avulla."
- **MIKSI:** Ennuste 2 kysyy, miten sähköteho muuttuu. Tavoite hylkää neljästä vaihtoehdosta kaksi.

### 6. fy3-16 · Otsikon kysymys ja pohdinta
- **NYT:** Otsikon alla (`lesson.md`): "Miksi kylmälaukun jääpussi pitää juomat viileinä tuntikausia helteellä, mutta kun jää on sulanut, juomat lämpenevät nopeasti?" Pohdinta kertoo saman.
- **UUSI:** "Mikä määrää, kuinka kauan kylmälaukun jääpussi pitää juomat kylminä helteellä?" Pohdinnasta poistetaan kaksi viimeistä virkettä ("Muutaman tunnin ajan…", "Sitten jäästä…"), ja kysymys on: "Mihin seinien läpi tuleva energia kuluu, ja miten se näkyy laukun lämpötilassa?" Reflektiotehtävän viittaus alun kysymykseen muutetaan samaksi.
- **MIKSI:** Ennusteen 1 oikea vaihtoehto lukee sivulla kahdesti ennen ennustetta.

### 7. fy4-2 · Ennuste 2
- **NYT:** "…ja hidastuu tasaisesti: sen kiihtyvyys pysyy koko ajan samana. Hetkellä $t = 3{,}0\,\text{s}$ kärryn nopeus on nolla. Mikä on kiihtyvyys sillä hetkellä…"
- **UUSI:** "Kärry liikkuu alussa positiiviseen suuntaan nopeudella $6{,}0\,\text{m/s}$, ja sen nopeus pienenee joka sekunti $2{,}0\,\text{m/s}$. Hetkellä $t = 3{,}0\,\text{s}$ nopeus on nolla. Mikä on kiihtyvyys juuri sillä hetkellä, ja mitä sen jälkeen tapahtuu?"
- **MIKSI:** Tehtävä kertoo vastauksen, joten virhekäsitys "nopeus nolla, siis kiihtyvyys nolla" ei tule esiin.

### 8. fy4-7 · Kertaustehtävän palaute
- **NYT:** "Tulos on sama kuin rampilla. Tässä luvussa selviää, miksi nousukorkeus riippuu nopeuden neliöstä."
- **UUSI:** "Pidä tulos mielessä: seuraavaksi ennustat, miten kärry nousee rampilla."
- **MIKSI:** Palaute kertoo molempien ennusteiden vastaukset juuri ennen niitä.

### 9. fy4-10 · Pohdinta
- **NYT:** "…lyöntipallo on pysähtynyt melkein siihen, missä punainen pallo oli, ja punainen pallo kiitää eteenpäin lähes samalla nopeudella kuin lyöntipallo äsken. Jos punainen pallo olisi raskas keilapallo, lyöntipallo kimpoaisi takaisin."
- **UUSI:** "Pallot kopsahtavat, ja hetkessä molempien liike on muuttunut. Jos punaisen pallon tilalla olisi raskas keilapallo, lopputulos olisi aivan toinen." Kysymys: "Mikä määrää, miten pallojen nopeudet muuttuvat törmäyksessä, ja miksi pallojen massoilla on väliä?"
- **MIKSI:** Ennuste 2 kysyy saman asian kahdesta samanmassaisesta vaunusta.

### 10. fy4-11 · Kertaustehtävä
- **NYT:** Kertaus kysyy, mitä venyvä turvavyö muuttaa kolarissa.
- **UUSI:** "Pallon liikemäärä on $3{,}0\,\text{kg}\cdot\text{m/s}$. Seinä pysäyttää sen ajassa $0{,}010\,\text{s}$. Kuinka suuri keskimääräinen voima palloon kohdistuu?" Vaihtoehdot $300\,\text{N}$ (oikein), $0{,}030\,\text{N}$ (kertoi ajalla) ja $3{,}0\,\text{N}$ (jätti jakamatta); palautteet ovat koko raportissa.
- **MIKSI:** Ennuste 3 kysyy heti perään, miksi turvavyö pienentää voimaa.

### 11. fy4-13 · Tavoite
- **NYT:** "selittämään, miksi kiihtyvän riippuvan kappaleen jännitysvoima ei ole sen paino."
- **UUSI:** "vertaamaan langan jännitysvoimaa riippuvan kappaleen painoon ja perustelemaan vertailun liikeyhtälöllä."
- **MIKSI:** Tavoite kumoaa ennusteen 1 yleisimmän väärän vaihtoehdon.

### 12. fy4-14 · Pohdinta, pääkysymys ja tavoite (laajin muutos, valitse kyllä tai ei)
- **NYT:** Pohdinta: "…noin kymmenen sekunnin kuluttua rannetietokoneen lukema lähes lakkaa kasvamasta ja asettuu noin $200\,\text{km/h}$:iin…" Pääkysymys (`lesson.md`): "Miksi laskuvarjohyppääjän nopeus lakkaa kasvamasta…?" Tavoite: "selittämään, miksi putoavan kappaleen nopeus asettuu rajanopeuteen…"
- **UUSI:** Pohdinta: "Laskuvarjohyppääjä astuu ulos lentokoneesta noin neljän kilometrin korkeudessa. Hän putoaa lähes minuutin, ennen kuin varjo aukeaa." Kysymys: "Miten hyppääjän nopeus muuttuu putoamisen aikana, ja mitkä voimat sen määräävät?" Pääkysymys: "Mikä määrää, kuinka nopeasti laskuvarjohyppääjä putoaa ennen varjon aukeamista?" Tavoite: "selittämään voimien avulla, miten putoavan kappaleen nopeus muuttuu ja miten massa ja muoto vaikuttavat siihen."
- **MIKSI:** Ennusteen 1 vastaus lukee sivulla kolmesti. Haittapuoli: nykyinen aloitus on kiinnostavampi.

### 13. fy4-14 · Kertaustehtävä
- **NYT:** "Varjo on juuri auennut. Hyppääjä liikkuu yhä alaspäin, mutta hänen nopeutensa pienenee. Mihin suuntaan hyppääjään vaikuttava kokonaisvoima osoittaa?"
- **UUSI:** "Hissi liikkuu alaspäin, ja sen nopeus pienenee, kun se lähestyy kerrosta. Mihin suuntaan hissiin vaikuttava kokonaisvoima osoittaa?" Vaihtoehdoissa ja palautteissa "hyppääjä" → "hissi". Oikean palautteen loppu: "Tässä luvussa sama päättely tehdään laskuvarjohyppääjälle."
- **MIKSI:** Ennuste 3 kysyy täsmälleen saman tilanteen.

### 14. fy4-15 · Tavoite ja kertauksen palaute
- **NYT:** Tavoite: "perustelemaan, miksi tuulivoimalan teho kasvaa tuulen nopeuden kolmannessa potenssissa." Palaute: "Kolmas potenssi tulee vastaan vasta tuulivoimalan tehossa…"
- **UUSI:** Tavoite: "perustelemaan, miksi tuulivoimalan teho riippuu voimakkaasti tuulen nopeudesta." Palautteen loppu: "Kysymys koskee yhtä ilmakuutiota, jonka massa on sama kummallakin tuulella."
- **MIKSI:** Ennuste 1 kysyy, kuinka moninkertaiseksi teho kasvaa. Vastauksen $2^3 = 8$ saa tavoitteesta.

### 15. fy4-16 · Pohdinta
- **NYT:** "Jyrkältä puolelta laskenut liukuu tasaisella paljon pidemmälle, mutta kun pysähtymiskohdat mitataan, kumpikin on yhtä kaukana mäen huipusta."
- **UUSI:** "Kun pysähtymiskohdat mitataan, kumpikin on yhtä kaukana mäen huipusta."
- **MIKSI:** Alusta voi päätellä ennusteen 2 vastauksen.

## Ohje tai palaute, joka ei toimi puhelimella

### 16. fy3-1 · Koe 1, massat
- **NYT:** "…esimerkiksi $10\,\text{kg}$, $20\,\text{kg}$ ja $30\,\text{kg}$. Katso samalla, miten jousen venymä muuttuu."
- **UUSI:** "…esimerkiksi $10\,\text{kg}$, $30\,\text{kg}$ ja $90\,\text{kg}$. Katso samalla, miten jousen venymä muuttuu. Palkkien korkeus ei muutu, koska kaavion asteikko vaihtuu massan mukana: lue paino palkin yläpuolelta."
- **MIKSI:** Jousi venyy nyt vain 3–7 px eivätkä palkit liiku, mikä tukee väärää ennustetta "paino pysyy samana". 90 kg:lla venymä on noin 27 px.

### 17. fy3-4 · Koe 1, uusi palaute
- **NYT:** Vastaus 49 saa vain "Ei aivan. Yritä uudelleen."
- **UUSI:** Palaute luvulle 49: "Tämä on kasvu viiden metrin matkalla. Kysyttiin kasvua yhtä metriä kohti: jaa paineen kasvu syvyyden muutoksella, $49\,\text{kPa} / 5\,\text{m}$."
- **MIKSI:** Ohje pyytää kasvun viittä metriä kohti, mutta kysymys metriä kohti.

### 18. fy3-9 · Kokeet 1 ja 2, kaksi tallennuspainiketta
- **NYT:** "…kirjaa mittaus…"; heti kuvan alla on vihreä painike *Tallenna mittaus*. Kokeessa 2: "Katso $(T, V)$-kuvaajasta, mihin kohtaan pisteiden kautta piirretty suora osuisi…"
- **UUSI:** Molempiin ohjeisiin: "Kirjaa mittaukset simulaation alla olevalla painikkeella *Kirjaa*. Painike *Tallenna mittaus* lisää vain pisteen simulaation kuvaajaan." Kokeeseen 2: "Punainen piste liikkuu $(T, V)$-kuvaajassa suoraa pitkin, kun muutat lämpötilaa. Mihin kohtaan katkoviiva jatkaa suoran, ja mikä lämpötila siinä on?"
- **MIKSI:** *Tallenna mittaus* ei vie koetta eteenpäin eikä avaa ennustetta, ja *Kirjaa* ei piirrä pisteitä, joita ohje pyytää katsomaan.

### 19. fy4-1 · Robotin nopeus kuvaajasta
- **NYT:** Vastaus 1,5 m/s, sallittu ero 3 %.
- **UUSI:** Sallittu ero 8 % (1,38–1,62). Tavalliset virheet 1,3 ja 1,9 hylätään yhä omalla palautteellaan.
- **MIKSI:** Ratkaisu sanoo, että kuvaajan voi lukea noin metrin tarkkuudella, mutta metrin lukuvirhe (1,4 tai 1,6) hylätään ilman syytä.

### 20. fy4-3 · Koe 1, kitka voimakuviossa
- **NYT:** "Katso joka kerta voimakuviota irrotuksen jälkeen: mitkä voimat jäävät?"
- **UUSI:** "Valitse *Nopeus: hidas* ja katso voimakuviota, kun laatikko vielä liukuu irrotuksen jälkeen: mitkä voimat jäävät? Kun laatikko on pysähtynyt, kitkaa ei enää ole."
- **MIKSI:** Matolla liuku kestää 0,75 s. Kun oppilas ehtii katsoa, kitka on jo poissa kuviosta.

### 21. fy4-6 · Koe 1, liukumisen alku
- **NYT:** "Kasvata sitten kulmaa asteen kerrallaan, kunnes laatikko lähtee liukumaan…"
- **UUSI:** "Kasvata sitten kulmaa asteen kerrallaan. Laatikko liukuu, kun kuvaajan piste muuttuu renkaaksi ja kitkavoima pienenee; painamalla *Käynnistä* näet liukumisen. Kirjaa myös viimeinen kulma, jolla laatikko pysyy paikallaan, ja ensimmäinen, jolla se liukuu."
- **MIKSI:** Laatikko ei lähde itsestään kulmalla 27°, ja teksti "laatikko liukuu" on noin 250 px ruudun alapuolella.

### 22. fy4-9 · Ennuste 1, impulssi
- **NYT:** "Miten puskurin suurin voima ja puskurin kärrylle antama impulssi muuttuvat…?"
- **UUSI:** Ennen kysymystä: "Impulssi kuvaa voiman kokonaisvaikutusta törmäyksen aikana: keskimääräinen voima kertaa törmäyksen kesto."
- **MIKSI:** Sana on selitetty ennen ennustetta vain suljetussa Pohjatiedot-laatikossa.

## Simulaation kuvat

### 23. fy3-7 · Tekstit kuvaajan päällä
- **NYT:** Tekstien "kiehuu 565 s" ja "sulaa 84 s" vaalea pohja peittää kuvaajan vaakasuorat osat.
- **UUSI:** Käyrä piirretään tekstipohjien päälle, tai tekstit siirretään irti viivasta (`lessons/FY3/fy3-7/sim.js`, rivit 215–218).
- **MIKSI:** Ohje pyytää katsomaan juuri vaakasuoria osia.
- Kuva: ![fy3-7, kuvaajan tekstit](kuvat-fy3-4/fy3-7-exp1.png)

### 24. fy3-8 ja fy3-14 · Päällekkäiset tekstit
- **NYT:** fy3-8 koe 2: "välit +0,0600 %" ja "potentiaalienergia" menevät päällekkäin. fy3-14 koe 2: selitteet "lämmitys" ja "sulatus" menevät päällekkäin.
- **UUSI:** fy3-8: kuvaaja alemmas niin, että rivien väliin jää tyhjää. fy3-14: selite kahdelle riville ja teksti 12 px.
- **MIKSI:** Kumpikin teksti on juuri se, jota kokeessa pitää lukea.
- Kuvat: ![fy3-8 koe 2](kuvat-fy3-4/fy3-8-04-exp-2-saadin.png) ![fy3-14 koe 2](kuvat-fy3-4/fy3-14-04-koe-2-saadin.png)
