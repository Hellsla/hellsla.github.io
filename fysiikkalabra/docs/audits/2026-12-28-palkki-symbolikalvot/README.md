# Sanastopalkki symboliluettelokalvoille (työjono 122.1)

Pohja: PR #2197 (`claude/sanastopalkki-paketti`); tämä haara sisältää sen. Vain EN+FI-kalvot muuttuvat: suomen- ja
englanninkieliset kalvot, kaavat, kuvat ja kalvojen tekstit ovat ennallaan. Testiä ja sen rajoja ei muutettu.

## Mikä muuttui
- `oppitunti.css`: palkkikalvon symboliluettelo ei enää pienene (`.sym{font-size:.86em}`, 33,8 px, poistettu), joten se on
  36,4 px leveydellä 1920. Tilalle tuli `.sym{line-height:1.2}`, sama riviväli kuin palkkikalvon kappaleilla.
- `kalvot_sanasto.json`: 38 kalvoa sai palkin ja 22 kalvoa lisää termejä.
- `sanasto.json`: kolme uutta paria lopussa (gravitational constant – gravitaatiovakio, coefficient of linear expansion –
  pituuden lämpötilakerroin, initial velocity – alkunopeus). Vanhoja rivejä ei muutettu.

## Kuvat
`fy<kurssi>-<nro>.jpg`: NYT (PR #2197) vasemmalla, UUSI oikealla, enintään kuusi paria arkilla, kaikki vaiheet
näkyvissä, 1920 × 1080. Mukana ovat kaikki 84 muuttunutta kalvoa. Pelkän tyylimuutoksen ero on pieni (33,8 → 36,4 px) ja näkyy
pienennetyssä kuvassa heikosti.

Kuvavertailussa erosi myös ennustekalvoja, joilla ei ole symboliluetteloa eikä uusia termejä. Tarkistamissani neljässä
NYT ja UUSI ovat silmälle samat; päättelen eron tulevan oikean vastauksen kehyksen häivytysanimaatiosta. Ne eivät ole arkeilla.

## Uusi palkki (38)
| esitys | kalvo | tunniste | termit |
|---|---|---|---|
| fy1-4 | 9 | yhtalo | horizontal axis – vaaka-akseli, vertical axis – pystyakseli, slope – kulmakerroin, constant term – vakiotermi |
| fy2-4 | 6 | kaava | efficiency – hyötysuhde, useful energy – hyötyenergia, conservation of energy – energian säilyminen |
| fy2-5 | 5 | lampoarvo | heat of combustion – lämpöarvo, mass – massa, air-dry – ilmakuiva |
| fy2-8 | 11 | kaava | emission – päästö, emission factor – päästökerroin |
| fy3-1 | 10 | paino | weight – paino, mass – massa, acceleration of free fall – putoamiskiihtyvyys |
| fy3-2 | 5 | kaava | work – työ, force – voima, distance – matka, area – pinta-ala |
| fy3-2 | 10 | teho | power – teho, work – työ, force – voima |
| fy3-3 | 8 | kelvin | Kelvin scale – Kelvinasteikko, temperature – lämpötila, absolute zero – absoluuttinen nollapiste |
| fy3-4 | 3 | paine | pressure – paine, force – voima, area – pinta-ala, perpendicular – kohtisuora |
| fy3-4 | 7 | kaava | depth – syvyys, density – tiheys, hydrostatic pressure – hydrostaattinen paine, atmospheric pressure – ilmanpaine |
| fy3-5 | 8 | paasaanto | first law of thermodynamics – termodynamiikan ensimmäinen pääsääntö, internal energy – sisäenergia, quantity of heat – lämpömäärä, conservation of energy – energian säilyminen |
| fy3-6 | 5 | kaava | quantity of heat – lämpömäärä, state of matter – olomuoto, specific heat capacity – ominaislämpökapasiteetti, temperature – lämpötila |
| fy3-8 | 6 | pituus | thermal expansion – lämpölaajeneminen, temperature – lämpötila, coefficient of linear expansion – pituuden lämpötilakerroin |
| fy3-10 | 4 | ainemaara | amount of substance – ainemäärä, mole – mooli, particle – hiukkanen, molar mass – moolimassa |
| fy3-10 | 6 | tilanyhtalo | equation of state – tilanyhtälö, ideal gas – ideaalikaasu, pressure – paine, amount of substance – ainemäärä |
| fy3-11 | 5 | kaava | work done by a gas – kaasun tekemä työ, pressure – paine, volume – tilavuus, area – pinta-ala |
| fy3-13 | 7 | kaava | dilute gas – harva kaasu, pressure – paine, extrapolation – ekstrapolointi, slope – kulmakerroin |
| fy3-15 | 5 | hyotysuhde | efficiency – hyötysuhde, power – teho, work – työ, waste heat – hukkalämpö |
| fy5-4 | 6 | kaava | centripetal acceleration – normaalikiihtyvyys, speed – ratanopeus, radius of the path – radan säde |
| fy5-5 | 5 | laki | law of gravitation – gravitaatiolaki, mass – massa, gravitational constant – gravitaatiovakio |
| fy5-6 | 7 | ratanopeus | orbital speed – ratanopeus, orbital period – kiertoaika, net force – kokonaisvoima, orbital radius – radan säde |
| fy5-8 | 4 | harmoninen | harmonic force – harmoninen voima, equilibrium position – tasapainoasema, displacement – poikkeama, spring constant – jousivakio |
| fy5-9 | 6 | jousi | period – jaksonaika, spring constant – jousivakio, amplitude – amplitudi |
| fy5-10 | 7 | perusyhtalo | wave equation – aaltoliikkeen perusyhtälö, wavelength – aallonpituus, frequency – taajuus, period – jaksonaika |
| fy5-11 | 7 | heijastuslaki | law of reflection – heijastuslaki, angle of incidence – tulokulma, angle of reflection – heijastuskulma, normal – normaali |
| fy5-13 | 6 | kieli-kaava | natural frequency – ominaistaajuus, node – solmu, string – kieli, fundamental frequency – perustaajuus |
| fy5-15 | 4 | intensiteetti | intensity – intensiteetti, point source – pistemäinen lähde, sound power – ääniteho |
| fy5-16 | 5 | vertailuaika | reference time – vertailuaika, dose – annos |
| fy6-13 | 4 | kapasitanssi | capacitor – kondensaattori, insulator – eriste, capacitance – kapasitanssi, charge – varaus |
| fy6-13 | 6 | levy | capacitor – kondensaattori, dielectric – eriste, capacitance – kapasitanssi |
| fy6-14 | 8 | etuvastus | series resistor – etuvastus, electric current – sähkövirta, source voltage – lähdejännite |
| fy6-15 | 12 | keho | electric current – sähkövirta, voltage – jännite, resistance – resistanssi |
| fy9-aallot | 4 | aallot | wave – aalto, interference – interferenssi, frequency – taajuus, wavelength – aallonpituus |
| fy9-liike | 3 | mallit | uniformly accelerated motion – tasaisesti kiihtyvä liike, acceleration – kiihtyvyys, initial position – alkupaikka |
| fy9-moderni | 6 | sateily | radiation dose – säteilyannos, radiation – säteily, dose rate – annosnopeus |
| fy9-sahkokentta | 3 | kentta | charge – varaus, electric field – sähkökenttä |
| fy9-tasavirta | 3 | suureet | current – sähkövirta, voltage – jännite, resistance – resistanssi, in series – sarjaan, in parallel – rinnan |
| fy9-voimat | 4 | voimat | weight – paino, normal force – tukivoima, sliding friction – liukukitka, static friction – lepokitka |

## Lisää termejä (22)
| esitys | kalvo | tunniste | termit |
|---|---|---|---|
| fy1-1 | 4 | kymmenpotenssi | exponent – eksponentti |
| fy1-2 | 12 | valo | travel time – kulkuaika |
| fy1-5 | 7 | kaava | initial position – alkupaikka |
| fy1-6 | 8 | kaava | acceleration of free fall – putoamiskiihtyvyys |
| fy1-7 | 6 | kaava | mass – massa, volume – tilavuus |
| fy4-1 | 6 | nopeus | average velocity – keskinopeus, displacement – siirtymä |
| fy4-2 | 8 | yhtalot | initial velocity – alkunopeus, acceleration – kiihtyvyys |
| fy4-7 | 5 | kaavat | zero level – nollataso |
| fy4-15 | 5 | vesiteho | flow rate – virtaama, head – putouskorkeus, efficiency – hyötysuhde |
| fy4-15 | 10 | tuuliteho | efficiency – hyötysuhde, swept area – pyyhkäisypinta-ala |
| fy6-2 | 12 | virheraja | reading – lukema, resolution – resoluutio |
| fy6-15 | 4 | kaava | mains voltage – verkkojännite, fuse – sulake |
| fy7-4 | 7 | kaava | magnetic flux density – magneettivuon tiheys, perpendicular – kohtisuora |
| fy7-12 | 12 | kulkuaika | travel time – kulkuaika, optical fibre – valokuitu, refractive index – taitekerroin |
| fy7-13 | 7 | hilayhtalo | wavelength – aallonpituus |
| fy7-16 | 13 | vaimennus | optical fibre – valokuitu, power – teho |
| fy8-1 | 7 | fotoni | Planck constant – Planckin vakio, frequency – taajuus |
| fy8-4 | 8 | liikemaara | Planck constant – Planckin vakio, wavelength – aallonpituus |
| fy8-6 | 8 | kynnys | elementary charge – alkeisvaraus |
| fy8-7 | 10 | fotonit | Planck constant – Planckin vakio, frequency – taajuus |
| fy8-12 | 10 | vaimeneminen | intensity – intensiteetti |
| fy8-15 | 11 | hajoaminen | mass – massa |

## Vain symboliluettelo suureni (24)
| esitys | kalvo | tunniste |
|---|---|---|
| fy2-3 | 3 | teho |
| fy2-6 | 8 | energia |
| fy3-7 | 6 | kaava |
| fy5-3 | 10 | ratanopeus |
| fy5-7 | 11 | sinimalli |
| fy5-8 | 9 | energia |
| fy6-1 | 9 | virta |
| fy6-1 | 14 | jannite |
| fy6-6 | 3 | sahkoteho |
| fy6-7 | 4 | energia |
| fy6-7 | 9 | lasku |
| fy6-11 | 5 | voimakkuus |
| fy6-14 | 13 | kenno |
| fy7-4 | 11 | johtimet |
| fy7-5 | 9 | laki |
| fy7-9 | 13 | wien |
| fy7-14 | 8 | ehdot |
| fy7-15 | 5 | polarisaattori |
| fy7-16 | 6 | jannite |
| fy8-5 | 5 | orbitaali |
| fy8-10 | 3 | massavaje |
| fy9-aallot | 3 | varahtelija |
| fy9-energia | 3 | laki |
| fy9-sailymislait | 8 | pysahtyminen |

## Ilman palkkia edelleen
- fy4-13 kalvo 14 (`veto`) ja fy5-2 kalvo 15 (`kantaja-paahan`): sisältö ylittää tilan 3–4 px myös silloin, kun palkki on
  piilotettu mutta palkkikalvon välit ovat voimassa. Kummallakaan ei ole symboliluetteloa. Mahduttaminen vaatisi tyylimuutoksen,
  joka siirtäisi myös muita palkkikalvoja.
- Tehtävän ulkopuolelle rajatut: simulaatiokalvot, avauskysymykset, FY9:n `tunnista` ja `kooste`. Myös muusta syystä
  pois jätetyt (vaiheittain paljastuva luettelo, ennusteen vastaus, rivitys) ovat ennallaan.

## Termit, jotka jäivät tarkoituksella pois
Suomen- tai englanninkielinen kalvo ei sano sanaa: fy4-7 speed – vauhti (kalvo sanoo ”nopeus”), fy4-13 string – lanka
(”naru”), fy5-16 exposure – altistus.

## Opettajan katsottavaksi
Suomen sana ei esiinny sellaisenaan saman kalvon suomenkielisessä tekstissä (pari on kurssin sanastosta), esimerkiksi:
initial position – alkupaikka (fy1-5: ”paikka alussa”), source voltage – lähdejännite (fy6-14: ”lähde”),
electric current – sähkövirta (fy6-14, fy6-15, fy9-tasavirta: ”virta”), magnetic flux density – magneettivuon tiheys
(fy7-4: ”vuon tiheys”).

## Tarkistukset
- `test_oppituntikalvot.py --deck`: 71 esitystä (kaikki, joilla on palkki ja symboliluettelo, sekä fy5-10 ja fy5-15),
  0 virhettä. 69 niistä ajettiin yhdellä kertaa ja fy5-10 ja fy5-15 erikseen.
- `test_oppituntikalvot.py --shard common`: 949 läpi, 0 virhettä.
- Silmämääräisesti: kaikki 17 NYT/UUSI-arkkia (lopullisella tyylillä) katsottu; leikkautunutta tai päällekkäistä
  ei näkynyt. Koko sivustoa ei rakennettu.
