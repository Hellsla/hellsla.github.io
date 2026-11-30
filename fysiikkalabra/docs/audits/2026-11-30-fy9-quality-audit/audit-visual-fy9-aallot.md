VERDICT: PASS
CONTENT-HASH: ec8da88d3fa0d031 (units.py hash at start and end; audit, full)

## Critical
None.

## Major
None.

## Minor
1. Target: inquiry.json, tasks "Auton jousitus" and "Juna ohittaa laiturin" (Järkevyys blocks; also visible in Tehtävät/Testaa ja arvioi and teacher view).
   Evidence: capture fy9-aallot-stage-sovella-390-4 and -1280-4: the Järkevyys block shows the chain "T = 1/f ≈ 0,68 s" and then a new paragraph that begins ": kori heilahtaa ylös ja alas…". In fy9-aallot-stage-tarkista-390-3 the second display chain ends "≈ 34,1 s;" and the "; ero on 14,2 s" continues on a new line. Source: "$T = \tfrac{1}{f} \approx 0{,}68\,\text{s}$: kori heilahtaa…" and "$$…34{,}1\,\text{s}$$; ero on …".
   Problem: the page lifts the chain into a display row and leaves the punctuation at the start of the next line, which reads as a typo.
   Fix: write the sentence so the chain ends the sentence (". Kori heilahtaa…", ". Ero on…") or put the punctuation inside the chain; the shared layout could also keep trailing punctuation with the chain.
2. Target: unit.md formula names (Ääni, kaavat fence), capture selita-1280-3. "äänilähde liikkuu pois päin havaitsijasta" and "havaitsija liikkuu pois päin äänilähteestä": "pois päin" is two words; Finnish spelling is "poispäin". Fix: "poispäin" (if the name is the MAFY name, say so in docs/fy9/kaavanimet.tsv).
3. Target: figure "ominais", capture selita-1280-3. The pipes carry S/K (node/antinode) labels, the string at the top does not, although its ends are nodes and its middle an antinode. Fix: add S at the ends and K in the middle for the string, or one common legend.
4. Target: figure "pilli", capture selita-390-2. The pressure wave is drawn as a transverse sine with no axis and no quantity (p against x) named in the figure; the aria-label says "paineaalto". A student may read it as a transverse wave. Fix: add a short "$p$" axis label or "$\text{paine}$" on the vertical side. For science: confirm the picture should be read as pressure versus position.
5. Target: graph "fy9-aallot-s3-T" (Heilurin jaksonaika, solution a)). Rendered capture (own capture al-0-0): the dashed model curve begins on the vertical axis at about $0{,}2\,\text{s}$ and not at the origin, and is dashed along the interpolated range as well as the extrapolated one. Fix: draw the model solid between $0{,}20$ and $0{,}95\,\text{m}$ and dashed only beyond. For science: a $T \propto \sqrt{l}$ curve passes through the origin.

## Checked
Contact sheets 1, 2, 3, 5; fy9-aallot-intro-1280 (hero, goals); stage-selita-1280-1/-2/-3 (kartta, pilli, ominais figures, formula tables); stage-selita-390-2; stage-sovella-390-4, -1280-3 (worked solution layout); stage-tarkista-390-3; teacher-390-2. Rendered the two s3 graphs myself (own capture, forced open, 390 px). Not opened at full size: ennusta/tutki/exercises captures (judged from the contact sheets: no clipping or overflow visible). The task list in the packet beyond line 544 was read in the contact-sheet renderings only.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
