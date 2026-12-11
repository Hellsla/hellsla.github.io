VERDICT: PASS
CONTENT-HASH: 2daeaec13777f0ad

## Blocking

## Polish
- content/fi/FY6/fy6-13/inquiry.json:579,581 — (carried, not changed) The tarkistus-3 model answer says the charge and voltage "säilyvät" with no limit. The theory says "pitkään". — Write "säilyvät pitkään".
- lessons/FY6/fy6-13/lesson-answers.py:68,81-83 — (carried, not changed) `air-1cm-kV` and the old `kertaus` E = U/d entries match no number on the page. — Remove them.
- content/fi/FY6/fy6-13/lesson.md:239 — (carried, not changed) Is "vähintään 2 W" or "noin 2 W" meant? Make fi, en and fi-easy say the same thing.

## Checked
- Delta tarkistus-2: each of the four options now has an I(t) figure (`lessons/FY6/fy6-13/figures.py` `_opt_current`). Every option has the same axes, and no option has tick values.
- opt-decay (the correct option): I = 1,1·e^(−t/1,6). The current is largest at t = 0 and falls monotonically towards zero. This matches the option text, its feedback and figure 3 (lataus). The curve shape is qualitative only: no formula is shown, so the lesson stays within scope (no exponential function).
- opt-rise: the curve starts at zero and rises linearly. This matches "aluksi nolla ja kasvaa tasaisesti". The distractor is still wrong, and its feedback still explains why.
- opt-plateau: the current is constant at 0,6 and drops vertically to zero at t = 9,5. This matches "pysyy vakiona … ja katkeaa sitten". The figure is wrong in the way the option means, and in no other way.
- opt-zero: the graph runs along the t axis and is labelled I = 0. This matches "virtaa ei kulje lainkaan".
- Exactly one option is correct, and its figure is correct. The SAFE/reveals notes are right: only opt-decay shows the answer.
- en and fi-easy inquiry.json give each option the same figure as fi.
- The teacher approved all four drawings (packet).
- The hash was the same at the start and at the end.
