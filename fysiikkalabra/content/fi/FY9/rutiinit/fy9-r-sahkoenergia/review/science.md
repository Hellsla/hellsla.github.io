VERDICT: PASS
CONTENT-HASH: a44eda88cd84859c

## Blocking
None.

## Polish
- Pt-J/moottori ("Sen teho on ...") on epätarkka. Moottorin teho voi tarkoittaa myös mekaanista antotehoa, ja kysymyksen "laitteeseen siirtynyt energia" kanssa täsmää vain otettu sähköteho. Muoto "Sen sähköteho on" poistaisi tulkinnan.
- Pt-min-ei-kumpaakaan: sana "tulos jouleina" on epätarkka, koska tulo P·t, jossa t on minuutteina, ei ole jouleja vaan W·min. Korjausohje on silti oikea. Parempi muoto: "Aika on minuutteina, eikä tulosta ole muunnettu kilojouleiksi."
- UIt-testi U = 5,5 V, I = 1,5 A, t = 270 s on kaikkien kontekstien arvoalueiden ulkopuolella (t on 100–199 s tai 400–449 s). Se on oikein laskettu (2,2 kJ), mutta ei edusta mitään kontekstia.
- Keitin 800–899 W on tavalliseen vedenkeittimeen (noin 2 kW) nähden pieni, mutta matkakeittimelle mahdollinen.

## Checked
- `rutiini-hash` alussa ja lopussa sama: a44eda88cd84859c.
- Laskin itse kaikki 36 käsin laskettua testiä. Esimerkiksi:
  - 4,50 · 35,5 = 159,75 → 160 (kolme merkitsevää)
  - 8,99 · 59,9 = 538,5 → 539
  - 850 · 75,5 = 64 175 J → 64,2 kJ
  - 39,9 · 2,99 · 60 = 7158 J → 7,16 kJ
  - 31,5 · 2,20 · 60 = 4158 J → 4,16 kJ
  - 9,0 · 0,50 · 449 = 2020,5 J → 2,0 kJ
  - 6,0 · 1,2 · 130 = 936 J → 0,94 kJ
  
  Kaikki täsmäävät.
- Laskin kaikki 1200 riviä ja jokaisen virhearvon omilla kaavoillani. Vastaukset: Pt, Pt/1000, 60Pt/1000 ja UIt/1000. Virheet: P, P + t, Pt, P/t, Pt/1000, 60Pt, UI ja Ut/1000. Poikkeamia 0. Yksikkötaulukon kertoimet min = 60 s ja kJ = 10³ J ovat oikeat.
- Vaihteluvälit:
  - Pt-J 120–539 J
  - Pt-kJ ja Pt-min: vastus 3,60–9,54 kJ, uppokuumennin 27,0–74,6 kJ, keitin 48,0–107 kJ (esim. 107 kJ lämmittää noin 0,3 kg vettä noin 80 K)
  - UIt 0,50–3,6 kJ
  
  Ei järjettömiä arvoja. Minuuttimuotoinen aika (2,00 min, 3 merkitsevää) on mitattu arvo, joten se rajoittaa merkitseviä numeroita oikein.
- Ratkaisu: E = Pt ja P = UI johdettuna muotoon E = UIt, yksikkötarkistus V·A·s = J ja muunnokset näkyvissä. Sanasto on oikea ("siirtynyt energia", ei "muuttuu lämmöksi"). Virhepalautteet vastaavat arvojaan.
- `physics_phrases.py`: 0 osumaa kolmella kielellä.
