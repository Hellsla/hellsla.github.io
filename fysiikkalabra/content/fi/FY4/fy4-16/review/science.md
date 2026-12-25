VERDICT: FAIL
CONTENT-HASH: afede91828fa1921

## Blocking
- **A** (assessment, internal consistency) inquiry.json, `johtopaatos` prompt: the added sentence "Mainitse myös, ovatko luvut mallin arvoja vai mittaustuloksia." covers both the graph and the table, but neither alternative is true of the graph. `hissi-data` says its force-plate readings (650, 589, 550 N) are "keksittyä esimerkkiaineistoa"; only the table `kelkka-taulukko` holds model values. Criterion 4 ("luvut ovat mallin arvoja") then rewards a wrong claim about the graph. Fix: ask only about the table, "Mainitse myös, ovatko taulukon luvut mallin arvoja vai mittaustuloksia.", and write "taulukon luvut ovat mallin arvoja" in criterion 4. The model answer can stay.

## Polish
- lesson.md, summary: "muut voimat eivät tee työtä" follows a sentence naming only N and friction, so read literally it excludes the weight, whose work mgh gives the result h/μ. Suggest "muut voimat kuin paino ja kitka eivät tee työtä".

## Checked
- batch delta review: `siirto` recomputed: |ΔE_p| = 30 607.2 J, |ΔE_k| = 14 625 J, sum 45 232.2 J, about 45 kJ; mean drag 1130.8 N against G 765.2 N. The added absolute values are right, since both energies decrease. The summary's straight sections, constant μ and lossless joints agree with the theory and the table's assumptions.
