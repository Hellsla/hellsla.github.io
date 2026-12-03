VERDICT: FAIL
CONTENT-HASH: 3636de61f06855aa
(unit hash via units.py; practice.py hash prints the empty-input hash e3b0c44298fc1c14, so it is not usable here.) Audit, not a gate report.

## Findings

### Critical
- content/fi-easy/units/fy9-moderni/sovella/tasks.json (whole set, intro line 2): nine matriculation-style tasks, 136 points, 3-4 parts each, for a fi-easy review lesson of 75 min. Tasks s1 (l.5), s6 (l.747), s7 (l.927) are 3-5 chained computations or article analysis; this is not "easy" level and cannot be done in the lesson. teacher.md itself admits 7 of 9 are homework. Cut to 4-5 tasks or split parts.

### Major
- tasks.json s5 (l.618): the task text holds a table plus a 76-word group conclusion with five claims. The student must audit it while also decoding "isotooppigeneraattori", "GM-putki", "taustasäteily". Terms not explained at first use. Selkeä suomi fails.
- tasks.json s1, s6, s7, s8, s9: bullet data lines over 40 words as one "sentence", and unexplained terms: annoskerroin (explained only as a bullet), efektiivinen annos, painevesireaktori, ominaislämpökapasiteetti, Hubblen vakio, Mpc, vaimennuskerroin, syaani, "virittynyt" (s1 explains it, good). Add a short gloss at first use.
- tasks.json s7 (l.927): task depends on an external Yle article with a correction note, and a date-stamped check. Reading comprehension of long news text is heavy for fi-easy; no excerpt is given in the task.
- unit.md l.11 (Ydinajatus): paragraph of about 12 sentences mixes four ideas (quantisation, photon, levels, mass-energy) and ends on a fragment lead-in, "Ytimessä massa ja energia liittyvät toisiinsa:", followed directly by a pysahdy block that does not continue it. The idea is never stated.
- unit.md l.148 and following kaava paragraphs: each "Kaavoissa ..." paragraph is a wall of 8-12 sentences defining 6-9 symbols; also contains the fragment "Vedyllä $E_n = ...$" with no verb or full stop. Split into lists.
- unit.json l.29 key_concepts: "nukleoneiksi" and "sidosenergia nukleonia kohti" unexplained; the sidosenergia entry is two abstract sentences with no example. "energiatila" entry says "atomilla tai ytimellä", good, but gives no number.

### Minor
- unit.md hook paragraph: ionisaatioenergia is explained, but "ionisoida" is not. The answer to the hook ("yli 30 000-kertainen") is stated as a ratio without showing 60 keV / 1,9 eV.
- teacher.md "Tuntisuunnitelma": plan is realistic only if the 9 long tasks are mostly homework; sentence "Nopeat ... aloittavat kotitehtävät jo tunnilla" fine.
- tasks.json s2d, s4: word tasks have clear criteria; s4 uses authentic claims (good). 
- Inquiry lt-1..lt-6: well built, feedback repairs misconceptions, distractors are real misconceptions. lt-4 feedback has a stray ". " after the aligned block (inquiry.json, lt-4 choice 1).
- Sentence length in prose is mostly under 25 words; the long ones are all bullet lists in tasks.

## Scores (1-5)
- Learning path and goals: 3 (good review structure, hook-predict-investigate-apply, but overloaded)
- Activities fit the topic: 4 (authentic: sienet, radon, fuusiouutinen, Hubble)
- Lesson form / staging: 3 (dense Ydinajatus and kaava paragraphs)
- Exercise levels and workload: 2 (matriculation level and volume for fi-easy)
- Selkeä suomi (NOTES.md §12): 3 (short sentences, concepts explained in text; but unexplained terms in tasks, fragment lead-ins, long symbol paragraphs)
- Key_concepts clarity: 3
- Inquiry quality (prior, feedback, variable control): 4
- Feedback quality: 4
- Phone usability: 3 (wide tables and long bullet blocks in tasks s3, s5)
