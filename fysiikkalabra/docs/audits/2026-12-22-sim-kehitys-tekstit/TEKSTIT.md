# Työ 58, vaihe 1: tekstit T10–T19 hyväksyttäviksi

2026-12-22. Vain ehdotus: sivuja, `sim.js`:ää ja jaettuja tiedostoja ei ole muutettu. Lähde: suunnitelma
`../2026-12-05-sim-kehityskierros-suunnitelma.md` ja inventaarion liite B. Jokainen kohta on verrattu nykyiseen `sim.js`:ään,
`lang/`-tekstiin ja `inquiry.json`:iin (`origin/main` 3af5b7bc). Kuvat `*-nyt.png` näyttävät nykyiset simulaatiot (suomi,
leveä näkymä). fy3-3:n ja fy3-8:n koodi on `lessons/FY3/`:ssa, muiden `assets/sims/`:ssa.

## Yhteenveto

- **Yksikään T10–T19 ei ole vanhentunut kokonaan.** Rivin 91 grafiikkauudistus ei lisännyt yhtäkään näistä toiminnoista.
  Kaksi osaa on tarpeettomia tai virheellisiä: T16:n uusi lukema (rivi on jo sivulla) ja T15:n väite, että nimet ovat jo
  sivustolla (FY14:n simulaatiossa on vain englanninkielinen "Voltage U", eikä se näytä pysäytysjännitettä).
- **Liite B on vajaa.** Uudet toiminnot tekevät nykyisiä Käyttöohje-, johdanto- ja mallitekstejä virheellisiksi, ja
  muutama nimiö puuttuu. Ne ovat alla kohdissa "lisäksi".
- **T11:** käyttöliittymään ei lisätä tekstiä ilman lupaa (yleinen linja 14.11.), joten ehdotus muuttaa nykyistä lausetta
  eikä lisää erillistä virkettä.
- Numerot ja yksiköt ovat LaTeXia. `{{x}}` on simulaation täyttämä arvo.

Hyväksy esimerkiksi näin: "T10–T19 suositusten mukaan" tai kohta kerrallaan. Hyväksyntä koskee vain näitä tekstejä;
kuvat ja katselmoinnit tulevat kunkin toteutus-PR:n mukana.

---

## T10 · fy5-12: vaihe-eron säädin (58.2). Tarpeen

![fy5-12 nyt](fy5-12-nyt.png)

**Missä:** uusi liuku säädinten joukossa (`lang/*.json`, `sims.fy5-12`). **Nykyinen:** ei ole; lähteet värähtelevät aina
samassa vaiheessa.

| fi | en | fi-easy |
|---|---|---|
| `Lähteiden vaihe-ero {{f}} jaksoa` | `Phase difference of the sources: {{f}} of a period` | `Lähteiden vaihe-ero: {{f}} jaksoa` |

**Miksi:** liitteen "Vaihe-ero Δφ" käyttää kulman symbolia, vaikka arvo on jakson osina (0…1, askel ⅛). Luku puhuu vain
samassa vaiheessa olevista lähteistä, joten sana ilman symbolia riittää.

**Lisäksi:** `inquiry.json` `model` sanoo "värähtelevät samassa vaiheessa". Uusi: "Lähteet värähtelevät samalla taajuudella.
Aluksi ne ovat samassa vaiheessa." / "The sources vibrate at the same frequency. At the start they are in phase." /
"Lähteiden taajuus on sama. Aluksi ne värähtelevät samassa vaiheessa." `calc`:n `y_2`-kaavaan tulee vaihe-ero (teksti
toteutus-PR:ssä). Solmuviivojen ehto muuttuu vaihe-eron mukana, joten tiede- ja pedagogiikkakatselmoijan on katsottava se.

## T11 · raahaus: Käyttöohje (58.1–58.4, 58.10). Tarpeen, sanamuoto muutettu

**Missä:** `content/<kieli>/<kurssi>/<luku>/inquiry.json`, simulaation `howto` (suljettu laatikko) ja fy5-12:n `text`.
**Miksi:** nykyiset ohjeet puhuvat vain liu'uista ja valinnoista. Liitteen yleisvirke "Voit myös raahata pistettä P…" sopii
vain fy5-12:een.

| Luku | Nykyinen (fi) | fi | en | fi-easy |
|---|---|---|---|---|
| fy5-12 `howto` | "Säädä *Lähteiden väli* $d$, *Aallonpituus* $\lambda$ ja *Pisteen P paikka* $x$ katkoviivalla, joka on $L = 8{,}0\,\text{cm}$:n päässä lähteistä." | "Säädä lähteiden väliä $d$ ja aallonpituutta $\lambda$. Raahaa pistettä P kuvassa tai siirrä sitä liu'uilla tai nuolinäppäimillä." | "Adjust the source separation $d$ and the wavelength $\lambda$. Drag point P in the picture, or move it with the sliders or the arrow keys." | "Säädä lähteiden väliä $d$ ja aallonpituutta $\lambda$. Vedä pistettä P kuvassa. Voit siirtää sitä myös liu'uilla tai nuolinäppäimillä." |
| fy5-12 `text` | "Siirrä pistettä P katkoviivaa pitkin ja katso…" | "Siirrä pistettä P ja katso…" (poistaa sanat "katkoviivaa pitkin") | "Move point P and see…" | "Siirrä pistettä P. Katso…" |
| fy6-2 `howto` | "*Mittarin kytkentä* valitsee, mihin mittajohdot kosketetaan: …" | Alkuun: "Raahaa punainen ja musta mittapää piiriin, tai valitse paikka kohdasta *Mittarin kytkentä*: …" | "Drag the red and the black probe onto the circuit, or choose the place in *Meter connection*: …" | "Vedä punainen ja musta mittapää piiriin. Voit valita paikan myös kohdasta *Mittarin kytkentä*. …" |
| fy6-2 `text` | "Valitse mittajohtojen paikka ja valitsimen asento." | "Kytke mittari ja valitse valitsimen asento." | "Connect the meter and choose the position of the selector." | "Kytke mittari. Valitse valitsimen asento." |
| fy7-5 `howto` | "…ja paina *Käynnistä*." | Loppuun: "Kun liike on *liikuta itse*, raahaa käämiä tai siirrä sitä nuolinäppäimillä." | "When the motion is *move it yourself*, drag the coil or move it with the arrow keys." | "Kun valitset *liikuta itse*, vedä käämiä tai siirrä sitä nuolinäppäimillä." |
| fy4-5 `howto` | "Voimakuvio päivittyy heti." | "Tilassa *rakenna itse* lisää voimat ja säädä kunkin suunta ja pituus raahaamalla nuolen kärkeä tai nuolinäppäimillä. Paina sitten *Tarkista*." | "In *build it yourself*, add the forces and set the direction and length of each by dragging the tip of the arrow or with the arrow keys. Then press *Check*." | "Valitse *rakenna itse*. Lisää voimat. Säädä nuolen suunta ja pituus vetämällä sen kärkeä tai nuolinäppäimillä. Paina sitten *Tarkista*." |
| fy7-1 `howto` (58.1:n pilotti, ei liitteessä) | "Voit myös vetää kompassia hiirellä tai sormella." | "Voit myös vetää kompassia hiirellä tai sormella tai siirtää sitä nuolinäppäimillä." | "You can also drag the compass with the mouse or a finger, or move it with the arrow keys." | "Voit myös vetää kompassia hiirellä tai sormella. Voit siirtää sitä myös nuolinäppäimillä." |

## T12 · fy7-5: liiketavan valinta (58.10). Tarpeen

![fy7-5 nyt](fy7-5-nyt.png)

**Missä:** uusi valinta, `sims.fy7-5`. **Nykyinen:** vain automaattinen ajo (*Käynnistä*).

| Avain | fi | en | fi-easy |
|---|---|---|---|
| nimiö | `Liike` | `Motion` | `Liike` |
| vaihtoehto 1 | `vakiovauhdilla` | `at constant speed` | `samalla vauhdilla` |
| vaihtoehto 2 | `liikuta itse` | `move it yourself` | `liikuta itse` |

**Miksi:** liitteen "ajo vakionopeudella": simulaatio puhuu vauhdista (*Käämin vauhti*).

**Lisäksi:** johdanto "kulkee tasaisella vauhdilla… Käynnistä liike" → "Käynnistä liike tai liikuta käämiä itse ja seuraa,
miten magneettivuo ja induktiojännite muuttuvat." / "Start the motion or move the coil yourself, and follow how…" /
"Käynnistä liike tai liikuta käämiä itse. Seuraa, miten…". Käsitilassa nykyinen lukemarivi "Aja käämi kentän läpi…"
piilotetaan (ei uutta tekstiä). `model`:iin: "Kun liikutat käämiä itse, jännite lasketaan vauhdistasi." / "When you move the
coil yourself, the voltage is calculated from your speed." / "Kun liikutat käämiä itse, jännite lasketaan sinun vauhdistasi."

## T13 · fy7-13: raot (58.8). Tarpeen, kaksi nimiötä lisää

![fy7-13 nyt](fy7-13-nyt.png)

**Missä:** uusi valinta, liu'ut ja I(x)-kuvaajan nimiö, `sims.fy7-13`. **Nykyinen:** vain hila; maksimien kirkkaus on
havainnollistus.

| Avain | fi | en | fi-easy |
|---|---|---|---|
| valinta | `Raot`: `hila` · `kaksi rakoa` · `yksi rako` | `Slits`: `grating` · `double slit` · `single slit` | `Raot`: `hila` · `kaksi rakoa` · `yksi rako` |
| liuku | `Raon leveys $b = {{b}}\,\mu\text{m}$` | `Slit width $b = {{b}}\,\mu\text{m}$` | `Raon leveys $b = {{b}}\,\mu\text{m}$` |
| liuku (ei liitteessä) | `Rakojen väli $d = {{d}}\,\mu\text{m}$` | `Slit separation $d = {{d}}\,\mu\text{m}$` | `Rakojen väli $d = {{d}}\,\mu\text{m}$` |
| kuvaaja (ei liitteessä) | `intensiteetti` | `intensity` | `intensiteetti` |

**Miksi:** $b$ ja $d$ ovat luvun omat symbolit. Kahden raon tilassa viivatiheys $N$ ei sovi säätimeksi.

**Lisäksi:** `howto`: "*Raot* valitsee hilan, kaksi rakoa tai yhden raon. Kuvaaja näyttää valon intensiteetin varjostimella."
/ "*Slits* chooses a grating, a double slit or a single slit. The graph shows the intensity of the light on the screen." /
"*Raot* valitsee hilan, kaksi rakoa tai yhden raon. Kuvaaja näyttää, kuinka kirkasta valo on varjostimella." Lukemarivit
(kertaluvut, $\theta_1$) piilotetaan yhden raon tilassa; minimien kaavaa ei lisätä.

## T14 · fy7-8: muuntajanäkymä (58.9). Tarpeen

![fy7-8 nyt](fy7-8-nyt.png)

**Missä:** uusi valinta, liu'ut ja lukemat, `sims.fy7-8`. **Nykyinen:** siirtolinja; muuntajat ovat kuvakkeita.

| Avain | fi | en | fi-easy |
|---|---|---|---|
| valinta | `Näkymä`: `muuntaja` · `siirtolinja` | `View`: `transformer` · `power line` | `Näkymä`: `muuntaja` · `voimajohto` |
| liuku | `Ensiökäämin kierroksia $N_1 = {{n}}$` | `Turns in the primary coil $N_1 = {{n}}$` | `Ensiökäämin kierroksia $N_1 = {{n}}$` |
| liuku | `Toisiokäämin kierroksia $N_2 = {{n}}$` | `Turns in the secondary coil $N_2 = {{n}}$` | `Toisiokäämin kierroksia $N_2 = {{n}}$` |
| liuku | `Kuorman resistanssi $R = {{R}}\,\Omega$` | `Load resistance $R = {{R}}\,\Omega$` | `Kuorman resistanssi $R = {{R}}\,\Omega$` |
| lukema (ei liitteessä) | `$U_1 = {{u1}}\,\text{V}$ (vaihtojännite), $U_2 = {{u2}}\,\text{V}$<br>$I_1 = {{i1}}\,\text{A}$, $I_2 = {{i2}}\,\text{A}$, $P = {{p}}\,\text{W}$` | `$U_1 = {{u1}}\,\text{V}$ (alternating), …` | kuten fi |

**Miksi:** pelkkä "Kuorma R" sekoittuisi siirtonäkymän johdon resistanssiin $R$.

**Lisäksi:** `howto`: "*Näkymä* valitsee muuntajan tai siirtolinjan. Muuntajassa säädät käämien kierroksia ja kuorman
resistanssia." / "*View* chooses the transformer or the power line. In the transformer you adjust the turns of the coils and
the load resistance." / "*Näkymä* valitsee muuntajan tai voimajohdon. Muuntajassa säädät käämien kierroksia ja kuorman
resistanssia." `model`: "Muuntaja on ideaalinen, ja sydämen vuo on kuvassa havainnollistus." / "The transformer is ideal,
and the flux drawn in the core is an illustration." / "Muuntaja on ihanteellinen. Sydämen vuo on kuvassa vain
havainnollistus."

## T15 · fy8-1: jarrutusjännite ja virta (58.5). Tarpeen, perustelu korjattu

![fy8-1 nyt](fy8-1-nyt.png)

**Missä:** uusi liuku ja lukemat, `sims.fy8-1`. **Nykyinen:** ei jännitettä eikä virtaa.

| Avain | fi | en | fi-easy |
|---|---|---|---|
| liuku | `Jarrutusjännite $U = {{u}}\,\text{V}$` | `Retarding voltage $U = {{u}}\,\text{V}$` | `Jarrutusjännite $U = {{u}}\,\text{V}$` |
| lukema | `Virta $I = {{I}}\,\text{nA}$` | `Current $I = {{I}}\,\text{nA}$` | `Virta $I = {{I}}\,\text{nA}$` |
| lukema | `Pysäytysjännite $U_\text{s} = {{us}}\,\text{V}$` | `Stopping voltage $U_\text{s} = {{us}}\,\text{V}$` | `Pysäytysjännite $U_\text{s} = {{us}}\,\text{V}$` |

**Miksi:** "pysäytysjännite" on jo FY9-jakson teksteissä (siellä symboli on $U$). $U_\text{s}$ erottaa sen säädettävästä
jännitteestä. "Jarrutusjännite" on sivustolla uusi sana.

**Lisäksi (käsite puuttuu fy8-1:n tekstistä):** `howto`: "*Jarrutusjännite* hidastaa elektroneja. Pysäytysjännitteellä virta
on nolla." / "The *retarding voltage* slows the electrons down. At the stopping voltage the current is zero." /
"*Jarrutusjännite* hidastaa elektroneja. Kun jännite on pysäytysjännite, virta on nolla." `model`:iin: "Elektronien
liike-energiat jakautuvat mallissa tasaisesti nollasta suurimpaan arvoon." / "In the model the kinetic energies of the
electrons are spread evenly from zero to the maximum." / "Mallissa elektroneilla on tasaisesti erilaisia liike-energioita
nollasta suurimpaan arvoon." Uuden kokeen (λ → $f$, $U_\text{s}$) tekstit puuttuvat liitteestä; ne tuodaan 58.5:n alussa.

## T16 · fy3-3: nopeusjakauma (58.6). Tarpeen; uusi lukema poistettu

![fy3-3 nyt](fy3-3-nyt.png)

**Missä:** histogrammin akselit ja merkki, `sims.fy3-3`. **Nykyinen:** kaikilla hiukkasilla sama nopeus; lukemarivi
"Hiukkasten keskinopeus: $v = … \cdot v_{300\,\text{K}}$".

| Avain | fi | en | fi-easy |
|---|---|---|---|
| vaaka-akseli | `hiukkasen nopeus` | `speed of a particle` | `hiukkasen nopeus` |
| pystyakseli | `lukumäärä` | `number` | `lukumäärä` |
| merkki | `keskinopeus` | `mean speed` | `keskinopeus` |

**Miksi:** luku ja nykyinen lukemarivi käyttävät sanaa *keskinopeus*; "vauhti" ja "keskivauhti" toisivat rinnalle toisen
sanan. Säätimen *Nopeus* (animaation tahti) takia akselilla lukee "hiukkasen nopeus". **Poistettu:** erillinen lukema
"keskivauhti", koska lukemarivi on jo.

**Lisäksi:** `model` muuttuu virheelliseksi ("kaikilla hiukkasilla on sama, lämpötilan määräämä nopeus"). Uusi: "…hiukkaset
eivät törmää toisiinsa. Niillä on eri nopeudet, ja keskinopeus määräytyy lämpötilasta." / "…the particles do not collide with
each other. They have different speeds, and the temperature determines the mean speed." / "…Hiukkaset eivät törmää toisiinsa.
Niillä on eri nopeudet. Lämpötila määrää keskinopeuden."

## T17 · fy3-8: sidoksen potentiaalienergia (58.7). Tarpeen

![fy3-8 nyt](fy3-8-nyt.png)

**Missä:** uuden kuvan nimiöt, `sims.fy3-8`. **Nykyinen:** hila; keskiväli asetetaan kaavasta.

| Avain | fi | en | fi-easy |
|---|---|---|---|
| vaaka-akseli | `hiukkasten etäisyys $r$` | `distance between particles $r$` | `hiukkasten etäisyys $r$` |
| pystyakseli | `potentiaalienergia $E_\text{p}$` | `potential energy $E_\text{p}$` | `potentiaalienergia $E_\text{p}$` |
| merkki | `keskietäisyys` | `mean distance` | `keskietäisyys` |

**Lisäksi:** `model`:n virke "Malli siis näyttää, *että* etäisyys kasvaa, mutta ei sitä, *miksi*; syy on
Teoriatiivistelmässä." muuttuu virheelliseksi. Uusi: "Kuvaaja on epäsymmetrinen, joten hiukkasten värähdellessä enemmän
niiden keskietäisyys kasvaa. Kuvaaja on laadullinen." / "The curve is asymmetric, so when the particles vibrate more, their
mean distance grows. The graph is qualitative." / "Kuvaaja ei ole symmetrinen. Kun hiukkaset värähtelevät enemmän, niiden
keskietäisyys kasvaa. Kuvaaja ei anna tarkkoja lukuja." `howto`:n alku muuttuu, kun asettelu on päätetty.

## T18 · fy4-5: rakenna voimakuvio (58.4). Tarpeen, nimet muutettu

![fy4-5 nyt](fy4-5-nyt.png)

**Missä:** uusi valinta, painike ja voimapaletti, `sims.fy4-5`. **Nykyinen:** kuvio piirtyy valmiina.

| Avain | fi | en | fi-easy |
|---|---|---|---|
| valinta | `Voimakuvio`: `valmis` · `rakenna itse` | `Free-body diagram`: `ready-made` · `build it yourself` | `Voimakuvio`: `valmis` · `rakenna itse` |
| painike | `Tarkista` | `Check` | `Tarkista` |
| paletti | `paino $\overline{G}$` · `tukivoima $\overline{N}$` · `narun tai kahvan voima $\overline{F}$` · `kitka $\overline{F}_\mu$` · `liikevoima` | `weight` · `normal force` · `force of the rope or handle` · `friction` · `force of motion` | kuten fi |

**Miksi:** "Tila" menisi sekaisin nykyisen valinnan *Tilanne* (veto, työntö) kanssa. Liitteen "vetävä voima" ei sovi
työntöön, ja nimet ja symbolit ovat samat kuin kuvassa ja mallitekstissä. Suunnitelma vaatii harhavoiman, mutta liitteessä
sitä ei ole: "liikevoima" on luvun väärissä vaihtoehdoissa esiintyvä käsitys. Kitka on mukana väärän valinnan
mahdollisuutena, koska mallissa jää on kitkaton.

**Lisäksi:** palaute käyttäisi jaettuja `fbd_*`-kriteerejä. Ne ovat väitteitä ("Kaikki… voimat ovat mukana"), joten ne
näytetään tarkistuslistana (✓ / ✗). Muuten tarvitaan uudet virhetekstit.

## T19 · fy6-2: ei kytketty ja napaisuus (58.3). Tarpeen, sanamuoto muutettu

![fy6-2 nyt](fy6-2-nyt.png)

**Missä:** mittarin lukemarivi ja *Mittarin kytkentä* -valinta, `sims.fy6-2`. **Nykyinen:** viisi paikkaa; johdot ovat aina
piirissä ja oikein päin.

| Avain | fi | en | fi-easy |
|---|---|---|---|
| valinnan 6. kohta | `ei kytketty` | `not connected` | `ei kytketty` |
| lukemarivi | `Mittari ei ole kytketty piiriin` | `The meter is not connected to the circuit` | `Mittari ei ole kytketty piiriin` |

**Miksi:** oikean mittarin näyttöön ei tule tekstiä "ei kytketty", joten näyttö näyttää 0 ja selitys on lukemarivillä.
Väärin päin kytketty mittari näyttää miinusmerkin (ei uutta sanaa).

**Lisäksi:** selite "Punainen johto mittarin plusliittimestä…" pysyy. `howto`:hon: "Jos mittapäät ovat väärin päin, lukema on
negatiivinen." / "If the probes are the wrong way round, the reading is negative." / "Jos mittapäät ovat väärin päin,
lukemassa on miinusmerkki."

---

## Työjärjestys 58.2–58.11

### Mitkä eivät tarvitse raahausapua 58.1

| Kohta | 58.1? | Huomio |
|---|---|---|
| 58.5 fy8-1, 58.6 fy3-3, 58.7 fy3-8, 58.8 fy7-13, 58.9 fy7-8 | **ei** | vain liukuja ja valintoja |
| 58.11 vienti | **ei** | odottaa vientiä (52.1–52.2), jota ei ole vielä `main`issa |
| 58.2 fy5-12 | vain raahaus | $y$-liuku ja vaihe-ero voi tehdä ilman 58.1:tä, raahaus myöhemmin |
| 58.3 fy6-2, 58.10 fy7-5, 58.4 fy4-5 | **kyllä** | ks. alla |

**Huomio 58.1:lle:** suunnitelman `flSimDrag` kirjoittaa aina liukuun. fy4-5:n nuolenkärjillä ja fy7-5:n vauhtiin
perustuvalla raahauksella (ja fy6-2:n mittapäillä, joiden kohde on valinta) ei ole liukua, joten apuun tarvitaan myös
takaisinkutsu (`onDrag`).

### Järjestys

1. Heti, rinnakkain eri kursseilla: **58.6** (FY3; ensin #1764, joka muuttaa fy3-3:n ja fy3-8:n `sim.js`:ää), **58.8** (FY7),
   **58.5** (FY8, sisältää 58.11:n fy8-1-osan vasta, kun vienti on valmis).
2. **58.7** 58.6:n jälkeen; **58.9** 58.8:n jälkeen.
3. **58.1** (jaettu, yksin), sitten **58.2** ja **58.3** rinnakkain ja **58.10** 58.9:n jälkeen.
4. **58.4** viimeisenä (58.2:n kokemukset).
5. **58.11:n** loput (fy5-8, fy6-3, fy7-10, fy8-6), kun viennin pilotti on hyväksytty.

## Avoimet kysymykset

1. **Kohdan 53 riippuvuus.** 58-lohko vaatii kurssitöiden ja 58.1:n edelle 53.2–53.7, joista 53.2 (`sim_mobile.py`) ei ole
   `main`issa. **Suositus:** 58.5–58.9 alkavat odottamatta 53:a, ja 58.1 odottaa vain, ettei toinen PR muuta samaan aikaan
   `sim-embed.js`:ää.
2. **fy8-1:n uusi käsite.** Jarrutus- ja pysäytysjännite eivät ole fy8-1:n teoriassa. **Suositus:** pelkkä `howto` ja
   `model` kuten T15:ssä, ei uutta teoriatekstiä; tiedetarkastaja arvioi, kuuluuko käsite FY8:n rajaukseen.
3. **fy4-5:n harhavoima** "liikevoima". **Suositus:** kyllä.
4. **P0-virheet** (58.0, kulkevat 53:n mukana) eivät kuuluneet tähän työhön, eikä niitä tarkistettu kattavasti. Koodista
   näkyy, että BUG 8 (fy4-5:n nopeus katkeaa arvoon $12\,\text{m/s}$) ja BUG 4 (natriumin irrotustyö $2{,}28$ vs.
   $2{,}36\,\text{eV}$) ovat yhä olemassa.
