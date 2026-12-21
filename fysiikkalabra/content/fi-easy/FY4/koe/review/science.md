VERDICT: PASS
CONTENT-HASH: 79d5ec3f18be64e4

## Blocking
None. Both earlier blocking items are corrected:
- fy4-k1 j: "Impulssi on keskimääräisen voiman ja vaikutusajan tulo" is true for a varying force, and no longer supports the distractor 28 m/s in item h.
- fy4-k1 f: "Lepokitka on kitka, joka vaikuttaa, kun kappale ei liu'u pintaa pitkin" also fits the crate of fy4-k3 that moves with the truck. It does not give the answer away.

## Polish
- fy4-k3 c and d solutions: the original's "lähtökitka" is written as "jonka lepokitka voi enintään antaa" and "lepokitkan suurin arvo". The physics is right, but the term named in fy4-k1 f is not used again. Prefer "lähtökitka".
- fy4-k3 a solution: "Kitka vastustaa tätä liukumista" (original: liukumistaipumusta). The crate does not slide; "Kitka estää tämän liukumisen" is exact.
- fy4-k1 j: "keskimääräisen voiman" now shares its wording with the correct option, a small cue. Acceptable.
- fy4-k7 text: "pään muotoiseen painoon" uses "paino" for an object, although paino is a force in this exam. Use "kappaleeseen".
- fy4-k4 text and c rubric: a body passes through a light gate ("läpi"), not past it ("ohi").
- fy4-k7 c: "vaikuttaa päämalliin kypärästä" is unclear; "Kuinka suurella keskimääräisellä voimalla kypärä vaikuttaa päämalliin" keeps the meaning.

## Checked
- The packet holds the previous version, so I compared its text with the current files: only the three announced sentences changed in tasks.json and solutions.md.
- fy4-k1 f solution: "täysin kehittynyt lepokitka eli lähtökitka" is restored and agrees with the approved Finnish text; 196 N is still said not to be the friction in this situation.
- Compared every field of tasks.json with the Finnish exam: structure, points, answers, tolerances, correct options and criteria keys are identical.
- Every LaTeX span is identical in tasks.json and in each section of solutions.md. The `\text{}` subscripts are consistent between the two files.
- Recomputed the main numbers of all seven tasks with my own formulas; they agree with the solutions and answers.py.
- Exactly one option is right in each item of fy4-k1. No "liikekitka" or "lämmöksi".
- Force diagrams: the descriptions keep the forces, directions and starting points. The three solution SVGs differ from the Finnish ones only in aria-label. I did not render the figures.
- practice.py check: OK. Hash the same at the start and the end.
