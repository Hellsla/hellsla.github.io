VERDICT: PASS
CONTENT-HASH: 26f1402948dd94df

## Blocking

## Polish
- inquiry.json check-c2 (option "siirtyy lämpötilaa") — the feedback says temperature "mittaa keskimääräistä liike-energiaa" for a stone and water; the lesson says this only for a gas — fix: "kuvaa hiukkasten lämpöliikkeen voimakkuutta", as in Ydinajatus.
- lesson.md Kaava ("voima kertaa matka") — the gas's force grows during a compression — fix: "(keskimääräinen) voima kertaa matka", as in siirto.
- inquiry.json kokeile `model` ("työ vaihtelisi noin 11–15 J") — not shown; for an almost quasi-static push the spread should be smaller — fix: check it with other seeds or drop the range.
- inquiry.json check-2 solution ("kaksi merkitsevää numeroa") — the data are whole joules — fix: "kokonaisina jouleina".

## Checked
- One script recomputed: kertaus 9,0 J; siirto 5,4 J (mistakes 6,6 and 599,4); check-2 30 J (230, 10); virhe 160 J; exit 180 J; example 110 J; adiabatic 329 K; C = 0,359 J/K.
- Playwright run of the sim. Slow, insulated: W = ΔU = 13,14 J, T = 329,7 K. Fast: 19,06 J, 346,2 K. ΔT/W = 1/C. Conducting: W = 12,37 J, Q → −12,37 J, then 293,15 K and p = 1,333 p₀. All of these match the inquiry and sim-spec.
- The sim.js diff since 014a595 only draws and switches the decimal sign; step(), the laws and simState are unchanged.
- Wall re-emission (cosine law, translational share drawn from Beta(3/2, 3/2)) and the seeding keep a gas with 5 degrees of freedom in equilibrium.
- Each experiment isolates its parameter: koe-1 locks the walls, koe-2 locks push. Every measured key is in get().
- ΔU = Q + W is stated with its condition (kinetic and potential energy unchanged), and the sign convention is the same everywhere, sim bars included.
- Exactly one correct option in each choice task, and every distractor's feedback is right.
- The isothermal limit in the example (ΔU = 0, T unchanged) holds for air as an ideal gas.
- The model box limits the effect of piston speed to the model; check-3 agrees.
- No "lämmöksi" phrasing, terms as in the glossary, everything inside FY3 scope.
