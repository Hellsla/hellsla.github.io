VERDICT: PASS
CONTENT-HASH: bf5dec431549456d

## Blocking

## Polish
- inquiry.json prior (new item) — "kaksi vastakkaisiin suuntiin lähtevää 511 keV:n fotonia" drops the condition the lesson states three times (lesson.md:59, 204, 304: "lähes vastakkaisiin", pair "lähes levossa") — write "lähes vastakkaisiin suuntiin" so the recap and the theory say the same.
- Earlier polish items (lesson-answers.py:898 comment, lesson.md:124 chain, lesson.md:335 "150 000-kertainen" only for violet, sim-spec seed 73 "typical") are untouched by this diff and still stand.

## Checked
- New prior item: β⁺ decay emits a positron, the electron's antiparticle; e⁺e⁻ annihilation gives two photons of $m_ec^2 = 8{,}187\cdot10^{-14}\,\text{J} = 511\,\text{keV}$ (recomputed); correct as a level-appropriate recap (C, apart from the "lähes" polish).
- Chapter reference "Atomiydin ja radioaktiivinen hajoaminen" is the real title of the FY8 prerequisite chapter; the item ends "(luku *…*)" as the rule asks.
- johtopäätös criterion 2: "kuva muuttuu tarkemmaksi koinsidenssien määrän kasvaessa" agrees with the model answer's model values (18 → 4,0 → 1,4 → 0 cm at N = 10/20/50/200) and with koe-1's measured `virhe`; it asks nothing the experiment does not give. The model answer still also mentions chance variation at small N, which is right and now optional.
- Criteria 1, 3–5 unchanged and consistent with the model answer and theory.
- Content hash identical at start and end.
