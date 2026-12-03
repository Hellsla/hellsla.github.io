VERDICT: PASS
CONTENT-HASH: 50b70a04e82609c5

Audit, science, fi-easy, fy9-sailymislait (unit hash d15ab4b683dca6af; both hashes unchanged from start to end).

## Blocking
None. No Critical or Major finding.

## Polish (all Minor)
1. **s3 d + unit.md Sovellukset, friction term (guardrail Friction; B).** "Kun renkaat ovat juuri lukkiutumassa, $a = \mu g$" and s3 d "kitka $\mu mg$ … niin lujaa kuin renkaiden pito sallii" use the sliding symbol for what is really the fully developed static friction (lähtökitka). The number is unaffected: a/g = 6,25/9,81 = 0,637. Fix: write $\mu_0$ and "lepokitkakerroin" (or say "renkaiden ja tien välinen kitkakerroin, kun pito on suurimmillaan") in both places.
2. **s8 d solution (A, small).** "$F$ on voiman keskiarvo koko nousun ajalta". But $F = -W/h$ is the average over distance, not over time. Fix: "keskiarvo nousumatkalla".
3. **s6 d answer and rubric `assumptions`.** "Lisäksi osa energiasta muuttuu ääneksi ja järkäleen sisäenergiaksi" is given as a reason for less heating, but the given 40 % share already leaves 60 % for these. Fix: drop the sentence or say that the 40 % estimate may itself be too high.
4. **Aineisto (inquiry) sig-fig reason.** "kahden lähes yhtä suuren energian erotus" is wrong, because the energies are 0,0346 J and 0,0202 J. Fix: give the uncertainty of the measured speeds as the reason.
5. **s2 b rubric (2 p).** Only "lähes kimmoisa" is accepted. "Ei kimmoisa, 15 % muuttui" is equally correct (my recomputation gives E_k'/E_k = 0,852). Fix: add a Hyväksytään myös row.
6. **Wording against conservation.** teacher.md says "liike-energiasta katoaa" and the s5 b model answer says "katosi noin puolet liike-energiasta", while s4 Yleisiä virheitä says energy "ei katoa". Fix: "muuttuu sisäenergiaksi".
7. **teacher.md extra question** (80 km/h, μ = 0,10). No reaction time is given, but the answer uses 19 m (t_r ≈ 0,86 s). Fix: state t_r = 0,86 s.
8. **s1 c "770 N kahdella merkitsevällä".** The trailing zero is ambiguous. Fix: $7{,}7 \cdot 10^2\,\text{N}$.

## Checked
I recomputed every number with my own formulas in one script (scratchpad recompute.py). All of these agree to the stated rounding:
- hook 41 → 20 kJ
- aineisto 41,66 %, the three mistakes 58,34, 1,39 and 65,0, spring 1,7 %, rubber 25 %
- virhe −1,8; märkä tie 53/84 m; pyöräily 13,48 with mistakes 20,99/26,45/181,8
- pienvesivoimala 3,302 MW with all three mistakes; turvavyö 6,481 kN (9,4 G); taklaus 1,182 m/s, 2446 → 119 J; tarkistus-2 53,56 %/7,11
- s1 26,58/−19,73 kJ/48,13 N/768,8 N; s2 0,01015/0,57/0,852/1,632 m
- s3: the s/v table, the two line points (my LS line gives 1,663 and 2,862), fit 0,864 s/6,26 m/s², 0,637, 85,6 m
- s4 3,375, 9,54 and 12,7 MW, 88 kJ
- s5 −11,9/−6,32/−3,7/−2,9 %. Δ(v²) is about 0,0125 m²/s² in all four runs, which confirms the constant-force explanation (0,011 m/s²).
- s6 3,431/2,611/4926 J/915,9 kN/7,14 K; s7 2,039 m, −15 J, 2,5 N, 5,0 and 6,325 m/s, μ 0,14, 3 kg → 5,0 m/s; s8 5,4 N s/12,56/33,91 J/8,04 m/−6,49 J/0,998 N

Also checked:
- **Figures:** fy4-9/pysaytys (80 N/0,039 s and 20 N/0,157 s), fy4-8/palkit-asteikko (40 and 25 J), fy4-9/tarkistus-kolmio (900 N, 12 ms, 0,2 N s per square, 27 squares). The `tormays` figure is to scale (bars 160/160 and 160/80, arrows 160/80).
- **Assessment:** every option has exactly one correct answer and its feedback is right. The rubric parts add up: 15 ×6 + 14 + 20 = 124, matching teacher.md.
- **Conditions and scope:** the conditions for momentum conservation are stated in every task. FY3 heat (s6 d) is within FY9's scope.

## Scores
- 1 Physics and mathematical correctness: **4**. Every number is right. Item 1 is a terminology B with no wrong number, and the rest is minor imprecision.
- 6 Experimental reasoning, physics of models and uncertainty: **4**. s3 and s5 are well modelled, the invented data are labelled, and the systematic error is analysed quantitatively. The weak sig-fig reason in the aineisto (item 4) is the one thin element.
