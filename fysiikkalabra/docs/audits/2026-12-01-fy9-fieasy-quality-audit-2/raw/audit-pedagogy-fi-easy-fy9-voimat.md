VERDICT: PASS
CONTENT-HASH: 85343cad525f8a4a
(audit, not a gate; hash is `units.py hash fy9-voimat --lang fi-easy`; `practice.py hash` printed the empty-input hash e3b0c44298fc1c14 without arguments)

Scope: the packet's unit.md, unit.json, inquiry.json, teacher.md, Sovella tasks.json and solutions.md (full audit; captures not opened). Language was judged against NOTES.md §12.

## Critical
None.

## Major
- unit.md:123: "lähtökitka, eli täysin kehittynyt lepokitka" explains one abstract term with another. The key_concepts entry "lepokitka" never mentions lähtökitka. Add a plain explanation: the biggest static friction before the body starts to slide.
- unit.md:106: "(dynamiikan peruslaki)" is unexplained jargon in a fi-easy page. Either drop it or say "toinen laki kertoo, miten voima muuttaa liikettä".
- unit.md:~128: "Joskus pintaa vastaan kohtisuorassa vaikuttavat vain paino ja tukivoima." is a fragment lead-in and hard to parse. A student does not know what "Joskus" refers to. Write "Jos kohtisuorassa suunnassa on vain paino ja tukivoima, niin N = mg cos α."
- Workload and level (tasks.json, whole set). Eight tasks and 131 points sit on a 75-minute lesson that also has the exit ticket and the Tutki and Ennusta parts. s5 (experiment critique and design), s7 (v² model, terminal velocity from a graph) and s3 (graph, fit, rolling-resistance coefficient) are matriculation-exam level. For fi-easy they need a visible "choose 2–3" route or an easier first part. teacher.md does suggest slower and faster paths, but tasks.json does not mark which tasks are core.
- tasks.json:437 (s3 d) and s4 (text): "vierimisvastus", "vierimisvastuksen kerroin" and "vetävä pyörä" appear with no explanation at first use. s4 says "Auto on etuvetoinen: moottori pyörittää vain etupyöriä", which is good. The same treatment is missing for vierimisvastus. The unit.md Kertaa section also says nothing about it.

## Minor
- tasks.json:96 (s1 c): "Luiskan kaltevuuskulma voisi olla suurempi." is a short, vague sentence between two questions. The task text should say "Kuinka suuri luiskan kulman pitäisi vähintään olla, jotta ... ?" first. Several sentences in the question have two jobs.
- tasks.json s3 text: "Vaunun ja anturin yhteistä massaa ei tiedetä." is fine. The a-part "Sovita pisteisiin malli" does not say what kind of model (a straight line). That is OK for transfer, but a fi-easy student may need the word "suora" in a hint.
- unit.md key_concepts: "tukivoima" says "Pinnan voima kappaleeseen. Se on kohtisuorassa pintaa vastaan." The first sentence is a fragment. "voimakuvio" begins "Kuva, jossa on ..." (fragment lead-in, also a definition-by-form). Prefer full sentences: "Voimakuvio on kuva, jossa ...". "rajanopeus" is good.
- unit.md:92: "Kun auto kiihdyttää, vetoaisa vetää kärryä eteenpäin enemmän kuin vierimisvastus jarruttaa sitä." "vetoaisa" and "vierimisvastus" are new words.
- inquiry.json: many feedback sentences are 25–35 words with the Kertaa link attached (e.g. lt-1, lt-2, lt-6). The link could be a separate line. "kohdistuu eli osuu" (lt-2) gives a weak gloss.
- teacher.md "Arviointi": "$131$ pistettä", "osa II/III" are exam terms; fine for teachers.
- Strengths worth keeping: concrete everyday contexts (boat ramp, snowmobile, phone on a book, lift scale); parts rise in demand (draw, calculate, evaluate); the rubric uses shared criteria; common mistakes are real misconceptions (liikkeen voima, N = mg, T = m₂g, μ₀N as the value); solutions put the force diagram before the equations; Kertaa links; the opening paradox is answered in unit.md and later reused in s4.

## Scores (1–5)
- Learning path and prerequisite alignment: 4. The six diagnostic items map to chapters, and the order is hook, test, explore, theory, apply.
- Activity fit and reasoning quality: 4. The activities are authentic and the distractors are misconception-based. The Tutki graph is not checked here.
- Lesson form and phone usability: 4. The text is short; figures are not judged without captures.
- Exercise levels, rubric fairness, solutions: 4. The rubrics are specific. The solutions teach, but the set is heavy (see Major).
- Selkeä suomi (NOTES §12): 3.5. Most sentences are short and concrete. Remaining problems: unexplained terms (lähtökitka, dynamiikan peruslaki, vierimisvastus, vetoaisa), fragment lead-ins in key_concepts, a few feedback sentences over 25 words, and "Joskus ..." in the theory text.
- key_concepts clarity: 3.5. Five terms; the definitions are accurate but terse, and the fragment openings and the missing lähtökitka and vierimisvastus weaken them.
