VERDICT: PASS
CONTENT-HASH: 285332b7d71bd88f

## Blocking

## Polish
- content/fi-easy/FY6/fy6-10/inquiry.json (koe-2 conclusion `model`): carried from the previous report. With two positive charges the lines do not end on a charge but run off the screen. Adding "kun toinen varaus oli negatiivinen" before "Ne päättyivät negatiiviseen varaukseen" would match what the student sees in both cases. Optional.

## Checked
- inquiry.json:115: the only change is the `pending` gate text, which now names the stage "Teoria" instead of "Teoriatiivistelmä". This matches the stage name in the house rules (Lesson page 5). It has no physics, numbers or symbols.
- The gate still points to `reveal.after: "teoria-osa"` (the id is at inquiry.json:262), so feedback still opens only after the student has seen the theory. The prompt, options and feedback of the wall-balloon (influenssi) item did not change.
- The rest of the lesson is as I passed it at 7f2c383f6f416450. Hash 285332b7d71bd88f at the start and at the end.
