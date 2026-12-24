VERDICT: CHANGES
CONTENT-HASH: f22b34e2ff8baec4

## Blocking
1. (A) teacher.md, "Common difficulties", the neutron figure: "The number of neutrons differs much less (about 52 % and 48 % ...), so the table gives energies." The comparison is wrong. 52/48 is the split between the whole forward half and the whole backward half (computed 51.6/48.4). The table's energies are for straight forwards and straight backwards, and there the number per solid angle differs by the same factor as the energy: ((1 + r)/(1 - r))^2 = 1.14 with r = 0.032, against 2.615/2.302 = 1.14. Suggested: "The number of neutrons also differs only a little (about 52 % leave in the forward half and 48 % in the backward half for deuterons of 20 keV), so it is wrong to say that they fly mostly one way. Rose measured energies, so the table gives energies."

## Polish
- zeta-data: the prompt says "these measurements", but the numbers are calculated; the source note says so. "What does this pattern show ..." would be more exact.
- figures.py docstring: "almost the same in every direction (52/48)" has the same fault as Blocking 1; 52/48 is for the two halves.

## Checked
Delta review of commit bd544d080d, not a full review: only the changed places and the text, question or figure around them were judged.

- Recomputed with relativistic two-body kinematics, D(d,n)He-3, Q = 3.27 MeV, 20 keV deuteron on a deuteron at rest: 2.615 MeV forwards, 2.302 MeV backwards, so 2.6 and 2.3 are right. Halves 51.6/48.4 %, also by random sampling.
- Figure: speed differs by 3.2 % from the mean each way; drawn 32 %. Arrow lengths 74, 56 and 38 agree with "ten times larger". Both clouds have twelve arrows; the longest points the way the ions are pushed. Looked at in the built page's SVG.
- Prediction 2 and the table question, all options and feedback: one right option each, physics right, the reversed row is the mirror image.
- Theory, misconception, summary, sorting item, model answers, ZETA solution text: consistent. No sentence still says that most neutrons fly one way.
- Not checked against a source: Rose's original paper.
