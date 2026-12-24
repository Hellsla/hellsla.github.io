# FY14: loppuluvun korjaukset, NYT/UUSI-lista opettajalle (2026-12-23)

Korjaukset ovat haarassa `claude/loppuluku-fy14-korjaukset` luonnoksena. Opettaja hyväksyi 23.12.2026 osan A 68 kohtaa (rivi B 859) ja osan C neljä kuvaa (rivi B 866, `docs/hyvaksynnat.md`). **Osa B odottaa opettajaa.**
Perustelut ja laskut: `FY14.md` (PR #1977). Kurssi on vain englanniksi, joten muita kieliversioita ei ole.

## A. Tehdyt korjaukset


### Virhe

1. **iron-curtain/inquiry.json (tehtävä fx-ic-sort)**: "tehtävä on julkaistulla sivulla tyhjä: kahden kaavan kenoviivat rikkovat sen datan"
   → "sama teksti, kenoviivat oikein; tehtävä näkyy"
   *Löytyi vasta korjauksia tehtäessä; ei ole raportissa FY14.md. Sanat ja luvut eivät muuttuneet.*
2. **big-machines/inquiry.json**: "toleranssi 2 % (beam-speed)"
   → "toleranssi 3 %"
   *40 keV on annettu kahdella numerolla, ja 2.0 poikkeaa arvosta 1.958 2,1 %; se hylättiin.*

### Kestoennätysten rajaukset

3. **data/facilities.json**: "Longest sustained runs of any magnetic fusion experiment (about 48–54 minutes at low density)"
   → "Very long plasmas: about 48–54 minutes at low density"
   *TRIAM-1M-tokamak ajoi yli 5 h; ennätyssana pois.*
4. **data/facilities.json**: "Its 2025 pulse of more than 22 minutes was the longest for any tokamak at the time."
   → "Its 2025 pulse lasted more than 22 minutes, its longest at that time."
   *Sama syy.*
5. **data/timeline.json**: "more than 22 minutes, at the time a new record for a tokamak."
   → "more than 22 minutes, which the CEA called a world record."
   *Väite merkitään CEA:n omaksi.*
6. **tokamak-stellarator/inquiry.json**: "held a plasma for 22 minutes in 2025, a record then, and for nearly 39 minutes in December 2026"
   → "held a plasma for 22 minutes in 2025 and for nearly 39 minutes in December 2026"
   *LHD ja TRIAM-1M olivat jo ajaneet pidempään.*
7. **tokamak-stellarator/inquiry.json**: "so even this record is a step on the way"
   → "so even this long plasma is a step on the way"
   *Sama syy.*

### Epäselvät lauseet

8. **binding-energy/unit.md**: "This $Q$ is the energy of *one reaction*."
   → "The second form works only when the numbers of protons and of neutrons stay the same, as in D–T fusion and in the fission of uranium. If a proton turns into a neutron, as in the Sun, use the masses. This $Q$ is the energy of *one reaction*."
   *Ehto puuttui: neljästä protonista kaava antaisi 28,3 MeV, kurssi sanoo 26,7 MeV.*
9. **binding-energy/unit.md**: "both release energy: $Q = B_\text{after} - B_\text{before}$."
   → "both release energy: $Q = B_\text{after} - B_\text{before}$ when the numbers of protons and of neutrons stay the same."
   *Sama ehto tiivistelmään.*
10. **quantum-tunnelling/unit.md**: "The chapter *The Energy of the Stars* continues this story."
   → "The chapter *The energy of the Sun* continues this story."
   *Luvun nimi oli väärä.*
11. **quantum-tunnelling/unit.md**: "$\text{p} + \text{p} \to \text{d} + \text{e}^+ + \nu$, and this change is a very slow process of the **weak interaction**."
   → "$\text{p} + \text{p} \to \text{d} + \text{e}^+ + \nu$. Here $\text{d}$ is a deuteron (one proton and one neutron bound together), $\text{e}^+$ is a positron (a positive electron) and $\nu$ is a neutrino, a very light neutral particle. This change is a very slow process of the **weak interaction**, the force that can turn a proton into a neutron."
   *Merkit selitettiin vasta luvussa 3.*
12. **quantum-tunnelling/unit.md**: "The table gives approximate model values for an electron whose energy is $1\ \text{eV}$ below the top of a barrier, for different barrier widths."
   → "The table gives a rough estimate for an electron whose energy is $1\ \text{eV}$ below the top of a barrier, for different barrier widths. It shows how fast the chance falls with the width; the real chance also depends on the electron's own energy and can be a few times larger."
   *Taulukossa on vain eksponenttitekijä; tarkka kaava antaa 0,25 nm:lle 17–27 %.*
13. **quantum-tunnelling/inquiry.json**: "for a $1\ \text{eV}$ barrier $0.25\ \text{nm}$ wide, about $7.7\ \%$."
   → "for a barrier $0.25\ \text{nm}$ wide whose top is $1\ \text{eV}$ above the electron's energy, roughly $7.7\ \%$."
   *Valli ei ole 1 eV korkea, vaan 1 eV elektronin energian yläpuolella.*
14. **atom-models/unit.md**: "A photon can be absorbed only if its energy is exactly the difference between two levels."
   → "A photon can lift the electron to a higher level only if its energy is exactly the difference between the two levels. A photon with enough energy to free the electron completely can also be absorbed: for the lowest level of hydrogen, this takes at least $13.6\ \text{eV}$."
   *Ionisaatio puuttui säännöstä.*
15. **atom-models/inquiry.json**: "A photon is absorbed only if its energy is exactly the difference between two levels, so this one passes through."
   → "A photon below $13.6\ \text{eV}$ is absorbed only if its energy is exactly the difference between two levels, so this one passes through."
   *Sama.*
16. **photoelectric/inquiry.json**: "*Intensity* sets how many photons arrive every second."
   → "*Intensity* here sets how many photons arrive every second. (Really, intensity is energy per square metre per second; for light of one colour, it is proportional to the number of photons.)"
   *Teoria määrittelee intensiteetin energiana.*
17. **photoelectric/inquiry.json**: "In the photon model it means how many photons arrive every second."
   → "In the photon model, brighter light of one colour means more photons every second."
   *Sama.*
18. **plasma/unit.md**: "Both parts are wrong. The Sun's core produces only about $280\ \text{W}$ in each cubic metre, because its reactions are very slow; it shines so brightly because it is enormous."
   → "Both parts are wrong. In each cubic metre a fusion plasma does produce more: the Sun's core gives only about $280\ \text{W}$, because its reactions are very slow. But the Sun is enormous, so its total power is about $3.8 \cdot 10^{26}\ \text{W}$, far more than any reactor's."
   *Väite koskee kokonaistehoa, mutta teksti vertasi vain tehoa kuutiometriä kohti.*
19. **plasma/inquiry.json**: "so the plasma carries little energy per cubic metre."
   → "so the plasma carries far less energy per cubic metre than its temperature suggests."
   *Plasmassa on energiaa enemmän kuin samassa tilavuudessa ilmaa (1,5p = 6,2·10⁵ J/m³).*
20. **magnetic-confinement/unit.md**: "The condition for this is below: $B_0$ is the field in the middle and $B_{\max}$ the field at the ends."
   → "The condition for this is below: $\theta$ is the pitch angle in the middle, where the field is $B_0$, and $B_{\max}$ is the field at the ends."
   *Kulma muuttuu matkalla; ehto koskee keskellä mitattua kulmaa.*
21. **magnetic-confinement/unit.md**: "It does not. The force on each particle points to the centre of its own small circle, not to the centre of the plasma."
   → "For a single particle it does not. The force on each particle points to the centre of its own small circle, not to the centre of the plasma. (A large current in the plasma can give the plasma as a whole a net inward force: this is the *pinch*, met later in the course.)"
   *Pinch-luku opettaa, että kenttä työntää plasmaa sisäänpäin.*
22. **nucleus/unit.md**: "Tritium is radioactive, with a **half-life** of $12.3$ years, so there is almost none in nature."
   → "Tritium is radioactive, with a **half-life** of $12.3$ years: in that time half of the nuclei decay. So there is almost none in nature."
   *Termiä ei selitetty.*
23. **nucleus/inquiry.json**: "Watch the name, the notation and the stability line. Then"
   → "Watch the name, the notation and the stability line. A radioactive nucleus has a *half-life*: the time in which half of such nuclei decay. Then"
   *Rakentaja näyttää puoliintumisajan ennen teoriaa.*
24. **fusion-reactions/unit.md**: "so a **positron** $\text{e}^+$ and a **neutrino** $\nu$ are emitted."
   → "so a **positron** $\text{e}^+$ and a **neutrino** $\nu$ are emitted. The positron soon meets an electron and both turn into gamma rays; the $1.44\ \text{MeV}$ in the figure, and so the total of $26.7\ \text{MeV}$, include this energy."
   *Kuvan reaktioyhtälö yksin antaa 24,7 MeV.*
25. **fusion-reactions/inquiry.json**: "They fired a beam of deuterons, accelerated"
   → "They fired a beam of deuterons (deuterium nuclei, $^{2}_{1}\text{H}$), accelerated"
   *Sana selitettiin vasta myöhemmin.*
26. **fx/reaction.js**: "Speeds in this step: deuteron ${ms(sD)}"
   → "Speeds in this step: deuterium nucleus (deuteron) ${ms(sD)}"
   *Sama.*
27. **fx/reaction.js**: "triton ${ms(sT)}."
   → "tritium nucleus (triton) ${ms(sT)}."
   *"Triton" ei ollut selitetty missään.*
28. **iron-curtain/inquiry.json**: "Give $T$ in millions of kelvins: for example, type $3.5$ for $3.5 \cdot 10^{6}\ \text{K}$."
   → "Give $T$ in millions of kelvins with three significant figures: for example, type $3.52$ for $3.52 \cdot 10^{6}\ \text{K}$."
   *Esimerkki ohjasi vastaukseen 12, jota tarkistus ei hyväksy.*
29. **iron-curtain/inquiry.json**: "million kelvin, or about $12$ million."
   → "million kelvin."
   *Sama.*
30. **fusion-society/inquiry.json**: "Running ITER takes over $300\ \text{MW}$ of electricity, and it makes none."
   → "Running ITER takes $110$ to $620\ \text{MW}$ of electricity, and it makes none."
   *Inside ITER -yksikkö opettaa 110–620 MW.*
31. **fusion-debate/unit.md**: "but it will use over $300\ \text{MW}$ of electricity and will not produce any."
   → "but the whole plant will draw from $110\ \text{MW}$ to $620\ \text{MW}$ of electricity and will not produce any."
   *Sama.*
32. **fusion-debate/inquiry.json**: "Fusion is not planned to deliver electricity in time for 2030"
   → "No fusion plant has delivered electricity yet, and the public prototype (STEP) targets 2040"
   *Vanha väite oli liian ehdoton. Tieteen katselmoija korjasi myös ehdotukseni "no public programme".*
33. **fusion-debate/inquiry.json**: "Because fusion is not planned to deliver electricity before 2030"
   → "Because emissions must fall by about $45\ \%$ by 2030 and the public prototype STEP targets 2040 (card H), I think"
   *Vanha väite oli liian ehdoton. Tieteen katselmoija korjasi myös ehdotukseni "no public programme".*
34. **iter-video/unit.md**: "deuterium yes; tritium is bred from lithium"
   → "deuterium yes; tritium comes from fission reactors today, and a power plant must breed it from lithium"
   *ITER saa tritiumin fissioreaktoreista.*
35. **iter-video/inquiry.json**: "Deuterium does; tritium must be bred from lithium."
   → "Deuterium does. Tritium comes mainly from fission reactors today, and a power plant must breed it from lithium."
   *Sama.*
36. **fotoni/unit.md**: "Possible systematic errors: an LED gives a band of wavelengths, not one exact wavelength, and it is hard to decide when the current is exactly zero."
   → "A possible systematic error is that an LED gives a band of wavelengths, not one exact wavelength. It is also hard to decide when the current is exactly zero: if the reading jumps, this is a random error."
   *Sama virhe oli sekä systemaattinen että satunnainen.*
37. **fotoni/inquiry.json**: "gave ${\Delta h \approx 0.2 \cdot 10^{-34}\ \text{J} \cdot \text{s}}$, so ${h = (6.6 \pm 0.2) \cdot 10^{-34}\ \text{J} \cdot \text{s}}$."
   → "gave ${\Delta h \approx 0.21 \cdot 10^{-34}\ \text{J} \cdot \text{s}}$, rounded up to $0.3$, so ${h = (6.6 \pm 0.3) \cdot 10^{-34}\ \text{J} \cdot \text{s}}$."
   *Sivun oma sääntö pyöristää virheen ylöspäin.*

### Pienet

38. **quantum-tunnelling/unit.md**: "In classical physics a proton with $1.35\ \text{keV}$ turns back at about $1000\ \text{fm}$ and never gets close."
   → "In classical physics two protons with $1.35\ \text{keV}$ of kinetic energy between them turn back at about $1000\ \text{fm}$ and never get close."
   *1,44 MeV·fm : 1,35 keV = 1067 fm edellyttää yhteistä energiaa.*
39. **photoelectric/inquiry.json**: "Each electron absorbs only one photon, so a more powerful laser only sends"
   → "An electron practically always absorbs only one photon, so a more powerful ordinary laser only sends"
   *Teoria sanoo "practically never".*
40. **photoelectric/inquiry.json**: "6.597 \cdot 10^{-34}"
   → "6.596 \cdot 10^{-34}"
   *1,794 : 2,72 = 0,65956.*
41. **plasma/inquiry.json**: "Both the Sun's core and ITER's plasma are fully ionised plasmas of hydrogen nuclei and free electrons."
   → "Both the Sun's core and ITER's plasma are fully ionised plasmas of light nuclei (hydrogen, and in the Sun also helium) and free electrons."
   *Auringon ytimessä on enemmän heliumia kuin vetyä.*
42. **plasma/inquiry.json**: "both are fully ionised plasmas of hydrogen nuclei and electrons"
   → "both are fully ionised plasmas of light nuclei and electrons"
   *Sama arviointiperusteeseen.*
43. **magnetic-confinement/inquiry.json**: "$40^\circ$, $60^\circ$ and $80^\circ$."
   → "$40^\circ$, $60^\circ$ and $80^\circ$. Avoid exactly $30^\circ$: it is the limit case."
   *Rajakulmalla taulukko sanoo trapped, mutta kuvassa protoni karkaa lopulta.*
44. **iron-curtain/inquiry.json**: "The team needed clearance and felt watched by the KGB."
   → "The team had to be accompanied by a reliable person and felt watched in Moscow."
   *Yksikön lähteissä ei mainita KGB:tä eikä turvallisuusselvitystä.*
45. **iron-curtain/inquiry.json**: "The team needed security clearance to travel."
   → "The team had to be accompanied when it travelled."
   *Sama.*
46. **iron-curtain/unit.md**: "the magnetic method measures the *total* energy of the electrons."
   → "the magnetic method measures the *total* energy of the plasma, not the temperature of most of its electrons."
   *Magneettinen vaikutus riippuu myös ioneista.*
47. **iron-curtain/inquiry.json**: "The magnetic method measures the total energy of the electrons."
   → "The magnetic method measures the total energy of the plasma."
   *Sama.*
48. **fusion-society/inquiry.json**: "its spent fuel holds long-lived fission products."
   → "its spent fuel holds long-lived nuclei such as plutonium, and some long-lived fission products."
   *Pitkäikäisin aktiivisuus tulee pääosin aktinideista.*
49. **inside-iter/unit.md**: "The plasma is hundreds of thousands of times less dense than air"
   → "The plasma has hundreds of thousands of times fewer particles per cubic metre than air"
   *Massatiheys on miljoonia kertoja pienempi; luku koskee hiukkasia.*
50. **iter-video/unit.md**: "true for magnetic fusion; NIF passed it in 2022"
   → "true for magnetic fusion; in 2022 NIF's target gave more than the laser light it received"
   *Laitos otti 300 MJ ja tuotti 3,15 MJ.*
51. **confinement-concepts/inquiry.json**: "Both were usually straight tubes. The names"
   → "Pinches were built as straight tubes and also as rings (ZETA was a ring). The names"
   *ZETA oli rengas.*
52. **confinement-concepts/inquiry.json**: "The evidence supports this: the theory, the NIF table and the sorting task."
   → "The theory supports this."
   *Taulukossa ei ole sähköä.*
53. **confinement-concepts/unit.md**: "In December 2022 its 192 lasers achieved fusion ignition for the first time."
   → "In December 2022 its 192 lasers reached a target gain above one for the first time."
   *Yksikkö antaa syttymiselle kaksi määritelmää.*
54. **secret-fusion/inquiry.json**: "which all three countries were building"
   → "which the United States and the Soviet Union were already working on"
   *Britannia päätti vetypommista vasta 1954.*
55. **fotoni/inquiry.json**: "writes the plan on your own worksheet."
   → "writes the plan in your own notebook."
   *Työpaperissa ei ole paikkaa suunnitelmalle.*
56. **fotoni/teacher.md**: "Each group reads the tables for its stations and writes its research questions;"
   → "Each group reads the tables and the research question for its stations;"
   *Kysymykset on painettu työpaperiin.*
57. **global-fusion-explorer/inquiry.json**: "The biggest marker on the map is in France."
   → "The largest fusion machine on this map, ITER, is being built in France."
   *Kaikki merkit ovat samankokoisia.*
58. **fx/reactors.js**: "LHD (Japan)'"
   → "LHD (Japan, closed 2025)'"
   *Kokeet päättyivät 25.12.2025.*
59. **classical-limits/inquiry.json**: "$10\,000 : 6000 \approx 1.7$ times as hot"
   → "$10\,000 : 6000 \approx 1.67$ times as hot"
   *483 : 1,7 = 284, ei 290.*
60. **classical-limits/inquiry.json**: "should be $1.7$ times shorter: $483\ \text{nm} : 1.7 \approx"
   → "should be $1.67$ times shorter: $483\ \text{nm} : 1.67 \approx"
   *Sama.*
61. **data/timeline.json**: ""facility": "asdex-upgrade" (H-mode 1982)"
   → ""facility": "asdex""
   *H-moodi löydettiin ASDEXilla; ASDEX Upgrade on eri laite.*
62. **nucleus/unit.md (kuvan tekstivastine)**: "red protons, each marked with a plus sign, and grey neutrons"
   → "red protons and grey neutrons"
   *Kuvassa ei ole plusmerkkejä.*

### Ladonta

63. **atom-models/inquiry.json**: "$\cdot 2.998"
   → "${}\cdot 2.998"
   *Väli kertomerkin jälkeen.*
64. **plasma/inquiry.json**: "$\cdot 1.381"
   → "${}\cdot 1.381"
   *Väli kertomerkin jälkeen.*
65. **plasma/inquiry.json**: "$\cdot 1.5 "
   → "${}\cdot 1.5 "
   *Väli kertomerkin jälkeen.*
66. **big-machines/inquiry.json**: ""$\cdot 10^{6}"
   → ""${}\cdot 10^{6}"
   *Väli kertomerkin jälkeen.*
67. **iron-curtain/inquiry.json**: ""$\cdot 10^{6}"
   → ""${}\cdot 10^{6}"
   *Väli kertomerkin jälkeen.*
68. **photoelectric/inquiry.json**: ""$\cdot 10^{-34}"
   → ""${}\cdot 10^{-34}"
   *Väli kertomerkin jälkeen.*

## B. Opettajan päätettävä: alkuperäislähde ei auennut, tekstiä ei muutettu

| Kohta | Ehdotus | Mitä löytyi | Mikä puuttuu |
|---|---|---|---|
| ZETAn neutronitaulukko 70/30 (`FY14.md` kohta 1) | Taulukko neutronien **energiasta** suunnittain, ei määrästä | Oma lasku: 20 keV:n deuteroneilla määrä jakautuu noin 52/48. OSTIn hakutuloste: Rose vertasi neutronien energiaa eri suunnissa ja virran kääntöä | Rosen artikkeli (Nature 181, 1630) ja mitatut luvut. Luvut 2,6 ja 2,3 MeV ovat oma lasku, ei mittaustulos |
| Helion ja vuosi 2028 | "in 2026 it moved full power to 2029 or 2030" | Wikipedia (luettu): päivämäärä siirtyi kesäkuussa 2026. TechCrunch 22.10.2026 (luettu) mainitsee yhä vuoden 2028 | Yhtiön oma ilmoitus tai Axios. Lähteet ovat osin ristiriidassa |
| ITERin seitsemäs moduuli | "the seventh followed in November 2026" | iter.org, hakutuloste: nosto 25.–26.11.2026, noin 6 kk etuajassa | Sivu (403) |
| ITERin maiden määrä 34 vai 33 | Luku 33 ja selitys Sveitsistä | iter.org, hakutuloste: sekä "33 nations" että "34 nations*" | Sivu (403). 27 EU-maata + 6 = 33, Sveitsin kanssa 34 |
| Videon "2025" (iter-video) | Maininta, että ITER ilmoitti jo 2020, ettei 2025 toteudu | ITERin PDF 3.7.2024 (luettu) | Mainitseeko video itse viivästyksen |
| HH70-tokamak, 19 835 s 11.12.2026 | Ei lisäystä nyt | Vain hakutulosteita; yhtiön oma ilmoitus | Riippumaton vahvistus |
| Rekisteri: tavoite 2 ja "8 + 5 + 3 kertaa" | `FY14.md`, rekisterikohdat | Sidosenergia vain ★-yksikössä; 11 ydinyksikköä à 75 min kahdeksaan kertaan | Opettajan valinta |
| Ranskan kohdat (`fr-bonjour`, `fr-cadarache`) | `FY14.md` | – | Ranskan tarkistaja |
| Fotonin videolinkki; PLT:n rajoitin; Bethen päivä; General Fusion; SPARC | `FY14.md` | – | Lähde tai opettajan valinta |

Katselmoijien pienet ehdotukset, joita ei toteutettu: `iron-curtain` "Sort each statement from the sources" → "Sort each statement" (kaksi väitettä ei ole lähteissä A–E); `quantum-tunnelling` mallivastaus: "a proton with a typical energy" → "two protons with … of kinetic energy between them"; `plasma` "Both parts are wrong." → "Both conclusions are wrong."; `magnetic-confinement` "The condition for this is below" → "The condition for turning back is below"; `iter-video` tritiumtaulukko: "comes mainly from fission reactors".

**Tarkistin:** `scripts/units.py` ei tarkista `inquiry.json`-tiedostojen upotettua dataa (se etsii lainausmerkkejä raakatekstistä, jossa ne ovat muodossa `\"`). Siksi tyhjä tehtävä pääsi sivulle. Skripti on yhteinen, joten korjaus on oma työnsä.

## C. Kuvat, viety sivuille

Opettaja hyväksyi 23.12.2026 neljä kuvaa (rivi B 866). Ne korvaavat rivin B 859 kolme luonnosta. NYT ja LUONNOS oikean sivun päällä: `fy14-kuvaluonnokset/uudet-versiot/` (NYT on sivu ennen tätä PR:ää).

1. `plasma-ionisation`: elektronien nuolet eivät osoita protoneihin, ja elektronit ovat ruudun sisällä.
2. `confinement-pinch`: theta-pinchin virta kulkee renkaita pitkin; renkaiden takapuoli on vaalea.
3. `confinement-icf`: säteet tulevat sylinterin päiden aukoista ja osuvat seinämään.
4. `big-machines-hero`: laite on rengas, ei suora sylinteri.

I-merkki nuolen päällä ja "≥ 13.6 eV" ruudun reunalla näkyivät vain ensimmäisissä luonnoksissa, eivät sivulla.

### Kuvien vaihtotekstit

Opettaja hyväksyi 23.12.2026 kaksi vaihtotekstiä ruudunlukijalle (rivi B 890): `confinement-icf` ja `big-machines-hero`. Näkyvä sivu ei muutu.

### Pienet ehdotukset kuviin, ei toteutettu

`plasma-ionisation`: yksi elektroni on lähellä protonia (protoni kohtaan x = 545); `confinement-icf`: säteille nuolenkärjet; `confinement-pinch`: ylempi B-merkki lähemmäs kentän merkkejä.

## D. Neljän yksikön täysi luku

Muut katselmoinnit lukivat vain muuttuneet kohdat. Tiede ja pedagogia lukivat kokonaan yksiköt *plasma*, *confinement-concepts*, *fusion-reactions* ja *tokamak-stellarator*. Neljä korjausta, jotka koordinaattori hyväksyi valtuutuksella B 910 (rivit B 940 ja B 942):

1. *plasma*, lajittelutehtävä. NYT: "Is the matter described a plasma, or mostly neutral atoms and molecules?", vaihtoehto "mostly neutral". UUSI: "Is the matter described a plasma or not?", vaihtoehto "not a plasma". Syy: neonvalon kaasu on plasmaa, vaikka se on enimmäkseen neutraalia.
2. *confinement-concepts*, NIF-energiakuva: palkit 2,05 MJ ja 3,15 MJ ovat nyt mittakaavassa; ennen ne olivat yhtä pitkiä (`fy14-kuvaluonnokset/confinement-energy.png`).
3. *plasma*, opettajan ohje: arviointi vastaa tehtävää "Judge a headline", ei enää vanhaa tehtävää "explain to a friend".
4. *plasma*, tehtävän 4 mallivastaus. NYT: "times fewer particles than in air". UUSI: "times fewer ions than air has molecules".

### Pieniä ehdotuksia, ei toteutettu

- *fusion-reactions*, hiilitehtävä: "about 10^7 kg" ja "three significant figures" ovat ristiriidassa; ehdotus "about 1.04 · 10^7 kg".
- *fusion-reactions*, vallikuva: merkintä "strong force" on kuopan ulkopuolella, ja kaksi merkintää katkaisee käyrän.
- *fusion-reactions*, tarkistus 1: "same momentum" → "momenta equal in size".
- *confinement-concepts*, tarkistus 3: oikea vaihtoehto erottuu aikamuodosta.
- *confinement-concepts*: "ignition" selitetään vasta käytön jälkeen.
- *tokamak-stellarator*: Wendelstein 7-X:n ennätys mainitaan vasta yhteenvedossa.
- Teoriaosat ovat 730–1040 sanaa; ohje on noin 500.

Loput ehdotukset ovat yksiköiden `review/`-raporteissa.

