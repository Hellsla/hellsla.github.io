# FY7:n EN+FI-sanastopalkit (työjono 122, opettaja 2026-12-28)

Palkki lisätty 15 esitykseen (fy7-1–fy7-4, fy7-6–fy7-16; fy7-5:ssä se oli jo). Vain uudet `kalvot_sanasto.json`-tiedostot
ja uudet termit `assets/shared/oppituntikalvot/sanasto.json`-tiedoston lopussa. Suomen- ja englanninkieliset esitykset ja
muu sisältö ovat ennallaan.

## Luvut
- 234 kalvoa, keskimäärin 1,94 termiparia kalvolla, enintään 4. Ilman palkkia 10 kalvoa.
- 137 eri termiä, joista 110 uusia. Kaikki rivit: `termit.md`.
- `test_oppituntikalvot.py --deck` kaikille 15 esitykselle: 11705 läpi, 0 virhettä.
- Silmämääräinen tarkistus koontikuvista (`<esitys>-kaikki.jpg`, kaikki vaiheet): päällekkäisyyksiä tai leikkautumia ei
  näkynyt. T-näkymän esimerkki: `fy7-14-T.jpg`.

## Ajatusviiva jää yksin rivin loppuun (1920 × 1080 ja 1366 × 768)
- fy7-1 kalvo 11 (`esim1`)
- fy7-9 kalvo 11 (`musta`)
- fy7-10 kalvo 4 (`rajapinta`)

Korjaus vaatisi tyylimuutoksen tai termin poistamisen; palkit jätettiin ennalleen.

## Palkista tai kalvolta pois jätettyä
- fy7-6 ennustekalvo: ei palkkia (yksi pari ensimmäisellä askelin täydentyvällä kalvolla kaataa testin istutetun virheen).
- fy7-4 kalvo 7, fy7-12 kalvo 12, fy7-13 kalvo 7, fy7-16 kalvo 13: muutama pari pois tai siirretty, koska korostus
  symboliluettelossa pieneni alle 36 px:n.
- fy7-14 kalvo 14 ja fy7-15 kalvo 10: pari pois, koska korostus tai palkki rikkoi rivin rumasti.
- Englanninkielisten ennusteiden kuvasanat näkyvät T-näkymässä suomeksi palkissa (fy7-14, fy7-16; fy7-5 ennestään).

## epävarmat
Suomen sana on haettu FY7:n suomenkielisistä teksteistä. Haku näyttää, että sana on sivustolla, ei sitä, että se on siellä
esitetty englannin sanan parina.
- power loss – häviöteho (sivustolla esiintyy myös ”tehohäviö”)
- normal – pinnan normaali
- ray – säde (sama suomen sana kuin säteelle ”radius”)
- Perusmuoto koottu taivutetuista muodoista: liukurengas, lämpöliike, poikittainen aalto, pitkittäinen aalto,
  samankeskiset ympyrät, vastakkainen vaihe.
- Jätetty pois, koska varmaa sanaa ei ollut: apex angle, laminations, magnetised.
