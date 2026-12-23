VERDICT: PASS
CONTENT-HASH: e5a6b948fbecacb2

## Blocking

## Polish
- exit-ticket.json:7 (earlier item, still open, not part of this diff): $5{,}5\,\text{mm}$ is the value for caesium-137 gamma ($662\,\text{keV}$) only. Suggested: "cesium-137:n gammasäteilylle".

## Checked
- Delta review from 6c6067c2df151106; the rest of the lesson was not reviewed again and the earlier checks stand.
- lesson.md:61–63: "Tämä $34\,\text{eV}$ on enemmän kuin…" now names the energy meant, which settles the earlier polish item. The rest of the split paragraph is word for word as before.
- The comparison is right: $34\,\text{eV}$ is over twice the ionisation energies of nitrogen (about $15.6\,\text{eV}$) and oxygen (about $12.1\,\text{eV}$), and the reasons given (excitation, kinetic energy of the electrons) are the actual ones.
- $n_\text{i} = E/W$ recomputed: $5.49\,\text{MeV}$ gives $1.61 \cdot 10^{5}$ and $4.0\,\text{MeV}$ gives $1.18 \cdot 10^{5}$ ion pairs, as in the text.
- GM picture (fy8-12-gm.webp, and its 390 px capture): the long (positive) plate of the source leads through the counter to the wire, the short (negative) plate to the metal wall. This agrees with the labels, the text and the aria-label.
- The circuit is closed, with the counter in series with the wire, so it can register the current pulse. figures.py `gm()` draws the same polarity and route.
- The label "lanka (+)" only moved and lost its background; it still stands under the wire.
- Prerequisite rows (the prior entry, read in the chapter's slot): photon energy, electronvolt, types of decay, half-life law and logarithm rule are correct.
- The hash was the same at the start and before this report was written.
