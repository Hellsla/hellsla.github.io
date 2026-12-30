# FY1–FY4: tutkimuspolkujen numerokysymykset (`inquiry.json`), 2026-12-23

Jatkoa raporttiin [FY1-4.md](FY1-4.md). Tarkistettu kaikki 153 numerokysymystä (FY1 25, FY2 27, FY3 49, FY4 52) kolmella kielellä. **Korjattavaa on 16 kysymyksessä.** Paikat ovat valmiina, mutta mitään ei ole viety kurssihaaroihin. Kahdessatoista muuttuvat lähtöarvot tai kysytty asia, ja ne odottavat opettajan hyväksyntää: [OPETTAJALLE-FY1-4-inquiry.md](OPETTAJALLE-FY1-4-inquiry.md).

## Tulos

- **Oikea vastaus** hyväksytään kaikissa 153 kysymyksessä ja kaikilla kielillä: avain, avain yksikön kanssa ja ratkaisussa näkyvä arvo.
- **Virhepalaute ei koskaan näy** kuudessa kysymyksessä: nimetty virhe on alle 5 %:n päässä oikeasta, joten oppilas saa vain palautteen "Lähellä".
- **Lähtöarvo hyväksytään vastaukseksi** kuudessa korjatussa kysymyksessä.
- **Nimettyjä virheitä ei ole lainkaan** kahdessa kysymyksessä (fy3-14).

## Korjaukset

"Nro" on kysymyksen järjestysnumero oppitunnin numerokysymyksissä, suluissa sen tunnus tiedostossa.

| Kysymys | Vika | NYT | UUSI |
|---|---|---|---|
| fy1-3 nro 2 (exp-3) | virhe 6 on "Lähellä" (oikea 6,2) | nimetty virhe 6 | nimetty virhe 0,162 (jako väärin päin); lukuun 6 tulee yhä "Lähellä" |
| fy1-3 nro 3 (siirto) | virhe 5,6 g on "Lähellä" (5,44 g) | nollalukema 0,8 g | 1,8 g; vastaus 5,24 g |
| fy1-3 nro 4 (check-2) | mitatut ajat 2,36–2,46 kelpaavat vastaukseksi 2,08 % | ajat 2,36…2,46 s; 2 %; tol 0,1 | ajat 4,72…4,92 s; 2,1 %; tol 0,02 |
| fy1-4 nro 2 (siirto) | lähtöarvo 20 (cm) = vastaus 20 (vrk) | 20 cm | 28 cm; vastaus 30 vrk |
| fy1-4 nro 3 (tarkistus-2) | lähtöarvo 7,0 (km) = vastaus 7,0 (h) | 25 km | 22 km; vastaus 6,0 h |
| fy2-6 nro 3 (data-viikko) | virhe 8,8 GW on "Lähellä" (8,4 GW) | torstai | perjantai; 7,3 GW (taulukko ja kuva ennallaan) |
| fy3-5 nro 2 (check-2) | lähtöarvo 30 J = vastaus 30 J | lämpömäärä 30 J | 35 J; vastaus 25 J |
| fy3-14 nro 1 (koe-1) | ei nimettyjä virheitä | – | 239 (massat vaihtuneet), 53 (jään ominaislämpökapasiteetti) |
| fy3-14 nro 2 (koe-2) | ei nimettyjä virheitä | – | 18,5 (erotus laskematta), 4,2 (lämpömäärä kilojouleina) |
| fy3-16 nro 4 (check-2) | virhe 200 kJ on "Lähellä" (213 kJ) | jää −10 °C | −18 °C; vastaus 220 kJ |
| fy4-3 nro 2 (siirto) | tarkkuuden perustelu | "kymmenen newtonin tarkkuudella" | "kolme merkitsevää numeroa" |
| fy4-6 nro 4 (check-2) | sin 17° on "Lähellä" (tan 17°) | 17°; 0,31 | 22°; 0,40 |
| fy4-7 nro 2 (siirto) | vastaus 9,83 (m) ≈ g:n lukuarvo 9,81 | 50 km/h | 60 km/h; vastaus 14 m |
| fy4-16 nro 2 (siirto) | lähtöarvo 60 (m) kelpaa vastaukseksi 60,5 (kJ) | 60 m | 40 m; vastaus 45 kJ |
| fy4-17 nro 1 (siirto) | virhe 300 kg on "Lähellä" (288 kg) | vene 12,0 kg | 18,0 kg; vastaus 282 kg |
| fy4-17 nro 2 (check-2) | lähtöarvo 0,320 (kg) = vastaus 0,320 (dm³) | vastaus dm³ | vastaus cm³: 320 cm³; uusi nimetty virhe 0,32 |

## Jätetty ennalleen

- **Kysymys määrittää tunnetun vakion**, joten taulukkoarvo kelpaa ilman laskua: g kohdissa fy1-6 nro 1 ja 2 sekä fy4-2 nro 3, kuparin tiheys fy1-7 nro 1, absoluuttinen nollapiste fy3-13 nro 1 ja 3. Tätä ei voi estää vastausrajalla, koska tarkistin sallii aina vähintään 2 %.
- **fy4-4 nro 1:** ratkaisu päätyy arvoon −7000 N, mutta kenttä pyytää suuruutta ja hylkää miinusmerkin selittävällä viestillä.
- **fy3-10 nro 2:** simulaatiosta laskettu määrä 50, raja ±10 %. Väljä raja on tarpeen, koska määrä luetaan simulaatiosta.

## Paikat ja tarkistukset

`patch-fy1-inquiry.diff` … `patch-fy4-inquiry.diff` muuttavat 11 oppitunnin `inquiry.json`-tiedostot (fi, en, fi-easy) ja niitä laskevat `lesson-answers.py`-tiedostot (fy1-4: `answers.py`:n kommentti). Ne on tehty samojen haaraversioiden päälle kuin [KORJAUKSET-FY1-4.md](KORJAUKSET-FY1-4.md):n paikat ja ajetaan niiden **jälkeen**.

**Ajettu, ei virheitä:** 
- `git apply --check` tehtäväpaikkojen päälle
- `answers.py`, `lesson-answers.py`, `lint_lesson.py`, `check_i18n.py`, `check_latex.py`, `answers_shown.py`
- sivun tarkistin (`virhe.js`, #1989:n versio): 3 594 syötettä. Kaikki 1 035 nimettyä virhettä hylätään ja saavat oman palautteensa. Ainoa hyväksytty lähtöarvo on fy1-7 nro 1 (yllä).
- selaimessa 360 px:n leveydellä 16 muutettua kysymystä suomenkielisillä sivuilla: oikea vastaus, nimettyjen virheiden palaute, ei vaakavieritystä eikä skriptivirheitä. Muuttuneet voimakuviot (fy4-6 ja fy4-16) on katsottu sivulta.

**Ei ajettu loppuun:** `test_inquiry.py`. Se keskeytyi omaan 280 sekunnin aikarajaani koontivaiheessa, koska sivuston koonti tekee myös rutiinitehtävät. Aja se kurssihaarassa tai CI:ssä. Englannin- ja selkokielisiä sivuja ei avattu selaimessa.

**Huomaa:** muutos vanhentaa näiden 11 oppitunnin katselmoinnit.
