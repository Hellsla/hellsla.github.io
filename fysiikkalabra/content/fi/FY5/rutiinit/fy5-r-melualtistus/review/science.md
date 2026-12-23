VERDICT: FAIL
CONTENT-HASH: b6a21803b415778e

## Blocking
1. **A** `content/fi-easy/FY5/rutiinit/fy5-r-melualtistus.json`, situation and question: "Tasolla 85 dB(A) **saa altistua** kahdeksan tuntia" and "Kuinka kauan tässä melussa **saa olla** (vertailuaika)?" present the reference time as a permitted time. It is a calculated comparison value: the time in which the dose of the upper action value builds up. The chapter says so ("Vertailuaika ei ole sallittu eikä turvallinen aika"), and the action value is not a safety limit. The fi and en texts are right, so the versions also disagree. Fix, for example: "Ylempi toiminta-arvo 85 dB(A) vastaa kahdeksan tunnin altistusta." and "Kuinka pitkä on vertailuaika tällä melutasolla? (Siinä ajassa melun annos on yhtä suuri kuin 8 tunnissa tasolla 85 dB(A).)"

## Polish
- "Annetuissa arvoissa on 3 merkitsevää numeroa": 85 dB, 3 dB and 8 h are shown with one or two. They are exact agreed values; say that only L sets the accuracy.
- "Kaksinkertaistaa äänen energian" holds for equal times; "samassa ajassa" would complete it.

## Checked
- Own code: 4 hand tests, all 131 rows, 262 error values; no deviation. Error values are at least 50 % from the answer.
- `jaettu-n` = 480/n and `ilman-askelta` = 480/2^(L−85) match their feedback in all three languages.
- L, 85 dB(A), 8 h and the 3 dB rule are given in every language.
