VERDICT: PASS
CONTENT-HASH: b21aed0cbc65a37d

## Blocking
None.

## Polish
- solutions.md, s2 d, Substitution: 4190 · 17 / 2.26·10^6 = 0.03152, which rounds to 0.032, not 0.031 (tasks.json `value` is also 0.031, inside its 10 % tolerance). The final "about 3 %" is right. Check the Finnish too.
- solutions.md, s3 c, Principle: "(part d) estimates the effect of warming)" has a stray bracket; read "(part d estimates the effect of warming)".
- solutions.md, s3 d: the closing sentences ("The calculated time is a rough estimate …") sit inside the temperature bullet; in the Finnish they are a paragraph of their own that applies to every choice of assumptions.
- s3 c, tick 2 (as in the Finnish): the reason why gauge and absolute differences agree is not asked in the part.

## Checked
- Delta review: the only change since the last PASS (5c8816224d6a973c) is s2 d, tick 3, r m_h → r m_v (git diff). The previous Polish item on it is closed.
- The equation cmΔT = r m_v is right: the heat released as the water cools from 117 °C to 100 °C vaporises part of it. The symbol now agrees with tick 4 and the solution's Find, Formula and Substitution lines; no m_h is left in tasks.json or solutions.md.
- Recomputed s2 d: m_v/m = 0.0315, about 3 %. The five ticks still add up to the part's 5 points.
- The other tasks and solutions are unchanged since the last PASS and were not reviewed again; the last three Polish items are carried over from that report.
