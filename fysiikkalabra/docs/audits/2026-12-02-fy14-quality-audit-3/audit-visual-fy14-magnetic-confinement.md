# Visuaalinen auditointi: fy14-magnetic-confinement (en), kierros 1

CONTENT-HASH: 0fb5ed28dd755d9a (sama alussa ja lopussa)
Tila: täysi auditointi, arvioitu ilman aiempaa PASSia. Ei oletettuja virheitä: jokainen löydös perustuu avattuun kaappaukseen.

## Critical
Ei löydöksiä.

## Major

- **[Major] Kuva `torus` (unit.md 180–184), kaappaukset `stage-selita-390-4`, `stage-selita-1280-3`.**
  Evidence: 390 px:ssä kuvan tekstit ("open ends: particles leak", "a ring: no ends") ovat noin 9 px, selvästi pienempiä kuin muu teksti. 1280 px:ssä kuva on sijoitettu tekstin viereen vain noin 415 px leveäksi. Vasemman putken päissä näkyvät "ulos karkaavat, kierteittäin kulkevat hiukkaset" ovat pelkät pienet "W"-muotoiset kuviot, jotka ovat tunnistamattomia ja koskettavat kuvan reunaa. Kuva ei myöskään näytä sitä, mistä viereinen kappale puhuu: "coils are closer together on the inside, field stronger near the centre". Kelojen tiheys sisä- ja ulkoreunalla ei erotu.
  Miksi se haittaa: kuva ei opeta viereisen kappaleen pointtia (kenttä on voimakkaampi sisäreunalla) ja sen tekstit ovat puhelimella liian pieniä. Vrt. NOTES §3: teksti vähintään 24 px viewBoxissa.
  Ehdotus: piirrä kuva suuremmalla tekstillä ja jätä "W"-hiukkaset pois tai piirrä ne luettaviksi kierteiksi. Lisää toruksen sisä- ja ulkoreunan kelavälin ero esimerkiksi kahdella merkinnällä $B$ ($\text{stronger}$/$\text{weaker}$). Kuvan voi pitää yhdessä sarakkeessa kahtena päällekkäisenä paneelina.

## Minor

- **[Minor] Kuva `lorentz`, `stage-selita-1280-1`.** Kaksi hiukkasen asemaa samalla ympyrällä tuottaa kaksi $\overline{F}$-nimeä, jotka ovat lähellä toisiaan (alempi ja oikeanpuoleinen). Liikesuuntaa osoittava kaarinuoli alkaa kosketuksissa selitelaatikon ($\otimes\ \overline{B}$ into the page) kulmaan. Ehdotus: yksi hiukkasen asema riittää, tai nimeä voimat kerran ja siirrä kaarinuolta.
- **[Minor] Kuva `mirror`, `stage-selita-1280-2`, `selita-390-2`.** Nimi $v_{\parallel}$ on kuvan alareunassa, kaukana vaakasuuntaisesta katkoviivasta, johon se kuuluu, ja päättyy lähelle alempaa kenttäviivaa. Katkoviiva $v_{\parallel}$ on vihreä kuten kenttäviivat, mikä sekoittuu. Teksti on 390 px:ssä pieni (noin 9–10 px). Ehdotus: nimi katkoviivan viereen, nopeuskomponenteille sininen sävy (hiukkasen nopeus sininen, kenttä vihreä).
- **[Minor] Kokeiden "Initial state" -rivi, `stage-tutki-1280-1`, `tutki-390-2`.** "speed $v$ = 2 000 000, field $B$ = 1" ja "$\theta$ = 60" ovat ilman yksikköä (m/s, T, °), vaikka "Kept constant" -rivillä yksiköt ovat. Pitäisi näkyä "$2\,000\,000\ \text{m/s}$", "$1\ \text{T}$", "$60^\circ$" (NOTES §1: luku ja yksikkö yhtenä kaavana). Korjaus kuuluu jaettuun komponenttiin (scripts/inquiry.py), ei yksikköön.
- **[Minor] Typografia: yksikön väli.** Koko yksikön teksti kirjoittaa `5.0\ \text{T}` ja `1.0 \cdot 10^{6}\ \text{m/s}` (sidottu välilyönti `\ `), ei ohutta väliä `\,` (NOTES §1). Sivulla väli näkyy selvästi leveänä (`stage-sovella-1280-1`, esim. "5.0  T"). Teacher.md:ssä on lisäksi tavallisena tekstinä "(10°, 40°, 80°)" ja "5.3 T" lähteen otsikoissa; teacher.md:n kulmat ovat suureita ilman LaTeXia. Ehdotus: `\ ` → `\,` ja kulmat `$10^\circ$`.
- **[Minor] Esimerkin otsikko ja simulaation kenttä.** (a) "Example 2: Apply: can the plasma hold its alpha particles?" sisältää "Apply:" kahdesti peräkkäin otsikkorakenteessa (Examples-vaihe + nimi). Ehdotus: "Example 2: Can the plasma hold its alpha particles?". (b) Simulaation "Electric field" -valintaruutu on omalla rivillään ja sen nimi sen alla, mikä näyttää irralliselta (`sim-1280-1`, `sim-390-1`). (c) Laskun rivi "= 5.08 · 10⁻² m = 5.08 cm" näyttää kolme merkitsevää numeroa ennen vastausta "5.1 cm" (`sovella-390-2`); perustelu on annettu, mutta rivit voisi merkitä "≈".

## Mitä tarkistettiin ja miten

Luettu: kaikki viisi kontaktiarkkia (contact-1 … contact-5), sekä täysikokoisina `top`/`intro-1280`, `stage-selita-390-2/3/4`, `stage-selita-1280-1/2/3`, `stage-tutki-1280-1`, `stage-tutki-390-2`, `stage-sovella-390-1/2`, `stage-sovella-1280-1`, `sim-1280-1`. Muut kaappaukset (herata, ennusta, tarkista, fx, sources, teacher) luettu kontaktiarkeilta: ei ongelmia yli luettavuuden: ei vaakasuuntaista ylivuotoa, kortit pysyvät sarakkeessa, vihjeet, ratkaisut ja palaute avautuvat korttien sisällä. Hero-kuva (ei tekstiä, rengasmainen plasma kehyksineen) on rauhallinen, ydin keskikolmanneksessa, luettava 390 px:ssä. Lorentz-kuvan fysiikka tarkistettu silmämääräisesti (ylöspäin kulkevaan positiiviseen hiukkaseen vasemmalle osoittava voima, $\overline{B}$ sivun sisään: johdonmukainen); fysiikan oikeellisuus kuuluu tiedearvioijalle. Väri­konventio (voima punainen, nopeus sininen) noudatettu kuvissa ja simulaatiossa.

Selkeä kielellinen arvio (English): sujuva, yhtenäinen opettava ääni, ei mekaanisia fraaseja; termit (loss cone, pitch angle, gyroradius) johdonmukaisia. Kaavat renderöityvät oikein (`\dfrac`, aligned, `\cdot`), ei punaista KaTeX-lähdettä. Laskuketjun `r`-rivin katko (`\quad \cdot 1.0 · 10^6 m/s`) on toimiva mutta hieman epäsiisti: ensin tulee jakolasku, sitten kerroin omalla rivillään.

## Scores
illustrations 3 · typography 4 · language (English) 4 · accessibility 4
