# Pedagogiikka-auditointi: units/fy14-binding-energy (en), kierros 1

VERDICT: PASS (ei Critical-löydöksiä; kaksi Major-löydöstä, jotka estävät tavoitetason 4 mitoissa 4–6)
CONTENT-HASH: 4c6b53fed45fe3e4

Arvioitu: unit.md, inquiry.json, teacher.md paketin mukaan (kuvat jätetty pois, simulaatiota ei avattu). Hash alussa ja lopussa sama.

## Critical
Ei löydöksiä.

## Major

**M1. Oppilas ei laske itse sidosenergiaa eikä B/A:ta; He-4 toistuu neljä kertaa.**
- Kohde: `mass-data`, Worked example, `find-error`, `pred-mass`, `check-2`, `dt-q`.
- Todiste: `mass-data` laskee He-4:n Δm:n (0.030377 u). Worked example laskee saman uudelleen ("Δm = 0.0304 u, B = 28.3 MeV, B/A = 7.07 MeV"). `find-error` ja `pred-mass` käyttävät taas He-4:ää. Muunnos B = Δm · 931.5 MeV/u ja jako A:lla on oppilaalla vain monivalinnassa `check-2` ("The mass defect of a deuterium nucleus is Δm = 0.002388 u"), jossa Δm on annettu. Ainoa itsenäinen MeV-lasku on `dt-q`, ja sen vihje 1 antaa kaavan "Q = (m_before − m_after)·c²" ja vihje 2 summan m_before.
- Vaikutus: mitta 4 (tehtävien laatu ja vaihtelu) jää tasolle 3. Kohtuullisen vaikeaa ydinlaskua (Δm → B → B/A toiselle ytimelle, esim. Fe-56 tai U-235, tai vertailu käyrään) ei harjoitella.
- Korjaus: lisää Sovella-vaiheeseen yksi avoin, osittain ohjattu tehtävä (esim. "Laske ³H:n B ja B/A annetuista massoista ja sijoita se käyrään"). Vähennä He-4:n toistoa, esim. vaihda `find-error` toiseen ytimeen.

**M2. Itsenäistä soveltamista ja datan tulkintaa ei ole tason 4 verran.**
- Kohde: koko yksikkö; `sovella/` sisältää vain `review/`, ja paketin deterministinen tarkistus sanoo: "sovella/tasks.json: No such file or directory". Sovella itsenäisesti -tehtäviä ei siis ole.
- Todiste: aidon siirron tehtäviä on yksi, `check-explain` ("Explain with the binding energy curve why a star cannot get energy by fusing iron"). Siinä on lauseenaloitukset ja kelvolliset havaittavat kriteerit. Muu on laskun toisto tai monivalinta. Data (`mass-data`) on AME2020-taulukko, merkitty "measured", mutta epävarmuutta ei käsitellä (se mainitaan vain ratkaisun reasonableness-kohdassa). Oppilas ei suunnittele vertailua: `explorer-text` nimeää valmiiksi "silver-107 or tin-120".
- Vaikutus: mitta 5 (YO-valmius) 3, mitta 6 (kokeellinen päättely) 3. Jos yksiköille ei vaadita tasks.json-tiedostoa, tämä on silti kapeus: ei monivaiheista tehtävää, jossa tulkitaan lähdeaineistoa.
- Korjaus: yksi monivaiheinen tehtävä aitoon aineistoon (esim. kolmen ytimen B/A-taulukko: päättele mitkä reaktiot vapauttavat energiaa ja laske Q yhdelle). Anna kaava vasta vihjeissä. Päätä, vaaditaanko yksikölle tasks.json.

## Minor

- **m1. Ennuste 2 ilman käyrää.** `pred-iron` ("two iron-56 nuclei ... fused into one nucleus with A = 112") pyytää perustelua, mutta oppilas ei ole nähnyt B/A-käyrää eikä aiempi yksikkö anna sitä. Vastaus on arvaus. Hyvä harhakäsitys on silti vaihtoehtona ("every fusion of two nuclei releases energy"). Korjaus: lisää kehotteeseen yksi vihje, esim. "Which is more tightly bound, a light or a medium-sized nucleus?" tai lyhennä perustelu valinnaiseksi.
- **m2. `check-3` on nimetty "Graph", mutta kuvaa ei ole.** Se testaa muistettuja arvoja (iron 8.79, uranium 7.59). Korjaus: näytä pieni käyrä tai taulukko, tai nimeä "Concept".
- **m3. `find-error` on valinnainen**, vaikka teacher.md nimeää atomi- ja ydinmassan sekoittamisen yleisimmäksi vaikeudeksi ("Mixing nuclear and atomic masses"). Korjaus: tee tehtävästä pakollinen tai kutsu sitä `dt-q`:n vihjeessä.
- **m4. Worked example, reasonableness.** "far larger than in any chemical reaction" jää ilman lukua. Lisää vertailu (esim. vedyn palaminen noin 1.5 eV/atomi). Perustelu "Three significant figures are enough, because 931.5 MeV/u is given to four and the result is used only to three" on kehämäinen; sano "tulos on annettu kolmella merkitsevällä numerolla, kuten aineisto".
- **m5. `check-explain`-malli** "the product would be heavier and less tightly bound, so it would have more mass than the fuel": "heavier" tarkoittaa kahta eri asiaa (enemmän nukleoneja / enemmän massaa). Korjaus: "the product would have a lower B/A, so its mass would be larger than the mass of the two iron nuclei".
- **m6. Q = B_after − B_before** esitetään yhtälönä ilman perustelua (miksi atomimassojen erotus on sama kuin sidosenergioiden erotus). Yksi lause riittäisi. Tämä pitää mitan 2 tasolla 4.

## Havaittua hyvää
- Johdantokysymys, kaksi ennustetta, joissa jokaisella vaihtoehdolla on oma palaute (esim. "Mass and energy together are conserved, not mass alone"), ja palaaminen ennusteisiin sulkevat kehyksen.
- Ennuste 1 testataan mass-datalla, ennuste 2 selaimella: kumpikin voi kumoutua (hopea-107 8.55 MeV < Fe 8.79 MeV).
- Distraktorit ovat harhakäsityksiä (energian varasto, nukleonien tuhoutuminen). Kieli ja teoria ovat yhtäpitäviä; tuntisuunnitelma (75 min) on realistinen.
- Työmäärä sopii yhdelle oppitunnille.

## Scores
| Dimensio | Pisteet | Perustelu |
|---|---|---|
| 2 Käsitteellinen selkeys | 4 | Ydinajatus, esimerkki, harhakäsitys ja käyrä selkeitä; Q = ΔB asserted (m6). |
| 3 Pedagoginen vaikuttavuus | 4 | Ennustukset kumottavissa, palaute korjaa; ennuste 2 ilman pohjaa (m1), tutkimus ohjattua. |
| 4 Tehtävien laatu ja vaihtelu | 3 | M1: B ja B/A vain monivalinnassa, He-4 toistuu. |
| 5 YO-valmius | 3 | M2: ei tasks.json:ia, yksi siirtotehtävä (`check-explain`). |
| 6 Kokeellinen päättely | 3 | Data annettu ja tulkittu osin, epävarmuutta ei käsitellä, vertailu valmiiksi nimetty. |

Tavoite (vähintään 4 kaikissa) ei täyty mitoissa 4–6.
