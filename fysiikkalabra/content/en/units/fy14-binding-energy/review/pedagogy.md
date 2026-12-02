VERDICT: PASS
CONTENT-HASH: 68357d80694c15bc

1. Blocking: none.
2. Polish:
   - explorer-findings criterion 2 still says "compares iron-56 with silver-107 or tin-120". The task now lets pairs pick any nucleus with A close to 112, so the criterion should read "a nucleus with A close to 112 (about 8.5 MeV)". The model answer can stay as an example.
   - fe-binding states "Use m_H ..." in the prompt. That is fine for guided application, since it follows the helium-4 example. A later task could leave the hydrogen-1 atom for the student to choose.
3. Checked (delta against the version that passed, plus what it touches):
   - New task fe-binding (about 8 min): it reuses the worked example's method on a new nucleus and adds one step, comparing with helium-4. It also sets up the peak that prediction 2 and check 3 rely on.
   - I recomputed the numbers. Dm = 0.528464 u, B = 492.3 MeV and B/A = 8.79 MeV are right.
   - Each feedback-bearing mistake value matches a real slip: 492.26 is B not divided by A, 8.553 uses the bare proton, and 8.371 treats all 56 nucleons as H. Each feedback repairs the cause and does not just restate the answer.
   - The solution has all seven stages, symbols before numbers, and a reasonableness check.
   - Workload: the 75 min timing in teacher.md adds up (48-69 Apply, 69-75 Check). Check 3 and find-error are optional, which keeps the lesson to one hour.
   - Explorer task: "a nucleus of your own with A near 112" no longer gives the answer in the list. The experiment can still refute prediction 2, because the student reads B/A and compares it with iron-56.
   - Find-error feedback and the helium-4 mass-defect mistake (0.029279, bare proton) now target the real misconception, mixing nuclear and atomic masses. Hint 2 is displayed as a display equation.
   - check-explain model and criterion 2 now say lower B/A and larger mass. This is consistent with the curve.
   - The vocabulary match definition of u is corrected to a carbon-12 atom's mass.
   - The content hash matches the packet's.
