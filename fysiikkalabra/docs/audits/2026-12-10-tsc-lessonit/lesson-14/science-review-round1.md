# Science review: TSC Lesson 14 · Science Fiction 2040 (71.10n)

VERDICT: FAIL

Source `jaksot/transatlantic/lessons/lesson-14.json` (commit 765aadac): every string in its blocks is in the packet word for word (checked by script). Screenshots opened: 26 of 26 (`after-390-01…15`, `after-1280-01…11`). They match the source, and every closed box and solution is open in them.

## Major

- **ex2 / sol-ex2 (b), label-examples row 3**: the lesson defines a technological possibility as "not built yet, no law against" (fig-labels). A sealed room that grows salad under electric light only is already built: indoor LED plant factories are commercial, and salad has been grown this way on the ISS. So under the lesson's own definitions, (b) has no single correct label. The model answer "it can be built with ordinary parts" undercuts its own label. Fix: make it something not built yet (for example "a sealed farm that feeds a whole Moon base"), or change the definition.
- **sol-ex5 Problem 1**: the task asks "which label each idea has". The model answer gives "Label: it breaks established knowledge", which is not one of the five labels. By the lesson's own rule (concepts item 4: "A story can break a rule of physics, but then it is fiction"), "no pause" is **fiction**, presented as fact. The answer should name the label and give the reason.

## Minor

- **sol-ex5 Problem 2**: Problem 2 is the same delay problem as Problem 1, so the task's "two problems" are really one. The model answer also calls a live video link from the Moon a "technological possibility" ("not built yet"), but live television from the Moon was broadcast in 1969. Better: present that idea as established knowledge, or pick a second problem that is really different.
- **delay-2 vs sol-ex3**: the same quantity, from the same data, is given as $5.0\cdot10^{2}\,\text{s}$ in delay-2 and $5.00\cdot10^{2}\,\text{s}$ in sol-ex3. Use one number of figures in both.
- **sol-ex4**: the intermediate $1.50\cdot10^{3}\,\text{s}$ has three figures from 2-figure data. The answer says "Two figures, as in the distance" but gives "about $4$ hours", while the chain ends at $4.2\,\text{h}$. Say $4.2\,\text{h}$.
- **sol-ex3**: the suggested rewrite "the answer comes after a quarter of an hour" ($15\,\text{min}$) disagrees with the computed $16.7\,\text{min}\approx17\,\text{min}$. Write "after about $17\,\text{min}$".
- **fig-planner alt**: box 5 is drawn as "gains and losses", but the alt says "who gains, who loses". The alt also leaves out the drawn line "numbers show the order in which you fill in the boxes".

## Checked, correct

- **Delays, recomputed with my own script.** I used $c=299\,792\,458\,\text{m/s}$:
  - Moon: $1.282\,\text{s}$ one way, $2.564\,\text{s}$ there and back.
  - Sun: $500.3\,\text{s}=8.34\,\text{min}$ one way, $16.68\,\text{min}$ there and back.
  - ex4: $1501\,\text{s}=25.0\,\text{min}$ one way; $10t=250\,\text{min}=4.17\,\text{h}$.
  - exit 2: $1.0\cdot10^{3}\,\text{s}\approx17\,\text{min}$.

  All page values agree. The "three times" check in ex4 holds ($4.5/1.5=3$).
- **ex4 reasoning**: the five questions and five answers are ten one-way messages, so $10t$ is right.
- **Sources**: the three MAFY values ($c$, Moon $384\,400\,\text{km}$, Sun $150\cdot10^{6}\,\text{km}$) match `docs/mafy-arvot.tsv`, where they are VERIFIED with the same MAFY URLs as the sources block. $t=s/c$ is solved symbolically first in every solution. Mean-distance and vacuum conditions are stated.
- **Labels**: the faster-than-light ship is fiction ("physics as we know it"; mass cannot reach $c$), which is correct. The circular planetary orbit as a model and the Mars city as speculation are both defensible. The Jules Verne claim is general knowledge with no date given. I found no claim that lacks a source, and no invented value presented as measured.
- **Exercise levels**: they fit the difficulty: 1 = one formula or labelling, 2 = a conversion plus round trip or $10t$, 3 = reasoning.
