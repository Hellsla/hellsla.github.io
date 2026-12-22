VERDICT: PASS
CONTENT-HASH: 62426f57a6cb906a

## Blocking
None.

## Polish
- "Yleinen virhekäsitys" is one paragraph of about 190 words (limit about 120). Split it: the felt outward push, the real inertial-frame force, the rotating-frame remark and the central-force-as-an-arrow error each deserve a short paragraph.
- "Etsi virhe": the prompt already says the student named the force "keskipakoisvoimaksi". Three of the four options then only repeat "the error is F_kp". The item recognises the misconception but does not make the student find it. Show the figure with only a symbol label, or add distractors that probe the real misconceptions (equal N and G, a central force drawn as its own arrow).
- exp-1 shows a_n, required friction, maximum friction and "pito" as one formula. The slide when grip fails does emerge in the run, but the table mostly confirms the arithmetic. The "Käynnistä" step at 25 and 30 m/s carries the refutable part of prediction 2. Consider recording the observed path (straighter or more curved) as a measured column.
- The Apollo centrifuge photo sits in the middle of Ydinajatus between two paragraphs about the direction of a_n. It is decorative there. Move it next to the "tunne" discussion or the hook.
- "Miksi juuri nopeuden neliö?" is a plausible but qualitative argument. Mark it as an intuition that the figure and graph support, not a proof.
- Pred-1's wrong-option feedback gives the model values 3,0 kN and 12 kN. They only appear after commitment, so this is fine, but the repair would be stronger if it asked the student to read the table first.

## Checked
- Path: Pohdinta (matkustaja, retrieval, open question), predictions 1 and 2 (3 optional), sim, exp-1 (locks r, m, surface; varies v; min 6 before reveal) and exp-2 (optional), conclusion with observable criteria, theory, reflect, staged 7-step example, error-spotting, a choose-the-diagram task, a transfer with three hints and mistake feedback, exercises, three checks, exit ticket. Workload is about an hour, with the extras optional.
- Both predictions can be refuted by exp-1. Prediction 1 by the table (4x friction). Prediction 2 by running 25 and 30 m/s: the car curves less sharply, it does not slide radially.
- Each wrong option's feedback repairs the misconception it reveals rather than restating the answer. The distractors are real misconceptions (linear, no change, radial slide, braking, mass dependence).
- Force-diagram plan: a draw-alone task (check-3, `draw: true`), one-error distractor diagrams with feedback that names the error, no figure or title that gives the answer, diagram before equations in every solution.
- Goals met: a_n direction and magnitude, Newton II with a free-body diagram, centrifugal force handled as a misconception, no angular quantities, v = 2πr/T used in check-2.
- Sim at 390 px (capture): picture and key values are visible, usage, assumptions and calculation sit behind closed boxes, speed control present, LaTeX labels. Phone and 1280 px layout checks pass.
- Finnish terms match the glossary (normaalikiihtyvyys, keskeisvoima, lähtökitka). Numbers in the model answers match the values the sim computes (11,8 kN; 19,8 m/s; 15,3 m/s).
