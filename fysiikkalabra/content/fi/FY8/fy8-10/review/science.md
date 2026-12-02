VERDICT: PASS
CONTENT-HASH: ab003325ed8faaaa
SCOPE: delta teacher-figure,wording from 7084ccb626c436ab base ac80190

## Blocking

## Polish
- lesson.md:239 (pysahdy) — "Ydinreaktiossa protonien ja neutronien lukumäärät eivät muutu (fissio, fuusio, alfahajoaminen)" can be read as a general claim about every nuclear reaction, which beta decay (an earlier chapter) contradicts; the parenthesis shows it means these reactions, so this is C-level. "Eräässä ydinreaktiossa …" or "Tarkastellaan ydinreaktiota, jossa …" would make it unambiguous.
- assets/sims/fy8/fy8-10/sim.js:1098 — carried from round 1: the pointer below the pivot swings towards the heavier pan; only the picture, Δm and the readout are right.

## Checked
- The added condition is physically right: when the numbers of protons and of neutrons are each unchanged (free neutrons counted with zero binding energy), Q = ΣE_B(after) − ΣE_B(before) exactly, because the Z·m_p + N·m_n terms cancel (with atomic masses the Z·m_e terms cancel too, electron binding neglected). For β decay N and Z change and the rule does not hold, so the condition is needed and enough.
- Fission (U-235 + n → two fragments + neutrons), fusion (D + T → He-4 + n) and alpha decay each conserve Z and N separately: the three examples are right.
- lesson.md:236 and lesson.md:355 now state the condition as a condition ("kun … eivät muutu … ja …"); this fixes my round-1 polish item about "nukleoneja on yhtä monta" saying only A.
- The pysahdy answer (5 MeV released, mass decreases by 5 MeV/c²) still agrees with the condition stated in its question.
- Internal consistency: summary lesson.md:366 (fusion and fission move nucleons into more tightly bound nuclei), inquiry.json:350 (fission feedback, Tarkista 2) and the exit ticket concern only fission, fusion or comparing E_B/A, so none of them needs the condition and none contradicts it.
- The diff touches no number, formula, figure, simulation or inquiry item; everything else stands as checked in round 1 (hash 7084ccb626c436ab).
