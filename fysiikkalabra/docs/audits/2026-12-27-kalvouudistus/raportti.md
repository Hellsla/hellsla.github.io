# Oppituntikalvojen uudistus: ennen ja jälkeen (työjono 118, 2026-12-27)

Pilotit fy1-3, fy3-7 ja fy7-5 kielillä FI, EN ja EN+FI. Toimeksianto: `docs/briefs/oppituntikalvojen-uudistus-2026-12-27.md`,
ohje: `docs/KALVOT_DESIGN_GUIDE.md`, arviot: `arviot.md` tässä kansiossa.

**Ennen** = haaran `claude/kalvot-en-fi-laajennus` (#2169, `63d650190`) esitykset. **Jälkeen** = tämä pull request.
Luvut ovat mittauksia: `oppituntikalvot_laatu.py --root` (kalvot, sanat, tekstipainotteiset, ilman kuvaa, ennustukset),
klikkaustilat selaimessa eteen ja taakse (1280 × 720) ja kuvafunktioiden tulosteiden vertailu.

## Määrät

| Esitys | Kalvoja | Näkyviä sanoja | Sanoja / kalvo | Tekstipainotteisia | Ilman kuvaa | Ennustuksia | Tiloja (klikkaukset) |
|---|---|---|---|---|---|---|---|
| fy1-3 FI | 15 → 18 | 345 → 272 | 23,0 → 15,1 | 2 → 0 | 0 → 0 | 3 → 4 | 51 → 48 |
| fy1-3 EN | 15 → 18 | 552 → 417 | 36,8 → 23,2 | 5 → 0 | 0 → 0 | 3 → 4 | 51 → 48 |
| fy1-3 EN+FI | 15 → 18 | 895 → 687 | 59,7 → 38,2 | 0 → 0 | 0 → 0 | 3 → 4 | 51 → 48 |
| fy3-7 FI | 15 → 17 | 397 → 325 | 26,5 → 19,1 | 2 → 0 | 0 → 0 | 4 → 5 | 57 → 57 |
| fy3-7 EN | 15 → 17 | 624 → 460 | 41,6 → 27,1 | 5 → 0 | 0 → 0 | 4 → 5 | 57 → 57 |
| fy3-7 EN+FI | 15 → 18 | 1019 → 792 | 67,9 → 44,0 | 0 → 0 | 0 → 0 | 4 → 5 | 57 → 59 |
| fy7-5 FI | 16 → 18 | 394 → 284 | 24,6 → 15,8 | 2 → 0 | 0 → 0 | 3 → 3 | 63 → 54 |
| fy7-5 EN | 16 → 18 | 573 → 431 | 35,8 → 23,9 | 3 → 0 | 0 → 0 | 3 → 3 | 63 → 54 |
| fy7-5 EN+FI | 16 → 18 | 962 → 710 | 60,1 → 39,4 | 0 → 0 | 0 → 0 | 3 → 3 | 63 → 54 |

Kalvojen kuvat (puhelinversio samana kuvana):

| Esitys | Kuvia ennen → jälkeen | Uusia | Uudelleen piirrettyjä | Poistettuja |
|---|---|---|---|---|
| fy1-3 | 14 → 21 | 14 | 4 | 7 |
| fy3-7 | 14 → 18 | 6 | 5 | 2 |
| fy7-5 | 17 → 19 | 2 | 12 | 0 |

## Vaiheittaiset havainnollistukset ja merkittävimmät pedagogiset muutokset

Uusia simulaatioita tai liikkuvia animaatioita ei ole; kaikki uusi liike on opettajan klikkaamia vaiheita.

- **fy1-3:** epävarmuusväli ja oikea arvo yhdessä kuvassa; nollakohtaennuste; maalitaulut; ratkaisu kahtena kalvona;
  tulosten vertailu esimerkin jälkeen; suhteellisessa epävarmuudessa kysymys ennen kaavaa.
- **fy3-7:** lämpenemiskäyrä rakentuu vaihe vaiheelta hiukkaskuvan kanssa, ennuste ennen sulamista ja ennen kiehumista;
  olomuodon muutokset molempiin suuntiin; energiatikkaat mittakaavassa; kysytty käyrän osa korostuu; kiehuminen
  höyrynpaineen kuvaajasta ja höyrykuplasta; kastepiste kuvaajalta.
- **fy7-5:** Faradayn koe klikkaus kerrallaan ennen ennustetta; vuo ennen induktiota; vuon ja jännitteen kuvaajapari
  väli kerrallaan, induktiolaki viimeisenä.

## Fysiikka

Arvioijat eivät löytäneet vääriä lukuja. Korjatut virheelliset tai harhaanjohtavat kohdat: fy3-7:n rakentuvassa
käyrässä jää lämpeni loivemmin kuin vesi (nyt jää ja höyry noin kaksi kertaa jyrkempiä); fy1-3:n epävarmuusväli jätti
juuri näytetyn oikean arvon ulkopuolelle; fy7-5:n viimeisessä näkymässä lamppu paloi tekstin ”Pyörä seisoo” vieressä;
fy7-5:n neulan suunta ei vastannut jännitteen etumerkkiä.

**Opettajan huomattava:** fy7-5:n vuon kuvaajassa käämi poistuu kentästä välillä D kaksi kertaa nopeammin (+40 mV),
joten kuvaaja eroaa simulaatiosta (PR #2177).

## Arvioiden kohdat (`arviot.md`, rivin numero)

### fy1-3
Korjattu: 1, 2, 3, 4, 5, 6, 7, 9, 11, 12, 13, 14, 15.
- 8 osittain: tehtävä ja asetukset ovat muistiinpanoissa; simulaatio avautuu yhä arvolla n = 1.
- 10 osittain: aineisto on vino ja otsikko kysyy; kalvon 17 lukusuora on yhä pieni.
- Viimeistelykohtia (”polish”) ei ole käyty läpi.

### fy7-5
Korjattu: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 16, 17.
- 14 osittain: havainnot tulevat riveittäin kuvan viereen ja johtopäätös on isompi; neljää tapausta ei luetella ennen
  ensimmäistä klikkausta.
- 15 osittain: asettelu on tasapainotettu, mutta neljä silmukkakuvaa ovat yhä pieniä.
- 6 tarkistettu vain 1280 × 720 -koossa; 17:n työaikaa ei ole mitattu.
- Viimeistelykohtia ei ole käyty läpi.

### fy3-7
Korjattu: 1, 2, 3, 4, 5, 6, 7, 9, 11, 12, 14, 15, 17, 18, 19.
- 8 osittain: kuvaajalla on asteikko 0–3 kPa; kuvaa ei levennetty (leveämpi asettelu ylivuoti).
- 10 osittain: sanamuoto, perustelu ja kuplakuva lisätty; ilmanpaineen viiva on ensinäkymässä koordinaattorin
  aiemman pyynnön mukaan.
- 13 osittain: simulaatiokalvolle ei voi lisätä erillistä tekstiä, joten kysymys on otsikkona; simulaatio näyttää
  tasanteiden kestot ennen lämmitystä.
- 16 osittain: kiehumiskalvo on ”Tulkitse”, painekattila ”Sovella”, kooste ”Pohdi”; kiehumiskalvon kuva jää pieneksi.
- Viimeistelykohtia ei ole käyty läpi.

## Tunnetut puutteet

- EN+FI: kuvien sanat ovat vain englanniksi; simulaatiot ovat englanninkielisiä.
- EN+FI fy3-7: ”Sulamis- ja höyrystymislämpö” on jaettu kahdeksi kalvoksi, joista toinen jää puolityhjäksi.
- CI:n selaimessa fy3-7:n koostekalvon (FI, EN) kuvan asteikkoluku ”100” ylittää palstan reunan 2 px; tarkistin ilmoittaa
  siitä virheen. Kalvoa ei muutettu hyväksynnän jälkeen.
- Sivua ei ole tarkistettu tulostettuna eikä koko näytön tilassa; kaikkia kokoja ja kieliä ei ole kukaan lukija avannut.
- Opiskelijatestiä ei ole tehty.

## Visuaaliset testit

| Tarkistus | Ennen (#2169) | Jälkeen |
|---|---|---|
| `oppituntikalvot_laatu.py`, istunnon selain, 9 esitystä | 29 virhettä, 40 varoitusta | 0 virhettä, 18 varoitusta |
| sama CI:n kuvassa (`ci_env.py`), jälkeen-tila | – | 2 virhettä (fy3-7 kooste, yllä), 18 varoitusta |
| Taaksepäin klikkaaminen, tilat jotka eroavat | 0 | 0 |

## Muut esitykset ja yhteiset tiedostot

Kaikki muiden esitysten sivut (FI, EN, EN+FI) ovat tavu tavulta samat kuin #2169:n haarasta rakennettuina; kolme
pilottia ovat tavu tavulta samat kuin hyväksytyissä haaroissa. Ainoa muuttunut jaettu rakennustiedosto on
`oppitunti.css`: 39 uutta sääntöä tiedoston lopussa. Yksikään niiden valitsimista ei osu yhteenkään muiden esitysten
sivuun (597 sivua, tarkistettu selaimessa), joten niiden ulkoasu ei muutu.

Muut paikalliset testit: `test_oppituntikalvot.py` kaikille esityksille 90115 läpäisty, 2 hylätty (puuttuva `kJ/kg`
`kalvot_figures.json`:ssa, korjattu, fy3-7 778/778; fy8-11 ylitti 10 minuutin rajan kuormitetulla koneella, yksinään
727/727). `test_poista.py`, `test_ci_jobs.py` (388/388), `check_i18n.py`, `units.py check`, `reviews.py verify` ja
`figcat.py build --gate` menivät läpi.
