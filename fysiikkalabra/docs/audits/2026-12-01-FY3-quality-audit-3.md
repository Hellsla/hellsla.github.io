# FY3 quality audit, kolmas otos (vaihe 1, vain raportti) — 2026-12-01

`/quality-audit` ilman `--fix`-valintaa, Työjono 43 (opettajan sanat "Audit + fix all courses" 30.11. ja "lisää työntekijöitä", "start new workers" 1.12.). Aiemmat otokset: `2026-11-30-FY3-quality-audit.md` (fy3-4, fy3-9, fy3-14, Sovella, koe) ja `2026-12-01-FY3-quality-audit-2.md` (PR #978: fy3-5, fy3-10, fy3-12). Tähän PR:ään tulevat vain tämä raportti, katselmoijien raakaraportit (`2026-12-01-FY3-quality-audit-3/`) ja `round.py`:n kirjoittama `review/checks.txt`; sisältö-, `lang/`-, skripti- tai mallipohjatiedostoja ei muuteta.

## Otos
Kolme lukua, joita kumpikaan aiempi otos ei kattanut (yksi kurssin kolmanneksesta kutakin), suomeksi kokonaan; fy3-7 myös en- ja fi-easy-versiona. Kaikki kolme katselmoijaa ajettiin täytenä auditina (visual & editorial, pedagogy: Sonnet medium; science: Opus medium); voimassa olevia PASS-raportteja ei käytetty.

| kohde | mitä | hash |
|---|---|---|
| `fy3-3` | Termodynaaminen systeemi, tilanmuuttujat ja lämpötila (kolmannes 1) | `9dd3c0dce3e73d8e` |
| `fy3-7` | Olomuodon muutokset (kolmannes 2) | `8c7802a262788fc7` |
| `fy3-11` | Kaasun tekemä työ ja lämpövoimakone (kolmannes 3) | `510f01b807962dbd` |
| `fy3-7` en | sama luku englanniksi | `344e66f351c4c873` |
| `fy3-7` fi-easy | sama luku selkosuomeksi (myös NOTES.md §12) | `1dfb1a574333e934` |

Ei otoksessa: muut luvut, fy3-3:n ja fy3-11:n en- ja fi-easy-versiot, tehtäväsarjat (`exercises/`), Sovella ja koe.
Rajaukset (katselmoijien ilmoittamat): visual-katselmoijat avasivat kuvat, aloituksen, teorian, simulaation ja esimerkin, mutta muut vaiheet ja tehtävätasot osin vain kontaktiarkeista; fy3-3:n, fy3-7:n ja fy3-11:n pedagogy-katselmoijat arvioivat tekstistä, kaappauksia ei ollut paketeissa; tehtäväsarjoja ei arvioitu.

## Edellytykset
- **`main`**: viimeisin `main`in kärki oli `f43c6b17` (PR #966); en tarkistanut `fysiikkalabra-ci`-ajoa erikseen tässä vaiheessa, koordinaattori seuraa `main`ia.
- **Avoimet PR:t** (2026-12-01): FY3:n avoin sisältö-PR on #988 (fy3-10 check-1, fy3-5 pred-2) ja raporttiPR #978; kumpikaan ei koske tämän otoksen lukuja (fy3-3, fy3-7, fy3-11). Vaiheen 2 voi siis aloittaa riippumatta #988:sta, mutta se tarkistetaan uudelleen aloitettaessa.
- **Deterministiset tarkistukset** (`round.py fy3-3,fy3-11 --lang fi` ja `round.py fy3-7` kaikki kielet): kaikissa `checks: ok`; `round.py` päätteli, ettei katselmointeja tarvita (voimassa olevat PASS:t), joten science- ja pedagogy-paketit tehtiin `review_packet.py --audit`-komennolla ja visual-paketit täyteen tilaan pakottavalla scratch-skriptillä (ei sitoutettu; sama menetelmä kuin aiemmissa otoksissa). Kaappaukset: `screenshot.py --if-stale`.

## Tulos

| kohde | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy3-3 | PASS | PASS | PASS |
| fy3-7 | PASS | PASS | PASS |
| fy3-11 | PASS | PASS | **FAIL** (1 Blocking, katselmoijan luokitus B/Minor) |
| fy3-7 en | PASS | PASS (1 Major katselmoijan luokituksen mukaan) | PASS |
| fy3-7 fi-easy | PASS | PASS | PASS |

Auditin FAIL ei poista sisältöä sivustolta eikä ole portin raportti.

**Löydökset: Critical 0 · Major 2 (kohteet M1, M2) · Minor: yhteenveto alla (osa kahden katselmoijan tai kahden kielen yhteisiä)**

### Pisteet (1–5; tyhjä = ei pisteytetty)
| kohde | visual (kuvitus · typografia · kieli · saavutettavuus) | pedagogy (dim 2 · 3 · 4 · 5 · 6) | science (dim 1 · 6) |
|---|---|---|---|
| fy3-3 | 4 · 4 · 4 · 4 | 4 · 4 · 4 · 4 · 4 | 5 · 4 |
| fy3-7 | 4 · 4 · 4 · 4 | 5 · 4 · 4 · 4 · 3 | 5 · 5 |
| fy3-11 | 4 · 4 · 4 · 4 | 4 · 4 · 4 · 4 · 4 | 3 · 4 |
| fy3-7 en | 4 · 4 · 4 · 4 | 4 · 4 · 4 · 3 · 3 | 4 · 4 |
| fy3-7 fi-easy | 4 · 4 · 4 · 4 | 4 · 4 · 4 · 4 · 3 | 4 · 4 |

## Critical
Ei löydöksiä.

## Major
**M1. fy3-11 (fi), `content/fi/FY3/fy3-11/lesson.md:33` (Ydinajatus): ehto puuttuu — "kuuman lähteen lämpötilaan nähden".** Todiste (science, Opus): lämpötilaero suhteessa kuuman lähteen lämpötilaan järjestää koneet oikein vain kelvineinä. Celsius-asteissa järjestys kääntyy: 20 °C / 0 °C → suhde 1,0 (kelvineinä 0,068), 500 °C / 100 °C → 0,8 (kelvineinä 0,52). Teksti ei sano "kelvineinä". Dim 1 = 3. Ehdotettu korjaus: "… kuuman lähteen absoluuttiseen lämpötilaan (kelvineinä) nähden …". Korjaus muuttaa suomenkielistä tekstiä; en- ja fi-easy-versioita ei ole otoksessa, mutta fy3-11:n kielet pitää tarkistaa ja korjata samoin (carry kaikille kielille). Löytäjä: science.

**M2. fy3-7 en, pedagogy: kokeet vain vahvistavat kaavan (katselmoija luokitteli Major, ei Blocking).** Todiste: simulaatio laskee kestot $t = Q/P$, joten kokeet 1 ja 2 voivat vain vahvistaa kaavan; ennuste 3 on rakennettu malliin; kurssin teema (höyrystymislämmön määrittäminen) esiintyy vain esimerkissä keksityllä datalla. Sama havainto on suomen- ja fi-easy-versiossa Minor (fy3-7 fi pedagogy: exp-1/exp-2; fi-easy: kohta 2). Ehdotettu korjaus (katselmoijan): valinnainen tehtävä, jossa lukee taseen taulukosta r:n ja arvioi lämpöhäviön. **Tämä vaatii uuden tehtävän tai uuden sisällön kaikille kielille ja on rakenteellinen/pedagoginen päätös: ei kuulu "korjaa vain virheet" -vaiheeseen; vaiheessa 2 ehdotetaan "Opettajalle" (Avoimet kohdat), ellei opettaja toisin sano.** Löytäjät: pedagogy en, fi, fi-easy.

## Minor (ei korjata automaattisesti; objektiiviset ehdokkaat merkitty ★)
**fy3-3 (fi)**
- ★ Esimerkkitaulukon otsikot "θ (°C)", "p (kPa)" ja Yleinen virhekäsitys "293/283 ≈ 1,035" tavallista tekstiä, ei LaTeXia (visual; CLAUDE.md: jokainen luku yksikköineen LaTeXina).
- Ekstrapolaatiokuvaaja 390 px:ssä: tekstit ~8–9 px (visual). Kuva: uusi piirros/muutos → opettajalle.
- Simulaation lukema "Paine: mittaus tasaantuu…" tiivis (visual).
- Ydinajatus "Miksi näin käy" ~110 sanaa, neljä syysuhdetta; kelvin-kappale ~130 sanaa (visual, pedagogy). "Miksi näin käy" -lauseella ei viittauskohdetta (pedagogy).
- check-1:n oikea vaihtoehto pisin, harhautukset heikkoja; ekstrapolaatiotarkistus toistaa esimerkin menetelmän (pedagogy).
- ★ `lessons/FY3/fy3-3/lesson-answers.py` laskee vain kertaustehtävän; muut luvut (siirto, check-2, virheenetsintä, esimerkki) eivät ole skriptissä; luvut tarkistettiin käsin oikein (science).
- Esimerkkitaulukko on tuotettu mallista p ∝ T mutta kutsutaan mitatuksi, joten "riippumaton tarkistus" on kehämäinen; nimeä esimerkkidataksi (science; CLAUDE.md: ei "alkuperämerkintää" esimerkkidatalle).
- `pr-pumppu`-palaute: "ΔT … = 20 °C" → Δθ tai 20 K (science).
- `sim.js` ~851: koe voi tallentaa arvon ennen tasaantumista (science, Minor).

**fy3-7 (fi)**
- Tehtävän 8-2 laajennusikoni koskettaa tekstirivin loppua (visual; jaettu komponentti → ei tässä PR:ssä).
- Yksiköt kJ/kg, MJ/kg pinottuina murtolukuna ratkaisuissa ja esimerkin vaiheissa 5–7, mutta proosassa "kJ/kg" (visual). Esimerkin vaihe 5: 2 343 750 J/kg liian monta numeroa (visual).
- Lämpenemiskuvaaja fig-4: "sulaa Q = sm" ahdas 390 px:ssä (visual; kuva → opettajalle).
- ★ `lesson-answers.py` laskee vain kertaustehtävän; numeeriset vastaukset ja plateau-ajat tarkistettu käsin oikein (science).
- ★ `lesson.md:195` "Vakiopaineessa lämpötila ei muutu…": puuttuu "puhtaan aineen" (lähellä sanotaan toisaalla) (science).
- `sim.js:758` koodikommentti "katkaisee sidokset" ei vastaa guardrail-sanontaa; `sim-spec.md` "Nollaa" vs sim "Alusta" (science; ei oppilaalle näkyvää).
- Ennuste 3 ja koe 2 eivät erota Bean ja Ainon selityksiä; Bean vaihtoehto pisin; check-c2 toistaa kysymyksen (pedagogy). check-2:n ratkaisun Järkevyys-vaihe (0,54 kg) hämmentää (pedagogy).

**fy3-7 en**
- ★ "100-degree steam/water" tavallista tekstiä → LaTeX; esimerkin vaihe 7 `\tfrac{kJ}{kg}` tiivis 390 px:ssä (visual).
- Teorian 1280 px: laavakuva yksin, tyhjä oikea sarake; fig-3 nimiöt tiiviit ja kuvatekstistä puuttuu "schematic"; fig-4 jään jyrkkyys vaikea todeta silmällä (visual; kuvat → opettajalle).
- ★ `lesson.md:10` "only rarely collide" harhaanjohtava; `lesson.md:88` "pure substance" puuttuu ehdosta (science; fi-versiossa vastaava `lesson.md:195`).
- Sim: kanvaksen ja lukeman tekstit näkyvät suomeksi englanninkielisellä sivulla (science en, huomio visual/i18n-katselmoijalle). Ei tarkistettu tässä vaiheessa; vaiheessa 2 selvitetään, onko tämä kaikilla FY3-simeillä sama (FY3:n sim.js on tunnetusti omissa kielettömissä tiedostoissaan) ennen mitään korjausta.
- Pedagogy: Ydinajatus ~140 sanaa; koristekuvat (La Palma, järvikuva); toistuvat kiehumiskysymykset; ohut ydinpolku.

**fy3-7 fi-easy**
- ★ check-2:n ratkaisu: 1500 W:lla sanotaan olevan kolme merkitsevää numeroa, talon säännön mukaan neljä (rajoittava arvo 15,0 min, vastaus 0,597 kg ei muutu); ★ `lesson.md:105` "törmäilevät vain harvoin" harhaanjohtava; ★ `lesson.md:183` "puhtaan aineen" puuttuu; `lesson-answers.py` ja `sim.js`-kommentti kuten fi (science).
- Ydinajatus ~125 sanaa; laavakuva yksin 1280 px:ssä; "kolmoispiste" kuvassa mutta selittämättä S2-tekstissä (★ objektiivinen, NOTES.md §12); Muunnokset-lohkot kapeampia kuin Kaava ja Sijoitus; fig-4 nimiöt ahtaat ja "höyry" punainen (visual).
- "Vuorovaikutusenergia" selittämättä S2-lukijalle; check-2 lähes sama kuin pred-1; Järkevyys-vaihe olettaa 20 °C ja massan, joita tehtävä ei anna (pedagogy).

**fy3-11 (fi)**
- ★ "85–$90\,\%$" teksti ja matematiikka sekaisin (visual). Raskas "lämpötilaero kuuman lähteen lämpötilaan nähden" (visual; päällekkäinen M1:n kanssa).
- Sim 390 px: painikkeet suoraan kanvaksen alla, "3 V (l)" ahdas; tehtävän 13-9 Järkevyys-arvio sisäkkäinen murtoluku pieni; W-nuoli lähes musta, energianuolet oranssit (visual; kuvat → opettajalle).
- ★ Kaavan nimi "lämpöpumpun suorituskyky" (`lesson.md:133`) vs teksti, sanasto ja tiivistelmä "lämpökerroin" (science, pedagogy; MAFY-nimi ratkaisee, tarkistettava `docs/*/kaavanimet.tsv`).
- Koe 2 ja johtopäätös laskevat kiertoprosessin nettotyön ja hyötysuhteen, vaikka "Kiertoprosesseja ei tällä kurssilla lasketa" (science, pedagogy). Opettajalle.
- 450 J ja 400 J merkitsevät numerot: $4{,}5\cdot10^2$, $4{,}00\cdot10^2\,\text{J}$ (science).
- Ydinpolku raskas; pred-2:n Bean vaihtoehto pisin; W tarkoittaa kaasun tekemää työtä pΔV:ssä ja kaasuun tehtyä ΔU = Q + W:ssä (pedagogy).

## Kolme arvokkainta korjausta
1. fy3-11 Ydinajatus: "kelvineinä" (M1; sama kaikilla kielillä).
2. Objektiiviset tekstimuodot: plain-text-luvut/yksiköt LaTeXiksi (fy3-3 taulukko ja virhekäsitys, fy3-7 en "100-degree", fy3-11 "85–90 %") sekä "puhtaan aineen" -ehto fy3-7:ssä (fi 195, en 88).
3. fy3-7:n kokeen datan aitous (M2): opettajan päätös; samalla fy3-3:n "mitattu" esimerkkitaulukko merkittävä esimerkkidataksi.

## Vaiheen 2 ehdotus (jos opettaja ei toisin sano)
Korjataan M1 (kaikki kielet) ja ne ★-Minor-löydökset, jotka ovat tekstimuotoilua tai ehtolauseita; M2, kaikki kuvamuutokset, jaetut komponentit ja kiertoprosessi-rajaus kirjataan PR:n kohtaan "Opettajalle palattuaan". Avoin kysymys: ovatko ★-Minorit "objektiivisia" tämän tehtävänannon mukaan (tehtävä sanoo korjaa Critical ja Major); jos ei, vaiheen 2 PR korjaa vain M1.
