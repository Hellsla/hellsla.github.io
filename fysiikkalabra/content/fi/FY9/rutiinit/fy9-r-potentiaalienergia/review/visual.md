VERDICT: FAIL
CONTENT-HASH: 92aa4bb935a92abd

## Blocking
- [Major] fi-easy, kaikki variantit, Vastaus-riviä seuraava otsikko `**Onko järkevä?.**` — otsikossa on kysymysmerkin perässä piste, joten renderöitynä "Onko järkevä?." — näkyvä kirjoitusvirhe jokaisessa fi-easy-ratkaisussa (vain FY9-rutiineissa; muualla otsikko on `**Onko järkevä?**`) — poista piste: `**Onko järkevä?**`.

## Polish
- [Minor] fi/en ep-kj Järkevyys: "mikä sopii noin $m\,\text{kg}$ massan nostamiseen $h\,\text{m}$" on kehäpäätelmä ja kömpelö; tarkista esim. $E_\text{p}/h$ vs. $mg$.
- [Minor] ep-g-cm Järkevyys: "painovoiman tekemä työ putoamisessa" sekoittaa työn ja potentiaalienergian; sano "potentiaalienergia on".
- [Minor] Sijoitus-rivi ep-g-cm käyttää `aligned`-rivinvaihtoa inline-matematiikassa; tarkista renderöinti kapealla näytöllä (sivua ei vielä rakennettu).

## Checked
- Näkökulma: visuaali/toimitus (LaTeX, yksiköt, lukujen muotoilu, kolme kieltä, tilanne ensin / kysymys viimeiseksi, johdonmukaisuus). Sivua ei ole rakennettu (46.9), joten arvioitu lähdetekstistä ja paketista, ei renderöinnistä.
- Luettu content/fi, en ja fi-easy -tekstit kokonaan sekä katselmointipaketin yhteenvedot ja kontekstikohtaiset arvoalueet.
- kolme varianttia, g-arvo näytetään jokaisessa tilanteessa, `m/s^{2}`, grammat/senttimetrit: esitys selkeä; kontekstien alueet uskottavia (esim. vesisäiliö $200$–$900\,\text{kg}$).
- Hash alussa ja lopussa sama.
