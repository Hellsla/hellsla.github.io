VERDICT: FAIL
CONTENT-HASH: cbcf62bef6ca803b

## Blocking
- [Major] -en.png, graph — time ticks read '0,4 0,8 1,2 1,6' (decimal comma) beside English text using '.'. The .en.png file exists on disk but preview/en/FY5-rutiinit.html still references the Finnish PNG. Reference the .en picture on the English page, rebuild, recapture.
- [Major] all captures, Muunnokset — a display box is followed by a lone '.' on its own line after A = 4,0·10^-2 m. Remove the trailing period or keep the conversion inline on one line.
- [Major] fi-easy capture, Kaava — the aligned wrap puts 'T = 2\pi\sqrt{m/k} ⇒ m' on row 1 and '= kT^2/(4\pi^2)' on row 2 under the first equals sign, so it reads as a continuation of the left side (T = … = kT²/4π²) and the asked quantity is cut from its value. Write two separate equations ($ T = 2\pi\sqrt{m/k} $ and $ m = kT^2/(4\pi^2) $) with no ⇒ chain.

## Polish
- [Minor] fi Järkevyys — 'antaa jäykkyyteen nähden pienen voiman' is unclear; e.g. 'Muutaman senttimetrin venymällä jousivoima on vain muutaman newtonin suuruinen.' (for science: check the range).
- [Minor] graph — the -6 tick label is missing although 6 is shown.

## Checked
- fi, en (force), fi-easy (mass) captures; graph A = 4 cm and T = 0,80 s agree with solutions.
- Captures in scratchpad/rev/shots (360 px, solution open), taken 19:09; picture files under assets/pics/fy5 were regenerated at 19:11, after capture.
