VERDICT: PASS (audit, not a gate report)
CONTENT-HASH: 97024b7e8bc1482a

Unit hash from `scripts/units.py hash fy9-tasavirta --lang fi-easy`. `practice.py hash` printed an empty-input hash, so I did not use it. Read: the whole packet, the exit ticket, and the s4-s8 texts in tasks.json. I opened no captures or simulation, so figures and the 360/1280 px layout are not judged.

## Critical
None.

## Major
1. `unit.md` lines 133 and 142 (Kytkennät ja Teho-kappaleet). Each is a block of 8-11 sentences carrying rules, a law and a unit conversion. Several sentences hold two or three ideas, e.g. "Potentiaali $V$ nousee lähteessä miinusnavalta plusnavalle. Vastuksessa potentiaali laskee ... Siksi rinnakkaisten haarojen yli on sama jännite." The "Siksi" does not follow from the sentences before it. Split into short steps with an example, or give each rule its own line.
2. Terms are used without explanation at first use (NOTES.md §12):
   - `unit.md` line 133: "potentiaali", "jännitehäviö" (also in the formula label), "oikosulkuvirta" (line 198, also tasks.json:450).
   - tasks.json s1 text: "pihtivirtamittari".
   - tasks.json s5 text and hints: "virheraja" (only "resoluutio" is explained).
   - tasks.json s6 text: "ominaislämpökapasiteetti". s4: "sulake", "maadoitettu", "suurjännitejohto", "pistorasiaryhmä".
   - `inquiry.json` line 3 and `unit.json`: "Joulen laki" and "resistiivisyys". Resistiivisyys is explained only inside the "aineisto" task, after the unit text has used it.
3. Workload for a "fi-easy" 75 min lesson. The unit has a hook, six lähtötaso questions, one interpret task, seven Sovella items, three Tarkista items, an exit ticket and eight Sovella tasks (125 points, 30 sub-parts). `teacher.md` triages with "Nopeat ja hitaat", but the student page offers no such route. Hard demands remain: s5 (uncertainty of meters), s3 (graph fit), s6 (four-part energy). Mark a core set of tasks (e.g. s1 a-b, s8, s7) and make the rest optional on the page.

## Minor
1. `unit.json` line 25, key_concept "teho": "Kertoo, kuinka nopeasti ..." is a fragment lead-in with no subject. Use "Teho kertoo, ...". The other four concepts are clear and short.
2. `unit.md` line 96: the sentence "Komponentti muuttaa sähköenergiaa, jota varaukset kuljettavat, valoksi, liikkeeksi tai sisäenergiaksi" nests a clause inside a list. Split it. The same density appears in several "Periaate" lines in the s5/s6 solutions (over 25 words).
3. Some hints and criteria in tasks.json mix 3-4 instructions in one sentence, e.g. s2 c hint 2 and s3 b hint 3. Use one step per sentence.
4. s5 title "Noudattaako vastus Ohmin lakia?" names the model the student should choose (NOTES.md §9). Use "Hiilikalvovastuksen mittaus".
5. `inquiry.json` lt-6 distractor 2: "Akussa ei ole varastossa tiettyä määrää virtaa" is hard to parse. Say "Akku ei jaa virtaa osiin laitteiden kesken."
6. The key concepts do not include "jännitehäviö" or "potentiaali", which carry the Kirchhoff and battery tasks.

## What works
- Concrete, authentic contexts: cabin battery, car heater, kick-scooter, toaster, water kettle bill, water heater.
- Distractor feedback in the lähtötaso, Sovella and Tarkista questions names the misconception ("virta kuluu", "tasajako", "Ohmin laki lampulle") and repairs it.
- Staged worked solutions (Annettu, Kysytty, Periaate, Kaava, Muunnokset, Sijoitus, Vastaus, Järkevyys). Distinct tasks with rising difficulty. The rubric is specific and each point has its own criterion.
- Prediction before evidence: pysähdy blocks and the hook answer is withheld until the end of Ydinajatus.
- The explain task has observable criteria. The exit ticket is short and fits the lesson.

## Scores (1-5)
- Learning path and goals: 4
- Activity fit (prediction, data, application): 4
- Lesson form and staged example: 4
- Exercise levels, rubric and solutions: 4
- Task variety and independence of application: 4
- Workload for the level: 3
- Selkeä suomi (§12): 3 (terms, long dense paragraphs, a fragment lead-in)
- Phone usability: not checked (no captures opened)
