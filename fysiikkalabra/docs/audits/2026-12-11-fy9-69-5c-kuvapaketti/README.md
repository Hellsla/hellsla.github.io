# 69.5c: kuvapaketti opettajalle (FY9:n käsin tehdyt tason 1–2 tehtävät: fy9-kaasut ja fy9-voimat)

Tämä erä käyttää **vain olemassa olevia, jo hyväksyttyjä kuvia** (`figcat`-katalogin kuvat): uusia kuvia ei piirretty, joten opettajan kuvahyväksyntää ei tarvita (B 366). Tehtävä viittaa kuvaan tunnisteella (`figure`), ei liitä SVG:tä. Uusia kuvatiedostoja ei lisätty `docs/audits/`-kansioon, joten kuvien pienennystä (PNG-paletti, WebP) ei tarvittu ja GitHub Pages -paketti ei kasva. Pankkisivua ei ole vielä (kirjasto on työjonon 69.4), joten kuvakaappauksia ei ole.

Kuvalliset tehtävät: **24 / 56** (raja 25 %): kaasut 13 / 28 (46 %), voimat 11 / 28 (39 %); mittari `python scripts/valmentaja.py report`.

| Yksikkö | Tehtävä | Nimi | Kuva |
|---|---|---|---|
| fy9-kaasut | p-2 | Sama voima, eri ala | `fy3-4/pressure-area` |
| fy9-kaasut | p-4 | Paine kahdenkymmenenviiden metrin syvyydessä | `fy3-4/pressure-depth` |
| fy9-kaasut | p-7 | Kehon lämpötila kelvineinä | `fy3-3/kelvin-scale` |
| fy9-kaasut | p-8 | Paine suuremmassa tilavuudessa | `fy3-9/boyle-points` |
| fy9-kaasut | p-9 | Paine kuumemmassa astiassa | `fy3-9/kelvin-points` |
| fy9-kaasut | p-10 | Jäykän astian lämmitys | `fy3-9/iso-processes` |
| fy9-kaasut | p-13 | Hiilidioksidin massa | `fy3-10/mole-masses` |
| fy9-kaasut | p-14 | Laajenemistyö kuvaajasta | `fy3-11/pv-isobaari` |
| fy9-kaasut | p-17 | Kaksi muutosta yhtä aikaa | `fy3-10/paine-ja-tekijat` |
| fy9-kaasut | p-20 | Nesteen B tiheys | `fy3-4/two-liquids` |
| fy9-kaasut | p-22 | Kaasun A ainemäärä | `fy3-10/pt-suorat` |
| fy9-kaasut | p-23 | Absoluuttisen nollapisteen arvio | `fy3-3/extrapolation-points` |
| fy9-kaasut | p-25 | Luovutettu lämpö | `fy3-11/heat-engine` |
| fy9-voimat | p-1 | Auto tasaisella nopeudella | `fy4-3/auto` |
| fy9-voimat | p-5 | Massa kuvaajan kaltevuudesta | `fy4-4/kuvaaja` |
| fy9-voimat | p-6 | Kumpi kärry kiihtyy enemmän | `fy4-4/kuvaaja` |
| fy9-voimat | p-7 | Luistelijoiden työntö | `fy4-3/luistelijat` |
| fy9-voimat | p-9 | Kitka ennen liikkeellelähtöä | `fy4-6/kitka` |
| fy9-voimat | p-10 | Lepokitkakerroin kuvaajasta | `fy4-6/kitka` |
| fy9-voimat | p-12 | Kitkan suunta rinteessä | `fy4-6/kalteva` |
| fy9-voimat | p-13 | Liukukitkakerroin mittauspisteestä | `fy4-6/mittaus` |
| fy9-voimat | p-15 | Hyppääjän rajanopeus | `fy4-14/pudotus` |
| fy9-voimat | p-16 | Langan jännitysvoima | `fy4-13/tilanne` |
| fy9-voimat | p-26 | Kärryn kokonaisvoima mittauspisteistä | `fy4-13/karry-vt-points` |

Katselmoinnit (`python scripts/reviews.py pankki-status`): raportit `content/fi/FY9/pankki/<yksikkö>/review/`. Kaasujen pedagoginen kierros 1 löysi kaksi Blocking-löydöstä (p-4:n kuvaaja paljasti vastauksen, p-10:n nimi paljasti vastauksen); korjattu, kierros 2 kirjattu raportteihin.
