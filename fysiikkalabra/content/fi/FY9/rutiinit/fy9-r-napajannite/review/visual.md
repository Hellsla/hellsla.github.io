VERDICT: FAIL
CONTENT-HASH: eba7faa85de6f3d5

## Blocking
- [Major] en, nj-virta and nj-jannite, Formula step: Finnish "ja" and "joten" show in the English solution. Replace with "and" and ", so".
- [Major] 360 px, nj-jannite Formula step (all languages): the two inline \dfrac wrap onto consecutive lines and collide (R_s of the first denominator touches ER). Put the result in its own display line ($$...$$ or a line break before "joten").
- [Major] Figure fy9-tasavirta-piiri.webp, all variants: E, R_s, R, U, I, +/- and "paristo" labels are missing. Lesson labels are HTML overlays on the lesson page; the routine uses the bare WebP, so every label is lost. The student cannot tell which resistor is R_s or what the grey arrow is. Use a labelled routine image (with .en version if it has words) or remove it.

## Polish
- [Minor] fi-easy lamppu context: "Lähteen lähdejännite" repeats; write "Lähdejännite on ...".

## Checked
- brief/napajannite-360.png (fi, en, fi-easy, solution open); sheet0-2.png (fi, 390 px, closed, all variants of this template); fi, en, fi-easy language JSON.
- Overflow and KaTeX errors: taken from the caller's script result, not re-run.
