# FY9:n kuvalliset rutiinipohjat (työjono 101.5, B 529, B 530): uudet tekstit ja kuvat

Opettajan B-riviä varten. Tekstit ovat sanatarkat kopiot tiedostoista `content/{fi,en,fi-easy}/FY9/rutiinit/<pohja>.json`. Kuvakaappaukset: suomi, leveys 390 px, ratkaisu avattuna.

## fy9-r-hyotysuhde

Kuvat: [fy9-rutiini-hyotysuhde.webp](../../../assets/pics/fy9/fy9-rutiini-hyotysuhde.webp)

![hyotysuhde](kuvat/hyotysuhde.png)

### fi

`nimi`

```text
Hyötysuhde
```

`variantit.hy-eta.tilanne.moottori`

```text
Sähkömoottori ottaa verkosta energian ${{wo}}\,\text{kJ}$ ja tekee hyötytyötä ${{wa}}\,\text{kJ}$.
```

`variantit.hy-eta.tilanne.pumppu`

```text
Vesipumppu kuluttaa energiaa ${{wo}}\,\text{kJ}$. Veden nostamiseen siitä menee ${{wa}}\,\text{kJ}$.
```

`variantit.hy-eta.kysymys`

```text
Laske hyötysuhde prosentteina.
```

`variantit.hy-eta.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $W_\text{a}={{wa}}\,\text{kJ}$, $W_\text{o}={{wo}}\,\text{kJ}$. Kysytty: hyötysuhde $\eta$ prosentteina.
```

`variantit.hy-eta.ratkaisu.2`

```text
**Periaate.** Hyötysuhde kertoo, kuinka suuri osa otetusta energiasta saadaan hyötykäyttöön.
```

`variantit.hy-eta.ratkaisu.3`

```text
**Kaava.** $\eta=\dfrac{W_\text{a}}{W_\text{o}}$
```

`variantit.hy-eta.ratkaisu.4`

```text
**Muunnokset.** Molemmat energiat ovat kilojouleina, joten yksiköt supistuvat. Prosentteina: $\eta$ kerrotaan luvulla $100\,\%$.
```

`variantit.hy-eta.ratkaisu.5`

```text
**Sijoitus.** $\eta=\dfrac{ {{wa}}\,\text{kJ} }{ {{wo}}\,\text{kJ} }\cdot100\,\%$
```

`variantit.hy-eta.ratkaisu.6`

```text
**Vastaus.** $\eta={{a}}\,\%$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.hy-eta.ratkaisu.7`

```text
**Järkevyys.** Hyötysuhde on alle $100\,\%$, koska osa energiasta menee hukkaan.
```

`variantit.hy-eta.kuva_alt`

```text
Laite, johon tulee energia W alaindeksillä o ja josta lähtee hyötyenergia W alaindeksillä a sekä hukkaenergia.
```

`variantit.hy-hyoty.tilanne.moottori`

```text
Moottorin hyötysuhde on ${{eta}}\,\%$, ja se ottaa verkosta energian ${{wo}}\,\text{kJ}$.
```

`variantit.hy-hyoty.tilanne.pumppu`

```text
Pumpun hyötysuhde on ${{eta}}\,\%$, ja se kuluttaa energiaa ${{wo}}\,\text{kJ}$.
```

`variantit.hy-hyoty.kysymys`

```text
Laske laitteesta saatava hyötyenergia yksikössä $\text{kJ}$.
```

`variantit.hy-hyoty.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $\eta={{eta}}\,\%$, $W_\text{o}={{wo}}\,\text{kJ}$. Kysytty: hyötyenergia $W_\text{a}$.
```

`variantit.hy-hyoty.ratkaisu.2`

```text
**Periaate.** Hyötyenergia on hyötysuhteen osoittama osa otetusta energiasta.
```

`variantit.hy-hyoty.ratkaisu.3`

```text
**Kaava.** $\eta=\dfrac{W_\text{a}}{W_\text{o}}\;\Rightarrow\;W_\text{a}=\eta W_\text{o}$
```

`variantit.hy-hyoty.ratkaisu.4`

```text
**Muunnokset.** Prosentti on sadasosa: $\eta={{eta}}\,\%=\dfrac{ {{eta}} }{100}$.
```

`variantit.hy-hyoty.ratkaisu.5`

```text
**Sijoitus.** $W_\text{a}=\dfrac{ {{eta}} }{100}\cdot{{wo}}\,\text{kJ}$
```

`variantit.hy-hyoty.ratkaisu.6`

```text
**Vastaus.** $W_\text{a}={{a}}\,\text{kJ}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.hy-hyoty.ratkaisu.7`

```text
**Järkevyys.** Hyötyenergia on pienempi kuin otettu energia ${{wo}}\,\text{kJ}$, koska hyötysuhde on alle $100\,\%$.
```

`variantit.hy-hyoty.kuva_alt`

```text
Laite, johon tulee energia W alaindeksillä o ja josta lähtee hyötyenergia W alaindeksillä a sekä hukkaenergia.
```

`variantit.hy-otto.tilanne.moottori`

```text
Moottori tekee hyötytyötä ${{wa}}\,\text{kJ}$, ja sen hyötysuhde on ${{eta}}\,\%$.
```

`variantit.hy-otto.tilanne.pumppu`

```text
Pumppu tekee veden nostamiseen työtä ${{wa}}\,\text{kJ}$, ja sen hyötysuhde on ${{eta}}\,\%$.
```

`variantit.hy-otto.kysymys`

```text
Laske laitteen ottama energia yksikössä $\text{kJ}$.
```

`variantit.hy-otto.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $W_\text{a}={{wa}}\,\text{kJ}$, $\eta={{eta}}\,\%$. Kysytty: otettu energia $W_\text{o}$.
```

`variantit.hy-otto.ratkaisu.2`

```text
**Periaate.** Otettu energia on suurempi kuin hyötyenergia, koska osa siitä menee hukkaan.
```

`variantit.hy-otto.ratkaisu.3`

```text
**Kaava.** $\eta=\dfrac{W_\text{a}}{W_\text{o}}\;\Rightarrow\;W_\text{o}=\dfrac{W_\text{a}}{\eta}$
```

`variantit.hy-otto.ratkaisu.4`

```text
**Muunnokset.** Prosentti on sadasosa: $\eta=\dfrac{ {{eta}} }{100}$.
```

`variantit.hy-otto.ratkaisu.5`

```text
**Sijoitus.** $W_\text{o}=\dfrac{ {{wa}}\,\text{kJ} }{ {{eta}}/100 }$
```

`variantit.hy-otto.ratkaisu.6`

```text
**Vastaus.** $W_\text{o}={{a}}\,\text{kJ}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.hy-otto.ratkaisu.7`

```text
**Järkevyys.** Otettu energia on suurempi kuin hyötyenergia ${{wa}}\,\text{kJ}$, kuten pitää.
```

`variantit.hy-otto.kuva_alt`

```text
Laite, johon tulee energia W alaindeksillä o ja josta lähtee hyötyenergia W alaindeksillä a sekä hukkaenergia.
```

`virheet.hy-eta-jarjestys`

```text
Jako on väärin päin. Hyötyenergia $W_\text{a}$ jaetaan otetulla energialla $W_\text{o}$, joten tulos on alle $100\,\%$.
```

`virheet.hy-eta-ei-prosentteja`

```text
Tulos on suhdeluku, ei prosentteina. Kerro se vielä luvulla $100\,\%$.
```

`virheet.hy-hyoty-ei-prosentteja`

```text
Prosentti puuttuu: $\eta={{eta}}\,\%$ on sadasosia, joten se jaetaan luvulla $100$.
```

`virheet.hy-hyoty-jako`

```text
Jaoit otetun energian hyötysuhteella. Hyötyenergia on $W_\text{a}=\eta W_\text{o}$, joten energia kerrotaan hyötysuhteella.
```

`virheet.hy-otto-kertolasku`

```text
Kerroit hyötyenergian hyötysuhteella. Otettu energia on $W_\text{o}=W_\text{a}/\eta$, joten se on suurempi kuin hyötyenergia.
```

`virheet.hy-otto-ei-prosentteja`

```text
Prosentti puuttuu: jaa hyötysuhde ensin luvulla $100$.
```

### en

`nimi`

```text
Efficiency
```

`variantit.hy-eta.tilanne.moottori`

```text
An electric motor takes ${{wo}}\,\text{kJ}$ of energy from the mains and does ${{wa}}\,\text{kJ}$ of useful work.
```

`variantit.hy-eta.tilanne.pumppu`

```text
A water pump uses ${{wo}}\,\text{kJ}$ of energy. Of this, ${{wa}}\,\text{kJ}$ goes into lifting water.
```

`variantit.hy-eta.kysymys`

```text
Calculate the efficiency as a percentage.
```

`variantit.hy-eta.ratkaisu.1`

```text
**Given and asked.** Given: $W_\text{a}={{wa}}\,\text{kJ}$, $W_\text{o}={{wo}}\,\text{kJ}$. Asked: the efficiency $\eta$ as a percentage.
```

`variantit.hy-eta.ratkaisu.2`

```text
**Principle.** Efficiency tells what fraction of the energy taken in is put to useful work.
```

`variantit.hy-eta.ratkaisu.3`

```text
**Formula.** $\eta=\dfrac{W_\text{a}}{W_\text{o}}$
```

`variantit.hy-eta.ratkaisu.4`

```text
**Conversions.** Both energies are in kilojoules, so the units cancel. For a percentage, $\eta$ is multiplied by $100\,\%$.
```

`variantit.hy-eta.ratkaisu.5`

```text
**Substitution.** $\eta=\dfrac{ {{wa}}\,\text{kJ} }{ {{wo}}\,\text{kJ} }\cdot100\,\%$
```

`variantit.hy-eta.ratkaisu.6`

```text
**Answer.** $\eta={{a}}\,\%$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.hy-eta.ratkaisu.7`

```text
**Reasonableness.** The efficiency is below $100\,\%$, because part of the energy is wasted.
```

`variantit.hy-eta.kuva_alt`

```text
A device that takes in energy W sub o and gives out useful energy W sub a and wasted energy.
```

`variantit.hy-hyoty.tilanne.moottori`

```text
The efficiency of a motor is ${{eta}}\,\%$, and it takes ${{wo}}\,\text{kJ}$ of energy from the mains.
```

`variantit.hy-hyoty.tilanne.pumppu`

```text
The efficiency of a pump is ${{eta}}\,\%$, and it uses ${{wo}}\,\text{kJ}$ of energy.
```

`variantit.hy-hyoty.kysymys`

```text
Calculate the useful energy the device gives out, in $\text{kJ}$.
```

`variantit.hy-hyoty.ratkaisu.1`

```text
**Given and asked.** Given: $\eta={{eta}}\,\%$, $W_\text{o}={{wo}}\,\text{kJ}$. Asked: the useful energy $W_\text{a}$.
```

`variantit.hy-hyoty.ratkaisu.2`

```text
**Principle.** The useful energy is the share of the input energy given by the efficiency.
```

`variantit.hy-hyoty.ratkaisu.3`

```text
**Formula.** $\eta=\dfrac{W_\text{a}}{W_\text{o}}\;\Rightarrow\;W_\text{a}=\eta W_\text{o}$
```

`variantit.hy-hyoty.ratkaisu.4`

```text
**Conversions.** A per cent is a hundredth: $\eta={{eta}}\,\%=\dfrac{ {{eta}} }{100}$.
```

`variantit.hy-hyoty.ratkaisu.5`

```text
**Substitution.** $W_\text{a}=\dfrac{ {{eta}} }{100}\cdot{{wo}}\,\text{kJ}$
```

`variantit.hy-hyoty.ratkaisu.6`

```text
**Answer.** $W_\text{a}={{a}}\,\text{kJ}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.hy-hyoty.ratkaisu.7`

```text
**Reasonableness.** The useful energy is smaller than the input ${{wo}}\,\text{kJ}$, because the efficiency is below $100\,\%$.
```

`variantit.hy-hyoty.kuva_alt`

```text
A device that takes in energy W sub o and gives out useful energy W sub a and wasted energy.
```

`variantit.hy-otto.tilanne.moottori`

```text
A motor does ${{wa}}\,\text{kJ}$ of useful work, and its efficiency is ${{eta}}\,\%$.
```

`variantit.hy-otto.tilanne.pumppu`

```text
A pump does ${{wa}}\,\text{kJ}$ of work lifting water, and its efficiency is ${{eta}}\,\%$.
```

`variantit.hy-otto.kysymys`

```text
Calculate the energy the device takes in, in $\text{kJ}$.
```

`variantit.hy-otto.ratkaisu.1`

```text
**Given and asked.** Given: $W_\text{a}={{wa}}\,\text{kJ}$, $\eta={{eta}}\,\%$. Asked: the input energy $W_\text{o}$.
```

`variantit.hy-otto.ratkaisu.2`

```text
**Principle.** The input energy is larger than the useful energy, because part of it is wasted.
```

`variantit.hy-otto.ratkaisu.3`

```text
**Formula.** $\eta=\dfrac{W_\text{a}}{W_\text{o}}\;\Rightarrow\;W_\text{o}=\dfrac{W_\text{a}}{\eta}$
```

`variantit.hy-otto.ratkaisu.4`

```text
**Conversions.** A per cent is a hundredth: $\eta=\dfrac{ {{eta}} }{100}$.
```

`variantit.hy-otto.ratkaisu.5`

```text
**Substitution.** $W_\text{o}=\dfrac{ {{wa}}\,\text{kJ} }{ {{eta}}/100 }$
```

`variantit.hy-otto.ratkaisu.6`

```text
**Answer.** $W_\text{o}={{a}}\,\text{kJ}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.hy-otto.ratkaisu.7`

```text
**Reasonableness.** The input energy is larger than the useful energy ${{wa}}\,\text{kJ}$, as it should be.
```

`variantit.hy-otto.kuva_alt`

```text
A device that takes in energy W sub o and gives out useful energy W sub a and wasted energy.
```

`virheet.hy-eta-jarjestys`

```text
The division is the wrong way round. The useful energy $W_\text{a}$ is divided by the energy taken in $W_\text{o}$, so the result is below $100\,\%$.
```

`virheet.hy-eta-ei-prosentteja`

```text
The result is a ratio, not a percentage. Multiply it by $100\,\%$.
```

`virheet.hy-hyoty-ei-prosentteja`

```text
The per cent is missing: $\eta={{eta}}\,\%$ means hundredths, so divide by $100$.
```

`virheet.hy-hyoty-jako`

```text
You divided the input energy by the efficiency. The useful energy is $W_\text{a}=\eta W_\text{o}$, so multiply the energy by the efficiency.
```

`virheet.hy-otto-kertolasku`

```text
You multiplied the useful energy by the efficiency. The input is $W_\text{o}=W_\text{a}/\eta$, so it is larger than the useful energy.
```

`virheet.hy-otto-ei-prosentteja`

```text
The per cent is missing: divide the efficiency by $100$ first.
```

### fi-easy

`nimi`

```text
Hyötysuhde
```

`variantit.hy-eta.tilanne.moottori`

```text
Sähkömoottori ottaa sähköverkosta energiaa ${{wo}}\,\text{kJ}$. Se tekee hyödyllistä työtä ${{wa}}\,\text{kJ}$.
```

`variantit.hy-eta.tilanne.pumppu`

```text
Vesipumppu käyttää energiaa ${{wo}}\,\text{kJ}$. Veden nostamiseen menee ${{wa}}\,\text{kJ}$.
```

`variantit.hy-eta.kysymys`

```text
Laske hyötysuhde prosentteina.
```

`variantit.hy-eta.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $W_\text{a}={{wa}}\,\text{kJ}$, $W_\text{o}={{wo}}\,\text{kJ}$. Kysytty: hyötysuhde $\eta$ prosentteina.
```

`variantit.hy-eta.ratkaisu.2`

```text
**Periaate.** Hyötysuhde kertoo, kuinka suuri osa laitteen ottamasta energiasta tulee hyötykäyttöön.
```

`variantit.hy-eta.ratkaisu.3`

```text
**Kaava.** $\eta=\dfrac{W_\text{a}}{W_\text{o}}$
```

`variantit.hy-eta.ratkaisu.4`

```text
**Muunnokset.** Kumpikin energia on kilojouleina, joten yksiköt häviävät jakolaskussa. Prosentit saadaan, kun $\eta$ kerrotaan luvulla $100\,\%$.
```

`variantit.hy-eta.ratkaisu.5`

```text
**Laskeminen.** $\eta=\dfrac{ {{wa}}\,\text{kJ} }{ {{wo}}\,\text{kJ} }\cdot100\,\%$
```

`variantit.hy-eta.ratkaisu.6`

```text
**Vastaus.** $\eta={{a}}\,\%$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
```

`variantit.hy-eta.ratkaisu.7`

```text
**Onko järkevä?** Hyötysuhde on alle $100\,\%$, koska osa energiasta menee hukkaan.
```

`variantit.hy-eta.kuva_alt`

```text
Laite. Siihen menee energia W alaindeksillä o. Siitä tulee hyötyenergia W alaindeksillä a ja hukkaenergia.
```

`variantit.hy-hyoty.tilanne.moottori`

```text
Moottorin hyötysuhde on ${{eta}}\,\%$. Se ottaa sähköverkosta energiaa ${{wo}}\,\text{kJ}$.
```

`variantit.hy-hyoty.tilanne.pumppu`

```text
Pumpun hyötysuhde on ${{eta}}\,\%$. Se käyttää energiaa ${{wo}}\,\text{kJ}$.
```

`variantit.hy-hyoty.kysymys`

```text
Laske hyötyenergia yksikössä $\text{kJ}$.
```

`variantit.hy-hyoty.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $\eta={{eta}}\,\%$, $W_\text{o}={{wo}}\,\text{kJ}$. Kysytty: hyötyenergia $W_\text{a}$.
```

`variantit.hy-hyoty.ratkaisu.2`

```text
**Periaate.** Hyötysuhde kertoo, kuinka suuri osa otetusta energiasta on hyötyenergiaa.
```

`variantit.hy-hyoty.ratkaisu.3`

```text
**Kaava.** $\eta=\dfrac{W_\text{a}}{W_\text{o}}\;\Rightarrow\;W_\text{a}=\eta W_\text{o}$
```

`variantit.hy-hyoty.ratkaisu.4`

```text
**Muunnokset.** Prosentti tarkoittaa sadasosaa: $\eta={{eta}}\,\%=\dfrac{ {{eta}} }{100}$.
```

`variantit.hy-hyoty.ratkaisu.5`

```text
**Laskeminen.** $W_\text{a}=\dfrac{ {{eta}} }{100}\cdot{{wo}}\,\text{kJ}$
```

`variantit.hy-hyoty.ratkaisu.6`

```text
**Vastaus.** $W_\text{a}={{a}}\,\text{kJ}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
```

`variantit.hy-hyoty.ratkaisu.7`

```text
**Onko järkevä?** Hyötyenergia on pienempi kuin ${{wo}}\,\text{kJ}$, koska hyötysuhde on alle $100\,\%$.
```

`variantit.hy-hyoty.kuva_alt`

```text
Laite. Siihen menee energia W alaindeksillä o. Siitä tulee hyötyenergia W alaindeksillä a ja hukkaenergia.
```

`variantit.hy-otto.tilanne.moottori`

```text
Moottori tekee hyödyllistä työtä ${{wa}}\,\text{kJ}$. Sen hyötysuhde on ${{eta}}\,\%$.
```

`variantit.hy-otto.tilanne.pumppu`

```text
Pumppu nostaa vettä ja tekee työtä ${{wa}}\,\text{kJ}$. Sen hyötysuhde on ${{eta}}\,\%$.
```

`variantit.hy-otto.kysymys`

```text
Laske laitteen ottama energia yksikössä $\text{kJ}$.
```

`variantit.hy-otto.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $W_\text{a}={{wa}}\,\text{kJ}$, $\eta={{eta}}\,\%$. Kysytty: otettu energia $W_\text{o}$.
```

`variantit.hy-otto.ratkaisu.2`

```text
**Periaate.** Laite ottaa enemmän energiaa kuin siitä saadaan hyötykäyttöön, koska osa menee hukkaan.
```

`variantit.hy-otto.ratkaisu.3`

```text
**Kaava.** $\eta=\dfrac{W_\text{a}}{W_\text{o}}\;\Rightarrow\;W_\text{o}=\dfrac{W_\text{a}}{\eta}$
```

`variantit.hy-otto.ratkaisu.4`

```text
**Muunnokset.** Prosentti tarkoittaa sadasosaa: $\eta=\dfrac{ {{eta}} }{100}$.
```

`variantit.hy-otto.ratkaisu.5`

```text
**Laskeminen.** $W_\text{o}=\dfrac{ {{wa}}\,\text{kJ} }{ {{eta}}/100 }$
```

`variantit.hy-otto.ratkaisu.6`

```text
**Vastaus.** $W_\text{o}={{a}}\,\text{kJ}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
```

`variantit.hy-otto.ratkaisu.7`

```text
**Onko järkevä?** Otettu energia on suurempi kuin ${{wa}}\,\text{kJ}$, joten tulos on järkevä.
```

`variantit.hy-otto.kuva_alt`

```text
Laite. Siihen menee energia W alaindeksillä o. Siitä tulee hyötyenergia W alaindeksillä a ja hukkaenergia.
```

`virheet.hy-eta-jarjestys`

```text
Jakolasku on väärin päin. Jaa hyötyenergia $W_\text{a}$ koko energialla $W_\text{o}$. Tulos on alle $100\,\%$.
```

`virheet.hy-eta-ei-prosentteja`

```text
Tulos on vielä pelkkä suhdeluku. Kerro se luvulla $100\,\%$, niin saat prosentit.
```

`virheet.hy-hyoty-ei-prosentteja`

```text
Prosentit puuttuvat: $\eta={{eta}}\,\%$ tarkoittaa sadasosia. Jaa luvulla $100$.
```

`virheet.hy-hyoty-jako`

```text
Jaoit väärin. Kerro otettu energia hyötysuhteella: $W_\text{a}=\eta W_\text{o}$.
```

`virheet.hy-otto-kertolasku`

```text
Kerroit väärin. Jaa hyötyenergia hyötysuhteella: $W_\text{o}=W_\text{a}/\eta$.
```

`virheet.hy-otto-ei-prosentteja`

```text
Muuta prosentit ensin: jaa hyötysuhde luvulla $100$.
```

## fy9-r-tiheys-upottamalla

Kuvat: [fy9-rutiini-tiheys-upottamalla.webp](../../../assets/pics/fy9/fy9-rutiini-tiheys-upottamalla.webp)

![tiheys-upottamalla](kuvat/tiheys-upottamalla.png)

### fi

`nimi`

```text
Tiheys upottamalla
```

`variantit.tu-rho.tilanne.avain`

```text
Metallikappaleen massa on ${{m}}\,\text{g}$. Mittalasissa vettä on ${{v1}}\,\text{mL}$, ja kun kappale upotetaan siihen, pinta nousee lukemaan ${{v2}}\,\text{mL}$.
```

`variantit.tu-rho.tilanne.mutteri`

```text
Metalliosan massa on ${{m}}\,\text{g}$. Mittalasissa vettä on ${{v1}}\,\text{mL}$, ja kun osa upotetaan siihen, pinta nousee lukemaan ${{v2}}\,\text{mL}$.
```

`variantit.tu-rho.kysymys`

```text
Laske kappaleen tiheys yksikössä $\text{g/cm}^{3}$.
```

`variantit.tu-rho.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $m={{m}}\,\text{g}$, $V_1={{v1}}\,\text{mL}$, $V_2={{v2}}\,\text{mL}$. Kysytty: tiheys $\rho$.
```

`variantit.tu-rho.ratkaisu.2`

```text
**Periaate.** Upotettu kappale syrjäyttää nestettä oman tilavuutensa verran, joten tilavuus saadaan pinnan noususta.
```

`variantit.tu-rho.ratkaisu.3`

```text
**Kaava.** $V=V_2-V_1$ ja $\rho=\dfrac{m}{V}$
```

`variantit.tu-rho.ratkaisu.4`

```text
**Muunnokset.** $1\,\text{mL}=1\,\text{cm}^{3}$, joten tilavuuden lukuarvo pysyy samana.
```

`variantit.tu-rho.ratkaisu.5`

```text
**Sijoitus.** $\rho=\dfrac{ {{m}}\,\text{g} }{ ({{v2}}-{{v1}})\,\text{cm}^{3} }$
```

`variantit.tu-rho.ratkaisu.6`

```text
**Vastaus.** $\rho={{a}}\,\text{g/cm}^{3}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.tu-rho.ratkaisu.7`

```text
**Järkevyys.** Metallin tiheys on yleensä muutamia grammoja kuutiosenttimetriä kohden, joten tulos on uskottava.
```

`variantit.tu-rho.kuva_alt`

```text
Kaksi mittalasia: nesteen pinta on ennen upotusta V alaindeksillä 1 ja kappaleen upottamisen jälkeen V alaindeksillä 2.
```

`variantit.tu-m.tilanne.avain`

```text
Metallikappaleen tiheys on ${{rho}}\,\text{g/cm}^{3}$. Kun se upotetaan mittalasiin, veden pinta nousee lukemasta ${{v1}}\,\text{mL}$ lukemaan ${{v2}}\,\text{mL}$.
```

`variantit.tu-m.tilanne.mutteri`

```text
Metalliosan tiheys on ${{rho}}\,\text{g/cm}^{3}$. Kun se upotetaan mittalasiin, veden pinta nousee lukemasta ${{v1}}\,\text{mL}$ lukemaan ${{v2}}\,\text{mL}$.
```

`variantit.tu-m.kysymys`

```text
Laske kappaleen massa yksikössä $\text{g}$.
```

`variantit.tu-m.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $\rho={{rho}}\,\text{g/cm}^{3}$, $V_1={{v1}}\,\text{mL}$, $V_2={{v2}}\,\text{mL}$. Kysytty: massa $m$.
```

`variantit.tu-m.ratkaisu.2`

```text
**Periaate.** Kappaleen tilavuus on veden pinnan nousu, ja massa saadaan tiheydestä ja tilavuudesta.
```

`variantit.tu-m.ratkaisu.3`

```text
**Kaava.** $\rho=\dfrac{m}{V}\;\Rightarrow\;m=\rho(V_2-V_1)$
```

`variantit.tu-m.ratkaisu.4`

```text
**Muunnokset.** $1\,\text{mL}=1\,\text{cm}^{3}$.
```

`variantit.tu-m.ratkaisu.5`

```text
**Sijoitus.** $m={{rho}}\,\text{g/cm}^{3}\cdot({{v2}}-{{v1}})\,\text{cm}^{3}$
```

`variantit.tu-m.ratkaisu.6`

```text
**Vastaus.** $m={{a}}\,\text{g}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.tu-m.ratkaisu.7`

```text
**Järkevyys.** Massa on tiheys kertaa tilavuus, ja pienen metalliesineen massa on grammoista satoihin grammoihin.
```

`variantit.tu-m.kuva_alt`

```text
Kaksi mittalasia: nesteen pinta on ennen upotusta V alaindeksillä 1 ja kappaleen upottamisen jälkeen V alaindeksillä 2.
```

`variantit.tu-v2.tilanne.avain`

```text
Metallikappaleen massa on ${{m}}\,\text{g}$ ja tiheys ${{rho}}\,\text{g/cm}^{3}$. Mittalasissa on ensin vettä ${{v1}}\,\text{mL}$.
```

`variantit.tu-v2.tilanne.mutteri`

```text
Metalliosan massa on ${{m}}\,\text{g}$ ja tiheys ${{rho}}\,\text{g/cm}^{3}$. Mittalasissa on ensin vettä ${{v1}}\,\text{mL}$.
```

`variantit.tu-v2.kysymys`

```text
Laske, mihin lukemaan veden pinta nousee, kun kappale upotetaan (yksikössä $\text{mL}$).
```

`variantit.tu-v2.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $m={{m}}\,\text{g}$, $\rho={{rho}}\,\text{g/cm}^{3}$, $V_1={{v1}}\,\text{mL}$. Kysytty: uusi lukema $V_2$.
```

`variantit.tu-v2.ratkaisu.2`

```text
**Periaate.** Upotettu kappale nostaa pintaa oman tilavuutensa verran.
```

`variantit.tu-v2.ratkaisu.3`

```text
**Kaava.** $V=\dfrac{m}{\rho}$, joten $V_2=V_1+\dfrac{m}{\rho}$
```

`variantit.tu-v2.ratkaisu.4`

```text
**Muunnokset.** $\dfrac{\text{g}}{\text{g/cm}^{3}}=\text{cm}^{3}=\text{mL}$.
```

`variantit.tu-v2.ratkaisu.5`

```text
**Sijoitus.** $V_2={{v1}}\,\text{mL}+\dfrac{ {{m}} }{ {{rho}} }\,\text{mL}$
```

`variantit.tu-v2.ratkaisu.6`

```text
**Vastaus.** $V_2={{a}}\,\text{mL}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.tu-v2.ratkaisu.7`

```text
**Järkevyys.** Uusi lukema on suurempi kuin alkuperäinen ${{v1}}\,\text{mL}$.
```

`variantit.tu-v2.kuva_alt`

```text
Kaksi mittalasia: nesteen pinta on ennen upotusta V alaindeksillä 1 ja kappaleen upottamisen jälkeen V alaindeksillä 2.
```

`virheet.tu-rho-ei-erotusta`

```text
Jaoit koko lukemalla $V_2$. Kappaleen tilavuus on vain pinnan nousu $V_2-V_1$.
```

`virheet.tu-rho-summa`

```text
Lisäsit lukemat yhteen. Tilavuus on lukemien erotus $V_2-V_1$.
```

`virheet.tu-m-ei-erotusta`

```text
Käytit koko lukemaa $V_2$. Kappaleen tilavuus on vain pinnan nousu $V_2-V_1$.
```

`virheet.tu-m-summa`

```text
Lisäsit lukemat yhteen. Tilavuus on $V_2-V_1$.
```

`virheet.tu-v2-ei-alkutilavuutta`

```text
Tulos on vain kappaleen tilavuus. Lisää se alkuperäiseen lukemaan $V_1$.
```

`virheet.tu-v2-kertolasku`

```text
Kerroit massan tiheydellä. Tilavuus on $V=m/\rho$.
```

### en

`nimi`

```text
Density by immersion
```

`variantit.tu-rho.tilanne.avain`

```text
The mass of a metal block is ${{m}}\,\text{g}$. A measuring cylinder holds ${{v1}}\,\text{mL}$ of water, and when the block is immersed the level rises to ${{v2}}\,\text{mL}$.
```

`variantit.tu-rho.tilanne.mutteri`

```text
The mass of a metal part is ${{m}}\,\text{g}$. A measuring cylinder holds ${{v1}}\,\text{mL}$ of water, and when the part is immersed the level rises to ${{v2}}\,\text{mL}$.
```

`variantit.tu-rho.kysymys`

```text
Calculate the density of the object in $\text{g/cm}^{3}$.
```

`variantit.tu-rho.ratkaisu.1`

```text
**Given and asked.** Given: $m={{m}}\,\text{g}$, $V_1={{v1}}\,\text{mL}$, $V_2={{v2}}\,\text{mL}$. Asked: the density $\rho$.
```

`variantit.tu-rho.ratkaisu.2`

```text
**Principle.** An immersed object displaces its own volume of liquid, so the volume is found from the rise of the level.
```

`variantit.tu-rho.ratkaisu.3`

```text
**Formula.** $V=V_2-V_1$ and $\rho=\dfrac{m}{V}$
```

`variantit.tu-rho.ratkaisu.4`

```text
**Conversions.** $1\,\text{mL}=1\,\text{cm}^{3}$, so the number for the volume stays the same.
```

`variantit.tu-rho.ratkaisu.5`

```text
**Substitution.** $\rho=\dfrac{ {{m}}\,\text{g} }{ ({{v2}}-{{v1}})\,\text{cm}^{3} }$
```

`variantit.tu-rho.ratkaisu.6`

```text
**Answer.** $\rho={{a}}\,\text{g/cm}^{3}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.tu-rho.ratkaisu.7`

```text
**Reasonableness.** The density of a metal is usually a few grams per cubic centimetre, so the result is plausible.
```

`variantit.tu-rho.kuva_alt`

```text
Two measuring cylinders: the liquid level is V sub 1 before the object is immersed and V sub 2 after.
```

`variantit.tu-m.tilanne.avain`

```text
The density of a metal block is ${{rho}}\,\text{g/cm}^{3}$. When it is immersed in a measuring cylinder, the water level rises from ${{v1}}\,\text{mL}$ to ${{v2}}\,\text{mL}$.
```

`variantit.tu-m.tilanne.mutteri`

```text
The density of a metal part is ${{rho}}\,\text{g/cm}^{3}$. When it is immersed in a measuring cylinder, the water level rises from ${{v1}}\,\text{mL}$ to ${{v2}}\,\text{mL}$.
```

`variantit.tu-m.kysymys`

```text
Calculate the mass of the object in $\text{g}$.
```

`variantit.tu-m.ratkaisu.1`

```text
**Given and asked.** Given: $\rho={{rho}}\,\text{g/cm}^{3}$, $V_1={{v1}}\,\text{mL}$, $V_2={{v2}}\,\text{mL}$. Asked: the mass $m$.
```

`variantit.tu-m.ratkaisu.2`

```text
**Principle.** The volume of the object is the rise of the water level, and the mass follows from the density and the volume.
```

`variantit.tu-m.ratkaisu.3`

```text
**Formula.** $\rho=\dfrac{m}{V}\;\Rightarrow\;m=\rho(V_2-V_1)$
```

`variantit.tu-m.ratkaisu.4`

```text
**Conversions.** $1\,\text{mL}=1\,\text{cm}^{3}$.
```

`variantit.tu-m.ratkaisu.5`

```text
**Substitution.** $m={{rho}}\,\text{g/cm}^{3}\cdot({{v2}}-{{v1}})\,\text{cm}^{3}$
```

`variantit.tu-m.ratkaisu.6`

```text
**Answer.** $m={{a}}\,\text{g}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.tu-m.ratkaisu.7`

```text
**Reasonableness.** Mass is density times volume, and a small metal object weighs from a few grams to a few hundred grams.
```

`variantit.tu-m.kuva_alt`

```text
Two measuring cylinders: the liquid level is V sub 1 before the object is immersed and V sub 2 after.
```

`variantit.tu-v2.tilanne.avain`

```text
The mass of a metal block is ${{m}}\,\text{g}$ and its density is ${{rho}}\,\text{g/cm}^{3}$. A measuring cylinder first holds ${{v1}}\,\text{mL}$ of water.
```

`variantit.tu-v2.tilanne.mutteri`

```text
The mass of a metal part is ${{m}}\,\text{g}$ and its density is ${{rho}}\,\text{g/cm}^{3}$. A measuring cylinder first holds ${{v1}}\,\text{mL}$ of water.
```

`variantit.tu-v2.kysymys`

```text
Calculate the reading to which the water level rises when the object is immersed (in $\text{mL}$).
```

`variantit.tu-v2.ratkaisu.1`

```text
**Given and asked.** Given: $m={{m}}\,\text{g}$, $\rho={{rho}}\,\text{g/cm}^{3}$, $V_1={{v1}}\,\text{mL}$. Asked: the new reading $V_2$.
```

`variantit.tu-v2.ratkaisu.2`

```text
**Principle.** An immersed object raises the level by its own volume.
```

`variantit.tu-v2.ratkaisu.3`

```text
**Formula.** $V=\dfrac{m}{\rho}$, so $V_2=V_1+\dfrac{m}{\rho}$
```

`variantit.tu-v2.ratkaisu.4`

```text
**Conversions.** $\dfrac{\text{g}}{\text{g/cm}^{3}}=\text{cm}^{3}=\text{mL}$.
```

`variantit.tu-v2.ratkaisu.5`

```text
**Substitution.** $V_2={{v1}}\,\text{mL}+\dfrac{ {{m}} }{ {{rho}} }\,\text{mL}$
```

`variantit.tu-v2.ratkaisu.6`

```text
**Answer.** $V_2={{a}}\,\text{mL}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.tu-v2.ratkaisu.7`

```text
**Reasonableness.** The new reading is larger than the original ${{v1}}\,\text{mL}$.
```

`variantit.tu-v2.kuva_alt`

```text
Two measuring cylinders: the liquid level is V sub 1 before the object is immersed and V sub 2 after.
```

`virheet.tu-rho-ei-erotusta`

```text
You divided by the whole reading $V_2$. The volume of the object is only the rise of the level, $V_2-V_1$.
```

`virheet.tu-rho-summa`

```text
You added the readings. The volume is the difference of the readings, $V_2-V_1$.
```

`virheet.tu-m-ei-erotusta`

```text
You used the whole reading $V_2$. The volume of the object is only the rise, $V_2-V_1$.
```

`virheet.tu-m-summa`

```text
You added the readings. The volume is $V_2-V_1$.
```

`virheet.tu-v2-ei-alkutilavuutta`

```text
The result is only the volume of the object. Add it to the original reading $V_1$.
```

`virheet.tu-v2-kertolasku`

```text
You multiplied the mass by the density. The volume is $V=m/\rho$.
```

### fi-easy

`nimi`

```text
Tiheys veteen upottamalla
```

`variantit.tu-rho.tilanne.avain`

```text
Metallikappaleen massa on ${{m}}\,\text{g}$. Mittalasissa on vettä ${{v1}}\,\text{mL}$. Kun kappale upotetaan veteen, pinta nousee lukemaan ${{v2}}\,\text{mL}$.
```

`variantit.tu-rho.tilanne.mutteri`

```text
Metalliosan massa on ${{m}}\,\text{g}$. Mittalasissa on vettä ${{v1}}\,\text{mL}$. Kun osa upotetaan veteen, pinta nousee lukemaan ${{v2}}\,\text{mL}$.
```

`variantit.tu-rho.kysymys`

```text
Laske kappaleen tiheys yksikössä $\text{g/cm}^{3}$.
```

`variantit.tu-rho.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $m={{m}}\,\text{g}$, $V_1={{v1}}\,\text{mL}$, $V_2={{v2}}\,\text{mL}$. Kysytty: tiheys $\rho$.
```

`variantit.tu-rho.ratkaisu.2`

```text
**Periaate.** Upotettu kappale työntää vettä tieltään oman tilavuutensa verran. Siksi tilavuus on pinnan nousu.
```

`variantit.tu-rho.ratkaisu.3`

```text
**Kaava.** $V=V_2-V_1$ ja $\rho=\dfrac{m}{V}$
```

`variantit.tu-rho.ratkaisu.4`

```text
**Muunnokset.** $1\,\text{mL}=1\,\text{cm}^{3}$, joten luku ei muutu.
```

`variantit.tu-rho.ratkaisu.5`

```text
**Laskeminen.** $\rho=\dfrac{ {{m}}\,\text{g} }{ ({{v2}}-{{v1}})\,\text{cm}^{3} }$
```

`variantit.tu-rho.ratkaisu.6`

```text
**Vastaus.** $\rho={{a}}\,\text{g/cm}^{3}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
```

`variantit.tu-rho.ratkaisu.7`

```text
**Onko järkevä?** Metallien tiheys on yleensä muutama gramma kuutiosenttimetriä kohti, joten tulos on järkevä.
```

`variantit.tu-rho.kuva_alt`

```text
Kaksi mittalasia. Veden pinta on ensin V alaindeksillä 1. Kun kappale upotetaan, pinta nousee arvoon V alaindeksillä 2.
```

`variantit.tu-m.tilanne.avain`

```text
Metallikappaleen tiheys on ${{rho}}\,\text{g/cm}^{3}$. Kun kappale upotetaan mittalasiin, veden pinta nousee lukemasta ${{v1}}\,\text{mL}$ lukemaan ${{v2}}\,\text{mL}$.
```

`variantit.tu-m.tilanne.mutteri`

```text
Metalliosan tiheys on ${{rho}}\,\text{g/cm}^{3}$. Kun osa upotetaan mittalasiin, veden pinta nousee lukemasta ${{v1}}\,\text{mL}$ lukemaan ${{v2}}\,\text{mL}$.
```

`variantit.tu-m.kysymys`

```text
Laske kappaleen massa yksikössä $\text{g}$.
```

`variantit.tu-m.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $\rho={{rho}}\,\text{g/cm}^{3}$, $V_1={{v1}}\,\text{mL}$, $V_2={{v2}}\,\text{mL}$. Kysytty: massa $m$.
```

`variantit.tu-m.ratkaisu.2`

```text
**Periaate.** Kappaleen tilavuus on veden pinnan nousu. Massa lasketaan tiheydestä ja tilavuudesta.
```

`variantit.tu-m.ratkaisu.3`

```text
**Kaava.** $\rho=\dfrac{m}{V}\;\Rightarrow\;m=\rho(V_2-V_1)$
```

`variantit.tu-m.ratkaisu.4`

```text
**Muunnokset.** $1\,\text{mL}=1\,\text{cm}^{3}$.
```

`variantit.tu-m.ratkaisu.5`

```text
**Laskeminen.** $m={{rho}}\,\text{g/cm}^{3}\cdot({{v2}}-{{v1}})\,\text{cm}^{3}$
```

`variantit.tu-m.ratkaisu.6`

```text
**Vastaus.** $m={{a}}\,\text{g}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
```

`variantit.tu-m.ratkaisu.7`

```text
**Onko järkevä?** Pienen metalliesineen massa on grammoista satoihin grammoihin, joten tulos on järkevä.
```

`variantit.tu-m.kuva_alt`

```text
Kaksi mittalasia. Veden pinta on ensin V alaindeksillä 1. Kun kappale upotetaan, pinta nousee arvoon V alaindeksillä 2.
```

`variantit.tu-v2.tilanne.avain`

```text
Metallikappaleen massa on ${{m}}\,\text{g}$ ja tiheys ${{rho}}\,\text{g/cm}^{3}$. Mittalasissa on ensin vettä ${{v1}}\,\text{mL}$.
```

`variantit.tu-v2.tilanne.mutteri`

```text
Metalliosan massa on ${{m}}\,\text{g}$ ja tiheys ${{rho}}\,\text{g/cm}^{3}$. Mittalasissa on ensin vettä ${{v1}}\,\text{mL}$.
```

`variantit.tu-v2.kysymys`

```text
Kappale upotetaan veteen. Laske uusi lukema yksikössä $\text{mL}$.
```

`variantit.tu-v2.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $m={{m}}\,\text{g}$, $\rho={{rho}}\,\text{g/cm}^{3}$, $V_1={{v1}}\,\text{mL}$. Kysytty: uusi lukema $V_2$.
```

`variantit.tu-v2.ratkaisu.2`

```text
**Periaate.** Upotettu kappale nostaa veden pintaa oman tilavuutensa verran.
```

`variantit.tu-v2.ratkaisu.3`

```text
**Kaava.** $V=\dfrac{m}{\rho}$, joten $V_2=V_1+\dfrac{m}{\rho}$
```

`variantit.tu-v2.ratkaisu.4`

```text
**Muunnokset.** $\dfrac{\text{g}}{\text{g/cm}^{3}}=\text{cm}^{3}=\text{mL}$.
```

`variantit.tu-v2.ratkaisu.5`

```text
**Laskeminen.** $V_2={{v1}}\,\text{mL}+\dfrac{ {{m}} }{ {{rho}} }\,\text{mL}$
```

`variantit.tu-v2.ratkaisu.6`

```text
**Vastaus.** $V_2={{a}}\,\text{mL}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
```

`variantit.tu-v2.ratkaisu.7`

```text
**Onko järkevä?** Uusi lukema on suurempi kuin ${{v1}}\,\text{mL}$.
```

`variantit.tu-v2.kuva_alt`

```text
Kaksi mittalasia. Veden pinta on ensin V alaindeksillä 1. Kun kappale upotetaan, pinta nousee arvoon V alaindeksillä 2.
```

`virheet.tu-rho-ei-erotusta`

```text
Jaoit koko lukemalla $V_2$. Kappaleen tilavuus on vain pinnan nousu $V_2-V_1$.
```

`virheet.tu-rho-summa`

```text
Laskit lukemat yhteen. Vähennä $V_2-V_1$.
```

`virheet.tu-m-ei-erotusta`

```text
Käytä pinnan nousua $V_2-V_1$, älä koko lukemaa $V_2$.
```

`virheet.tu-m-summa`

```text
Laskit lukemat yhteen. Vähennä $V_2-V_1$.
```

`virheet.tu-v2-ei-alkutilavuutta`

```text
Tämä on vain kappaleen tilavuus. Lisää siihen $V_1$.
```

`virheet.tu-v2-kertolasku`

```text
Jaa massa tiheydellä: $V=m/\rho$.
```

## fy9-r-suhteellinen-epavarmuus

Kuvat: [fy9-rutiini-suhteellinen-epavarmuus.webp](../../../assets/pics/fy9/fy9-rutiini-suhteellinen-epavarmuus.webp)

![suhteellinen-epavarmuus](kuvat/suhteellinen-epavarmuus.png)

### fi

`nimi`

```text
Suhteellinen epävarmuus
```

`variantit.se-pros.tilanne.poyta`

```text
Pöytälevyn pituudeksi mitattiin ${{x}}\,\text{cm}$, ja mittauksen absoluuttinen epävarmuus on ${{dx}}\,\text{mm}$.
```

`variantit.se-pros.tilanne.putki`

```text
Lasiputken pituudeksi mitattiin ${{x}}\,\text{cm}$, ja mittauksen absoluuttinen epävarmuus on ${{dx}}\,\text{mm}$.
```

`variantit.se-pros.kysymys`

```text
Laske pituuden suhteellinen epävarmuus prosentteina.
```

`variantit.se-pros.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $x={{x}}\,\text{cm}$, $\Delta x={{dx}}\,\text{mm}$. Kysytty: suhteellinen epävarmuus $\varepsilon$.
```

`variantit.se-pros.ratkaisu.2`

```text
**Periaate.** Suhteellinen epävarmuus kertoo, kuinka suuri absoluuttinen epävarmuus on mitattuun arvoon verrattuna.
```

`variantit.se-pros.ratkaisu.3`

```text
**Kaava.** $\varepsilon=\dfrac{\Delta x}{x}$
```

`variantit.se-pros.ratkaisu.4`

```text
**Muunnokset.** Yksiköiden pitää olla samat: ${{dx}}\,\text{mm}=\dfrac{ {{dx}} }{10}\,\text{cm}$.
```

`variantit.se-pros.ratkaisu.5`

```text
**Sijoitus.** $\varepsilon=\dfrac{ {{dx}}/10\,\text{cm} }{ {{x}}\,\text{cm} }\cdot100\,\%$
```

`variantit.se-pros.ratkaisu.6`

```text
**Vastaus.** $\varepsilon={{a}}\,\%$. Suhteellinen epävarmuus ilmoitetaan yleensä kahdella merkitsevällä numerolla, joten vastauksessa on {{sn}}.
```

`variantit.se-pros.ratkaisu.7`

```text
**Järkevyys.** Hyvällä viivaimella mitatun pituuden suhteellinen epävarmuus on pieni, muutama prosentti tai vähemmän.
```

`variantit.se-pros.kuva_alt`

```text
Viivain ja sillä mitattava sauva. Sauvan pituus on x, ja pään lukemisen epävarmuus on delta x.
```

`variantit.se-abs.tilanne.poyta`

```text
Pöytälevyn pituus on ${{x}}\,\text{cm}$, ja sen suhteellinen epävarmuus on ${{eps}}\,\%$.
```

`variantit.se-abs.tilanne.putki`

```text
Lasiputken pituus on ${{x}}\,\text{cm}$, ja sen suhteellinen epävarmuus on ${{eps}}\,\%$.
```

`variantit.se-abs.kysymys`

```text
Laske pituuden absoluuttinen epävarmuus yksikössä $\text{mm}$.
```

`variantit.se-abs.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $x={{x}}\,\text{cm}$, $\varepsilon={{eps}}\,\%$. Kysytty: absoluuttinen epävarmuus $\Delta x$.
```

`variantit.se-abs.ratkaisu.2`

```text
**Periaate.** Absoluuttinen epävarmuus on suhteellisen epävarmuuden osoittama osa mitatusta arvosta.
```

`variantit.se-abs.ratkaisu.3`

```text
**Kaava.** $\varepsilon=\dfrac{\Delta x}{x}\;\Rightarrow\;\Delta x=\varepsilon x$
```

`variantit.se-abs.ratkaisu.4`

```text
**Muunnokset.** $\varepsilon=\dfrac{ {{eps}} }{100}$ ja ${{x}}\,\text{cm}={{x}}\cdot10\,\text{mm}$.
```

`variantit.se-abs.ratkaisu.5`

```text
**Sijoitus.** $\Delta x=\dfrac{ {{eps}} }{100}\cdot{{x}}\cdot10\,\text{mm}$
```

`variantit.se-abs.ratkaisu.6`

```text
**Vastaus.** $\Delta x={{a}}\,\text{mm}$. Epätarkimmassa annetussa luvussa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.se-abs.ratkaisu.7`

```text
**Järkevyys.** Absoluuttinen epävarmuus on pieni verrattuna pituuteen.
```

`variantit.se-abs.kuva_alt`

```text
Viivain ja sillä mitattava sauva. Sauvan pituus on x, ja pään lukemisen epävarmuus on delta x.
```

`variantit.se-x.tilanne.poyta`

```text
Erään mittauksen absoluuttinen epävarmuus on ${{dx}}\,\text{mm}$ ja suhteellinen epävarmuus ${{eps}}\,\%$. Mitattu suure on metallisauvan pituus.
```

`variantit.se-x.tilanne.putki`

```text
Erään mittauksen absoluuttinen epävarmuus on ${{dx}}\,\text{mm}$ ja suhteellinen epävarmuus ${{eps}}\,\%$. Mitattu suure on lasiputken pituus.
```

`variantit.se-x.kysymys`

```text
Laske pituus yksikössä $\text{cm}$.
```

`variantit.se-x.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $\Delta x={{dx}}\,\text{mm}$, $\varepsilon={{eps}}\,\%$. Kysytty: pituus $x$.
```

`variantit.se-x.ratkaisu.2`

```text
**Periaate.** Suhteellinen epävarmuus on absoluuttisen epävarmuuden osuus pituudesta, joten pituus voidaan ratkaista.
```

`variantit.se-x.ratkaisu.3`

```text
**Kaava.** $\varepsilon=\dfrac{\Delta x}{x}\;\Rightarrow\;x=\dfrac{\Delta x}{\varepsilon}$
```

`variantit.se-x.ratkaisu.4`

```text
**Muunnokset.** $\varepsilon=\dfrac{ {{eps}} }{100}$ ja ${{dx}}\,\text{mm}=\dfrac{ {{dx}} }{10}\,\text{cm}$.
```

`variantit.se-x.ratkaisu.5`

```text
**Sijoitus.** $x=\dfrac{ {{dx}}/10 }{ {{eps}}/100 }\,\text{cm}$
```

`variantit.se-x.ratkaisu.6`

```text
**Vastaus.** $x={{a}}\,\text{cm}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.se-x.ratkaisu.7`

```text
**Järkevyys.** Takaisin laskettuna $\Delta x/x$ antaa annetun suhteellisen epävarmuuden.
```

`variantit.se-x.kuva_alt`

```text
Viivain ja sillä mitattava sauva. Sauvan pituus on x, ja pään lukemisen epävarmuus on delta x.
```

`virheet.se-pros-ei-muunnosta`

```text
Yksiköt ovat eri: $\Delta x$ on millimetreinä ja $x$ senttimetreinä. Muunna samaan yksikköön ennen jakoa.
```

`virheet.se-pros-kaanteinen`

```text
Jako on väärin päin. Epävarmuus $\Delta x$ jaetaan mitatulla arvolla $x$.
```

`virheet.se-abs-ei-prosentteja`

```text
Prosentti puuttuu: ${{eps}}\,\%$ on sadasosia, joten se jaetaan luvulla $100$.
```

`virheet.se-abs-ei-muunnosta`

```text
Tulos on senttimetreinä. Muunna se millimetreiksi.
```

`virheet.se-x-ei-muunnosta`

```text
Yksiköt ja prosentti jäivät muuntamatta. Muuta prosentti sadasosiksi ja millimetrit senttimetreiksi.
```

`virheet.se-x-kertolasku`

```text
Kerroit epävarmuudet keskenään. Pituus on $x=\Delta x/\varepsilon$.
```

### en

`nimi`

```text
Relative uncertainty
```

`variantit.se-pros.tilanne.poyta`

```text
The length of a table top was measured as ${{x}}\,\text{cm}$, and the absolute uncertainty of the measurement is ${{dx}}\,\text{mm}$.
```

`variantit.se-pros.tilanne.putki`

```text
The length of a glass tube was measured as ${{x}}\,\text{cm}$, and the absolute uncertainty of the measurement is ${{dx}}\,\text{mm}$.
```

`variantit.se-pros.kysymys`

```text
Calculate the relative uncertainty of the length as a percentage.
```

`variantit.se-pros.ratkaisu.1`

```text
**Given and asked.** Given: $x={{x}}\,\text{cm}$, $\Delta x={{dx}}\,\text{mm}$. Asked: the relative uncertainty $\varepsilon$.
```

`variantit.se-pros.ratkaisu.2`

```text
**Principle.** The relative uncertainty tells how large the absolute uncertainty is compared with the measured value.
```

`variantit.se-pros.ratkaisu.3`

```text
**Formula.** $\varepsilon=\dfrac{\Delta x}{x}$
```

`variantit.se-pros.ratkaisu.4`

```text
**Conversions.** The units must be the same: ${{dx}}\,\text{mm}=\dfrac{ {{dx}} }{10}\,\text{cm}$.
```

`variantit.se-pros.ratkaisu.5`

```text
**Substitution.** $\varepsilon=\dfrac{ {{dx}}/10\,\text{cm} }{ {{x}}\,\text{cm} }\cdot100\,\%$
```

`variantit.se-pros.ratkaisu.6`

```text
**Answer.** $\varepsilon={{a}}\,\%$. A relative uncertainty is usually given to two significant figures, so the answer has {{sn}}.
```

`variantit.se-pros.ratkaisu.7`

```text
**Reasonableness.** A length measured with a good ruler has a small relative uncertainty, a few per cent or less.
```

`variantit.se-pros.kuva_alt`

```text
A ruler and a rod being measured. The length of the rod is x and the uncertainty of reading its end is delta x.
```

`variantit.se-abs.tilanne.poyta`

```text
The length of a table top is ${{x}}\,\text{cm}$, and its relative uncertainty is ${{eps}}\,\%$.
```

`variantit.se-abs.tilanne.putki`

```text
The length of a glass tube is ${{x}}\,\text{cm}$, and its relative uncertainty is ${{eps}}\,\%$.
```

`variantit.se-abs.kysymys`

```text
Calculate the absolute uncertainty of the length in $\text{mm}$.
```

`variantit.se-abs.ratkaisu.1`

```text
**Given and asked.** Given: $x={{x}}\,\text{cm}$, $\varepsilon={{eps}}\,\%$. Asked: the absolute uncertainty $\Delta x$.
```

`variantit.se-abs.ratkaisu.2`

```text
**Principle.** The absolute uncertainty is the share of the measured value given by the relative uncertainty.
```

`variantit.se-abs.ratkaisu.3`

```text
**Formula.** $\varepsilon=\dfrac{\Delta x}{x}\;\Rightarrow\;\Delta x=\varepsilon x$
```

`variantit.se-abs.ratkaisu.4`

```text
**Conversions.** $\varepsilon=\dfrac{ {{eps}} }{100}$ and ${{x}}\,\text{cm}={{x}}\cdot10\,\text{mm}$.
```

`variantit.se-abs.ratkaisu.5`

```text
**Substitution.** $\Delta x=\dfrac{ {{eps}} }{100}\cdot{{x}}\cdot10\,\text{mm}$
```

`variantit.se-abs.ratkaisu.6`

```text
**Answer.** $\Delta x={{a}}\,\text{mm}$. The least precise given value has {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.se-abs.ratkaisu.7`

```text
**Reasonableness.** The absolute uncertainty is small compared with the length.
```

`variantit.se-abs.kuva_alt`

```text
A ruler and a rod being measured. The length of the rod is x and the uncertainty of reading its end is delta x.
```

`variantit.se-x.tilanne.poyta`

```text
A measurement has an absolute uncertainty of ${{dx}}\,\text{mm}$ and a relative uncertainty of ${{eps}}\,\%$. The measured quantity is the length of a metal rod.
```

`variantit.se-x.tilanne.putki`

```text
A measurement has an absolute uncertainty of ${{dx}}\,\text{mm}$ and a relative uncertainty of ${{eps}}\,\%$. The measured quantity is the length of a glass tube.
```

`variantit.se-x.kysymys`

```text
Calculate the length in $\text{cm}$.
```

`variantit.se-x.ratkaisu.1`

```text
**Given and asked.** Given: $\Delta x={{dx}}\,\text{mm}$, $\varepsilon={{eps}}\,\%$. Asked: the length $x$.
```

`variantit.se-x.ratkaisu.2`

```text
**Principle.** The relative uncertainty is the absolute uncertainty as a share of the length, so the length can be solved.
```

`variantit.se-x.ratkaisu.3`

```text
**Formula.** $\varepsilon=\dfrac{\Delta x}{x}\;\Rightarrow\;x=\dfrac{\Delta x}{\varepsilon}$
```

`variantit.se-x.ratkaisu.4`

```text
**Conversions.** $\varepsilon=\dfrac{ {{eps}} }{100}$ and ${{dx}}\,\text{mm}=\dfrac{ {{dx}} }{10}\,\text{cm}$.
```

`variantit.se-x.ratkaisu.5`

```text
**Substitution.** $x=\dfrac{ {{dx}}/10 }{ {{eps}}/100 }\,\text{cm}$
```

`variantit.se-x.ratkaisu.6`

```text
**Answer.** $x={{a}}\,\text{cm}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.se-x.ratkaisu.7`

```text
**Reasonableness.** Working backwards, $\Delta x/x$ gives the stated relative uncertainty.
```

`variantit.se-x.kuva_alt`

```text
A ruler and a rod being measured. The length of the rod is x and the uncertainty of reading its end is delta x.
```

`virheet.se-pros-ei-muunnosta`

```text
The units differ: $\Delta x$ is in millimetres and $x$ in centimetres. Convert to the same unit before dividing.
```

`virheet.se-pros-kaanteinen`

```text
The division is the wrong way round. The uncertainty $\Delta x$ is divided by the measured value $x$.
```

`virheet.se-abs-ei-prosentteja`

```text
The per cent is missing: ${{eps}}\,\%$ means hundredths, so divide by $100$.
```

`virheet.se-abs-ei-muunnosta`

```text
The result is in centimetres. Convert it to millimetres.
```

`virheet.se-x-ei-muunnosta`

```text
The units and the per cent were not converted. Change the per cent to hundredths and millimetres to centimetres.
```

`virheet.se-x-kertolasku`

```text
You multiplied the uncertainties together. The length is $x=\Delta x/\varepsilon$.
```

### fi-easy

`nimi`

```text
Suhteellinen epävarmuus
```

`variantit.se-pros.tilanne.poyta`

```text
Pöydän levyn pituus on mittauksen mukaan ${{x}}\,\text{cm}$. Mittauksen absoluuttinen epävarmuus (arvio siitä, kuinka suuri virhe voi olla) on ${{dx}}\,\text{mm}$.
```

`variantit.se-pros.tilanne.putki`

```text
Lasiputken pituus on mittauksen mukaan ${{x}}\,\text{cm}$. Mittauksen absoluuttinen epävarmuus (arvio siitä, kuinka suuri virhe voi olla) on ${{dx}}\,\text{mm}$.
```

`variantit.se-pros.kysymys`

```text
Laske suhteellinen epävarmuus prosentteina.
```

`variantit.se-pros.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $x={{x}}\,\text{cm}$, $\Delta x={{dx}}\,\text{mm}$. Kysytty: suhteellinen epävarmuus $\varepsilon$.
```

`variantit.se-pros.ratkaisu.2`

```text
**Periaate.** Suhteellinen epävarmuus kertoo, kuinka suuri epävarmuus on verrattuna mitattuun pituuteen.
```

`variantit.se-pros.ratkaisu.3`

```text
**Kaava.** $\varepsilon=\dfrac{\Delta x}{x}$
```

`variantit.se-pros.ratkaisu.4`

```text
**Muunnokset.** Yksiköiden pitää olla samat: ${{dx}}\,\text{mm}=\dfrac{ {{dx}} }{10}\,\text{cm}$.
```

`variantit.se-pros.ratkaisu.5`

```text
**Laskeminen.** $\varepsilon=\dfrac{ {{dx}}/10\,\text{cm} }{ {{x}}\,\text{cm} }\cdot100\,\%$
```

`variantit.se-pros.ratkaisu.6`

```text
**Vastaus.** $\varepsilon={{a}}\,\%$. Suhteellisessa epävarmuudessa on yleensä kaksi merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.se-pros.ratkaisu.7`

```text
**Onko järkevä?** Viivaimella mitatun pituuden suhteellinen epävarmuus on pieni.
```

`variantit.se-pros.kuva_alt`

```text
Viivain ja mitattava sauva. Sauvan pituus on x. Pään lukemisen epävarmuus on delta x.
```

`variantit.se-abs.tilanne.poyta`

```text
Pöydän levyn pituus on ${{x}}\,\text{cm}$. Suhteellinen epävarmuus on ${{eps}}\,\%$.
```

`variantit.se-abs.tilanne.putki`

```text
Lasiputken pituus on ${{x}}\,\text{cm}$. Suhteellinen epävarmuus on ${{eps}}\,\%$.
```

`variantit.se-abs.kysymys`

```text
Laske absoluuttinen epävarmuus (arvio siitä, kuinka suuri virhe voi olla) yksikössä $\text{mm}$.
```

`variantit.se-abs.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $x={{x}}\,\text{cm}$, $\varepsilon={{eps}}\,\%$. Kysytty: absoluuttinen epävarmuus $\Delta x$.
```

`variantit.se-abs.ratkaisu.2`

```text
**Periaate.** Absoluuttinen epävarmuus on suhteellisen epävarmuuden verran mitatusta pituudesta.
```

`variantit.se-abs.ratkaisu.3`

```text
**Kaava.** $\varepsilon=\dfrac{\Delta x}{x}\;\Rightarrow\;\Delta x=\varepsilon x$
```

`variantit.se-abs.ratkaisu.4`

```text
**Muunnokset.** $\varepsilon=\dfrac{ {{eps}} }{100}$ ja ${{x}}\,\text{cm}={{x}}\cdot10\,\text{mm}$.
```

`variantit.se-abs.ratkaisu.5`

```text
**Laskeminen.** $\Delta x=\dfrac{ {{eps}} }{100}\cdot{{x}}\cdot10\,\text{mm}$
```

`variantit.se-abs.ratkaisu.6`

```text
**Vastaus.** $\Delta x={{a}}\,\text{mm}$. Epätarkimmassa annetussa luvussa on {{sn}} merkitsevää numeroa (tarkkuutta kertovaa numeroa), joten vastauksessa on {{sn}}.
```

`variantit.se-abs.ratkaisu.7`

```text
**Onko järkevä?** Epävarmuus on pieni verrattuna pituuteen.
```

`variantit.se-abs.kuva_alt`

```text
Viivain ja mitattava sauva. Sauvan pituus on x. Pään lukemisen epävarmuus on delta x.
```

`variantit.se-x.tilanne.poyta`

```text
Mittauksen absoluuttinen epävarmuus on ${{dx}}\,\text{mm}$ ja suhteellinen epävarmuus ${{eps}}\,\%$. Mitattiin metallisauvan pituus.
```

`variantit.se-x.tilanne.putki`

```text
Mittauksen absoluuttinen epävarmuus on ${{dx}}\,\text{mm}$ ja suhteellinen epävarmuus ${{eps}}\,\%$. Mitattiin lasiputken pituus.
```

`variantit.se-x.kysymys`

```text
Laske pituus yksikössä $\text{cm}$.
```

`variantit.se-x.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $\Delta x={{dx}}\,\text{mm}$, $\varepsilon={{eps}}\,\%$. Kysytty: pituus $x$.
```

`variantit.se-x.ratkaisu.2`

```text
**Periaate.** Suhteellinen epävarmuus on epävarmuuden osuus pituudesta. Siitä voidaan ratkaista pituus.
```

`variantit.se-x.ratkaisu.3`

```text
**Kaava.** $\varepsilon=\dfrac{\Delta x}{x}\;\Rightarrow\;x=\dfrac{\Delta x}{\varepsilon}$
```

`variantit.se-x.ratkaisu.4`

```text
**Muunnokset.** $\varepsilon=\dfrac{ {{eps}} }{100}$ ja ${{dx}}\,\text{mm}=\dfrac{ {{dx}} }{10}\,\text{cm}$.
```

`variantit.se-x.ratkaisu.5`

```text
**Laskeminen.** $x=\dfrac{ {{dx}}/10 }{ {{eps}}/100 }\,\text{cm}$
```

`variantit.se-x.ratkaisu.6`

```text
**Vastaus.** $x={{a}}\,\text{cm}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
```

`variantit.se-x.ratkaisu.7`

```text
**Onko järkevä?** Kun lasket $\Delta x/x$ tällä pituudella, saat annetun suhteellisen epävarmuuden.
```

`variantit.se-x.kuva_alt`

```text
Viivain ja mitattava sauva. Sauvan pituus on x. Pään lukemisen epävarmuus on delta x.
```

`virheet.se-pros-ei-muunnosta`

```text
Yksiköt ovat eri: $\Delta x$ on millimetreinä ja $x$ senttimetreinä. Muunna samaan yksikköön ennen jakolaskua.
```

`virheet.se-pros-kaanteinen`

```text
Jaa epävarmuus $\Delta x$ mitatulla arvolla $x$.
```

`virheet.se-abs-ei-prosentteja`

```text
Prosentit puuttuvat: ${{eps}}\,\%$ tarkoittaa sadasosia. Jaa luvulla $100$.
```

`virheet.se-abs-ei-muunnosta`

```text
Tulos on senttimetreinä. Muunna millimetreiksi.
```

`virheet.se-x-ei-muunnosta`

```text
Muuta prosentit sadasosiksi ja millimetrit senttimetreiksi.
```

`virheet.se-x-kertolasku`

```text
Jaa $\Delta x$ suhteellisella epävarmuudella: $x=\Delta x/\varepsilon$.
```

## fy9-r-liukukitka

Kuvat: [fy9-rutiini-liukukitka-veto.webp](../../../assets/pics/fy9/fy9-rutiini-liukukitka-veto.webp), [fy9-rutiini-liukukitka.webp](../../../assets/pics/fy9/fy9-rutiini-liukukitka.webp)

![liukukitka](kuvat/liukukitka-veto.png)

![liukukitka](kuvat/liukukitka.png)

### fi

`nimi`

```text
Liukukitka vaakatasossa
```

`variantit.lk-f.tilanne.laatikko`

```text
Laatikkoa vedetään vaakasuoralla voimalla vaakasuoraa lattiaa pitkin tasaisella nopeudella. Laatikon massa on ${{m}}\,\text{kg}$, ja liukukitkakerroin on ${{mu}}$.
```

`variantit.lk-f.tilanne.kelkka`

```text
Kelkkaa vedetään vaakasuoralla voimalla vaakasuoraa lunta pitkin tasaisella nopeudella. Kelkan massa on ${{m}}\,\text{kg}$, ja liukukitkakerroin on ${{mu}}$.
```

`variantit.lk-f.kysymys`

```text
Laske liukukitkan suuruus.
```

`variantit.lk-f.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $\mu={{mu}}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: liukukitka $F_\mu$.
```

`variantit.lk-f.ratkaisu.2`

```text
**Periaate.** Pystysuunnassa ei ole kiihtyvyyttä, joten tukivoima $N$ on yhtä suuri kuin paino $G=mg$.
```

`variantit.lk-f.ratkaisu.3`

```text
**Kaava.** $F_\mu=\mu N=\mu mg$
```

`variantit.lk-f.ratkaisu.4`

```text
**Muunnokset.** Muunnoksia ei tarvita.
```

`variantit.lk-f.ratkaisu.5`

```text
**Sijoitus.** $F_\mu={{mu}}\cdot{{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^{2}$
```

`variantit.lk-f.ratkaisu.6`

```text
**Vastaus.** $F_\mu={{a}}\,\text{N}$. Epätarkimmassa annetussa luvussa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.lk-f.ratkaisu.7`

```text
**Järkevyys.** Kitkavoima on painoa pienempi, koska $\mu<1$.
```

`variantit.lk-f.kuva_alt`

```text
Laatikko vaakasuoralla lattialla: vetävä voima F eteen, liukukitka F mu taakse, tukivoima N ylös ja paino G alas.
```

`variantit.lk-m.tilanne.laatikko`

```text
Laatikkoa vedetään vaakasuoraa lattiaa pitkin tasaisella nopeudella vaakasuoralla voimalla ${{F}}\,\text{N}$. Liukukitkakerroin on ${{mu}}$.
```

`variantit.lk-m.tilanne.kelkka`

```text
Kelkkaa vedetään vaakasuoraa lunta pitkin tasaisella nopeudella vaakasuoralla voimalla ${{F}}\,\text{N}$. Liukukitkakerroin on ${{mu}}$.
```

`variantit.lk-m.kysymys`

```text
Laske kappaleen massa.
```

`variantit.lk-m.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $F={{F}}\,\text{N}$, $\mu={{mu}}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: massa $m$.
```

`variantit.lk-m.ratkaisu.2`

```text
**Periaate.** Nopeus on vakio, joten vetävä voima ja liukukitka ovat yhtä suuret.
```

`variantit.lk-m.ratkaisu.3`

```text
**Kaava.** $F=F_\mu=\mu mg\;\Rightarrow\;m=\dfrac{F}{\mu g}$
```

`variantit.lk-m.ratkaisu.4`

```text
**Muunnokset.** $\text{N}=\text{kg}\cdot\text{m/s}^{2}$, joten tulos on kilogrammoina.
```

`variantit.lk-m.ratkaisu.5`

```text
**Sijoitus.** $m=\dfrac{ {{F}}\,\text{N} }{ {{mu}}\cdot{{g}}\,\text{m/s}^{2} }$
```

`variantit.lk-m.ratkaisu.6`

```text
**Vastaus.** $m={{a}}\,\text{kg}$. Epätarkimmassa annetussa luvussa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.lk-m.ratkaisu.7`

```text
**Järkevyys.** Takaisin laskettuna $\mu mg$ antaa suunnilleen annetun voiman.
```

`variantit.lk-m.kuva_alt`

```text
Laatikko vaakasuoralla lattialla: vetävä voima F eteen, liukukitka F mu taakse, tukivoima N ylös ja paino G alas.
```

`variantit.lk-veto.tilanne.laatikko`

```text
Laatikkoa vedetään vaakasuoraa lattiaa pitkin. Sen massa on ${{m}}\,\text{kg}$, liukukitkakerroin ${{mu}}$ ja kiihtyvyys ${{k}}\,\text{m/s}^{2}$.
```

`variantit.lk-veto.tilanne.kelkka`

```text
Kelkkaa vedetään vaakasuoraa lunta pitkin. Sen massa on ${{m}}\,\text{kg}$, liukukitkakerroin ${{mu}}$ ja kiihtyvyys ${{k}}\,\text{m/s}^{2}$.
```

`variantit.lk-veto.kysymys`

```text
Laske vaakasuoran vetävän voiman suuruus.
```

`variantit.lk-veto.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $\mu={{mu}}$, $a={{k}}\,\text{m/s}^{2}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: vetävä voima $F$.
```

`variantit.lk-veto.ratkaisu.2`

```text
**Periaate.** Newtonin II lain mukaan vaakasuoran kokonaisvoiman suuruus on $ma$. Kokonaisvoima on vetävän voiman ja liukukitkan erotus.
```

`variantit.lk-veto.ratkaisu.3`

```text
**Kaava.** $F-F_\mu=ma\;\Rightarrow\;F=\mu mg+ma$
```

`variantit.lk-veto.ratkaisu.4`

```text
**Muunnokset.** Muunnoksia ei tarvita.
```

`variantit.lk-veto.ratkaisu.5`

```text
**Sijoitus.** $F={{mu}}\cdot{{m}}\cdot{{g}}\,\text{N}+{{m}}\cdot{{k}}\,\text{N}$
```

`variantit.lk-veto.ratkaisu.6`

```text
**Vastaus.** $F={{a}}\,\text{N}$. Epätarkimmassa annetussa luvussa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.lk-veto.ratkaisu.7`

```text
**Järkevyys.** Vetävä voima on suurempi kuin kitka, koska kappale kiihtyy.
```

`variantit.lk-veto.kuva_alt`

```text
Laatikko vaakasuoralla lattialla: vetävä voima F eteen, liukukitka F mu taakse, tukivoima N ylös ja paino G alas.
```

`virheet.lk-f-ei-g`

```text
Massa ei ole voima. Tukivoima on $N=mg$, joten $g$ puuttuu.
```

`virheet.lk-f-paino`

```text
Laskit painon. Kitka on vain $\mu$-kertainen osa tukivoimasta: $F_\mu=\mu N$.
```

`virheet.lk-m-ei-g`

```text
Massa ei ole $F/\mu$, koska se olisi voima. Jaa myös luvulla $g$.
```

`virheet.lk-m-kertolasku`

```text
Kitkakerroin on jakajassa: $m=F/(\mu g)$.
```

`virheet.lk-veto-ei-kiihtyvyytta`

```text
Laskit vain kitkan. Kiihdyttämiseen tarvitaan lisäksi voima $ma$.
```

`virheet.lk-veto-ei-kitkaa`

```text
Laskit vain $ma$. Vetävän voiman pitää lisäksi voittaa liukukitka $\mu mg$.
```

### en

`nimi`

```text
Sliding friction on a level floor
```

`variantit.lk-f.tilanne.laatikko`

```text
A box is pulled by a horizontal force along a level floor at a constant velocity. The box has a mass of ${{m}}\,\text{kg}$ and the coefficient of sliding friction is ${{mu}}$.
```

`variantit.lk-f.tilanne.kelkka`

```text
A sled is pulled by a horizontal force along level snow at a constant velocity. The sled has a mass of ${{m}}\,\text{kg}$ and the coefficient of sliding friction is ${{mu}}$.
```

`variantit.lk-f.kysymys`

```text
Calculate the magnitude of the sliding friction.
```

`variantit.lk-f.ratkaisu.1`

```text
**Given and asked.** Given: $m={{m}}\,\text{kg}$, $\mu={{mu}}$, $g={{g}}\,\text{m/s}^{2}$. Asked: the sliding friction $F_\mu$.
```

`variantit.lk-f.ratkaisu.2`

```text
**Principle.** There is no vertical acceleration, so the normal force $N$ equals the weight $G=mg$.
```

`variantit.lk-f.ratkaisu.3`

```text
**Formula.** $F_\mu=\mu N=\mu mg$
```

`variantit.lk-f.ratkaisu.4`

```text
**Conversions.** No conversions are needed.
```

`variantit.lk-f.ratkaisu.5`

```text
**Substitution.** $F_\mu={{mu}}\cdot{{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^{2}$
```

`variantit.lk-f.ratkaisu.6`

```text
**Answer.** $F_\mu={{a}}\,\text{N}$. The least precise given value has {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.lk-f.ratkaisu.7`

```text
**Reasonableness.** The friction is smaller than the weight, because $\mu<1$.
```

`variantit.lk-f.kuva_alt`

```text
A box on a level floor: the pulling force F forwards, sliding friction F mu backwards, the normal force N up and the weight G down.
```

`variantit.lk-m.tilanne.laatikko`

```text
A box is pulled along a level floor at a constant velocity by a horizontal force of ${{F}}\,\text{N}$. The coefficient of sliding friction is ${{mu}}$.
```

`variantit.lk-m.tilanne.kelkka`

```text
A sled is pulled along level snow at a constant velocity by a horizontal force of ${{F}}\,\text{N}$. The coefficient of sliding friction is ${{mu}}$.
```

`variantit.lk-m.kysymys`

```text
Calculate the mass of the object.
```

`variantit.lk-m.ratkaisu.1`

```text
**Given and asked.** Given: $F={{F}}\,\text{N}$, $\mu={{mu}}$, $g={{g}}\,\text{m/s}^{2}$. Asked: the mass $m$.
```

`variantit.lk-m.ratkaisu.2`

```text
**Principle.** The velocity is constant, so the pulling force and the sliding friction are equal.
```

`variantit.lk-m.ratkaisu.3`

```text
**Formula.** $F=F_\mu=\mu mg\;\Rightarrow\;m=\dfrac{F}{\mu g}$
```

`variantit.lk-m.ratkaisu.4`

```text
**Conversions.** $\text{N}=\text{kg}\cdot\text{m/s}^{2}$, so the result is in kilograms.
```

`variantit.lk-m.ratkaisu.5`

```text
**Substitution.** $m=\dfrac{ {{F}}\,\text{N} }{ {{mu}}\cdot{{g}}\,\text{m/s}^{2} }$
```

`variantit.lk-m.ratkaisu.6`

```text
**Answer.** $m={{a}}\,\text{kg}$. The least precise given value has {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.lk-m.ratkaisu.7`

```text
**Reasonableness.** Working backwards, $\mu mg$ gives approximately the stated force.
```

`variantit.lk-m.kuva_alt`

```text
A box on a level floor: the pulling force F forwards, sliding friction F mu backwards, the normal force N up and the weight G down.
```

`variantit.lk-veto.tilanne.laatikko`

```text
A box is pulled along a level floor. Its mass is ${{m}}\,\text{kg}$, the coefficient of sliding friction is ${{mu}}$ and its acceleration is ${{k}}\,\text{m/s}^{2}$.
```

`variantit.lk-veto.tilanne.kelkka`

```text
A sled is pulled along level snow. Its mass is ${{m}}\,\text{kg}$, the coefficient of sliding friction is ${{mu}}$ and its acceleration is ${{k}}\,\text{m/s}^{2}$.
```

`variantit.lk-veto.kysymys`

```text
Calculate the magnitude of the horizontal pulling force.
```

`variantit.lk-veto.ratkaisu.1`

```text
**Given and asked.** Given: $m={{m}}\,\text{kg}$, $\mu={{mu}}$, $a={{k}}\,\text{m/s}^{2}$, $g={{g}}\,\text{m/s}^{2}$. Asked: the pulling force $F$.
```

`variantit.lk-veto.ratkaisu.2`

```text
**Principle.** By Newton's second law the net horizontal force is $ma$. The net force is the pulling force minus the sliding friction.
```

`variantit.lk-veto.ratkaisu.3`

```text
**Formula.** $F-F_\mu=ma\;\Rightarrow\;F=\mu mg+ma$
```

`variantit.lk-veto.ratkaisu.4`

```text
**Conversions.** No conversions are needed.
```

`variantit.lk-veto.ratkaisu.5`

```text
**Substitution.** $F={{mu}}\cdot{{m}}\cdot{{g}}\,\text{N}+{{m}}\cdot{{k}}\,\text{N}$
```

`variantit.lk-veto.ratkaisu.6`

```text
**Answer.** $F={{a}}\,\text{N}$. The least precise given value has {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.lk-veto.ratkaisu.7`

```text
**Reasonableness.** The pulling force is larger than the friction, because the object accelerates.
```

`variantit.lk-veto.kuva_alt`

```text
A box on a level floor: the pulling force F forwards, sliding friction F mu backwards, the normal force N up and the weight G down.
```

`virheet.lk-f-ei-g`

```text
Mass is not a force. The normal force is $N=mg$, so $g$ is missing.
```

`virheet.lk-f-paino`

```text
You calculated the weight. The friction is only $\mu$ times the normal force: $F_\mu=\mu N$.
```

`virheet.lk-m-ei-g`

```text
$F/\mu$ is a force, not a mass. Divide by $g$ as well.
```

`virheet.lk-m-kertolasku`

```text
The coefficient of friction is in the denominator: $m=F/(\mu g)$.
```

`virheet.lk-veto-ei-kiihtyvyytta`

```text
You calculated only the friction. Accelerating needs an extra force $ma$.
```

`virheet.lk-veto-ei-kitkaa`

```text
You calculated only $ma$. The pulling force must also overcome the friction $\mu mg$.
```

### fi-easy

`nimi`

```text
Liukukitka vaakasuoralla alustalla
```

`variantit.lk-f.tilanne.laatikko`

```text
Laatikkoa vedetään vaakasuoralla lattialla. Vetävä voima on vaakasuora. Nopeus pysyy samana. Laatikon massa on ${{m}}\,\text{kg}$ ja liukukitkakerroin ${{mu}}$.
```

`variantit.lk-f.tilanne.kelkka`

```text
Kelkkaa vedetään vaakasuoralla lumella. Vetävä voima on vaakasuora. Nopeus pysyy samana. Kelkan massa on ${{m}}\,\text{kg}$ ja liukukitkakerroin ${{mu}}$.
```

`variantit.lk-f.kysymys`

```text
Laske liukukitka.
```

`variantit.lk-f.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $\mu={{mu}}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: liukukitka $F_\mu$.
```

`variantit.lk-f.ratkaisu.2`

```text
**Periaate.** Kappale ei liiku ylös eikä alas. Siksi tukivoima $N$ on yhtä suuri kuin paino $G=mg$.
```

`variantit.lk-f.ratkaisu.3`

```text
**Kaava.** $F_\mu=\mu N=\mu mg$
```

`variantit.lk-f.ratkaisu.4`

```text
**Muunnokset.** Muunnoksia ei tarvita.
```

`variantit.lk-f.ratkaisu.5`

```text
**Laskeminen.** $F_\mu={{mu}}\cdot{{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^{2}$
```

`variantit.lk-f.ratkaisu.6`

```text
**Vastaus.** $F_\mu={{a}}\,\text{N}$. Epätarkimmassa annetussa luvussa on {{sn}} merkitsevää numeroa (tarkkuutta kertovaa numeroa), joten vastauksessa on {{sn}}.
```

`variantit.lk-f.ratkaisu.7`

```text
**Onko järkevä?** Kitka on pienempi kuin paino, koska $\mu<1$.
```

`variantit.lk-f.kuva_alt`

```text
Laatikko vaakasuoralla lattialla. Vetävä voima F eteen, liukukitka F mu taakse, tukivoima N ylös ja paino G alas.
```

`variantit.lk-m.tilanne.laatikko`

```text
Laatikkoa vedetään vaakasuoralla lattialla vaakasuoralla voimalla ${{F}}\,\text{N}$. Nopeus pysyy samana. Liukukitkakerroin on ${{mu}}$.
```

`variantit.lk-m.tilanne.kelkka`

```text
Kelkkaa vedetään vaakasuoralla lumella vaakasuoralla voimalla ${{F}}\,\text{N}$. Nopeus pysyy samana. Liukukitkakerroin on ${{mu}}$.
```

`variantit.lk-m.kysymys`

```text
Laske kappaleen massa.
```

`variantit.lk-m.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $F={{F}}\,\text{N}$, $\mu={{mu}}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: massa $m$.
```

`variantit.lk-m.ratkaisu.2`

```text
**Periaate.** Nopeus pysyy samana. Siksi vetävä voima on yhtä suuri kuin kitka.
```

`variantit.lk-m.ratkaisu.3`

```text
**Kaava.** $F=F_\mu=\mu mg\;\Rightarrow\;m=\dfrac{F}{\mu g}$
```

`variantit.lk-m.ratkaisu.4`

```text
**Muunnokset.** $\text{N}=\text{kg}\cdot\text{m/s}^{2}$, joten tulos on kilogrammoina.
```

`variantit.lk-m.ratkaisu.5`

```text
**Laskeminen.** $m=\dfrac{ {{F}}\,\text{N} }{ {{mu}}\cdot{{g}}\,\text{m/s}^{2} }$
```

`variantit.lk-m.ratkaisu.6`

```text
**Vastaus.** $m={{a}}\,\text{kg}$. Epätarkimmassa annetussa luvussa on {{sn}} merkitsevää numeroa (tarkkuutta kertovaa numeroa), joten vastauksessa on {{sn}}.
```

`variantit.lk-m.ratkaisu.7`

```text
**Onko järkevä?** Kun lasket $\mu mg$ tällä massalla, saat annetun voiman.
```

`variantit.lk-m.kuva_alt`

```text
Laatikko vaakasuoralla lattialla. Vetävä voima F eteen, liukukitka F mu taakse, tukivoima N ylös ja paino G alas.
```

`variantit.lk-veto.tilanne.laatikko`

```text
Laatikkoa vedetään vaakasuoralla lattialla. Massa on ${{m}}\,\text{kg}$, liukukitkakerroin ${{mu}}$ ja kiihtyvyys ${{k}}\,\text{m/s}^{2}$.
```

`variantit.lk-veto.tilanne.kelkka`

```text
Kelkkaa vedetään vaakasuoralla lumella. Massa on ${{m}}\,\text{kg}$, liukukitkakerroin ${{mu}}$ ja kiihtyvyys ${{k}}\,\text{m/s}^{2}$.
```

`variantit.lk-veto.kysymys`

```text
Laske vaakasuora vetävä voima.
```

`variantit.lk-veto.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $\mu={{mu}}$, $a={{k}}\,\text{m/s}^{2}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: vetävä voima $F$.
```

`variantit.lk-veto.ratkaisu.2`

```text
**Periaate.** Newtonin II laki: kokonaisvoima on $ma$. Kokonaisvoima on vetävä voima miinus kitka.
```

`variantit.lk-veto.ratkaisu.3`

```text
**Kaava.** $F-F_\mu=ma\;\Rightarrow\;F=\mu mg+ma$
```

`variantit.lk-veto.ratkaisu.4`

```text
**Muunnokset.** Muunnoksia ei tarvita.
```

`variantit.lk-veto.ratkaisu.5`

```text
**Laskeminen.** $F={{mu}}\cdot{{m}}\cdot{{g}}\,\text{N}+{{m}}\cdot{{k}}\,\text{N}$
```

`variantit.lk-veto.ratkaisu.6`

```text
**Vastaus.** $F={{a}}\,\text{N}$. Epätarkimmassa annetussa luvussa on {{sn}} merkitsevää numeroa (tarkkuutta kertovaa numeroa), joten vastauksessa on {{sn}}.
```

`variantit.lk-veto.ratkaisu.7`

```text
**Onko järkevä?** Vetävä voima on suurempi kuin kitka, koska kappale kiihtyy.
```

`variantit.lk-veto.kuva_alt`

```text
Laatikko vaakasuoralla lattialla. Vetävä voima F eteen, liukukitka F mu taakse, tukivoima N ylös ja paino G alas.
```

`virheet.lk-f-ei-g`

```text
Massa ei ole voima. Tukivoima on $N=mg$, joten $g$ puuttuu.
```

`virheet.lk-f-paino`

```text
Tämä on paino. Kitka on vain $\mu$ kertaa tukivoima: $F_\mu=\mu N$.
```

`virheet.lk-m-ei-g`

```text
$F/\mu$ on voima eikä massa. Jaa myös luvulla $g$.
```

`virheet.lk-m-kertolasku`

```text
Kitkakertoimella jaetaan: $m=F/(\mu g)$.
```

`virheet.lk-veto-ei-kiihtyvyytta`

```text
Tämä on vain kitka. Lisää vielä $ma$.
```

`virheet.lk-veto-ei-kitkaa`

```text
Tämä on vain $ma$. Lisää vielä kitka $\mu mg$.
```

## fy9-r-noste

Kuvat: [fy9-rutiini-noste.webp](../../../assets/pics/fy9/fy9-rutiini-noste.webp)

![noste](kuvat/noste.png)

### fi

`nimi`

```text
Noste
```

`variantit.no-f.tilanne.vesi`

```text
Kappale, jonka tilavuus on ${{vk}}\,\text{dm}^{3}$, on kokonaan upotettuna veteen. Veden tiheys on ${{rho}}\,\text{kg/m}^{3}$.
```

`variantit.no-f.tilanne.etanoli`

```text
Kappale, jonka tilavuus on ${{vk}}\,\text{dm}^{3}$, on kokonaan upotettuna etanoliin. Etanolin tiheys on ${{rho}}\,\text{kg/m}^{3}$.
```

`variantit.no-f.kysymys`

```text
Laske kappaleeseen vaikuttava noste.
```

`variantit.no-f.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $\rho={{rho}}\,\text{kg/m}^{3}$, $V={{vk}}\,\text{dm}^{3}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: noste $F_\text{n}$.
```

`variantit.no-f.ratkaisu.2`

```text
**Periaate.** Noste on yhtä suuri kuin kappaleen syrjäyttämän nesteen paino.
```

`variantit.no-f.ratkaisu.3`

```text
**Kaava.** $F_\text{n}=\rho Vg$
```

`variantit.no-f.ratkaisu.4`

```text
**Muunnokset.** $1\,\text{dm}^{3}=0{,}001\,\text{m}^{3}$.
```

`variantit.no-f.ratkaisu.5`

```text
**Sijoitus.** $F_\text{n}={{rho}}\cdot{{vk}}\cdot0{,}001\cdot{{g}}\,\text{N}$
```

`variantit.no-f.ratkaisu.6`

```text
**Vastaus.** $F_\text{n}={{a}}\,\text{N}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.no-f.ratkaisu.7`

```text
**Järkevyys.** Yhden kuutiodesimetrin noste vedessä on noin $10\,\text{N}$, joten tulos on suuruusluokaltaan oikea.
```

`variantit.no-f.kuva_alt`

```text
Nesteessä riippuva kappale: noste F n ylös, paino G alas ja narun voima F ylös. Nesteen tiheys on rho ja kappaleen tilavuus V.
```

`variantit.no-v.tilanne.vesi`

```text
Kokonaan veteen upotettuun kappaleeseen vaikuttaa noste ${{F}}\,\text{N}$. Veden tiheys on ${{rho}}\,\text{kg/m}^{3}$.
```

`variantit.no-v.tilanne.etanoli`

```text
Kokonaan etanoliin upotettuun kappaleeseen vaikuttaa noste ${{F}}\,\text{N}$. Etanolin tiheys on ${{rho}}\,\text{kg/m}^{3}$.
```

`variantit.no-v.kysymys`

```text
Laske kappaleen tilavuus yksikössä $\text{dm}^{3}$.
```

`variantit.no-v.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $F_\text{n}={{F}}\,\text{N}$, $\rho={{rho}}\,\text{kg/m}^{3}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: tilavuus $V$.
```

`variantit.no-v.ratkaisu.2`

```text
**Periaate.** Upotettu kappale syrjäyttää nestettä tilavuutensa verran, ja noste on syrjäytetyn nesteen paino.
```

`variantit.no-v.ratkaisu.3`

```text
**Kaava.** $F_\text{n}=\rho Vg\;\Rightarrow\;V=\dfrac{F_\text{n}}{\rho g}$
```

`variantit.no-v.ratkaisu.4`

```text
**Muunnokset.** $1\,\text{m}^{3}=1000\,\text{dm}^{3}$.
```

`variantit.no-v.ratkaisu.5`

```text
**Sijoitus.** $V=\dfrac{ {{F}} }{ {{rho}}\cdot{{g}} }\cdot1000\,\text{dm}^{3}$
```

`variantit.no-v.ratkaisu.6`

```text
**Vastaus.** $V={{a}}\,\text{dm}^{3}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.no-v.ratkaisu.7`

```text
**Järkevyys.** Vedessä noin $10\,\text{N}$ noste vastaa yhtä kuutiodesimetriä, joten tulos on uskottava.
```

`variantit.no-v.kuva_alt`

```text
Nesteessä riippuva kappale: noste F n ylös, paino G alas ja narun voima F ylös. Nesteen tiheys on rho ja kappaleen tilavuus V.
```

`variantit.no-vaaka.tilanne.vesi`

```text
Kappale, jonka massa on ${{m}}\,\text{kg}$ ja tilavuus ${{vk}}\,\text{dm}^{3}$, riippuu jousivaa'assa ja on kokonaan veden alla. Veden tiheys on ${{rho}}\,\text{kg/m}^{3}$.
```

`variantit.no-vaaka.tilanne.etanoli`

```text
Kappale, jonka massa on ${{m}}\,\text{kg}$ ja tilavuus ${{vk}}\,\text{dm}^{3}$, riippuu jousivaa'assa ja on kokonaan etanolissa. Etanolin tiheys on ${{rho}}\,\text{kg/m}^{3}$.
```

`variantit.no-vaaka.kysymys`

```text
Laske, mitä jousivaaka näyttää (voimana).
```

`variantit.no-vaaka.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $V={{vk}}\,\text{dm}^{3}$, $\rho={{rho}}\,\text{kg/m}^{3}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: jousivaa'an voima $F$.
```

`variantit.no-vaaka.ratkaisu.2`

```text
**Periaate.** Kappale on levossa, joten vaa'an voima ja noste yhdessä kumoavat painon.
```

`variantit.no-vaaka.ratkaisu.3`

```text
**Kaava.** $F+F_\text{n}=G\;\Rightarrow\;F=mg-\rho Vg$
```

`variantit.no-vaaka.ratkaisu.4`

```text
**Muunnokset.** $1\,\text{dm}^{3}=0{,}001\,\text{m}^{3}$.
```

`variantit.no-vaaka.ratkaisu.5`

```text
**Sijoitus.** $F=({{m}}-{{rho}}\cdot{{vk}}\cdot0{,}001)\cdot{{g}}\,\text{N}$
```

`variantit.no-vaaka.ratkaisu.6`

```text
**Vastaus.** $F={{a}}\,\text{N}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.no-vaaka.ratkaisu.7`

```text
**Järkevyys.** Lukema on painoa $mg$ pienempi, koska noste kannattaa osan.
```

`variantit.no-vaaka.kuva_alt`

```text
Nesteessä riippuva kappale: noste F n ylös, paino G alas ja narun voima F ylös. Nesteen tiheys on rho ja kappaleen tilavuus V.
```

`virheet.no-f-ei-muunnosta`

```text
Tilavuus on kuutiodesimetreinä ja tiheys kuutiometriä kohden. Muunna $1\,\text{dm}^{3}=0{,}001\,\text{m}^{3}$.
```

`virheet.no-f-ei-g`

```text
Laskit syrjäytetyn nesteen massan. Noste on sen paino, joten kerro luvulla $g$.
```

`virheet.no-v-ei-muunnosta`

```text
Tulos on kuutiometreinä. Muunna kuutiodesimetreiksi: $1\,\text{m}^{3}=1000\,\text{dm}^{3}$.
```

`virheet.no-v-ei-g`

```text
$g$ puuttuu nimittäjästä: $V=F_\text{n}/(\rho g)$.
```

`virheet.no-vaaka-ei-nostetta`

```text
Laskit vain painon. Noste pienentää vaa'an lukemaa: $F=mg-\rho Vg$.
```

`virheet.no-vaaka-vain-noste`

```text
Laskit vain nosteen. Vaa'an voima on paino miinus noste.
```

### en

`nimi`

```text
Buoyancy
```

`variantit.no-f.tilanne.vesi`

```text
An object with a volume of ${{vk}}\,\text{dm}^{3}$ is completely immersed in water. The density of water is ${{rho}}\,\text{kg/m}^{3}$.
```

`variantit.no-f.tilanne.etanoli`

```text
An object with a volume of ${{vk}}\,\text{dm}^{3}$ is completely immersed in ethanol. The density of ethanol is ${{rho}}\,\text{kg/m}^{3}$.
```

`variantit.no-f.kysymys`

```text
Calculate the buoyancy on the object.
```

`variantit.no-f.ratkaisu.1`

```text
**Given and asked.** Given: $\rho={{rho}}\,\text{kg/m}^{3}$, $V={{vk}}\,\text{dm}^{3}$, $g={{g}}\,\text{m/s}^{2}$. Asked: the buoyancy $F_\text{n}$.
```

`variantit.no-f.ratkaisu.2`

```text
**Principle.** Buoyancy equals the weight of the liquid displaced by the object.
```

`variantit.no-f.ratkaisu.3`

```text
**Formula.** $F_\text{n}=\rho Vg$
```

`variantit.no-f.ratkaisu.4`

```text
**Conversions.** $1\,\text{dm}^{3}=0.001\,\text{m}^{3}$.
```

`variantit.no-f.ratkaisu.5`

```text
**Substitution.** $F_\text{n}={{rho}}\cdot{{vk}}\cdot0.001\cdot{{g}}\,\text{N}$
```

`variantit.no-f.ratkaisu.6`

```text
**Answer.** $F_\text{n}={{a}}\,\text{N}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.no-f.ratkaisu.7`

```text
**Reasonableness.** The buoyancy on one cubic decimetre in water is about $10\,\text{N}$, so the order of magnitude is right.
```

`variantit.no-f.kuva_alt`

```text
An object hanging in a liquid: buoyancy F n up, weight G down and the string force F up. The liquid density is rho and the object's volume V.
```

`variantit.no-v.tilanne.vesi`

```text
An object completely immersed in water experiences a buoyancy of ${{F}}\,\text{N}$. The density of water is ${{rho}}\,\text{kg/m}^{3}$.
```

`variantit.no-v.tilanne.etanoli`

```text
An object completely immersed in ethanol experiences a buoyancy of ${{F}}\,\text{N}$. The density of ethanol is ${{rho}}\,\text{kg/m}^{3}$.
```

`variantit.no-v.kysymys`

```text
Calculate the volume of the object in $\text{dm}^{3}$.
```

`variantit.no-v.ratkaisu.1`

```text
**Given and asked.** Given: $F_\text{n}={{F}}\,\text{N}$, $\rho={{rho}}\,\text{kg/m}^{3}$, $g={{g}}\,\text{m/s}^{2}$. Asked: the volume $V$.
```

`variantit.no-v.ratkaisu.2`

```text
**Principle.** An immersed object displaces its own volume of liquid, and buoyancy is the weight of the displaced liquid.
```

`variantit.no-v.ratkaisu.3`

```text
**Formula.** $F_\text{n}=\rho Vg\;\Rightarrow\;V=\dfrac{F_\text{n}}{\rho g}$
```

`variantit.no-v.ratkaisu.4`

```text
**Conversions.** $1\,\text{m}^{3}=1000\,\text{dm}^{3}$.
```

`variantit.no-v.ratkaisu.5`

```text
**Substitution.** $V=\dfrac{ {{F}} }{ {{rho}}\cdot{{g}} }\cdot1000\,\text{dm}^{3}$
```

`variantit.no-v.ratkaisu.6`

```text
**Answer.** $V={{a}}\,\text{dm}^{3}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.no-v.ratkaisu.7`

```text
**Reasonableness.** In water a buoyancy of about $10\,\text{N}$ corresponds to one cubic decimetre, so the result is plausible.
```

`variantit.no-v.kuva_alt`

```text
An object hanging in a liquid: buoyancy F n up, weight G down and the string force F up. The liquid density is rho and the object's volume V.
```

`variantit.no-vaaka.tilanne.vesi`

```text
An object with a mass of ${{m}}\,\text{kg}$ and a volume of ${{vk}}\,\text{dm}^{3}$ hangs from a spring balance completely under water. The density of water is ${{rho}}\,\text{kg/m}^{3}$.
```

`variantit.no-vaaka.tilanne.etanoli`

```text
An object with a mass of ${{m}}\,\text{kg}$ and a volume of ${{vk}}\,\text{dm}^{3}$ hangs from a spring balance completely immersed in ethanol. The density of ethanol is ${{rho}}\,\text{kg/m}^{3}$.
```

`variantit.no-vaaka.kysymys`

```text
Calculate the force the spring balance reads.
```

`variantit.no-vaaka.ratkaisu.1`

```text
**Given and asked.** Given: $m={{m}}\,\text{kg}$, $V={{vk}}\,\text{dm}^{3}$, $\rho={{rho}}\,\text{kg/m}^{3}$, $g={{g}}\,\text{m/s}^{2}$. Asked: the force $F$ of the balance.
```

`variantit.no-vaaka.ratkaisu.2`

```text
**Principle.** The object is at rest, so the balance force and the buoyancy together cancel the weight.
```

`variantit.no-vaaka.ratkaisu.3`

```text
**Formula.** $F+F_\text{n}=G\;\Rightarrow\;F=mg-\rho Vg$
```

`variantit.no-vaaka.ratkaisu.4`

```text
**Conversions.** $1\,\text{dm}^{3}=0.001\,\text{m}^{3}$.
```

`variantit.no-vaaka.ratkaisu.5`

```text
**Substitution.** $F=({{m}}-{{rho}}\cdot{{vk}}\cdot0.001)\cdot{{g}}\,\text{N}$
```

`variantit.no-vaaka.ratkaisu.6`

```text
**Answer.** $F={{a}}\,\text{N}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.no-vaaka.ratkaisu.7`

```text
**Reasonableness.** The reading is smaller than the weight $mg$, because buoyancy carries part of it.
```

`variantit.no-vaaka.kuva_alt`

```text
An object hanging in a liquid: buoyancy F n up, weight G down and the string force F up. The liquid density is rho and the object's volume V.
```

`virheet.no-f-ei-muunnosta`

```text
The volume is in cubic decimetres but the density is per cubic metre. Convert: $1\,\text{dm}^{3}=0.001\,\text{m}^{3}$.
```

`virheet.no-f-ei-g`

```text
You calculated the mass of the displaced liquid. The buoyancy is its weight, so multiply by $g$.
```

`virheet.no-v-ei-muunnosta`

```text
The result is in cubic metres. Convert to cubic decimetres: $1\,\text{m}^{3}=1000\,\text{dm}^{3}$.
```

`virheet.no-v-ei-g`

```text
$g$ is missing from the denominator: $V=F_\text{n}/(\rho g)$.
```

`virheet.no-vaaka-ei-nostetta`

```text
You calculated only the weight. Buoyancy reduces the reading: $F=mg-\rho Vg$.
```

`virheet.no-vaaka-vain-noste`

```text
You calculated only the buoyancy. The balance force is the weight minus the buoyancy.
```

### fi-easy

`nimi`

```text
Noste
```

`variantit.no-f.tilanne.vesi`

```text
Kappaleen tilavuus on ${{vk}}\,\text{dm}^{3}$. Se on kokonaan veden alla. Veden tiheys on ${{rho}}\,\text{kg/m}^{3}$.
```

`variantit.no-f.tilanne.etanoli`

```text
Kappaleen tilavuus on ${{vk}}\,\text{dm}^{3}$. Se on kokonaan etanolissa. Etanolin tiheys on ${{rho}}\,\text{kg/m}^{3}$.
```

`variantit.no-f.kysymys`

```text
Laske noste (nesteen ylöspäin työntävä voima).
```

`variantit.no-f.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $\rho={{rho}}\,\text{kg/m}^{3}$, $V={{vk}}\,\text{dm}^{3}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: noste $F_\text{n}$.
```

`variantit.no-f.ratkaisu.2`

```text
**Periaate.** Noste on yhtä suuri kuin kappaleen syrjäyttämän nesteen paino.
```

`variantit.no-f.ratkaisu.3`

```text
**Kaava.** $F_\text{n}=\rho Vg$
```

`variantit.no-f.ratkaisu.4`

```text
**Muunnokset.** $1\,\text{dm}^{3}=0{,}001\,\text{m}^{3}$.
```

`variantit.no-f.ratkaisu.5`

```text
**Laskeminen.** $F_\text{n}={{rho}}\cdot{{vk}}\cdot0{,}001\cdot{{g}}\,\text{N}$
```

`variantit.no-f.ratkaisu.6`

```text
**Vastaus.** $F_\text{n}={{a}}\,\text{N}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
```

`variantit.no-f.ratkaisu.7`

```text
**Onko järkevä?** Yhden kuutiodesimetrin noste vedessä on noin $10\,\text{N}$, joten tulos on järkevä.
```

`variantit.no-f.kuva_alt`

```text
Kappale nesteessä narun varassa. Noste F n ylös, paino G alas ja narun voima F ylös. Nesteen tiheys on rho ja tilavuus V.
```

`variantit.no-v.tilanne.vesi`

```text
Kappale on kokonaan veden alla. Siihen vaikuttaa noste ${{F}}\,\text{N}$. Veden tiheys on ${{rho}}\,\text{kg/m}^{3}$.
```

`variantit.no-v.tilanne.etanoli`

```text
Kappale on kokonaan etanolissa. Siihen vaikuttaa noste ${{F}}\,\text{N}$. Etanolin tiheys on ${{rho}}\,\text{kg/m}^{3}$.
```

`variantit.no-v.kysymys`

```text
Laske kappaleen tilavuus yksikössä $\text{dm}^{3}$.
```

`variantit.no-v.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $F_\text{n}={{F}}\,\text{N}$, $\rho={{rho}}\,\text{kg/m}^{3}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: tilavuus $V$.
```

`variantit.no-v.ratkaisu.2`

```text
**Periaate.** Upotettu kappale työntää nestettä tieltään tilavuutensa verran. Noste on tämän nesteen paino.
```

`variantit.no-v.ratkaisu.3`

```text
**Kaava.** $F_\text{n}=\rho Vg\;\Rightarrow\;V=\dfrac{F_\text{n}}{\rho g}$
```

`variantit.no-v.ratkaisu.4`

```text
**Muunnokset.** $1\,\text{m}^{3}=1000\,\text{dm}^{3}$.
```

`variantit.no-v.ratkaisu.5`

```text
**Laskeminen.** $V=\dfrac{ {{F}} }{ {{rho}}\cdot{{g}} }\cdot1000\,\text{dm}^{3}$
```

`variantit.no-v.ratkaisu.6`

```text
**Vastaus.** $V={{a}}\,\text{dm}^{3}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
```

`variantit.no-v.ratkaisu.7`

```text
**Onko järkevä?** Vedessä noin $10\,\text{N}$ noste vastaa yhtä kuutiodesimetriä, joten tulos on järkevä.
```

`variantit.no-v.kuva_alt`

```text
Kappale nesteessä narun varassa. Noste F n ylös, paino G alas ja narun voima F ylös. Nesteen tiheys on rho ja tilavuus V.
```

`variantit.no-vaaka.tilanne.vesi`

```text
Kappaleen massa on ${{m}}\,\text{kg}$ ja tilavuus ${{vk}}\,\text{dm}^{3}$. Se roikkuu jousivaa'assa kokonaan veden alla. Veden tiheys on ${{rho}}\,\text{kg/m}^{3}$.
```

`variantit.no-vaaka.tilanne.etanoli`

```text
Kappaleen massa on ${{m}}\,\text{kg}$ ja tilavuus ${{vk}}\,\text{dm}^{3}$. Se roikkuu jousivaa'assa kokonaan etanolissa. Etanolin tiheys on ${{rho}}\,\text{kg/m}^{3}$.
```

`variantit.no-vaaka.kysymys`

```text
Laske voima, jonka jousivaaka näyttää.
```

`variantit.no-vaaka.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $V={{vk}}\,\text{dm}^{3}$, $\rho={{rho}}\,\text{kg/m}^{3}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: vaa'an voima $F$.
```

`variantit.no-vaaka.ratkaisu.2`

```text
**Periaate.** Kappale on paikallaan. Siksi vaa'an voima ja noste yhdessä ovat yhtä suuret kuin paino.
```

`variantit.no-vaaka.ratkaisu.3`

```text
**Kaava.** $F+F_\text{n}=G\;\Rightarrow\;F=mg-\rho Vg$
```

`variantit.no-vaaka.ratkaisu.4`

```text
**Muunnokset.** $1\,\text{dm}^{3}=0{,}001\,\text{m}^{3}$.
```

`variantit.no-vaaka.ratkaisu.5`

```text
**Laskeminen.** $F=({{m}}-{{rho}}\cdot{{vk}}\cdot0{,}001)\cdot{{g}}\,\text{N}$
```

`variantit.no-vaaka.ratkaisu.6`

```text
**Vastaus.** $F={{a}}\,\text{N}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
```

`variantit.no-vaaka.ratkaisu.7`

```text
**Onko järkevä?** Lukema on pienempi kuin paino $mg$, koska noste kannattaa osan.
```

`variantit.no-vaaka.kuva_alt`

```text
Kappale nesteessä narun varassa. Noste F n ylös, paino G alas ja narun voima F ylös. Nesteen tiheys on rho ja tilavuus V.
```

`virheet.no-f-ei-muunnosta`

```text
Muunna tilavuus: $1\,\text{dm}^{3}=0{,}001\,\text{m}^{3}$.
```

`virheet.no-f-ei-g`

```text
Tämä on nesteen massa. Kerro vielä luvulla $g$.
```

`virheet.no-v-ei-muunnosta`

```text
Tulos on kuutiometreinä. Muunna: $1\,\text{m}^{3}=1000\,\text{dm}^{3}$.
```

`virheet.no-v-ei-g`

```text
Jaa myös luvulla $g$: $V=F_\text{n}/(\rho g)$.
```

`virheet.no-vaaka-ei-nostetta`

```text
Tämä on vain paino. Noste pienentää vaa'an lukemaa: $F=mg-\rho Vg$.
```

`virheet.no-vaaka-vain-noste`

```text
Tämä on noste. Vaa'an voima on paino miinus noste.
```

## fy9-r-tukivoima

Kuvat: [fy9-rutiini-tukivoima-alas.webp](../../../assets/pics/fy9/fy9-rutiini-tukivoima-alas.webp), [fy9-rutiini-tukivoima.webp](../../../assets/pics/fy9/fy9-rutiini-tukivoima.webp)

![tukivoima](kuvat/tukivoima-alas.png)

![tukivoima](kuvat/tukivoima.png)

### fi

`nimi`

```text
Tukivoima kiihtyvässä liikkeessä
```

`variantit.tv-ylos.tilanne.hissi`

```text
Hississä on laatikko, jonka massa on ${{m}}\,\text{kg}$. Hissi kiihtyy ylöspäin kiihtyvyydellä ${{k}}\,\text{m/s}^{2}$.
```

`variantit.tv-ylos.tilanne.nostin`

```text
Nostolavalla on laatikko, jonka massa on ${{m}}\,\text{kg}$. Lava kiihtyy ylöspäin kiihtyvyydellä ${{k}}\,\text{m/s}^{2}$.
```

`variantit.tv-ylos.kysymys`

```text
Laske laatikkoon vaikuttava tukivoima.
```

`variantit.tv-ylos.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $a={{k}}\,\text{m/s}^{2}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: tukivoima $N$.
```

`variantit.tv-ylos.ratkaisu.2`

```text
**Periaate.** Newtonin II lain mukaan kokonaisvoima $N-G$ on $ma$ ylöspäin.
```

`variantit.tv-ylos.ratkaisu.3`

```text
**Kaava.** $N-G=ma\;\Rightarrow\;N=m(g+a)$
```

`variantit.tv-ylos.ratkaisu.4`

```text
**Muunnokset.** Muunnoksia ei tarvita.
```

`variantit.tv-ylos.ratkaisu.5`

```text
**Sijoitus.** $N={{m}}\,\text{kg}\cdot({{g}}+{{k}})\,\text{m/s}^{2}$
```

`variantit.tv-ylos.ratkaisu.6`

```text
**Vastaus.** $N={{a}}\,\text{N}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.tv-ylos.ratkaisu.7`

```text
**Järkevyys.** Tukivoima on painoa suurempi, koska kiihtyvyys on ylöspäin.
```

`variantit.tv-ylos.kuva_alt`

```text
Laatikko hissin lattialla: tukivoima N ylös, paino G alas ja hissin kiihtyvyys a ylöspäin.
```

`variantit.tv-alas.tilanne.hissi`

```text
Hississä on laatikko, jonka massa on ${{m}}\,\text{kg}$. Hissi kiihtyy alaspäin kiihtyvyydellä ${{k}}\,\text{m/s}^{2}$.
```

`variantit.tv-alas.tilanne.nostin`

```text
Nostolavalla on laatikko, jonka massa on ${{m}}\,\text{kg}$. Lava kiihtyy alaspäin kiihtyvyydellä ${{k}}\,\text{m/s}^{2}$.
```

`variantit.tv-alas.kysymys`

```text
Laske laatikkoon vaikuttava tukivoima.
```

`variantit.tv-alas.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $a={{k}}\,\text{m/s}^{2}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: tukivoima $N$.
```

`variantit.tv-alas.ratkaisu.2`

```text
**Periaate.** Newtonin II lain mukaan kokonaisvoima $G-N$ on $ma$ alaspäin.
```

`variantit.tv-alas.ratkaisu.3`

```text
**Kaava.** $G-N=ma\;\Rightarrow\;N=m(g-a)$
```

`variantit.tv-alas.ratkaisu.4`

```text
**Muunnokset.** Muunnoksia ei tarvita.
```

`variantit.tv-alas.ratkaisu.5`

```text
**Sijoitus.** $N={{m}}\,\text{kg}\cdot({{g}}-{{k}})\,\text{m/s}^{2}$
```

`variantit.tv-alas.ratkaisu.6`

```text
**Vastaus.** $N={{a}}\,\text{N}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.tv-alas.ratkaisu.7`

```text
**Järkevyys.** Tukivoima on painoa pienempi, koska kiihtyvyys on alaspäin.
```

`variantit.tv-alas.kuva_alt`

```text
Laatikko hissin lattialla: tukivoima N ylös, paino G alas ja hissin kiihtyvyys a alaspäin.
```

`variantit.tv-k.tilanne.hissi`

```text
Hississä olevan laatikon massa on ${{m}}\,\text{kg}$. Siihen vaikuttava tukivoima on ${{N}}\,\text{N}$.
```

`variantit.tv-k.tilanne.nostin`

```text
Nostolavalla olevan laatikon massa on ${{m}}\,\text{kg}$. Siihen vaikuttava tukivoima on ${{N}}\,\text{N}$.
```

`variantit.tv-k.kysymys`

```text
Laske kiihtyvyyden suuruus.
```

`variantit.tv-k.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $N={{N}}\,\text{N}$, $m={{m}}\,\text{kg}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: kiihtyvyys $a$.
```

`variantit.tv-k.ratkaisu.2`

```text
**Periaate.** Tukivoima on painoa suurempi, joten kiihtyvyys on ylöspäin ja $N-G=ma$.
```

`variantit.tv-k.ratkaisu.3`

```text
**Kaava.** $N-mg=ma\;\Rightarrow\;a=\dfrac{N}{m}-g$
```

`variantit.tv-k.ratkaisu.4`

```text
**Muunnokset.** Muunnoksia ei tarvita.
```

`variantit.tv-k.ratkaisu.5`

```text
**Sijoitus.** $a=\dfrac{ {{N}}\,\text{N} }{ {{m}}\,\text{kg} }-{{g}}\,\text{m/s}^{2}$
```

`variantit.tv-k.ratkaisu.6`

```text
**Vastaus.** $a={{a}}\,\text{m/s}^{2}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.tv-k.ratkaisu.7`

```text
**Järkevyys.** Hissien kiihtyvyydet ovat pieniä verrattuna putoamiskiihtyvyyteen $g$.
```

`variantit.tv-k.kuva_alt`

```text
Laatikko hissin lattialla: tukivoima N ylös, paino G alas ja hissin kiihtyvyys a ylöspäin.
```

`virheet.tv-ylos-ei-kiihtyvyytta`

```text
Laskit painon. Kiihtyvässä hississä tukivoima ei ole yhtä suuri kuin paino: $N=m(g+a)$.
```

`virheet.tv-ylos-merkki`

```text
Ylöspäin kiihdyttäessä tukivoima kasvaa, joten kiihtyvyys lisätään: $N=m(g+a)$.
```

`virheet.tv-alas-ei-kiihtyvyytta`

```text
Laskit painon. Alaspäin kiihtyvässä hississä tukivoima on painoa pienempi: $N=m(g-a)$.
```

`virheet.tv-alas-merkki`

```text
Alaspäin kiihdyttäessä tukivoima pienenee, joten kiihtyvyys vähennetään: $N=m(g-a)$.
```

`virheet.tv-k-ei-g`

```text
Unohdit painon. Vähennä $g$: $a=N/m-g$.
```

`virheet.tv-k-summa`

```text
Lisäsit $g$:n. Se vähennetään, koska paino vaikuttaa alaspäin.
```

### en

`nimi`

```text
Normal force when accelerating
```

`variantit.tv-ylos.tilanne.hissi`

```text
A box with a mass of ${{m}}\,\text{kg}$ is in a lift. The lift accelerates upwards at ${{k}}\,\text{m/s}^{2}$.
```

`variantit.tv-ylos.tilanne.nostin`

```text
A box with a mass of ${{m}}\,\text{kg}$ is on a lifting platform. The platform accelerates upwards at ${{k}}\,\text{m/s}^{2}$.
```

`variantit.tv-ylos.kysymys`

```text
Calculate the normal force on the box.
```

`variantit.tv-ylos.ratkaisu.1`

```text
**Given and asked.** Given: $m={{m}}\,\text{kg}$, $a={{k}}\,\text{m/s}^{2}$, $g={{g}}\,\text{m/s}^{2}$. Asked: the normal force $N$.
```

`variantit.tv-ylos.ratkaisu.2`

```text
**Principle.** By Newton's second law the net force $N-G$ equals $ma$ upwards.
```

`variantit.tv-ylos.ratkaisu.3`

```text
**Formula.** $N-G=ma\;\Rightarrow\;N=m(g+a)$
```

`variantit.tv-ylos.ratkaisu.4`

```text
**Conversions.** No conversions are needed.
```

`variantit.tv-ylos.ratkaisu.5`

```text
**Substitution.** $N={{m}}\,\text{kg}\cdot({{g}}+{{k}})\,\text{m/s}^{2}$
```

`variantit.tv-ylos.ratkaisu.6`

```text
**Answer.** $N={{a}}\,\text{N}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.tv-ylos.ratkaisu.7`

```text
**Reasonableness.** The normal force is larger than the weight, because the acceleration is upwards.
```

`variantit.tv-ylos.kuva_alt`

```text
A box on the floor of a lift: the normal force N up, the weight G down and the lift's acceleration a upwards.
```

`variantit.tv-alas.tilanne.hissi`

```text
A box with a mass of ${{m}}\,\text{kg}$ is in a lift. The lift accelerates downwards at ${{k}}\,\text{m/s}^{2}$.
```

`variantit.tv-alas.tilanne.nostin`

```text
A box with a mass of ${{m}}\,\text{kg}$ is on a lifting platform. The platform accelerates downwards at ${{k}}\,\text{m/s}^{2}$.
```

`variantit.tv-alas.kysymys`

```text
Calculate the normal force on the box.
```

`variantit.tv-alas.ratkaisu.1`

```text
**Given and asked.** Given: $m={{m}}\,\text{kg}$, $a={{k}}\,\text{m/s}^{2}$, $g={{g}}\,\text{m/s}^{2}$. Asked: the normal force $N$.
```

`variantit.tv-alas.ratkaisu.2`

```text
**Principle.** By Newton's second law the net force $G-N$ equals $ma$ downwards.
```

`variantit.tv-alas.ratkaisu.3`

```text
**Formula.** $G-N=ma\;\Rightarrow\;N=m(g-a)$
```

`variantit.tv-alas.ratkaisu.4`

```text
**Conversions.** No conversions are needed.
```

`variantit.tv-alas.ratkaisu.5`

```text
**Substitution.** $N={{m}}\,\text{kg}\cdot({{g}}-{{k}})\,\text{m/s}^{2}$
```

`variantit.tv-alas.ratkaisu.6`

```text
**Answer.** $N={{a}}\,\text{N}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.tv-alas.ratkaisu.7`

```text
**Reasonableness.** The normal force is smaller than the weight, because the acceleration is downwards.
```

`variantit.tv-alas.kuva_alt`

```text
A box on the floor of a lift: the normal force N up, the weight G down and the lift's acceleration a downwards.
```

`variantit.tv-k.tilanne.hissi`

```text
The box in a lift has a mass of ${{m}}\,\text{kg}$. The normal force on it is ${{N}}\,\text{N}$.
```

`variantit.tv-k.tilanne.nostin`

```text
The box on a lifting platform has a mass of ${{m}}\,\text{kg}$. The normal force on it is ${{N}}\,\text{N}$.
```

`variantit.tv-k.kysymys`

```text
Calculate the magnitude of the acceleration.
```

`variantit.tv-k.ratkaisu.1`

```text
**Given and asked.** Given: $N={{N}}\,\text{N}$, $m={{m}}\,\text{kg}$, $g={{g}}\,\text{m/s}^{2}$. Asked: the acceleration $a$.
```

`variantit.tv-k.ratkaisu.2`

```text
**Principle.** The normal force is larger than the weight, so the acceleration is upwards and $N-G=ma$.
```

`variantit.tv-k.ratkaisu.3`

```text
**Formula.** $N-mg=ma\;\Rightarrow\;a=\dfrac{N}{m}-g$
```

`variantit.tv-k.ratkaisu.4`

```text
**Conversions.** No conversions are needed.
```

`variantit.tv-k.ratkaisu.5`

```text
**Substitution.** $a=\dfrac{ {{N}}\,\text{N} }{ {{m}}\,\text{kg} }-{{g}}\,\text{m/s}^{2}$
```

`variantit.tv-k.ratkaisu.6`

```text
**Answer.** $a={{a}}\,\text{m/s}^{2}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.tv-k.ratkaisu.7`

```text
**Reasonableness.** The accelerations of lifts are small compared with $g$.
```

`variantit.tv-k.kuva_alt`

```text
A box on the floor of a lift: the normal force N up, the weight G down and the lift's acceleration a upwards.
```

`virheet.tv-ylos-ei-kiihtyvyytta`

```text
You calculated the weight. In an accelerating lift the normal force is not equal to the weight: $N=m(g+a)$.
```

`virheet.tv-ylos-merkki`

```text
When accelerating upwards the normal force grows, so the acceleration is added: $N=m(g+a)$.
```

`virheet.tv-alas-ei-kiihtyvyytta`

```text
You calculated the weight. In a lift accelerating downwards the normal force is smaller than the weight: $N=m(g-a)$.
```

`virheet.tv-alas-merkki`

```text
When accelerating downwards the normal force decreases, so the acceleration is subtracted: $N=m(g-a)$.
```

`virheet.tv-k-ei-g`

```text
You forgot the weight. Subtract $g$: $a=N/m-g$.
```

`virheet.tv-k-summa`

```text
You added $g$. It is subtracted, because the weight acts downwards.
```

### fi-easy

`nimi`

```text
Tukivoima kiihtyvässä liikkeessä
```

`variantit.tv-ylos.tilanne.hissi`

```text
Hississä on laatikko. Sen massa on ${{m}}\,\text{kg}$. Hissi kiihtyy ylöspäin. Kiihtyvyys on ${{k}}\,\text{m/s}^{2}$.
```

`variantit.tv-ylos.tilanne.nostin`

```text
Nostolavalla on laatikko. Sen massa on ${{m}}\,\text{kg}$. Lava kiihtyy ylöspäin. Kiihtyvyys on ${{k}}\,\text{m/s}^{2}$.
```

`variantit.tv-ylos.kysymys`

```text
Laske tukivoima.
```

`variantit.tv-ylos.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $a={{k}}\,\text{m/s}^{2}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: tukivoima $N$.
```

`variantit.tv-ylos.ratkaisu.2`

```text
**Periaate.** Newtonin II laki: kokonaisvoima $N-G$ on $ma$ ylöspäin.
```

`variantit.tv-ylos.ratkaisu.3`

```text
**Kaava.** $N-G=ma\;\Rightarrow\;N=m(g+a)$
```

`variantit.tv-ylos.ratkaisu.4`

```text
**Muunnokset.** Muunnoksia ei tarvita.
```

`variantit.tv-ylos.ratkaisu.5`

```text
**Laskeminen.** $N={{m}}\,\text{kg}\cdot({{g}}+{{k}})\,\text{m/s}^{2}$
```

`variantit.tv-ylos.ratkaisu.6`

```text
**Vastaus.** $N={{a}}\,\text{N}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
```

`variantit.tv-ylos.ratkaisu.7`

```text
**Onko järkevä?** Tukivoima on suurempi kuin paino, koska kiihtyvyys on ylöspäin.
```

`variantit.tv-ylos.kuva_alt`

```text
Laatikko hissin lattialla. Tukivoima N ylös, paino G alas ja kiihtyvyys a ylöspäin.
```

`variantit.tv-alas.tilanne.hissi`

```text
Hississä on laatikko. Sen massa on ${{m}}\,\text{kg}$. Hissi kiihtyy alaspäin. Kiihtyvyys on ${{k}}\,\text{m/s}^{2}$.
```

`variantit.tv-alas.tilanne.nostin`

```text
Nostolavalla on laatikko. Sen massa on ${{m}}\,\text{kg}$. Lava kiihtyy alaspäin. Kiihtyvyys on ${{k}}\,\text{m/s}^{2}$.
```

`variantit.tv-alas.kysymys`

```text
Laske tukivoima.
```

`variantit.tv-alas.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $a={{k}}\,\text{m/s}^{2}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: tukivoima $N$.
```

`variantit.tv-alas.ratkaisu.2`

```text
**Periaate.** Newtonin II laki: kokonaisvoima $G-N$ on $ma$ alaspäin.
```

`variantit.tv-alas.ratkaisu.3`

```text
**Kaava.** $G-N=ma\;\Rightarrow\;N=m(g-a)$
```

`variantit.tv-alas.ratkaisu.4`

```text
**Muunnokset.** Muunnoksia ei tarvita.
```

`variantit.tv-alas.ratkaisu.5`

```text
**Laskeminen.** $N={{m}}\,\text{kg}\cdot({{g}}-{{k}})\,\text{m/s}^{2}$
```

`variantit.tv-alas.ratkaisu.6`

```text
**Vastaus.** $N={{a}}\,\text{N}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
```

`variantit.tv-alas.ratkaisu.7`

```text
**Onko järkevä?** Tukivoima on pienempi kuin paino, koska kiihtyvyys on alaspäin.
```

`variantit.tv-alas.kuva_alt`

```text
Laatikko hissin lattialla. Tukivoima N ylös, paino G alas ja kiihtyvyys a alaspäin.
```

`variantit.tv-k.tilanne.hissi`

```text
Hississä on laatikko. Sen massa on ${{m}}\,\text{kg}$. Tukivoima on ${{N}}\,\text{N}$.
```

`variantit.tv-k.tilanne.nostin`

```text
Nostolavalla on laatikko. Sen massa on ${{m}}\,\text{kg}$. Tukivoima on ${{N}}\,\text{N}$.
```

`variantit.tv-k.kysymys`

```text
Laske kiihtyvyys.
```

`variantit.tv-k.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $N={{N}}\,\text{N}$, $m={{m}}\,\text{kg}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: kiihtyvyys $a$.
```

`variantit.tv-k.ratkaisu.2`

```text
**Periaate.** Tukivoima on suurempi kuin paino. Siksi kiihtyvyys on ylöspäin ja $N-G=ma$.
```

`variantit.tv-k.ratkaisu.3`

```text
**Kaava.** $N-mg=ma\;\Rightarrow\;a=\dfrac{N}{m}-g$
```

`variantit.tv-k.ratkaisu.4`

```text
**Muunnokset.** Muunnoksia ei tarvita.
```

`variantit.tv-k.ratkaisu.5`

```text
**Laskeminen.** $a=\dfrac{ {{N}}\,\text{N} }{ {{m}}\,\text{kg} }-{{g}}\,\text{m/s}^{2}$
```

`variantit.tv-k.ratkaisu.6`

```text
**Vastaus.** $a={{a}}\,\text{m/s}^{2}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
```

`variantit.tv-k.ratkaisu.7`

```text
**Onko järkevä?** Hissin kiihtyvyys on pieni verrattuna lukuun $g$.
```

`variantit.tv-k.kuva_alt`

```text
Laatikko hissin lattialla. Tukivoima N ylös, paino G alas ja kiihtyvyys a ylöspäin.
```

`virheet.tv-ylos-ei-kiihtyvyytta`

```text
Tämä on paino. Kiihtyvyys muuttaa tukivoimaa: $N=m(g+a)$.
```

`virheet.tv-ylos-merkki`

```text
Kiihtyvyys ylös kasvattaa tukivoimaa. Lisää se: $N=m(g+a)$.
```

`virheet.tv-alas-ei-kiihtyvyytta`

```text
Tämä on paino. Alaspäin kiihtyessä $N=m(g-a)$.
```

`virheet.tv-alas-merkki`

```text
Vähennä kiihtyvyys: $N=m(g-a)$.
```

`virheet.tv-k-ei-g`

```text
Vähennä vielä $g$: $a=N/m-g$.
```

`virheet.tv-k-summa`

```text
Vähennä $g$, älä lisää sitä.
```

## fy9-r-manta-paine

Kuvat: [fy9-rutiini-manta-paine.webp](../../../assets/pics/fy9/fy9-rutiini-manta-paine.webp)

![manta-paine](kuvat/manta-paine.png)

### fi

`nimi`

```text
Paine männän alla
```

`variantit.mp-kok.tilanne.sylinteri`

```text
Pystysuorassa sylinterissä männän päällä on punnus, jonka massa on ${{m}}\,\text{kg}$. Männän pinta-ala on ${{A}}\,\text{cm}^{2}$, ja ulkoilman paine on ${{p0}}\,\text{kPa}$.
```

`variantit.mp-kok.tilanne.ruisku`

```text
Pystysuorassa ruiskussa männän päällä on punnus, jonka massa on ${{m}}\,\text{kg}$. Männän pinta-ala on ${{A}}\,\text{cm}^{2}$, ja ulkoilman paine on ${{p0}}\,\text{kPa}$.
```

`variantit.mp-kok.kysymys`

```text
Laske kaasun paine männän alla yksikössä $\text{kPa}$. Männän oma massa jätetään huomiotta.
```

`variantit.mp-kok.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $A={{A}}\,\text{cm}^{2}$, $p_0={{p0}}\,\text{kPa}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: kaasun paine $p$.
```

`variantit.mp-kok.ratkaisu.2`

```text
**Periaate.** Mäntä on levossa, joten kaasun paineen on kannettava sekä ilmanpaine että punnuksen paino.
```

`variantit.mp-kok.ratkaisu.3`

```text
**Kaava.** $p=p_0+\dfrac{mg}{A}$
```

`variantit.mp-kok.ratkaisu.4`

```text
**Muunnokset.** $1\,\text{cm}^{2}=0{,}0001\,\text{m}^{2}$, ja $1\,\text{kPa}=1000\,\text{Pa}$.
```

`variantit.mp-kok.ratkaisu.5`

```text
**Sijoitus.** $p={{p0}}\,\text{kPa}+\dfrac{ {{m}}\cdot{{g}} }{ {{A}}\cdot0{,}0001 }\cdot0{,}001\,\text{kPa}$
```

`variantit.mp-kok.ratkaisu.6`

```text
**Vastaus.** $p={{a}}\,\text{kPa}$. Punnuksen massassa ja männän pinta-alassa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.mp-kok.ratkaisu.7`

```text
**Järkevyys.** Paine on suurempi kuin ilmanpaine ${{p0}}\,\text{kPa}$, koska punnus puristaa kaasua.
```

`variantit.mp-kok.kuva_alt`

```text
Sylinterissä on kaasua männän alla. Männän päällä on punnus, jonka massa on m. Männän pinta-ala on A. Ulkoilman paine on p alaindeksillä 0 ja kaasun paine p.
```

`variantit.mp-lisa.tilanne.sylinteri`

```text
Pystysuorassa sylinterissä männän päälle asetetaan punnus, jonka massa on ${{m}}\,\text{kg}$. Männän pinta-ala on ${{A}}\,\text{cm}^{2}$.
```

`variantit.mp-lisa.tilanne.ruisku`

```text
Pystysuorassa ruiskussa männän päälle asetetaan punnus, jonka massa on ${{m}}\,\text{kg}$. Männän pinta-ala on ${{A}}\,\text{cm}^{2}$.
```

`variantit.mp-lisa.kysymys`

```text
Laske, kuinka paljon punnus lisää kaasun painetta yksikössä $\text{kPa}$.
```

`variantit.mp-lisa.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $A={{A}}\,\text{cm}^{2}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: lisäpaine $\Delta p$.
```

`variantit.mp-lisa.ratkaisu.2`

```text
**Periaate.** Punnuksen paino jakautuu männän pinta-alalle.
```

`variantit.mp-lisa.ratkaisu.3`

```text
**Kaava.** $\Delta p=\dfrac{mg}{A}$
```

`variantit.mp-lisa.ratkaisu.4`

```text
**Muunnokset.** $1\,\text{cm}^{2}=0{,}0001\,\text{m}^{2}$, ja $1\,\text{kPa}=1000\,\text{Pa}$.
```

`variantit.mp-lisa.ratkaisu.5`

```text
**Sijoitus.** $\Delta p=\dfrac{ {{m}}\cdot{{g}} }{ {{A}}\cdot0{,}0001 }\cdot0{,}001\,\text{kPa}$
```

`variantit.mp-lisa.ratkaisu.6`

```text
**Vastaus.** $\Delta p={{a}}\,\text{kPa}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.mp-lisa.ratkaisu.7`

```text
**Järkevyys.** Lisäys on pieni tai korkeintaan samaa suuruusluokkaa kuin ilmanpaine, noin $101\,\text{kPa}$.
```

`variantit.mp-lisa.kuva_alt`

```text
Sylinterissä on kaasua männän alla. Männän päällä on punnus, jonka massa on m. Männän pinta-ala on A. Ulkoilman paine on p alaindeksillä 0 ja kaasun paine p.
```

`variantit.mp-m.tilanne.sylinteri`

```text
Kun punnus asetetaan pystysuoran sylinterin männälle, kaasun paine kasvaa ${{dp}}\,\text{kPa}$. Männän pinta-ala on ${{A}}\,\text{cm}^{2}$.
```

`variantit.mp-m.tilanne.ruisku`

```text
Kun punnus asetetaan pystysuoran ruiskun männälle, kaasun paine kasvaa ${{dp}}\,\text{kPa}$. Männän pinta-ala on ${{A}}\,\text{cm}^{2}$.
```

`variantit.mp-m.kysymys`

```text
Laske punnuksen massa.
```

`variantit.mp-m.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $\Delta p={{dp}}\,\text{kPa}$, $A={{A}}\,\text{cm}^{2}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: punnuksen massa $m$.
```

`variantit.mp-m.ratkaisu.2`

```text
**Periaate.** Lisäpaine on punnuksen paino jaettuna männän pinta-alalla.
```

`variantit.mp-m.ratkaisu.3`

```text
**Kaava.** $\Delta p=\dfrac{mg}{A}\;\Rightarrow\;m=\dfrac{\Delta p\,A}{g}$
```

`variantit.mp-m.ratkaisu.4`

```text
**Muunnokset.** ${{dp}}\,\text{kPa}={{dp}}\cdot1000\,\text{Pa}$ ja $1\,\text{cm}^{2}=0{,}0001\,\text{m}^{2}$.
```

`variantit.mp-m.ratkaisu.5`

```text
**Sijoitus.** $m=\dfrac{ {{dp}}\cdot1000\cdot{{A}}\cdot0{,}0001 }{ {{g}} }\,\text{kg}$
```

`variantit.mp-m.ratkaisu.6`

```text
**Vastaus.** $m={{a}}\,\text{kg}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.mp-m.ratkaisu.7`

```text
**Järkevyys.** Takaisin laskettuna $mg/A$ antaa suunnilleen annetun lisäpaineen.
```

`variantit.mp-m.kuva_alt`

```text
Sylinterissä on kaasua männän alla. Männän päällä on punnus, jonka massa on m. Männän pinta-ala on A. Ulkoilman paine on p alaindeksillä 0 ja kaasun paine p.
```

`virheet.mp-kok-ei-ilmanpainetta`

```text
Laskit vain punnuksen aiheuttaman lisäpaineen. Lisää ilmanpaine $p_0$.
```

`virheet.mp-kok-ei-muunnosta`

```text
Pinta-ala on neliösenttimetreinä. Muunna se neliömetreiksi ja paine kilopascaleiksi.
```

`virheet.mp-lisa-ei-muunnosta`

```text
Pinta-ala on neliösenttimetreinä ja paine kysytään kilopascaleina. Muunna molemmat.
```

`virheet.mp-lisa-kerroin-vaarin`

```text
Pinta-alan muunnos meni väärin: $1\,\text{cm}^{2}=0{,}0001\,\text{m}^{2}$, ja paine kysytään kilopascaleina.
```

`virheet.mp-m-ei-muunnosta`

```text
Muunna kilopascalit pascaleiksi ja neliösenttimetrit neliömetreiksi.
```

`virheet.mp-m-ei-g`

```text
$g$ puuttuu: paino on $mg$, joten $m=\Delta p\,A/g$.
```

### en

`nimi`

```text
Pressure under a piston
```

`variantit.mp-kok.tilanne.sylinteri`

```text
A weight with a mass of ${{m}}\,\text{kg}$ rests on the piston of a vertical cylinder. The piston area is ${{A}}\,\text{cm}^{2}$ and the outside air pressure is ${{p0}}\,\text{kPa}$.
```

`variantit.mp-kok.tilanne.ruisku`

```text
A weight with a mass of ${{m}}\,\text{kg}$ rests on the piston of a vertical syringe. The piston area is ${{A}}\,\text{cm}^{2}$ and the outside air pressure is ${{p0}}\,\text{kPa}$.
```

`variantit.mp-kok.kysymys`

```text
Calculate the pressure of the gas under the piston in $\text{kPa}$. Ignore the mass of the piston.
```

`variantit.mp-kok.ratkaisu.1`

```text
**Given and asked.** Given: $m={{m}}\,\text{kg}$, $A={{A}}\,\text{cm}^{2}$, $p_0={{p0}}\,\text{kPa}$, $g={{g}}\,\text{m/s}^{2}$. Asked: the pressure $p$ of the gas.
```

`variantit.mp-kok.ratkaisu.2`

```text
**Principle.** The piston is at rest, so the gas pressure has to carry both the air pressure and the weight.
```

`variantit.mp-kok.ratkaisu.3`

```text
**Formula.** $p=p_0+\dfrac{mg}{A}$
```

`variantit.mp-kok.ratkaisu.4`

```text
**Conversions.** $1\,\text{cm}^{2}=0.0001\,\text{m}^{2}$, and $1\,\text{kPa}=1000\,\text{Pa}$.
```

`variantit.mp-kok.ratkaisu.5`

```text
**Substitution.** $p={{p0}}\,\text{kPa}+\dfrac{ {{m}}\cdot{{g}} }{ {{A}}\cdot0.0001 }\cdot0.001\,\text{kPa}$
```

`variantit.mp-kok.ratkaisu.6`

```text
**Answer.** $p={{a}}\,\text{kPa}$. The mass of the weight and the area of the piston have {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.mp-kok.ratkaisu.7`

```text
**Reasonableness.** The pressure is higher than the air pressure ${{p0}}\,\text{kPa}$, because the weight compresses the gas.
```

`variantit.mp-kok.kuva_alt`

```text
Gas under a piston in a cylinder. A weight of mass m rests on the piston, whose area is A. The outside pressure is p sub 0 and the gas pressure p.
```

`variantit.mp-lisa.tilanne.sylinteri`

```text
A weight with a mass of ${{m}}\,\text{kg}$ is placed on the piston of a vertical cylinder. The piston area is ${{A}}\,\text{cm}^{2}$.
```

`variantit.mp-lisa.tilanne.ruisku`

```text
A weight with a mass of ${{m}}\,\text{kg}$ is placed on the piston of a vertical syringe. The piston area is ${{A}}\,\text{cm}^{2}$.
```

`variantit.mp-lisa.kysymys`

```text
Calculate how much the weight increases the pressure of the gas, in $\text{kPa}$.
```

`variantit.mp-lisa.ratkaisu.1`

```text
**Given and asked.** Given: $m={{m}}\,\text{kg}$, $A={{A}}\,\text{cm}^{2}$, $g={{g}}\,\text{m/s}^{2}$. Asked: the extra pressure $\Delta p$.
```

`variantit.mp-lisa.ratkaisu.2`

```text
**Principle.** The weight is spread over the area of the piston.
```

`variantit.mp-lisa.ratkaisu.3`

```text
**Formula.** $\Delta p=\dfrac{mg}{A}$
```

`variantit.mp-lisa.ratkaisu.4`

```text
**Conversions.** $1\,\text{cm}^{2}=0.0001\,\text{m}^{2}$, and $1\,\text{kPa}=1000\,\text{Pa}$.
```

`variantit.mp-lisa.ratkaisu.5`

```text
**Substitution.** $\Delta p=\dfrac{ {{m}}\cdot{{g}} }{ {{A}}\cdot0.0001 }\cdot0.001\,\text{kPa}$
```

`variantit.mp-lisa.ratkaisu.6`

```text
**Answer.** $\Delta p={{a}}\,\text{kPa}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.mp-lisa.ratkaisu.7`

```text
**Reasonableness.** The increase is small or at most of the same order as the air pressure, about $101\,\text{kPa}$.
```

`variantit.mp-lisa.kuva_alt`

```text
Gas under a piston in a cylinder. A weight of mass m rests on the piston, whose area is A. The outside pressure is p sub 0 and the gas pressure p.
```

`variantit.mp-m.tilanne.sylinteri`

```text
When a weight is placed on the piston of a vertical cylinder, the pressure of the gas rises by ${{dp}}\,\text{kPa}$. The piston area is ${{A}}\,\text{cm}^{2}$.
```

`variantit.mp-m.tilanne.ruisku`

```text
When a weight is placed on the piston of a vertical syringe, the pressure of the gas rises by ${{dp}}\,\text{kPa}$. The piston area is ${{A}}\,\text{cm}^{2}$.
```

`variantit.mp-m.kysymys`

```text
Calculate the mass of the weight.
```

`variantit.mp-m.ratkaisu.1`

```text
**Given and asked.** Given: $\Delta p={{dp}}\,\text{kPa}$, $A={{A}}\,\text{cm}^{2}$, $g={{g}}\,\text{m/s}^{2}$. Asked: the mass $m$ of the weight.
```

`variantit.mp-m.ratkaisu.2`

```text
**Principle.** The extra pressure is the weight divided by the area of the piston.
```

`variantit.mp-m.ratkaisu.3`

```text
**Formula.** $\Delta p=\dfrac{mg}{A}\;\Rightarrow\;m=\dfrac{\Delta p\,A}{g}$
```

`variantit.mp-m.ratkaisu.4`

```text
**Conversions.** ${{dp}}\,\text{kPa}={{dp}}\cdot1000\,\text{Pa}$ and $1\,\text{cm}^{2}=0.0001\,\text{m}^{2}$.
```

`variantit.mp-m.ratkaisu.5`

```text
**Substitution.** $m=\dfrac{ {{dp}}\cdot1000\cdot{{A}}\cdot0.0001 }{ {{g}} }\,\text{kg}$
```

`variantit.mp-m.ratkaisu.6`

```text
**Answer.** $m={{a}}\,\text{kg}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.mp-m.ratkaisu.7`

```text
**Reasonableness.** Working backwards, $mg/A$ gives approximately the stated extra pressure.
```

`variantit.mp-m.kuva_alt`

```text
Gas under a piston in a cylinder. A weight of mass m rests on the piston, whose area is A. The outside pressure is p sub 0 and the gas pressure p.
```

`virheet.mp-kok-ei-ilmanpainetta`

```text
You calculated only the extra pressure of the weight. Add the air pressure $p_0$.
```

`virheet.mp-kok-ei-muunnosta`

```text
The area is in square centimetres. Convert it to square metres and the pressure to kilopascals.
```

`virheet.mp-lisa-ei-muunnosta`

```text
The area is in square centimetres and the pressure is asked in kilopascals. Convert both.
```

`virheet.mp-lisa-kerroin-vaarin`

```text
The area conversion went wrong: $1\,\text{cm}^{2}=0.0001\,\text{m}^{2}$, and the pressure is asked in kilopascals.
```

`virheet.mp-m-ei-muunnosta`

```text
Convert kilopascals to pascals and square centimetres to square metres.
```

`virheet.mp-m-ei-g`

```text
$g$ is missing: the weight is $mg$, so $m=\Delta p\,A/g$.
```

### fi-easy

`nimi`

```text
Paine männän alla
```

`variantit.mp-kok.tilanne.sylinteri`

```text
Sylinteri on pystyssä. Männän päällä on punnus, massa ${{m}}\,\text{kg}$. Männän pinta-ala on ${{A}}\,\text{cm}^{2}$. Ulkoilman paine on ${{p0}}\,\text{kPa}$.
```

`variantit.mp-kok.tilanne.ruisku`

```text
Ruisku on pystyssä. Männän päällä on punnus, massa ${{m}}\,\text{kg}$. Männän pinta-ala on ${{A}}\,\text{cm}^{2}$. Ulkoilman paine on ${{p0}}\,\text{kPa}$.
```

`variantit.mp-kok.kysymys`

```text
Laske kaasun paine männän alla yksikössä $\text{kPa}$. Männän massaa ei lasketa.
```

`variantit.mp-kok.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $A={{A}}\,\text{cm}^{2}$, $p_0={{p0}}\,\text{kPa}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: kaasun paine $p$.
```

`variantit.mp-kok.ratkaisu.2`

```text
**Periaate.** Mäntä on paikallaan. Kaasun paine kannattaa sekä ilmanpaineen että punnuksen painon.
```

`variantit.mp-kok.ratkaisu.3`

```text
**Kaava.** $p=p_0+\dfrac{mg}{A}$
```

`variantit.mp-kok.ratkaisu.4`

```text
**Muunnokset.** $1\,\text{cm}^{2}=0{,}0001\,\text{m}^{2}$, ja $1\,\text{kPa}=1000\,\text{Pa}$.
```

`variantit.mp-kok.ratkaisu.5`

```text
**Laskeminen.** $p={{p0}}\,\text{kPa}+\dfrac{ {{m}}\cdot{{g}} }{ {{A}}\cdot0{,}0001 }\cdot0{,}001\,\text{kPa}$
```

`variantit.mp-kok.ratkaisu.6`

```text
**Vastaus.** $p={{a}}\,\text{kPa}$. Punnuksen massassa ja männän pinta-alassa on {{sn}} merkitsevää numeroa (tarkkuutta kertovaa numeroa), joten vastauksessa on {{sn}}.
```

`variantit.mp-kok.ratkaisu.7`

```text
**Onko järkevä?** Paine on suurempi kuin ${{p0}}\,\text{kPa}$, koska punnus puristaa kaasua.
```

`variantit.mp-kok.kuva_alt`

```text
Sylinterissä on kaasua männän alla. Männän päällä on punnus, massa m. Männän pinta-ala on A. Ulkoilman paine on p alaindeksillä 0 ja kaasun paine p.
```

`variantit.mp-lisa.tilanne.sylinteri`

```text
Sylinterin männän päälle pannaan punnus, massa ${{m}}\,\text{kg}$. Männän pinta-ala on ${{A}}\,\text{cm}^{2}$.
```

`variantit.mp-lisa.tilanne.ruisku`

```text
Ruiskun männän päälle pannaan punnus, massa ${{m}}\,\text{kg}$. Männän pinta-ala on ${{A}}\,\text{cm}^{2}$.
```

`variantit.mp-lisa.kysymys`

```text
Kuinka paljon punnus lisää kaasun painetta? Laske yksikössä $\text{kPa}$.
```

`variantit.mp-lisa.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $A={{A}}\,\text{cm}^{2}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: lisäpaine $\Delta p$.
```

`variantit.mp-lisa.ratkaisu.2`

```text
**Periaate.** Punnuksen paino jakautuu männän pinnalle.
```

`variantit.mp-lisa.ratkaisu.3`

```text
**Kaava.** $\Delta p=\dfrac{mg}{A}$
```

`variantit.mp-lisa.ratkaisu.4`

```text
**Muunnokset.** $1\,\text{cm}^{2}=0{,}0001\,\text{m}^{2}$, ja $1\,\text{kPa}=1000\,\text{Pa}$.
```

`variantit.mp-lisa.ratkaisu.5`

```text
**Laskeminen.** $\Delta p=\dfrac{ {{m}}\cdot{{g}} }{ {{A}}\cdot0{,}0001 }\cdot0{,}001\,\text{kPa}$
```

`variantit.mp-lisa.ratkaisu.6`

```text
**Vastaus.** $\Delta p={{a}}\,\text{kPa}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
```

`variantit.mp-lisa.ratkaisu.7`

```text
**Onko järkevä?** Lisäys on pieni verrattuna ilmanpaineeseen, joka on noin $101\,\text{kPa}$, tai samaa suuruusluokkaa.
```

`variantit.mp-lisa.kuva_alt`

```text
Sylinterissä on kaasua männän alla. Männän päällä on punnus, massa m. Männän pinta-ala on A. Ulkoilman paine on p alaindeksillä 0 ja kaasun paine p.
```

`variantit.mp-m.tilanne.sylinteri`

```text
Sylinterin männän päälle pannaan punnus. Silloin kaasun paine kasvaa ${{dp}}\,\text{kPa}$. Männän pinta-ala on ${{A}}\,\text{cm}^{2}$.
```

`variantit.mp-m.tilanne.ruisku`

```text
Ruiskun männän päälle pannaan punnus. Silloin kaasun paine kasvaa ${{dp}}\,\text{kPa}$. Männän pinta-ala on ${{A}}\,\text{cm}^{2}$.
```

`variantit.mp-m.kysymys`

```text
Laske punnuksen massa.
```

`variantit.mp-m.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $\Delta p={{dp}}\,\text{kPa}$, $A={{A}}\,\text{cm}^{2}$, $g={{g}}\,\text{m/s}^{2}$. Kysytty: massa $m$.
```

`variantit.mp-m.ratkaisu.2`

```text
**Periaate.** Lisäpaine on punnuksen paino jaettuna pinta-alalla.
```

`variantit.mp-m.ratkaisu.3`

```text
**Kaava.** $\Delta p=\dfrac{mg}{A}\;\Rightarrow\;m=\dfrac{\Delta p\,A}{g}$
```

`variantit.mp-m.ratkaisu.4`

```text
**Muunnokset.** ${{dp}}\,\text{kPa}={{dp}}\cdot1000\,\text{Pa}$ ja $1\,\text{cm}^{2}=0{,}0001\,\text{m}^{2}$.
```

`variantit.mp-m.ratkaisu.5`

```text
**Laskeminen.** $m=\dfrac{ {{dp}}\cdot1000\cdot{{A}}\cdot0{,}0001 }{ {{g}} }\,\text{kg}$
```

`variantit.mp-m.ratkaisu.6`

```text
**Vastaus.** $m={{a}}\,\text{kg}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
```

`variantit.mp-m.ratkaisu.7`

```text
**Onko järkevä?** Kun lasket $mg/A$ tällä massalla, saat annetun lisäpaineen.
```

`variantit.mp-m.kuva_alt`

```text
Sylinterissä on kaasua männän alla. Männän päällä on punnus, massa m. Männän pinta-ala on A. Ulkoilman paine on p alaindeksillä 0 ja kaasun paine p.
```

`virheet.mp-kok-ei-ilmanpainetta`

```text
Tämä on vain punnuksen paine. Lisää ilmanpaine $p_0$.
```

`virheet.mp-kok-ei-muunnosta`

```text
Muunna pinta-ala neliömetreiksi ja paine kilopascaleiksi.
```

`virheet.mp-lisa-ei-muunnosta`

```text
Muunna pinta-ala neliömetreiksi ja paine kilopascaleiksi.
```

`virheet.mp-lisa-kerroin-vaarin`

```text
Muunsit pinta-alan väärin: $1\,\text{cm}^{2}=0{,}0001\,\text{m}^{2}$. Paine kysytään kilopascaleina.
```

`virheet.mp-m-ei-muunnosta`

```text
Muunna $\text{kPa}$ pascaleiksi ja $\text{cm}^{2}$ neliömetreiksi.
```

`virheet.mp-m-ei-g`

```text
$g$ puuttuu: paino on $mg$, joten $m=\Delta p\,A/g$.
```

## fy9-r-lammitysaika

Kuvat: [fy9-rutiini-lammitysaika.webp](../../../assets/pics/fy9/fy9-rutiini-lammitysaika.webp)

![lammitysaika](kuvat/lammitysaika.png)

### fi

`nimi`

```text
Lämmitysaika, teho ja lämpötila
```

`variantit.la-t.tilanne.vedenkeitin`

```text
Vedenkeittimen teho on ${{P}}\,\text{kW}$. Se lämmittää vettä, jonka massa on ${{m}}\,\text{kg}$, niin että lämpötila nousee ${{dT}}\,\text{K}$. Veden ominaislämpökapasiteetti on ${{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
```

`variantit.la-t.tilanne.liesi`

```text
Keittolevyn teho on ${{P}}\,\text{kW}$. Se lämmittää vettä, jonka massa on ${{m}}\,\text{kg}$, niin että lämpötila nousee ${{dT}}\,\text{K}$. Veden ominaislämpökapasiteetti on ${{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
```

`variantit.la-t.kysymys`

```text
Laske lämmitysaika yksikössä $\text{s}$, kun kaikki energia siirtyy veteen.
```

`variantit.la-t.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $P={{P}}\,\text{kW}$, $m={{m}}\,\text{kg}$, $\Delta T={{dT}}\,\text{K}$, $c={{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$. Kysytty: aika $t$.
```

`variantit.la-t.ratkaisu.2`

```text
**Periaate.** Laitteen siirtämä energia on yhtä suuri kuin veden saama lämpömäärä.
```

`variantit.la-t.ratkaisu.3`

```text
**Kaava.** $Pt=cm\Delta T\;\Rightarrow\;t=\dfrac{cm\Delta T}{P}$
```

`variantit.la-t.ratkaisu.4`

```text
**Muunnokset.** $c$ on kilojouleina ja $P$ kilowatteina, joten kilot supistuvat.
```

`variantit.la-t.ratkaisu.5`

```text
**Sijoitus.** $t=\dfrac{ {{c}}\cdot{{m}}\cdot{{dT}} }{ {{P}} }\,\text{s}$
```

`variantit.la-t.ratkaisu.6`

```text
**Vastaus.** $t={{a}}\,\text{s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.la-t.ratkaisu.7`

```text
**Järkevyys.** Korkeintaan muutaman litran veden lämmittäminen kotitalouden laitteella kestää tavallisesti alle minuutista noin neljännestuntiin, joten tulos on uskottava.
```

`variantit.la-t.kuva_alt`

```text
Astia, jossa on vettä, lämmittimen päällä: teho on P, veden massa m ja ominaislämpökapasiteetti c, lämpötila nousee delta T ajassa t.
```

`variantit.la-p.tilanne.vedenkeitin`

```text
Vedenkeitin lämmittää vettä, jonka massa on ${{m}}\,\text{kg}$, niin että lämpötila nousee ${{dT}}\,\text{K}$ ajassa ${{tm}}\,\text{min}$. Veden ominaislämpökapasiteetti on ${{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
```

`variantit.la-p.tilanne.liesi`

```text
Keittolevy lämmittää vettä, jonka massa on ${{m}}\,\text{kg}$, niin että lämpötila nousee ${{dT}}\,\text{K}$ ajassa ${{tm}}\,\text{min}$. Veden ominaislämpökapasiteetti on ${{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
```

`variantit.la-p.kysymys`

```text
Laske veden lämmittämiseen käytetty teho yksikössä $\text{W}$.
```

`variantit.la-p.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $\Delta T={{dT}}\,\text{K}$, $t={{tm}}\,\text{min}$, $c={{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$. Kysytty: teho $P$.
```

`variantit.la-p.ratkaisu.2`

```text
**Periaate.** Teho on veden saama lämpömäärä jaettuna ajalla.
```

`variantit.la-p.ratkaisu.3`

```text
**Kaava.** $P=\dfrac{cm\Delta T}{t}$
```

`variantit.la-p.ratkaisu.4`

```text
**Muunnokset.** ${{c}}\,\text{kJ}={{c}}\cdot1000\,\text{J}$ ja ${{tm}}\,\text{min}={{tm}}\cdot60\,\text{s}$.
```

`variantit.la-p.ratkaisu.5`

```text
**Sijoitus.** $P=\dfrac{ {{c}}\cdot1000\cdot{{m}}\cdot{{dT}} }{ {{tm}}\cdot60 }\,\text{W}$
```

`variantit.la-p.ratkaisu.6`

```text
**Vastaus.** $P={{a}}\,\text{W}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.la-p.ratkaisu.7`

```text
**Järkevyys.** Kotitalouden lämmityslaitteen teho on tyypillisesti satoja watteja tai muutama kilowatti.
```

`variantit.la-p.kuva_alt`

```text
Astia, jossa on vettä, lämmittimen päällä: teho on P, veden massa m ja ominaislämpökapasiteetti c, lämpötila nousee delta T ajassa t.
```

`variantit.la-dt.tilanne.vedenkeitin`

```text
Vedenkeittimen teho on ${{P}}\,\text{kW}$. Se lämmittää ajan ${{ts}}\,\text{s}$ vettä, jonka massa on ${{m}}\,\text{kg}$. Veden ominaislämpökapasiteetti on ${{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
```

`variantit.la-dt.tilanne.liesi`

```text
Keittolevyn teho on ${{P}}\,\text{kW}$. Se lämmittää ajan ${{ts}}\,\text{s}$ vettä, jonka massa on ${{m}}\,\text{kg}$. Veden ominaislämpökapasiteetti on ${{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
```

`variantit.la-dt.kysymys`

```text
Laske veden lämpötilan muutos, kun kaikki energia siirtyy veteen.
```

`variantit.la-dt.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $P={{P}}\,\text{kW}$, $t={{ts}}\,\text{s}$, $m={{m}}\,\text{kg}$, $c={{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$. Kysytty: lämpötilan muutos $\Delta T$.
```

`variantit.la-dt.ratkaisu.2`

```text
**Periaate.** Laitteen siirtämä energia $Pt$ on yhtä suuri kuin veden saama lämpömäärä $cm\Delta T$.
```

`variantit.la-dt.ratkaisu.3`

```text
**Kaava.** $Pt=cm\Delta T\;\Rightarrow\;\Delta T=\dfrac{Pt}{cm}$
```

`variantit.la-dt.ratkaisu.4`

```text
**Muunnokset.** $P$ on kilowatteina ja $c$ kilojouleina, joten kilot supistuvat.
```

`variantit.la-dt.ratkaisu.5`

```text
**Sijoitus.** $\Delta T=\dfrac{ {{P}}\cdot{{ts}} }{ {{c}}\cdot{{m}} }\,\text{K}$
```

`variantit.la-dt.ratkaisu.6`

```text
**Vastaus.** $\Delta T={{a}}\,\text{K}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
```

`variantit.la-dt.ratkaisu.7`

```text
**Järkevyys.** Normaalissa ilmanpaineessa vesi ei lämpene yli sataa astetta, ja lämpötilan muutos on alle $100\,\text{K}$.
```

`variantit.la-dt.kuva_alt`

```text
Astia, jossa on vettä, lämmittimen päällä: teho on P, veden massa m ja ominaislämpökapasiteetti c, lämpötila nousee delta T ajassa t.
```

`virheet.la-t-ei-muunnosta`

```text
Etuliitteet kilo supistuvat keskenään. Älä kerro tuhannella.
```

`virheet.la-t-kertolasku`

```text
Kerroit teholla. Aika on energia jaettuna teholla: $t=cm\Delta T/P$.
```

`virheet.la-p-ei-sekunteja`

```text
Aika on minuutteina. Teho on watteina, kun aika on sekunteina: $1\,\text{min}=60\,\text{s}$.
```

`virheet.la-p-ei-muunnosta`

```text
Muunna sekä kilojoulet jouleiksi että minuutit sekunneiksi.
```

`virheet.la-dt-kerroin`

```text
Kilot supistuvat: $P$ kilowatteina ja $c$ kilojouleina. Älä kerro tuhannella.
```

`virheet.la-dt-ei-massaa`

```text
Veden massa puuttuu nimittäjästä: $\Delta T=Pt/(cm)$.
```

### en

`nimi`

```text
Heating time, power and temperature
```

`variantit.la-t.tilanne.vedenkeitin`

```text
A kettle has a power of ${{P}}\,\text{kW}$. It heats water with a mass of ${{m}}\,\text{kg}$ so that its temperature rises by ${{dT}}\,\text{K}$. The specific heat capacity of water is ${{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
```

`variantit.la-t.tilanne.liesi`

```text
A hotplate has a power of ${{P}}\,\text{kW}$. It heats water with a mass of ${{m}}\,\text{kg}$ so that its temperature rises by ${{dT}}\,\text{K}$. The specific heat capacity of water is ${{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
```

`variantit.la-t.kysymys`

```text
Calculate the heating time in $\text{s}$ when all the energy goes into the water.
```

`variantit.la-t.ratkaisu.1`

```text
**Given and asked.** Given: $P={{P}}\,\text{kW}$, $m={{m}}\,\text{kg}$, $\Delta T={{dT}}\,\text{K}$, $c={{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$. Asked: the time $t$.
```

`variantit.la-t.ratkaisu.2`

```text
**Principle.** The energy delivered by the device equals the heat received by the water.
```

`variantit.la-t.ratkaisu.3`

```text
**Formula.** $Pt=cm\Delta T\;\Rightarrow\;t=\dfrac{cm\Delta T}{P}$
```

`variantit.la-t.ratkaisu.4`

```text
**Conversions.** $c$ is in kilojoules and $P$ in kilowatts, so the kilos cancel.
```

`variantit.la-t.ratkaisu.5`

```text
**Substitution.** $t=\dfrac{ {{c}}\cdot{{m}}\cdot{{dT}} }{ {{P}} }\,\text{s}$
```

`variantit.la-t.ratkaisu.6`

```text
**Answer.** $t={{a}}\,\text{s}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.la-t.ratkaisu.7`

```text
**Reasonableness.** Heating at most a few litres of water with a household device usually takes from under a minute to about a quarter of an hour, so the result is plausible.
```

`variantit.la-t.kuva_alt`

```text
A vessel of water on a heater: the power is P, the mass m and specific heat capacity c of the water, the temperature rises by delta T in time t.
```

`variantit.la-p.tilanne.vedenkeitin`

```text
A kettle heats water with a mass of ${{m}}\,\text{kg}$ so that its temperature rises by ${{dT}}\,\text{K}$ in ${{tm}}\,\text{min}$. The specific heat capacity of water is ${{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
```

`variantit.la-p.tilanne.liesi`

```text
A hotplate heats water with a mass of ${{m}}\,\text{kg}$ so that its temperature rises by ${{dT}}\,\text{K}$ in ${{tm}}\,\text{min}$. The specific heat capacity of water is ${{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
```

`variantit.la-p.kysymys`

```text
Calculate the power used to heat the water, in $\text{W}$.
```

`variantit.la-p.ratkaisu.1`

```text
**Given and asked.** Given: $m={{m}}\,\text{kg}$, $\Delta T={{dT}}\,\text{K}$, $t={{tm}}\,\text{min}$, $c={{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$. Asked: the power $P$.
```

`variantit.la-p.ratkaisu.2`

```text
**Principle.** Power is the heat received by the water divided by the time.
```

`variantit.la-p.ratkaisu.3`

```text
**Formula.** $P=\dfrac{cm\Delta T}{t}$
```

`variantit.la-p.ratkaisu.4`

```text
**Conversions.** ${{c}}\,\text{kJ}={{c}}\cdot1000\,\text{J}$ and ${{tm}}\,\text{min}={{tm}}\cdot60\,\text{s}$.
```

`variantit.la-p.ratkaisu.5`

```text
**Substitution.** $P=\dfrac{ {{c}}\cdot1000\cdot{{m}}\cdot{{dT}} }{ {{tm}}\cdot60 }\,\text{W}$
```

`variantit.la-p.ratkaisu.6`

```text
**Answer.** $P={{a}}\,\text{W}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.la-p.ratkaisu.7`

```text
**Reasonableness.** A household heating device typically has a power of hundreds of watts or a few kilowatts.
```

`variantit.la-p.kuva_alt`

```text
A vessel of water on a heater: the power is P, the mass m and specific heat capacity c of the water, the temperature rises by delta T in time t.
```

`variantit.la-dt.tilanne.vedenkeitin`

```text
A kettle has a power of ${{P}}\,\text{kW}$. It heats water with a mass of ${{m}}\,\text{kg}$ for ${{ts}}\,\text{s}$. The specific heat capacity of water is ${{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
```

`variantit.la-dt.tilanne.liesi`

```text
A hotplate has a power of ${{P}}\,\text{kW}$. It heats water with a mass of ${{m}}\,\text{kg}$ for ${{ts}}\,\text{s}$. The specific heat capacity of water is ${{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
```

`variantit.la-dt.kysymys`

```text
Calculate the temperature change of the water when all the energy goes into it.
```

`variantit.la-dt.ratkaisu.1`

```text
**Given and asked.** Given: $P={{P}}\,\text{kW}$, $t={{ts}}\,\text{s}$, $m={{m}}\,\text{kg}$, $c={{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$. Asked: the temperature change $\Delta T$.
```

`variantit.la-dt.ratkaisu.2`

```text
**Principle.** The energy delivered by the device, $Pt$, equals the heat received by the water, $cm\Delta T$.
```

`variantit.la-dt.ratkaisu.3`

```text
**Formula.** $Pt=cm\Delta T\;\Rightarrow\;\Delta T=\dfrac{Pt}{cm}$
```

`variantit.la-dt.ratkaisu.4`

```text
**Conversions.** $P$ is in kilowatts and $c$ in kilojoules, so the kilos cancel.
```

`variantit.la-dt.ratkaisu.5`

```text
**Substitution.** $\Delta T=\dfrac{ {{P}}\cdot{{ts}} }{ {{c}}\cdot{{m}} }\,\text{K}$
```

`variantit.la-dt.ratkaisu.6`

```text
**Answer.** $\Delta T={{a}}\,\text{K}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
```

`variantit.la-dt.ratkaisu.7`

```text
**Reasonableness.** At normal air pressure water does not warm past one hundred degrees, and the temperature change is below $100\,\text{K}$.
```

`variantit.la-dt.kuva_alt`

```text
A vessel of water on a heater: the power is P, the mass m and specific heat capacity c of the water, the temperature rises by delta T in time t.
```

`virheet.la-t-ei-muunnosta`

```text
The prefixes kilo cancel each other. Do not multiply by a thousand.
```

`virheet.la-t-kertolasku`

```text
You multiplied by the power. The time is the energy divided by the power: $t=cm\Delta T/P$.
```

`virheet.la-p-ei-sekunteja`

```text
The time is in minutes. Power comes out in watts when the time is in seconds: $1\,\text{min}=60\,\text{s}$.
```

`virheet.la-p-ei-muunnosta`

```text
Convert both kilojoules to joules and minutes to seconds.
```

`virheet.la-dt-kerroin`

```text
The kilos cancel: $P$ in kilowatts and $c$ in kilojoules. Do not multiply by a thousand.
```

`virheet.la-dt-ei-massaa`

```text
The mass of the water is missing from the denominator: $\Delta T=Pt/(cm)$.
```

### fi-easy

`nimi`

```text
Lämmitysaika, teho ja lämpötila
```

`variantit.la-t.tilanne.vedenkeitin`

```text
Vedenkeittimen teho on ${{P}}\,\text{kW}$. Veden massa on ${{m}}\,\text{kg}$. Veden lämpötila nousee ${{dT}}\,\text{K}$. Veden ominaislämpökapasiteetti on ${{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
```

`variantit.la-t.tilanne.liesi`

```text
Keittolevyn teho on ${{P}}\,\text{kW}$. Veden massa on ${{m}}\,\text{kg}$. Veden lämpötila nousee ${{dT}}\,\text{K}$. Veden ominaislämpökapasiteetti on ${{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
```

`variantit.la-t.kysymys`

```text
Laske lämmitysaika yksikössä $\text{s}$. Kaikki energia menee veteen.
```

`variantit.la-t.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $P={{P}}\,\text{kW}$, $m={{m}}\,\text{kg}$, $\Delta T={{dT}}\,\text{K}$, $c={{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$. Kysytty: aika $t$.
```

`variantit.la-t.ratkaisu.2`

```text
**Periaate.** Laitteen antama energia on yhtä suuri kuin veden saama lämpö.
```

`variantit.la-t.ratkaisu.3`

```text
**Kaava.** $Pt=cm\Delta T\;\Rightarrow\;t=\dfrac{cm\Delta T}{P}$
```

`variantit.la-t.ratkaisu.4`

```text
**Muunnokset.** $c$ on kilojouleina ja $P$ kilowatteina, joten kilot häviävät jakolaskussa.
```

`variantit.la-t.ratkaisu.5`

```text
**Laskeminen.** $t=\dfrac{ {{c}}\cdot{{m}}\cdot{{dT}} }{ {{P}} }\,\text{s}$
```

`variantit.la-t.ratkaisu.6`

```text
**Vastaus.** $t={{a}}\,\text{s}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
```

`variantit.la-t.ratkaisu.7`

```text
**Onko järkevä?** Veden lämmittäminen kestää tavallisesti alle minuutista noin neljännestuntiin, joten tulos on järkevä.
```

`variantit.la-t.kuva_alt`

```text
Astiassa on vettä lämmittimen päällä. Teho on P. Veden massa on m ja ominaislämpökapasiteetti c. Lämpötila nousee delta T ajassa t.
```

`variantit.la-p.tilanne.vedenkeitin`

```text
Vedenkeitin lämmittää vettä. Veden massa on ${{m}}\,\text{kg}$. Lämpötila nousee ${{dT}}\,\text{K}$ ajassa ${{tm}}\,\text{min}$. Veden ominaislämpökapasiteetti on ${{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
```

`variantit.la-p.tilanne.liesi`

```text
Keittolevy lämmittää vettä. Veden massa on ${{m}}\,\text{kg}$. Lämpötila nousee ${{dT}}\,\text{K}$ ajassa ${{tm}}\,\text{min}$. Veden ominaislämpökapasiteetti on ${{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
```

`variantit.la-p.kysymys`

```text
Laske teho yksikössä $\text{W}$.
```

`variantit.la-p.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $\Delta T={{dT}}\,\text{K}$, $t={{tm}}\,\text{min}$, $c={{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$. Kysytty: teho $P$.
```

`variantit.la-p.ratkaisu.2`

```text
**Periaate.** Teho kertoo, kuinka paljon energiaa vesi saa sekunnissa.
```

`variantit.la-p.ratkaisu.3`

```text
**Kaava.** $P=\dfrac{cm\Delta T}{t}$
```

`variantit.la-p.ratkaisu.4`

```text
**Muunnokset.** ${{c}}\,\text{kJ}={{c}}\cdot1000\,\text{J}$ ja ${{tm}}\,\text{min}={{tm}}\cdot60\,\text{s}$.
```

`variantit.la-p.ratkaisu.5`

```text
**Laskeminen.** $P=\dfrac{ {{c}}\cdot1000\cdot{{m}}\cdot{{dT}} }{ {{tm}}\cdot60 }\,\text{W}$
```

`variantit.la-p.ratkaisu.6`

```text
**Vastaus.** $P={{a}}\,\text{W}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
```

`variantit.la-p.ratkaisu.7`

```text
**Onko järkevä?** Keittiön lämmityslaitteen teho on tavallisesti satoja watteja tai muutama kilowatti.
```

`variantit.la-p.kuva_alt`

```text
Astiassa on vettä lämmittimen päällä. Teho on P. Veden massa on m ja ominaislämpökapasiteetti c. Lämpötila nousee delta T ajassa t.
```

`variantit.la-dt.tilanne.vedenkeitin`

```text
Vedenkeittimen teho on ${{P}}\,\text{kW}$. Se lämmittää vettä ${{ts}}\,\text{s}$. Veden massa on ${{m}}\,\text{kg}$. Veden ominaislämpökapasiteetti on ${{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
```

`variantit.la-dt.tilanne.liesi`

```text
Keittolevyn teho on ${{P}}\,\text{kW}$. Se lämmittää vettä ${{ts}}\,\text{s}$. Veden massa on ${{m}}\,\text{kg}$. Veden ominaislämpökapasiteetti on ${{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
```

`variantit.la-dt.kysymys`

```text
Kuinka paljon veden lämpötila nousee? Kaikki energia menee veteen.
```

`variantit.la-dt.ratkaisu.1`

```text
**Annettu ja kysytty.** Annettu: $P={{P}}\,\text{kW}$, $t={{ts}}\,\text{s}$, $m={{m}}\,\text{kg}$, $c={{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$. Kysytty: lämpötilan muutos $\Delta T$.
```

`variantit.la-dt.ratkaisu.2`

```text
**Periaate.** Laitteen antama energia $Pt$ on yhtä suuri kuin veden saama lämpö $cm\Delta T$.
```

`variantit.la-dt.ratkaisu.3`

```text
**Kaava.** $Pt=cm\Delta T\;\Rightarrow\;\Delta T=\dfrac{Pt}{cm}$
```

`variantit.la-dt.ratkaisu.4`

```text
**Muunnokset.** $P$ on kilowatteina ja $c$ kilojouleina, joten kilot häviävät jakolaskussa.
```

`variantit.la-dt.ratkaisu.5`

```text
**Laskeminen.** $\Delta T=\dfrac{ {{P}}\cdot{{ts}} }{ {{c}}\cdot{{m}} }\,\text{K}$
```

`variantit.la-dt.ratkaisu.6`

```text
**Vastaus.** $\Delta T={{a}}\,\text{K}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.
```

`variantit.la-dt.ratkaisu.7`

```text
**Onko järkevä?** Lämpötila nousee alle $100\,\text{K}$, joten tulos on järkevä.
```

`variantit.la-dt.kuva_alt`

```text
Astiassa on vettä lämmittimen päällä. Teho on P. Veden massa on m ja ominaislämpökapasiteetti c. Lämpötila nousee delta T ajassa t.
```

`virheet.la-t-ei-muunnosta`

```text
Kilot häviävät jakolaskussa. Älä kerro luvulla $1000$.
```

`virheet.la-t-kertolasku`

```text
Jaa teholla: $t=cm\Delta T/P$.
```

`virheet.la-p-ei-sekunteja`

```text
Muuta minuutit sekunneiksi: $1\,\text{min}=60\,\text{s}$.
```

`virheet.la-p-ei-muunnosta`

```text
Muunna kilojoulet jouleiksi ja minuutit sekunneiksi.
```

`virheet.la-dt-kerroin`

```text
Kilot häviävät: $P$ on kilowatteina ja $c$ kilojouleina. Älä kerro luvulla $1000$.
```

`virheet.la-dt-ei-massaa`

```text
Jaa myös massalla: $\Delta T=Pt/(cm)$.
```
