VERDICT: FAIL
CONTENT-HASH: 8d21cf926a279f1e

## Blocking
1. (A) unit.md line 13, the new "Essential background" paragraph. Its two formulas are written with doubled backslashes: `${\\Delta m = E_\\text{b}/c^2}$` and `${Q = \\Delta m \\cdot c^2}$`. In a Markdown file `\\` is the TeX line-break command, not an escaped backslash. These two formulas will not render as $\Delta m = E_\text{b}/c^2$ and $Q = \Delta m \cdot c^2$: they show up as "Delta m", "text{b}" and "cdot", or `E_\\` fails to parse. This is the only unit.md in `content/en/units/` with this pattern; every other formula, in this file and elsewhere, uses single backslashes (the doubling is correct only inside inquiry.json strings). The fix is single backslashes: `${\Delta m = E_\text{b}/c^2}$` and `${Q = \Delta m \cdot c^2}$`.

## Polish
- The paragraph writes binding energy as $E_\text{b}$. The chapter it points readers to (*Mass defect and binding energy*) writes $B$. A student who opens it meets two symbols for the same quantity, so either symbol could be used in both places, or a note could say they are the same.
- One $\Delta m$ is used for two things in two sentences: the mass defect of a single nucleus ($E_\text{b}/c^2$) and the mass lost in a reaction ($Q/c^2$). Calling the second "the mass difference between fuel and products" would remove the overlap. The physics is right either way.

## Checked
- I read the whole diff against origin/main and the parts of unit.md and inquiry.json around the edits.
- Physics of the new paragraph:
  - The binding energy is the energy needed to separate a nucleus into its nucleons, and the bound nucleus is lighter by $E_\text{b}/c^2$: right.
  - $B/A$ grows up to the Fe/Ni region: right (the maximum is at Ni-62, 8.79 MeV, with Fe-58 and Fe-56 almost the same).
  - Light nuclei fuse into more tightly bound products, the mass falls and $Q = \Delta m c^2$ per reaction: right.
- The paragraph separates $Q$ for one reaction from the plasma gain $Q = P_\text{fusion}/P_\text{heating}$, and fy14-inside-iter defines that gain the same way. The chapter title it cites matches.
- The paragraph agrees with the rest of the unit: the pp-chain figure (1.44, 5.49, 12.86, total 26.7 MeV), the D–T $Q = 17.6\ \text{MeV}$ and the worked example ($E_\text{n} = 14.1$, $E_\alpha = 3.5\ \text{MeV}$).
- inquiry.json: the reworded `prior` lines are accurate. The unit does explain why D–T releases energy (now in the background paragraph) and gives the tunnelling idea itself, so "this chapter explains it" holds.
- The review prompt no longer depends on the ★ chapter. Its correct option ("Helium-4 is much more tightly bound") and its distractors are unchanged and still right.
- No mandatory dependency on an optional chapter remains, apart from "go further" pointers.
