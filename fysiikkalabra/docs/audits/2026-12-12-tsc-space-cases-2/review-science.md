# Science review: case-rocketlab, case-astroscale, case-kuva (transatlantic/jakso.json)

No P0. Two P1s for Rocket Lab, two P1s for Astroscale, one P1 for Kuva. Every number was recomputed (script results below).

## Calculations (recomputed)
| Task | Result | Well-posed? |
|---|---|---|
| 2 x 37 kW x 180 s | 13.32 MJ = 3.70 kWh | yes, if "each" is stated as an assumption (see P1-1) |
| battery at 200 Wh/kg | 3.70 kWh / 0.2 kWh/kg = 18.5 kg (nine engines: about 167 kg) | yes |
| 15 m at 1 cm/s | 1500 s = 25 min | yes |
| v = 2 pi r / T, r = 1.5 m, T = 100 s | 0.094 m/s, about 9 cm/s (about 9 times the closing speed) | yes; good contrast |
| 7.5 km/s orbital speed | sqrt(GM/r) = 7.62 km/s at 500 km, 7.56 km/s at 600 km | fine as "about" |
| 1000 x 1000 x 200 x 2 B | 4.0e8 B = 400 MB (381 MiB); RGB 8-bit for comparison: 3 MB | yes; the answer key should say 1 MB = 10^6 B |

## P1
**P1-1 (Rocket Lab, stronger than the source).** "Each engine has two motors of $37\,\text{kW}$ each." The source (ru-wiki) says only "Each engine has two small motors that generate 37 kW (50 hp)". That could mean 37 kW in total. Fix: "Each engine has two small motors; Wikipedia gives their power as $37\,\text{kW}$." In (a), make it an assumption: "Assume each of the two pump motors gives $37\,\text{kW}$ …". (The source's "over 1 MW for nine engines" fits 2 x 37 kW better, but the text still must not claim "each".)

**P1-2 (Astroscale, source line wrong).** "The 15 m approach is from Wikipedia, which cites Astroscale". Wikipedia's citations for the 15 m figure are Via Satellite (Dec 2024), Ars Technica, Space.com and smallsatnews.com, not Astroscale. The article also carries a conflict-of-interest banner ("A major contributor … close connection with its subject"). Fix: "The 15 m approach and the 'first' claim are from Wikipedia, which cites trade press (Via Satellite, Ars Technica); the Wikipedia article is flagged for a possible conflict of interest."

**P1-3 (Astroscale, overstated).** "Its ADRAS-J spacecraft was the first to approach a piece of space debris in low Earth orbit". This is Wikipedia's wording, but it is the strongest reading available, and it appears on a COI-flagged page. The same page calls the 15 m approach "the closest approach ever achieved by a commercial company", and JAXA does not say "first". It is also doubtful as a bare fact: crewed missions retrieved dead satellites in LEO in the 1980s. Fix: "ADRAS-J is described as the first commercial spacecraft to approach and inspect a large piece of space debris in low Earth orbit".

**P1-4 (Kuva, source line inaccurate).** "a secondary source that cites Kuva Space, VTT and others". None of the Hyperfield page's references is a Kuva Space page. They are VTT, ESA InCubed, SpaceNews, AgroTech Space, AeroMorning, eoPortal, Nanosats DB, Copernicus, SatNews and NASASpaceFlight. Fix: "a secondary source that cites VTT, ESA and space-industry news sites; not Kuva Space's own pages."

## P2
**P2-1 (Rocket Lab).** "How much electrical energy do they use": 37 kW is the motors' output, and the electrical input is somewhat larger. Add "(assume no losses)". Optional hook from el-wiki that suits the "why still worth it" question: the second stage drops two empty batteries to shed mass, and the payload increase in 2020 was "mainly due to battery advancements".

**P2-2 (Rocket Lab).** "flies from the Māhia peninsula" sounds exclusive. el-wiki also lists LC-2 at Wallops, USA. Fix: "flies mainly from …".

**P2-3 (Astroscale, made-up spin conflicts with the source).** JAXA reports the real stage showed "hardly any rotation around its long axis", but (a) supposes "the stage turns once in $100\,\text{s}$". Fix: "suppose another piece of debris tumbles once in 100 s (the real H-IIA stage barely rotated, JAXA found)". This also makes it a good reason why observing first matters.

**P2-4 (Astroscale, order).** "came as close as 15 m and flew once around the stage" implies the 15 m approach came first. Going by the dates of Wikipedia's own references, the fly-around footage was published in July 2024 and the 15 m approach in Nov/Dec 2024 (this is my inference from those dates). Fix: "Later in 2024 it flew once around the stage and, in a later manoeuvre, came as close as about 15 m."

**P2-5 (Astroscale).** "The stage has no parts made for being approached or captured" is correct per JAXA's note *3. JAXA's list also includes attitude control and communication, so it could read "no working controls, radio or markers, reflectors or docking mechanisms".

**P2-6 (Kuva).** The title says "satellites that measure colours" and the text says "instead of three colours". Hyperspectral bands usually extend beyond visible light (near-infrared), so "colours" is a mild simplification. Suggest "…many narrow wavelength bands, including some we cannot see, instead of three broad colour bands".

Verified as stated by the sources: Electron dates (21 Jan 2018, three CubeSats; 11 Nov 2018), carbon composite, "first electric-pump-fed engine to power an orbital rocket", Li-polymer batteries, 200–300 kg to 500 km SSO. GOSAT/H-IIA 2009, 23 May 2024 at about 50 m (JAXA). Hyperfield support from VTT and ESA, on-board processing, 1A 6U on 16 Aug 2024 Transporter-11, 1B on 23 Jun 2025.
