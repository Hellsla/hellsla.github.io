VERDICT: FAIL
CONTENT-HASH: edfdafe9618b7ef6

## Blocking
- All variants, all languages: the variable named `a` (acceleration) collides with the answer placeholder `{{a}}`. templates/rutiini.js builds `Object.assign({}, nums, {a: answer, sn})`, so the answer overrides the acceleration: the situation and the Given, Substitution and Check steps show the final speed as the acceleration. This discloses the answer and makes the task wrong. Rename the variable (e.g. `kiih`) in the template and in the texts (situation and data steps), keeping `{{a}}` only for the answer.
- fi-easy ln-jarrutus situation (all contexts): "Vauhti hidastuu joka sekunti {a} m/s² verran" is a wrong unit (the speed drops each second by that many m/s). Write for example "Hidastuvuus on … m/s². Vauhti pienenee joka sekunti yhtä paljon."

## Polish
- ln-ms can give 40 m/s (144 km/h) for a car or motorbike; a lower cap for those contexts would be more natural.

## Checked
Situation, question, seven solution steps and error feedback in fi, en and fi-easy; ranges and sample rows of every variant. Also the placeholder filling in templates/rutiini.js and scripts/rutiini_sivu.py.
