VERDICT: FAIL
CONTENT-HASH: 34ef10f8280bc5cf

## Blocking
- lesson.md:62 — **B** — "ferromagneettista ainetta, kuten terästä tai valurautaa", under the heading "Miksi kattilan on oltava terästä tai valurautaa" (line 61), presents steel as ferromagnetic without a condition. Common austenitic stainless steel (18/10 cookware) is practically not ferromagnetic, and a pot made only of it works poorly or not at all on an ordinary hob. The student is left with "any steel pot works". — Add one sentence after the first, e.g. "Kaikki teräs ei ole ferromagneettista: osa ruostumattomista teräksistä ei sovellu induktioliedelle, ellei pohjassa ole ferromagneettista kerrosta. Sopivan pohjan tunnistaa siitä, että magneetti tarttuu siihen." With that said here, the short "teräskattila" elsewhere (inquiry.json goal and `pohdi`, `check-1`, summary) may stay as the lesson's shorthand.

## Polish
- lesson.md:68 — the source gives an upper limit (at most 0,18 dB/km), so after 100 km *at least* about 1,6 % is left; "alle 2 %" does not follow from a limit value (0,17 dB/km gives 2,0 %). — "vaimennuksella 0,18 dB/km … jäljellä noin 1,6 %".
- inquiry.json `ennuste-kuitu`, correct option's feedback — same slip: "enintään 0,18 dB/km, joten … se on 18 dB". — "enintään 18 dB, ja tehosta on jäljellä vähintään noin 1,6 %".
- inquiry.json `mittaus-lataus`, solution — "Lisäys verrataan" → "Lisäystä verrataan" (language).

## Checked
- All lesson and inquiry numbers recomputed; the coil flux with an independent Neumann integral, not elliptic integrals: every value agrees with lesson-answers.py.
- Predictions 1 and 2: 19,7 % left at 20 mm, half at about 9 mm; at 20 mm the maximum is at R1 = 35 mm (1,25 V), at 3 mm at 20 mm. One correct option each.
- Common-mistake values (506,6; 9,30; 4,87; 7,8·10^-5; 32,1; 147,3; 40; 94; 74,9) match their feedback.
- koe-1 and koe-2 isolate z and R1; the simState keys exist and give the quoted values.
- Simulation code: flux function, e0, equal flux steps (6 lines at 3 mm, 1 at 20 mm) and the ×/• directions against the upward field are right; open receiver, constant current and no ferrite are stated.
- Hob figure directions and the attenuation graph (35 %, 16 %, 16,7 km) are right.
- Worked example (50 µW) and transfer task (0,78 mT): symbolic first, rounding justified, real checks.
- Exit ticket, model answers and summary agree with the theory; scope is within FY7.
