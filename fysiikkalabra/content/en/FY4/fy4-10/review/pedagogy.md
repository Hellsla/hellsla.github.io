VERDICT: PASS
CONTENT-HASH: 8bdf65f0139bfe2f

## Blocking
(none)

## Polish
- Slot goal "understands the significance of conservation laws in physics" — the lesson shows momentum conservation and contrasts it with energy, but never says why a conservation law is powerful (it gives the outcome without knowing the force during the collision; it holds for every collision type, energy only for one). Add one such sentence to Key idea or the `reflect` prompt; the `reflect` is optional and carries the only explicit comparison.
- lesson.md Newton's cradle photo — the caption describes it, but the lesson does not use it; with two-ball elastic reasoning a cradle raising exactly one ball is a good extension question (why not two balls at half speed?), which uses both conservation laws. Add the question or drop the photo.
- Simulation at 390 px (capture #2): momentum and energy bars are very small and their labels hard to read; the "After" readout shows ellipses until the run ends. Give the bars more height on a phone.
- inquiry.json pred-2 — the prompt states the energy rule in full ("kinetic energy after equals before"), so the student only needs to pick the picture; fine for the third-law intuition, but the justification field should ask which conservation law rules each wrong option out.
- inquiry.json exp-1 and exp-2 questions are choice items about the table; the numbers are only read, never computed. Keep exp-2 non-optional and consider one numeric (e.g. ratio of the final velocities against the mass ratio) for data handling.

## Checked
- Path from fy4-9 (impulse) and fy4-8 (energy): the Newton 3 derivation, then types of collision, explosion and the answer to the hook; the derivation of "one ball stops" is algebra the student can follow.
- pred-1 and pred-2 have wrong options carrying real misconceptions (momentum doubled, energy conserved in sticking, rebound); exp-1 and exp-2 vary one mass with others locked, min 2, and the table can refute the predictions; the sim integrates bumper forces so the result emerges.
- exp-3 (explosion) is optional; the 2D collision is correctly left out.
- Worked example staged, numbers checked (38.3 to 32.5 kJ), reasonableness stage useful; siirto (boy and boat) is a new situation; virhe targets the sign error; check-1 targets "momentum disappears".
- check-3 criteria observable and match the question; exit ticket tests the condition and the explosion.
- Workload one lesson with the optional items skipped. Exercises and 1280 px captures not opened.
