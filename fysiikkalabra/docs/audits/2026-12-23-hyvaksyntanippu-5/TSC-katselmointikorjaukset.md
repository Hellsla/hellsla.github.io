# TSC: katselmointien jälkeiset korjaukset

Katselmoinnit: `katselmointi-science.md` (PASS) ja `katselmointi-pedagogy.md` (FAIL, neljä olennaista puutetta M1–M4). Nämä sanamuodot eivät ole riveillä, jotka opettaja on nähnyt, joten ne **odottavat opettajan hyväksyntää**. Tunnus: M = pedagogiikan olennainen, P = pedagogiikan pieni, T = tieteen pieni.

## M1 (olennainen), `lessons/lesson-02.json`
- **NYT:** you will test how material and thickness change how fast a warm container cools.
- **UUSI:** you will test how the material of the wall layer changes how much a warm container cools.
- **Miksi:** Projektikortin kysymys on kohdan korjauksen jälkeen pelkästä materiaalista.

## M1 (olennainen), `lessons/lesson-06.json`
- **NYT:** How do material and thickness change how fast a warm container cools?
- **UUSI:** How does the material of the wall layer change how much a warm container cools?
- **Miksi:** Sama.

## M2 (olennainen), `lessons/lesson-13.json`
- **NYT:** match your test record from Lesson 8?
- **UUSI:** match your test records (Lesson 8, and Lesson 12 if you report version 2)?
- **Miksi:** Muuten version 2 tuloksista kirjoittava ryhmä "korjaisi" lukunsa version 1 lukuihin.

## M3 (olennainen), `lessons/lesson-05.json`
- **NYT:** For build C, one partner does it once and you compare every row. Then your partner causes one fault on purpose, with the power off, by pulling out one end of one wire, and you find it with the checklist.
- **UUSI:** For build C, give your partner the table and the rule once and compare the decisions row by row. Then your partner causes one fault on purpose: in builds A and B by pulling out one end of one wire with the power off, in build C by changing one number in the sheet. You find the fault.
- **Miksi:** Paperiversiossa C ei ole johtoja eikä virtaa.

## M3 (olennainen, turvallisuus), `lessons/lesson-05.json`
- **NYT:** Disconnect the power. Your partner pulls out one end of one wire and leaves it free, without telling you which one (or changes one number in the sheet). Your partner never moves a wire to another pin. Then connect the power, find the fault with the checklist and write what you checked, in order. Disconnect the power again before you put the wire back.
- **UUSI:** Builds A and B: disconnect the power. Your partner pulls out one end of one wire and leaves it free, where it touches no metal, without telling you which one. Your partner never moves a wire to another pin. Then connect the power, find the fault with the checklist and write what you checked, in order. Disconnect the power again before you put the wire back. Build C: your partner changes one number in the sheet without telling you which one. Find it and write what you checked, in order.
- **Miksi:** Sama; lisäksi irrotettu 5 V:n johto ei saa koskea metalliin, kun virta kytketään.

## M4 (olennainen), `lessons/lesson-08.json`
- **NYT:** change one thing and test again ($10\,\text{min}$).
- **UUSI:** change one thing and test again ($10\,\text{min}$). If your test takes more than about $25\,\text{min}$, write the update while you wait and do the second test in Lesson 12.
- **Miksi:** Oppitunnin 6 lupaama poikkeus puuttui oppitunnilta 8, jossa ryhmä sitä tarvitsee.

## M4 (olennainen), `lessons/lesson-06.json`
- **NYT:** write the update while the cups cool and leave the second test for lesson 12.
- **UUSI:** write the update while the cups cool and leave the second test for lesson 12, where you test only the changed version.
- **Miksi:** Koko testin toisto ei mahdu oppitunnille 12.

## M4 (olennainen), `lessons/lesson-12.json`
- **NYT:** at least five tries (the same number as for version 1 or more).
- **UUSI:** at least five tries (the same number as for version 1 or more; for a long cooling test, the same number as for version 1).
- **Miksi:** Pitkässä jäähtymistestissä toistoja on vain kolme.

## T2 (pieni), `lessons/lesson-06.json`
- **NYT:** A test that fits in $40\,\text{min}$ is feasible.
- **UUSI:** A test that fits in about $25\,\text{min}$ is feasible; up to $40\,\text{min}$ if you write the update while you wait.
- **Miksi:** Sama ehto kuin tekstissä.

## T4 (pieni, turvallisuus), `jakso.json`
- **NYT:** (a small circuit, for example a transistor or motor-driver module, that lets the board switch the fan on and off;
- **UUSI:** (a ready-made transistor or motor-driver module that lets the board switch the fan on and off;
- **Miksi:** Voi lukea pelkkänä transistorina, joka tarvitsisi myös vastuksen ja diodin.

## T6 (pieni), `lessons/lesson-10.json`
- **NYT:** Which system gets less power to pay for it?
- **UUSI:** Which system gets less power to pay for it? If they already have all the spare power, say why no such plan exists.
- **Miksi:** Tehtävällä ei aina ole ratkaisua.

## T7 (pieni, turvallisuus), `lessons/lesson-11.json`
- **NYT:** Needs a USB power supply in the greenhouse;
- **UUSI:** Needs a USB power bank that someone charges (not in the cost table);
- **Miksi:** Verkkolaite kosteassa tilassa on kurssin oman turvaohjeen vastainen.

## P3 (pieni), `lessons/lesson-16.json`
- **NYT:** Do this at home with your final Mission Log entry;
- **UUSI:** (korvattu alla, kohta K2, lesson-16)
- **Miksi:** Merkintä kirjoitetaan jo tunnilla.

## P6 (pieni), `jakso.json`
- **NYT:** The others listen to a mixed group and write down one difference between the books. The mixed group compares how each book treats the same questions: what fails, and who decides?
- **UUSI:** The mixed group compares how each book treats the same questions: what fails, and who decides? The others listen to a mixed group and write down one difference between the books.
- **Miksi:** Järjestys: ensin mitä sekaryhmä tekee, sitten mitä muut tekevät.

## P8 (pieni), `jakso.json`
- **NYT:** These two simple rules are good at different things.
- **UUSI:** Compare two simple rules. Each is good at a different thing.
- **Miksi:** Edellä on nimetty vain yksi sääntö.

## Toisen kierroksen huomautukset (K2)
Tiede ja pedagogiikka: PASS toisella kierroksella. Alla olevat kohdat on tehty sen jälkeen, eikä niitä ole katselmoitu uudelleen.

## K2 (pieni), `lessons/lesson-02.json`
- **NYT:** with your own materials and thicknesses.
- **UUSI:** with your own materials.
- **Miksi:** A1:n kysymys koskee vain materiaalia.

## K2 (pieni), `lessons/lesson-12.json`
- **NYT:** at least five tries ($15\,\text{min}$).
- **UUSI:** at least five tries, or for a long cooling test as many as for version 1 ($15\,\text{min}$).
- **Miksi:** Sama sääntö kuin vaiheessa 4.

## K2 (pieni), `lessons/lesson-12.json`
- **NYT:** Your new test record, at least five tries
- **UUSI:** Your new test record from Step 4
- **Miksi:** Sama.

## K2 (pieni), `lessons/lesson-12.json`
- **NYT:** so that both versions are tested in the same conditions.
- **UUSI:** so that both versions are tested in the same conditions. For a long cooling test, put one cup of version 1 beside the cups of version 2 instead.
- **Miksi:** Jäähtymiskierros kestää noin 13 min eikä mahdu viiteen minuuttiin.

## K2 (pieni), `lessons/lesson-16.json`
- **NYT:** Do this at home with your final Mission Log entry; it is not part of the $75\,\text{min}$. Use your Mission Log,
- **UUSI:** Do this at home, after the lesson; it is not part of the $75\,\text{min}$. Use your Mission Log with its final entry,
- **Miksi:** Kohta P3 selkeämmin.

## Jätetty tekemättä
Muut pienet huomautukset ovat raporteissa: tieteen kohta 3 (hiekkakerroksen paksuus simulaation ohjeessa) ja pedagogiikan kohdat 1, 4, 5, 7 ja 9–13.
