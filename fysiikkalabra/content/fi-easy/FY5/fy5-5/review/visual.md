VERDICT: FAIL
CONTENT-HASH: 773aed6931810af5

## Blocking
- [Major] sim-390, sim-1280, lab-1280, exp-koe-1-390-1 (`assets/sims/fy5/fy5-5/sim.js`, force arrows) — With the new fixed scale, at the default state and in Koe 1's starting state (10 t, 2 t, 4,0 m) the force arrows $\overline{F}_1$, $\overline{F}_2$ are only slivers of arrowhead inside the rocks, a few pixels long, looking like craters. $\overline{a}_1$ is also just a dot-like head. At 390 px direction and equal length can hardly be seen. — Comparing the force arrows is the simulation's main instruction and the point of Koe 1 (Newton III); the student sees mainly numbers. — Make the forces clearly visible at the starting states: restore the mass-dependent scale of the passed version (its bar shows the change). If the fixed scale must stay (commit cites B 911), enlarge the arrows' visibility without hiding the proportion, e.g. a longer force scale with starting states chosen so that the arrows clearly extend beyond the rocks (checking that they stay clear at $r = 2{,}0\,\text{m}$), and check every experiment state at 390 px. A longer minimum alone is not enough, since unequal values would then look equal.

## Polish
- [Minor] sim-1280, lab-1280 — the fullscreen button covers part of "$\text{N}$" in the "$500\,\mu\text{N}$" scale label — move the scale bars left or down in the wide layout.
- [Minor] inquiry.json howto — "piirretään lyhimpänä nuolena" reads awkwardly — "Hyvin pientäkin voimaa tai kiihtyvyyttä kuvaa lyhyt nuoli, jotta suunta näkyy."

## Checked
- sim-390, sim-1280, lab-1280 (also enlarged crops of the pictures in sim-390 and exp-koe-1).
- exp-koe-1-390-1, exp-koe-2-390-1 (arrows readable at 10 t, 10 t, 3,0 m).
- example-390-2 and stage-sovella-390-2: the changed Järkevyys text and the split chain render cleanly.
- Changed howto and sim.js read from the packet diff and source.

## Scores
illustrations 3 · typography 5 · Finnish 4 · accessibility 3
