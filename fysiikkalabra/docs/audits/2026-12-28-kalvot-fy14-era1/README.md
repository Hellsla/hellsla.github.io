# FY14-kalvot sanastopalkilla, erä 1 (työjono 120)

Kolme EN+FI-esitystä hyväksytyn mallin (`fy14-fusion-reactions`, B 1124) mukaan: `fy14-nucleus`, `fy14-binding-energy`, `fy14-magnetic-confinement`. Vain kalvot, verkkosivut ennallaan. PR on luonnos; mitään ei julkaista ennen hyväksyntääsi.

Katsottavat: `<id>-kaikki.jpg`, `<id>-T.jpg`, `termit.md`, `suomennokset.md`.

| Esitys | Kalvoja | Kalvotesti (tämä kontti, Playwright) |
|---|---|---|
| fy14-nucleus | 16 | 323 läpi, 0 virhettä (1 varoitus: kalvolla 12 tyhjää 48 %) |
| fy14-binding-energy | 16 | 323 läpi, 0 virhettä |
| fy14-magnetic-confinement | 16 | 323 läpi, 0 virhettä |

Tiede- tai visuaalista arviota riippumattomalla agentilla ei ole tehty.

## Uudet piirrokset (`lessons/units/<id>/kalvot_figures.py`)
- **Ydin:** protoni + neutroni = ?, hiukkaset massoineen, kaksi hylkivää protonia, C-12 ja Pb-208, N/Z-pylväät sivun taulukosta, naapurit vastaan kaikki protonit, Fe-56 ja säde, tritium/helium-3, ¹⁷O.
- **Sidosenergia:** 2p+2n vastaan ⁴He, teekuppi, 1 u → 931,5 MeV, ⁴He, kaksi Fe-ydintä, sidososuuskäyrä, Meitnerin valokuva, laskelma virheineen.
- **Koossapito:** kaksi kenttää, protoni kentän suuntaan, nopeudet v ja 2v, deuteroni, peili ilman ratoja, Maan kenttä, renkaan ajautuminen, törmäykset ja turbulenssi, protoni ja elektroni.

## Uudet kysymysmuodot (sisältö sivulta, muotoilu minun)
- Ydin 3, 8: ennustetehtävät lyhennettyinä (8 kolmella vaihtoehdolla, sivulla neljä); 10: lyijy-208:n N/Z.
- Sidosenergia 4: ”Kuinka paljon painavampaa kuuma tee on?”; 14: ”Etsi virhe” **ilman vaihtoehtoja** (ne eivät mahtuneet kalvolle).
- Koossapito 3, 9: ennusteet lyhennettyinä (vaihtoehdot ilman perusteluja); 14: sivun tarkistuskysymys 3 ilman vaihtoehtoja; 15: ”etsi virhe” ilman vaihtoehtoja.

## Huomattavaa
- Sivuilla en havainnut sisäisiä ristiriitoja.
- **Sidososuuskäyrä** (kalvot 11 ja 15) on piirretty sivun Explorerin aineistosta `nuclides.json`, koska sivulla ei ole valmista käyrää. Merkityt luvut ovat sivun tekstistä.
- **Ajautumiskuva** (koossapito 13): sivu sanoo vain, että ionit ja elektronit ajautuvat eri suuntiin; ylös/alas on kuvan valinta.
- Ennusteiden vastaus paljastuu samalla kalvolla (kuten mallissa).
- T-näkymässä kuvien tekstit jäävät englanniksi, osassa kaavoja on desimaalipiste ja vastausrivin kirjain puuttuu (jaettu koneisto, sama kuin mallissa).
- Joillakin ennustekalvoilla kuva on pienehkö, koska vaihtoehdot vievät tilaa.

## Epävarmat suomennokset
stabiili, Q-arvo, ruuviviiva, magneettinen peili, Lorentzin voima, häviökartio, säteilyvyö, torus, ajautuminen, koossapito, epävakaus (ei esiinny sivuston teksteissä) sekä kallistuskulma (= pitch angle; löytyy sivustolta, mutta ehkä muussa merkityksessä) ja gyrosäde (vain muistiinpanoissa).
