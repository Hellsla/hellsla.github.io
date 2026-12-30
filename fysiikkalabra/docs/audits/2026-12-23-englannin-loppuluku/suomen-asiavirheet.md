# Suomen asiavirheet: NYT ja UUSI kaikilla kielillä (2026-12-23)

Löytyivät englannin loppuluvussa. Virhe on kaikissa kolmessa kielessä, joten korjaus tehdään kaikkiin samalla kertaa. **Odottaa opettajan hyväksyntää.** Nämä eivät ole mukana tiedostoissa `patch-fy5.diff` ja `patch-fy8.diff`. Rivit ovat haarojen #1889 (FY8) ja #1892 (FY5) rivejä, polut hakemistosta `fysiikkalabra/content/`.

## fy8-8: Rekyylienergia

Teksti antaa arvon 0,03 keV yhdelle fotonille. Rekyyli on $E_\gamma^2/(2Mc^2)$: 1173 keV:n fotonille noin 0,012 keV ja 1332 keV:n fotonille noin 0,016 keV, yhteensä noin 0,028 keV. Saman luvun ratkaisu (en solutions.md:112) antaa yhdelle fotonille oikein noin 0,01 keV. Luku 0,03 keV pysyy, vain fotonien määrä korjataan.

- **fi/FY8/fy8-8/lesson.md:132**
  - NYT: `ytimen saama pieni liike-energia fotonin lähtiessä`
  - UUSI: `ytimen saama pieni liike-energia kahden fotonin lähtiessä`
- **en/FY8/fy8-8/lesson.md:132**
  - NYT: `the nucleus gains when a photon leaves`
  - UUSI: `the nucleus gains when the two photons leave`
- **fi-easy/FY8/fy8-8/lesson.md:134**
  - NYT: `ytimen saama pieni liike-energia fotonin lähtiessä`
  - UUSI: `ytimen saama pieni liike-energia kahden fotonin lähtiessä`
- **fi/FY8/fy8-8/inquiry.json:207**
  - NYT: `ytimen saama pieni liike-energia fotonin lähtiessä`
  - UUSI: `ytimen saama pieni liike-energia kahden fotonin lähtiessä`
- **en/FY8/fy8-8/inquiry.json:207**
  - NYT: `nucleus gains when a photon leaves`
  - UUSI: `nucleus gains when the two photons leave`

Tiedostossa `fi-easy/FY8/fy8-8/inquiry.json` tätä lausetta ei ole.

## fy5-17: Matka yhtä sekuntia kohti

100 km jaettuna 11,905 sekunnilla on 8,4 km/s, ei 8,4 km. Kun jakaja on sekuntien lukumäärä, tulos on matka yhtä sekuntia kohti.

- **fi/FY5/fy5-17/exercises/solutions.md:251**
  - NYT: `$100\,\text{km} / 11{,}905\,\text{s} \approx 8{,}4\,\text{km}$`
  - UUSI: `$100\,\text{km} / 11{,}905 \approx 8{,}4\,\text{km}$`
- **en/FY5/fy5-17/exercises/solutions.md:288**
  - NYT: `$100\,\text{km} / 11.905\,\text{s} \approx 8.4\,\text{km}$`
  - UUSI: `$100\,\text{km} / 11.905 \approx 8.4\,\text{km}$`
- **fi-easy/FY5/fy5-17/exercises/solutions.md:250**
  - NYT: `$100\,\text{km} / 11{,}905\,\text{s} \approx 8{,}4\,\text{km}$`
  - UUSI: `$100\,\text{km} / 11{,}905 \approx 8{,}4\,\text{km}$`

## Muutostiedostoista pois jätetyt englannin löydökset

- **F5-43 ja F5-44** (fy5-15, `exercises/solutions.md` 111, 114 ja 116, indeksit $L_K$, $L_H$, $I_K$, $I_H$): `check_i18n.py` hylkää muutoksen, koska suomen kaavoissa on yksikirjaiminen indeksi ilman `\text`-komentoa. Korjaus vaatii, että suomeen vaihdetaan samalla `L_\text{H}` ja `L_\text{K}`.
- **F7-10** (fy7-5 ja fy7-6, $e_\text{ka}$ → $e_\text{avg}$): `kaavat.py write --check` hylkää muutoksen, kunnes `docs/fy7/kaavanimet.tsv` (rivit 59 ja 66) muutetaan. fy7-7 käyttää korjauksen jälkeen merkintää $e_\text{avg}$.
- **F7-11** (fy7-6, $F_\text{j}$ → $F_\text{b}$): simulaatio `assets/sims/fy7/fy7-6/sim.js` (rivi 154) näyttää merkinnän $F_\text{j}$ myös englanniksi, joten molemmat pitää vaihtaa yhdessä.
- **F5-53 ja F8-14**: yllä olevat suomen asiavirheet.
