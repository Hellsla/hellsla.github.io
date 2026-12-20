# FY1: simulaatioiden grafiikan inventaario (työjono 91, B 429)

Tehty 2026-12-14. Lähteet: `assets/sims/fy1/<id>/sim.js` ja kuvakaappaukset rakennetusta sivusta (360 × 740, 390 × 844, 1280 px).
FY1:ssä on kuusi simulaatiota, yksi kussakin luvussa 1–6; luvuissa *Tiheys* (fy1-7) ja *Oma kokeellinen tutkimus* (fy1-8) ei ole simulaatiota.
Kaikki ovat p5.js-piirroksia 600 × 400 -kankaalle, tekstit KaTeX-kerroksessa (`lab()`), ei kuvatiedostoja.

Rajaus (B 429): vain piirros. Ei säätimiä, asettelua, tekstejä, toimintaa eikä fysiikkaa. Tyyli, paletti ja viivapaksuudet pysyvät.
Riski = todennäköisyys, että muutos koskee muuta kuin ulkoasua (testit, luettavuus pienellä näytöllä, merkitys).

| sim-id | oppitunti (luku) | nykytila | parannusideat | riski |
|---|---|---|---|---|
| fy1-1 | Fysiikka tieteenä ja maailmankaikkeuden mittasuhteet | Rikas: piirretyt kohteet (pallo, ihminen, valas, …) liukuväritaustalla, logaritminen kokojana, zoomaus ja raahaus. 688 riviä. | Vähän tehtävää: kohteiden pehmeä varjo maahan, kokojanan valitun alueen korostus pehmeämmäksi, zoomauksen pehmennys (siirtymä muutamassa kuvassa). | Keskisuuri: laaja koodi, raahaus ja nimiöiden kutistus; rajapinta riviin 58 (raahaus). Hyöty pieni. |
| fy1-2 | Suureet, yksiköt ja SI-järjestelmä | Rikas: Aurinko pilkkuineen, tähtitausta, etäisyysjana, tummat nimiölaatat. 381 riviä. | Vähän tehtävää: Auringon reunan hehku, planeettojen valaistu puoli Auringosta päin, tähtien kokoerot. | Keskisuuri: tumma tausta ja nimiölaattojen kontrasti; rullan käsittely on rivin 53/58 asia. Hyöty pieni. |
| fy1-3 | Mittaaminen ja mittauksen luotettavuus | Kohtalainen: ramppi, pallo, sekuntikello, pistekuvio. Tausta loppuu jyrkästi harmaaseen, pisteet litteitä, kellossa ei syvyyttä. | Rampin ja tuen varjo pöydälle, pallolle heijastus ja varjo, kellolle kehys ja painikkeen korostus, pistekuvio valkoiselle kortille, uusin piste hehkulla. | Pieni: pisteiden paikka on dataa (testi `dotTop`), sitä ei muuteta. |
| fy1-4 | Graafinen esitys ja suoran sovittaminen | Pelkkä kuvaaja: pisteet, oma suora, poikkeamajanat. Selkeä mutta litteä. Opettaja 2026-12-05 (B 280): fy1-4 pysyy ennallaan (koski toimintoja). | Kuvaaja valkoiselle kortille, pisteille pehmeä varjo, suoran alle haalea hehku. Ei muuta. | Pieni; hyöty pieni. Ei tehdä ilman eri päätöstä, jos B 280 tulkitaan koskemaan myös ulkoasua. |
| **fy1-5** | **Tasainen liike – nopeus, paikka ja kuvaajat** | **Köyhin kohtaus: tie on tasainen harmaa palkki taivaan päällä, vaunu 34 px ilman varjoa, kuvaaja ilman taustaa.** | **Taivas pilvineen ja kaukaiset mäet, maa, tie syvyydellä (reunaviivat, keskiviiva, reunan paksuus), vaunulle varjo, valaistus, lasi, vanteet ja vierivät pyörät, vauhtiviivat ajon aikana, kuvaaja kortille, suoran hehku, kulmakerroinkolmion sävy, nykyhetken kehä.** | **Pieni: testit lukevat vain tilaa ja nimiöitä; yksikään paikka, nimiö tai väri ei muutu.** |
| fy1-6 | Putoamiskiihtyvyys: v = gt | Kohtalainen: pallot liukuvärillä, asteikko, lasiputki tyhjiössä, (t,v)-kuvaaja. Maa on tasainen palkki, putki pelkkä ääriviiva. | Lasiputkelle heijastus ja päätykappaleet, palloille varjo maahan osuessa ja liikesumeus nopeuden mukaan, ilmassa haaleat ilmavirtaviivat pallon ohi, maalle pinta, kuvaaja kortille, käyrien hehku. | Keskisuuri: ilmavirran piirtäminen koskee merkitystä (ilmanvastus) ja vaatii tiedekatselmoijan huolellisen luennan. |

## Valinta pilotiksi: fy1-5

Näkyvin hyöty: kohtaus oli kurssin köyhin (yksi palkki ja pieni vaunu), ja luku on FY1:n ensimmäinen, jossa kappale liikkuu, joten
kuva ja liike ovat itse asia. Riski on pienin: simulaation testit (44 väittämää) lukevat tilaa, säätimiä ja nimiöitä, eivät pikseleitä.

## Ehdotettu järjestys loppuun

1. fy1-6 (sama kuvaajakortti ja hehku kuin fy1-5:ssä, jotta kaksi liikesimulaatiota näyttävät samalta perheeltä).
2. fy1-3 (kortti pistekuviolle, varjot).
3. fy1-4 vain, jos opettajan B 280 ei estä ulkoasun muutosta.
4. fy1-1 ja fy1-2 viimeisinä ja kevyesti: ne ovat jo kurssin näyttävimmät.

## Jaetut tiedostot

Pilotti ei tarvinnut jaettua muutosta. Kuvaajakortti ja hehku on kirjoitettu fy1-5:n omaan `sim.js`:ään; jos sama halutaan
kaikkiin kursseihin, yhteinen apufunktio `templates/sim-embed.js`:ssä olisi jaettu muutos ja ajettaisiin yksin.
