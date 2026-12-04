VERDICT: PASS
CONTENT-HASH: 877fbf294b61c65a

## Blocking
None.

## Polish
- Carried from round 5 (unchanged, not Blocking): the Taitopolku tasks `tangentti-nopeus` and `tyo-pinta-ala` give the graph points in the prompt and show no figure, so they rehearse the arithmetic but not reading a tangent or an area off a drawn graph.
- Carried: the prompts of s10 b, s7 a, s8 a, s9 a and s6 b still signal the method somewhat; the intro does not say the ten tasks are a pool, although teacher.md sequences them.
- Carried: five tasks are slope-from-linearised-graph and three ask about systematic error.

## Checked
- Round 6, full mode, from the packet. Scope since the round 5 PASS (hash 41028175406a58f6, c183fe06e): math layout only. I read the diff of `inquiry.json`, `sovella/tasks.json` and `sovella/solutions.md` against that commit. Each hunk is a re-cut of one chain into aligned rows. No number, sign, unit or word of content changed.
- s9 c, `solutions.md` and the `conclusion` criterion in `tasks.json`: T² = 4,04 s²/m · 1,50 m − 0,003 s² ≈ 6,06 s² (6,060 − 0,003 = 6,057), T ≈ 2,5 s (√6,06 = 2,46). The minus sign sits on the continuation row, as it should. The criterion detail drops the 0,003 s² term, as it did before, and still gives 6,06 s² and 2,5 s.
- s10 model answer: 15,0 m/s − 2,99 m/s² · 6 s ≈ −2,9 m/s (−2,94). Sign and unit are kept, and the "eli auto peruuttaisi" sentence still follows.
- s10 `calculation` criterion: 15,0 · 2,0 = 30,0 m, ½ · 15,0 · 5,0 = 37,5 m, sum 67,5 m. All terms and the `+` are kept in the same order.
- Työ pinta-alasta (Järkevyys step): ½ · 75 N/m · (0,120 m)² − ½ · 75 N/m · (0,040 m)² = 0,54 J − 0,06 J = 0,48 J. This equals the answer above it, and the later "0,54 J" for the whole 0–12 cm still matches. The factor ½ · 75 N/m is now distributed over the bracket. The value 0,48 J is unchanged. The unit is written N/m, where it was a stacked N/m fraction; that is the same unit.
- Kirjoita koevastaus: s = ½at² = ½ · 2,0 m/s² · (6,0 s)² = 36 m, which matches the 36 m above. The chain now begins with the quantity s, in line with the house rule. The criteria and the model's reading steps are untouched.
- Pedagogy of the re-cuts: each long chain is now one idea per row, which helps a student follow the step order (quantity, symbolic form, numbers, result). The reasonableness check stays its own block, and the final answer is still set apart. Display blocks sit inside a sentence ("sama arvo", "joten T = …") and the prose resumes in a new paragraph, so a phone can wrap them. Phone layout was not opened here (visual role).
- Everything else (Taitopolku staging, the ten Sovella tasks and rubrics, the 90 min plan) is unchanged from the round 5 PASS.
- Hash at start and end: 877fbf294b61c65a.
