VERDICT: PASS
CONTENT-HASH: 9fb7a2ac07ba5a15

Kierros 2 (delta). Vertasin kolmen kielen JSONia (HEAD) työpuun versioon tehtävä kerrallaan: muuttuneet tehtävät ovat vain p-4 ja p-10 kaikilla kielillä (fi, en, fi-easy); muut 26 tehtävää ovat sisällöltään identtiset (muotoilu eroaa). p-4: kuvaaja fy3-4/pressure-depth näyttää 0–10 m (figcat: p0 = 101 kPa, noin 199 kPa 10 m:ssä, noin 10 kPa/m), joten 25 m on alueen ulkopuolella ja tehtävä vaatii kaavan p = p0 + ρgh. Laskin Pythonilla: 101 + 1000·9,81·25/1000 = 346,25 kPa, vastaus 346,25 täsmää; ratkaisun pyöristetty 346 kPa on 2 % toleranssin sisällä. Virhearvo 245,25 kPa on pelkkä hydrostaattinen paine, ja palaute kuvaa juuri sen. Järkevyystarkistus (noin 250 + 101 ≈ 350 kPa) on oikein. Kolme kieltä vastaavat: sama kuva, vastaus, toleranssi, yksikkö, virhearvo ja ratkaisun luvut. p-10: vain nimi vaihtui (Jäykän astian lämmitys / Heating a rigid vessel); kysymys, vaihtoehdot (täsmälleen yksi oikea: tilavuus) ja palautteet ovat ennallaan ja oikein, eikä uusi nimi paljasta vastausta.

## Blocking
Ei ole.

## Polish
- p-23: tehtävänanto "Piirrä pisteisiin suora ... Laske laskemalla" on kömpelö, ja virhearvon −100 palaute ("silmämääräinen arvio") ei kuvaa laskuvirhettä.
- p-9 ja p-10: kysytään vakiota suuretta, mutta ainemäärä on myös vakio. Ratkaisu mainitsee sen vain p-10:ssä suluissa.
- p-13: "hiilidioksidia sisältävän kaasun" on epäselvä sanamuoto.
- p-12: ratkaisu pyöristää 124,65 kPa → 125 kPa, vastaus on 124,65 (toleranssi kattaa).
- Figcat-katalogissa fy3-9/kelvin-points on merkitty kielissä en ja fi-easy "missing 1". Kuvan tekstiasia, ei fysiikkaa.
- p-22: ainemäärän vakioisuus pitäisi mainita (astia sanotaan suljetuksi vain kuvauksessa).
- p-4 (uusi): ratkaisun "noin 10 kPa/m" on pyöristys (9,81 kPa/m); sopii järkevyystarkistukseen.

Checked: p-4 ja p-10 kaikilla kolmella kielellä, loput 26 tehtävää ennallaan, laskut Pythonilla, figcat-kuvaus, toleranssi. Hash alussa 9fb7a2ac07ba5a15 (pankki-hash).
