VERDICT: PASS
CONTENT-HASH: b6acebb315bdc330

## Blocking
None.

## Polish
- "sarake voi vielä kasvaa" (matkasarake, pre-existing): with the opposite sign of the error it shrinks; "voi vielä muuttua" is exact.

## Checked (delta, 2026-12-23)
- Axis test: the signed reading changes one way at the start of the lift and the other way when the lift stops. Correct for either axis direction.
- Question 2 now asks for the velocity at the stop, as the Loppunopeus bullet and the extension do.
- Simulated trip with $\delta a = \pm 0{,}02\,\text{m/s}^2$: $v/t$ at the stop returns $\delta a$ exactly, and the distance error equals $\tfrac12 |v_\text{loppu}| t_\text{loppu}$. The last-row velocity would give almost twice $\delta a$, so the new warning is needed.
- Looked at the drift figure: $v_\text{loppu}$ is marked at the last row, as the text says.
