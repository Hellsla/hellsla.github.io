VERDICT: PASS
CONTENT-HASH: c66a512ca3491c7f

## Blocking

## Polish
- lesson.md:232 — (carried over from round 1) "In a ring accelerator ... the magnetic field is strengthened" describes the synchrotron, and the Berkeley cyclotron caption says the field stays the same. Write "in a ring accelerator such as the LHC", or contrast it with the cyclotron.
- Sim controls (shots/fy7-2-sim-1280.png) — (carried over) the particle-speed slider and the animation-pace selector are both labelled "Speed". Rename the pace control, for example "Animation".

## Checked
- The diff changes only the title of koe-1 in inquiry.json to "Experiment 1: only the speed changes". It now matches the Finnish "Koe 1: vain vauhti muuttuu" and the setup: `vary: "v"`, with `hiukkanen`, `B`, `suunta` and `E` locked (proton, 0.20 T, out of the page, E = 0). The title names the parameter the student sets, so it does not reveal the result. The old title "only the direction changes" stated the answer to predictions 1–2 before the student measured it.
- The intro ("Change only the speed", record d and the speed at the end) agrees with the new title. The measured keys d and vLoppu are unchanged, and in round 1 the sim gave 10.44 / 20.89 cm at 1.0 / 2.0 Mm/s, with vLoppu = v.
- The new title cannot be misread as the particle's speed changing in the field, because the intro and the "v at the end" column show that it stays the same.
- I looked at the extra captures after the drawing change (jalkeen-osuma, jalkeen-vetyioni-E, 1280 px). The proton in B out of the page bends downward, as F = qv × B gives, and hits at about 10.4 cm on the scale. The E-field arrows run from the + plate to the − plate. The negative ion's path is deflected toward the + plate first, as expected when the electric force exceeds the magnetic one off the selector speed.
- The content hash was c66a512ca3491c7f at both the start and the end of the review.
