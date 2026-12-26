VERDICT: PASS
CONTENT-HASH: 5ef73e2510d66c4e

## Blocking
None.

## Polish
- inquiry.json, `rajapinnat`: the prompt asks which information in the table explains the shadow, but the correct option's second sentence (bone attenuates) is not in the table — for example "Which explanation fits the table best?". The option is right and agrees with the theory.

## Checked
- Basis: the packet's diff is empty (its base is already this hash), so the English changes were read from git against the pass of 9f9d02aacdad69a5 (de4a208ec1): one option in inquiry.json.
- The new option is right: 40 % reflected gives the bright line, but about 60 % passes, so the shadow also needs the attenuation in bone. The old wording ("only a little sound gets behind the bone") left that cause out.
- It agrees with its own feedback, the feedback of the speed option and the theory (lesson.md:34).
- Exactly one option is right: a higher speed only shifts the drawn depth, and the third option contradicts the table (40 % against 1 %).
- Hash the same at the start and the end.
