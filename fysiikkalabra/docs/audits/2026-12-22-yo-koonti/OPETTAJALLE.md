# YO-hakemisto 47.5: koonti opettajalle

Kuuden kurssipaketin ja FY6:n rivit ovat nyt tiedostossa `yo/tehtavat.json`. FY6:n 67 tarkistettua riviä (B 394) ovat ennallaan; kaikki muut rivit ovat `luonnos`, eikä niitä näytetä sivulla. Tämä tiedosto on tuotettu skriptillä `koosta.py`.

**Vastaamisen tapa:** "suositusten mukaan" hyväksyy taulukoiden A–D suositukset. Poikkeukset voi antaa numerolla (esim. "suositusten mukaan, paitsi A7"). Kohdan (b) aihetekstit hyväksytään erikseen.

## (a) Avoimet erimielisyydet

### A. Suositus muuttaa lukuja

Luvut ilman `fy`-etuliitettä. "Näkyy" = luku, jonka lopussa rivi olisi (luvuista viimeinen).

| Nro | Rivi | Nyt | Suositus | Näkyy nyt → jälkeen | Peruste |
|---|---|---|---|---|---|
| A1 | 2022-03 t9 9.2 | 2-5, 2-6, 3-15 | 2-4, 2-5, 3-15 | 3-15 | nettotuotto lasketaan lämpöarvosta |
| A2 | 2024-09 t11 11.1 | 1-3, 1-8, 5-8 | 1-3, 5-8 | 5-8 | lukematarkkuus on fy1-3:n asia |
| A3 | 2024-09 t11 11.3 | 1-4, 1-8, 5-8 | 1-4, 5-8 | 5-8 | kuvaajan sääntö on fy1-4:n asia |
| A4 | 2024-09 t11 11.4 | 1-4, 1-8, 5-8 | 1-3, 1-4, 5-8 | 5-8 | sovite on fy1-4:n asia |
| A5 | 2026-03 t2 2.1 | 1-4, 2-6 | 1-4 | **2-6 → 1-4** | pelkkä kuvaajan lukeminen |
| A6 | 2026-03 t2 2.2 | 1-4, 2-6 | 1-4 | **2-6 → 1-4** | pelkkä kuvaajan lukeminen |
| A7 | 2026-03 t11 11.3 | 1-2, 1-4 | 1-2 | **1-4 → 1-2** | yksikkötarkastelu |
| A8 | 2018-09 t11 11.5 | 3-7, 3-11 | 3-7 | **3-11 → 3-7** | tiivistyminen riittää |
| A9 | 2019-03 t2 2.2 | 3-12 | 3-8, 3-12 | 3-12 | tiheysero selittyy lämpölaajenemisella |
| A10 | 2020-09 t2 2.2 | 3-5, 3-6 | 3-6 | 3-6 | fy3-5 vain sivuaa |
| A11 | 2022-03 t11 11.2 | 7-9 | 3-12, 7-9 | 7-9 | lämpösäteily; kaava annetaan |
| A12 | 2022-09 t11 11.3 | 3-7, 3-12 | 3-12, 3-14 | **3-12 → 3-14** | lämpötasapaino olomuodon muuttuessa |
| A13 | 2023-03 t3 3.2 | 3-7, 3-11 | 3-7 | **3-11 → 3-7** | olomuodon muutos riittää |
| A14 | 2024-09 t10 10.1 | 1-4, 3-6, 3-12 | 1-4, 3-6 | **3-12 → 3-6** | lämmönsiirtymistapoja ei tarvita |
| A15 | 2026-09 t3 3.2 | 3-10, 3-11 | 3-5, 3-10, 3-11 | 3-11 | etumerkit nojaavat I pääsääntöön |
| A16 | 2019-03 t5 5.4 | 4-4, 4-5, 5-9 | 4-4, 4-5, 5-8 | **5-9 → 5-8** | voima ja jousimainen köysi |
| A17 | 2022-03 t6 6.7 | 5-10, 5-11 | 5-10 | **5-11 → 5-10** | taittuminen ei ole fy5-11:n sisältöä (koonnin otanta vahvisti) |
| A18 | 2023-03 t11 11.3 | 5-5, 5-6 | 5-5 | **5-6 → 5-5** | pelkät gravitaatiovoimat |
| A19 | 2025-09 t9 9.3 | 5-13, 5-14 | 5-10, 5-13 | **5-14 → 5-13** | seisova aalto |
| A20 | 2023-03 t9 9.2 | 8-4, 8-12 | 8-4 | **8-12 → 8-4** | ratkeaa annetulla sirontakaavalla ja energian säilymisellä; fy8-12:ta ei tarvita (FY8:n kokonaisluenta) |
| A21 | 2018-09 t10 10.1 | 5-4, 5-5, 5-6 | 5-3, 5-6 | 5-6 | sivuluku lisää |
| A22 | 2018-09 t10 10.2 | 5-4, 5-5, 5-6 | 5-3, 5-6 | 5-6 | sivuluku lisää |
| A23 | 2020-09 t10 10.5 | 7-1 | 7-1, 7-6 | **7-1 → 7-6** | selitys nojaa renkaan induktioon |
| A24 | 2022-09 t6 6.2 | 7-5 | 7-5, 7-7 | **7-5 → 7-7** | sama asetelma kuin kohdassa 6.1 |
| A25 | 2024-03 t7 7.1 | 7-6 | 7-5, 7-6 | 7-6 | pyörrevirrat syntyvät vuon muutoksesta |

### B. Suositus lisää rivin (vain toinen lukija otti)

| Nro | Rivi | Lisättävä luku | Näkyy nyt → jälkeen | Aihe | Peruste |
|---|---|---|---|---|---|
| B1 | 2018-09 t2 2.1 | 1-4 | 3-6 | kahvin lämpötila ajan funktiona mittaustuloksista | pelkkä kuvaajan piirtäminen |
| B2 | 2019-09 t2 2.2 | 1-4 | 3-13 | lämpötilan määritys kaasun paineesta | sovitesuoran käyttö, kuten kohta 2.1 |
| B3 | 2021-03 t10 10.2 | 1-7 | 3-8 | varaston veden tilavuuden muutos lämmetessä | massa ja tiheys |
| B4 | 2022-03 t11 11.1 | 2-8 | 8-2 | ilmakehän kaasujen absorptio Maan lämpösäteilyssä | kasvihuonekaasujen absorptio (rajatapaus) |

### C. Pidetään tiedosto ennallaan

| Nro | Asia | Rivit |
|---|---|---|
| C1 | FY1–FY2: lukujen joukko eroaa, pidetään ensimmäisen | 2021-03 t2 2.2; 2021-09 t2 2.1, 2.2; 2021-09 t9 9.2; 2022-03 t9 9.1, 9.3, 9.4; 2023-03 t2 2.1; 2024-03 t5 5.1; 2024-03 t8 8.3; 2024-03 t9 9.3; 2024-09 t11 11.5; 2025-03 t3 3.4; 2025-09 t2 2.1, 2.2; 2025-09 t3 3.1, 3.3; 2026-09 t2 2.1, 2.3 |
| C2 | FY1–FY2: vain ensimmäisellä, pidetään | 2020-03 t6 6.2; 2020-09 t4 4.1; 2020-09 t9 9.2; 2024-03 t9 9.4 |
| C3 | FY1: nopeuskuvaajan kulmakerroin (kiihtyvyys) pysyy FY1:ssä | 2023-03 t2 2.3; 2024-09 t2 2.1 |
| C4 | FY1–FY2: vain toisen lukijan 34 muuta riviä, ei lisätä | perusteet: docs/audits/2026-12-22-yo-fy1-fy2/README.md, kohta C |
| C5 | FY3: lukijat eri mieltä, pidetään ensimmäisen | 2018-09 t11 11.1; 2019-09 t2 2.1, 2.3; 2019-09 t9 9.2; 2020-03 t11 11.1; 2020-09 t2 2.1, 2.3; 2022-09 t10 10.3; 2022-09 t11 11.1, 11.2; 2023-03 t3 3.1, 3.7; 2024-03 t3 3.2; 2024-03 t8 8.4; 2025-03 t3 3.4; 2025-03 t9 9.2; 2025-09 t3 3.3; 2025-09 t9 9.1; 2026-03 t3 3.4 |
| C6 | FY3: vain toisen lukijan mekaniikkatehtävät, ei FY3-lukua | 2020-09 t4; 2023-09 t5 |
| C7 | FY3, periaate: vesi-, tuuli- ja bioenergia pysyy fy3-15:ssä | 2018-09 t9; 2019-09 t9; 2022-03 t9; 2023-09 t2 2.3 |
| C8 | FY3, periaate: ydinvoimala jää FY8:aan, ei FY3-lukua | 2019-03 t7; 2024-03 t8 |
| C9 | FY4: 12 näkyvään lukuun vaikuttavaa eroa, suositus on jo riveissä | docs/audits/2026-12-22-yo-fy4/README.md (myös 2022-03 t5 5.1 ja 2026-03 t4 4.1: ensimmäisen mukaan) |
| C10 | FY4: vain toisen lukijan rivit jätetty pois (sähkö, magnetismi, momentti, ympyräliike, värähtely) | sama README |
| C11 | FY4: vain ensimmäisellä, pidetään | 2023-03 t5 5.2; 2019-03 t5 5.6 (epävarma) |
| C12 | FY5: eri pääluku, pidetään ensimmäisen | 2019-09 t11 11.2; 2020-09 t9 9.2; 2021-03 t6 6.1; 2022-03 t6 6.1, 6.2; 2023-09 t9 9.3; 2025-09 t5 5.1 |
| C13 | FY5: sama pääluku, eri sivuluvut (muut kuin yllä), pidetään ensimmäisen | docs/audits/2026-12-22-yo-fy5/README.md, kohta B |
| C14 | FY5: vain toisen lukijan 16 riviä, ei lisätä (FY7-rivit voivat saada fy5-4:n vain sivulukuna) | sama README, kohta C |
| C15 | FY7: FY6:lla jo tarkistetut rivit, FY7-lukua ei lisätä (tehty koonnissa) | 2022-09 t4 4.2; 2023-09 t11 11.2; 2024-03 t6 6.3; 2026-09 t6 6.1 |
| C16 | FY1–FY3: 2025-03 t3 3.3 on FY6:lla tarkistettu, FY2- ja FY3-lukuja ei lisätä (näkyisi silti fy6-6:ssa) | 2025-03 t3 3.3 |
| C17 | FY7: eri lukujoukko, pidetään ensimmäisen | 2019-09 t6 6.3; 2020-03 t7 7.1; 2020-09 t10 10.1; 2024-03 t11 11.1; 2025-09 t11 11.1, 11.2; 2026-09 t7 7.1 |
| C18 | FY7: vain toisen lukijan 18 riviä, ei lisätä | docs/audits/2026-12-22-yo-fy7/README.md, kohta C |
| C19 | FY8: kymmenen erimielisyyttä, suositus on jo riveissä (2021-03 t11: ei FY8-lukua, 2022-03 t7 7.2 ja 2024-03 t9 9.4: ei riviä) | docs/audits/2026-12-22-yo-fy8/README.md |

Pelkkä pääluku eroaa (ei näy sivulla): 2019-09 t2 2.2 → 3-10; 2021-09 t9 9.1 → 3-6.

### D. Koonnissa havaitut

| Nro | Havainto | Rivit | Suositus |
|---|---|---|---|
| D1 | Väitetehtävä, jonka väitteitä YTL:n sivulla ei näy; aiheet ovat sisällöttömiä | 2025-03 t7 7.1, 7.2 | älä merkitse tarkistetuksi (jää luonnos) |
| D2 | Pisteytysohjeesta ei näe koejärjestelyn muutoksia; aiheet ovat lähes toistensa kopioita | 2020-03 t4 4.2–4.6 | tarkista vain 4.1; 4.2–4.6 jäävät luonnos |

FY8:n kokonaisluenta: kaikkien 17 kerran tehtävät 2–11 (170 tehtävää) luettiin toiseen kertaan kokonaan YTL:n sivutekstistä, ilman kuvia ja aineistoja. Puuttuvia FY8-rivejä ei löytynyt; yksi korjausehdotus on taulukossa A (2023-03 t9 9.2).

## (b) Uudet aihetekstit luvuittain

Vain ne, jotka olisivat luvun lopun lohkossa heti, jos kaikki rivit merkittäisiin tarkistetuiksi (enintään kuusi uusinta). FY6:n jo hyväksyttyjä tekstejä ei toisteta. Muut luonnosrivit (vanhemmat) eivät näkyisi.

### fy1-1 Fysiikka tieteenä ja maailmankaikkeuden mittasuhteet

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2022 kevät | 2.2 | fysiikan osa-alueet tuulivoimalan suunnittelussa |

### fy1-4 Graafinen esitys ja suoran sovittaminen

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 syksy | 2.1 | tennispallon ponnahduskorkeus ajan funktiona |
| 2026 syksy | 2.2 | aikarajan lukeminen mittauskuvaajasta |
| 2026 kevät | 7.1 | magneettikentän mittausaineiston graafinen esitys |
| 2026 kevät | 11.1 | karkean mittausvirheen tunnistaminen kuvaajan avulla |
| 2026 kevät | 11.3 | yksiköiden avulla puuttuvien tekijöiden päätteleminen |
| 2024 kevät | 2.1 | puristetun mehun tilavuus männän siirtymän funktiona |

### fy1-8 Oma kokeellinen tutkimus: suunnittelu, toteutus ja raportointi

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 syksy | 2.3 | kokeessa vakioina pidettävät muuttujat |
| 2026 kevät | 11.2 | suureiden välisten riippuvuuksien muodostaminen mittausaineistoista |

### fy2-3 Teho: $P = \Delta E/\Delta t$

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 kevät | 2.3 | tuulivoimalan tuottama energia tehosta ja ajasta |
| 2024 kevät | 9.2 | aurinkovoimalan suurin päivätuotanto tehokuvaajasta |
| 2024 kevät | 9.3 | suurimman tuotannon ajankohta ja kesto kuvaajasta |

### fy2-6 Energiantuotantotavat ja niiden vertailu

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 kevät | 2.1 | tuulivoimalan käynnistymisnopeus tehokuvaajasta |
| 2026 kevät | 2.2 | suurimman tehon tuulennopeudet tehokuvaajasta |
| 2026 kevät | 2.4 | tuulivoimalan tehomittausten hajonnan syyt |
| 2024 kevät | 9.1 | aurinkovoimalan tuotantoon vaikuttavat tekijät |
| 2024 kevät | 9.4 | aurinkopaneelin hyötysuhdetta rajoittavat tekijät |
| 2022 kevät | 2.1 | tuulivoimalan tehon riippuvuus roottorin pyyhkäisypinta-alasta |

### fy2-7 Energian siirtäminen: sähkö ja lämpö

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 syksy | 11.3 | häviöttömän sähkönsiirron hyödyt suprajohteilla |

### fy3-3 Termodynaaminen systeemi, tilanmuuttujat ja lämpötila

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 syksy | 3.1 | termodynaamisen systeemin tilanmuuttujien tunnistaminen |

### fy3-4 Paine ja hydrostaattinen paine

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2023 syksy | 10.1 | kokonaispaine veden alla syvyydessä |

### fy3-6 Aineen lämpeneminen ja jäähtyminen: $Q = cm\Delta T$

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 kevät | 3.1 | veden lämpötila ajan funktiona ja muutosnopeus sovitteesta |
| 2025 kevät | 3.2 | veteen siirtyvä lämpöteho muutosnopeudesta |
| 2021 syksy | 3 | lämmitysvastuksen teho veden lämpenemisen mittausdatasta |
| 2021 syksy | 9.2 | veden lämpötila ajan funktiona eri keittolevyillä |
| 2021 kevät | 10.1 | lämpövaraston veden lämpötilan nousu |
| 2020 syksy | 2.2 | kiuaskivien lämpötilan muutos energiatasapainosta |

### fy3-7 Olomuodon muutokset

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 syksy | 9.1 | kylläisen höyryn painekäyrä ja ulkoilman kastepiste |
| 2026 syksy | 9.4 | tiivistymisen luovuttama lämpöteho ilmastoinnissa |
| 2026 kevät | 3.1 | kylläisen höyryn paine faasikaaviosta |
| 2026 kevät | 3.2 | neste-höyrytasapaino suljetussa kapselissa |
| 2026 kevät | 3.3 | nesteen höyrystyminen paineen laskiessa |
| 2026 kevät | 3.4 | kapselin jäähtyminen nesteen höyrystyessä |

### fy3-8 Lämpölaajeneminen

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2021 kevät | 10.2 | varaston veden tilavuuden muutos lämmetessä |
| 2020 kevät | 3 | meriveden lämpenemisen ja lämpölaajenemisen vaikutus pinnankorkeuteen |

### fy3-10 Ideaalikaasun tilanyhtälö $pV = nRT$

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 syksy | 9.2 | ilmassa olevan vesihöyryn massa suhteellisesta kosteudesta |
| 2026 syksy | 9.3 | jäähtyvästä ilmasta tiivistyvän veden määrä |
| 2026 kevät | 3.5 | vapautuneen kaasun tilavuus tilanyhtälöllä |
| 2025 kevät | 9.4 | paineen muuttuminen kaasun lämmetessä vakiotilavuudessa |
| 2023 syksy | 10.2 | vereen liuenneen typen kuplien tilavuus |
| 2022 syksy | 11.4 | juoman jäähdyttäminen haihtumalla pitkässä putkessa |

### fy3-11 Kaasun tekemä työ ja lämpövoimakone

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 syksy | 3.2 | lämpövoimakoneen kiertoprosessin ensimmäinen työvaihe |
| 2026 syksy | 3.3 | kiertoprosessin isoterminen työvaihe |
| 2025 syksy | 3.2 | lämpöpumpun lämpökerroin ja veden lämmitysteho |
| 2025 syksy | 3.3 | lämpöpumpun energiavirtakaavio |
| 2025 kevät | 9.1 | kaasun paine ja sisäenergia nopeassa puristuksessa |
| 2025 kevät | 9.3 | kaasun laajeneminen, työ ja lämpötila |

### fy3-12 Lämmön siirtyminen, energiatasapaino ja ilmastonmuutos

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 kevät | 9.2 | laavan lämmönsiirtymistavat eri ympäristöissä |
| 2026 kevät | 9.3 | laavasta poistuva lämpövirta kuvaajan avulla |
| 2026 kevät | 9.4 | hitaasti virtaavan laavan hidas jäähtyminen |
| 2025 syksy | 3.1 | maalämmön energian alkuperä |
| 2025 kevät | 3.4 | veden lämmittämisen energiahäviöt |
| 2025 kevät | 9.2 | puristetun kaasun jäähtyminen vakiotilavuudessa |

### fy3-13 Absoluuttisen nollapisteen määrittäminen

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2019 syksy | 2.1 | kaasulämpömittarin paine lämpötilan funktiona ja sovite |
| 2019 syksy | 2.2 | lämpötilan määritys kaasun paineesta |
| 2019 syksy | 2.3 | absoluuttisen nollapisteen määritys ekstrapoloimalla |

### fy3-14 Lämpötasapaino olomuodon muuttuessa

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2023 syksy | 3 | jään ja veden lämpötasapaino, jään massan muutos |
| 2023 kevät | 10.1 | ominaissulamislämmön määritys kokeellisesti |
| 2023 kevät | 10.2 | sulamislämmön mittauksen virhelähteet |

### fy3-15 Energiantuotanto ja voimalaitosten hyötysuhde

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2022 kevät | 9.1 | bioetanolin energiantuotannon hyötysuhde pellolla |
| 2022 kevät | 9.2 | bioetanolin energiantuotto prosessienergiaan verrattuna |
| 2022 kevät | 9.3 | aurinkoenergian ja bioenergian tuoton vertailu |
| 2022 kevät | 9.4 | sähköauton akun massa etanolitankkiin verrattuna |
| 2021 syksy | 9.1 | keittolevyjen energiatehokkuuden vertailu kokeellisesti |
| 2021 kevät | 10.3 | energiavarastojen tarve uusiutuvan energian tuotannossa |

### fy4-1 Paikka, nopeus ja tasainen liike kuvaajina

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 syksy | 2.1 | kaltevassa putkessa liikkuvan kuulan matka ajan funktiona |
| 2023 kevät | 2.1 | raketin vauhdin graafinen esitys ajan funktiona |
| 2021 syksy | 2.1 | sulkapallon nopeuden esittäminen ajan funktiona |
| 2021 kevät | 2.1 | juoksijan väliaikojen graafinen esitys |
| 2021 kevät | 2.2 | väliajan lukeminen juoksun kuvaajalta |
| 2021 kevät | 2.3 | tasaisen loppuosan jatkaminen pidemmälle matkalle |

### fy4-2 Kiihtyvyys ja tasaisesti kiihtyvä liike

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 kevät | 4.2 | kiihdytysmatkan lukuarvo matalalla kentällä |
| 2026 kevät | 4.3 | ohuemman ilman vaikutus kiihdytysmatkaan |
| 2025 syksy | 2.2 | veteen osumisen ajankohta liikkeen mallin muuttumisesta |
| 2024 syksy | 2.1 | juoksijan kiihtyvyys vauhtikuvaajan lineaarisesta osasta |
| 2024 syksy | 9.1 | hyppijän nopeus paikkamittauksista |
| 2024 syksy | 9.3 | liikkeen mallin tunnistaminen ilmalennon aikana |

### fy4-4 Newtonin toinen laki

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2022 kevät | 10.3 | vierivän lieriön tukivoiman vaihtelu |
| 2019 kevät | 5.2 | benjiköyden löystyminen hypyn aikana |
| 2019 kevät | 5.6 | köyden jännittyneisyys benjihypyn aikana |

### fy4-5 Voimakuvio ja voimien yhteisvaikutus

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 kevät | 4.1 | lentokoneen kiihdytysmatka nostovoiman ja painon avulla |
| 2022 kevät | 5.1 | hissin kiihtyvyys ripustetun puhelimen vaakalukemista |
| 2021 kevät | 5.2 | toisen tilanteen voimakuvion valinta ja voimien nimeäminen |

### fy4-6 Paino, kitka ja kalteva taso

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 syksy | 11.1 | leijan langalla vedettävän tuolin voimakuvio |
| 2026 syksy | 11.2 | tuolin liukumiseen tarvittava lankavoima |
| 2025 syksy | 4.1 | jalkaprässin kelkan voimakuvio paikallaan |
| 2025 syksy | 4.2 | kelkan pitämiseen tarvittava voima kaltevilla kiskoilla |
| 2024 syksy | 4.1 | kaltevalla pinnalla liukuvan lohkareen kiihtyvyys kitkan kanssa |
| 2024 kevät | 4.2 | liukuvan curlingkiven voimakuvion valinta |

### fy4-7 Liike-energia, potentiaalienergia ja mekaaninen energia

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 syksy | 4.3 | kelkan nostamiseen kuluva keskimääräinen teho |
| 2024 syksy | 4.2 | liukuvan kappaleen liike-energia ajan funktiona |
| 2020 syksy | 4.1 | jousen jännittämiseen tehty työ voiman kuvaajasta |
| 2019 kevät | 5.1 | benjihypyn alin kohta liikettä kuvaavan kuvaajan perusteella |

### fy4-8 Mekaanisen energian säilyminen ja energiaperiaate

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2024 kevät | 10.2 | leikkiauton radan vastusvoimien työ energiaperiaatteella |
| 2023 syksy | 5.1 | polttoaineen kulutusero ylämäkeen ja alamäkeen ajettaessa |
| 2023 syksy | 5.2 | ajonopeuden vaikutus kulutuseroon vastusvoimien kautta |
| 2020 syksy | 4.2 | nuolen suurin lähtönopeus työ-energiaperiaatteella |
| 2019 syksy | 4.1 | hiihtäjän nopeus kitkallisen mäen lopussa energiaperiaatteella |
| 2019 syksy | 4.2 | liukumismatka tasamaalla mäen kaltevuuden funktiona |

### fy4-9 Liikemäärä ja impulssi

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 syksy | 11.3 | tuulen nopeus ilmavirran liikemäärän muutoksesta |

### fy4-10 Liikemäärän säilyminen ja yksiulotteiset törmäykset

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 kevät | 11.3 | törmäyksen nopeusmuutos liikemäärän säilymisen mukaan |
| 2025 kevät | 11.4 | törmäyksessä sinkoutuvan aineen vaikutus liikemäärään |
| 2019 kevät | 4.2 | liikemäärän ja liike-energian säilymisen tarkistaminen vaunukokeessa |

### fy4-12 Kahden kappaleen liikkeiden vertailu

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2024 syksy | 2.2 | kahden juoksijan kulkema matka vauhtikuvaajien avulla |
| 2024 syksy | 2.3 | ohituskohta kahden juoksijan vauhtikuvaajista |

### fy4-13 Liikeyhtälö kytketyille kappaleille

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 syksy | 4.1 | riippuvan lankun voimakuvio |
| 2026 syksy | 4.2 | lankulla olevan punnuksen voimakuvio |
| 2026 syksy | 4.3 | punnuksen pienin massa kytketyn järjestelmän tasapainossa |
| 2022 syksy | 3.1 | vaijerivoimat kiihtyvässä vastapainohississä |
| 2022 syksy | 3.2 | hissin nopeus ja moottorin teho kiihdytyksen aikana |
| 2020 kevät | 2.1 | narulla kytketyn laatikon ja punnuksen voimakuviot |

### fy4-14 Ilmanvastus ja putoaminen ilmassa

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 syksy | 2.3 | kuulan rajanopeus vedessä kuvaajan suorasta osasta |
| 2024 kevät | 4.1 | lentävän nuolen voimakuvion valinta |
| 2021 syksy | 2.2 | lakikorkeus ja rajanopeuden aikaväli nopeuskuvaajasta |
| 2021 syksy | 2.3 | sulkapallon ilmanvastuskertoimen määrittäminen voimatasapainosta |
| 2021 kevät | 5.1 | oikean voimakuvion valinta ja voimien nimeäminen |
| 2020 kevät | 6.1 | ilmanvastuksen määrittäminen hypyn tasaisen loppuvaiheen kuvaajasta |

### fy4-15 Vesi- ja tuulivoima energian muuntajina

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2023 syksy | 2.3 | vesivoimalan virtaaman potentiaalienergia vuorokaudessa |
| 2019 syksy | 9.1 | tuulivoimalan energian muuntuminen tuulesta sähköksi |
| 2019 syksy | 9.2 | tuulen liike-energian teho roottorin pinta-alan läpi |
| 2019 syksy | 9.3 | tuulivoimalan suurin teoreettinen hyötysuhde |
| 2019 syksy | 9.4 | tuulivoimalan todellinen hyötysuhde mittausdatasta |
| 2018 syksy | 9.1 | vesivoimalan energiamuutokset yläaltaasta turbiiniin |

### fy4-17 Noste

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 syksy | 9.1 | sukeltaneeseen kalaan kohdistuva kokonaisvoima |
| 2025 syksy | 9.2 | kelluvuuteen tarvittava lisäilma uimarakossa |
| 2025 kevät | 4.1 | heliumpallon voimakuvio katossa |
| 2025 kevät | 4.2 | heliumpallon kattoon kohdistama voima nosteen avulla |
| 2025 kevät | 4.3 | nousevan pallon ilmanvastus tasaisen nopeuden vaiheessa |
| 2024 kevät | 4.3 | vedessä vedettävän poijun voimakuvion valinta |

### fy5-1 Momentti: voiman kiertävä vaikutus

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2023 syksy | 9.3 | nosturin kehittäminen raskaampia kuormia varten |

### fy5-2 Kappaleen tasapaino: voimat ja momentit

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 kevät | 5.1 | nosturin telojen maahan kohdistamat voimat |
| 2025 kevät | 5.2 | nosturin kaatumisen syy ja estäminen |
| 2023 syksy | 9.1 | juoksupyöränosturin momentit ja kävelijän asema |
| 2021 kevät | 9.1 | seinään tuetun sauvan tasapainon rajakulma |
| 2021 kevät | 9.2 | tasapainossa olevan sauvan tukivoimat ja köyden jännitys |
| 2018 syksy | 4.1 | tukin kääntäminen pinon reunan varassa momenttiehdon avulla |

### fy5-3 Ympyrärata: jaksonaika ja ratanopeus

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2024 kevät | 5.2 | eksoplaneetan kiertoaika himmenemisten perusteella |
| 2023 syksy | 9.2 | kuorman nousunopeus pyörän kierrosajan avulla |

### fy5-4 Normaalikiihtyvyys ja ympyräliikkeen liikeyhtälö

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 kevät | 10.1 | ilman liike pyöritettävässä putkessa |
| 2024 kevät | 10.1 | pienin nopeus pystysuoran silmukan huipulla |
| 2024 kevät | 10.3 | silmukoiden läpäisy, kun energiaa kuluu vastusvoimiin |
| 2021 syksy | 5 | keinun narujen suurin jännitys ympyräliikkeessä |

### fy5-5 Kappaleiden välinen gravitaatiovoima

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2024 syksy | 5.1 | planeetan ja sen kuiden väliset gravitaatiovoimat |
| 2021 syksy | 11.3 | vesimassan aiheuttama muutos satelliitin putoamiskiihtyvyydessä |

### fy5-6 Satelliitit ja planeetat ympyräradalla

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 kevät | 11.1 | asteroidia kiertävän kuun ratanopeus kiertoajasta |
| 2025 kevät | 11.2 | kuun ratanopeuden muutos kiertoajan muuttuessa |
| 2024 syksy | 5.2 | planeetan massa sen kuiden ratojen avulla |
| 2024 kevät | 5.3 | eksoplaneetan voimakuvio ja ympyräradan säde |
| 2023 kevät | 11.3 | teleskooppiin vaikuttavat gravitaatiovoimat kiertoradalla |
| 2023 kevät | 11.4 | teleskoopin etäisyys ympyräliikkeen liikeyhtälöstä |

### fy5-7 Värähtelyn suureet: jaksonaika, taajuus ja amplitudi

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 kevät | 5.5 | värähtelyjakson aikana kuljettu matka |
| 2019 syksy | 11.1 | värähtelyn taajuus mitatusta kiihtyvyyskuvaajasta |
| 2019 syksy | 11.2 | kiven pysyminen paikallaan värähtelevällä alustalla |

### fy5-8 Jousivoima ja jousen energia

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 kevät | 5.6 | rinnan kytkettyjen jousien yhteinen jousivakio |
| 2026 kevät | 5.7 | peräkkäin kytkettyjen jousien yhteinen jousivakio |
| 2024 syksy | 11.1 | jousivoimatutkimuksen työselostus: mittaustarkkuus |
| 2024 syksy | 11.2 | jousivoimatutkimuksen työselostus: mittaussarjan toistettavuus |
| 2024 syksy | 11.3 | jousivoimatutkimuksen työselostus: kuvaajan piirtäminen |
| 2024 syksy | 11.4 | jousivoimatutkimuksen työselostus: jousivakion määrittäminen |

### fy5-9 Jousivärähtelijä ja heiluri

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 kevät | 5.1 | värähtelijän suurimman nopeuden kohta |
| 2026 kevät | 5.2 | värähtelijän suurin nopeus suureiden avulla |
| 2026 kevät | 5.3 | värähtelijän suurimman kiihtyvyyden kohta |
| 2026 kevät | 5.4 | värähtelijän suurin kiihtyvyys suureiden avulla |
| 2024 syksy | 9.2 | liikkeen mallin tunnistaminen trampoliinilla kosketuksen aikana |
| 2024 syksy | 9.4 | liikkeen tyypin vaihtuminen trampoliinihypyssä |

### fy5-10 Aaltojen synty ja eteneminen

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 syksy | 5.5 | pitkittäisen aallon aallonpituus metallijousessa |
| 2022 kevät | 6.1 | aaltojen korkeus ja amplitudi aineistosta |
| 2022 kevät | 6.2 | merenaaltojen taajuus aineistosta |
| 2022 kevät | 6.3 | merenaaltojen etenemisnopeus aineistosta |
| 2022 kevät | 6.4 | veden syvyyden yläraja aaltojen perusteella |
| 2022 kevät | 6.5 | veden syvyyden alaraja aaltojen perusteella |

### fy5-11 Aalto kohtaa esteen tai raon

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 syksy | 5.2 | mekaanisten aaltojen diffraktion käsite |
| 2026 syksy | 5.3 | rannan muotoutuminen kapean aukon läpi tulevista aalloista |
| 2022 kevät | 6.7 | aallon ominaisuudet rantaa lähestyttäessä |

### fy5-12 Aaltojen yhteisvaikutus: superpositio ja interferenssi

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 syksy | 5.1 | mekaanisten aaltojen interferenssin käsite |
| 2026 syksy | 5.4 | aaltokuvion synty aallonmurtajan ja laiturin välissä |
| 2025 syksy | 5.1 | kahden äänilähteen yhteisvaikutus paineen vaihteluna |
| 2025 syksy | 5.2 | kahden aaltolähteen interferenssi vedenpinnalla |
| 2025 syksy | 5.3 | aaltopulssin heijastuminen kiinteästä päästä |

### fy5-13 Seisova aalto: solmut, kuvut ja ominaistaajuudet

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 kevät | 10.2 | avoimen putken ominaistaajuuksien järjestysluvut spektristä |
| 2025 kevät | 10.3 | putken venyminen ominaistaajuuksien perusteella |
| 2025 kevät | 10.4 | pyörimisnopeuden vaikutus ominaistaajuuksiin |
| 2025 kevät | 10.5 | soivan yläsävelen määräytyminen ilman virtausnopeudesta |
| 2019 syksy | 5.1 | aallon nopeus kitaran kielessä perustaajuuden avulla |
| 2019 syksy | 5.2 | kielen kiristämisen vaikutus aallon nopeuteen ja taajuuteen |

### fy5-14 Ääni aaltona: korkeus, sointiväri ja Dopplerin ilmiö

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 syksy | 5.4 | äänen spektrin yhdistäminen painekuvaajaan |
| 2025 syksy | 9.3 | uimarakon resonanssitaajuus kaikuluotauksessa |
| 2023 syksy | 6.1 | äänen kuuleminen ja väliaine Marsissa |
| 2023 syksy | 6.2 | äänen nopeuden riippuvuus taajuudesta eri kaasukehissä |
| 2022 syksy | 7.1 | ääni mekaanisena aaltona puhelimen langassa |
| 2022 syksy | 7.2 | äänen kulkuaikaero langassa ja ilmassa |

### fy5-15 Intensiteetti ja desibeliasteikko

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2023 syksy | 6.3 | intensiteetin muutos intensiteettitason muuttuessa |
| 2023 syksy | 6.4 | puheen ja musiikin kuuleminen harvassa kaasukehässä |
| 2023 kevät | 6.1 | usean äänilähteen yhteinen intensiteettitaso |
| 2023 kevät | 6.2 | intensiteettitason laskun vaikutus intensiteettiin |
| 2023 kevät | 6.3 | etäisyys, jolla ääni vaimenee taustakohinan tasolle |
| 2022 syksy | 7.3 | äänen vaimeneminen langassa ja kuulumisen raja |

### fy5-16 Melu, akustiikka ja äänentoisto

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2023 kevät | 6.4 | ideaalimallin rajat äänen vaimenemisessa |

### fy5-17 Soveltava luku: ultraäänikuvaus ja maanjäristysaallot

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2021 kevät | 6.1 | maanjäristyksen etäisyys ja aallonpituudet kulkuajoista |
| 2021 kevät | 6.2 | pitkittäiset ja poikittaiset järistysaallot maapallon rakenteen tutkimisessa |

### fy6-6 Sähköteho ja vastuksen lämpeneminen

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 syksy | 6.2 | ionien massavirta työntövoimasta ja ionivirran sähköteho |

### fy6-7 Sähköenergia kotona

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2020 kevät | 11.3 | lämmitysvastuksen sähkövirta tehosta ja verkkojännitteestä |

### fy6-11 Homogeeninen sähkökenttä

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2024 kevät | 6.2 | varattuun hiukkaseen kohdistuva sähköinen voima |

### fy6-12 Potentiaalienergia ja potentiaali sähkökentässä

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2018 syksy | 8 | varatun pallon ja kuvun potentiaali sekä Coulombin voima |

### fy7-1 Magneetit, magneettinen dipoli ja magneettikenttä

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 syksy | 11.2 | leijuvan magneetin kääntämisen vaikutus |
| 2020 syksy | 10.5 | messinkitangon vaikutus renkaan lentoon |

### fy7-2 Varatun hiukkasen liike sähkö- ja magneettikentässä

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2023 syksy | 7.1 | deuteronin ja elektronin liike magneettikentässä |
| 2023 syksy | 7.2 | deuteronin liike samansuuntaisissa sähkö- ja magneettikentissä |
| 2022 kevät | 7.1 | sumukammion hiukkasen varaus ja massa magneettikentässä |
| 2022 kevät | 7.2 | hiukkasen kulkusuunnan päätteleminen radan kaarevuudesta |
| 2020 kevät | 9 | ionin ominaisvarauksen määrittäminen massaspektrometrilla |
| 2019 kevät | 6.1 | nopeusvalitsimen toimintaperiaate ja hiukkaseen vaikuttavat voimat |

### fy7-3 Virtajohtimen ja käämin magneettikenttä

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 syksy | 7.1 | turvaetäisyys voimajohdon magneettikentästä |
| 2026 syksy | 7.2 | vastakkaisvirtaisen johdinparin magneettikenttä |
| 2025 syksy | 11.5 | suprajohteen valinta voimakkaaseen sähkömagneettiin |
| 2020 syksy | 6 | sähkömagneetin rakentaminen pienten rautaesineiden poimimiseen |
| 2020 syksy | 10.4 | rautatangon magnetoituminen käämissä |

### fy7-4 Voima virtajohtimeen: sähkömoottori ja kaiutin

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2021 syksy | 7.1 | moottorin virtasilmukkaa pyörittävät voimat |
| 2021 syksy | 7.2 | virtasilmukan momentti kiertokulman funktiona |
| 2021 syksy | 7.3 | kommutaattorin merkitys tasavirtamoottorissa |

### fy7-5 Sähkömagneettinen induktio

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 syksy | 10.2 | vastuksen mitoitus induktiojarrun vakionopeudelle |
| 2026 kevät | 7.2 | auringonpurkauksen aiheuttama häiriö lennätinverkossa |
| 2026 kevät | 7.3 | suureen virtasilmukkaan indusoituva jännite ja virta |
| 2025 syksy | 7.2 | käämin sähkötehon lauseke magneetin nopeuden avulla |
| 2024 syksy | 7.1 | jännitteen synty lukulaitteen magneettikentässä olevaan käämiin |
| 2024 syksy | 7.2 | vastuksen vaihdon vaikutus indusoituneeseen jännitteeseen |

### fy7-6 Lenzin laki ja pyörrevirrat

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 syksy | 10.1 | kaltevilla kiskoilla vakionopeuteen päätyvä vaunu |
| 2025 syksy | 7.1 | käämiä lähestyvän magneetin liike-energian pieneneminen |
| 2025 syksy | 7.3 | magneetin liike johtavan putken sisällä |
| 2025 syksy | 11.1 | magneetin leijuminen suprajohteen päällä |
| 2024 kevät | 7.1 | pyörivien magneettien ja kuparilattian aiheuttama leijuminen |
| 2024 kevät | 7.2 | magneettisen leijumisen ja alustan aineen yhteys |

### fy7-7 Generaattori ja vaihtovirta

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2023 kevät | 7.1 | jännitteen synty käsikäyttöisessä generaattorissa |
| 2023 kevät | 7.2 | generaattorin huippujännitteen lausekkeen johtaminen |
| 2023 kevät | 7.3 | generaattorin jännite pyörimisnopeuden funktiona simulaatiossa |
| 2022 syksy | 6.1 | pyörivään silmukkaan indusoituva virta |
| 2018 syksy | 9.2 | voimalaitosgeneraattorin toiminta induktion avulla |
| 2018 syksy | 9.3 | vaihtojännitteeseen vaikuttavat tekijät sekä huippuarvo ja tehollisarvo |

### fy7-9 Sähkömagneettinen säteily ja mustan kappaleen spektri

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 kevät | 7.3 | valoa kuvaavan suureen nimeäminen |
| 2023 kevät | 11.1 | matalan lämpötilan merkitys infrapunahavainnoissa |
| 2022 kevät | 11.2 | maapallon pintalämpötila Wienin siirtymälailla |
| 2022 kevät | 11.3 | lämpösäteilyn alueellisiin eroihin vaikuttavat tekijät |

### fy7-10 Valon heijastuminen ja taittuminen

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 kevät | 7.1 | valon käyttäytymistä koskeva vertailu |
| 2025 kevät | 7.2 | toinen valon käyttäytymistä koskeva vertailu |
| 2025 kevät | 7.4 | valon suunnan muuttumista kuvaavan ilmiön nimeäminen |
| 2025 kevät | 7.5 | rajapinnan läpäisevää valoa kuvaavan ilmiön nimeäminen |
| 2025 kevät | 7.6 | aineen optista ominaisuutta kuvaavan suureen nimeäminen |
| 2019 kevät | 8.2 | kangastus viileän veden yläpuolella taittumisen avulla |

### fy7-12 Kokonaisheijastuminen ja valokuitu

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2019 kevät | 8.1 | kangastuksen synty kuuman pinnan yläpuolella |

### fy7-13 Valon interferenssi ja diffraktio

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 kevät | 7.7 | diffraktion aiheuttaman suunnanmuutoksen nimeäminen |
| 2024 kevät | 11.1 | kidetasoista heijastuvan säteilyn interferenssiehdon johtaminen |
| 2024 kevät | 11.2 | kidetasojen etäisyydet röntgendiffraktion maksimeista |
| 2020 kevät | 4.1 | ilmiö, jossa laservalo muodostaa täpläkuvion |
| 2020 kevät | 4.2 | muutoksen vaikutus valon diffraktiokuvioon |
| 2020 kevät | 4.3 | toisen muutoksen vaikutus diffraktiokuvioon |

### fy7-14 Ohuen kalvon interferenssi

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2022 syksy | 10.1 | saippuakuplan värit heijastuneessa valossa |
| 2022 syksy | 10.2 | värien häviäminen ennen kuplan puhkeamista |
| 2021 kevät | 7.1 | ohuen kalvon heijastusinterferenssin periaate |
| 2021 kevät | 7.2 | nestekalvon paksuus vahvistavan interferenssin avulla |

### fy7-16 Soveltava luku: langaton lataus, induktioliesi ja kuituyhteys

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2021 syksy | 9.3 | induktiolieden hyvän energiatehokkuuden syyt |

### fy8-2 Spektrit paljastavat atomin energiatasot

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 syksy | 8.3 | esimerkit säteilyn energian kvantittumisesta |
| 2022 kevät | 11.1 | ilmakehän kaasujen absorptio Maan lämpösäteilyssä |

### fy8-4 Valo ja elektroni aaltoina ja hiukkasina

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 syksy | 8.1 | esimerkit sähkömagneettisen säteilyn aaltoluonteesta |
| 2025 syksy | 8.2 | esimerkki säteilyn hiukkasluonteesta |
| 2024 kevät | 11.3 | elektronin nopeus, kun aineaalto vastaa röntgensäteilyä |
| 2019 kevät | 10.1 | molekyylien interferenssi kaksoisraossa |
| 2019 kevät | 10.2 | molekyylin nopeus aineaallon aallonpituuden avulla |

### fy8-8 Atomiydin ja radioaktiivinen hajoaminen

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 kevät | 8.1 | radonin alfahajoamisen hajoamisyhtälö |
| 2024 syksy | 8.2 | neutronin muuttuminen protoniksi |
| 2023 syksy | 8.1 | lääketieteellisen jodi-isotoopin hajoamisyhtälö |
| 2021 syksy | 10.1 | alfahajoaminen ja siihen liittyvän gammakvantin synty |
| 2021 kevät | 8.2 | hajoamissarjassa syntyvien hiukkasten lukumäärät |
| 2020 syksy | 7.1 | säteilylajien tunnistaminen hajoamiskaaviosta |

### fy8-9 Hajoamislaki ja puoliintumisaika

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 syksy | 8.2 | havaittujen fotonien määrän lauseke ja sovitus |
| 2026 syksy | 8.3 | aktivoinnissa syntyneiden radioaktiivisten ytimien määrä |
| 2026 kevät | 8.1 | puoliintumisajan ja hajoamisvakion yhteyden johtaminen |
| 2026 kevät | 8.2 | kahden lähteen puoliintumisajat aktiivisuuden muutoksesta |
| 2026 kevät | 8.3 | ytimien lukumäärien suhde aktiivisuuksista |
| 2022 syksy | 8.2 | radiohiiliajoituksen periaate |

### fy8-10 Massavaje ja ytimen sidosenergia

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 syksy | 8.1 | neutronin sieppauksessa syntyvä isotooppi |
| 2025 kevät | 8.3 | alfahajoamisessa vapautuva energia ja sen ilmenemismuoto |
| 2022 syksy | 8.1 | radiohiilen synty- ja hajoamisyhtälöt |
| 2022 kevät | 8.1 | neutronikaappauksen reaktioyhtälö |
| 2020 kevät | 10.2 | massan muuttuminen gravitaatioaaltojen energiaksi |
| 2019 syksy | 7.2 | hajoamisenergian vertailu mitattuun energiaspektriin |

### fy8-11 Fissio, fuusio ja ydinvoima

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2024 kevät | 8.1 | fissioiden määrä sekunnissa voimalan tehosta |
| 2024 kevät | 8.2 | polttoaineen massakato vuodessa |
| 2024 kevät | 8.3 | ydinpolttoaineen ja kivihiilen riittävyyden vertailu |
| 2024 kevät | 8.4 | hiili- ja ydinvoiman käytönaikaisten haittojen erot |
| 2023 syksy | 7.3 | plasman koossapito ja tiheys fuusioreaktorissa |
| 2021 syksy | 8.1 | fuusioreaktorin toimintaperiaate |

### fy8-12 Ionisoiva säteily ja elimistö

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2026 syksy | 8.4 | ilmaisimen havaitsemien fotonien osuus |
| 2026 kevät | 10.1 | mittausajan vaikutus gammaspektrin muotoon |
| 2026 kevät | 10.2 | näytteen fotonien havaintotaajuus taustasäteily huomioiden |
| 2026 kevät | 10.3 | lyijylevyyn absorboituvien fotonien osuus |
| 2026 kevät | 10.4 | lyijyn heikennyskerroin spektrimittauksesta |
| 2023 kevät | 9.1 | valosähköilmiö ja parinmuodostus gammasäteilyn vaimenemisessa |

### fy8-13 Säteilyannos ja säteilyturvallisuus Suomessa

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2025 kevät | 8.2 | hengitetyn alfasäteilijän vaarallisuus |
| 2021 kevät | 8.1 | radonin terveyshaitat |

### fy8-14 Säteily lääketieteessä ja teknologiassa

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2023 syksy | 8.2 | gammasäteilyn puoliintumispaksuus ja säteilylajien sopivuus hoitoon |
| 2023 syksy | 8.3 | odotusaika ennen kuin hoidettu potilas voidaan kotiuttaa |
| 2023 kevät | 8.2 | kahden kuvantamistavan vertailu säteilyturvallisuuden kannalta |
| 2023 kevät | 8.3 | röntgenkuvan kontrastin synty absorptioeroista |
| 2022 kevät | 8.2 | reaktiotuotteiden merkitys syöpäsolujen tuhoamisessa |
| 2022 kevät | 8.3 | neutronien tuottaminen reaktorissa ja hiukkaskiihdyttimellä |

### fy8-16 Maailmankaikkeuden kehitys

| Koe | Tehtävä | Aihe |
|---|---|---|
| 2024 syksy | 8.1 | neutronien osuus varhaisessa maailmankaikkeudessa |
| 2024 syksy | 8.3 | heliumytimen muodostumisen reaktioketju |
| 2024 syksy | 8.4 | alkuräjähdysmallin vertaaminen havaintoihin kevyistä alkuaineista |
| 2020 syksy | 11.1 | maailmankaikkeuden ikä ja kaukaisen galaksin havaitseminen |
| 2020 syksy | 11.2 | spektriviivan havaittu aallonpituus punasiirtymästä |
| 2020 syksy | 11.3 | galaksin etääntymisnopeus ja etäisyys Hubblen lailla |

**Huom. FY6:** jos kaikki luonnokset hyväksytään, näistä tarkistetuista riveistä tulee lukunsa seitsemänneksi tai vanhemmaksi eivätkä ne enää näy (luku ei muutu): ei yhtään.

## (c) Rivimäärät luvuittain

"Rivejä" = rivit, joiden näkymispaikka luku on (kaikki, myös luonnos); sivu näyttää niistä enintään kuusi.

| Kurssi | Luku: rivejä |
|---|---|
| FY1 | 1-1: 1, 1-2: 0, 1-3: 0, 1-4: 13, 1-5: 0, 1-6: 0, 1-7: 0, 1-8: 2 |
| FY2 | 2-1: 0, 2-2: 0, 2-3: 3, 2-4: 0, 2-5: 0, 2-6: 6, 2-7: 1, 2-8: 0 |
| FY3 | 3-1: 0, 3-2: 0, 3-3: 1, 3-4: 1, 3-5: 0, 3-6: 10, 3-7: 14, 3-8: 2, 3-9: 0, 3-10: 8, 3-11: 25, 3-12: 16, 3-13: 3, 3-14: 3, 3-15: 7, 3-16: 0 |
| FY4 | 4-1: 7, 4-2: 13, 4-3: 0, 4-4: 3, 4-5: 3, 4-6: 9, 4-7: 4, 4-8: 6, 4-9: 1, 4-10: 3, 4-11: 0, 4-12: 2, 4-13: 7, 4-14: 7, 4-15: 7, 4-16: 0, 4-17: 8 |
| FY5 | 5-1: 1, 5-2: 7, 5-3: 2, 5-4: 4, 5-5: 2, 5-6: 11, 5-7: 3, 5-8: 8, 5-9: 14, 5-10: 6, 5-11: 3, 5-12: 5, 5-13: 10, 5-14: 11, 5-15: 6, 5-16: 1, 5-17: 2 |
| FY6 | 6-1: 0, 6-2: 1, 6-3: 1, 6-4: 4, 6-5: 11, 6-6: 6, 6-7: 2, 6-8: 2, 6-9: 4, 6-10: 7, 6-11: 5, 6-12: 2, 6-13: 7, 6-14: 18, 6-15: 4, 6-16: 0 |
| FY7 | 7-1: 2, 7-2: 7, 7-3: 5, 7-4: 3, 7-5: 14, 7-6: 14, 7-7: 6, 7-8: 0, 7-9: 4, 7-10: 9, 7-11: 0, 7-12: 1, 7-13: 11, 7-14: 4, 7-15: 0, 7-16: 1 |
| FY8 | 8-1: 0, 8-2: 2, 8-3: 0, 8-4: 5, 8-5: 0, 8-6: 0, 8-7: 0, 8-8: 9, 8-9: 13, 8-10: 8, 8-11: 10, 8-12: 12, 8-13: 2, 8-14: 7, 8-15: 0, 8-16: 7 |

**Ei yhtään riviä:** fy1-2 Suureet, yksiköt ja SI-järjestelmä, fy1-3 Mittaaminen ja mittauksen luotettavuus, fy1-5 Tasainen liike – nopeus, paikka ja kuvaajat, fy1-6 Putoamiskiihtyvyys: $v = g\,t$, fy1-7 Tiheys: $m = \rho V$, fy2-1 Energialajit ja energian säilyminen, fy2-2 Energian muuntuminen ja yksikkö joule, fy2-4 Hyötysuhde, fy2-5 Polttoaineet ja lämpöarvo $E = Hm$, fy2-8 Energiantuotanto, ympäristö ja ilmastonmuutos, fy3-1 Voima vuorovaikutuksen mittana ja paino $G = mg$, fy3-2 Työ ja energia, fy3-5 Sisäenergia, lämpömäärä ja energian säilyminen, fy3-9 Kaasujen tilanmuutokset ja Boylen laki, fy3-16 Soveltava tunti: lämpöilmiöt arjessa, fy4-3 Vuorovaikutus ja voima: Newtonin ensimmäinen ja kolmas laki, fy4-11 Liikenneturvallisuus: jarrutus, turvavyö ja turvatyyny, fy4-16 Soveltava tunti: hissi, laskuvarjo ja kelkkamäki, fy6-1 Virtapiiri, sähkövirta ja jännite, fy6-16 Soveltava luku: sähköauto ja kodin sähköjärjestelmä, fy7-8 Muuntaja ja sähköenergian siirto, fy7-11 Dispersio: prisma ja sateenkaari, fy7-15 Valon polarisaatio, fy8-1 Valosähköinen ilmiö ja fotoni, fy8-3 Vetyatomin energiatasot ja Bohrin malli, fy8-5 Aaltomekaaninen atomimalli ja orbitaalit, fy8-6 LEDin valo ja Planckin vakion mittaaminen, fy8-7 Laser ja kvanttirakenteet, fy8-15 Standardimalli: perushiukkaset ja vuorovaikutukset.

**Alle kolme riviä:** fy1-1, fy1-8, fy2-7, fy3-3, fy3-4, fy3-8, fy4-9, fy4-12, fy5-1, fy5-3, fy5-5, fy5-16, fy5-17, fy6-2, fy6-3, fy6-7, fy6-8, fy6-12, fy7-1, fy7-12, fy7-16, fy8-2, fy8-13.
