VERDICT: PASS
CONTENT-HASH: 5a0f270420a82475

## Blocking
None.

## Polish
- jakso10/jakso20, kysymys: jousen ja viivaimen konteksteissa kysytään "yhden heilahduksen jaksonaika", vaikka tilanne puhuu värähdyksistä. Fysiikka on oikein, mutta "yhden värähdyksen" sopisi näihin paremmin. Ei estä hyväksymistä.
- jakso20/heiluri: "pitkän heilurin" jaksonaika on 1,40–2,50 s, joten heilurin pituus on noin 0,49–1,55 m. Se on tavallinen koulun heiluri eikä erityisen pitkä. Sana voi jäädä pois.

## Checked
- `rutiini-hash` alussa ja lopussa sama: 5a0f270420a82475.
- Laskin itse kaikki 16 käsin laskettua testiä (Decimal, ROUND_HALF_UP). Esimerkiksi 9,98/20 = 0,499; 17,7/20 = 0,885; 28,4/20 = 1,42; 0,37/10 = 0,037; 5,00/10 = 0,500. Kaikki täsmäävät, ja syötteet ovat kontekstien arvoalueilla.
- Laskin kaikki 691 riviä ja jokaisen virhearvon omilla kaavoillani. Vastaukset: t/10, t/20 ja u/10. Virheet: t, t/9, 10t, t/10, u ja 10u. Poikkeamia 0. Myös rivien sn-sarake (3, 3, 2) on oikein.
- Vastausten vaihteluväli kontekstin mukaan:
  - heiluri 1,40–2,50 s (L ≈ 0,5–1,6 m)
  - jousi 0,500–1,30 s
  - keinu 3,00–4,50 s (L ≈ 2,2–5 m, pihakeinu)
  - viivain 0,200–0,499 s (2–5 Hz, pöydän reunaan kiinnitetty viivain)
  - käsiajanoton epävarmuus 0,10–0,49 s on realistinen (guardrails: noin 0,2 s).
  
  Ei mahdottomia arvoja.
- Pyöristys: N = 10 ja N = 20 ovat tarkkoja lukuja, mikä sanotaan ratkaisussa. Tasapelit (430 riviä jakso20:ssä) on pudotettu.
- Virhepalautteet vastaavat arvoja: jaettu luvulla N − 1 (aitatolppavirhe), jaettu 10:llä 20:n sijaan, ei jaettu, kerrottu. u(T) = u(t)/N pätee, kun epävarmuus tulee ajanoton alusta ja lopusta, ja tämä on tilanne kaikissa konteksteissa (B-ehtoa ei puutu).
- Seitsemän ratkaisuvaihetta, symbolit ensin, sijoitus yksiköineen ja järkevyystarkistus 10T ≈ t (fi, en, fi-easy). Kielten fysiikka on sama.
- `physics_phrases.py` kaikille kolmelle kielitiedostolle: 0 osumaa. Yksikkötaulukkoa ei käytetä, koska kaikki suureet ovat sekunteina.
