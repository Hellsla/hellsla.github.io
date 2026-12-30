# FY8: pienet korjaukset (haara `claude/fy8-pienet-korjaukset`, PR #2222)

Hyväksyntä: koordinaattori, valtuutus B 910 (odottaa). Vain FY8:n omia tiedostoja.

## Tehdyt muutokset

| # | Paikka | NYT | UUSI | Perustelu |
|---|---|---|---|---|
| 1 | fy8-9, lesson.md (fi, selko) | Noin kuinka monta hajoamatonta ydintä on jäljellä 6 h:n kuluttua? | Kuinka monta hajoamatonta ydintä on suunnilleen jäljellä 6 h:n kuluttua? | Kömpelö kysymys. Englanti ("About how many") on hyvä, ei muutu. |
| 1b | fy8-11, inquiry.json (fi, selko) | Kuinka monta neutronia ketjussa suunnilleen on 30 sukupolven kuluttua? | Kuinka monta neutronia ketjussa on suunnilleen 30 sukupolven kuluttua? | Sama vika; haku FY8:n fi- ja selkoteksteistä löysi vain nämä kaksi. |
| 2 | fy8-8, kuva `chart` (fi, en, selko) | liian vähän: β⁺ | liian vähän / neutroneja: β⁺ (kahdella rivillä) | Työjono 117.13. Kahdella rivillä, ettei teksti mene katkoviivan N = Z päälle (sama asettelu kuin kalvoilla). |
| 2b | fy8-8, `chart`:n tekstivastine | … ydin hajoaa beeta plus -hajoamisella. | … ydin hajoaa beeta plus -hajoamisella tai elektroninsieppauksella. (en: "or electron capture") | Kuva ei ollut täydellinen: luvun teksti opettaa elektroninsieppauksen. Näkyvään kuvaan sitä ei lisätty (ks. ehdotukset). |
| 4a | fy8-s3, GM-kuvan tekstivastine (fi, en, selko) | Mittanauha näyttää … / A tape measure shows … | Mittaviivat näyttävät … / Dimension lines show … | Kuvassa on mittaviivat, ei mittanauhaa. |
| 4c | sovella s3 b, kriteeri graph_fit (selko) | Piirtää suoran, joka sopii kaikkiin pisteisiin, ja jatkaa sitä r-akselille asti. | Suora sopii kaikkiin pisteisiin, ja sitä on jatkettu r-akselille asti. | Kriteerit on muualla kirjoitettu minämuodossa tai toteamuksina, ei 3. persoonassa. |
| 4c | sovella s3 b, leikkauskohta (selko) | Lukee tai laskee leikkauskohdan r-akselilla sovitetulta suoralta … | Leikkauskohta r-akselilla on luettu tai laskettu sovitetulta suoralta … | Sama. |
| 4c | sovella s4 c, kriteeri equation (selko) | Ratkaisee ajan kaavasta … | Aika on ratkaistu kaavasta … | Sama. |
| 5a | fy8-16, inquiry.json ja exercises/solutions.md (selko) | niin kauan, kuin | niin kauan kuin | Ylimääräinen pilkku (kaksi kohtaa). |
| 5b | fy8-16, ennuste 2, johdanto (fi, en, selko) | Lähes kaikki galaksit loittonevat meistä, ja sitä nopeammin, mitä kauempana ne ovat. Mikä selitys sopii havaintoon? | Lähes kaikki galaksit loittonevat meistä. Mikä selitys sopii havaintoon? | Johdanto paljasti ennusteen 1 vastauksen. |
| 5c | fy8-16, ennuste 2, vaihtoehto 3 (fi, en, selko) | Linnunradan painovoima hylkii muita galakseja, ja hylkiminen on sitä suurempi, mitä kauempana ne ovat. | Linnunradan painovoima hylkii muita galakseja ja työntää niitä poispäin. (en: "…repels the other galaxies, pushing them away.") | Sama vuoto toisesta kohdasta; vaihtoehdon palaute pätee yhä. |
| 6 | fy8-11 L3-04, solutions.md (fi) | Kaksi … pistettä …, antaa suunnilleen saman suoran. | …, antavat suunnilleen saman suoran. | Työjono 104. Selko oli jo oikein. |
| 6 | fy8-11 L3-06, tehtäväteksti (fi, selko) | Näytteessä on yhtä radionuklidia. | Näytteessä on vain yhtä radionuklidia. | Työjono 104. Englanti ("a single") on jo oikein. |

## Tarkistettu, ei muutettu

- **Toleranssi 380 THz vs 366 THz.** Tehtävä on fy8-3-L3-04, ei fy8-7 (fy8-7:ssä ei ole THz-tehtävää). Avain 372,6 ± 2 % hyväksyy 365,15–380,05 THz. Tarkistin hyväksyy aina vähintään ±2 % (`templates/virhe.js`, `flJudge`), joten vain kurssin tiedostoilla ylärajaa ei voi kiristää: avaimella 366 kelpaisi 365 THz, joka ei riitä (raja 365,35 THz). Vaihtoehdot: (a) ei muutosta (suositus), (b) `"exact": true`, vastaus 366, jolloin myös 365,4 hylätään, (c) yksisuuntainen raja tarkistimeen (jaettu muutos, oma PR).
- **"Kysytty" kokeen tehtävässä 3 c.** fy8-k3 c: englannin ratkaisussa lukee "Find:", selkosuomessa "Kysytty:" kuten kaikissa selkoratkaisuissa. Englannin sisällöstä en löytänyt sanaa "Kysytty".

## Avoinna (lähde puuttuu)

- fy8-13, "liukusäätimellä asetettu annos": simulaation säätimet ovat etäisyys, lyijy ja aika; en löytänyt tehtävää, joka pyytää asettamaan annoksen.
- fy8-16, "tähdissä": kuvan `alkuaineet` nimiö on "neutronisieppaus tähdissä, supernovissa ja neutronitähtien törmäyksissä", kun teksti ja tekstivastine sanovat "punaisissa jättiläistähdissä". Sana "jättiläistähdissä" ei mahdu nykyiselle riville ilman uutta rivitystä.

## Ehdotukset (ei tehty; uusi teksti, tarvitsee hyväksynnän)

- fy8-8 `chart`: kolmas rivi "tai sieppaus" näkyvään kuvaan.
- fy8-16 `alkuaineet`: "punaisissa jättiläistähdissä, …" kolmelle tai neljälle riville.
