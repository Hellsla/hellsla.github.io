VERDICT: FAIL
CONTENT-HASH: 80a779f1f0a00304

(First 16 characters of sha256 of jaksot/transatlantic/jakso.json; reviews.py hash does not resolve this page.)

## Blocking
- [Major] for-teachers intro and column "You need" — "The table adds what you need", but every project page already has "What you need", and the table is shorter than those lists: C3 has no controller or timer, C1 no obstacles, A3 no angle scale. — A teacher preparing from the table could arrive without essential items. — Replace the second sentence with "The table sums up the main equipment and gives a fallback; the full list is under What you need on each project page." and write C3 as "A ground robot with two driven wheels and a controller, ...".

## Polish
- [Minor] A1 — "Another temperature sensor" follows "a thermometer", and "thermometer for liquids" hides that the page asks for one per cup — Fallback: "A temperature sensor made for use in liquids"; consider "thermometers".
- [Minor] B3 — the fallback has no condition, and the project page offers card, straws and sticks as normal materials — "If nothing can be printed: frames of card, straws or sticks". "a plate" → "a flat loading plate".
- [Minor] B1, D1 — "you" means the teacher in the intro but the students in "your own measurement/data" — "the team's own".
- [Minor] box-closed-390/1280 — the box's bottom rule sits tight against "Related pages" — add the normal space above the heading, in the shared style.
- [Minor] for science: B2 names a Raspberry Pi 5 as sufficient; the draft marked the data portal on it as unchecked — verify, or write "A computer with a browser".

## Checked
- box-closed-390, box-closed-1280, box-open-390, box-open-1280 (all four opened).
- No clipping or overflow; the table stacks cleanly on a phone; 0.1 hPa renders; hierarchy and contrast are good.
- Text compared with the A1–D3 project texts in jakso.json; no direct contradiction found, including the no-drone line.
- Not checked: 360 px, focus state, screen-reader output.

## Scores
illustrations n/a · typography 5 · English 4 (the page is English) · accessibility 4

## Delta 2
VERDICT: PASS
CONTENT-HASH: 6520338a33f939cc

### Blocking
- None. The earlier Major is resolved: the intro now says the full list is under "What you need" and the table sums up the main equipment; C1 has obstacles, A3 an angle scale, C3 a controller and a timer. Nothing new that blocks.

### Polish
- [Minor] box-closed-390/1280 (still open) — the box's bottom rule sits close to "Related pages" — add the usual space above the heading in the shared style.
- [Minor] B1, D1 (still open) — "you" means the teacher in the intro but "the team's own" is used only in part of the table; no ambiguity remains that changes meaning, optional.

### Checked
- box-closed-390, box-closed-1280, box-open-390, box-open-1280 (all opened; newer than jakso.json). No clipping or overflow; table stacks on a phone; 0.1 hPa renders.
- Earlier polish on A1 fallback, B3 condition and plate wording, and B2 computer is resolved.
- Table compared with the "What you need" lists of the 12 projects; no contradiction. Not checked: 360 px, focus, screen reader.

### Scores
illustrations n/a · typography 5 · English 4 · accessibility 4

## Teacher guide
FAIL (editorial review of README.md; Markdown, no captures)

### Blocking
- [Major] README.md "For every project", bullet 1: it says the student page gives the question, steps and safety box and that "This guide adds only the tools and a fallback". The project pages already list everything under "What you need" (as laatikon-teksti.md says), and the guide's "You need" column is only a summary. A teacher could prepare from the table and miss items. Fix: "Each project page gives the research question, the steps, a safety box and the full list under “What you need”. This guide sums up the main equipment, gives a fallback and adds notes for the teacher."

### Polish
- [Minor] "For every project": "group" here, "team" in the box and in the table's "the team’s own". Use "team" throughout (also under Notes and Open 3).
- [Minor] Notes, A1: "see Open 1" reads oddly; write "see open question 1 below". The legend's "**Open**" mark is otherwise unused.
- [Minor] Notes: "An LDR’s resistance" uses an undefined abbreviation; write "A light-dependent resistor’s resistance".
- [Minor] "Sensor note": the [check] marks also cover the data portal and the kits, not only sensors. Retitle "Unverified claims".
- [Minor] "For every project", bullet 2: "the program template" is not a name found in the project texts; write "the set-up and the program", as the box does.

### Checked
- README.md read in full against laatikon-teksti.md: the twelve "You need" and "Fallback" cells agree; no-drone line consistent. British English is otherwise clear; the Finnish final section is understandable.
- "What you need" confirmed present in jaksot/transatlantic/jakso.json. Physics and technical claims not judged.

## Teacher guide, Delta 2
PASS (editorial delta of README.md; box A2 cell checked in captures)

### Blocking
- None. The Major is resolved: “For every project” now says each project page has the full list under “What you need” and the guide sums up the main equipment. The box's new A2 wording, “a fan and a driver for it”, shows correctly in box-open-390.png and box-open-1280.png, with no clipping or overflow.

### Polish
- [Minor] README.md: “group” and “team” are still mixed (fourth bullet of “For every project”, the B1 cell, the B2 note, open question 3) — use “team”; a change in the B1 cell belongs in the box too.
- [Minor] README.md “Laatikko sivulla”: “tekstiä ja ulkoasua ei ole” can read as “there is no text”, and the closing sentence says the box text is newer than the guide’s table, though the two tables now agree — write “tekstiä ja ulkoasua ei ole vielä hyväksytty” and delete that sentence.

### Checked
- README.md read; its table compared by script with laatikon-teksti.md (all 12 rows agree).
- box-open-390.png and box-open-1280.png opened. The earlier Minors on open question 1, the LDR wording, “Unverified claims” and “program template” are fixed.
