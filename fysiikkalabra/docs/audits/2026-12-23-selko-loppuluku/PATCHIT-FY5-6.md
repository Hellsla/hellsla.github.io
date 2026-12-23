# Patch-tiedostot, FY5 ja FY6

Kaikki komennot ajetaan repositorion juuressa.

| Tiedosto | Kanta | Löydöksiä | Hyväksyntä |
|---|---|---|---|
| `patch-fy5.diff` | haara #1892, `44ca4bda` | 70 | A1 |
| `patch-fy6.diff` | haara #1894, `474fe78a` | 78 | A1 |
| `patch-turvallisuus.diff` | FY5-osa haaraan #1892, FY6-osa haaraan #1894 | 18 | tarvitsee opettajan B-rivin |

Turvallisuuspatch otetaan haaraan osissa:

- FY5: `git apply --include='*/FY5/*' patch-turvallisuus.diff`
- FY6: `git apply --include='*/FY6/*' patch-turvallisuus.diff`

Se käy ennen kurssin omaa patchia tai sen jälkeen.

## Tarkistukset

Ajettu kummassakin haarassa patchin ottamisen jälkeen, turvallisuuspatch erikseen haarojen kärkien päällä:

- `check_i18n.py fi-easy`: 0 virhettä kaikissa neljässä tapauksessa.
- `practice.py check`: läpi kaikissa neljässä.
- `units.py check`, `answers_shown.py` ja `check_solutions.py --all`: läpi patchien FY5 ja FY6 jälkeen.
- `lint_lesson.py`, FY5:n ja FY6:n selkoluvut: **ei täysin läpi**. Se antaa kolme virhettä, jotka ovat haaroissa jo ennen
  patcheja: vaihe "Kuvaajan lukeminen" puuttuu ratkaisuista fy5-7-L2-05, fy5-7-L2-07 ja fy6-3-L1-06. Patchit eivät koske
  näihin ratkaisutiedostoihin.
- Neljä erillistä aliagenttia vertasi A1-patchien tekstit suomeen. Yhdeksän kohtaa korjattiin niiden huomioiden perusteella.
- Sivuja ei ole rakennettu eikä selaintestejä tai CI:tä ajettu.

## Turvallisuuspatchin sisältö

Mukana ovat raportin kaikki 12 turvallisuuslöydöstä, myös kaksi vakavuudeltaan pientä. Lisäksi siihen on siirretty kuusi
muuta löydöstä, koska ne muuttavat turvallisuustekstin sanamuotoa:

- fy6-5/lesson.md:73: ihmisen tilannetta ei voi verrata lintuun
- fy6-6/exercises/solutions.md:201: johto kelataan pois rullalta
- fy6-15/exercises/exercises.json:291: pistorasian kautta syötetyn sähkön vaarat
- FY6/sovella/tasks.json:554 (kaksi kohtaa) ja 567: laitteen huolto ja kondensaattorin jännitteettömyys

## Mitä patcheissa ei ole

- **Pienet löydökset** ovat vain raportissa.
- **Suomen omat viat** ovat tiedostossa `OPETTAJALLE-FY5-6.md`. Niitä ei ole korjattu selkoonkaan.
- **FY5/sovella/solutions.md:373** (pisteiden ehto, virhe) on jo korjattu haarassa #1876.
- **15 löydöstä, joiden korjaus lisäisi selityksen, esimerkin tai laskuohjeen, jota suomessa ei ole.** A1 ei kata niitä.
  NOTES §12 pyytää selittämään vaikeat sanat, joten opettaja voi hyväksyä ne erikseen. Tekstit ovat raportissa:
  - FY5/fy5-1/lesson.md:101
  - FY5/fy5-1/exercises/exercises.json:309
  - FY5/fy5-5/lesson.md:174
  - FY5/fy5-9/exercises/exercises.json:445
  - FY5/fy5-12/exercises/exercises.json:399
  - FY5/fy5-14/lesson.md:427
  - FY5/fy5-14/exercises/exercises.json:381
  - FY5/fy5-14/exercises/exercises.json:467
  - FY5/fy5-16/lesson.md:15
  - FY5/fy5-16/lesson.md:144
  - FY6/fy6-2/exercises/exercises.json:249
  - FY6/fy6-2/exercises/exercises.json:341
  - FY6/fy6-10/lesson.md:88
  - FY6/fy6-13/exercises/exercises.json:182
  - FY6/fy6-16/lesson.md:54

20 kohdassa patchin teksti poikkeaa raportin UUSI-tekstistä. Raportin teksti lisäsi niissä jotain, mitä
suomessa ei ole, tai tarkastus löysi siitä virheen. Patchin teksti on voimassa:
- FY5/fy5-1/inquiry.json:325
- FY5/fy5-2/lesson.md:12
- FY5/fy5-3/exercises/solutions.md:280
- FY5/fy5-5/exercises/exercises.json:397
- FY5/fy5-6/lesson.md:35
- FY5/fy5-14/lesson.md:389
- FY5/fy5-14/exercises/exercises.json:198
- FY5/koe/solutions.md:370
- FY6/fy6-3/exercises/exercises.json:314
- FY6/fy6-4/exercises/exercises.json:137, 138, 332, 333
- FY6/fy6-4/exercises/exercises.json:325
- FY6/fy6-6/exercises/solutions.md:201
- FY6/fy6-7/exercises/exercises.json:391
- FY6/fy6-9/exercises/exercises.json:19, 20
- FY6/fy6-10/exercises/exercises.json:82
- FY6/fy6-10/exercises/solutions.md:149
- FY6/fy6-14/exercises/exercises.json:277
- FY6/fy6-14/exercises/exercises.json:277
- FY6/fy6-14/exercises/exercises.json:277
- FY6/fy6-16/exercises/exercises.json:323
