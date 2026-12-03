VERDICT: PASS (with Major §12 findings; no Critical)
Unit hash audited: 80035050b94d69e0 (fi-easy, current main). Counts: Critical 0, Major 3, Minor 6.

## Findings

### Major
1. **[Major] unit.md `### Kaksi kappaletta ja mittausaineisto` + tasks s6 (text) — "toisen asteen polynomi" unexplained (visual finding VERIFIED).** Quote: "Mittauspisteisiin sovitetaan suora tai toisen asteen polynomi $x = A\,t^2 + B\,t + C$." Also s6: "sovitti kaikkiin yhteentoista pisteeseen toisen asteen polynomin". The formula shows the shape, but neither "polynomi" nor "sovittaa" is glossed anywhere (NOTES §12 rule 3). Fix: "Mittauspisteisiin sovitetaan eli piirretään niiden kautta kulkeva malli: suora tai paraabeli. Paraabelin yhtälö on toisen asteen polynomi $x = At^2 + Bt + C$, jossa $t$ on toisessa potenssissa."
2. **[Major] unit.md `## Ydinajatus` ¶2 — "Alaspäin / Ylöspäin" are fragment lead-ins with an unexplained metaphor.** Quote: "Kuvaajasta toiseen siirrytään kahdella tavalla. Alaspäin: kuvaajan kulmakerroin ... Ylöspäin: kuvaajan ja aika-akselin välinen pinta-ala ...". An S2 reader cannot tell what "alaspäin" refers to (down a list of graphs x→v→a). Fix: "Kun siirrytään kuvaajasta $(t,x)$ kuvaajaan $(t,v)$ ja siitä kuvaajaan $(t,a)$, käytetään kulmakerrointa. Kun siirrytään toiseen suuntaan, käytetään pinta-alaa." (teacher.md repeats "alaspäin/ylöspäin" and the pysähdy question depends on it.)
3. **[Major] Several terms are used without a gloss.** Not all are in the key concepts. Quotes: "hetkellinen nopeus on tangentin kulmakerroin" (hetkellinen); "alue on puolisuunnikas"; "Hidastuvuus on $6{,}5\,\text{m/s}^2$" (jarrutus, solution too); "Keskivauhti ... keskinopeus" (s7 d, keskinopeus-choice: vauhti vs nopeus never contrasted; "vauhti" first used in the kiihtyvyys key concept); s4/s5/s6 "epävarmuus", "systemaattinen virhe", "mittakaava"; solutions s1 "Negatiivinen diskriminantti". Fix, one clause each: "hetkellinen nopeus eli nopeus juuri tällä hetkellä"; "puolisuunnikas eli nelikulmio, jossa kaksi sivua on yhdensuuntaiset"; "hidastuvuus eli jarrutuksen kiihtyvyyden suuruus"; "vauhti on nopeuden suuruus ilman suuntaa"; "epävarmuus eli kuinka paljon mittaus voi erota todellisesta arvosta"; "diskriminantti eli neliöjuuren alla oleva luku".

### Minor
4. unit.md `## Yleisiä virheitä`: "**Yksiköt sekaisin.**" is a fragment lead-in (others are full statements). Fix: "**Yksiköt ovat sekaisin.**" or "**Yksiköitä ei muunneta ennen laskua.**".
5. Key concepts (render checked, 390 and 1280 px): 5 concepts, each ≤25 words, plain; good. Gaps: "Kiihtyvyys ... vauhti kasvaa" uses unexplained "vauhti"; at 390 px "$(t,x)$-" breaks before "kuvaajan" (hyphen after formula). Add "vauhti eli nopeuden suuruus".
6. Sentence length: no sentence over 25 words in unit.md, inquiry, tasks (checked by script after stripping formulas); only unit.json description (30 words, not student-facing). Pass.
7. Tasks s7 (Kärry radalla), s8 (kaksi kulkijaa) are close to textbook drill: no authentic source beyond a graph. Same as approved Finnish; Minor for NOTES §9 variety, not an S2 issue.
8. Intro of tasks.json: "Perustele, miksi valitset tietyn mallin" — "malli" not glossed; add "eli sopivan tavan kuvata liikettä".
9. Teacher.md is fine and concrete; "tunnistuskaavio" refers to a figure not in the S2 text; no action.

## §12 check on the real text
1 Same physics: answers and numbers consistent (hook 450 m, s1 17,5 m minimum gap rechecked). 2 Terms kept. 3 Mostly explained inline ("kohtaavat eli ovat samassa paikassa", "tangentti ... sivuaa eli koskettaa", "etumerkki eli plus- tai miinusmerkki"); exceptions above. 4 Concrete examples good (tram, runner, bus, elk). 5 Natural Finnish; "Siksi/Silloin" repetition is heavy but acceptable. 6 Clear instructions: tasks end with the question; "Vastaa metreinä" given. 7-8 Key concepts present, 5, rendered. 

## Scores (EDITORIAL_QUALITY_STANDARD)
2 Conceptual clarity 4 · 3 Pedagogical effectiveness 4 · 4 Exercise quality and variety 4 · 5 YO readiness 4 · 6 Experimental reasoning and data analysis 4 · S2 language (§12) 3,5

## Checked
Packet (unit.md, inquiry, teacher.md, 8 tasks with parts, solutions headings and common mistakes), key-concepts captures 390/1280, fi vs fi-easy wording and numbers for tasks.
