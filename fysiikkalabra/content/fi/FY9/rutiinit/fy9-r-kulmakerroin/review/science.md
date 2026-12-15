VERDICT: PASS
CONTENT-HASH: 829f31cefa9fbbe4

## Blocking
- Ei estäviä. Kierroksen 1 kohta 1 (jousen $F(x)$-suoralla nollasta poikkeava vakiotermi ja väärä origo-palaute) on korjattu kaikilla kielillä. Variantti mittaa nyt jousen pituuden $l$ ripustetun massan $m$ funktiona. Malli on $l=l_0+(g/k_\text{jousi})\,m$, eli suora ei kulje origon kautta, joten palaute `jousi-origo` on nyt oikein. Pisteistä laskettu lepopituus $l_0=(l_1m_2-l_2m_1)/(m_2-m_1)$ on kaikilla 300 rivillä positiivinen ($5{,}9$–$13{,}7\,\text{cm}$), ja se on uskottava.

## Polish
- jousi: suoran kulmakertoimen tunnus $k$ on sama kuin jousivakion tunnus, vaikka kulmakerroin on $g/k_\text{jousi}$ ($\text{m/kg}$). Oppilas voi luulla vastausta jousivakioksi. Ehdotus: maininta "kulmakerroin (ei jousivakio)" tai jokin muu tunnus.
- jousi: jousivakion $g/\text{vastaus}$ alueet ovat pehmeä $17$–$31\,\text{N/m}$, keskijäykkä $32$–$84\,\text{N/m}$ ja jäykkä $71$–$137\,\text{N/m}$. Keskijäykkä ja jäykkä menevät hieman päällekkäin.
- lampotila: $\Delta T$ on nyt $17$–$54\,\text{K}$ eli kaksi merkitsevää numeroa kokonaisista kelvineistä, mutta vastauksessa on kolme. Hyväksyntä $\pm2\,\%$ ei estä. Ongelma on paljon pienempi kuin kierroksella 1, jolloin $\Delta T$ oli $3$–$8\,\text{K}$.
- nopeus: suoran jatke hetkeen $t=0$ antaa edelleen $s(0)=-16{,}9$…$+5{,}5\,\text{m}$. "Etäisyys mittatolpasta" ja mittausalueen ulkopuolinen jatke tekevät tästä hyväksyttävän (C).

## Checked
- `rutiini-hash` oli sama alussa ja lopussa: 829f31cefa9fbbe4.
- Kävin läpi muutokset: jousi-variantti (muuttujat, alueet, kaava, virheet, 15 testiä, tekstit fi, en, fi-easy), uusi lämpötilakonteksti `oljy` (viisi testiä), nopeuden tilanteet ja origo-palautteet.
- Rakensin taulukon uudelleen ja laskin kaikki 900 riviä kaavalla $(y_2-y_1)/(x_2-x_1)$ (Decimal, ROUND_HALF_UP, 3 merkitsevää numeroa). Poikkeamia 0.
- Laskin kaikki 42 testiä, esim. $(0{,}300-0{,}150)/(0{,}400-0{,}100)=0{,}500\,\text{m/kg}$, $(0{,}160-0{,}105)/(0{,}800-0{,}200)=0{,}0917$ ja $(343-293)/(6{,}00-2{,}00)=12{,}5\,\text{K/min}$. Poikkeamia 0.
- Öljy: $5{,}3$–$12{,}4\,\text{K/min}$ on uskottavaa levyllä lämmitettävälle öljylle, jonka ominaislämpökapasiteetti on pieni. Loppulämpötila $333$–$343\,\text{K}$ on kaukana kiehumis- ja leimahduspisteestä.
- Virheet `jousi-kaanteinen` ($\Delta m/\Delta l$), `jousi-origo` ($l_2/m_2$) ja `jousi-vain-x2` ($\Delta l/m_2$) ja niiden palautteet ovat oikein. KaTeX hyväksyy `\text{m/kg}`.
