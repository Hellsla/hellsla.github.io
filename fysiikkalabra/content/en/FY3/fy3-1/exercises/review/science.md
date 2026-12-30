VERDICT: PASS
CONTENT-HASH: ac2cbd67ba2ed09c

## Blocking

## Polish
- exercises.json and solutions.md (fy3-1-L2-02, Answer): "two significant figures" has no reason. The mass 60 g cancels, and 9.81 and 1.62 m/s² have three figures. Fix: $6.06$, "three significant figures like both values of g", or "about six eggs". The tolerance already accepts 6.06 and 6.

## Checked
- Only fy3-1-L2-02 changed. $Nmg_\text{Moon} = mg_\text{Earth}$ is the right model, and the mass cancels.
- Recomputed: 9.81/1.62 = 6.056. answers.py, the key 6.1 and the tolerance (5.98–6.22) agree.
- The reasonableness check (one sixth of the weight on Earth) is a real check, and the scope is G = mg only.
- The hash was the same at the start and the end.
