VERDICT: FAIL
CONTENT-HASH: ed7508cca52dcec7

## Blocking
1. **Vastaus-rivin yksikkö ei renderöidy.** Molemmissa variaateissa (fi ja fi-easy) on `$V={{a}}\\,\\text{cm^3}$` ja `\\text{cm^2}`; kysymyksessä ja muissa riveissä on oikein `\\text{cm}^{3}`. Mukana oleva KaTeX (templates/vendor/katex) antaa virheen "Expected 'EOF', got '^'" tälle muodolle. Oppilas ei näe ratkaisun tärkeintä riviä, ja muoto on ristiriidassa muun tekstin kanssa. Korjaa `\\text{cm}^{3}` ja `\\text{cm}^{2}`.

## Polish
- Kaksi eri kaavaa (ala, tilavuus) samassa pohjassa: yhteinen taito on "tulo mitoista ja yksikön potenssi", joten hyväksyttävä, mutta nimi "Mitoista laskeminen" kattaa kaksi korttia; harkitse jakoa.
- fi-easy: "**Onko järkevä?.**" ylimääräinen piste.
- fi-easy-palaute "Kerro kolme särmää keskenään" on käsky, joka lähes antaa menetelmän; fi:n muotoilu on tasapainoisempi.

## Checked
Hash alussa/lopussa sama.
- Tilanteet uskottavia (tulitikkuaski 4-6x3-4,5x1,5-2,5 cm, suklaarasia, puupala; paperi, käyntikortti, vaneri); rajoitteet pitävät tilavuuden 10-1000 cm³ ja alan alle 1000 cm².
- Virheet nimeävät lipsahduksen (summa, pohja vain, ympärysmitta), eivät lukua; sävy neutraali.
- Järkevyys-rivi (yksikkö potenssina, tulos > pohjan ala, kun korkeus > 1 cm) pitää paikkansa kaikilla alueilla (korkeus ≥ 1,5 cm; sivut ≥ 5 cm).
- Ei painetta, ei ajastinta.
