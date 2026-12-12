# 75.G PR A: TSC lesson 1, laajennettu animoitu aikajana (toteutus)

Lupa: B 383 (opettaja 2026-12-12: "Hyvä" ja "1-6 ok"; `docs/hyvaksynnat.md` mainissa). Ehdotus: `docs/audits/2026-12-12-tsc-avaruussimulaatiot/EHDOTUS.md` (#1353).
Vain kurssin omat tiedostot: `assets/sims/transatlantic/space-timeline/`, `jaksot/transatlantic/lessons/lesson-01.json`, `tests/sims/transatlantic-lesson-1.json`,
`scripts/test_tsc_timeline.py`. Ei jaettuja muutoksia (ei `jaksot.py`, `site.css`, `templates/`).

## Mitä muuttui
- **25 tapahtumaa** 1957–2026 (`model.js`, `window.TimelineData`; aiemmin 7). Jokaisella päivämäärä, 1–2 lausetta, kuva, kuvan tekijärivi ja lähdesivu (NASA tai ESA, sivun otsikko, linkki, "checked 12 December 2026").
  Vain tapahtumat, joiden päivämäärä luettiin sivutason lähteestä 2026-12-12. Pois jätetty, koska sivutason lähdettä ei saatu: Luna 9, Salyut 1, ensimmäinen avaruuskävely, Falcon 9:n laskeutuminen, Chandrayaan-3.
  Spirit ja Opportunity: NASAn sivun päivämäärät 3. ja 24.1.2004 (kortti sanoo niin; yleinen UTC-päivä on yksi myöhemmin).
- **Animaatio**: yläpalkki (sticky: vuosi, kausi, Play, mittakaavassa oleva aikajana ja kohdistin); **kellotila** (Play/Pause, Hidas · Normaali · Nopea = 3,2 · 1,6 · 0,8 s tapahtuma, koko jana ≈ 40 s normaalilla; Edellinen, Seuraava, Aloita alusta); kellon aikana seuraavat tapahtumat himmennetään ja nykyinen avautuu itse; **skrollaus** siirtää vuotta ja kohdistinta; tapahtuma liukuu sisään kerran.
- **Suodatus**: viisi teemaa (People · The Moon · Mars and deep space · Earth orbit · Companies) ja All events; `aria-pressed`.
- **Saavutettavuus**: kaikki rivit painikkeita (`aria-expanded`, `aria-controls`); nuolet, Home, End, Esc; yksi kohtelias `role=status` -ilmoitus (ei sekunnin välein); painikkeet ≥ 44 px; `prefers-reduced-motion`: ei kelloa, ei nopeusvalintaa, ei sisäänliukumista, Edellinen/Seuraava toimivat; no-JS: lessonin staattinen kuva `fig-timeline` jää varaksi (ei muutu).
- **Kuvat**: kolme aiempaa NASA-valokuvaa (lähderivit ennallaan) ja kolme aiempaa piirrosta + kuusi uutta piirrettyä pienoiskuvaa (`img/p-*.svg`, läpinäkyvä tausta, kurssin paletti). Ei uusia valokuvia (B 383 sallii, mutta kunkin lähde ja lisenssi pitää tarkistaa; seuraava PR). Ei logoja, ei henkilökuvia (ei myöskään nimiä kortin otsikoissa: "first person in space").
- Lessonin 1 tekstit: `timeline-intro`, `sim-timeline` (lead, howto, model, calc: 1 valopäivä = $3{,}00\cdot10^{8}\,\text{m/s}\cdot86\,400\,\text{s}$), kuvateksti ja lähdelista (18 sivua lisää).
- Ei oppilastietojen keräystä, ei tallennusta, ei pyyntöjä sivun ulkopuolelle (`test_tsc_timeline.py` tarkistaa).

## Testit (paikallisesti, esikatselu `build.py --all` jälkeen)
`scripts/test_tsc_timeline.py` (data, näppäimistö, suodatus, kello, skrollaus, reduced motion, 360/1280, ei pyyntöjä ulos): PASS.
`test_sims.py transatlantic-lesson-1` (4 väittämää + sweep), `test_sim_text.py`, `check_layout.py` 360/390/768/1280, `check_tsc_audit.py` (8 leveyttä), `check_tsc_links.py`, `test_jaksot.py`, `test_tsc_*`: PASS.
`test_tsc_meta.py`: yksi tunnettu puute, `brand/tsc-jakokuva.png` puuttuu (jakokuva tehdään CI:ssä; ei liity tähän PR:ään).

## Kuvakaappaukset
`shots/timeline-{360,1280}-{start,moon-filter,playing}.png`.

## Katselmoinnit
`review-science.md`, `review-pedagogy.md`, `review-visual.md` (tämä kansio).

## Jäljellä (seuraavat PR:t, B 383)
Uudet NASA-valokuvat lähderivein; vahvistamattomat tapahtumat jos sivutason lähde löytyy; Orbit Lab (L3); Signal Delay; Power Budget; Spin Habitat (valinnainen L2).

## Katselmointien tulos
- Tiede: PASS (6 Minor; korjattu: STS-1 "unlike earlier spacecraft", valopäivän "now", Huygens-lähteen nimi; Curiosityn päivä on sivun päivä ilman aikavyöhykettä, jätetty).
- Pedagogiikka: PASS (Minor: ajatteluttava kysymys ennen Playta vaatisi uutta käyttöliittymätekstiä eli opettajan luvan, ei lisätty; Normaali nopeus 1,6 s on opettajan päätös 3 B 383:ssa, Hidas 3,2 s valittavissa).
- Visuaalinen: ensin FAIL (himmennetyn rivin kontrasti, ahdas yläpalkki 360 px:ssä), korjattu, uusintakatselmointi PASS. Avoimet Minor: piirrosten lisävärit, 13 px:n vuosiskaalan tekstit, reduced motion luetaan kerran, navy-palkin tarkennusvarjo.
