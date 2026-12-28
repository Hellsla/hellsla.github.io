# Kaksikieliset kalvot sanastopalkilla (työjono 119): viiden esityksen pilotti

Toimeksianto: `docs/briefs/kaksikielinen-sanastopalkki-2026-12-27.md` (haara `claude/korjauslista-pohja`).
Esitykset: fy1-3, fy3-7, fy4-4, fy5-12 ja fy7-5. Muiden esitysten sivut ovat ennallaan.
Termilistoja ja ulkoasua ei ole vielä hyväksytty julkaistaviksi.

## Kuvat
- `<esitys>-kaikki.jpg`: kaikki uudet EN+FI-kalvot, 1920 × 1080, kaikki vaiheet näkyvissä.
- `<esitys>-vanha-uusi.jpg`: nykyinen ja uusi vierekkäin, neljä kalvoa.
- `arvio.md`: riippumaton arvio.
- `suomennos-T-fy7-5-ennuste.png`: ennustekalvo suomennettuna; vaihtoehdot ovat palkissa suomeksi.
- `mallikalvot-vanha-uusi.png`, `suomennos-T-fy4-4.png`: vaiheen 1 mallikuvat (ennen kolmea korjausta).
- `termit.md`: kaikki 189 termiriviä (85 eri termiä): kalvo, askel, englanti, suomi ja tiedosto, josta sana löytyy.

## Mitatut luvut (1920 × 1080, kaikki vaiheet näkyvissä)

| esitys | kalvoja | näkyviä sanoja vanha → uusi | suomenkielisiä sanoja | termipareja / kalvo (keskiarvo, enintään, kalvoja ilman) | kuvien ala: vanhaan / englanninkieliseen verrattuna |
|---|---|---|---|---|---|
| fy1-3 | 18 | 741 → 579 (−22 %) | 292 → 59 | 2,4 · 4 · 1 | +35 % / +5 % |
| fy3-7 | 17 | 813 → 614 (−24 %) | 336 → 44 | 1,9 · 4 · 3 | +7 % / +1 % |
| fy4-4 | 16 | 710 → 557 (−22 %) | 270 → 50 | 2,7 · 4 · 0 | +7 % / −5 % |
| fy5-12 | 15 | 818 → 594 (−27 %) | 329 → 48 | 2,3 · 4 · 0 | +26 % / −4 % |
| fy7-5 | 18 | 778 → 596 (−23 %) | 304 → 48 | 2,1 · 4 · 0 | +13 % / +1 % |

Sanat on laskettu kalvon tekstistä ja palkista; kuvien ja kaavojen merkintöjä ei lasketa. Uuden esityksen
englanninkielisten sanojen määrä on suurempi kuin vanhan, koska palkki toistaa termit.

**Tavoite 30–45 % vähemmän näkyvää tekstiä ei täyty: vähennys on 22–27 %.** Suomi väheni 80–87 %. Lisää
vähennystä saisi vain lyhentämällä englanninkielistä leipätekstiä, mitä tässä ei tehty.

## Tekstin ja kuvien koko englanninkieliseen esitykseen verrattuna
- Palkki on 7,3–9,1 % kalvon korkeudesta (raja 15 %).
- **Kysymys- ja teoriakalvojen leipäteksti on noin 20 % isompaa kuin vanhassa EN+FI:ssä ja 17 % pienempää kuin
  englanninkielisessä esityksessä** (riippumaton arvio, 1920 × 1080 navigointipalkki näkyvissä: 36,4 → 43,7 px;
  englanninkielinen 52,8 px). Alla olevat luvut on mitattu ilman navigointipalkkia.
- Kaavojen koko ei pienentynyt millään kalvolla.
- Kuvat: enintään palkin korkeuden verran pienempiä. Suurimmat: fy1-3 kalvon 8 simulaatio −11 % (884 → 786 px,
  eli kaksirivisen palkin korkeus), fy4-4 kalvot 2 ja 4 sekä fy5-12 kalvot 2 ja 10 (simulaatioita) −9 %.
- Leipäteksti (px, englanninkielinen → uusi), pienennetyt kalvot:
  - kysymys-, teoria- ja havaintokalvot, joilla teksti on kuvan ylä- tai alapuolella, 57,1 → 47,2 (−17 %):
    fy1-3 kalvot 2, 3, 4, 5, 7, 11 ja 16; fy3-7 kalvot 3 ja 15; fy7-5 kalvot 2, 3, 5, 6, 7 ja 8
  - fy3-7 kalvo 2: 48,2 → 47,2 (−2 %)
  - symboliluettelot (fy3-7 kalvo 6, fy7-5 kalvo 9): 47,3 → 44,0 (−7 %)
- Otsikkokalvon pääotsikko on 2,2 em (ennen 2,7 em), jotta suomenkielinen alaotsikko mahtuu.
- Marginaaleja, välejä ja rivivälejä on tiivistetty kalvoilla, joilla on palkki.

## Tarkistukset
- Automaattiset (`test_oppituntikalvot.py`, viisi esitystä, 1920 × 1080, 1366 × 768, 1280 × 720, 1024 × 768 ja
  lukunäkymä 390 px): ylivuoto, leikkautuvat merkinnät, puuttuva suomennos, kahdentunut termi, yli viisi termiä,
  palkki yli 15 %, termi näkyvissä ennen omaa askeltaan. Palkin tarkistukset on todettu istutetuilla virheillä.
- Puuttuvia suomennoksia: 0. Koneellisen sanahaun mukaan epävarmoja termejä: 0. Haku näyttää vain, että
  kumpikin sana esiintyy sivuston omissa teksteissä, ei sitä, että ne on siellä esitetty parina.
- Silmämääräinen: kaikki 84 kalvoa käyty läpi koontikuvista ensimmäisellä kierroksella, muuttuneet kalvot uudestaan korjausten jälkeen; päällekkäisyyksiä tai leikkautumia ei näkynyt.
- Ei testattu erikseen: selaimen varsinainen kokoruututila (mitat on otettu ilman navigointipalkkia).

## Pilotissa löytyneet ja korjatut asetteluviat
- Palkin viemä korkeus leikkasi noin 20 kalvoa: korjattu tiivistämällä.
- fy4-4 kalvo 7: kuvaajan yläindeksi ² leikkautui: korjattu (sama kuvan levitys kuin vanhassa EN+FI:ssä).
- fy3-7 kalvo 6: lihavoitu pitkä termi rivittyi ja vei varatilan: symboliluettelo pienennetty.
- Termit, jotka olisivat näkyneet ennen tekstiä, joka ne opettaa: siirretty omalle askeleelleen.

## Riippumattoman arvion tulos ja korjaukset
Arvio (`arvio.md`) ei löytänyt yhtään pakollista korjattavaa. Sen jälkeen korjattiin:
- Termejä täsmennetty ja lisätty (`termit.md`); enintään neljä paria kalvolla.
- "mean voltage – keskijännite" oli väärin (keskijännite on sähköverkon jännitetaso): nyt "average induced
  voltage – keskimääräinen induktiojännite", myös suomen- ja englanninkielisessä esityksessä.
- fy3-7: "outside pressure" → "external pressure" englanninkielisessä esityksessä.
- Suomennosnappi on "FI (T)" ja sen kosketusalue vähintään 44 × 44 px.
- Kun ennusteen vaihtoehtojen sanat ovat kuvassa, T näyttää ne palkissa suomeksi (fy3-7 kaksi kalvoa, fy7-5 yksi).
- Ennalleen jäi arvion huomio, että osalla kalvoista palkin termiä ei ole korostettu näkyvässä leipätekstissä.

## Opettajalle
Sanat, joissa sivusto poikkeaa toimeksiannon esimerkistä (käytetään sivuston sanaa, oppituntisivut ennallaan):

| toimeksiannossa | sivustolla ja palkissa |
|---|---|
| torque – momentti | moment – momentti |
| induced emf – induktiojännite | induced voltage – induktiojännite |
| latent heat of fusion – ominaissulamislämpö | specific latent heat of fusion – ominaissulamislämpö |

- FY5.12 ei käsittele seisovaa aaltoa (se on luvussa FY5.13), joten neljän termin kalvo on interferenssi.
- Kuvien sanat ja desimaalipisteet pysyvät englanniksi myös T-näppäimen suomennoksessa (ennusteiden
  vaihtoehdot näkyvät lisäksi palkissa suomeksi).
