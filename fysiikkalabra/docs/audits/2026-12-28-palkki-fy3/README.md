# FY3:n sanastopalkit (työjono 122)

15 luvulle (fy3-1…6 ja fy3-8…16) lisättiin `kalvot_sanasto.json`; fy3-7:llä palkki oli jo. Muutos näkyy vain
EN+FI-kalvoissa. Muut sisältötiedostot, kuvat, skriptit ja tyylit ovat ennallaan. 76 uutta termiä on lisätty
`sanasto.json`:n loppuun yhtenä lohkona; vanhoja rivejä ei muutettu.

## Kuvat
- `fy3-N-kaikki.jpg`: esityksen kaikki EN+FI-kalvot, kaikki vaiheet näkyvissä (1920 × 1080).
- `suomennos-T-fy3-11-ennuste.png`: ennustekalvo T-näkymässä; kuvien sanat näkyvät palkissa suomeksi.
- `termit.md`: kalvo, askel, englanti, suomi ja lähdetiedosto.

## Luvut
- 231 kalvoa, joista 190:llä on palkki. 437 termiriviä, 102 eri termiä. Palkissa keskimäärin 2,3 ja enintään 4 termiä.
- `test_oppituntikalvot.py --deck` meni läpi kaikille 15 esitykselle, 0 virhettä.
- Kaikki 15 koontikuvaa katsottiin: päällekkäisyyksiä tai leikkautunutta tekstiä ei näkynyt.

## Opettajalle ja koordinaattorille
1. **Kaavakalvot, joilla on symboliluettelo, ovat ilman palkkia.** Palkin kanssa yhteinen CSS
   (`.sym{font-size:.86em}`) pienentää luettelon 36,4 px:stä 33,8 px:ään, alle 36 px:n rajan. Kalvoja on 13 niiden
   joukossa, joille palkkia yritettiin (mm. fy3-2 työ ja teho, fy3-6 lämpömäärä, fy3-10 ainemäärä ja tilanyhtälö);
   lisäksi fy3-1 Paino. Suomennos on näillä kalvoilla saatavilla T-näppäimellä. Palkit saisi takaisin vain
   CSS-muutoksella, jota tässä ei tehty.
2. **Luettelokalvoilla** (koosteet, `sisaenergia`, `merkit`, `yhteen`) vaiheittain paljastuvan luettelon termejä ei ole
   palkissa: termin sitominen luettelolohkoon olisi muuttanut paljastusvaiheet. Useimmat koostekalvot ovat ilman palkkia.
3. Joiltakin ennustekalvoilta palkki tai termi puuttuu tarkoituksella, jotta se ei vihjaa vastausta tai jotta kalvo
   mahtuu: fy3-12 `yo`, fy3-15 `ennuste-vaihe`, fy3-16 `sulaminen` ja `sekoitus`, fy3-5 `ennuste`.
4. fy3-9 `pussi`: ei palkkia, koska ”pressure” on kysymyksen vastaus.
5. Ennusteiden kuvasanat on lisätty T-näkymään (fy3-2, fy3-6, fy3-11). Muilla ennustekalvoilla kuvien sanat
   jäävät englanniksi. fy3-11:ssä kuvasanojen pilkut näkyvät rivillä (”mäntä lukittu, · lämmitys”).

## Epävarmat
Koneellisen haun mukaan jokainen suomenkielinen termi (tai sen taivutusmuoto) esiintyy sivuston suomenkielisissä
teksteissä. Haku ei todista, että englanti ja suomi on siellä esitetty parina, joten parit ovat opettajan
tarkistettavia. Tahallaan kaksi paria samalle englannin sanalle asiayhteyden mukaan: *displacement* on fy3-2:ssa
siirtymä (aalloissa poikkeama) ja kaasun *change of state* tilanmuutos (aineen olomuodon muutos).
