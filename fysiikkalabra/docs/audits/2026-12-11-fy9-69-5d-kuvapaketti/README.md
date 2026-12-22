# 69.5d: kuvapaketti opettajalle (FY9:n käsin tehdyt tason 1–2 tehtävät: fy9-liike ja fy9-sailymislait)

Tämä erä käyttää **vain olemassa olevia, jo hyväksyttyjä kuvia** (`figcat`-katalogin kuvat): uusia kuvia ei piirretty, joten opettajan kuvahyväksyntää ei tarvita (B 366). Tehtävä viittaa kuvaan tunnisteella (`figure`), ei liitä SVG:tä. Uusia kuvatiedostoja ei lisätty `docs/audits/`-kansioon, joten kuvien pienennystä ei tarvittu. Pankkisivua ei ole vielä, joten kuvakaappauksia ei ole.

Kuvalliset tehtävät: **27 / 56 (48 %)** (raja 25 %): liike 15 / 28 (54 %), säilymislait 12 / 28 (43 %); mittari `python scripts/valmentaja.py report`. Tehtävät: 36 tasoa 1 ja 20 tasoa 2, fi, fi-easy, en.

Katselmoinnit (`python scripts/reviews.py pankki-status`): kolme PASS kummallekin yksikölle, raportit `content/fi/FY9/pankki/<yksikkö>/review/`. Liikkeen tiedekierros 1 löysi yhden Blocking-löydöksen (p-13:n toleranssi 0,01 hylkäsi ratkaisun pyöristetyn arvon 25 m/s); korjattu arvoon 0,02 ja kierros 2 kirjattu kaikkiin kolmeen raporttiin. Säilymislaitojen `\text{kg·m/s}` ja `\text{N·s}` muutettiin muotoon `\text{kg}\cdot\text{m/s}` (CI:n KaTeX-tarkistus hylkäsi ·-merkin `\text`:ssä); kierros 2 kirjattu kolmeen raporttiin.

## fy9-liike
| tehtävä | nimi | kuva |
|---|---|---|
| p-1 | Kävelijän kuvaaja | fy1-5/line-read |
| p-2 | Suoran viivan merkitys | fy1-5/line-read |
| p-7 | Potkulaudan kiihtyvyys | fy4-2/ex-tv |
| p-8 | Kärryn viimeinen osa | fy4-1/ex-kolme-osaa |
| p-9 | Kaksi viivaa | fy4-1/ex-kaksi-kappaletta |
| p-14 | Putoamiskiihtyvyys planeetalla B | fy1-6/two-planets |
| p-15 | Pudotuskokeen pisteet | fy4-2/fall-points |
| p-16 | Juoksijan paikka | fy4-1/jogger-graph |
| p-17 | Pinta-ala kuvaajan alla | fy4-2/check-tv |
| p-19 | Kärryn kulkema matka | fy4-1/ex-kolme-osaa |
| p-20 | Potkulaudan matka kuvaajasta | fy4-2/ex-tv |
| p-21 | Hetkellinen nopeus tangentista | fy4-2/ex-tangent |
| p-22 | Kärryjen kohtaaminen | fy4-12/kaksi-karrya |
| p-23 | Putoavan kuulan keskinopeus | fy4-2/fall-points |
| p-24 | Auto ja pyöräilijä | fy4-12/ei-kohtaa |

## fy9-sailymislait

| tehtävä | nimi | kuva |
|---|---|---|
| p-3 | Työ kuvaajasta | fy3-2/pull-steps |
| p-5 | Pallon massa kuvaajasta | fy4-7/pallo-ek |
| p-6 | Laatikon massa kuvaajasta | fy4-7/ep-kuvaaja |
| p-8 | Kelkan energiapalkit | fy4-8/palkit-asteikko |
| p-14 | Potkun impulssi | fy4-9/tarkistus-kolmio |
| p-16 | Nuken keskivoima kokeessa A | fy4-11/ex-tv-tyyny |
| p-17 | Kaksi törmäyskoetta | fy4-11/ex-tv-tyyny |
| p-19 | Pulkan nopeus työnnön jälkeen | fy4-9/ex-potku |
| p-20 | Vaunun B massa törmäyksestä | fy4-10/ex-vt-kaarryt |
| p-21 | Kiinni tarttuvan vaunun massa | fy4-10/ex-xt-tarra |
| p-22 | Jarrutuksen työ | fy4-11/ex-tv-jarrutus |
| p-24 | Tuulivoimalan kokonaishyötysuhde | fy4-15/tehokayra-pisteet |
