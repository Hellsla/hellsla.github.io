VERDICT: PASS
CONTENT-HASH: 281ff5135a1744cf

## Blocking
None.

## Polish
1. `tulo`, Järkevyys (fi, en, fi-easy): "niiden välissä" / "between the two products" pitää paikkansa, kun rajat luetaan mukaan. Neljällä rivillä 300:sta pyöristetty vastaus on sama kuin raja: #0000 ($2{,}00\cdot 2{,}0$: molemmat tulot 4, vastaus 4,0), #0040 (16; rajat 16 ja 20), #0076 (54; 45 ja 54), #0095 (56; 48 ja 56). Lisäys "tai yhtä suuri kuin toinen niistä" poistaisi epäselvyyden. Taso C, ei estä.
2. (Aiemmalta kierrokselta, ennallaan, ei estä.) Arvot kuten $t=50\,\text{s}$: talon säännön mukaan loppunolla on merkitsevä, mutta opiskelija voi lukea arvon yhden numeron tarkkuudeksi.

## Checked
Kierros 1 (B 557), delta. Edellinen hyväksytty versio: hash `9d79209e497bd7e5`.
- Hash alussa ja lopussa `281ff5135a1744cf`.
- Diff edellisen raportin commitista (`6746037c6f`): kussakin kolmessa kielitiedostossa muuttui vain rivi 52. Muu sisältö on ennallaan, eikä sitä arvioitu uudelleen.
- Matematiikka: sivut ovat positiivisia, joten alaspäin pyöristettyjen sivujen tulo $\le xy\le$ ylöspäin pyöristettyjen tulo. Vastaus on enintään $99\,\text{m}^2$, joten kokonaislukurajat (enintään 100) voi esittää tarkasti kahdella merkitsevällä numerolla. Siksi vastauksen pyöristys ei voi viedä sitä rajojen ulkopuolelle.
- Oma skripti (Decimal, ROUND_HALF_UP) laski paketin kaikki 300 `tulo`-riviä: vastaukset ja merkitsevien numeroiden määrät täsmäävät (0 poikkeamaa), 0 vastausta rajojen ulkopuolella, 4 rajalla.
- Lisäksi laskettu 64 000 paria ($x=2{,}00\ldots 9{,}99$, $y=2{,}0\ldots 9{,}9$): 0 rajojen ulkopuolella.
- Uusi lause on parempi kuin vanha "lähellä vastausta": väli on täsmällinen ehto, ja kokonaisluvuiksi pyöristetty arvio voi poiketa vastauksesta selvästi, kun sivut ovat lyhyitä.
- Kielet: fi, en ja fi-easy sanovat saman (ensin alaspäin, sitten ylöspäin, kaksi tuloa, vastaus välissä). Yksiköt ja muut ratkaisuvaiheet ovat ristiriidattomia lauseen kanssa.
