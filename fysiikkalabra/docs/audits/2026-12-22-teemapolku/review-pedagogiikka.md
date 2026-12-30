VERDICT: PASS (texts), with one condition for the page

Draft review, second round (no page or content hash). Checked: the updated tekstit.md and the new siirtokysymys-auki-390.png and sivu-fi-390.png. en and fi-easy were checked from tekstit.md only.

## Resolved
- Major 1: the marking now has observable criteria for c and for both halves of d, in all three languages.
- Major 2: model answer d applies the idea to the position graph, names what changes or passes, and is in two paragraphs.
- Minor 1 and 2: b is symbols first; fi-easy explains "tilavuusvirta".
- fi-easy intro sentence and the fi figure text equivalent are fixed.
- The 1280 px column is the existing practice and minikoe layout: withdrawn.

## Remaining
1. Condition before publication (would block a page): in siirtokysymys-auki-390.png the chain in model answer b is cut off at "5,0". The student cannot see the substitution, the -40 l term or the 60 l - 40 l = 20 l step without scrolling, if scrolling works at all. The text is right; do not split it by hand. The page (scripts/polku.py) must pass model answers through the shared calculation layout (scripts/mathlayout.py), so that long chains wrap into aligned rows, and check_layout.py must open this model answer at 360 px in all three languages. If the mock can use the same layout, regenerate the capture before the teacher sees it.
2. Polish, figures pipeline: the tick label 5 still sits against the dashed line; the figure labels are smaller and lighter than in the four task figures.
