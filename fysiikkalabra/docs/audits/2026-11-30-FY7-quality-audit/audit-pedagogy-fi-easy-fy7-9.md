VERDICT: PASS
CONTENT-HASH: 32f374343d0b2f9a

## Blocking
(none)

## Polish
1. Major (see Scores): lesson.md, "Wienin siirtymälaki" and "Muuttuvat kentät" — the words that are hard for an S2 student are used without a first-time gloss: "absoluuttinen lämpötila" (it first appears bare in the prediction prompt "Kappaleen absoluuttinen lämpötila nostetaan…", and is explained only as "lisäämällä $273{,}15\,\text{K}$"), "indusoi", "kohtisuorassa", "kiihtyvässä liikkeessä", "jatkuva spektri", "kääntäen verrannollinen", "ionisoiva". Fix: one short gloss at the first use, for example "absoluuttinen lämpötila eli kelvinasteikon lämpötila, jonka nollakohta on kaikkein kylmin mahdollinen lämpötila"; "spektri on jatkuva eli siinä on kaikkia aallonpituuksia ilman aukkoja".
2. lesson.md, "Lähteenä kiihtyvässä liikkeessä oleva varaus" — one paragraph holds two ideas (the source of radiation, and transmitter and receiver antennas) in nine sentences. Fix: split it at "Lähettimen antennissa".
3. inquiry.json, johtopaatos prompt — four questions in one prompt ("Miten… Mitä huomaat… Millä… Miksi…"). Fix: number them 1–4 so the criteria match.
4. inquiry.json, feedback with ":" division inside aligned blocks (virhe, siirto hint 3, tarkistus-2) — an aligned row starts with ": 1173 K", so the row begins with an operator. This is the same as the Finnish original, but an S2 student cannot see the division. Fix: use a fraction.
5. Same residue as the English audit: the simulation experiment intro "Aallonpituusalue on lyhyet aallonpituudet." is stiff. Fix: "Pidä aallonpituusalueena lyhyet aallonpituudet."

## Checked
- Tasks, options, hints, mistake values (1192.59, 1.07208), model answers and criteria match the other versions; same numbers (966/483/9659 nm, 2.47 µm, 1173 K).
- Sentences are short, there is one idea per sentence in most places, and the example stages are identical to the Finnish ones.
- The glossary terms (sähkömagneettinen säteily, spektri, aallonpituus, mustan kappaleen säteily, Wienin siirtymälaki) are used consistently.
- The case after number+unit is right ($800\,\text{K}$:n, $9{,}7\,\mu\text{m}$:n, $2430\,{}^\circ\text{C}$:n).
- The predictions can be refuted and are gated; the options are misconception-based.
- Not examined: `meta.json` key_concepts (the packet does not carry them), the captures, and whether `check_i18n.py` passes.

## Scores
- 2 Learning path and activities: 4 — the same design as the Finnish version; the 4-part conclusion prompt is heavy for S2.
- 3 Lesson form: 4 — staged, with short sentences; one overlong paragraph.
- 4 Exercises and checks: 4 — same feedback as the Finnish version.
- 5 Language (S2, NOTES.md §12): 3 — short and concrete, but the advanced terms are not glossed at first use.
- 6 Phone use: 4 — not separately examined; the layout is shared with the Finnish version.

Findings: Critical 0, Major 1 (no first-use glosses), Minor 4.
