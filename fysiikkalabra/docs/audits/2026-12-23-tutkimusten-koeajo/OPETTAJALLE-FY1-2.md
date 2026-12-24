# FY1 ja FY2, simulaatiotutkimukset: päätettävää opettajalle (23.12.2026)

Seitsemän ehdotusta puhelimella tehdystä koeajosta (perustelut: `FY1-2.md`). Mitään näistä ei ole tehty. Vastaukseksi riittää esimerkiksi
"hyväksyn 1–5, 6 ei". Tässä ovat suomenkieliset tekstit; englanti ja selkosuomi muutetaan hyväksytyn tekstin mukaan.

## Muuttuvat tekstit

**1. fy2-2, Sovella (akkuun jäävä energia): palaute vastaukselle 351 GJ**
Sama palaute näkyy myös vastaukselle 350,7, jossa opiskelija vähensi kuluttajien energian mutta unohti muuntaa sen.

- NYT: Vähensit vain verkon lämmön, 360 GJ − 9 GJ. Kuluttajien käyttämä energia 300 GJ on myös poistettava ennen akkuun jäävää.
- UUSI: Kuluttajien käyttämä energia puuttuu laskusta, tai se on siinä väärässä yksikössä. Muunna se ensin: 0,300 TJ = 300 GJ. Vähennä sitten tuotetusta energiasta sekä 9 GJ että 300 GJ.

**2. fy2-1, koe 2: oikean vastauksen palaute**
Opiskelija saa valita hetket itse, joten luvut 143 J ja 838 J eivät aina ole hänen taulukossaan.

- NYT: Oikein. Mekaaninen energia pienenee noin 981 J:sta noin 143 J:iin, ja lämpöenergia kasvaa nollasta noin 838 J:iin. Kokonaisenergia pysyy 981 J:na.
- UUSI: Oikein. Mekaaninen energia pienenee ja lämpöenergia kasvaa. Esimerkiksi hetkellä 16 s mekaaninen energia on enää noin 143 J ja lämpöenergia noin 838 J. Kokonaisenergia pysyy 981 J:na.

**3. fy1-1, kokeet 1–3: suureen nimi Alkutila-laatikossa**
Simulaatiossa ei ole kirjainta L, vaan siinä lukee "Näkymän leveys 10^−9 m".

- NYT: L = −9
- UUSI: näkymän leveyden suuruusluokka = −9

## Teksti ei muutu, mutta tehtävä toimii eri tavalla

**4. fy1-1, koe 1 (suuruusluokkien ero): vastaus 100 000**

- NYT: Suuruusluokka on väärä. Tarkista yksikkö.
- UUSI: sama palaute, joka näkyy jo vastaukselle 65 000: "Tämä on kokojen suhde eli se, kuinka monta kertaa suurempi atomi on. Kysytty on kymmenpotenssin askelten määrä eli eksponenttien erotus."

**5. fy2-3, Testaa ja arvioi, kohta 2: vastaus 13**

- NYT: Vain 13,3 saa palautteen "Jaoit tunteina annetun energian minuuteilla". Vastaus 13 saa viestin "Ei aivan."
- UUSI: Molemmat saavat saman palautteen (virhearvo 13,3 → 13,2).

**6. fy2-8, koe: montako mittausta tarvitaan**

- NYT: Kysymys avautuu kolmesta mittauksesta, vaikka taso "ei kasvihuonekaasuja" puuttuisi. Kysymys vertaa juuri siihen.
- UUSI: Kysymys ja ennusteen palaute avautuvat neljästä mittauksesta. Ohje pyytää jo nyt kaikkia neljää tasoa.

**7. Kaikki luvut: kehote jää näkyviin ennusteen tallennuksen jälkeen**

- NYT: Jos *Vastaa*-painiketta painaa ennen valintaa, "Valitse ensin vaihtoehto." jää näkyviin myös tallennetun ennusteen alle.
- UUSI: Kehote katoaa, kun ennuste tallentuu.

## Tiedoksi

- **Muualla:** "Lähellä"-viestin peittämät palautteet luvuissa fy1-3 ja fy2-6 ovat jo ehdotuksena PR:ssä #1974.
- **Pyöristys fy2-1:n vapaassa simulaatiossa** (1472 J ja 1471 J) ei koske tekstiä eikä kokeita. Se jää simulaation tekniseksi korjaukseksi.
- **#1807 ja #1810:** #1807:ssä on luvuista fy1-2, fy1-3, fy2-1 ja fy2-4 muita tekstikohtia. #1810 ei koske FY1:tä eikä FY2:ta.
