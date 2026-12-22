VERDICT: PASS
CONTENT-HASH: 9c505c0559ea65ef

## Blocking
- None.

## Polish
- [Minor] content/fi, fi-easy captures, resistanssi Sijoitus: at 360 px the product wraps after "·", leaving the fraction on an indented second line; write it as one fraction.
- [Minor] content/fi Järkevyys: "lyhyt, paksu ja hyvää johdetta" reads stiffly; write "Lyhyen, paksun ja hyvin johtavan johtimen resistanssi on pieni."

## Checked
- Added µΩ·m conversion sentence renders without clipping.
- Opened the fi, en and fi-easy 360 px card captures (solution open) of fy6-r-johdin; diff since ab16879b.
- Rendered FY6-rutiinit pages (three languages; 360, 768, 1280 px, all details opened): no horizontal overflow, broken images or KaTeX errors (scripted, not viewed).
