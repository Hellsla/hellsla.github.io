# FY14-kalvot sanastopalkilla, erä 2 (työjono 120.2)

Hyväksyttyjen mallien (B 1124, B 1131) mukaiset EN+FI-esitykset. Vain kalvot, verkkosivut ennallaan. PR on luonnos.

Katsottavat: `<id>-kaikki.jpg`, `<id>-T.jpg`, `termit.md`, `suomennokset.md`.

| Esitys | Kalvoja | Kalvotesti |
|---|---|---|
| fy14-sun-puzzle | 16 | 323 läpi, 0 virhettä |
| fy14-iron-curtain | 16 | 323 läpi, 0 virhettä |
| fy14-photoelectric | 16 | 323 läpi, 0 virhettä (1 varoitus: kalvolla 12 tyhjää 47 %) |
| fy14-plasma | 16 | 323 läpi, 0 virhettä |

Riippumatonta tiede- tai visuaalista arviota ei ole tehty.

## Uudet piirrokset (`lessons/units/<id>/kalvot_figures.py`)
- **Auringon arvoitus:** hiilinen Aurinko, kutistuva Aurinko painovoimanuolineen, vaaka, ytimen läpileikkaus, punainen jättiläinen; Eddingtonin valokuva sivulta.
- **Rautaesirippu:** muuri ja väite, magneettinen menetelmä ja karkuelektronit, Moskovan reitti, Doppler, spektrien leveydet, todistekortit, riippumaton varmistus; Artsimovitšin valokuva sivulta.
- **Valosähköinen ilmiö:** aallot, valokennot, fotonipaketit, pysäytysjännite, kalium, kahden pisteen kuvaaja, virhekortti, energiakaavio (piirretty uudelleen sivun kuvasta); Planckin ja Einsteinin valokuvat sivulta.
- **Plasma:** Auringon keskusta ja ITER, neljä olomuotoa, seitsemän ”plasmaa vai ei” -korttia, aurinkotuuli ja revontuliovaali, revontulien värit, ionien ja elektronien laatikko, Auringon ydin vastaan ITER, vuotava säiliö, kolmitulo, revontulivalokuva sivulta.

## Uudet kysymysmuodot (sisältö sivulta, muotoilu minun)
- **Aurinko:** ennusteet lyhennettyinä (”paras selitys” kolmella kuvavaihtoehdolla, sivulla neljä); ”todiste vai olosuhde” A/B-kuvakortteina; ”etsi virhe” ilman vaihtoehtoja.
- **Rautaesirippu:** ennusteet kolmella vaihtoehdolla (”mikä ratkaisi”, sivulla neljä), ”kuka uskoi” -muotoilu.
- **Valosähkö:** ennusteet kolmella vaihtoehdolla (ensimmäisessä sivulla neljä; toisen suomennos ”× 3”); ”Miksi suorat ovat yhdensuuntaiset?”.
- **Plasma:** ennusteet kolmella vaihtoehdolla; lajittelutehtävä kuvakortteina, vastaus kehyksinä; koossapitoaika ja kolmitulo vastauksineen samalla kalvolla. Sivun ”etsi virhe” -tehtävä jäi pois (16 kalvon raja).

## Huomattavaa
- **Sivujen välinen ristiriita:** `fy14-sun-puzzle` (tiivistelmä) sanoo, että Auringon ydin on ”vain” 15 miljoonaa K. `fy14-plasma` sanoo 1,57 · 10⁷ K, ja `fy14-fusion-reactions` sekä `fy14-quantum-tunnelling` 15,7 miljoonaa K (fusion-reactionsin avauskysymys ja palaute myös ”noin 15”). Aurinko-esitys ei sano ytimen lämpötilaa lainkaan; Plasma-esitys käyttää oman sivunsa arvoa. Kumpi on oikea muoto sivuille, on sinun päätöksesi.
- Plasma, kalvo 10: sivun taulukko antaa Auringon ytimelle 1,2 · 10³² ”hiukkasta” ja ITERille 1,0 · 10²⁰ ”ionia”. Kalvo vertaa kaikkia hiukkasia (ITER 2,0 · 10²⁰, ionit + elektronit). Että Auringon luku sisältää elektronit, ei lue sivulla; se on päätelty siitä, että p = nkT antaa sillä sivun paineen 2,7 · 10¹⁶ Pa.
- Plasma, kalvo 8: sivu antaa 100–150 km korkeudeksi, jossa elektronit osuvat ilmaan, ja sanoo punaisen valon syntyvän ”ylempänä” ilman lukua; kalvo noudattaa tätä. Koordinaattorin mukaan punainen syntyy noin 200 km:n yläpuolella, jolloin sivun muotoilu kannattaa tarkistaa. Sivua ei muutettu.
- Valosähkö, kalvo 12: kalvotesti varoittaa 47 % tyhjästä.
- Kuvien tekstit jäävät T-näkymässä englanniksi, osassa kaavoja on desimaalipiste ja vastausrivin kirjain puuttuu (jaettu koneisto, sama kuin erässä 1).
- Sanasto: uudet termit on lisätty `sanasto.json`:n loppuun, vanhoja ei muutettu.

## Epävarmat suomennokset
luminositeetti (säteilyteho), gravitaatiokutistuminen, logaritminen asteikko, karkuelektroni, Bohmin diffuusio, riippumaton varmistus, jarrujännite, kvasineutraalius, revontuliovaali, hiukkastiheys, energian koossapitoaika, kolmitulo, syttyminen.
