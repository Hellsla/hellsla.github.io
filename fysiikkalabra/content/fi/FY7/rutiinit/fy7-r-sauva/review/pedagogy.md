VERDICT: PASS
CONTENT-HASH: 70f6953e53d2ac69

## Blocking

## Polish
- `content/fi/FY7/rutiinit/fy7-r-sauva.json:7` — NYT: "kohtisuorassa ${{B}}\,\text{T}$:n magneettikenttää vastaan" -> UUSI: "kohtisuoraan ${{B}}\,\text{T}$:n magneettikenttää vastaan"
- Same line (and en) — the picture marks l as the rail separation, and the rod is longer. NYT: "${{l}}\,\text{cm}$ pitkä sauva liikkuu kiskoilla" -> UUSI: "Kiskot ovat ${{l}}\,\text{cm}$:n päässä toisistaan. Niitä vastaan kohtisuora sauva liukuu kiskoja pitkin" (en: "The rails are ${{l}}\,\text{cm}$ apart. A rod perpendicular to them slides along them").
- `fy7-r-sauva.json:17` (fi, en) — no real reasonableness check, and "small" is doubtful near 9,5 V. NYT: "Jännite on pieni, mutta se kasvaa suoraan verrannollisesti nopeuteen." -> UUSI: "Yksiköt sopivat: m/s · T · m = V. Kun nopeus kaksinkertaistuu, jännitekin kaksinkertaistuu." (en: "The units agree: m/s · T · m = V. Doubling the speed doubles the voltage.")

## Checked
- Read: template JSON, fi and en texts, picture; the skill matches fy7-5 (e = vBl).
- Both variants are single-formula routine with one cm-to-m trap; its feedback names the error.
- Ranges and limits give sensible magnitudes.
- Solution steps can be followed; principle explained before the formula.
- Page not recaptured here (visual report is PASS for this hash); fi-easy not judged.
