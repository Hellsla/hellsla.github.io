VERDICT: PASS
CONTENT-HASH: b58d852a2eedc3a6
(Audit, not a gate report. Hash is the unit hash from `units.py hash fy9-energia --lang fi-easy`; `practice.py hash` returned the empty-input hash e3b0c44298fc1c14. Line numbers refer to review/packet-pedagogy.md.)

## Findings

### Critical
none

### Major
- M1 unit.md l.108 "Tunnista ensin, minkä tunnusmerkin tehtävä antaa." "Tunnusmerkki" is undefined and the sentence refers to a recognition table (teacher.md l.719 "tunnistuskaavio") that the student text never introduces. A second-language reader cannot follow the procedure. Write: "Katso ensin, mitä tehtävässä on annettu: aika, teho, massa vai hyötysuhde."
- M2 unit.md l.133-135 and l.189-197 (Yleisiä virheitä): "keskiteho", "hukkalämpö", "yhteistuotanto", "kaukolämpö" are used before any explanation in the unit text. They are explained only later, inside tasks (tarkistus-3 l.691, s1 l.756). Selkeä suomi requires an explanation at first use. Add one-clause explanations, e.g. "yhteistuotanto eli sähkön ja lämmön tuotanto yhdessä".
- M3 Task statements with tables and lists (s1 l.756, s2 l.874, s4 l.1172, s7 l.1563) have a long lead-in and the context packed into one paragraph (s3 text about 90 words before the table). Split into a short setting plus "Tiedot:" list. The sentences themselves are short; the issue is paragraph load for a weaker reader.

### Minor
- m1 unit.md l.98 "Säilymislaista lähtee kolme kysymystä." is a figurative lead-in. Write "Säilymislaista seuraa kolme kysymystä."
- m2 unit.md l.99-100 "Kokeen energiatehtävät perustuvat niihin." is a fragment-like follow-up. Merge with the previous sentence.
- m3 unit.md l.130 "aikayksikössä" is a compound. Use "yhden sekunnin aikana" or "tietyssä ajassa".
- m4 unit.md l.108 "Kirjoita sitten sen laki" – "sen" is unclear (the sign's law?). It will clear up once M1 is fixed.
- m5 l.1574 (s7): "WLTP" is explained ("valmistajan arvo, mitataan laboratoriossa"), but "avvik" and "ominaiskulutus" are only glossed in a list. This is acceptable; consider a one-line glossary box.
- m6 key_concepts (l.58-79): clear and short. "kilowattitunti" starts with "Energian yksikkö, ei tehon yksikkö", a fragment. "hyötysuhde" uses subscripts W_a/W_o without saying what they stand for. Add "(annettu / otettu)".
- m7 l.236-330 (lt-1..lt-4): the feedback strings often end with "Kertaa tarvittaessa luvussa ..." repeated six times. This is fine, but it adds noise for a slow reader.

## Strengths
- Lähtötaso (6 choices): each wrong option is a real misconception (power versus energy, 3,6·10^3, additive losses) and the feedback repairs it with a calculation.
- Hook/Miksi (EV versus petrol) is concrete and answered at the end of Ydinajatus; the student can predict first.
- Tutki: reading the chain chart and computing step efficiencies. The model solution checks that the product equals the whole plant, so the task has a clear purpose.
- Sovella s1-s9 vary: graph, word argument, authentic NAF data (s7), figure reading. Rubrics are specific. Solutions follow Annettu / Kysytty / Periaate / Kaava / Muunnokset, with a reasonableness check. The mistake lists are real (0,15 h, adding efficiencies).
- Workload: the plan is 75 min and teacher.md allocates it; the nine long tasks are homework.

## Scores (1-5)
- Learning path and goals: 5
- Activity fit (predict, investigate, data): 5
- Exercise levels and rubrics: 4
- Solutions and mistakes: 5
- Selkeä suomi (terms at first use): 3
- Selkeä suomi (sentence length, fragments): 4
- Concrete examples: 5
- key_concepts: 4
- Phone/layout (not captured here): not judged
- Overall: 4.3
