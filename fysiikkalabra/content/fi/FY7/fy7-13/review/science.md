VERDICT: PASS
CONTENT-HASH: e42fb29a911c4433

## Blocking

## Polish
- `math:trigonometria-suorakulmainen`: The grating equation is derived with the sine (Δs = d sin θ), which is missing; the target's displayed name is "sini ja kosini", yet the line gives only the tangent.
  - old: Suorakulmaisessa kolmiossa $\tan\alpha$ on vastainen kateetti jaettuna viereisellä.
  - new: $\sin\alpha$ on vastainen kateetti per hypotenuusa, $\tan\alpha$ vastainen per viereinen.
- `card:fy7-sahkomagneettinen-aalto`: House rule, not physics: a number with its unit is LaTeX.
  - old: Valo on aaltoliikettä; näkyvät aallonpituudet ovat noin 400–700 nm.
  - new: Valo on aaltoliikettä; näkyvät aallonpituudet ovat noin $400$–$700\,\text{nm}$.

## Checked
- batch delta review: 4 Pohjatiedot rows read against the guardrails, the target cards' definitions and formulas, and this chapter's retrieval task and prediction questions; all rows are physically correct, no target is later than this chapter, and no row gives away a prediction. Hash the same at the start and the end.
