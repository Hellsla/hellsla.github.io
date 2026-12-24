# Ehdotukset ennen aloitusta: TSC 98.11→ ja FY14 97.7→ (2026-12-21)

Vain docs, PR #1680. Mitään sivua, sisältöä tai skriptiä ei muutettu. Nämä ovat **ehdotuksia**: mikään ei ala ennen opettajan sanaa, eikä mikään uusi opiskelijanäkyvä teksti tai kuva etene ilman hyväksyntää (CLAUDE.md sääntö 5).

| ehdotus | tiedosto | mitä |
|---|---|---|
| A | `tsc-98-ehdotus.md` | TSC 98.12–98.18: PR-jako, järjestys, koko, päätökset |
| B | `fy14-97-ehdotus.md` | FY14 97.7→: PR-jako, järjestys, yksi tekijä kerrallaan, rajat |

## Tilanne, josta ehdotukset lähtevät (luettu `main` 2026-12-21)

- **TSC:** 98.0–98.3d, 98.5, 98.6, 98.7, 98.8, 98.9, 98.10 tehty. 98.11 (Book Club) on työn alla (luonnos-PR #1679, varattu), joten se ei kuulu tähän ehdotukseen. 98.4 odottaa opettajan Ahjo-laitelistaa. Ehdotus koskee siis 98.12–98.18.
- **FY14:** 97.1–97.6 tehty (inventaario, esitietokartta, kurssisivu, kerrat 1–4, kerrat 5–8, Fotoni). Jäljellä brief-osiot 5 (projekti), 6 (punainen lanka), 7–8 (ranska, CLIL), 10–11 (fysiikka, lähteet), 12 (arviointi), 13 (käyttöliittymä), 15–16 (arviointi, loppuraportti).
- **Numerointi:** `tyojono.md` käyttää FY14:lle kahta eri numeroaihiota (rivin 97 alkuperäinen luettelo ja 97.1-inventaarion §4), ja ne ovat ajautuneet erilleen toteutuneesta (97.4–97.6 tehtiin eri sisällöllä kuin kumpikaan ehdotti). Ehdotus B antaa jäljellä oleville kohdille uudet numerot 97.7–97.14; koordinaattori päivittää jonon, jos ehdotus hyväksytään.

## Yhteiset periaatteet (molemmille)

1. Sama kurssi peräkkäin, **yksi tekijä kerrallaan** (`jaksot/transatlantic/` ja `FY14`). Jaetut tiedostot (`scripts/`, `templates/`, `site.css`, `local-courses.json`, `lang/`) omina PR:inään yksin ja ensin.
2. Pelkät docs-PR:t (raportit, arvioinnin työversio) saavat kulkea rinnalla, koska ne eivät muuta sivua (CLAUDE.md sääntö 4, docs-poikkeus).
3. Koko: S ≈ yksi lyhyt sessio, M ≈ 1–2, L ≈ 3–4 (sessio = yksi Sonnet-tekijä, yksi PR, kolme katselmointia). Arviot ovat karkeita.
4. Jokainen PR kirjaa uudet opiskelijanäkyvät tekstit sanatarkasti kuvaukseensa, jotta koordinaattori saa B-hyväksynnän niille.

## Päätökset, jotka ehdotukset tarvitsevat opettajalta (tärkeimmät kolme; täysi lista tiedostoissa)

1. **TSC: englannin kirjoitusasu** (nyt brittiläinen): vaihdetaanko amerikkalaiseen? Päätös ratkaisee, ajetaanko CLIL-PR vasta lopuksi (suositus) ja koskeeko se kaikkia tiedostoja.
2. **TSC: Summit ja lehti:** kahdeksanosainen pitch (30 s per osa), valinnaiset tunnustukset ja lehden osastot (5–6, ei kymmentä) sekä uusi pitch-kuva.
3. **FY14: projekti ja arviointi:** kuka katselmoi ranskan, kuinka monta tutkimusaihetta ja ryhmää 30 hengelle, ja mihin projektin sivut sijoitetaan (uudet yksiköt vai sivu).
