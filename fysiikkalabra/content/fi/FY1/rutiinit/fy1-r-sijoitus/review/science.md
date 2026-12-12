VERDICT: PASS
CONTENT-HASH: 3b73ee68a713c346

## Blocking
None.

## Polish
- massa-litra, Järkevyys (fi, fi-easy, en): uusi rivi ei enää sano "painaa" eikä päädy kehäpäätelmään, mutta se on heikko tarkistus. "Paljon pienempi kuin ρ" pätee myös virhearvoon ρV/100 (esim. 650 · 23,4 / 100 = 152 kg < 650), joten rivi ei paljasta tavallisinta muunnosvirhettä. Lisäksi kevyt-kontekstissa V on enintään 99,9 L, jolloin massa on vain noin kymmenesosa ρ:sta. Tarkempi muoto olisi: "1 L on 1/1000 m³, joten m ≈ ρ/1000 · V".
- nopeus-min, Järkevyys: kierroksen 1 ehdotus $v\cdot(60\,t)\,\text{s}$ jäi tekemättä. Ei estä hyväksymistä.

## Checked
- Kierros 2 (delta). Tämä raportti korvaa kierroksen 1 raportin (FAIL, hash c261dd7d1d54da57), jossa oli Blocking-kohdat 1–4.
- `rutiini-hash` alussa ja lopussa sama: 3b73ee68a713c346.
- Blocking 1–4 on korjattu. Kunkin kontekstin vastausten vaihteluväli kaikista riveistä:
  - tiheys/neste 650–999 kg/m³ ja tiheys/kappale 650–999 kg/m³
  - nopeus/kävelijä 1,03–2,15 m/s
  - nopeus/juoksija 2,00–7,95 m/s
  - nopeus-min/juoksija 3,34–6,66 m/s
  - nopeus-min/kävelijä 1,00–2,08 m/s
  - pyöräilijä 3,01–12,0 m/s
  - massa-litra 0,700–69,8 kg

  Mikään rivi ei ylitä maailmanennätysvauhtia, kävely pysyy kävelynä ja nesteiden tiheydet ovat todellisten nesteiden luokkaa.
- Laskin uudelleen kaikki 1200 riviä ja jokaisen virhearvon omilla kaavoillani (Decimal, ROUND_HALF_UP, 3 merkitsevää). Kaavat: s/t, s/(60t), m/V, ρV/1000; virheille st, t/s, s/t raaka-arvoista, 60s/t, V/m, ρV ja ρV/100. Poikkeamia 0.
- Laskin itse kaikki 21 käsin laskettua testiä, myös uudet ja muutetut: 399/50,0 = 7,98; 998/(60 · 2,50) = 6,65; 6,00/0,00920 = 652; 5,00/0,00700 = 714; 6,30/0,00880 = 716. Kaikki täsmäävät, ja testien syötteet ovat kontekstiensa arvoalueilla.
- Tekstien diff (fi, en, fi-easy) on luettu. fi-easyn selite "(tarkkuutta kertovia numeroita)" on fysikaalisesti oikein. Kontekstien tilannetekstit sopivat uusiin arvoalueisiin. Kappale, jonka ρ < 1000 kg/m³, on uskottava (esim. puu).
- `physics_phrases.py`: ei osumia.
