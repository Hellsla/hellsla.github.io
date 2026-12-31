# Sisältökorjaukset B 1220 (FY6, kohdat 56–67 ja 91–93)

Opettaja hyväksyi suomenkieliset tekstit 2026-12-30 (`docs/audits/2026-12-30-sisaltokorjaukset/README.md`). Englanti ja selkosuomi sanovat saman asian. Rivit "ratkaisu" ja "kaapeli" ovat paikkoja, joissa sama asia toistuu.

| Kohta | Kieli | Tiedosto | Ennen | Jälkeen |
|---|---|---|---|---|
| 56 | suomi | `fy6-6/exercises/exercises.json` | kun virta on ampeereina tai teho watteina? | kun teho on watteina? |
| 56 | englanti | `fy6-6/exercises/exercises.json` | when the current is in amperes or the power in watts? | when the power is in watts? |
| 57 | suomi | `fy6-9/inquiry.json` | Etsi simulaatiolla, kuinka kauan lataus $10\,\%$:sta noin $50\,\%$:iin kestää ja kuinka kauan $90\,\%$:sta täyteen. | Aseta varaustasoksi alussa ensin $10\,\%$ ja kirjaa, millä latauksen kestolla varaustaso on noin $50\,\%$. Aseta sitten varaustasoksi alussa $90\,\%$ ja kirjaa, millä kestolla kenno on täynnä. |
| 57 | englanti | `fy6-9/inquiry.json` | Use the simulation to find how long charging takes from $10\,\%$ to about $50\,\%$ and how long from $90\,\%$ to full. | First set the charge level at the start to $10\,\%$ and record the duration of charging at which the charge level is about $50\,\%$. Then set the charge level at the start to $90\,\%$ and record the duration at which the cell is full. |
| 57 | selkosuomi | `fy6-9/inquiry.json` | Etsi simulaatiolla, kuinka kauan lataus kestää $10\,\%$:sta noin $50\,\%$:iin. Etsi myös, kuinka kauan se kestää $90\,\%$:sta täyteen. | Aseta varaustasoksi alussa ensin $10\,\%$. Kirjaa, millä latauksen kestolla varaustaso on noin $50\,\%$. Aseta sitten varaustasoksi alussa $90\,\%$. Kirjaa, millä kestolla kenno on täynnä. |
| 58 | suomi | `fy6-9/inquiry.json` | Kuinka monen puhelimen akun täyden latauksen verran energiaa varavirtalähteestä saadaan, kun häviöt otetaan huomioon? Vastaa latauskertoina. | Kuinka monta kertaa puhelimen akun voi ladata tyhjästä täyteen varavirtalähteen energialla, kun häviöt otetaan huomioon? Vastaa yhden desimaalin tarkkuudella. |
| 58 | selkosuomi | `fy6-9/inquiry.json` | Kuinka monen puhelimen akun täyden latauksen verran energiaa varavirtalähteestä saadaan, kun häviöt otetaan huomioon? Vastaa latauskertoina. | Kuinka monta kertaa puhelimen akun voi ladata tyhjästä täyteen varavirtalähteen energialla? Ota häviöt huomioon. Vastaa yhden desimaalin tarkkuudella. |
| 58 | englanti | `fy6-9/inquiry.json` | How many full charges of the phone battery does the energy from the power bank correspond to when the losses are taken into account? Give the answer as a number of charges. | How many times can the phone battery be charged from empty to full with the energy of the power bank when the losses are taken into account? Give the answer to one decimal place. |
| 59 | suomi | `fy6-9/exercises/exercises.json` | b) Laske lataus–purku-hyötysuhde, kun purkausvirta on $2{,}0\,\text{A}$. | b) Laske lataus–purku-hyötysuhde eli purkauksessa saadun energian suhde lataukseen käytettyyn energiaan, kun purkausvirta on $2{,}0\,\text{A}$. |
| 59 | selkosuomi | `fy6-9/exercises/exercises.json` | b) Laske lataus–purku-hyötysuhde, kun purkausvirta on $2{,}0\,\text{A}$. | b) Laske lataus–purku-hyötysuhde, kun purkausvirta on $2{,}0\,\text{A}$. Se on purkauksessa saadun energian suhde lataukseen käytettyyn energiaan. |
| 59 | englanti | `fy6-9/exercises/exercises.json` | b) Calculate the charge–discharge efficiency when | b) Calculate the charge–discharge efficiency, that is, the ratio of the energy obtained in discharging to the energy used in charging, when |
| 60 | suomi | `fy6-10/exercises/solutions.md` | Vastaus hyväksytään taulukon painoksesta riippumattomalla toleranssilla. | Vastaus hyväksytään, vaikka vakio olisi taulukossasi pyöristetty hieman eri tavalla. |
| 60 | englanti | `fy6-10/exercises/solutions.md` | The tolerance covers small differences between editions of the table. | The answer is accepted even if the constant in your table is rounded slightly differently. |
| 60 | selkosuomi | `fy6-10/exercises/solutions.md` | Taulukon eri painosten pienet erot eivät haittaa, koska vastauksessa on toleranssi. | Vastaus hyväksytään, vaikka vakio olisi taulukossasi pyöristetty vähän eri tavalla. |
| 61 | suomi | `sovella/tasks.json` | siirtyy lämpönä pariston sisäisessä resistanssissa? | muuttuu sisäenergiaksi pariston sisäisessä resistanssissa? |
| 61 | englanti | `sovella/tasks.json` | is transferred as heat in the internal resistance of the battery? | becomes internal energy in the internal resistance of the battery? |
| 61 ratkaisu | suomi | `sovella/solutions.md` | vastukseen siirtyvä teho $P$ ja pariston sisäisessä resistanssissa lämpönä siirtyvän tehon osuus pariston koko sähkötehosta | vastukseen siirtyvä teho $P$ ja se osuus pariston koko sähkötehosta, joka muuttuu sisäenergiaksi pariston sisäisessä resistanssissa |
| 61 ratkaisu | suomi | `sovella/solutions.md` | pariston sähkötehosta siirtyy lämpönä pariston sisällä | pariston sähkötehosta muuttuu sisäenergiaksi pariston sisällä |
| 61 kaapeli | suomi | `sovella/solutions.md` | ja kaapeliin siirtyy lämpönä $ | ja teho, jolla sähköenergiaa muuttuu kaapelin sisäenergiaksi, on $ |
| 61 kaapeli | suomi | `sovella/solutions.md` | *Kaapeli.* Kaapeliin siirtyy lämpönä teho $$ | *Kaapeli.* Teho, jolla sähköenergiaa muuttuu kaapelin sisäenergiaksi, on $$ |
| 61 ratkaisu | selkosuomi | `sovella/solutions.md` | vastukseen siirtyvä teho $P$ ja pariston sisäisessä resistanssissa lämpönä siirtyvän tehon osuus pariston koko sähkötehosta | vastukseen siirtyvä teho $P$ ja se osuus pariston koko sähkötehosta, joka muuttuu sisäenergiaksi pariston sisäisessä resistanssissa |
| 61 ratkaisu | selkosuomi | `sovella/solutions.md` | pariston sähkötehosta siirtyy lämpönä pariston sisällä | pariston sähkötehosta muuttuu sisäenergiaksi pariston sisällä |
| 61 kaapeli | selkosuomi | `sovella/solutions.md` | ja kaapeliin siirtyy lämpönä $ | ja teho, jolla sähköenergiaa muuttuu kaapelin sisäenergiaksi, on $ |
| 61 kaapeli | selkosuomi | `sovella/solutions.md` | *Kaapeli.* Kaapeliin siirtyy lämpönä teho $$ | *Kaapeli.* Teho, jolla sähköenergiaa muuttuu kaapelin sisäenergiaksi, on $$ |
| 61 ratkaisu | suomi | `sovella/solutions.md` | Sähkötehosta siirtyy lämpönä sekä vastuksessa että pariston sisällä, ja pariston koko teho on näiden summa $E I$. | Sähköenergiaa muuttuu sisäenergiaksi sekä vastuksessa että pariston sisällä, ja pariston koko teho on näiden tehojen summa $E I$. |
| 61 ratkaisu | selkosuomi | `sovella/solutions.md` | Sähkötehosta siirtyy lämpönä sekä vastukseen että pariston sisälle. Pariston koko teho on näiden summa $E I$. | Sähköenergiaa muuttuu sisäenergiaksi sekä vastuksessa että pariston sisällä. Pariston koko teho on näiden tehojen summa $E I$. |
| 61 kaapeli | suomi | `sovella/solutions.md` | kaapeliin siirtyy lämpönä $0{,}80\,\Omega \cdot (4{,}3\,\text{A})^2 \approx 15\,\text{W}$, melkein kolminkertainen teho aiempaan | sähköenergiaa muuttuu kaapelin sisäenergiaksi teholla $0{,}80\,\Omega \cdot (4{,}3\,\text{A})^2 \approx 15\,\text{W}$, joka on melkein kolminkertainen aiempaan |
| 61 kaapeli | selkosuomi | `sovella/solutions.md` | kaapeliin siirtyy lämpönä $0{,}80\,\Omega \cdot (4{,}3\,\text{A})^2 \approx 15\,\text{W}$ | sähköenergiaa muuttuu kaapelin sisäenergiaksi teholla $0{,}80\,\Omega \cdot (4{,}3\,\text{A})^2 \approx 15\,\text{W}$ |
| 61 ratkaisu | englanti | `sovella/solutions.md` | that is transferred as heat in the internal resistance | that becomes internal energy in the internal resistance |
| 61 ratkaisu | englanti | `sovella/solutions.md` | Electric power is transferred as heat both in the resistor and inside the battery, and the whole power of the battery is the sum of these, $E I$. | Electrical energy becomes internal energy both in the resistor and inside the battery, and the whole power of the battery is the sum of these powers, $E I$. |
| 61 ratkaisu | englanti | `sovella/solutions.md` | of the electric power of the battery is transferred as heat inside | of the electric power of the battery becomes internal energy inside |
| 61 kaapeli | englanti | `sovella/solutions.md` | and the heat transferred to the cable is $ | and the power at which electrical energy becomes internal energy of the cable is $ |
| 61 kaapeli | englanti | `sovella/solutions.md` | The power transferred to the cable as heat is $$ | The power at which electrical energy becomes internal energy of the cable is $$ |
| 61 kaapeli | englanti | `sovella/solutions.md` | $0.80\,\Omega \cdot (4.3\,\text{A})^2 \approx 15\,\text{W}$ is transferred to the cable as heat, almost | electrical energy becomes internal energy of the cable at a power of $0.80\,\Omega \cdot (4.3\,\text{A})^2 \approx 15\,\text{W}$, almost |
| 62 | suomi | `fy6-11/exercises/solutions.md` | Kaikki varaukset ovat saman askeleen kokonaislukukertoja. Pienimmän varauksen oletetaan olevan yksi askel, jos muiden suhteet siihen ovat kokonaislukuja. | Kaikki varaukset ovat alkeisvarauksen kokonaislukukertoja. Pienimmän varauksen oletetaan olevan yksi alkeisvaraus, jos muiden varausten suhteet siihen ovat kokonaislukuja. |
| 62 | selkosuomi | `fy6-11/exercises/solutions.md` | Kaikki varaukset ovat saman askeleen kokonaislukukertoja. Pienimmän varauksen oletetaan olevan yksi askel, jos muiden suhteet siihen ovat kokonaislukuja. | Kaikki varaukset ovat alkeisvarauksen kokonaislukukertoja. Pienimmän varauksen oletetaan olevan yksi alkeisvaraus, jos muiden varausten suhteet siihen ovat kokonaislukuja. |
| 62 | englanti | `fy6-11/exercises/solutions.md` | All the charges are whole-number multiples of the same step. The smallest charge is assumed to be one step if the ratios of the others to it are whole numbers. | All the charges are whole-number multiples of the elementary charge. The smallest charge is assumed to be one elementary charge if the ratios of the other charges to it are whole numbers. |
| 63 | suomi | `fy6-11/exercises/solutions.md` | Pisaroiden varaukset ovat eri suuria mutta tarkasti samojen askelten monikertoja: | Pisaroiden varaukset ovat erisuuruisia mutta mittaustarkkuuden rajoissa saman varauksen monikertoja: |
| 63 | selkosuomi | `fy6-11/exercises/solutions.md` | Pisaroiden varaukset ovat eri suuria, mutta ne ovat tarkasti samojen askelten monikertoja. | Pisaroiden varaukset ovat erisuuruisia, mutta mittaustarkkuuden rajoissa ne ovat saman varauksen monikertoja. |
| 63 | englanti | `fy6-11/exercises/solutions.md` | are of different sizes but exact multiples of the same steps: | are of different sizes but, within the precision of the measurement, multiples of the same charge: |
| 64 | suomi | `fy6-11/exercises/exercises.json` | Rajaa kutsutaan läpilyöntikestävyydeksi. | Rajaa kutsutaan läpilyöntilujuudeksi (MAFY-taulukossa läpilyöntikestävyys). |
| 64 | selkosuomi | `fy6-11/exercises/exercises.json` | Rajaa kutsutaan läpilyöntikestävyydeksi. | Rajaa kutsutaan läpilyöntilujuudeksi (MAFY-taulukossa läpilyöntikestävyys). |
| 64 ratkaisu | suomi | `fy6-11/exercises/solutions.md` | saavuttaa läpilyöntikestävyyden. Suurin | saavuttaa läpilyöntilujuuden. Suurin |
| 64 ratkaisu | suomi | `fy6-11/exercises/solutions.md` | saavuttaa läpilyöntikestävyyden, ja raossa | saavuttaa läpilyöntilujuuden, ja raossa |
| 64 ratkaisu | suomi | `fy6-11/exercises/solutions.md` | Ilman läpilyöntikestävyys $E = 3{,}0\,\text{kV/mm}$ (MAFY, annettu | Ilman läpilyöntilujuus $E = 3{,}0\,\text{kV/mm}$ (MAFY, annettu |
| 64 ratkaisu | selkosuomi | `fy6-11/exercises/solutions.md` | yhtä suuri kuin läpilyöntikestävyys. | yhtä suuri kuin läpilyöntilujuus. |
| 64 ratkaisu | selkosuomi | `fy6-11/exercises/solutions.md` | kasvaa läpilyöntikestävyyden suuruiseksi | kasvaa läpilyöntilujuuden suuruiseksi |
| 64 ratkaisu | selkosuomi | `fy6-11/exercises/solutions.md` | Ilman läpilyöntikestävyys on $E = 3{,}0\,\text{kV/mm}$ (MAFY, annettu | Ilman läpilyöntilujuus on $E = 3{,}0\,\text{kV/mm}$ (MAFY, annettu |
| 65 | suomi | `fy6-13/inquiry.json` | Q U$ on niiden tulo. | Q U$ on verrannollinen niiden tuloon. |
| 66 | suomi | `fy6-13/inquiry.json` | Q U$ on varauksen ja jännitteen tulo, ja | Q U$ on verrannollinen varauksen ja jännitteen tuloon, ja |
| 65 | selkosuomi | `fy6-13/inquiry.json` | Q U$ on niiden tulo. | Q U$ on verrannollinen niiden tuloon. |
| 66 | selkosuomi | `fy6-13/inquiry.json` | Q U$ on varauksen ja jännitteen tulo, ja | Q U$ on verrannollinen varauksen ja jännitteen tuloon, ja |
| 65 | englanti | `fy6-13/inquiry.json` | Q U$ is their product. | Q U$ is proportional to their product. |
| 66 | englanti | `fy6-13/inquiry.json` | Q U$ is the product of the charge and the voltage, and | Q U$ is proportional to the product of the charge and the voltage, and |
| 67 | suomi | `fy6-16/inquiry.json` | koska auton laturin ja ohjauselektroniikan oma kulutus jakautuu pidemmälle ajalle. | koska auton laturi ja ohjauselektroniikka kuluttavat energiaa koko pidemmän latauksen ajan. |
| 67 | englanti | `fy6-16/inquiry.json` | because the own consumption of the charger of the car and the control electronics is spread over a longer time. | because the charger of the car and the control electronics use energy during the whole of the longer charging. |
| 67 | selkosuomi | `fy6-16/inquiry.json` | Auton laturi ja ohjauselektroniikka kuluttavat itsekin energiaa, ja kulutus jakautuu pidemmälle ajalle. | Auton laturi ja ohjauselektroniikka kuluttavat itsekin energiaa koko pidemmän latauksen ajan. |
| 91 | suomi | `fy6-15/lesson.md` | ja sen voi kääntää takaisin päälle. | ja sen voi kääntää takaisin päälle, kun ylikuorma tai vika on poistettu. |
| 91 | selkosuomi | `fy6-15/lesson.md` | taas laukeaa, ja sen voi kääntää takaisin päälle. | taas laukeaa. Sen voi kääntää takaisin päälle, kun ylikuorma tai vika on poistettu. |
| 91 | englanti | `fy6-15/lesson.md` | a circuit breaker trips and is switched back on. | a circuit breaker trips and can be switched back on once the overload or fault has been removed. |
| 92 | suomi | `fy6-15/exercises/solutions.md` | kuten hanaan; muuten virta ohittaa kengät. | kuten hanaan. Jos hän koskee, virta ohittaa kengät. |
| 92 | selkosuomi | `fy6-15/exercises/solutions.md` | kuten hanaan. Muuten virta kulkee kenkien ohi. | kuten hanaan. Jos hän koskee, virta kulkee kenkien ohi. |
| 92 | englanti | `fy6-15/exercises/solutions.md` | such as a tap; otherwise the current bypasses the shoes. | such as a tap. If they touch such a thing, the current bypasses the shoes. |
| 93 | suomi | `fy6-15/lesson.md` | jalat pysyvät vierekkäin tai tasajalkaa hyppien | jalat pysyvät vierekkäin, tai tasajalkaa hyppien |
| 93 | selkosuomi | `fy6-15/lesson.md` | jalat pysyvät vierekkäin tai tasajalkaa hyppien | jalat pysyvät vierekkäin, tai tasajalkaa hyppien |
| 93 | suomi | `fy6-15/kalvot.json` | jalat pysyvät vierekkäin tai tasajalkaa hyppien | jalat pysyvät vierekkäin, tai tasajalkaa hyppien |
| 61 | selkosuomi | `sovella/tasks.json` | siirtyy lämpönä pariston sisäiseen resistanssiin? | muuttuu sisäenergiaksi pariston sisäisessä resistanssissa? |
| 92 sama asia | suomi | `fy6-15/inquiry.json` | laitteeseen; muuten virta kulkee kenkien ohi, eikä kenkiä | laitteeseen. Jos hän koskee, virta kulkee kenkien ohi, eikä kenkiä |
| 92 sama asia | selkosuomi | `fy6-15/inquiry.json` | laitteeseen. Muuten virta kulkee kenkien ohi, eikä kenkiä | laitteeseen. Jos hän koskee, virta kulkee kenkien ohi, eikä kenkiä |
| 92 sama asia | englanti | `fy6-15/inquiry.json` | device at the same time; otherwise the current bypasses the shoes, and shoes | device at the same time. If they touch one, the current bypasses the shoes, and shoes |
| 58 seuraus | kaikki | `fy6-9/inquiry.json` | (ei palautetta arvolle 1,8) | Virhearvon 1,75 palaute näkyy myös arvolla 1,8, koska tehtävä pyytää nyt yhden desimaalin |
| 64 palaute | suomi | `fy6-11/exercises/exercises.json` | läpilyöntikestävyydestä | läpilyöntilujuudesta |
| 67 | englanti | `fy6-16/inquiry.json` | during the whole of the longer charging. | during the whole of the longer charging time. |
| 92 sama asia | selkosuomi | `fy6-15/exercises/solutions.md` | Kenkiä ei pidä pitää suojana | Kenkiä ei saa pitää suojana |
| 64 palaute | selkosuomi | `fy6-11/exercises/exercises.json` | kuin läpilyöntikestävyys $3 | kuin läpilyöntilujuus $3 |

## Täsmennys kohtaan 61 (B 1224 kohta 3, B 1227)

Sovella, fy6-s1 c. Kysymys: "…kuinka suuri osa pariston antamasta sähköenergiasta muuttuu sisäenergiaksi pariston sisäisessä resistanssissa?" (oli "pariston koko sähkötehosta"). Ratkaisun Kysytty ja Vastaus puhuvat samasta energiasta, ja periaatteessa on perustelu "Energian osuus on yhtä suuri kuin tehojen suhde, koska aika on sama." Sama asia englanniksi ja selkosuomeksi. Luvut ja kaavat eivät muuttuneet.
