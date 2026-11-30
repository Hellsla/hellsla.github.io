VERDICT: FAIL
CONTENT-HASH: 266040237d4fb290

## Blocking
- inquiry.json:286, 308 (siirto) — A: the rounding reason contradicts itself ("two significant figures, because $300\,\text{MBq}$ is given with two or three"). By P7, $300\,\text{MBq}$ and $110\,\text{min}$ have three significant figures, and the clock times are exact. — Fix: answer $772\,\text{MBq}$ ("answer": 772), three significant figures like the dose and the half-life.

## Polish
- lesson.md:13 — tungsten's K lines are at about $59$ and $67\,\text{keV}$, not only $59$.
- lesson.md:224 — "$150\,000$ times a visible photon" holds only for violet light ($3.3\,\text{eV}$). Tarkistus-2 uses $2\,\text{eV}$ and gets $2.6\cdot10^5$. Say "violet" or give a range.
- inquiry.json:370, 373 — the inverse square law needs "approximately, at distances clearly larger than the patient".
- exit-ticket.json:4 — the arrival-time difference reads as if every scanner measures it. Match the lesson: "time-of-flight scanners also measure".
- inquiry.json:87, sim-spec.md — over seeds 1–100, about a third of runs are within $1.5\,\text{cm}$ already at $N = 10$, so "already at $20$" understates. The median at $N = 10$ is $3.6\,\text{cm}$, not $4.2$.

## Checked
- I ported sim.js to node. With seed 73, $N$ = 10/20/50/200/1000 gives $18.4/4.0/1.4/0/0\,\text{cm}$ and $10/5/26/25.5/27.8\,\%$, which equals lesson-answers.py and every inquiry number. simState holds virhe and osuus, the locks isolate $N$, and the slider step reaches each $N$.
- Tumour/body concentration is about $44$ ("tens of times"). The model box states its limits.
- NIST HVLs: water $1.85/3.37/4.06\,\text{cm}$, bone $0.271/1.147/1.946\,\text{cm}$. Through $20\,\text{cm}$: $0.055/1.6/3.3\,\%$.
- Worked example: $2^{1.845} = 3.59$, symbolic first. Virhe: $0.054$.
- $m_ec^2 = 511\,\text{keV}$. $f = 1.235\cdot10^{20}\,\text{Hz}$, and the mistake values are right.
- Siirto: $772.0\,\text{MBq}$. The mistakes $116.6$, $600$ and $304.8$ are right.
- Lead HVL $0.255$ and $3.90\,\text{mm}$. Tc after a day: $6.3\,\%$. Am-241: $1.6\,\%$. $25\,\text{kGy} \to 6.0\,\text{K}$. TOF: $4.5\,\text{cm}$ and $6.0\,\text{cm}$. CT: ×80.
- The kontrasti graph is to scale. Radiotherapy: $5 \cdot 0.40 = 2.0\,\text{Gy}$, and its simplifications are stated.
- Every choice item has one correct option, and each distractor's feedback is right. Radiation Act limits are right.
