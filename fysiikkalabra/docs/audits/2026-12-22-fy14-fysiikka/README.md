# FY14 Road to Fusion: fysiikan tarkistus (työjono 97.8a, vain docs)

2026-12-22. Neljä science-reviewer-ajoa luki kaikki 29 yksikköä. Raportti ilman korjauksia: sisältöön, kuviin ja skripteihin ei koskettu; korjaukset kuuluvat 97.8b:hen. Fotonin turvallisuusohjeisiin ei ehdoteta muutoksia.

| raportti | yksiköt | virhe | ehdollinen väite | pieni |
|---|---|---|---|---|
| [A](A-kvantti-ydin.md) | kvantti ja ydin (6) | 3 | 8 | 12 |
| [B](B-aurinko-plasma.md) | Aurinko, plasma, koossapito (6) | 6 | 11 | 11 |
| [C](C-historia-iter.md) | historia ja ITER (8) | 3 | 5 | 6 |
| [D](D-yhteiskunta-fotoni-ranska.md) | yhteiskunta, Fotoni, ranska (9) | 5 | 7 | 3 |
| **yhteensä 80** | 29 | **17** | **31** | **32** |

Numerotehtävien vastausavaimista ei löytynyt virheitä (yksi pyöristys, D13). Ranskan kieltä ei arvioitu (tarkistaja ihminen, B 528).

## Vakavimmat (korjataan ensin)

- **A1** `binding-energy`: He-4:n ja neljän nukleonin *atomi*massat on merkitty *ytimen* massoiksi (4,002603 u; ydin 4,001506 u, NIST).
- **A2** `classical-limits`: punahehkuisen kappaleen spektrin näkyvälle alueelle yltää lyhytaaltoinen reuna, ei pitkäaaltoinen.
- **A3** `nucleus`, Isotope Builder: β-hajoamisteksti näytetään myös ytimille, jotka hajoavat muulla tavalla (H-4, He-5, Be-7, Be-8).
- **B1** `tokamak-stellarator`: W7-X:n eristevikoja käytetään todisteena 3D-kelojen tarkkuusvaikeudesta; lähteen mukaan ne eivät johtuneet siitä.
- **B2, B3** `fusion-reactions`: "plasmaa voi pitää vain sekunteja" (sekoittaa keston ja koossapitoajan); tunnelointi sijoitettu vallin väärään reunaan (3 fm, pitäisi alkaa noin 14 fm:stä).
- **B4** `magnetic-confinement`: peilikuvan rata on fysikaalisesti mahdoton.
- **C2, C3** `secret-fusion`, aikajana: ZETA-laskun johtopäätös väärä; NIF:n 2022 tulos verrataan polttoaineeseen, pitää verrata laserenergiaan.
- **D1** `fotoni`: "jokainen asema näyttää ei-klassisen tuloksen", mutta e/m-asema on klassista fysiikkaa.
- **D2, D4** `fusion-society`: "plasma on kuumin asia maapallolla"; kemiallinen energia "muutama eV per molekyyli" (bensiinillä noin 55 eV).
- **D3, C8** WEST-ennätys vanhentunut (38 min 42 s, joulukuu 2026).

## Lähteet ja rajaus 97.8b:lle

Kontista (curl) avautuvat vain en.wikipedia.org ja physics.nist.gov. WebFetchillä avautui lisäksi gov.uk. Seuraavia kokeiltiin ja ne estettiin ympäristön verkkoasetuksissa: iter.org, www.iter.org, www.cea.fr, filo.kit.edu, actu.epfl.ch, graphsearch.epfl.ch, www.sbfi.admin.ch, physicsworld.com, energynews.pro; curlilla myös euro-fusion.org, iaea.org, ccfe.ukaea.uk, lasers.llnl.gov, ipp.mpg.de, www-nds.iaea.org. **WebSearchin hakutulos ei ole luettu sivu**: alla "haku" = tuki hakutulosteesta, ei tarkistettu.

Tarkistettu avatulta alkuperäissivulta: **JET** 69 MJ, 0,2 mg polttoainetta, 5 s ([gov.uk, UKAEA 8.2.2024](https://www.gov.uk/government/news/jets-final-tritium-experiments-yield-new-fusion-energy-record)).

| väite (löydös, raporttien listat) | tarvittava sivusto | haku (ei tarkistettu) |
|---|---|---|
| ITERin aikataulu 2034 / 2036 / 2039 ja vuoden 2016 suunnitelma (C14, B10) | iter.org | tukee: iter.org:n baseline-tiedote 3.7.2024 |
| ITERin kustannukset 18–22 mrd €, lisäkulu, "tripled" (D10) | iter.org | osin: luvut eri ajoilta, lisäkulu 4,6 tai 5,4 mrd € lähteen mukaan |
| EU:n osuus 45,6 %, muut 9,1 %; jäsenmaiden määrä ja Sveitsin paluu (C5) | iter.org (Members) | tukee: 45,6 / 9,1 %, Sveitsi takaisin 1.1.2026 |
| Sähkön tarve 110–620 MW ja mihin "80 %" viittaa (C1) | iter.org (Power supply) | luvut ja "cooling water and cryogenic ≈ 80 %" näkyvät; 80 %:n rajaus (peruskuorma vai huippu) avoin |
| Pulssin pituus 400–600 s / 300–500 s (B9); plasman ja ilman tiheys (B8, C7); koneen mitat, kentät, lämmitystehot, moduulien asennus | iter.org | – |
| Tritiumin lähde ja varasto (C4, D-lista 5) | iter.org, iaea.org | – |
| "Yksikään laite ei ole tuottanut sähköä verkkoon"; fissiojätteen ja aktivoitumisen ajat (D7, D8) | iaea.org | – |
| JETin 59 MJ (2021), toiminnan loppu ja purku | euro-fusion.org | 69 MJ tarkistettu (yllä) |
| DEMOn aikataulu (2050-luku) | euro-fusion.org | – |
| WESTin ennätys 38 min 42 s; rajaus "tokamak" (D3, C8, D11) | cea.fr | tukee: CEA:n uutinen, 2 322 s, 4,6 GJ; päivä haussa 10.12., Wikipediassa 11.12. |
| NIF 8,6 MJ ja syttymisen määritelmät (B11) | lasers.llnl.gov | – |
| W7-X:n tulokset, viat (B1) | ipp.mpg.de | – |
| Helion 2028 vai 2029–2030, SPARC 2027 (D5, B17); FIA-kysely; Ember; STEP | yhtiöiden ja järjestöjen omat sivut | – |
| Fotonin asemat ja laitearvot | helsinki.fi | – |

**Verkko-oikeus:** ilman iter.org:ia ja cea.fr:ää 97.8b ei voi merkitä ITER- eikä WEST-väitteitä tarkistetuiksi. euro-fusion.org ja iaea.org koskevat harvempia väitteitä. Fysiikan virheet (A1–A3, B2–B4, D1, D2, D4) voidaan korjata ilman näitä.
