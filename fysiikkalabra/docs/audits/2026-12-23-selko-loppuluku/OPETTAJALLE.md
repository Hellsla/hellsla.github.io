# FY1 ja FY2: suomen tekstin korjaukset opettajan päätettäväksi

Selkosuomen loppuluku löysi 117 kohtaa, joissa sama vika on myös suomessa. Tässä on niistä 20 tärkeintä. Muut ovat raportissa `FY1-2.md`, merkintä ”sama suomessa”.

Näitä ei ole muutettu mihinkään, eivätkä ne ole tiedostoissa `patch-fy1.diff` ja `patch-fy2.diff`. Hyväksytty muutos tehdään suomeen ja samalla selkosuomeen. Englanti pitää tarkistaa samasta kohdasta.

Tiedostot ovat kansiossa `fysiikkalabra/content/fi/`. Rivit: FY1 haarasta `claude/fy1-mc-toteutus` (#1944, 32a68ba7), FY2 `main`ista (38c71a4e). JSON-tiedostojen kaavoissa kenoviiva on kahdennettu kuten tiedostossa.

Vastaa numeroilla, esimerkiksi ”kaikki” tai ”kaikki paitsi 5 ja 9”.

## Laskun tai päättelyn kannalta tärkeimmät

**1. FY2/fy2-2/exercises/exercises.json:218**

- NYT: Aamupala koostuu taulukon ruoista. Laske
- UUSI: Aamupala koostuu taulukon ruoista. Taulukon $E_{100}$ on energia $100\\,\\text{g}$:ssa ruokaa. Laske
- Miksi: Tunnusta $E_{100}$ ei selitetä tehtävässä. Ilman selitystä laskua ei voi aloittaa.

**2. FY1/fy1-1/exercises/exercises.json:122**

- NYT: joten Aurinko olisi Kuuta lähempänä ja näyttäisi tuhat kertaa Kuuta suuremmalta.
- UUSI: joten Aurinko olisi Kuuta lähempänä. Se on mahdotonta: etäisyys on pienempi kuin Auringon säde, joka on noin $7\\cdot10^{8}\\,\\text{m}$.
- Miksi: Etäisyys 1,5·10⁸ m on pienempi kuin Auringon säde, joten Maa olisi Auringon sisällä. ”Tuhat kertaa Kuuta suurempi” ei voi näkyä taivaalla.

**3. FY1/fy1-5/inquiry.json:266**

- NYT: se pienenee tasaisesti
- UUSI: se pienenee
- Miksi: Osamäärät 0,90; 0,75; 0,63; 0,63; 0,56 eivät pienene tasaisesti.

**4. FY2/fy2-1/exercises/exercises.json:189**

- NYT: eli noin 60 miljoonaa joulea.
- UUSI: eli noin 60 miljoonaa joulea. Lähin kymmenpotenssi on $10^{8}\\,\\text{J}$.
- Miksi: Palaute päättyy arvoon 6·10⁷ J eikä kerro, miksi oikea vaihtoehto on 10⁸ J eikä 10⁷ J.

**5. FY1/fy1-1/exercises/exercises.json:101**

- NYT: Kohde näyttää yhtä suurelta, kun sen etäisyys on yhtä monta kertaa Kuun etäisyys kuin sen halkaisija on Kuun halkaisija.
- UUSI: Kohde näyttää yhtä suurelta kuin Kuu, kun se on yhtä monta kertaa Kuuta kauempana kuin se on Kuuta leveämpi.
- Miksi: Tehtävän tärkein ehto. Siitä puuttuu, mihin kokoa verrataan (”yhtä suurelta kuin Kuu”). Sama virke on ratkaisussa solutions.md:215.

**6. FY1/fy1-3/exercises/exercises.json:451**

- NYT: Kuinka suuri on $60\\,\\text{ns}$:n poikkeaman
- UUSI: Neutriinot näyttivät saapuvan $60\\,\\text{ns}$ aikaisemmin kuin valo. Kuinka suuri on tämän poikkeaman
- Miksi: Tehtävä ei kerro, mikä 60 ns:n poikkeama on.

**7. FY1/fy1-3/exercises/solutions.md:97**

- NYT: suhteellinen osuus verrataan oikeaan aikaan
- UUSI: suhteellinen osuus lasketaan jakamalla virhe oikealla ajalla
- Miksi: Virke on kieliopillisesti rikki eikä kerro laskutapaa.

**8. FY2/koe/solutions.md:415**

- NYT: joten saman matkan energiasta kuluu sähkönä noin kolmasosa ravintoenergian määrästä
- UUSI: joten samaan matkaan tarvitaan sähköenergiaa noin kolmasosa siitä, mitä tarvitaan ravintoenergiaa
- Miksi: Mallivastauksesta ei selviä, mitä verrataan mihin.

**9. FY1/fy1-4/lesson.md:241**

- NYT: Jännite $U$ mitattiin kuormituksen $x$ arvoilla $x = 2\ldots 10$.
- UUSI: Jännite $U$ mitattiin kuormituksen $x$ arvoilla $x = 2\ldots 10$, ja pisteisiin sovitettiin suora.
- Miksi: Kysymys ei kerro, että arvot luetaan sovitetulta suoralta. Kohtaa $x = 30$ ei ole mitattu.

**10. FY1/rutiinit/fy1-r-yksikot.json:121**

- NYT: Tilavuuden muunnoskerroin on kuutioitu:
- UUSI: Tilavuuden muunnoskerroin pitää kuutioida:
- Miksi: Palaute väärään vastaukseen: opiskelija ei kuutioinut kerrointa, joten ”on kuutioitu” kuulostaa kuvaukselta siitä, mitä hän teki.

## Väärä sana tai viittaus

**11. FY2/fy2-5/exercises/solutions.md:300**

- NYT: (oppitunnin energiatikapuut)
- UUSI: (luvun *Energian muuntuminen ja yksikkö joule* kuva)
- Miksi: Kuva on luvussa fy2-2, ei tällä oppitunnilla.

**12. FY2/koe/solutions.md:145**

- NYT: lähivuosikymmeninä
- UUSI: viime vuosikymmeninä
- Miksi: ”Lähivuosikymmenet” tarkoittaa tulevia vuosikymmeniä. Puu on sitonut hiilen jo ennen hakkuuta.

**13. FY2/fy2-7/inquiry.json:401**

- NYT: vesi pumpataan ylempään altaaseen ja varastoituu potentiaalienergiaksi
- UUSI: vesi pumpataan ylempään altaaseen ja energia varastoituu veden potentiaalienergiaksi
- Miksi: Vesi ei muutu energiaksi.

**14. FY1/fy1-7/exercises/solutions.md:99**

- NYT: kuparikappale olisi noin $3{,}3$ kertaa niin massiivinen kuin alumiinikappale
- UUSI: kuparikappaleen massa olisi noin $3{,}3$ kertaa alumiinikappaleen massa
- Miksi: ”Massiivinen” tarkoittaa myös umpinaista, ja tehtävä koskee juuri umpinaista ja onttoa.

**15. FY2/fy2-4/exercises/solutions.md:290**

- NYT: energiavuokaaviota
- UUSI: energiavirtakuviota
- Miksi: Muualla luvussa sama kuva on energiavirtakuvio.

**16. FY2/fy2-8/exercises/solutions.md:370**

- NYT: elinkaaripäästöjen arvio on epävarmuudeltaan suurempi kuin $1\,\%$
- UUSI: elinkaaripäästöjen arvion epävarmuus on suurempi kuin $1\,\%$
- Miksi: Virke sanoo, että arvio on suurempi kuin 1 %. Tarkoitus on, että epävarmuus on.

**17. FY2/fy2-2/exercises/solutions.md:85**

- NYT: Valo ei säily mihinkään vaan lämmittää pintoja.
- UUSI: Valo ei jää valoksi, vaan se lämmittää pintoja.
- Miksi: ”Säilyä mihinkään” ei ole suomea.

**18. FY1/fy1-2/exercises/solutions.md:216**

- NYT: jaettuna tehon $85\,\text{W}$ arviolla $90\,\text{W}$
- UUSI: jaettuna teholla $90\,\text{W}$ (tehon $85\,\text{W}$ pyöristetty arvo)
- Miksi: Virkkeestä ei selviä, millä luvulla jaetaan.

**19. FY1/fy1-6/inquiry.json:357**

- NYT: en mittauksia
- UUSI: eivät mittauksia
- Miksi: Kielivirhe: subjekti on ”luvut”.

**20. FY1/fy1-8/lesson.md:67**

- NYT: Älä poista tai korjaa hiljaa mittausta, joka näyttää oudolta:
- UUSI: Älä poista tai korjaa outoa mittausta kertomatta siitä:
- Miksi: ”Hiljaa” ymmärtyy hiljaiseksi ääneksi. Sama sana on kysymyksessä exit-ticket.json:7.
