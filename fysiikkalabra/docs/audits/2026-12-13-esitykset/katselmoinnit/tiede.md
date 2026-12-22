# Esitysten fysiikan ja matematiikan tarkistus (7 esitystä), 2026-12-13

Lähteet: `fysiikkalabra/assets/shared/esitykset/*.html` ja valmiit tekstit `scratchpad/text/*.txt`; kehitystyon-organisointi poimittu HTML:stä (siinä ei ole fysiikkaa). Repoon ei tehty muutoksia.
Laskettu itse (Python):
- l = gT²/(4π²), g = 9,806 65 m/s², T = 2,0 s → **0,993 621 39 m**; g = 9,81 → 0,993 98 m; kummallakin ≈ 0,99 m (2 merkitsevää numeroa)
- väärä välivaihe gT/(4π²) = 0,4968 m
- jääpuikko √(2·9,81·22) = 20,78 → 21 m/s
- mehupurkit 6,674 30·10⁻¹¹/0,16² = 2,607·10⁻⁹ N
- Jupiter 10·24,8 = 248 N; **5 kg → 124 N**; 24,8/9,81 = 2,53 ≈ 2,5
- taksi 2·5 + 5 = 15 €
- token-todennäköisyydet 38 + 20 + 12 + 30 = 100 %; äänestys 11 + 2 + 3 = 16

## 1) Kielitietoinen fysiikan opetus, dia 12 (heiluri): onko virhe tarkoituksellinen?

**Mitä dialla on:** kaksi `.sheet`-paperia (”piirretty jäljitelmä”, kalvot.css:185) kortin **”Erilaisten vastausten vertailu”** vieressä. Kortin kysymykset: ”Mitkä käsitteet vastauksessa esiintyvät? / Miten ratkaisu perustellaan? / **Miten vastausta voisi täydentää?**”. Ryhmän aria-label: ”Kaksi vastausta samaan heiluritehtävään: toisessa ratkaisu on perusteltu sanallisesti vaihe vaiheelta, toisessa on pelkät kaavat.”

**Todisteet siitä, että vastaukset ovat (luultavasti) aitoja opiskelijavastauksia ja virheet on jätetty tarkoituksella:**
- Seuraavan dian (13) opiskelijaratkaisussa virheet on säilytetty. Englanninkieliseen versioon on jopa kirjoitettu kielioppivirhe tahallaan: ”The masses of the objects **is** so small … and which is not noticed at all”.
- Diojen 12 ja 13 opiskelijapapereissa desimaalipilkku on jätetty myös en-versioon, vaikka muualla en-teksteissä käytetään pistettä.
- Toisessa vastauksessa on aidon oloisia merkintätapoja: `(2.0)² s` ja `9,80665` (pilkku ja piste samassa rivissä).

**Todisteet siitä, että virheitä ei ole merkitty tai tarkoitettu näytettäviksi:**
- Dialla 13 opettajan korjaukset on merkitty `.mk`-korostuksella, ja aria-label kertoo sen: ”Opiskelijan ratkaisu, johon opettaja on korostanut korjattavat kohdat.”
- Dialla 12 ei ole yhtään `.mk`-merkintää. Aria-label kertoo vain sanallisen ja pelkän kaavan eron, ei virheistä mitään.
- Ensimmäinen, ”perusteltu” vastaus antaa väärän tuloksen. Katsoja tulkitsee sen helposti mallivastaukseksi.

**Johtopäätös:** en pysty varmistamaan tarkoitusta repon perusteella (git-historia on matala, eikä yksikään audit-dokumentti mainitse diaa). Todennäköisimmin vastaukset ovat aitoja virheineen, mutta virheitä ei ole merkitty, joten yleisö ei voi tietää, ovatko ne tahallisia. Korjaus tarvitaan joka tapauksessa.

| Esitys | Dia | Väite (lainaus) | Ongelma | Oikea arvo / korjausehdotus (fi / en) | Vakavuus | Tiedekatselmointi korjauksen jälkeen? |
|---|---|---|---|---|---|---|
| Kielitietoinen | 12, vastaus 1 | ”T² = 4π²·l/g eli **T/4π²** = l/g” | Neliö puuttuu T:stä. Seuraava muoto T²·g/4π² = l on taas oikein. | T²/(4π²) = l/g (sama fi/en). Jos virhe on tahallinen: korosta `.mk`:lla. | Major (merkitsemättä) | Kyllä |
| Kielitietoinen | 12, vastaus 1 | ”= **0,9993621…** m ≈ **999,36 mm**” | Ylimääräinen 9. Oikein on 0,993 621… m. Lisäksi 999,36 mm on 5 merkitsevää numeroa, vaikka T = 2,0 s antaa 2. | fi: ”= 0,993 62… m ≈ 0,99 m”; en: ”= 0.993 62… m ≈ 0.99 m” | Major | Kyllä |
| Kielitietoinen | 12, vastaus 2 | ”l = (2.0)² **s** · 9,80665 m/s² / 4π²” | Yksikkö s ei ole neliössä, joten yksiköt eivät supistu metreiksi. Desimaalipiste ja -pilkku sekaisin. | (2,0 s)² · 9,806 65 m/s² / (4π²); en: (2.0 s)² · 9.806 65 m/s² / (4π²) | Major (merkitsemättä) / Minor (jos aito ja merkitty) | Kyllä |
| Kielitietoinen | 12, vastaus 2 | ”T = 2 s”, ”≈ 1 m” | Liian vähän merkitseviä numeroita: lähtöarvo on 2,0 s, joten tulos on 0,99 m. | ”T = 2,0 s”, ”≈ 0,99 m” / ”T = 2.0 s”, ”≈ 0.99 m” | Minor | Kyllä |
| Kielitietoinen | 12, en | ”T = 2,0 s”, ”9,806 65 m/s²” en-versiossa | Desimaalipilkku englanninkielisessä tekstissä | Jos paperit ovat aitoja suomalaisia vastauksia: lisää pieni merkintä ”(authentic Finnish student answers)”. Muuten käytä pistettä. | Minor | Ei |

**Suositus, jos virheet ovat tarkoituksellisia:**
- Otsikoi paperit: ”Opiskelijan vastaus A (aito, virheet säilytetty)” / ”Student answer A (authentic, errors kept)”, samoin B.
- Merkitse virheet `.mk`-korostuksella omalla reveal-askeleellaan kuten dialla 13, ja päivitä aria-labeliin, että korjattavat kohdat on korostettu.
- Lisää viimeiseksi reveal-askeleeksi korjattu rivi: fi ”l = gT²/(4π²) = 9,81 m/s² · (2,0 s)² / (4π²) ≈ 0,99 m”, en ”l = gT²/(4π²) = 9.81 m/s² · (2.0 s)² / (4π²) ≈ 0.99 m”. Lisää keskustelukysymys: ”Kumpi vastaus on oikein, kumpi on perusteltu, ja miten molempia voisi parantaa?” / ”Which answer is correct, which is justified, and how could each be improved?”

**Jos virheet ovat tahattomia:** korjaa vastaus 1 (T² välivaiheeseen, 0,993 62… m ≈ 0,99 m) ja vastaus 2 ((2,0 s)², 0,99 m).

Sivuhuomio: g = 9,806 65 m/s² on normaaliputoamiskiihtyvyys. Se on opiskelijavastauksessa uskottava, mutta sivuston yleisarvo on 9,81. Korjausriviin käy 9,81, jolloin tulos on silti 0,99 m.

## 2) Muut luvut, kaavat ja väitteet

| Esitys | Dia | Väite (lainaus) | Ongelma | Oikea arvo / korjausehdotus | Vakavuus | Tiedekatselmointi? |
|---|---|---|---|---|---|---|
| Kielitietoinen | 13 (opiskelijaratkaisu) | ”γ·1 kg·1 kg / **0,16² m** … F ≈ 2,6·10⁻⁹ N … 2,6 nN” | Lukuarvo on oikein (2,607 nN). Yksikkö ”0,16² m” on virheellinen (pitäisi olla (0,16 m)²), mutta se on jo `.mk`-merkitty ja aria-labelissa sanotaan, että opettaja on korostanut korjattavat kohdat. Tahallinen ja merkitty. | Ei korjausta. Tarvittaessa ”(0,16 m)²” / ”(0.16 m)²” näkyviin korjausaskeleeksi. | – | Ei |
| Kielitietoinen | 8 | ”h = 22 m, g = 9,81 m/s²; mgh = ½mv²; v = √(2gh); v ≈ 21 m/s” | Oikein (20,8 → 21 m/s). Ilmanvastuksen sivuuttamista ei sanota, mutta se on tasoon sopiva yksinkertaistus. | – | – | Ei |
| Kielitietoinen | 11 | ”Mikä havainto kertoo maailmankaikkeuden laajenemisesta? A Galaksien punasiirtymä” | Oikein, ja vain yksi vaihtoehto on oikea | – | – | Ei |
| Ruukkilabran pedagogiikka | 5 | ”10 kg … Jupiter … 2,5-kertainen”, kuva: ”paino 98,1 N”, ”248 N” | Johdonmukainen. Simulaatio `lessons/FY3/fy3-1/sim.js:18` käyttää g_Jupiter = 24,8 m/s², joten 10·24,8 = 248 N. Kuvakaappaus näyttää ”g = 24,80 m/s², G = mg = 248,0 N” sekä Kuu 16,2 N, Mars 37,1 N ja Maa 98,1 N, kaikki oikein. fy3-1/inquiry.json sanoo samat 98,1 N ja 248 N. Suhde 24,8/9,81 = 2,53 ≈ 2,5. **5 kg → 124 N** (dialla ei ole tätä lukua). | – | – | Ei |
| Ruukkilabran pedagogiikka | 5 | ”Laske … suhde G/m” | Painon tunnus G on suomalaisen käytännön mukainen. Gravitaatiovakion G kanssa ei synny ristiriitaa tässä yhteydessä. | – | – | Ei |
| Tekoälyagentit | 3 | ”f(x) = 2·x + 5”, ”5 km → 15 €”, ”aloitusmaksu 5 € ja 2 € kilometriltä” | Oikein: 2·5 + 5 = 15 | – | – | Ei |
| Tekoälyagentit | 5–6 | ”2 / 12 parametria”, ”miljardeja”, ”38 % 20 % 12 % 30 %” | Summa 100 %. ”Miljardeja” on oikea suuruusluokka. | – | – | Ei |
| Tekoälyagentit | 13 | ”kaksinkertaistunut noin seitsemän kuukauden välein (2019–2025)” | Vastaa METR 2025 -raporttia muistini mukaan. En voinut tarkistaa lähdettä verkosta. | – | – | Ei |
| Tekoälyagentit | 16 | ”11 puolesta, 2 vastaan, 3 tyhjää” | Symboleja on 11 + 2 + 3 = 16, mikä vastaa tekstiä | – | – | Ei |
| Reflective education | itsearviointitaulukko (FY8) | ”Einstein … sai siitä Nobelin palkinnon vuonna 1921” | Vuoden 1921 palkinto myönnettiin vasta 1922. Lause on tyypillinen yksinkertaistus esimerkinomaisessa itsearviointiväittämässä. | fi ”sai vuoden 1921 Nobelin fysiikanpalkinnon” / en ”received the 1921 Nobel Prize in Physics” | Minor | Ei |
| Reflective education | FY2-taulukko | ”aineeseen siirtyvään **lämpöenergiaan**” / ”heat energy transferred to matter” | FY2 saa käyttää MAOL:n termiä ”lämpöenergia” (CLAUDE.md, P1), joten tämä on sallittu. ”Lämmöksi muuttumista” ei esiinny missään esityksessä (grep). | Ei pakollista. Halutessaan en: ”thermal energy”. | – | Ei |
| FLARE | 4 ja 8 | Energiatavoitteet (”energian siirtymisketjuja”, ”energian säilymisen”) | Fysiikan sisältö on oikein. Dioissa **ei ole vedenkeitintä eikä energiansiirtoketjun kuvausta** (grep ”keitin/kettle”: ei osumia), joten tarkistettavaa ei löytynyt. Dia 8 on pedagoginen kaavio. Dian 1 valokuvan lasku 120 km/h / 3,6 = 33,3… m/s on oikein. | – | – | Ei |
| Kiviruukin lukion painotus, kehitystyön organisointi | – | – | Ei fysiikan lukuja eikä väitteitä | – | – | Ei |

## 3) Merkinnät
- **Desimaalierotin:** fi-teksteissä käytetään kaikkialla pilkkua ja en-teksteissä pistettä (esim. ”9.81 m/s²”, ”98.1 N”, ”2.5 times”). Poikkeuksena ovat diojen 12 ja 13 opiskelijapaperit, ks. edellä.
- **Ohut väli ennen yksikköä:** esitysten HTML käyttää tavallista välilyöntiä (”2,0 s”, ”9,81 m/s²”). Sivuston LaTeX-sääntö koskee oppitunteja, ei esityksiä. Minor ja valinnainen: tavallinen välilyönti on hyväksyttävä, mutta `&#8239;` (kapea sitova väli) estäisi rivinvaihdon luvun ja yksikön väliin.
- **Lukujen ryhmittely:** ”9,806 65” ja ”6,674 30” on ryhmitelty SI-käytännön mukaan.
- **Vektorit:** esityksissä ei ole vektorimerkintöjä.
- **Merkitsevät numerot:** ainoat poikkeamat ovat dian 12 kohdat (999,36 mm ja ≈ 1 m). Muissa luvuissa (21 m/s, 2,6 nN, 248 N) merkitsevät numerot ovat oikein.

## Yhteenveto
- Ainoat korjattavat fysiikan ja matematiikan virheet ovat kielitietoisen esityksen dialla 12 (Major, fi ja en). Ne ovat luultavasti aitoja opiskelijavirheitä, mutta niitä ei ole merkitty kuten dialla 13. Korjauksen jälkeen dia 12 kannattaa katselmoida uudelleen.
- Kaikki muut tarkistetut luvut ovat oikein, ja Jupiter-esimerkki on yhtäpitävä simulaation kanssa.
- Vahvistamatta jäi: tekoälyagentit-esityksen METR-luku ja Bloomin sitaatit (reflective education) ovat fysiikan ulkopuolisia, eikä niitä tarkistettu verkosta.
