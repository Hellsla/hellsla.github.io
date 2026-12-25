VERDICT: FAIL
CONTENT-HASH: b7c6c2771eb9a2f0

## Blocking
- [Major] inquiry.json "avoin-1" title, collapsed and open card at 360, 390 and 1280 px — the maths in the summary splits the title into three side-by-side columns ("Kuinka kauan kaava | v = g t | kelpaa ilmassa?"), and at 360 px "ilmassa?" is cut at the card edge — the question is hard to read on a phone — remove the maths from the title ("Kuinka kauan putoamiskaava kelpaa ilmassa?"; the prompt already names $v = g\\,t$), or wrap summary titles in one element in the template (shared change).

## Polish
- [Minor] avoin-1 model answer — "hetkellä 1,0 s 9,5 m/s" and "4,0 s 37,5 m/s" set two quantities side by side — "Hetkellä $1{,}0\\,\\text{s}$ pallon A nopeus on $9{,}5\\,\\text{m/s}$", likewise for B.

## Checked
- batch delta review: fig-1, 3–9, 13–16-390, fig-row-1280, sim-390, sim-t25/t50/t100-390 (coinciding curves both visible), stage-tutki-390, open-ennusta-1280; own renders of the avoin-1 card closed (360/390/1280) and open with model answer (390).
