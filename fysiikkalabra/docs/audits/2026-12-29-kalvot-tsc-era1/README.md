# TSC:n kalvot, erä 1: oppitunnit 1, 3 ja 4 (työjono 120.2)

Malli: `jaksot/transatlantic/kalvot/tsc-lesson-2/` (B 1124). Englanti + suomalainen sanastopalkki, T näyttää suomeksi.
Vain kalvot; verkkosivuja ei muutettu. Faktat, luvut ja tehtävät ovat oppitunnin sivulta. **Mitään ei julkaista
ennen kuin olet katsonut kuvat ja termit;** PR pidetään luonnoksena.

Kuvat: `<id>-kaikki.jpg` (kaikki vaiheet näkyvissä) ja `<id>-T.jpg`; termit `termit.md`, suomennokset `suomennokset.md`.

## Oppitunti 1
- 16 kalvoa. Uudet piirrokset: vuosikymmenlaatikot, aikajana, kolme aikakautta, sää- ja ilmastosatelliitti, kolme
  muuta osaa, haaste → tutkimuskysymys, kuusi haastetta, neljä kriteeriä, A–C-laput, kirje kumppaneille, kilpi,
  kaksi rakettia, tehtäväpäiväkirja. Sivun omat: ISS- ja Perseverance-valokuva, tehtäväkuvat.
- Uudet kysymysmuodot (sisältö sivulta): vuosikymmenarvaus lyhennettynä, A/B/C-monivalinta (sivun harjoitus 5,
  vaihtoehdot lyhennetty), ”Kumpi on tutkimuskysymys” jne.
- Sivun simulaatio ja 25 tapahtuman lista eivät ole kalvoilla; kalvo 3 ohjaa sivulle. Laskuharjoitukset 1–4 ja
  alkukysely jäävät sivulle.

## Oppitunti 3
- 16 kalvoa. Uudet piirrokset: satelliitti ja Maa, kolme heittorataa (putoaminen Maan ohi), kaksi rataa (ennuste),
  avaruusasema, nopeus- ja kiertoaikapylväät, kolme rataa mittakaavassa (sivun kuva 1 isommilla teksteillä), satelliitin
  viisi järjestelmää, kolme kysymystä kuvasta, tehtäväsuunnitelman neljä osaa. Sivun kuvat 1–4 käytetty.
- Uudet kysymysmuodot: ”Name one thing a satellite could tell us”, ”Which one would your mission depend on most?”.
- Kalvojen ulkopuolelle jäivät: harjoitukset 1–7, kuvatut lauserungot (muut kuin tiivistys ja perustelu), hankeyhteys.
- Sivulla ei löytynyt ristiriitoja (tarkistetut luvut: ratataulukko, 700 km:n esimerkki, pikselilaskut).

## Oppitunti 4
- 16 kalvoa. Uudet piirrokset: palapeli, kaksi koulua, Ahjo ja Garage, neljä vinkkiä, puhekuplat, viesti,
  esittelykortti, kolme tapaamistapaa, A–C, kolme tarkistusta, toimituksen roolit, kolme kirjaa, suunnitelman neljä
  osaa, kirje. Sivun kuvat 1 ja 2 käytetty.
- Uudet kysymysmuodot: ”Mitä kaksi koulua voi tutkia?” (sivun harjoitus 4, vaihtoehdot lyhennetty), aikaerokysymys
  (harjoitus 1b), tarkistuskysymys 3 lyhennetty.
- Sivulla ei löytynyt ristiriitoja (aikataulu, aikaerot, harjoituksen 6 pakonopeudet).

## Testit
`test_oppituntikalvot.py --deck`: oppitunti 1 319/0, oppitunti 3 323/0, oppitunti 4 319/0. Pakkalista löytää uudet
esitykset ilman skriptimuutoksia. Koko testiä ei ajettu paikallisesti.

## Avoimet asiat
1. **Epävarmat suomennokset:** mönkijä (rover), tehtävä (mission), tehtäväpäiväkirja (Mission Log), kuvauskaista (swath), sanonta (idiom), eriaikainen (asynchronous), visio (vision).
2. **T-näkymä:** kuvien tekstit jäävät englanniksi ja pelkän kaavarivin desimaalierotin on piste (sama jaettu
   koneisto kuin mallissa).
3. Kuvissa ei ole ihmishahmoja (pyydetty yksityiskohtaista tyyliä; korvattu esineillä).
4. Arvioijia (tiede, visuaalinen) ei ajettu: ei aliagentteja. Kalvot olen katsonut itse.
