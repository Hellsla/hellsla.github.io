# FY9:n rutiinit: yhdeksän pohjan korjaukset (NYT → UUSI)

Opettajan hyväksyttäväksi. Mitään ei ole vielä hyväksytty. Haara `claude/rutiinikorjaukset-1` jatkaa jo yhdistetystä yhteisjunasta #1946. Kaikki muutokset ovat kolmella kielellä (suomi, englanti, helppo suomi).

Kopioituva vastaus tarkoittaa tässä tehtävää, jossa väärä tapa antaa oikeaksi kelpaavan luvun: hyväksyntä on ±2 %.

## 1. Doppler (`fy9-r-doppler`)

**Vika:** hitailla nopeuksilla liikkuvan lähteen ja liikkuvan havaitsijan kaavat antavat lähes saman luvun, joten väärä kaava kelpasi.

| | NYT | UUSI |
|---|---|---|
| Tilanteet, lähde liikkuu | ambulanssi, juna | suurnopeusjuna, kilpa-auto |
| Tilanteet, havaitsija liikkuu | autoilija, mopoilija | mikrofoni suurnopeusjunan katolla, mikrofoni kilpa-auton katolla |
| Nopeus | 10–40 m/s | 78,0–90,0 m/s |
| Väärän kaavan ero oikeasta | osalla alle 2 % | vähintään 5,1 % |

**Uudet virhepalautteet** (suomeksi):
- Lähde lähestyy: "Tämä on liikkuvan havaitsijan kaava. Tässä lähde liikkuu, joten lähteen nopeus kuuluu nimittäjään: v − v_L."
- Lähde loittonee: sama, "v + v_L".
- Havaitsija lähestyy: "Tämä on liikkuvan lähteen kaava. Tässä havaitsija liikkuu, joten havaitsijan nopeus kuuluu osoittajaan: v + v_H."

**Muuttuneet lauseet:** "joten hän kohtaa" → "joten se kohtaa"; "Lähestyvä havaitsija kuulee korkeamman äänen." → "Lähestyvä mikrofoni havaitsee korkeamman äänen."
Helpon suomen kysymys: "Laske taajuus, jonka mikrofoni havaitsee."

## 2. Coulombin laki (`fy9-r-coulomb`)

**Vika:** varaukset olivat niin suuria, ettei tavallinen esine voi kantaa niitä ilmassa: kipinä purkaisi varauksen.

| Tilanne | NYT | UUSI |
|---|---|---|
| pallot | 0,1–0,5 µC | 0,0200–0,0600 µC |
| laatat | 0,2–0,8 µC, etäisyys 10–30 cm | 0,0500–0,200 µC, 20–40 cm |
| muovi | 10–50 nC | 5,00–20,0 nC |
| hiukset | 20–60 nC, 3–10 cm | 5,00–20,0 nC, 5–10 cm |
| vaunut | 1–5 µC, 0,5–1,5 m | 0,200–1,00 µC, 0,500–0,950 m |
| ilmassa | 2–8 µC, 1–3 m; "metallikuulaa" | 0,200–0,600 µC, 0,500–0,950 m; "onttoa metallipalloa" |

## 3. Taulukon seitsemän muuta pohjaa

| Pohja | NYT | UUSI |
|---|---|---|
| keskiarvo, otsikko | "Toistettujen mittausten keskiarvo" | "Mittaustulosten keskiarvo" |
| keskiarvo, pituus | saman kirjan, kynän tai pöydän pituus neljä kertaa; lukemat erosivat epäuskottavan paljon | "Mittaat neljän kirjan pituudet" (18,0–29,9 cm), "neljän lyijykynän" (10,0–17,5 cm), "neljän pöydän" (100–180 cm) |
| keskiarvo, massa | sama peruna, omena tai muna neljä kertaa | "Punnitset neljä perunaa yksitellen" (100–180 g), "neljä omenaa" (120–220 g), "neljä kananmunaa" (52,0–69,9 g) |
| keskiarvo, periaaterivi (pituus ja massa) | "Toistettujen mittausten paras arvio on keskiarvo: …" | "Keskiarvo kuvaa mittaustulosten tyypillistä arvoa: …" |
| keskiarvo, uusi virhepalaute | – | "Tämä on vain ensimmäinen mittaustulos. Laske kaikki neljä tulosta yhteen ja jaa summa neljällä." |
| jaksonaika, keinu | kymmenen jakson aika 30–45 s | 25,0–32,0 s |
| jousienergia, dynamometri | venymä 0,05–0,3 m / 5–30 cm | 0,0200–0,100 m / 2,00–10,0 cm |
| työ, laatikko | matka 20–95 cm | 20,0–45,0 cm |
| nollakorjaus | "jauhopussi" | "suklaalevy" |
| teho | "Pieni sähkömoottori" | "Sähkömoottori" |
| potentiaalienergia, järkevyys | "Pienen esineen energia on joulen kokoluokkaa." | "Näillä korkeuksilla pienen esineen potentiaalienergia on alle 20 J." |

**Huomaa keskiarvosta:** ensimmäinen versio vain kavensi saman esineen lukemien hajontaa. Fysiikan katselmointi hylkäsi sen,
koska silloin yksittäisen lukeman kopiointi olisi kelvannut aina. Siksi tehtävät mittaavat nyt neljää eri esinettä.
