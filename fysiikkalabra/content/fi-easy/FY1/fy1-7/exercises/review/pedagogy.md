VERDICT: FAIL
CONTENT-HASH: 6f7a659eeb7948be

## Blocking
- content/fi-easy/FY1/fy1-7/exercises/solutions.md, section fy1-7-L1-10, **Oletukset** — "Oven korkeus on noin $2\,\text{m}$, ja katto on oven yläpuolella vielä puolitoista oven korkeutta." This gives a ceiling at $2 + 3 = 5\,\text{m}$, not the $h \approx 3\,\text{m}$ the solution then uses. The student who follows the aid gets $V = 300\,\text{m}^3$ and $m \approx 390\,\text{kg}$, which is the wrong power of ten (mantissa over 3). Fix: "katto on oven yläpuolella vielä puoli oven korkeutta, eli korkeus on noin $3\,\text{m}$".

## Polish
- Same section, Järkevyys: "luokan ilma painaa kymmenesosan [pienen auton massasta]" — $232\,\text{kg}$ against $10^{3}\,\text{kg}$ is about a quarter, not a tenth. Fix: "noin neljänneksen" or "murto-osan".
- Task text: "lähin kymmenen potenssi" should use the glossary term "lähin kymmenpotenssi". Also "Valitse sopiva suuruusluokka" followed by the definition is a repeat; one sentence is enough.
- Option 10^3 feedback tells the student "Tarkista, ettei ... tullut kymmenen kertaa liian suureksi" without naming the slip; name it, for example "huoneen korkeus on arvioitu kolmeksi kymmeneksi metriksi" or "tiheys on otettu litrasta". The consequence is computed correctly ($5{,}6\,\text{kg/m}^3$, four times MAFY).
- The task needs three estimates (height, density from MAFY, volume), so it is closer to level 2 than to "one formula or step". It can stay in level 1 if the hint "korkeus noin kolme metriä" is given; or move it to level 2.

## Checked
- R1: the reference mantissa 2,3 is outside 2,5…3,5. R2: $h = 2{,}5\ldots3{,}5\,\text{m}$ and $\rho = 1{,}2\ldots1{,}29\,\text{kg/m}^3$ give $180\ldots270\,\text{kg}$, always $10^{2}\,\text{kg}$.
- Wrong options computed correctly: $0{,}06\,\text{kg/m}^3$ is about 20 times smaller than $1{,}29\,\text{kg/m}^3$; $5{,}6\,\text{kg/m}^3$ is about 4 times larger; $1{,}8\cdot10^{5}\,\text{kg}$ for a room of water.
- The option 10^5 (water in place of air) is a real, nameable confusion and its feedback names it.
- Context (a classroom) is recognisable for a 17-year-old; the lattice of assumptions is defensible, and the density of air is from MAFY with the temperature remark.
- The solution has the seven steps, with the symbolic $m = \rho A h$ before numbers.
- Options and feedback fit 360 px.
