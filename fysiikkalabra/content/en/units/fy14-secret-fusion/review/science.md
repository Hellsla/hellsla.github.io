VERDICT: PASS
CONTENT-HASH: d2a18873ac752a73

## Blocking
None.

## Polish
- find-error, feedback of the right option (older text, not in this change): "even real fusion reactions would not have been 'fusion power'" can suggest that the neutrons did not come from fusion reactions. Fast deuterons hitting deuterons also fuse; "even fusion in a hot plasma" would be exact.

## Checked
Delta review up to commit 50cdb26834 (bd544d080d and the fixes after it), not a full review: only the changed places and the text, question or figure around them were judged. The fixes were read in the source files, not in a built page.

- The old blocking item is fixed: teacher.md now says 52 % in the forward half and 48 % in the backward half, that the number also differs only a little, and that Rose measured energies. Recomputed: 51.6/48.4 %. The figures.py docstring says the same.
- New reason in unit.md, "each neutron keeps part of the motion of the ions": right; the motion of the centre of mass is added to the neutron's velocity.
- Table: the note says that the energies are calculated and are not Rose's numbers; it agrees with the source note. The shorter headers keep the meaning, and the reversed row is the mirror image. 20 keV deuterons on deuterons at rest give 2.615 and 2.302 MeV, so 2.6 and 2.3 are right.
- Question "What does this pattern show about ZETA's neutrons?" and the option "Neutrons are faster one way, and the current sets which way.": right, and the only right option; the feedbacks still fit.
- Figure (drawing unchanged since bd544d080d, where it was looked at): speed differs by 3.2 % each way, drawn 32 %; arrow lengths 74, 56 and 38 agree with "ten times larger".
- No sentence says that most neutrons fly one way.
- Not checked against a source: Rose's original paper.
