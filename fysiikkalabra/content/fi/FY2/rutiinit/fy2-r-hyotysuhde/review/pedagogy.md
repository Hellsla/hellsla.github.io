VERDICT: PASS
CONTENT-HASH: dc655d2009ec5bf7

## Blocking
None.

## Polish
- fi-easy eta-haviot: "Häviöt ovat energia, josta ei ole hyötyä." reads better as "Häviöt ovat energiaa, josta ei ole hyötyä."
- fi-easy teho-haviot: "Laskit häviöiden osuuden." could be "Laskit häviötehon osuuden." as in Finnish.

## Checked
Delta re-review: read `git diff` of fi-easy in place in the solution steps against the Finnish. The HEAD copy gives the previous PASS hash, and in the working tree only the fi-easy file of this template differs. No new capture or full packet read.

The eta-teho principle now names the useful power and explains "hyötyteho" (closes the earlier polish note). Both feedback lines name the slip (losses instead of useful part) and say "osuus otetusta energiasta/tehosta" as in Finnish.
