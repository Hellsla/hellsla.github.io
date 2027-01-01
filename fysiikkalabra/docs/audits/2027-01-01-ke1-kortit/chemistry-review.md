VERDICT: PASS

Kemian asiantuntijan arvio: englanninkieliset käsitekortit KE1, `kortit/en/ke1.json` (58 korttia), 2027-01-01.
Tarkistetun tiedoston sha256 alkaa `8af7cb4ded53`.

## Pakko korjata

Ei mitään. Kemian virheitä (A) tai puuttuvia ehtoja (B) ei löytynyt.

## Suositus

**Korjataan ennen julkaisua** (termi eroaa luvusta tai on epäluonteva):

| Kortti | Nyt | Ehdotus | Miksi |
|---|---|---|---|
| `ke1-tuotteen-elinkaari` (kasite) | Product life cycle | Life cycle of a product | ke1-2: "The life cycle of a product". Nykyistä nimeä ei ole luvussa, joten `concept_cards.term_rx` ei löydä termiä tekstistä; ehdotus löytyy. |
| `ke1-jalokaasu` | whose electron configuration is stable | whose electron structure is stable | ke1-4: "The electron structure of a noble gas is stable". KE1:n luvuissa ei ole sanaa "configuration". |
| `ke1-tislaus` | using the difference in their vaporisation temperatures | using the difference in their boiling points | ke1-6:n taulukko ja otsikko: "boiling point". "Vaporisation temperature" ei ole englannin lukiotermi. |

**Vapaaehtoinen** (vain kieli, sisältö on oikein):

| Kortti | Nyt | Ehdotus |
|---|---|---|
| `ke1-varoitusmerkki` | standing on a corner whose black picture tells the nature of the hazard | standing on a corner, with a black symbol inside that tells the nature of the hazard |
| `ke1-emulsio` | with small droplets of another liquid in a liquid | in which a liquid contains small droplets of another liquid |
| `ke1-suspensio` | with solid grains in a liquid | in which a liquid contains solid grains |
| `ke1-kiertotalous` | kept in use as long as possible | kept in use for as long as possible |
| `ke1-protoni`, `ke1-neutroni` | A particle of the nucleus | A particle in the nucleus |
| `ke1-ulkoelektroni` | An electron of the outermost shell | An electron in the outermost shell |
| `ke1-liuotin` | The substance of a solution in which | The substance in a solution in which |
| `ke1-liuennut-aine` | A substance of a solution | A substance in a solution |
| `ke1-elektronikuori` (kaava_puhe) | at most two n squared electrons | at most two times n squared electrons (ei sekoitu muotoon (2n)²) |
| aihe `ke1-atomin-rakenne` | The structure of the atom and the electron shell model | Atomic structure and the electron shell model (luvun ke1-3 otsikko) |

**Suomenkieliset kortit:** ei kemian virheitä.

## Tarkistettu

- Kaikki 58 korttia suomenkieliseen pariin verrattuna: sama sisältö, samat ehdot (esim. LD50: sama eläinlaji ja antotapa), samat tunnukset, luvut, aiheet ja kentät.
- 9 kaavaa ja niiden `kaava_puhe`: vastaavat toisiaan, suomea ja lukujen kaavoja. Luvut ovat samat, desimaalipiste on oikein.
- Arvot: Avogadron vakio 6,02214076 · 10²³ 1/mol pyöristyy arvoon 6,022 · 10²³; 2n² antaa 2, 8, 18, 32; 1 mg/kg = 1 ppm.
- Termit lukujen ke1-1–ke1-8 tekstiin ja sanastoihin: muut termit täsmäävät, myös semimetal, residue, decanting, water of crystallisation ja molar concentration.
- Brittienglanti (vaporised, crystallisation, vapour) kuten luvuissa.
- Turvallisuuskortit vastaavat lukua ke1-1. Ne eivät anna toimintaohjeita.

## Ei tarkistettu

- Korttien ulkoasu, ruudunlukijan ääni ja hakemiston koodi.
- CLP-asetusta ei avattu; vertailu tehtiin lukuun ke1-1.
