VERDICT: FAIL
CONTENT-HASH: 67800f3e1f9a72ef

# Tiedeauditointi: fy14-atom-models (en), täysi

Huom. Sovella-tehtäväsarjaa ei ole: `content/en/units/fy14-atom-models/sovella/tasks.json` puuttuu. Auditoitu unit.md, inquiry.json ja teacher.md.

## Critical
Ei yhtään.

## Major
1. **check-explain: prompt, mallivastaus ja kriteeri 3 (B, mallin siirto).** Tehtävä nojaa lukuun, joka koskee alfahiukkasta ja kultaydintä (q₁q₂ = 158e²), ja siirtää sen kevyiden ytimien fuusioon. Mallivastaus: "an alpha particle with about $8.3\ \text{MeV}$ … could only come within about $27\ \text{fm}$ … For fusion … even closer. To get there, they need a very high kinetic energy". Tästä jää kuva, että fuusio vaatisi enemmän kuin 8,3 MeV. Uudelleenlasku:
   - Kahdella protonilla 8,3 MeV riittäisi 0,17 fm:n etäisyyteen.
   - Kevyiden ytimien välinen este 3 fm:n etäisyydellä on vain noin 0,48 MeV.
   - Sekin on satoja kertoja suurempi kuin terminen energia kT ≈ 1,3 keV (1,5·10⁷ K).

   Ehdotus: mallivastaukseen lause "The repulsion depends on the charges: two hydrogen nuclei (charge $e$ each) meet a barrier of only about $0.5\ \text{MeV}$ at $3\ \text{fm}$, but that is still hundreds of times the thermal energy of particles even at $10^7\ \text{K}$, so fusion needs extreme temperatures (and quantum tunnelling)". Kriteeriin 3 lisätään, että varausten tulo vaikuttaa.

## Minor
2. **Bohrin kolmas idea (B).** Lause "A photon can be absorbed only if its energy is exactly the difference between two levels" unohtaa ionisaation: perustilasta mikä tahansa yli 13,6 eV:n fotoni voi absorboitua. Ehdotus: "…between two bound levels; a photon with more than the ionisation energy can free the electron".
3. **red-line, ratkaisu.** Ratkaisussa lukee "Three significant figures, like $hc$". Talon säännön mukaan 1240:n loppunolla on merkitsevä (hc = 1239,8 eV·nm), ja λ = 656,3 nm:ssä on neljä numeroa. Tallennettu vastaus 1,889 on oikein, mutta perustelu ei. Ehdotus: perustelu muotoon "four figures, like $656.3\ \text{nm}$", vastaukseksi 1,889 eV, tai perustelu toisin.
4. **Ilma ja tyhjiö.** Lause "agree to better than $0.1\ \%$" pitää paikkansa (434,17 vs 434,05 nm, 0,03 %), mutta vertailussa on Bohrin tyhjiöaallonpituus ja ilmassa mitattu arvo. Ero on C-tason yksinkertaistus. Ei muutosta, korkeintaan maininta teacher.md:hen.

## Checked
- Laskin kaiken uudelleen (`recompute_fy14.py`):
  - E_k = 1,328·10⁻¹² J = 8,29 MeV, kq₁q₂ = 3,645·10⁻²⁶ J·m ja d = 27,4 fm
  - atomi/d ≈ 5250 ja atomi/ydin ≈ 20 600; R_Au = 1,2·197^{1/3} = 6,98 fm
  - atomin halkaisija 288 000 fm ja piirros noin 497 fm → suhde noin 580 ("about 600")
  - m_α/m_e ≈ 7290
- Siirtymät (eV ja nm):
  - Balmer: 3→2 1,889 eV / 656,5 nm, 4→2 486,3 nm, 5→2 434,17 nm, 6→2 410,3 nm
  - muut: 2→1 121,6 nm, 3→1 12,09 eV / 102,6 nm, 4→3 0,661 eV / 1876 nm
  - Balmerin kaava, jossa B = 364,6 nm, toistaa kaikki neljä viivaa; ionisaatioraja 91,2 nm
- Virhevastaukset:
  - blue-line: 2279, 365 ja 304
  - red-line: 3,027·10⁻¹⁹ ja 0,529
  - find-error: 821 nm
- Kuvat:
  - Energiatasokaavio on mittakaavassa (n = 1–6 pikseleistä 71,6 px/eV).
  - Viivaspektrin paikat vastaavat aallonpituuksia.
  - Sirontakuvan poikkeamakulmat noudattavat suunnilleen Rutherfordin relaatiota tan(θ/2) = d/2b, kun d ≈ 27 fm.
- Monivalinnat: jokaisessa täsmälleen yksi oikea vaihtoehto, ja palautteet ovat oikein.
- Mitatun datan lähde on merkitty (NIST/Wikipedia).

## Scores
- 1 Fysiikan ja matematiikan oikeellisuus: **3** (fuusiosiirron puuttuva ehto mallivastauksessa ja kriteerissä; muuten kaikki toistuu).
- 6 Kokeellinen päättely, mallit ja epävarmuus (fysiikka): **4** (mitattu data lähteineen, malli ja mittaus verrataan; epävarmuutta ei käsitellä, mikä on tälle yksikölle kohtuullista).

Konteksti: noin 95 k tokenia.
