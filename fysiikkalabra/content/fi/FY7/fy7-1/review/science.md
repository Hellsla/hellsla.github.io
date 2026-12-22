VERDICT: PASS
CONTENT-HASH: 96b9f10f00d260d9

## Blocking

## Polish
- `math:trigonometria-suorakulmainen`: The Kaava section and the worked example rest on the tangent (B_m = B_h tan θ); only the cosine is named.
  - old: Suorakulmaisessa kolmiossa $\cos\alpha$ on viereinen kateetti jaettuna hypotenuusalla.
  - new: $\cos\alpha$ on viereinen kateetti per hypotenuusa, $\tan\alpha$ vastainen per viereinen.
- `math:vektorit`: Pythagoras, used in the retrieval task and for the total field, was dropped with the old line.
  - old: Vektorit lasketaan yhteen suunta huomioon ottaen: summa on yhteinen vaikutus.
  - new: Vektorit lasketaan yhteen suuntineen, kohtisuorat vektorit Pythagoraan lauseella.

## Checked
- batch delta review: 2 Pohjatiedot rows read against the guardrails, the target cards' definitions and formulas, and this chapter's retrieval task and prediction questions; all rows are physically correct, no target is later than this chapter, and no row gives away a prediction. Hash the same at the start and the end.
