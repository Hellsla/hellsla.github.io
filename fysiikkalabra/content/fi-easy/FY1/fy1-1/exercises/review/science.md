VERDICT: FAIL
CONTENT-HASH: c716aa210539c0a4

## Blocking
- content/fi-easy/FY1/fy1-1/exercises/solutions.md:227 — A (error, definition and internal consistency), in the solution of fy1-1-L1-10 whose Vastaus the diff changes: the Järkevyys row gives the orders of magnitude as $10^{5}\,\text{km}$ and $10^{3}\,\text{km}$. By the glossary's rule, which this set teaches in fy1-1-L2-06, $6{,}957\cdot10^{5}$ and $6{,}378\cdot10^{3}$ have mantissas over $3$, so they are $10^{6}\,\text{km}$ and $10^{4}\,\text{km}$. The ratio $10^{2}$ is unaffected. The row is older than this diff and I missed it before — fix: "Suuruusluokat ovat $10^{6}\,\text{km}$ ja $10^{4}\,\text{km}$, joten suhde on noin $10^{2}$." The same row is in content/fi (line 227) and content/en (line 243).

## Polish

## Checked
- L1-10: $695\,700/6\,378=109{,}08$; the new three-figures and tolerance wording is right.
- L2-06: $9{,}46>3$ gives $10^{21}$, difference $21$; the new reason matches the rule and answers the task's question.
- L3-05: $119{,}0+23{,}46=142{,}46\,\text{AU}$, difference $0{,}55\approx0{,}6\,\text{AU}$, below the at most about $1\,\text{AU}$ the task now states.
- Approved exercises.json wording (L1-10, L3-05) is right and agrees with the solutions.
- Hash the same at start and end.
