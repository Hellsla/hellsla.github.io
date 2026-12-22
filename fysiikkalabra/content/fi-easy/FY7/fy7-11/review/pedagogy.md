VERDICT: PASS
CONTENT-HASH: 82f36f1570996348

## Blocking
(none)

## Polish
- templates/inquiry.js:44 (seen in fy7-11 koe-2) — if the student records an incidence angle below the suggested range (α1 = 30°, A = 60°), the violet cell prints the literal word "null" (the sim now returns null when a colour cannot leave; verified in the fi preview). The listed angles 40°–80° are unaffected and the readout explains the case. Show a dash for null (shared template).

## Checked
- Change since the previous PASS (git diff of lesson sources): sim.js now returns null instead of 0 for a colour that cannot leave the prism; the hook's "sivusateenkaareksi" is now "sivukaareksi", matching the lesson text and glossary usage.
- The sim readout then states that some colours are reflected back and shows no false 0° deviation (code and preview).
- On-load sim capture: prism, rays, labels, readout legible at 390 px; suggested experiment settings give numbers in both columns.
- Learning path, predictions, experiments, staged example, checks and exit ticket are unchanged; opening question answered only after commitment.
