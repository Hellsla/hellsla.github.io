# TSC (Transatlantic Space Camp): loppuluku opiskelijan silmin (2026-12-23)

Riippumaton luku `main`ista (`c430d1ad`). Vain raportti: sivuja tai sisältöä ei ole muutettu. **Luku on kesken.**

## Virheet

### Oppitunti 15, kuva 2: kuvan teksti on rikki

- Paikka: `jaksot/transatlantic/kuvat/l15-caption-parts.svg:18`
- NYT: `$\text{drop in }20\,<sarkain>ext{min}<sarkain>ext{ in K, axis starts at 0}$`
- UUSI: `$\text{drop in }20\,\text{min}\text{ in K, axis starts at 0}$`
- Miksi: `\t` on muuttunut sarkainmerkiksi, joten opiskelija näkee "drop in 20 extminextinK,axisstartsat0". Todettu piirtämällä kuva KaTeXilla.
