# Sanastopalkki FY14:lle ja TSC:lle: kaksi mallikalvoa (työjono 120)

Opettaja 2026-12-28: ”Sanastopalkkm tarvitsee myös fy14 ja tsc” ja ”Ei verkkosivuille vaan kalvoille”. Tässä on yksi malli kummastakin. **Mitään ei julkaista eikä jatketa ennen kuin olet katsonut kuvat ja termit.** Pull request pidetään luonnoksena: jos se yhdistettäisiin, molemmat kalvot julkaistaisiin osoitteisiin `ruukkilab.fi/kalvot/<id>-en-fi.html` (ei linkkiä mistään, noindex).

Kalvot ovat englanniksi, alareunassa suomenkielinen sanastopalkki, ja näppäin T tai nappi FI (T) näyttää kalvon suomeksi.

## Katsottavat tiedostot

- `fy14-kaikki.jpg`, `tsc-kaikki.jpg`: kaikki kalvot
- `fy14-T.jpg`, `tsc-T.jpg`: kalvot T-näkymässä
- `termit.md`: termit, suomennokset ja lähteet
- `suomennokset.md`: kaikki uudet suomenkieliset tekstit rinnakkain englannin kanssa

## Luvut (toisen kierroksen jälkeen)

| | FY14: `fy14-fusion-reactions` | TSC: `tsc-lesson-2` (Maa, Kuu, Mars) |
|---|---|---|
| Kalvoja | 16 | 16 |
| Kalvotesti CI-kontissa | 323 läpi, 0 virhettä | 323 läpi, 0 virhettä |

Kalvotestin yhteinen osa 949/0, `test_ci_jobs` 389/0. Palkissa on enintään 4 paria kalvolla. Paikallisesti (ilman CI-konttia) kalvotestistä ajettiin vain staattinen osa, koska Playwright puuttuu. Lukutilaa testi ei tarkista näille kahdelle.

## Toinen kierros (2026-12-28)

- Kolme vaihtoehtoa on yhdessä rivissä (FY14 3, 6, 9, 16; TSC 6).
- Tekstikalvoille piirrettiin kuvat; TSC:n vertailutaulukko on jaettu kahdelle kalvolle, joten TSC:ssä on 16 kalvoa.
- FY14 4:n vallikuvassa ei enää näy tunneloitumista ennen kalvoa 5.
- Sanastopalkki menee näissä kahdessa esityksessä kahdelle riville aiemmin, joten irtoviivaa ”vacuum –” ei synny.
- FY14 käyttää arvoa 15,7 miljoonaa K (kalvo 13: 1,57 · 10⁷ K). Sivun ennustetehtävässä lukee yhä 15 miljoonaa; koordinaattori hoitaa sen erikseen.
- Tiede- ja visuaalinen arvio: `arvio.md` (molemmat FAIL ennen korjauksia; korjauksia ei ole arvioitu uudelleen).

## Uutta verrattuna julkaistuihin sivuihin

- **Uudet piirrokset:** FY14: D–T-reaktio, sama massoineen, kenttäviivat ja tuotteet, vallikuva ilman tunneloitumista. TSC: vertailutaulukko kahtena, Maa ja Kuu säteilyssä, regoliitilla peitetty asuinmoduuli, kaksi seinää, neljä kuppia, asuinmoduulin ääriviivat; sivun paineen kuvassa nuolet on siirretty seinään.
- **Uudet kysymysmuodot** (sisältö sivulta, muotoilu minun): TSC 3 ”What do you notice?”, TSC 6 massa/paino-monivalinta, TSC 9 voiman arvaaminen, TSC 11 ”kumpi tapa toimii tyhjiössä”, TSC 14 ”kumpi kuppi jäähtyy nopeammin”.
- **Ei uusia faktoja tai tehtäviä.**

## Jaettu koodi

- `oppituntikalvot.py`: esitys, jonka kansiossa on oma `kalvot_fi.json`, tehdään vain EN+FI-versiona eikä sitä listata; lähderivi kuvalle, sivun linkki esitykselle; vaihtoehdot voi asettaa yhteen riviin (`row`); näiden esitysten palkki taittuu aiemmin.
- `oppitunti.css`: yksi sääntö yhden rivin vaihtoehdoille. Muiden esitysten HTML ei muutu.
- `test_oppituntikalvot.py`, `jaksot.py` (hyväksyy `kalvot/`-alikansion), `jaksot/README.md`, `sanasto.json` (uudet termit).

Haara pohjautuu sanastopalkin haaraan (PR #2182), joten #2182 pitää yhdistää ensin.

## Avoimet kysymykset sinulle

1. **Suomennokset ilman lähdettä:** protoni–protoni-ketju, regoliitti, vertailukelpoinen koe, asuinmoduuli, säteilysuoja. Suomenkielistä Wikipediaa ei tästä istunnosta voi avata, eikä verkkohaku antanut suomenkielistä lähdettä. Tiedearvioijan mielestä kolme on oikein ja kaksi (vertailukelpoinen koe, asuinmoduuli) kelvollisia.
2. **Kalvon 4 otsikko** on nyt ”Sähköinen potentiaalivalli”. Sanastopalkissa englanti on ”Coulomb barrier”.
3. **Ennusteet** paljastuvat samalla kalvolla napsautuksella; sivulla vastaus tulee vasta teorian jälkeen. Kelpaako?
4. **T-näkymässä** kuvien tekstit jäävät englanniksi, omien kaavarivien desimaalierotin on piste ja vastausrivin kirjain (B.) puuttuu. Korjataanko jaetussa koneistossa?
