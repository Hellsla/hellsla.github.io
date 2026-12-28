# Sanastopalkki FY14:lle ja TSC:lle: kaksi mallikalvoa (työjono 120)

Opettaja 2026-12-28: ”Sanastopalkkm tarvitsee myös fy14 ja tsc” ja ”Ei verkkosivuille vaan kalvoille”. Tässä on yksi malli kummastakin. **Mitään ei julkaista eikä jatketa ennen kuin olet katsonut kuvat ja termit.** Pull request pidetään luonnoksena: jos se yhdistettäisiin, molemmat kalvot julkaistaisiin osoitteisiin `ruukkilab.fi/kalvot/<id>-en-fi.html` (ei linkkiä mistään, noindex).

Kalvot ovat englanniksi, alareunassa suomenkielinen sanastopalkki, ja näppäin T tai nappi FI (T) näyttää kalvon suomeksi.

## Katsottavat tiedostot

- `fy14-kaikki.jpg`, `tsc-kaikki.jpg`: kaikki kalvot
- `fy14-T.jpg`, `tsc-T.jpg`: kalvot T-näkymässä
- `termit.md`: termit, suomennokset ja lähteet
- `suomennokset.md`: kaikki uudet suomenkieliset tekstit rinnakkain englannin kanssa

## Luvut

| | FY14: `fy14-fusion-reactions` | TSC: `tsc-lesson-2` (Maa, Kuu, Mars) |
|---|---|---|
| Kalvoja | 16 | 15 |
| Palkin pareja (enintään 4 kalvolla) | 40 | 40 |
| Kynäkalvoja | 1 | 2 |
| Englannin sanoja kalvolla keskimäärin (karkea lasku) | noin 34 | noin 26 |
| Käännösrivejä | 75 | 61 |
| Kalvotesti CI-kontissa | 323 läpi, 0 virhettä | 305 läpi, 0 virhettä |

Eri termejä on 46, niistä 5 epävarmoja. Kalvotestin yhteinen osa 949/0, `test_ci_jobs` 389/0, `test_ci_scope` 87/0. Muiden kalvoesitysten tiedostot pysyivät tavu tavulta samoina: ainoa ero on kaksi uutta tiedostoa. Paikallisesti (ilman CI-konttia) kalvotestistä ajettiin vain staattinen osa, koska Playwright puuttuu. Lukutilaa testi ei tarkista näille kahdelle. Testi varoittaa tyhjästä tilasta (FY14 kalvot 11 ja 13; TSC 7, 9, 11, 12).

TSC:n oppitunti 2 sopii kalvoiksi, joten toista oppituntia ei tarvitse valita.

## Mikä on uutta verrattuna julkaistuihin sivuihin

- **Uudet piirrokset (2):** FY14:n D–T-reaktio (sivulla on vain vuorovaikutteinen osa) ja TSC:n vertailutaulukko palkkeina (sivun taulukon luvuista). Muut kuvat ovat sivujen omia kuvia ja valokuvia lähderivin kanssa.
- **Uudet kysymysmuodot** (sisältö sivulta, muotoilu minun): TSC kalvo 3 ”Compare size and surface gravity. What do you notice?”, kalvo 5 monivalinta massa/paino, kalvo 8 voiman arvaaminen, kalvo 10 ”kumpi tapa toimii tyhjiössä”, kalvo 13 ”kumpi kuppi jäähtyy nopeammin”. FY14:n ennustevaihtoehdot ovat sivun omia, lyhennettyinä.
- **Ei uusia faktoja tai tehtäviä.**

## Jaettu koodi

- `oppituntikalvot.py`: esitys, jonka kansiossa on oma `kalvot_fi.json`, tehdään vain EN+FI-versiona eikä sitä listata opettajan hakemistoon. Kuvalle voi antaa lähderivin ja esitykselle oppitunnin sivun.
- `test_oppituntikalvot.py`: testaa myös nämä esitykset.
- `jaksot.py`: hyväksyy jakson kansiossa alikansion `kalvot/` (yksi rivi); `jaksot/README.md`: yksi rivi.
- `sanasto.json`: 43 uutta termiä.

Haara pohjautuu sanastopalkin haaraan (PR #2182), joten #2182 pitää yhdistää ensin.

## Avoimet kysymykset sinulle

1. **Epävarmat suomennokset:** protoni–protoni-ketju, regoliitti, vertailukelpoinen koe (fair test), asuinmoduuli (habitat; vai ”asumus”?), säteilysuoja (shielding).
2. **Coulomb barrier:** sivustolla on ”sähköinen potentiaalivalli” (FY8), ja se on palkissa. Kalvon otsikon ”Coulombin potentiaalivalli” on oma yhdistelmäni. Kelpaako?
3. **Ennusteet** paljastuvat samalla kalvolla napsautuksella; sivulla vastaus tulee vasta teorian jälkeen. Kelpaako?
4. **T-näkymässä kuvien tekstit jäävät englanniksi** (valli, pp-ketju, vertailutaulukko, TSC:n kuvat), kuten pilotissa. Vastausrivin kirjain (B., C.) putoaa suomenkielisestä tekstistä.
5. **Kalvot ilman kuvaa** (sivulla ei ole): FY14 11, 13, 14, 15 ja TSC 9, 11, 12, 14, 15. Haluatko uusia piirroksia?
6. **Sivun epäjohdonmukaisuus:** FY14:n ennustetehtävässä Auringon ytimen lämpötila on 15 miljoonaa kelviniä, teoriassa 15,7 miljoonaa. Kalvo käyttää arvoa 15,7. Korjataanko sivu erikseen?
7. FY14:n vallikuvassa (kalvo 4) näkyy jo tunneloitumisen nuoli, ennen kuin tunneloituminen selitetään kalvolla 5.
