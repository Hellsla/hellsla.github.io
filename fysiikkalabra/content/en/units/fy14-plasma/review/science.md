VERDICT: PASS
CONTENT-HASH: 149b06e5f10ef5a0

## Blocking
None.

## Polish
1. unit.md line 15 (and figures.py, ionisation): the aria-label says that red protons and blue electrons "move separately in all directions", but only the electrons have arrows. Say "blue electrons, with arrows, move separately from the red protons".
2. inquiry.json line 271: "a neon sign is cooler still" holds for the gas, not for its electrons. Say "the gas in a neon sign is cooler still".

## Checked
This was a full review of the whole unit. After the full review the fix of its one blocking finding was checked (commit 740b42750): the sorting task now asks "a plasma or not?", the options are "a plasma" and "not a plasma", every item's answer is one of them and is right, and the old wording is left nowhere in the unit.
The later wording change (commit fea84ee30) was checked too: "250 000 times fewer ions than air has molecules" is right (2.5e25 : 1.0e20) and compares the same things as the data task; teacher.md now names the headline task, and its grading points match that task's criteria and model answer.
unit.json, unit.md, inquiry.json, teacher.md and figures.py read in full; the page built from a copy in the scratch folder, figures rendered and viewed at 900 px, no page errors or KaTeX errors.
Recomputed: 4.14e5 Pa and ratio 4.09; 2.07e5 Pa (error task); Sun's n 1.22e32 and pressure ratio 6.4e10; air 2.50e25 per m3 and ratio 2.5e5; temperature ratio 5.1e5; 1 keV = 1.16e7 K; tau_E 2.0 s and mistakes 1.72e-7 and 0.5; 0.60 MW/m3; the deuteron's path in 2 s (2400 km); 60 MJ : 30 MW; the latitude difference (1080 km). Every option, feedback, model answer and criterion. Pressure figure: bar lengths against log p. Aurora lines against Wikipedia.

## Not checked
The Finnish Meteorological Institute's aurora frequencies (host blocked). The Wurzel and Hsu, ITER and CIEMAT pages were not opened; their values agree with what I know.
