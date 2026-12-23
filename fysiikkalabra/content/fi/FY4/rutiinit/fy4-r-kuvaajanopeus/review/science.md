VERDICT: PASS
CONTENT-HASH: b5b43e2291d5ebc4

## Blocking

None.

## Polish

None.

## Checked

- Delta: new variants `paikka2`, `hetki2`, `paikka3`, `hetki3` with two new pictures.
- Pictures read independently at 0 s and 10 s. Picture 1: A 0 → 60 m, B 40 → 20 m. Picture 2: A 10 → 50 m, B 70 → 40 m. Picture 3: A 20 → 100 m, B 100 → 30 m. Slopes 6, −2, 4, −3, 8 and −7 m/s, as in the solutions; alt texts agree in fi, en and fi-easy.
- Every hand-computed test (24) recomputed from the graph points: all match.
- All 1413 rows recomputed the same way: answer, sn and every error value agree. No error value lies within the 2 % answer tolerance (closest 5.1 %), and with the page's 2 % rule each error value gets its own feedback in every row.
- Row counts are right: `paikka` has only 191 possible times, `paikka2` and `paikka3` 161.
- Extrapolation is allowed by the text (the cart keeps its velocity). Every asked position of B lies between the origin and its position at 10 s, so "later than 10 s" is true; every asked time of A is after 10 s.
- `kv-suhde` (x/t = 5 and 10 m/s) and `kv-ei-alkupaikkaa` describe the errors that give their values, and "only if the body starts at the origin" is right. One square is 10 m high in every picture, as `kv-ruutunopeus` needs.
- Graph readings are said to be exact, so the given value decides the significant figures. The speed of B is an absolute value, and the sign is in x = x₀ − vt.
