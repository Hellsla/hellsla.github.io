VERDICT: PASS
CONTENT-HASH: d9aafec7e455e37f

## Blocking
(none)

## Polish
- inquiry.json pred-2: the prompt now asks "Mihin suuntaan keskiarvo asettuu", but the fourth option "Mihinkään, vaan keskiarvo vaihtelee..." answers "mihin", not a direction. Make the prompt "Miten keskiarvo asettuu oikeaan aikaan nähden" or begin that option "Ei minnekään".
- inquiry.json pred-2: the correct option ("ja ero jää pysyvästi") is now short, and no longer carries the reasoning. Good; check that "pysyvästi" is not read as "the mean stops changing" (the fourth option says that, but wrongly).

## Checked
- Delta: pred-2 options shortened to equal length, so my earlier polish (longest option correct, 0,30 s shift in the prompt) is fixed; the $0{,}30\,\text{s}$ stays in the prompt as a given of the situation, not the answer.
- pred-2 can still be refuted by exp-2 (mean settles near $2{,}70\,\text{s}$); each wrong option's feedback repairs its misconception and the right one cites the model values.
- pred-1 feedback "kumoavat osin" is more accurate than "kumoavat" and keeps the point that single results still scatter.
- lesson.md: the "###" subheadings (Virhearvio, Pyöristys, Lukeman epävarmuus, Suhteellinen epävarmuus, Systemaattisen virheen korjaus) make the long formula section findable; this fixes my earlier polish.
- Splitting the Virhearvio paragraph removes the wall of text; the definition of mittausepävarmuus is now stated once and consistently.
- Finnish in the changed lines is correct and uses the glossary terms.
