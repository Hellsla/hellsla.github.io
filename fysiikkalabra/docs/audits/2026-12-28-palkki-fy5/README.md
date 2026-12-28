# FY5: sanastopalkki EN+FI-kalvoille (työjono 122, opettaja 2026-12-28)

`kalvot_sanasto.json` lisätty 16 lukuun (fy5-1…11 ja fy5-13…17; fy5-12:ssa palkki oli jo). Suomen- ja englanninkieliset
esitykset, `kalvot.json`, kuvat, skriptit ja tyylit eivät muutu. Mitään ei julkaista tässä PR:ssä erikseen.

## Kuvat
- `<esitys>-kaikki.jpg`: kaikki EN+FI-kalvot, kaikki vaiheet näkyvissä (1920 × 1080).
- `T-fy5-8-pari.jpg`: T-näkymä (suomennos).
- `termit.md`: kaikki termirivit: kalvo, askel, englanti, suomi ja lähdetiedosto.

## Luvut
- 16 esitystä, 249 kalvoa: palkki 214 kalvolla, 35 ilman. 512 termiriviä, keskimäärin 2,4 palkillista kalvoa kohti, enintään 4.
- `sanasto.json`: 164 uutta termiä yhtenä lohkona tiedoston lopussa; vanhoja ei muutettu.
- `test_oppituntikalvot.py --deck <id>`: kaikki 16 esitystä läpi, 0 virhettä.
- Silmämääräisesti: kaikki koontikuvat käyty läpi, palkki ei mene päällekkäin eikä leikkaa tekstiä.

## Palkki jätetty pois tilan tai rakenteen vuoksi
- Symboliluettelokalvot, joilla palkki pienentäisi tekstin alle 36 px:n (todettu testillä): fy5-4 `kaava`, fy5-5 `laki`,
  fy5-6 `ratanopeus`, fy5-8 `harmoninen`, fy5-9 `jousi`.
- Samanlaiset kalvot, jätetty pois ennalta testaamatta: fy5-10 `perusyhtalo`, fy5-11 `heijastuslaki`, fy5-13 `kieli-kaava`,
  fy5-15 `intensiteetti`, fy5-16 `vertailuaika`.
- fy5-2 `kantaja-paahan`: palkki leikkasi sisällön.
- fy5-6 `malli` ja fy5-8 `yhteenveto`: termit ovat vasta luettelossa, joka paljastuu kohta kerrallaan; palkki muuttaisi
  paljastusta tai näyttäisi termin liian aikaisin.
- fy5-16 `kaiutin`: vain kaksi termiä (neljä ei mahtunut).
- Muilla palkittomilla kalvoilla (simulaatiot, avauskysymykset ym.) ei ole tarpeellista termiä.

## Viiva rivin lopussa (suomenkielinen sana alkaa seuraavalta riviltä)
Yhteisen tyylin asia, ei korjattu. Kalvonumerot:
fy5-7: 3, 11, 12 · fy5-8: 2, 12 · fy5-9: 7, 16 · fy5-10: 4 · fy5-11: 2 · fy5-13: 1, 4 · fy5-14: 1, 2 · fy5-16: 1, 8.

## Epävarmat (opettajalle)
- **opposite phase – vastakkaisvaihe**: sivusto käyttää muotoja "vastakkaisvaiheinen" ja "vastakkaisessa vaiheessa".
- **pitch – äänenkorkeus**: fy5-13 sanoo "sävelkorkeus", fy5-14 "äänenkorkeus".
- **gravitational force**: fy5-3 "vetovoima", fy5-5 ja fy5-6 "gravitaatiovoima" (kumpikin oma terminsä, luvun sanan mukaan).
- **speed**: "vauhti", "ratanopeus" tai "aallon nopeus" (speed of a wave) luvun tekstin mukaan.
- **period**: "kierrosaika" (fy5-3; luvun nimessä "jaksonaika") ja "jaksonaika" (fy5-7 eteenpäin).
- **sonar** ja **echo sounder**: kumpikin "kaikuluotain".
- Lähdetiedosto `termit.md`:ssä on koneellinen vartalohaku; se ei yksin osoita, että sivusto esittää sanat parina.

## Havaitut vanhat viat (myös suomen- ja englanninkielisessä esityksessä, ei korjattu)
- fy5-14 kalvo 6: kuvan "20 Hz" ja "20 kHz" päällekkäin.
- fy5-13 kalvo 10: kuvan "displacement of the air" ja "open at both ends" päällekkäin.

## Testistä
`test_oppituntikalvot.py`:n istutettu "too wide" -virhe jää löytymättä, jos esityksen ensimmäisellä askelletun termin
kalvolla on vain yksi termi. Näillä kalvoilla (fy5-3, fy5-9 ennuste) on siksi toinenkin termi.
