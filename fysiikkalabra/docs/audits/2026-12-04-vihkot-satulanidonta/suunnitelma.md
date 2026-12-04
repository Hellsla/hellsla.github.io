# Vihkot satulanidontaan: osiin jaettu suunnitelma (työjono 16b, vaihe 1)

Opettajan toimeksianto 2026-12-04: koulun monitoimitulostin ei taittanut eikä nitonut 21–56 arkin vihkoa. Jokainen kurssi (FY1–FY8, fi ja en) jaetaan osiin, joissa on enintään N A4-arkkia (4 × N A5-sivua), sivumäärä on neljällä jaollinen ja jako on lukujen rajoilla, mieluiten moduulien rajoilla. **N ei ole vielä varmistettu laitteella**; oletus on 16 (päivitetty koordinaattorin viestillä, opettajan tieto A3-nidonnasta), ja N tulee yhdeksi vakioksi ja komentorivin valitsimeksi (`--max-sheets`).

Tämä on vaihe 1: ei vielä koodia. Toteutus alkaa, kun #1082 on mainissa ja uudet tekstit on kirjattu (B).

## 1. Osan rakenne

Osa = kansi, tyhjä sisäkansi, osan sisällys (1 sivu), luvut, tarvittavat tyhjät sivut, takakansi. Kehys vie 4 sivua, joten osan lukuja mahtuu 4 × N − 4 sivua (N = 16: 60, N = 12: 44, N = 20: 76). Tyhjät sivut tulevat ennen takakantta, jotta takakansi on viimeinen sivu. Tyhjä sivu on valkoinen, numeroimaton eikä siinä ole tekstiä (turvallisin; mitään tekstiä ei lisätä ilman hyväksyntää).

Jako: pienin osamäärä, jossa jokainen osa mahtuu rajaan; sen jälkeen mahdollisimman vähän jakoja, jotka halkaisevat moduulin (curriculum.json `themes`); sen jälkeen tasaisimmat osat. Sama jako fi- ja en-vihkoille (lasketaan suuremmista sivumääristä), joten "FY3, osa 2/4" on sama kummallakin kielellä. Sivumäärät ovat nykyisistä julkaistuista PDF:istä (booklets/, 2026-12-04); toteutus laskee ne uudelleen kunkin luvun oikeasta renderöinnistä, joten luvut voivat heilahtaa sivun tai kaksi.

## 2. Taulukot (kurssi, osat, luvut, sivut, arkit)

Sisältösivuja = osan luvut; arkkeja = (sisältö + 4 kehyssivua + tyhjät) / 4.

### N = 16: enintään 16 arkkia = 64 A5-sivua, sisältösivuja enintään 60

| Kurssi | Osa | Luvut | Moduuli(t) | Sisältösivuja fi / en | Arkkeja fi / en | Tyhjiä sivuja fi / en |
|---|---|---|---|---|---|---|
| FY1 | 1/2 | 1–4 | Fysiikka ja mittaaminen | 46 / 47 | 13 / 13 | 2 / 1 |
| FY1 | 2/2 | 5–8 | Liike ja aine; Oma tutkimus | 39 / 39 | 11 / 11 | 1 / 1 |
| FY2 | 1/2 | 1–4 | Energia ja teho | 36 / 36 | 10 / 10 | 0 / 0 |
| FY2 | 2/2 | 5–8 | Energiantuotanto ja ympäristö | 42 / 43 | 12 / 12 | 2 / 1 |
| FY3 | 1/3 | 1–6 | Voima, työ ja lämpötila; Paine, lämpö ja olomuodot (osa) | 59 / 60 | 16 / 16 | 1 / 0 |
| FY3 | 2/3 | 7–11 | Paine, lämpö ja olomuodot (osa); Laajeneminen ja kaasut (osa) | 55 / 55 | 15 / 15 | 1 / 1 |
| FY3 | 3/3 | 12–16 | Laajeneminen ja kaasut (osa); Energia ja ympäristö | 55 / 56 | 15 / 15 | 1 / 0 |
| FY4 | 1/4 | 1–5 | Liikkeen kuvaaminen; Newtonin lait ja voimat (osa) | 50 / 51 | 14 / 14 | 2 / 1 |
| FY4 | 2/4 | 6–9 | Newtonin lait ja voimat (osa) | 43 / 43 | 12 / 12 | 1 / 1 |
| FY4 | 3/4 | 10–12 | Mekaaninen energia | 32 / 33 | 9 / 10 | 0 / 3 |
| FY4 | 4/4 | 13–16 | Liikemäärä ja soveltaminen | 45 / 47 | 13 / 13 | 3 / 1 |
| FY5 | 1/4 | 1–5 | Pyöriminen ja tasapaino; Ympyräliike ja gravitaatio (osa) | 50 / 52 | 14 / 14 | 2 / 0 |
| FY5 | 2/4 | 6–9 | Ympyräliike ja gravitaatio (osa); Värähtelyt | 44 / 46 | 12 / 13 | 0 / 2 |
| FY5 | 3/4 | 10–13 | Aaltoliike | 42 / 43 | 12 / 12 | 2 / 1 |
| FY5 | 4/4 | 14–17 | Ääni | 50 / 51 | 14 / 14 | 2 / 1 |
| FY6 | 1/4 | 1–5 | Tasavirtapiirit | 52 / 53 | 14 / 15 | 0 / 3 |
| FY6 | 2/4 | 6–9 | Sähköenergia ja jännitelähteet | 43 / 45 | 12 / 13 | 1 / 3 |
| FY6 | 3/4 | 10–13 | Sähkövaraus ja sähkökenttä | 51 / 52 | 14 / 14 | 1 / 0 |
| FY6 | 4/4 | 14–16 | Komponentit ja turvallisuus | 37 / 40 | 11 / 11 | 3 / 0 |
| FY7 | 1/4 | 1–4 | Magneettikenttä ja magneettinen voima | 49 / 50 | 14 / 14 | 3 / 2 |
| FY7 | 2/4 | 5–8 | Induktio ja sähköenergia | 46 / 49 | 13 / 14 | 2 / 3 |
| FY7 | 3/4 | 9–12 | Säteily ja valon eteneminen | 48 / 51 | 13 / 14 | 0 / 1 |
| FY7 | 4/4 | 13–16 | Valon aaltoilmiöt | 52 / 52 | 14 / 14 | 0 / 0 |
| FY8 | 1/4 | 1–5 | Kvantittuminen ja atomi | 57 / 59 | 16 / 16 | 3 / 1 |
| FY8 | 2/4 | 6–9 | Kvanttiteknologia; Atomiydin ja ydinenergia (osa) | 50 / 52 | 14 / 14 | 2 / 0 |
| FY8 | 3/4 | 10–13 | Atomiydin ja ydinenergia (osa); Säteily ja ihminen (osa) | 56 / 59 | 15 / 16 | 0 / 1 |
| FY8 | 4/4 | 14–16 | Säteily ja ihminen (osa); Hiukkaset ja maailmankaikkeus | 46 / 47 | 13 / 13 | 2 / 1 |


### N = 12: enintään 12 arkkia = 48 A5-sivua, sisältösivuja enintään 44

| Kurssi | Osa | Luvut | Moduuli(t) | Sisältösivuja fi / en | Arkkeja fi / en | Tyhjiä sivuja fi / en |
|---|---|---|---|---|---|---|
| FY1 | 1/3 | 1–2 | Fysiikka ja mittaaminen (osa) | 25 / 25 | 8 / 8 | 3 / 3 |
| FY1 | 2/3 | 3–4 | Fysiikka ja mittaaminen (osa) | 21 / 22 | 7 / 7 | 3 / 2 |
| FY1 | 3/3 | 5–8 | Liike ja aine; Oma tutkimus | 39 / 39 | 11 / 11 | 1 / 1 |
| FY2 | 1/2 | 1–4 | Energia ja teho | 36 / 36 | 10 / 10 | 0 / 0 |
| FY2 | 2/2 | 5–8 | Energiantuotanto ja ympäristö | 42 / 43 | 12 / 12 | 2 / 1 |
| FY3 | 1/5 | 1–4 | Voima, työ ja lämpötila | 41 / 41 | 12 / 12 | 3 / 3 |
| FY3 | 2/5 | 5–7 | Paine, lämpö ja olomuodot (osa) | 31 / 32 | 9 / 9 | 1 / 0 |
| FY3 | 3/5 | 8–9 | Paine, lämpö ja olomuodot (osa) | 21 / 21 | 7 / 7 | 3 / 3 |
| FY3 | 4/5 | 10–13 | Laajeneminen ja kaasut | 44 / 44 | 12 / 12 | 0 / 0 |
| FY3 | 5/5 | 14–16 | Energia ja ympäristö | 32 / 33 | 9 / 10 | 0 / 3 |
| FY4 | 1/5 | 1–3 | Liikkeen kuvaaminen | 30 / 31 | 9 / 9 | 2 / 1 |
| FY4 | 2/5 | 4–6 | Newtonin lait ja voimat (osa) | 30 / 30 | 9 / 9 | 2 / 2 |
| FY4 | 3/5 | 7–9 | Newtonin lait ja voimat (osa) | 33 / 33 | 10 / 10 | 3 / 3 |
| FY4 | 4/5 | 10–13 | Mekaaninen energia; Liikemäärä ja soveltaminen (osa) | 43 / 44 | 12 / 12 | 1 / 0 |
| FY4 | 5/5 | 14–16 | Liikemäärä ja soveltaminen (osa) | 34 / 36 | 10 / 10 | 2 / 0 |
| FY5 | 1/5 | 1–4 | Pyöriminen ja tasapaino; Ympyräliike ja gravitaatio (osa) | 39 / 41 | 11 / 12 | 1 / 3 |
| FY5 | 2/5 | 5–7 | Ympyräliike ja gravitaatio (osa); Värähtelyt (osa) | 33 / 34 | 10 / 10 | 3 / 2 |
| FY5 | 3/5 | 8–11 | Värähtelyt (osa); Aaltoliike (osa) | 42 / 43 | 12 / 12 | 2 / 1 |
| FY5 | 4/5 | 12–14 | Aaltoliike (osa); Ääni (osa) | 37 / 38 | 11 / 11 | 3 / 2 |
| FY5 | 5/5 | 15–17 | Ääni (osa) | 35 / 36 | 10 / 10 | 1 / 0 |
| FY6 | 1/5 | 1–3 | Tasavirtapiirit (osa) | 31 / 32 | 9 / 9 | 1 / 0 |
| FY6 | 2/5 | 4–7 | Tasavirtapiirit (osa); Sähköenergia ja jännitelähteet (osa) | 42 / 42 | 12 / 12 | 2 / 2 |
| FY6 | 3/5 | 8–10 | Sähköenergia ja jännitelähteet (osa); Sähkövaraus ja sähkökenttä (osa) | 34 / 36 | 10 / 10 | 2 / 0 |
| FY6 | 4/5 | 11–13 | Sähkövaraus ja sähkökenttä (osa) | 39 / 40 | 11 / 11 | 1 / 0 |
| FY6 | 5/5 | 14–16 | Komponentit ja turvallisuus | 37 / 40 | 11 / 11 | 3 / 0 |
| FY7 | 1/6 | 1–2 | Magneettikenttä ja magneettinen voima (osa) | 27 / 28 | 8 / 8 | 1 / 0 |
| FY7 | 2/6 | 3–5 | Magneettikenttä ja magneettinen voima (osa); Induktio ja sähköenergia (osa) | 33 / 34 | 10 / 10 | 3 / 2 |
| FY7 | 3/6 | 6–8 | Induktio ja sähköenergia (osa) | 35 / 37 | 10 / 11 | 1 / 3 |
| FY7 | 4/6 | 9–10 | Säteily ja valon eteneminen (osa) | 24 / 26 | 7 / 8 | 0 / 2 |
| FY7 | 5/6 | 11–13 | Säteily ja valon eteneminen (osa); Valon aaltoilmiöt (osa) | 38 / 39 | 11 / 11 | 2 / 1 |
| FY7 | 6/6 | 14–16 | Valon aaltoilmiöt (osa) | 38 / 38 | 11 / 11 | 2 / 2 |
| FY8 | 1/6 | 1–3 | Kvantittuminen ja atomi (osa) | 35 / 36 | 10 / 10 | 1 / 0 |
| FY8 | 2/6 | 4–6 | Kvantittuminen ja atomi (osa); Kvanttiteknologia (osa) | 34 / 37 | 10 / 11 | 2 / 3 |
| FY8 | 3/6 | 7–9 | Kvanttiteknologia (osa); Atomiydin ja ydinenergia (osa) | 38 / 38 | 11 / 11 | 2 / 2 |
| FY8 | 4/6 | 10–12 | Atomiydin ja ydinenergia (osa); Säteily ja ihminen (osa) | 42 / 44 | 12 / 12 | 2 / 0 |
| FY8 | 5/6 | 13–14 | Säteily ja ihminen (osa) | 30 / 31 | 9 / 9 | 2 / 1 |
| FY8 | 6/6 | 15–16 | Hiukkaset ja maailmankaikkeus | 30 / 31 | 9 / 9 | 2 / 1 |


### N = 20: enintään 20 arkkia = 80 A5-sivua, sisältösivuja enintään 76

| Kurssi | Osa | Luvut | Moduuli(t) | Sisältösivuja fi / en | Arkkeja fi / en | Tyhjiä sivuja fi / en |
|---|---|---|---|---|---|---|
| FY1 | 1/2 | 1–4 | Fysiikka ja mittaaminen | 46 / 47 | 13 / 13 | 2 / 1 |
| FY1 | 2/2 | 5–8 | Liike ja aine; Oma tutkimus | 39 / 39 | 11 / 11 | 1 / 1 |
| FY2 | 1/2 | 1–4 | Energia ja teho | 36 / 36 | 10 / 10 | 0 / 0 |
| FY2 | 2/2 | 5–8 | Energiantuotanto ja ympäristö | 42 / 43 | 12 / 12 | 2 / 1 |
| FY3 | 1/3 | 1–4 | Voima, työ ja lämpötila | 41 / 41 | 12 / 12 | 3 / 3 |
| FY3 | 2/3 | 5–10 | Paine, lämpö ja olomuodot; Laajeneminen ja kaasut (osa) | 63 / 64 | 17 / 17 | 1 / 0 |
| FY3 | 3/3 | 11–16 | Laajeneminen ja kaasut (osa); Energia ja ympäristö | 65 / 66 | 18 / 18 | 3 / 2 |
| FY4 | 1/3 | 1–6 | Liikkeen kuvaaminen; Newtonin lait ja voimat (osa) | 60 / 61 | 16 / 17 | 0 / 3 |
| FY4 | 2/3 | 7–12 | Newtonin lait ja voimat (osa); Mekaaninen energia | 65 / 66 | 18 / 18 | 3 / 2 |
| FY4 | 3/3 | 13–16 | Liikemäärä ja soveltaminen | 45 / 47 | 13 / 13 | 3 / 1 |
| FY5 | 1/3 | 1–6 | Pyöriminen ja tasapaino; Ympyräliike ja gravitaatio | 62 / 64 | 17 / 17 | 2 / 0 |
| FY5 | 2/3 | 7–12 | Värähtelyt; Aaltoliike (osa) | 64 / 66 | 17 / 18 | 0 / 2 |
| FY5 | 3/3 | 13–17 | Aaltoliike (osa); Ääni | 60 / 62 | 16 / 17 | 0 / 2 |
| FY6 | 1/3 | 1–5 | Tasavirtapiirit | 52 / 53 | 14 / 15 | 0 / 3 |
| FY6 | 2/3 | 6–11 | Sähköenergia ja jännitelähteet; Sähkövaraus ja sähkökenttä (osa) | 68 / 70 | 18 / 19 | 0 / 2 |
| FY6 | 3/3 | 12–16 | Sähkövaraus ja sähkökenttä (osa); Komponentit ja turvallisuus | 63 / 67 | 17 / 18 | 1 / 1 |
| FY7 | 1/3 | 1–6 | Magneettikenttä ja magneettinen voima; Induktio ja sähköenergia (osa) | 71 / 74 | 19 / 20 | 1 / 2 |
| FY7 | 2/3 | 7–12 | Induktio ja sähköenergia (osa); Säteily ja valon eteneminen | 72 / 76 | 19 / 20 | 0 / 0 |
| FY7 | 3/3 | 13–16 | Valon aaltoilmiöt | 52 / 52 | 14 / 14 | 0 / 0 |
| FY8 | 1/4 | 1–5 | Kvantittuminen ja atomi | 57 / 59 | 16 / 16 | 3 / 1 |
| FY8 | 2/4 | 6–10 | Kvanttiteknologia; Atomiydin ja ydinenergia (osa) | 62 / 65 | 17 / 18 | 2 / 3 |
| FY8 | 3/4 | 11–14 | Atomiydin ja ydinenergia (osa); Säteily ja ihminen | 60 / 62 | 16 / 17 | 0 / 2 |
| FY8 | 4/4 | 15–16 | Hiukkaset ja maailmankaikkeus | 30 / 31 | 9 / 9 | 2 / 1 |

Yhteenveto:
- N = 16: 27 osaa kieltä kohti, arkkeja yhteensä fi 355, en 362; moduulin halkaisevat kurssit: FY3, FY4, FY5, FY8.
- N = 12: 37 osaa kieltä kohti, arkkeja yhteensä fi 372, en 377; moduulin halkaisevat kurssit: FY1, FY3, FY4, FY5, FY6, FY7, FY8.
- N = 20: 23 osaa kieltä kohti, arkkeja yhteensä fi 349, en 359; moduulin halkaisevat kurssit: FY3, FY4, FY5, FY6, FY7, FY8.
- Oletus N = 16 (opettaja: tulostin on nitonut 64-sivuisen A4-vihkon A3-arkeille = 16 A3-arkkia keskinidottuna). N on varmistettu vain A3-arkeille; A4-R-syötöllä raja voi olla pienempi tai tuki eri. Opettaja testaa 2 arkin (sivut 1–8) tulosteen A4-R:llä; N 12 ja 20 ovat vertailu. N vaihtuu yhdellä vakiolla.

## 3. Mitä jokaisesta osasta syntyy

Kaksi tiedostoa osaa kohti, `booklets/<C>-<lang>-osa<k>.pdf` ja `booklets/<C>-<lang>-osa<k>-nidonta.pdf` (nimet ehdotus):

1. **A5-sivut lukujärjestyksessä** (ruudulta luettavaksi ja ajurin vihkotoiminnolle).
2. **Asemoitu A4-vaaka satulanidontaan**: kaksipuolinen, kääntö lyhyen reunan ympäri. Arkki s (0…n/4−1), sivut 0…n−1: etupuoli vasen = n−1−2s, oikea = 2s; takapuoli vasen = 2s+1, oikea = n−2−2s. Ajurista valitaan vain taitto ja nidonta (ei vihkotoimintoa, jota ajuri sovelsi jo valmiiksi asemoituun tiedostoon).

Kuvat: `osa-kansi-FY3-osa2.png` (kansi), `osa-sisallys-FY3-osa2.png` (sisällys), `asemoitu-arkki-1-etu-taka-FY3-osa2.png` (uloin arkki: etu = takakansi | kansi, taka = tyhjä sisäkansi | s. 96) ja `asemoitu-arkki-keskiarkki-etu-taka-FY3-osa2.png` (sisin arkki: etu 71 | 68, taka 69 | 70; sivut 70 ja 71 jäävät keskiaukeamalle). Esimerkki on FY3 osa 2/4 (luvut 5–9), kansi ja sisällys mallinnettu valkoisella pohjalla (#1082:n mukaan).

## 4. Sivunumerot ja sisällys osien yli (ehdotus)

**Suositus: jatkuva numerointi koko kurssin läpi**, samat numerot kuin nykyisessä koko kurssin vihkossa (luku 1 alkaa sivulta 4). Esimerkki: FY3 osa 2 alkaa sivulta 45 ja päättyy sivulle 96. Kansi, sisäkansi, sisällys, tyhjät sivut ja takakansi eivät ole numeroituja. Perustelut: sivunumero on yksiselitteinen koko kurssilla ("katso s. 83"), luvun sivunumero ei muutu, kun osien rajat siirtyvät, eikä sivuille tule uutta tekstiä.

Sisällys: jokaisen osan sisällyssivulla on **koko kurssin sisällys**, jaettuna osiin ja oman osan luvut lihavoituina (kuva). Jokainen osa näyttää, missä muut luvut ovat. Kannessa lukee kurssi, osa ja osan luvut.

Vaihtoehto: sivunumerointi alkaa joka osassa alusta (1…). Silloin sisällys ja viittaukset vaativat "osa + sivu"; ei suositella.

## 5. Uudet tekstit hyväksyttäviksi (fi ja en)

| # | Paikka | fi | en |
|---|---|---|---|
| 1 | Osan kansi, kurssikoodin vieressä | FY3, osa 2/4 | FY3, part 2/4 |
| 2 | Osan kansi, luettelo | luvun numero ja nimi (nykyiset luvunnimet, ei uutta tekstiä) | the same, chapter names unchanged |
| 3 | Sisällyksen osaotsikko | Osa 2/4 · luvut 5–9 | Part 2/4 · chapters 5–9 |
| 4 | Vihkot-sivu, osan otsikko | FY3 · osa 2/4 · luvut 5–9 | FY3 · part 2/4 · chapters 5–9 |
| 5 | Vihkot-sivu, tiedot | {sivua} sivua · {arkkia} arkkia · {koko} | {pages} pages · {sheets} sheets · {size} |
| 6 | Vihkot-sivu, painikkeet | Lataa A5-sivut (PDF) · Lataa nidontaarkit (PDF) | Download A5 pages (PDF) · Download stapling sheets (PDF) |
| 7 | Vihkot-sivu, johdanto (`booklets.lead`, korvaa nykyisen) | Tulostettavat A5-vihkot: kunkin opintojakson teoria ja esimerkit osiin jaettuina, jotta tulostin voi taittaa ja nitoa ne. Tehtävät, simulaatiot ja malliratkaisut ovat verkossa: jokaisen luvun alussa on QR-koodi lukuun. | Printable A5 booklets: the theory and worked examples of each course in parts, so that the printer can fold and staple them. Tasks, simulations and model solutions are online: every chapter starts with a QR code to its page. |
| 8 | Vihkot-sivu, ohje (`print_1`, korvaa nykyisen) | Tulosta nidontatiedosto: paperi A4 (lokero 1, pitkä reuna edellä), kaksipuolinen, kääntö lyhyen reunan ympäri. Valitse ajurista vain taitto ja nidonta, älä vihkotoimintoa. | Print the stapling file on A4 paper, double-sided, flipped on the short edge. In the driver choose only fold and staple, not booklet. |
| 9 | Vihkot-sivu, ohje (`print_2`, korvaa nykyisen) | Ilman nidontaa: tulosta A5-sivut vihkotulostuksena tai kaksi sivua arkille, taita ja nido käsin. Kuvat ovat värillisiä: nopeus, kiihtyvyys ja voima erottuvat väreistä. | Without stapling: print the A5 pages as a booklet, or two pages to a sheet, then fold and staple by hand. The figures are in colour: velocity, acceleration and force are told apart by colour. |

Kohtien 1 ja 3 muoto "osa 2/4" on opettajan oma esimerkki. Kohdat 6–9 ovat varovaisia luonnoksia; opettaja saa muuttaa sanamuodon. Teksti 8 oletuksena: tulostimen kääntö lyhyen reunan ympäri (A4-vaaka). Laitteen ajurin sanamuodot ("A4-R", "vihko", "satulanidonta") vahvistetaan opettajalta ennen kuin ohje julkaistaan.

## 6. Tarkistus ja testi (vaihe 2)

`scripts/test_booklet_imposition.py` (CI): (a) jokainen sivu täsmälleen kerran osan asemoidussa tiedostossa ja arkkimäärä = sivut/4; (b) etu/taka: sivupari (2s+1, n−2−2s) takana pariksi (n−1−2s, 2s) (peräkkäiset sivut samalla lehdellä, parillinen–pariton pari); (c) jokaisen osan sivumäärä jaollinen neljällä ja ≤ 4 × N; (d) osien luvut yhtenäinen, täydellinen jako (jokainen luku täsmälleen yhdessä osassa); (e) osan kansi ja sivunumeroiden jatkuvuus. Testi käyttää tekstintunnistusta sivunumeroista pienessä näytteessä, ei koko kirjaa.

## 7. Aikataulu ja riippuvuudet

- Vaihe 1 (nyt): tämä suunnitelma, taulukko ja kuvat; opettajan hyväksyntä ja B-kirjaus teksteille 1–9.
- Vaihe 2: kun #1082 (kansi) on mainissa: yhdistä main haaraan, toteuta `print_book.py` (osat, asemointi, `--max-sheets`, oletus 16), `booklets.py` ja `booklets.json` (osat) sekä Vihkot-sivu, tee kaikki vihkot, lisää testi.
