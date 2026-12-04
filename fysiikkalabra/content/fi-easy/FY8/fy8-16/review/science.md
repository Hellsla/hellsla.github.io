VERDICT: PASS
CONTENT-HASH: 078af3bd35e90d33

## Blocking

## Polish
- lesson.md:288 — "Todellisissa mittauksissa pisteet eivät ole täsmälleen samalla suoralla" is still stated as an absolute (guardrail "Fits"). — write "eivät yleensä ole".
- inquiry.json:40 — "Ionisoiva fotoni voi olla minkä energinen tahansa" still leaves out the threshold. — "Ionisoivan fotonin energia voi olla mikä tahansa ionisaatioenergiaa suurempi".
- lessons/FY8/fy8-16/lesson-answers.py:29 — the comment still says 69,7; the code gives 69,83. — correct the comment.
- inquiry.json:103 — "eikä hylkii" (language). — "eikä hylji".

## Checked
- The diff (inquiry.json:88, pending text "Teoriatiivistelmän" → "Teorian kohdan") applies my earlier polish item. It changes no physics, number or symbol. The reveal still waits for `teoria-osa` (inquiry.json:208). The section "Maailmankaikkeus laajenee" exists (lesson.md:65).
- The rest of the lesson is unchanged since my PASS at a18ad43328233c12. The checks in that report still hold.
- Hash with --lang fi-easy at the start and the end: 078af3bd35e90d33, unchanged.
