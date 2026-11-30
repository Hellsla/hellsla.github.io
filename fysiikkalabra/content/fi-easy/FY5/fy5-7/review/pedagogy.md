VERDICT: PASS
CONTENT-HASH: d11e7f6ed13cfbb1

## Blocking

## Polish
- lesson.md "Kaava: Sinimuotoinen värähtely" — selkeä suomi: sanoja ei selitetä ensi käytöllä: *radiaani* (ja miksi laskin asetetaan radiaanitilaan), *mittausepävarmuus*, *sovittaa*, *liiketunnistin*. Lisää lyhyt selitys (esim. "radiaani on kulman yksikkö, jolla koko kierros on $2\pi$") ensimmäiseen kohtaan.
- inquiry.json hook — "mittaa paikan kaksikymmentä kertaa sekunnissa", mutta simulaation aineistossa pisteitä on $10$ sekunnissa (kymmenesosasekunnin välein) — yhdenmukaista luvut.
- inquiry.json ennuste-2 — ennuste on lähes pelkkää kaavan $f = 1/T$ lukemista, eikä koe voi yllättää; kelpaa lämmittelynä, mutta ennuste-1 kantaa varsinaisen virhekäsityksen. Harkitse ennuste-2 merkitsemistä lisäennusteeksi.
- inquiry.json koe-3 hint 3 — vihje kertoo jo jaksonajan likiarvon (hieman yli $2\,\text{s}$) ja ensimmäinen vihje kertoo, mitä d kertoo; kolmas vihje voisi pyytää vain lukemaan toisen ylösohituksen itse.
- exit-ticket / lesson.md "Yleinen virhekäsitys" — luku on pitkä (kolme virhettä); jaksonajan ja puolijakson virhe toistuu viidessä paikassa (pysähdy, virhe, tarkistus-2, vihjeet, teksti). Hyvä vahvistus, mutta teksti voisi olla lyhyempi.

## Checked
- Polku: hook (liiketunnistimen käyrä) -> kertaus -> kaksi ennustetta -> sim + 3 koetta -> johtopäätös -> teoria -> esimerkki -> tehtävät -> tarkistus; yksi oppitunnin työmäärä, tavoitteet (T, f, A, sinisovitus) katetaan.
- Ennuste-1 voi kumoutua: koe-1 lukitsee T:n, vain A muuttuu, d eri arvoilla; väärien vaihtoehtojen palaute korjaa ($2A$ vs $A$), palaute avautuu vasta kokeiden jälkeen.
- Koe-3 on aito itsenäinen sovitus (A:n ja T:n luku kuvaajasta, d minimiin); d ei mene nollaan -> mallin ja mittauksen ero käsitelty.
- Simulaation numerot nimetty mallin arvoiksi; sim 390 px selkeä: kuva, säätimet, lukemat; teksti laatikoiden takana.
- Havainnollistus: kuvaajat (kuvaaja, sovitus, tarkistus-2) luettavissa; kuvan 12 aika-akselin merkinnät eivät paljasta vastausta.
- Esimerkki porrastettu seitsemään vaiheeseen; symbolinen ratkaisu ennen lukuja; järkevyystarkistus mukana; ei toista tehtäviä.
- Laskut tarkistettu: $\sin 2{,}618 = 0{,}5$, $3{,}8\,\text{cm}$, virhearvot (asteet, $T=f$) vastaavat todellisia virheitä.
- Etsi virhe, vaihe, siirto, kolme tarkistusta: harhakäsityspohjaiset vaihtoehdot ja korjaava palaute; poistumislippu testaa ydinideaa.
- Suomi: yksiköt LaTeXissa, sijamuodot kunnossa, termit sanaston mukaiset.
