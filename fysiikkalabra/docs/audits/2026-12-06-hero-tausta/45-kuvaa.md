# 45 rasteriavauskuvaa: reunamittaus (työjono 64.2, 2026-12-06)

Mitattu koodilla: jokaisen `assets/pics/*/*-hero.webp`-kuvan (45 kpl, joiden reunasta 50–90 % on kermaa) neljän reunan 0,4 %:n kaista: mediaaniväri, tasaisuus (osuus pikseleistä ±10 mediaanista RGB:ssä) ja CIE76 ΔE sivun taustaan `--bg` #f7f3ec. Kerma #f6f1e6 on ΔE ≈ 2 `--bg`:stä, ihmissilmän erotuskynnys on ΔE ≈ 2,3, joten reuna, jonka ΔE ≤ 3, on käytännössä sivun värinen; valkoinen (#fff) on ΔE ≈ 4,5.

Luokat: **A** kaikki tasaiset reunat ≈ sivun tausta (ΔE ≤ 15 tai valkoinen) → `darken` riittää. **A-lattia** sama, mutta alareunassa on kuvitettu lattia/pöytä, joka on kuvan sisältöä (ei laatikkoa) → `darken` riittää. **B** vähintään yksi muu reuna on tasainen ja selvästi eri väri (seinä, pöytä, taivas) → erottuu laatikkona, ei CSS:llä (väri on sisältöä). **C** ei tasaista reunaa → ei kosketa.

Yhteensä: A 9, A-lattia 36, B 0, C 1.

| Kuva | Luku | Reunavärit (ylä/ala/vas/oik) | ΔE sivun taustaan | Tasaisia reunoja | Valkoista kuvassa | Luokka | Ehdotettu korjaus |
|---|---|---|---|---|---|---|---|
| fy1-3 | fy1-3 | #f7f0e5/#cf83a0/#f7f0e5/#f7f0e5 | 3/47/3/3 | ylä, vas, oik | 3.7 % | A | darken-sääntö riittää (reuna ≈ sivun tausta) |
| fy1-7 | fy1-7 | #f8eee4/#e5d6c2/#f7ede1/#f7eee2 | 3/13/4/3 | ylä, ala | 0.5 % | A | darken-sääntö riittää (reuna ≈ sivun tausta) |
| fy10-heiluri | fy10-heiluri | #f6efe6/#ebc289/#f6efe6/#f6efe6 | 2/35/2/2 | ylä | 0.4 % | A | darken-sääntö riittää (reuna ≈ sivun tausta) |
| fy10-hissi | fy10-hissi | #f9f1e8/#f7f0e7/#f7f0e7/#f7f0e7 | 2/2/2/2 | ylä, ala | 0.5 % | A | darken-sääntö riittää (reuna ≈ sivun tausta) |
| fy10-jaahtyminen | fy10-jaahtyminen | #f5eee5/#e0b369/#f5ede5/#f5ede5 | 2/45/2/2 | ylä | 0.6 % | A | darken-sääntö riittää (reuna ≈ sivun tausta) |
| fy2-3 | fy2-3 | #f9efe5/#e7dcc9/#f9efe5/#f9efe5 | 3/10/3/3 | ylä, ala | 2.4 % | A | darken-sääntö riittää (reuna ≈ sivun tausta) |
| fy6-11 | fy6-11 | #f5eee3/#dfb46d/#f5eee3/#f5eee3 | 3/44/3/3 | ylä | 0.8 % | A | darken-sääntö riittää (reuna ≈ sivun tausta) |
| fy6-15 | fy6-15 | #f6efe6/#e8e3d9/#f5ede5/#f5eee6 | 2/6/2/2 | ylä, ala, vas, oik | 1.8 % | A | darken-sääntö riittää (reuna ≈ sivun tausta) |
| fy8-14 | fy8-14 | #f6efe4/#f3eadb/#f6efe4/#f6efe4 | 3/5/3/3 | ylä, ala, vas, oik | 3.9 % | A | darken-sääntö riittää (reuna ≈ sivun tausta) |
| fy1-8 | fy1-8 | #f5eee3/#f0ce95/#f3edde/#f5eee1 | 3/31/5/4 | ylä, ala | 1.2 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy10-induktio | fy10-induktio | #f6efe4/#e8b973/#f6efe4/#f6efe4 | 3/43/3/3 | ylä, ala | 6.8 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia); huom. valkoista 7 % kuvasta, darken sävyttää ne |
| fy10-jousivakio | fy10-jousivakio | #f6efe6/#e5b473/#f6efe4/#f6efe5 | 2/42/3/2 | ylä, ala | 1.3 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy10-kaasu | fy10-kaasu | #f5ede5/#ebc788/#f5ede5/#f5ede5 | 2/36/2/2 | ylä, ala | 5.5 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia); huom. valkoista 5 % kuvasta, darken sävyttää ne |
| fy10-lammonjohtuminen | fy10-lammonjohtuminen | #f3eee5/#eac88f/#f3eee5/#f3eee5 | 2/32/2/2 | ylä, ala | 1.9 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy10-leikkiauto | fy10-leikkiauto | #f5ede5/#dfb070/#f5ede3/#f5ede3 | 2/42/3/3 | ylä, ala | 0.1 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy10-mikroaaltouuni | fy10-mikroaaltouuni | #f6efe5/#ecbf7e/#f6efe4/#f6efe4 | 2/39/3/3 | ylä, ala | 1.0 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy10-muotokerroin | fy10-muotokerroin | #f7f0e7/#efbf7c/#f6efe4/#f7f0e5 | 2/41/3/3 | ylä, ala, vas, oik | 0.2 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy10-muuntaja | fy10-muuntaja | #f5ede5/#e7bc82/#f5ede5/#f5ede5 | 2/37/2/2 | ylä, ala | 1.3 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy10-paristo | fy10-paristo | #f6efe4/#f1cb8f/#f6efe4/#f6efe4 | 3/34/3/3 | ylä, ala | 2.3 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy10-planck | fy10-planck | #f8efe4/#ecc281/#f7ede1/#f6eddf | 3/38/4/4 | ylä, ala | 5.0 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia); huom. valkoista 5 % kuvasta, darken sävyttää ne |
| fy10-pomppukorkeus | fy10-pomppukorkeus | #f6efe6/#ebc686/#f6efe6/#f6efe6 | 2/36/2/2 | ylä, ala | 0.0 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy10-resonanssi | fy10-resonanssi | #f6efe6/#e5c07f/#f6efe6/#f6efe6 | 2/38/2/2 | ylä, ala | 2.7 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy10-tuulivoimala | fy10-tuulivoimala | #f6efe4/#e8bb79/#f6efe4/#f6efe4 | 3/40/3/3 | ylä, ala | 2.1 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy10-uppokuumennin | fy10-uppokuumennin | #f6efe6/#e7c38d/#f5ede5/#f6efe6 | 2/32/2/2 | ylä, ala | 2.7 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy10-vesivoima | fy10-vesivoima | #f3eee5/#e3bc83/#f3ede3/#f3ede5 | 2/36/3/2 | ylä, ala | 0.4 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy14-confinement-concepts | fy14-confinement-concepts | #f9f0e3/#efd39f/#f9f0e3/#f9f0e3 | 4/28/4/4 | ylä, ala | 0.5 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy14-iter-video | fy14-iter-video | #f6f1e7/#c79551/#f5efe6/#f6f1e7 | 2/51/2/2 | ylä, ala | 2.4 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy2-1 | fy2-1 | #f6efe4/#e1b470/#f6efe4/#f6efe4 | 3/43/3/3 | ylä, ala | 0.1 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy2-5 | fy2-5 | #f8efe2/#f1d3a2/#f4ebde/#f7ede1 | 4/27/4/4 | ylä, ala | 3.3 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy3-5 | fy3-5 | #f6efe4/#f0d8ac/#f6efe4/#f6efe4 | 3/23/3/3 | ylä, ala, vas, oik | 0.1 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy4-13 | fy4-13 | #f6efe6/#e6bb78/#f6efe6/#f6efe4 | 2/41/2/3 | ylä, ala | 0.9 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy6-10 | fy6-10 | #f5efe8/#e1b873/#f5efe8/#f5efe6 | 1/42/1/2 | ylä, ala | 0.1 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy6-14 | fy6-14 | #f3ebe0/#d6a45f/#f2eadf/#f2eadf | 4/47/4/4 | ylä, ala | 4.3 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy6-3 | fy6-3 | #f6efe4/#f1dfb5/#f5ede3/#f6eee2 | 3/20/3/3 | ylä, ala | 1.2 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy6-4 | fy6-4 | #f7eee1/#daac6a/#f7eddf/#f7eedf | 4/44/5/5 | ylä, ala | 6.0 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia); huom. valkoista 6 % kuvasta, darken sävyttää ne |
| fy6-6 | fy6-6 | #f9f0e3/#ddac6a/#f9f0e3/#f9f0e3 | 4/44/4/4 | ylä, ala | 1.5 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy6-9 | fy6-9 | #f5efe4/#e2b770/#f3eee3/#f5efe4 | 3/43/3/3 | ylä, ala | 1.8 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy7-10 | fy7-10 | #f5efe4/#dfb065/#f3eee3/#f5efe4 | 3/47/3/3 | ylä, ala | 0.5 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy7-16 | fy7-16 | #f7f0e5/#e4be7b/#f7f0e5/#f7f0e5 | 3/39/3/3 | ylä, ala | 2.6 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy7-4 | fy7-4 | #f6efe4/#e6be7f/#f6efe4/#f6efe4 | 3/38/3/3 | ylä, ala | 0.3 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy7-6 | fy7-6 | #f8f3e9/#e6bf78/#f8f3e9/#f8f3e9 | 2/41/2/2 | ylä, ala, vas, oik | 1.2 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy8-15 | fy8-15 | #f6efe6/#cec7b9/#f6efe6/#f6efe6 | 2/16/2/2 | ylä, ala, vas, oik | 0.3 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy8-5 | fy8-5 | #f5ede5/#bf924f/#f3ede5/#f3ede3 | 2/51/2/3 | ylä, ala | 10.0 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia); huom. valkoista 10 % kuvasta, darken sävyttää ne |
| fy8-8 | fy8-8 | #f6efe4/#d0a75f/#f6efe4/#f6efe4 | 3/47/3/3 | ylä, ala, vas, oik | 3.1 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy9-sahkokentta | fy9-sahkokentta | #f9f0e3/#af7b4f/#f9f0e3/#f7eee0 | 4/51/4/4 | ylä, ala | 1.6 % | A-lattia | darken-sääntö riittää (ylä- ja sivureuna kermaa, alareunassa kuvitettu lattia) |
| fy3-14 | fy3-14 | #f3eee5/#e9c48e/#f0eee1/#efede4 | 2/32/4/3 | - | 0.2 % | C | ei kosketa (ei tasainen reuna) |

## Kontaktikuva
`45-kuvaa-ennen.png`: luokat A, A-lattia ja B nykytilassa (ei CSS-muutosta) sivun taustavärillä (#f7f3ec), jotta nähdään, mikä erottuu laatikkona. Kunkin kuvan alla nimi ja luokka.

## Johtopäätös
- Kontaktikuvasta (sivun taustalla) näkyy: kaikki 45 ovat huoneita, joiden seinä on kermaa ja alareunassa on kuvitettu lattia tai pöytä. Seinän ero sivun taustaan on ΔE ≈ 2–4 (kynnys ≈ 2,3), joten kehys ei erotu laatikkona; ero näkyy lähinnä, kun kuva on lähellä sivun reunaa tai valkoista tekstikorttia. Lattia on kuvan sisältöä.
- B-luokkaa ei ole: yhdelläkään kuvalla ei ole tasaista, selvästi eri väristä reunaa ylä- tai sivureunalla. Yksi kuva on C (ei tasaista reunaa).
- Jos opettaja haluaa silti tasoittaa kermaerot: samat `darken`+suodatinsäännöt kuin 10 kuvalla (lista `site.css`:ssä tai build-luokka reunavärin mukaan). Riski: darken sävyttää kuvan valkoiset osat (esim. ikkunat, paperit) kermaisiksi; valkoista on kuvissa pääosin alle 5 %.
- Ei CSS-muutosta tässä vaiheessa.
