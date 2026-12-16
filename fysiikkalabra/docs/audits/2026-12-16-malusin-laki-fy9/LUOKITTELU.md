# Malusin laki FY9:ssä: luokittelu (työjono 96, B 448, vaihe 1)

Tila: **ehdotus opettajalle; sisältöön ei ole koskettu.** Vaihe 2 (muutokset) alkaa vasta, kun opettaja on hyväksynyt tämän luokittelun.
Tehtävä (opettaja 2026-12-15): "Malusin laki ei ole oleellinen FY9:ssä, mutta se saa olla aineistotehtävässä." Laki poistetaan oppitekstistä ja tavallisista pankkitehtävistä; aineistotehtävässä se saa olla, jos se annetaan tehtävässä. FY7 (fy7-15) ei kuulu tähän.

Haku: `git grep -i malus` sekä `cos^2`/polarisaatio-haut kaikista FY9-tiedostoista (unit.md, pankki, rutiinit, sovella, harjoituskoe, koe, kurssisivu, kaavalistat). Rivinumerot ovat samat kielissä fi, en, fi-easy, ellei toisin mainita.

## Yhteenveto

Maininnat: **12 kohtaa** (3 kieltä lasketaan yhtenä; rivit ovat samat). POISTA 4, MUOTOILE UUDELLEEN 6, SÄILYTÄ 2 (vain katselmointihistoria). Yhtään kohtaa ei säilytetä sellaisenaan sisällössä.

| Luokka | Kohtia | Mitkä |
|---|---|---|
| POISTA | 4 | M1, M2, M3 (oppiteksti) ja M4 (kaavanimilista) |
| MUOTOILE UUDELLEEN | 6 | M5–M10 (p-9 ja p-26 pankissa) |
| SÄILYTÄ | 2 | M11, M12 (katselmointihistoria, ei sisältöä) |

Rutiinit (`FY9/rutiinit`), `sovella/tasks.json`, `fy9-harjoituskoe`, `fy9-koe`, `exit-ticket.json`, `inquiry.json`, `teacher.md`, `unit.json` ja kurssisivu: **ei Malus-mainintoja, ei cos²θ-kaavaa polarisaatiosta.** Aineistotehtäviä (`sovella`), jotka käyttäisivät lakia, ei ole.

## Taulukko

Lyhenteet: fi = `content/fi/…`, en = `content/en/…`, fe = `content/fi-easy/…`. Pankki = `FY9/pankki/fy9-magnetismi-valo.json`; yksikkö = `units/fy9-magnetismi-valo/unit.md`.

| # | Tiedosto (kielet) | Rivi | Konteksti | Sisältö | Ehdotus | Vaikutus |
|---|---|---|---|---|---|---|
| M1 | yksikkö (fi, en, fe) | 484 | selitysteksti, `kaavat`-lohko "Valo" | kaavarivi `I = I_0\cos^2\theta` (ainoa rivi ilman nimeä) | **POISTA** | Kaavalohkon 4 muuta riviä jäävät. Riippuvuus: M2 ja M4. |
| M2 | yksikkö (fi, en, fe) | 487 | selitysteksti, kaavojen symbolien selitys | "$I_0$ polarisoituneen valon intensiteetti ennen analysaattoria" (fi, en, fe) | **POISTA** (vain tämä lause) | Selitysmuuttujat `I_0`, analysaattori ja `\theta` poistuvat; `\theta` ei esiinny muissa kaavoissa. Muut lauseet rivillä jäävät. |
| M3 | yksikkö (fi, en, fe) | 487 | selitysteksti | "Malusin laissa $\theta$ on polarisaation suunnan ja analysaattorin läpäisysuunnan välinen kulma" (fe: "…kahden suunnan välinen kulma…") | **POISTA** | fi-easy: myös edeltävä lause "Normaali on suora…" on selitys taitekulmalle, jää. Tarkista, ettei `\theta` jää määrittelemättä muualla. |
| M4 | `docs/fy9/kaavanimet.tsv` | 69 | kaavanimilista (rekisteri; `kaavanimet_sync.py` päivittää tekstistä) | `I = I_0\cos^2\theta`, nimeä ei, "ei MAFY:ssa" | **POISTA** | Ajetaan `kaavanimet_sync.py` M1:n jälkeen, jotta rivi poistuu. Kaavahakemisto (`kaavahakemisto.py`) ei sisältänyt riviä (ei MAFY-nimeä). |
| M5 | pankki (fi, en, fe) | 322–323 | **tavallinen pankkitehtävä p-9** (taso 1, `choice`, 2 min, concept+graph, review fy7-15), nimi ja kuva | Kuva `fy7-15/graph-task`: polarisaattorin läpäisevän osuuden käyrä $I/I_0$ kulman funktiona; kysymys ei mainitse lakia, mutta kuva on Malus-käyrä | **MUOTOILE UUDELLEEN** (vaihtoehto: POISTA) | Kuvan lukeminen jää (kuvaajatehtävä). Katso M6 ja M7. Jos muotoilu ei onnistu ilman kaavaa, poista koko p-9. |
| M6 | pankki (fi, en, fe) | 332, 337, 341 | p-9:n virhepalaute ja oikea palaute | `\cos^2\theta = 0{,}5`, `\cos^2 90^\circ = 0`, `\cos 90^\circ = 0{,}25` | **MUOTOILE UUDELLEEN** | Sanoitetaan kuvaajasta ("käyrä laskee nollaan kulmalla $90^\circ$") ilman kaavaa. Vaihtoehto `$0{,}25$, koska $\cos 90^\circ = 0{,}25$` on tekaistu virhe; se voidaan korvata kuvaajan lukuvirheellä. |
| M7 | pankki (fi, en, fe) | 346 | p-9:n ratkaisu, "Periaate" | "Polarisoituneen valon läpäisevä osuus on $I/I_0 = \cos^2\theta$ (Malusin laki)." | **MUOTOILE UUDELLEEN** | "Periaate"-rivi vaihdetaan kuvaajan luvun periaatteeseen (esim. "Osuus luetaan käyrältä kulman kohdalta"). Päätelmä-rivi (`\cos^2 90^\circ = 0`) kirjoitetaan sanoin. Pisteet (2 min) ennallaan. |
| M8 | pankki (fi, en, fe) | 915 | **tavallinen pankkitehtävä p-26** (taso 2, `choice`, 4 min, experiment+concept, review fy7-15), nimi | "Malusin lain mittaus" / "Measuring Malus's law" | **MUOTOILE UUDELLEEN** (aineistotehtäväksi) | Tehtävä on jo aineistopohjainen (mittauskuva `fy7-15/fit`, valoanturin pisteet ja sovitettu suora). Nimi muutetaan: esim. "Valoanturin mittaus polarisaattorin läpi". |
| M9 | pankki (fi, en, fe) | 916, 919, 925, 929, 937 | p-26:n kysymys ja vaihtoehdot, palaute | Kuvaaja $E(\cos^2\theta)$; vaihtoehto "Pisteet eivät ole suoralla, joten Malusin laki ei päde." ja palaute "…ja Malusin laki $I = I_0\cos^2\theta$ pätee." (rivit 924–925) | **MUOTOILE UUDELLEEN** | Laki **annetaan kysymyksessä** (esim. "Polarisoituneen valon läpäisy noudattaa lakia $I = I_0\cos^2\theta$.") ja vaihtoehdoista poistetaan lain nimi ("…joten $E$ ei ole verrannollinen $\cos^2\theta$:aan"). Tehtävä muuttuu sopimuksen mukaiseksi aineistotehtäväksi. |
| M10 | pankki (fi, en, fe) | 938 | p-26:n ratkaisu, "Periaate" | "Malusin lain mukaan polarisoituneen valon intensiteetti on $I = I_0\cos^2\theta$. Jos $E$ on verrannollinen intensiteettiin, $E(\cos^2\theta)$ on suora." | **MUOTOILE UUDELLEEN** | "Annetun lain mukaan…" (laki annettu kysymyksessä, M9). Pisteet (4 min) ennallaan; tehtävän vaikeus kasvaa hieman, jos lain antaa tehtävä. |
| M11 | `content/fi/units/fy9-magnetismi-valo/review/developer.md` | 62 | katselmointihistoria (kehittäjän loki) | "Polish 2 (Malus θ)…" | **SÄILYTÄ** | Historia; ei sisältöä. Vaiheessa 2 lisätään uusi delta-merkintä, vanhaa ei muuteta. |
| M12 | `content/fi/FY9/pankki/fy9-magnetismi-valo/review/pedagogy.md` | 4, 14, 18 | katselmointihistoria | p-26-huomiot ("verrannollisuus pätee…") | **SÄILYTÄ** | Historia. B 312 -deltakatselmointi tehdään p-9:lle ja p-26:lle (katso alla) ja kirjataan uutena kierroksena. |

## Vaikutukset

**Pisteet ja tehtävämäärät.** Jos kaikki M5–M10 muotoillaan uudelleen (ei poistoa): tehtävämäärä 28, tasot (18 / 10) ja pisteet (73 min) **eivät muutu.** Jos p-9 ja p-26 poistettaisiin: 28 → 26 tehtävää, taso 1: 18 → 17, taso 2: 10 → 9, pisteet 73 → 67 min (−2 ja −4). Kattavuus: p-9 ja p-26 ovat ainoat `fy7-15`-viitteelliset tehtävät FY9-pankissa (`review: ["fy7-15"]`); jos molemmat poistettaisiin, fy7-15 jäisi ilman FY9-tehtävää. Komponentit: experiment (3 → 2), concept (12 → 10), graph (16 → 15); tämän vaikutuksen kattavuusraja tarkistetaan vaiheessa 2 skripteillä.

**B 312 -deltakatselmoinnit** (vaihe 2, muuttuneille tehtäville): p-9 ja p-26 kolmella kielellä (fi, en, fi-easy), kolme katselmoijaa (tiede, pedagogiikka, visuaalinen/editoriaalinen). Unit.md: tiede-, visuaalinen ja kieli-/pedagogiikkakatselmointi (M1–M3) kolmella kielellä. Kuvat `fy7-15/graph-task` ja `fy7-15/fit` eivät muutu (jaettu FY7:n kanssa, FY7:ää ei kosketa).

**Riippuvuudet.**
- unit.md (M1–M3) ↔ `docs/fy9/kaavanimet.tsv` (M4): rivi poistuu, kun `scripts/kaavanimet_sync.py` ajetaan unit.md:n muutoksen jälkeen. Kaavahakemisto ei tarvitse muutosta (rivi ei ollut MAFY-nimellä).
- unit.md ↔ pankki: pankin tehtävät eivät viittaa unit.md:n kaavaan suoraan; p-26 nojasi siihen, että lain tunsi tekstistä. Poiston jälkeen laki **annetaan** p-26:ssa (M9), jolloin tehtävä ei enää edellytä oppitekstiä.
- `sovella/tasks.json` (fi, en, fe): **ei riippuvuutta**, ei Malus-mainintoja.
- `fy9-harjoituskoe`, `fy9-koe`, rutiinit, kurssisivu, `curriculum.json` (FY9-osa): ei mainintoja. `curriculum.json` rivi 1920 ja 2207 ja `lang/en.json` rivi 2403 koskevat FY7:ää (ei kosketa).
- FY7:n `fy7-15` käyttää samoja kuvia ja Malus-sisältöä syventävänä; FY7:ää ei muuteta.

## Avoimet kysymykset opettajalle

1. **p-9** (tavallinen pankkitehtävä, kuvaajan luku): muotoillaanko uudelleen (kuvaajan luku ilman lakia, 2 min säilyy) vai poistetaanko? Ehdotus: muotoile, koska kuvaajatehtävä toimii ilman lakia.
2. **p-26** (mittausaineisto): muotoillaanko aineistotehtäväksi, jossa laki annetaan kysymyksessä (ehdotus), vai poistetaanko? Ehdotus: muotoile, koska aineisto on jo tehtävän ydin.
3. Kaavalohko "Valo" (M1): poistetaan rivi `I = I_0\cos^2\theta` kokonaan (ehdotus; rivi ei ole MAFY:ssa eikä sillä ole nimeä).

Vaihe 2 aloitetaan vasta, kun opettaja on vastannut näihin.
