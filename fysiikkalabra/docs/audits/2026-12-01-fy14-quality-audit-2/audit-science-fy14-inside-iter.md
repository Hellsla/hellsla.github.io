VERDICT: PASS
CONTENT-HASH: b9cbdd3f17e14056

## Blocking
Ei yhtään (ei Critical- eikä Major-havaintoja).

## Polish
- **Minor (B), unit.md "The parts of the machine".** "make the field that runs around the ring (up to $11.8\ \text{T}$)": $11.8\ \text{T}$ on kelan johtimen huippukenttä, plasman kohdalla kenttä on noin $5.3\ \text{T}$. Lukija voi luulla plasman kentäksi $11.8\ \text{T}$. Korjaus: "(up to $11.8\ \text{T}$ at the coils)".
- **Minor, inquiry.json `tritium` solution.** Given-rivillä on $5.00 \cdot 10^{8}\ \text{W}$ (kolme merkitsevää numeroa), mutta vastauksessa perustellaan kahta merkitsevää numeroa sillä, että teho on pyöristetty suunnitteluarvo; `answer` on $0.355$. Korjaus: kirjoita $5.0 \cdot 10^{8}\ \text{W}$ (myös Substitution-rivillä), jolloin rivit ja perustelu ovat yhtäpitäviä.
- **Minor, unit.md Worked example, Reasonableness.** "$Q = 10$ is far above JET's $0.67$, which is why ITER is so much larger" ei ole tarkistus vaan väite, eikä siinä ole mekanismia. Korjaus: "ITER is larger because a larger plasma keeps its heat longer" tai lauseen poisto.
- **Minor, pred-gain, vaihtoehto "No".** Annetuista luvuista ($170$ vs. $110\text{–}620\ \text{MW}$) "No" ei seuraa suoraan. Päättely nojaa siihen, että turbiinit tuottaisivat vain pulssin aikana, ja tämä sanotaan vain break-even-vaihtoehdon palautteessa. Korjaus: lisää oikean vaihtoehdon palautteeseen "averaged over a day".
- **Minor, lessons/units/fy14-inside-iter/figures.py moduulin docstring.** Docstringissä lukee "more than 300 MW", mutta kuva ja funktio käyttävät arvoja $110$ ja $620\ \text{MW}$. Opiskelija ei näe tätä tekstiä. Korjaus: päivitä docstring.
- **Havainto.** Paketin `sovella/tasks.json` puuttuu, joten Sovella-tehtäväsarjaa ei ollut arvioitavana. Arvioin yksikön tekstit.

## Checked
Laskin kaiken uudelleen yhdellä skriptillä NISTin atomimassoista:
- D–T $17.59\ \text{MeV}$ ($\alpha$ $3.54$, n $14.05$) ja $^{6}\text{Li}+\text{n}$ $4.78\ \text{MeV}$
- $Q = 10$, $P_\alpha = 99.4\ \text{MW}$, $\alpha$-lämmityksen osuus $2/3$, JET $0.667$ ja sen distraktorit $1.5$, $-8$ ja $40$
- tritium: $N = 7.093\cdot10^{22}$, $m = 0.355\ \text{g}$, virhearvot $0.000888$ ja $0.237$, $2\cdot10^{23}$ atomia grammassa, $200\ \text{GJ}$, noin $2800$ pulssia kilogrammaa kohti (teacher.md)
- tehopylväskuva: mittakaava $0.508\ \text{px/MW}$, kaikki pylväät ($50$, $500$, $100$/$400$, $110$, $620$) oikein mittakaavassa

Kaikki vastaavat yksikön lukuja. Tarkistin lisäksi kunkin choice-tehtävän ainoan oikean vaihtoehdon ja jokaisen palautteen fysiikan, explain-mallivastaukset ja kriteerit, momenttiperustelun ($1/5$ $\alpha$:lle), "burning plasma" -määritelmän, ignition- ja engineering breakeven -erottelun sekä explorerin datan (`iter.json`) tekstiä vasten: luvut ovat yhtäpitäviä. Hash $b9cbdd3f17e14056$ oli sama alussa ja lopussa.

## Scores
- 1 Physics and mathematical correctness: **4**. Kaikki luvut ja mallit ovat oikein. Yksi pieni puuttuva ehto (TF-kentän sijainti) ja yksi merkitsevien numeroiden epäjohdonmukaisuus.
- 6 Experimental reasoning (fysiikka, mallit ja epävarmuus): **4**. Lähteet ja tarkistuspäivät on merkitty, suunnitteluarvot erotetaan mitatuista (JET 1997), eikä mitään esitetä keksittynä mittausdatana. Epävarmuutta ei käsitellä, mutta aihe ei sitä juuri vaadi.
