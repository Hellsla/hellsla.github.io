VERDICT: FAIL
CONTENT-HASH: f04cab4cf0ca60ca

## Blocking
- **A** content/fi/FY4/fy4-5/exercises/solutions.md:59 (fy4-5-L1-04, Kaava) — "Henkilö on levossa, joten $a_y = 0$", but the task's lift moves up at constant velocity, and the solution's own Periaate says "vaikka ihminen liikkuu". The wrong reason hides the point of the task: zero acceleration does not need rest. — Fix: "Ihmisen nopeus on vakio, joten $a_y = 0$ ja $N - mg = 0$, joten $N = mg$".

## Polish
- solutions.md, fy4-5-L2-08 Voimakuvio — the text says the forces start at the object's corners "kuvan mukaisesti", but the drawn solution diagram starts them on the top and bottom edges — start them at the corners or change the sentence.

## Checked
- All 19 numeric answers recomputed from the task texts with my own formulas; they agree with answers.py and exercises.json within tolerance.
- L2-05: angles 39,8°, 40,2°, 40,4°, mean 40,1°; F_B from the components 3,9, 5,9 and 7,9 N, as in the table.
- L2-07: calculated sums 13,5, 12,2 and 10,0 N against the example readings 13,4, 12,3 and 10,1 N.
- L3-04: a line through the origin gives the same 0,802 m/s² as the end points.
- L3-05: phase means 880,7, 784,7 and 689,7 N; h = 14,4 m.
- Grid figures L1-02 and L2-08: arrow lengths match the squares read in the solutions.
- L1-06, L1-08 and L1-09 have one right option each, and the feedback is right.
- Solution diagrams in the captures: directions and lengths are right, and different scales are stated.
- Hash the same at the start and the end.
