# 75.F2: TSC-7:n löydösten korjaus (PR #1312)

Lähde: `docs/audits/2026-12-12-tsc-f-loppuarviointi/README.md` (draft-PR #1310, haara `claude/75-f-tsc-loppuarviointi`).

## Korjattu
- **P1-1** metakuvaus ja og: "A collaboration with students in Florida, USA is planned (to be confirmed)" (`local-courses.json` ja `content/en`, `content/fi-easy`; koordinaattorin lupa).
- **P1-2** Orlandon matka: päivämäärä, henkilömäärät, kesto ja valintaperusteet pois; jäljellä "possible only if funding is found, nothing decided".
- **P1-3** koulun nimi pois (jakso.json, lesson 4); kumppani "to be confirmed"; B2: "a possible partner school may suggest".
- **P1-4** `Course details … to be confirmed` -rivi; "connects to the school's diploma paths" pois.
- **P2-8** lessonien 2 ja 9 taulukoiden rivinotsikot tavallisena tekstinä (ei pelkkää matematiikkaa).

## Jonoon (75.F3, jaettu)
P2-1 stagebar-navin `aria-label`, P2-2 sim-laatikoiden kieli, P2-7 `en/TSC.html`:n tila-ilmoitus.

## Avoin kysymys opettajalle
Mitä Mission Controlin Facts-rivi saa sisältää (alku, opintopisteet, arviointi, englannin taso, ilmoittautuminen)? Nyt vain neutraali "to be confirmed" -rivi; mitään tietoa ei keksitty.

## Delta-katselmointi
Kaksi delta-katselmointia (pedagoginen, visuaalinen; vain diff ja lähteet, ei kuvakaappauksia).
- Visuaalinen P1 (aikasarakkeen kaksoisyksikkö "Time (min)" + "5 min") **korjattu**: solut pelkkiä lukuja. P3 Facts-rivin sanamuoto **korjattu**.
- Pedagoginen P1: lessonit 1, 4 ja 8 olettavat yhä kumppanin ("your partners in the United States", "partner team"), kun Mission Control sanoo kumppanin olevan vahvistamatta. **Ei korjattu tässä PR:ssä** (laajempi sisältömuutos kolmeen hyväksyttyyn lessoniin); ehdotus: lyhyt vakiolause "If there is no partner school, your teacher tells you how …" lessoneihin 1, 4, 8 (ja 12, 15) omana sisältö-PR:nään.
- Pedagoginen P2: lessonin 4 sarake "The Garage (Orlando)" antaa ymmärtää todellista koulua; ehdotus "The Garage (US idea)". Ei korjattu tässä.
