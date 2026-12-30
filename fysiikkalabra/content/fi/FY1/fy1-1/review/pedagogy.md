VERDICT: PASS
CONTENT-HASH: 55b9cc58064873a4

## Blocking

## Polish
- inquiry.json:97 — "Neljä suuruusluokkaa on vasta Neptunuksen radan ja lähimmän tähden etäisyyden luokkaa" is garbled — "Neljä suuruusluokkaa on vasta ero Neptunuksen radan koon ja lähimmän tähden etäisyyden välillä, ja Linnunrata on vielä paljon suurempi."
- inquiry.json:58 — "suuruusluokkaa suurempi" is used before the theory explains it — add "Yksi suuruusluokka tarkoittaa kymmenkertaista kokoa." (fi-easy already does).
- inquiry.json:506 — "se on eksponenttien erotus ylhäällä" is unclear — "ja sen eksponentti on eksponenttien erotus: $10^{8-3} = 10^{5}$."
- inquiry.json:18 — the hook gives the proton's size, so prediction 1 can be calculated instead of predicted — use another smallest size in the hook.
- inquiry.json:544 — the prompt does not ask about "ero 5" or rounded sizes (line 546) — word the criteria to what is asked.

## Checked
- Texts (lesson.md, inquiry.json, exit-ticket.json) are unchanged since the last PASS (git diff from 8b537b012a); not re-read in full, so the earlier Polish items stand.
- Changed simulation pictures viewed in the preview: lead nucleus, DNA, blue whale, Large Magellanic Cloud (390 px, whale and Cloud also 1280 px): recognisable, labels and sizes legible.
- The change is drawing only: no readout, control or experiment value changes, so predictions, experiments and feedback are unaffected; inquiry and layout tests pass.
