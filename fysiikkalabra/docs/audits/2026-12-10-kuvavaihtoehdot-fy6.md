# Kuvavaihtoehdot, FY6: tarkka lista (työjono 61.4)

Perusta: `2026-12-06-kuvavaihtoehdot-suunnitelma.md` sekä FY1- ja FY4-listat (`…-fy1.md`, `…-fy4.md`). Menetelmä sama:
`layout: "figures"`, jokaiselle vaihtoehdolle oma kuva, aina 4 vaihtoehtoa, vaihtoehtojen teksti, järjestys, `reveal`,
`justify` ja palautteet ennallaan. Luettu: FY6:n kaikki monivalinnat, 86 luvun `inquiry.json`-tehtävää ja 51 pankkitehtävää.

**Rajaus (budjetti):** valittu 9 parasta tehtävää (suunnitelman arvio FY6:lle 5–7; ylitys perusteltu ehdokkaiden määrällä).
Muita sopivia ehdokkaita jäi (alla) ja ne voi tehdä jatko-PR:ssä.

## Valitut: 8 tehtävää, 32 kuvaa (fy6-4 L1-06 poistettu, ks. alla)

| # | Tehtävä | Vaihtoehdot ja kuvat | Miksi sopii |
|---|---|---|---|
| 1 | fy6-2 pankki L1-06 (virtamittarin kytkentä) | rinnan lampun kanssa · rinnan pariston kanssa · sarjaan piirin aukkoon · irti piiristä lampun vieressä | neljä kytkentäkaaviota, sama paristo, lamppu ja mittari |
| 2 | fy6-3 `ennuste-1` (lampun virta, jännite 1,5 V → 3,0 V) | suora · loivenevaa käyrä · jyrkkenevä käyrä · pystysuora | neljä (I, U)-kuvaajaa samoilla akseleilla |
| 3 | ~~fy6-4 pankki L1-06 (kolme vastusta)~~ | poistettu PR:stä: CI:n selaimessa ratkaisun kaava $100\,\Omega+100\,\Omega+100\,\Omega=300\,\Omega$ leikkautuu 7 px 768 px:ssä, kun tehtävä saa kuvavaihtoehdot (ilman kuvia ok); korjaus vaatisi jaetun komponentin tai ratkaisutekstin muutoksen | kytkentäkaaviot (hyvä ehdokas jatkossa) |
| 4 | fy6-8 `ennuste-1` (napajännite kuormitettaessa) | vakio · laskeva suora · nouseva · hidas lasku ja romahdus | neljä (I, U)-pistejoukkoa samoilla akseleilla |
| 5 | fy6-10 `ennuste-1` (voima, etäisyys kaksinkertaistuu) | puolittuu · neljäsosa · sama · vähän pienempi | pallot ja voimanuolet, pituus vaihtelee (vertailu 3,0 cm:n tilanteeseen) |
| 6 | fy6-10 pankki L1-06 (hankauksessa varautuminen) | villa neutraali · negatiivinen · positiivinen yhtä suuri · positiivinen vähemmän | sauva ja villa, varausmerkkien määrä vaihtelee |
| 7 | fy6-11 `ennuste-1` (voima levyjen välissä) | U-käyrä · vakio · kaari · nouseva kohti positiivista | neljä F(korkeus)-kuvaajaa |
| 8 | fy6-11 `tarkistus-1` (elektroni levyjen välissä) | E alas, F ylös · molemmat alas · molemmat ylös · E alas, ei voimaa | levyt, elektroni ja kaksi nuolta |
| 9 | fy6-13 `tarkistus-2` (kondensaattorin latausvirta) | laskeva · nouseva · tasanne ja pudotus · nolla | neljä I(t)-kuvaajaa |

## Hylätyt tai jätetyt (ryhmittäin)

| Ryhmä | Tehtävät | Syy |
|---|---|---|
| Lukuarvot, laskennalliset, suuruusluokka | pankin L1-10, L2-08/09/11 yms., fy6-7, fy6-16 | vaihtoehdot lukuja |
| Syy, väite, selitys | useimmat pankin L1-06/L1-07/L2-06, `models`-asettelu (fy6-10 `ennuste-3`, fy6-15 `ennuste-2`) | vaihtoehdot eroavat selityksellä |
| Kaksi vaihtoehtoa saisi saman kuvan | fy6-11 L1-07 (kaksi "oikealle"), fy6-14 L1-06 ja `tarkistus-1`, fy6-12 `tarkistus-1`, fy6-10 `tarkistus-1` (kaksi positiivista hiusta), fy6-9 `ennuste-1` | tekstiksi |
| Annetun kuvion tai aineiston lukeminen | fy6-5 `ennuste-1` ja `ennuste-2`, fy6-11 `tarkistus-2`, fy6-14 L2-08 ja `tarkistus-2`, fy6-13 L2-06 | kuva toistaisi tehtävänannon |
| Sopisi, ei ehditty (jatko) | fy6-1 pankki L1-06 ja L1-07 (virran suunta, avoin kytkin), fy6-9 pankki L1-07 (virran suunta akussa), fy6-13 `tarkistus-1` (kapasitanssi), fy6-1 `pred-1`, fy6-2 `ennuste-2` | budjetti; ehdokkaita |
| Jo kuvina (ennallaan) | fy6-1 `check-3`, fy6-15 `tarkistus-2`, fy6-11 pankki L2-08, fy6-3 pankki L1-09 | vanhat tehtävät |

## Kuvat
Ennen/jälkeen-kuvakaappaukset (1280 ja 360 px, valinnat näkyvissä, ratkaisut auki): `2026-12-10-kuvavaihtoehdot-fy6/`.
Oikeaa vastausta ei ole piirretty huolellisemmin; kuvien tekstit eivät kerro oikeaa vastausta. Kolme kieltä (fi, en, fi-easy).
