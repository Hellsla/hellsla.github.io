# FY8:n rutiiniharjoitukset, tyypit 7, 8 ja 12 (103.8, toinen erä)

Erillinen luonnos generaattorin PR:n #1826 päällä (tarvitsee `exp`- ja `Mpc`-lisäykset). Jokaisesta pohjasta on yksi valmis esimerkkitehtävä, vastaus ja kuva. Kaikki tekstit suomeksi: [TEKSTIT-7-8-12.md](TEKSTIT-7-8-12.md).

## Avoimet kysymykset

| # | Kysymys | Suositus |
|---|---|---|
| 1 | Kuvasta luettuja arvoja käsitellään tarkkoina, joten vastauksessa on kolme merkitsevää numeroa (luku itse käyttää puoliintumispaksuudelle kahta). Käykö? | Kyllä. |
| 2 | Hajoamislaissa puoliintumisaika 110 min osuu kuvan ruutuviivojen väliin. Jos lukee 108 min, oikea menetelmä voi jäädä yli 2 %:n. Muutetaanko ratkaisu lukemaan piste 120 MBq kohdalla 220 min, tai annetaanko puoliintumisaika tekstissä? | Puoliintumisaika tekstiin. |
| 3 | Virhepalautteet poikkeavat aiheluettelosta (hajoamislaki): lineaarista vähenemistä ei voi mallintaa variantissa, jossa lasketaan aktiivisuus. Käykö? | Kyllä. |
| 4 | Pienet viimeistelyt: vastauksessa ”on 3” ilman sanoja ”merkitsevää numeroa”; vaimenemisen yksi virhepalaute on raskas; fi-easy ei selitä sanaa ”etääntymisnopeus”; punasiirtymän Järkevyys ”v = cz pätee likimain”. Korjataanko? | Seuraavassa kierroksessa. |

Osa arvoista puuttuu arvonnasta, koska tyypillinen virhe osuisi liian lähelle oikeaa vastausta (esimerkiksi paksuus noin 20–27 mm).

## Katselmoinnit

Tiede ja pedagogiikka: kaikki kolme PASS (kierros 1). Ulkoasu: hajoamislaki ja punasiirtymä PASS, vaimeneminen PASS toisella kierroksella (kuvan pystyakselin suure lisätty). Katsottu 360 px:llä; muita leveyksiä ei ole tarkistettu näillä kolmella.

## 10. Hajoamislaki (`fy8-r-hajoamislaki`)

**Tehtävä.** Potilas odottaa PET-kuvausta, ja hänelle varatussa ruiskussa on fluori-18:lla merkittyä merkkiainetta (FDG). Kuvassa on ruiskun aktiivisuus $A$ ajan $t$ funktiona, kun $t=0$ on täyttöhetki. Käsittele kuvasta luettuja arvoja tarkkoina. Täytöstä on kulunut $120\,\text{min}$. Mikä on ruiskun aktiivisuus silloin?

![Tehtävän kuva](../../../assets/pics/fy8/rutiini-fdg.png)

**Vastaus.** $225\,\text{MBq}$

<details><summary>Kortti puhelimella (360 px), ratkaisu auki</summary>

![hajoamislaki](kuvat_opettajalle/hajoamislaki.png)

</details>

## 11. Gammasäteilyn vaimeneminen (`fy8-r-vaimeneminen`)

**Tehtävä.** Fysiikan työssä opiskelija lisää gammalähteen ja GM-putken väliin tuntemattoman aineen levyjä. Kuvassa on nettopulssitaajuus, josta taustasäteily on vähennetty, levyjen kokonaispaksuuden $d$ funktiona. Käsittele kuvasta luettuja arvoja tarkkoina. Levyjen kokonaispaksuus on $d=15{,}3\,\text{mm}$. Vastauksen yksikkö $\text{min}^{-1}$ tarkoittaa pulsseja minuutissa. Mikä on nettopulssitaajuus levyjen takana?

![Tehtävän kuva](../../../assets/pics/fy8/rutiini-vaimennus.png)

**Vastaus.** $331\,\text{min}^{-1}$

<details><summary>Kortti puhelimella (360 px), ratkaisu auki</summary>

![vaimeneminen](kuvat_opettajalle/vaimeneminen.png)

</details>

## 12. Punasiirtymä ja etäisyys (`fy8-r-punasiirtyma`)

**Tehtävä.** Taivaan kartoituksessa löytyy galaksi, jonka punasiirtymä on $z=0{,}0100$. Kuvassa on yhdeksän galaksin etääntymisnopeus $v$ etäisyyden $d$ funktiona ja pisteisiin sovitettu suora. Valon nopeus on $c=2{,}998\cdot10^{5}\,\text{km/s}$. Käsittele kuvasta luettuja arvoja tarkkoina. Kuinka kaukana galaksi on kuvan aineiston perusteella?

![Tehtävän kuva](../../../assets/pics/fy8/rutiini-hubble.png)

**Vastaus.** $41{,}6\,\text{Mpc}$

<details><summary>Kortti puhelimella (360 px), ratkaisu auki</summary>

![punasiirtyma](kuvat_opettajalle/punasiirtyma.png)

</details>
