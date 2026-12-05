VERDICT: FAIL
CONTENT-HASH: c53608571cdc6603

## Blocking
- exercises.json fy1-5-L2-09, option 10^7 feedback: "Todennäköisesti tunnit on muunnettu sekunneiksi kahteen kertaan" is wrong. Converting twice gives 36·3600·3600 = 4,7·10^8 s, which is 10^8, not 10^7. The feedback also states a snail speed (1,8 cm/s) that no nameable error leads to. Fix: choose an error that really gives 10^7 (e.g. dividing by a walking speed of about 0,02 m/s), or change the option to 10^8 and name the double conversion.
- exercises.json fy1-5-L2-09, option 10^3 feedback: "luettu jakolaskun tulos 36 h minuuteiksi tai sekunneiksi muuntamatta oikein" does not give a reasoning error that leads to 10^3 s. 36 h = 2160 min, so the same number is not 10^3 s. 10^4 feedback only says "auton vauhti", not an error. Each wrong option must name the reasoning and compute its result. Fix: for 10^4, "5 m/s olisi 10^4 s: 180 000 m : 5 m/s = 3,6·10^4 s (km/h luettu m/s:ksi)"; for 10^3, a conversion that gives it (e.g. 36 h taken as 36 min and multiplied by 60 s, 2,2·10^3 s).

## Polish
- reasons[3] ("5 m/s, koska 5 km/h") leads to 3,6·10^4 s, which is the 10^4 option. Say so in its feedback, because that links the reason to the option.
- solutions.md Järkevyys: "runsaat puolitoista vuorokautta" is exactly right, but add "kävelyä tauotta ei jaksaisi, joten malli on vain arvio".

## Checked
- Level 2 fits: t = s/v plus hour-to-second conversion and a walking-speed assumption. It repeats no worked example and no other Voyager-type task.
- Assumption 4…6 km/h gives 108 000…162 000 s. Reference 1,3·10^5 has mantissa 1,3, so R1 and R2 hold.
- The correct option, the 10^4 numbers (3,6 h = 1,3·10^4 s) and the 10^3 speed (about 650 km/h) are arithmetically right.
- Reasons 2 and 3 name real errors (t = sv with its unit, km/(km/h) directly into seconds). The solution has all seven parts.
- Option lengths are short and should fit 360 px.
