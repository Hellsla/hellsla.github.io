VERDICT: PASS
CONTENT-HASH: a65d8b5ea5958546

## Blocking
None.

## Polish
- `kpa`: virhearvo syntyy, kun paine jää kilopascaleiksi mutta tilavuus muutetaan kuutiometreiksi. Ratkaisu sanoo, ettei muunnosta tarvita (kPa·l = J). Täsmennys: "Muuta se pascaleiksi, kun tilavuus on kuutiometreinä."
- `massa`: Periaate voisi sanoa "ideaalikaasun tilanyhtälöstä", kuten en.
- Järkevyys "huoneen paineessa … kymmenyksiä moolia": kaasu B on 60 kPa:n paineessa ja pienin arvo on 0,036 mol.

## Checked
- `rutiini-hash` alussa ja lopussa sama. Tuore `rutiini.py review` -paketti on sama kuin annettu.
- Oma skripti, omat SI-kaavat ja omat kuvasta luetut arvot: 12/12 testiä ja 900 riviä (1800 virhearvoa) täsmäävät. Kahdella massa-rivillä (#0046, #0270) tarkka R = 8,314462618 osuu pyöristysrajalle; sivun R = 8,314 antaa saman kuin taulukko.
- Kuva: A (200 K; 50 kPa) ja (400 K; 100 kPa), B (200 K; 30 kPa) ja (400 K; 60 kPa); suhteet 0,250 ja 0,150 kPa/K oikein.
- Moolimassat 44,0, 32,0, 28,0 ja 4,00 g/mol oikein; massat 0,164–27,4 g.
- Virheet: 400 + 273,15 K, puuttuva moolimassa ja celsiusasteet vastaavat palautteita.
