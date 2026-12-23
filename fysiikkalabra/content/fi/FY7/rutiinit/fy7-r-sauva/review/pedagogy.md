VERDICT: PASS
CONTENT-HASH: a7e10e1df4a1578c

## Blocking

## Polish
- `assets/pics/fy7/fy7-rutiini-sauva.png`: NYT: unlabelled blue, brown and red arrows and an electron (meaning by colour alone; alt omits the forces) -> UUSI: remove the force/E arrows and electron, label v, B, l.
- `content/fi/.../fy7-r-sauva.json` (also fi-easy) jannite tilanne. NYT: "kohtisuorassa ${{B}}\,\text{T}$:n magneettikenttää vastaan" -> UUSI: "kohtisuoraan ${{B}}\,\text{T}$:n magneettikenttää vastaan"
- Same text: the rod's perpendicularity is only in the picture. NYT: "pitkä sauva liikkuu kiskoilla nopeudella" -> UUSI: "pitkä, kiskoja vastaan kohtisuora sauva liukuu kiskoja pitkin nopeudella" (en: "A rod ... long, perpendicular to the rails, slides along them").
- ratkaisu step 7 (all languages) is no real check, and "pieni" is doubtful at 9,5 V. NYT: "Jännite on pieni, mutta se kasvaa suoraan verrannollisesti nopeuteen." -> UUSI: "Yksiköt sopivat: m/s · T · m = V. Nopeuden kaksinkertaistuessa jännitekin kaksinkertaistuu." (nopeus: "V/(T·m) = m/s").
- fi-easy kuva_alt. NYT: "Oikea viiva näyttää kiskojen välin." -> UUSI: "Oikealla oleva viiva näyttää kiskojen välin."

## Checked
- Read in full: template JSON, fi, en and fi-easy texts, picture, docs/rutiinit.md.
- All 600 packet rows checked in code (not by eye): answers and cm-mistake values, 0 mismatches.
- All 8 template tests (jannite 1-4, nopeus 1-4) computed; all agree.
- Page at 390 px: both variants with solution open (fi, fi-easy); en both variants captured, nopeus inspected.
- Not exercised: correct-answer and cm-mistake feedback states, 1280 px.
