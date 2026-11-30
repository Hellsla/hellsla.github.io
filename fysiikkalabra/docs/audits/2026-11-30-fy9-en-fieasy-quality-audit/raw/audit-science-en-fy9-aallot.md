VERDICT: PASS
CONTENT-HASH: 8fe89f76d0aefc29

Audit of `content/en/units/fy9-aallot` (unit.md, inquiry.json, teacher.md, sovella tasks.json and solutions.md) on `main` 2ba30863. The hash was the same at the start and at the end.

## Blocking
None.

## Polish
1. Minor (inherited from fi audit). `inquiry.json` `jousitus`, Reasonableness. Quote: "the body bobs up and down a little more than once a second". With f = 1.472 Hz that is about one and a half times a second, so "a little more" understates it (class B wording; the answer is right). Fix: "about one and a half times a second".
2. Minor (also in the Finnish text; not in the fi audit). The beat-frequency symbol is not the same everywhere. The formula sheet in unit.md and the recognition chart use `f_\text{H} = |f_1 - f_2|`, but s1 c's hints, rubric and solution use `f_\text{h}`. Fix: use one symbol (the MAFY one) in fi and en together.

## Checked
- I recomputed every answer in one script with my own formulas: the hook wavelengths, both tubes (B 342.6, A 343 m/s), the echo sounder, the rope graph, jousitus 1.472 Hz, poiju 1.722 m/s, juna 27.46 m/s (f0 517 Hz), konsertti 178.3 m, the earthquake 119.3 km, every `mistakes` value, s1–s8 with all their parts (s3 fit: k 4.040 s²/m, b 0.055 s², g 9.77 m/s²; read from the line: 9.78 m/s² and 0.976 m; s6 x 21.59 m, a 26.17 m/s², T 4.867 s; s7 687 Hz; s8 37.5 Hz), and the numbers quoted in the teacher notes. That is 119 values. All agree; the only differences are the stated rounding.
- English against Finnish: I walked every JSON leaf and compared the numeric tokens of every markdown section. inquiry.json, tasks.json, exit-ticket.json and unit.json show 0 differences, and the 52 solution blocks and the unit.md and teacher.md sections all match. Correct flags, answers, tolerances, units, mistake values and points are identical. The figures are drawn in English (no "loivenee" or decimal commas), and the svg label numbers match.
- I found no physics error from translation. The terms are right (harmonic force, spring constant, node and antinode, intensity level, upper action value, nut, bridge, fret), and the Doppler signs and the conditions they hold under are stated.
- Physics: the stated model conditions (small swings, harmonic force, point source, still air, one moving party) are given. The Sovella points add up to 120.

## Scores
- Dim 1 physics and mathematical correctness: 5
- Dim 4 exercise quality (physics): 4
- Dim 6 internal consistency, models and uncertainty: 4
