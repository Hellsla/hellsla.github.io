# 71.4 — TSC-sivujen sisältö (B 340, osio A); PR #1214

Toimeksianto: `../../2026-12-09-tsc-sivut-toimeksianto.md`. Vain `jaksot/transatlantic/` (jakso.json, kuvat/) ja docs.

## Ennen–jälkeen
Joka muutettu teksti: [`before-after.md`](before-after.md) (generoitu jakso.jsonista; Lesson 2 ja Book Club ennallaan).

## Mitä tehtiin (A-kohdat)
| A | Tehty |
|---|---|
| 1 | Mission Control alkaa valokuvalla (ISS, rajattu vaakakuvaksi, lähde ja "cropped" kreditissä) ja yhdellä lauseella (vaaleanpunainen `periaate`): mitä tehdään ja kenen kanssa. Johdanto kirjoitettu opiskelijalle. Reittipiirros siirretty alemmas (`route`). |
| 2 | Osio "A trip to Orlando (planned)": joulukuu 2027, kuusi opiskelijaa ja kaksi opettajaa, noin 10 päivää, avoimet etukäteen ilmoitetut perusteet, vain jos rahoitus myönnetään (sanotaan kerran), mahdollinen vastavierailu keväällä 2028; 16 oppituntia on kokonaisia ilman matkaa. |
| 3 | "Your partners in Orlando": Pluris, Kennedy Space Center, Garage, rinnastus Ahjoon. |
| 4 | Mission Projects: "Safety and limits" ja "Before you plan on either" yhdeksi lyhyeksi kappaleeksi ("What you work with"); (?) pois; CanSat: tiimi voi jatkaa kilpailuun (planned); droonit: kerrotaan mitä tehdään (maarobotit, simulaatiot, mallit). |
| 5 | Projektien nimet tehtäviksi, kysymykset mitattavina; Missio A:n yritysnäkökulma (suunnittele, rakenna malli, pitchaa yrityksenä). |
| 6 | B2: Suomi–Florida-vertailu avoimella satelliittidatalla (Pluriksen ehdotus). |
| 7 | Pitch neljänneksi päätuotokseksi ("What you will make"). |
| 8 | Transatlantic Voices lehden suunniteltuna julkaisupaikkana. |
| 9 | "Where this can take you": koulupäivän esittelyt, haastattelut jatko-opintotoiveista, Aalto-tapaaminen (kaikki suunniteltuja), 1. periodi 2027–28, diplomipolut. |
| 10 | "Start with lesson 1" poistettu; "Where to start" -kortit: Flight Plan, Lesson 2, Mission Projects. Lesson 2:n sivua ei muutettu. |
| 11 | Blueprint: rivit 28–29 (osa 1), Q5, Q7, Q11 ja uusi osio 17 päätöksineen (2026-12-09, B 340). |

## Katselmointi (kolme käsin, paketti rakennetuista sivuista)
- [`science.md`](science.md): ensin FAIL (B1: lämpötila vs korkeus ei mitattavissa 20–50 m; korjattu: B1 kysyy painetta), korjausten jälkeen PASS.
- [`pedagogy.md`](pedagogy.md): PASS. Korjattu: varaumalause ("trip and return visit … only if funding is granted"), C2/D2/D3:n mitat, A1-nimi kuvatekstissä, Pluris esitellään B2:ssa, "What you work with" lyhyemmäksi.
- [`visual.md`](visual.md): PASS, vain Minor-huomioita.
- Deterministiset: `test_jaksot.py` OK; `check_layout.py` TSC-sivuille 360–1920 px OK.

## Ensimmäinen näkymä
`shots/`: `…-as-built` (nykyinen: jaetut huomautukset vievät tilan, kunnes 71.5 on mainissa), `…-without-notices` (huomautukset piilotettu CSS:llä = 71.5:n jälkeinen tila; ei oikea julkaistu sivu), `…-before`. 390 px: kuva, kuvateksti ja lause mahtuvat. 1280 px: kuva ja lauseen alku (lause katkeaa ruudun alareunaan; kuvaa ei voi pienentää ilman jaettua CSS:ää).

## Jätetty tekemättä ja miksi
- Huomautusten siirto ja kuvalähderivin lyhennys: 71.5 (jaettu, ensin). **Valmis kun -ehto (kuva ja lause ensimmäisessä näkymässä puhelimella) toteutuu vasta 71.5:n jälkeen.**
- local-courses.json:n kuvaus: 71.5 (B4).
- Book Club ja Lesson 2: ei muutettu (ei toimeksiannossa / ei lyhennetä).
- Perseverance-kuvatekstin "61 pictures" ja alt-tekstin "sun low": aiemmin yhdistettyä tekstiä, katselmoija ei voinut vahvistaa; tarkistettava NASA:n artikkelista.
- Lesson 2 sanoo yhä "A1, Habitat Insulation" (sivu ei ole minun muokattavissani); B3:n kuormitustapaus projektisivulle (ei uusia projektisivuja).
- Pedagogiikka-ehdotukset: "Where do I find?" -otsikko on jaettu rakenne; 12-osainen "What every project page will include" -lista jätetty (opettajan rakenne).
