VERDICT: PASS
CONTENT-HASH: 8565149cd7f2a676

## Blocking
- Ei estäviä. Kierroksen 1 kohta 1 (väärä perustelu "Annetuissa arvoissa on 3 merkitsevää numeroa" ja 42 riviä, joissa vastauksessa oli keksitty desimaali) on korjattu kahdella tavalla:
  - Vastaus-vaihe perustelee nyt kaikilla kielillä desimaalimäärällä ("Lukemat on annettu samalla desimaalimäärällä…"). Väite pitää paikkansa kaikissa yhdeksässä kontekstissa.
  - Alueet on rajattu niin, ettei $x-z$ mene kymmenpotenssin alle: keittiö $x\ge125$ ja $z\le25$, kävelijä $x\ge12{,}5$ ja $z\le2{,}5$. Erotukset ovat vähintään $100\,\text{g}$ ja $10{,}0\,\text{s}$.

## Polish
- viivain: perustelu "Viivaimen pää on kulunut" on ennallaan (ks. kierros 1). Malli toimii silti.

## Checked
- `rutiini-hash` oli sama alussa ja lopussa: 8565149cd7f2a676.
- Kävin läpi muutokset: kaksi alueen alarajaa, Vastaus-lauseet ja kysymykset ("todellinen massa", "kulunut aika", "kappaleen todellinen pituus") kielillä fi, en ja fi-easy sekä ruuvin "pää".
- Rakensin taulukon uudelleen ja laskin kaikki 900 riviä kaavalla $x-z$. Poikkeamia 0.
- Tarkistin jokaiselta riviltä, että $x$:llä, $z$:lla ja vastauksella on sama desimaalimäärä. Poikkeamia 0, kun niitä oli kierroksella 1 42.
- Laskin kaikki 25 testiä, esim. $199-25=174$ ja $3{,}00-0{,}99=2{,}01$. Poikkeamia 0.
- Vastausten vaihteluvälit: keittiö $100$–$187\,\text{g}$, kävelijä $10{,}0$–$18{,}7\,\text{s}$. Muut kontekstit ennallaan ja realistisia.
