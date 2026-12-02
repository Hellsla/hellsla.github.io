VERDICT: FAIL
CONTENT-HASH: b7add2142de3c026

Blocking:
- **B, missing condition (unit.md, "Explanation and justification", "Precise concepts and cause and effect").** The "Better" model answer says *the kinetic energy grows by as much as the potential energy decreases: ½mv² = mgh … the speed depends only on the height of the fall*. That is true only when air resistance is neglected and the body starts from rest. The question is about "a falling body" in general, and no condition is stated. The same unit teaches, a few paragraphs earlier (Answer B), that stating this assumption is what earns the point. Fix: add "when air resistance is neglected and the body falls from rest" in a few words.

Polish:
- Same passage: the "Weak" answer (gravity pulls the body down, so it accelerates) is a correct causal mechanism. The stated reason it is weak ("it does not explain how speed is connected with distance") answers a question that was not asked. Say instead what it lacks for an exam answer, for example a law or a quantity equation. As written, it can suggest that the force explanation is physically inferior.
- "An experimental question" example: h = ½gt² needs release from rest with the timing started at release (and negligible air resistance). One clause would state this.
- Carried from round 3, still open: in s1 *Hyväksytään myös*, 214 W "justified by part a" contradicts the c rubric (two figures because of 18 N). In s3 c, the answer and *Hyväksytään myös* still justify two figures partly by "the time 6.0 h", which is a time span the task sets and so exact (NOTES §2).

Checked:
- Hash b7add2142de3c026 at start and end.
- One script recomputed every number with my own formulas, side by side with the stated values. It covered the worked example (4.73 kWh), the fall example (9.9 m/s ≈ 36 km/h), the hook and the "Two answers" model (71 N; 7.1 N → 0.11 m/s²), pred-3 and pred-6, and the time budget (50 + 60 + 4·35 + 2·55 = 360 min). It also covered all 12 numeric review-test answers and every listed mistake value, check-2, and s1 a–e, s2 (fit k = 2.49 Ω/m, b = 0.41 Ω, ρ = 4.89·10⁻⁷ Ω m, single-point 8.9·10⁻⁷), s3 c (1.45 W) and s4 b (86.2 %, 97 s). All agree within rounding; answers.py prints the same values.
- The graph figure is to scale: the line gives k = 0.619 m/s and passes (1.0; 1.02) and (5.0; 3.50).
- The new text is physically correct: graph meanings (spring slope k, area = work; v–t area = displacement), macro/micro gas pressure at constant volume, the command-word table, and the experimental and source-material guidance.
- Every choice item has exactly one correct option, and the distractor feedback is right (testi-9 uses the guardrail wording).
- Rubric points add up (15/16/14/16) and the criteria ask only for what the tasks give. The axis convention is consistent, (L, R) with the alternative (R, L). The scope stays within FY1–FY8.
