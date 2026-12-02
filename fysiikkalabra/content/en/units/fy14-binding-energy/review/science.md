VERDICT: FAIL
CONTENT-HASH: 55c4c090e94eff51

Blocking
1. (A, assessment 7) Three common-mistake values can never trigger their feedback. The page's answer check (`flJudge`: accepted within max(2 %, tol); "close" up to 5 %) returns "close" before any task mistake is matched, and `inquiry.js` §4 skips mistakes when the state is "close". Recomputed: mass-data 0.029279 u (bare proton) is 3.6 % from 0.030377 u, so it is "close". fe-binding 8.553 MeV (bare proton) is 2.7 % off and 8.371 MeV (56 H atoms) is 4.8 % off, so both are "close". A student who makes exactly the proton/atom error that find-error teaches is told they are nearly right, and the corrected feedback never shows. Fix: make the method errors reachable, for example by letting a task's own `mistakes` override "close" in the shared check (a shared change), or drop these three mistakes and rely on the hints.

Polish
- explorer-findings criterion 2 still names "silver-107 or tin-120". The explorer question now says "a nucleus of your own with A close to 112".
- The hash changed during the review (68357d80694c15bc → 55c4c090e94eff51). The working-tree edit only re-breaks two hint chains (mass-data, fe-binding), with the same numbers. Judged on the current text.

Checked
One script recomputed every number from the task text. Helium: Δm 0.030377 u, B 28.30 MeV, B/A 7.074 MeV, 0.753 %. Corrected mass-data mistake: 2·1.007276 + 2·1.008665 − 4.002603 = 0.029279 u, correct. fe-binding: Δm 0.528464 u, B 492.26 MeV, B/A 8.7904 MeV, m_parts 56.4634 u, 0.936 %. Its mistake values are 492.26, 8.553 and 8.371. The comparison with He-4 (7.07) is right, the solution is symbolic first, and the precision is justified. D–T: Δm 0.018883 u, Q 17.59 MeV, 2.82·10⁻¹² J, B(D) 2.224, B(T) 8.482, check 17.59. check-2: 2.224 MeV, with the right distractors. find-error: 27.27 MeV, and the reworded neutron-option feedback is correct. The new rounding note is right: 0.03 u gives 1.24 %, three-decimal masses give 0.031 u, 2.1 %. The star model answer now says "lower B/A, mass larger than two iron nuclei", correct. "1/12 of the mass of a carbon-12 atom" is correct. Explorer: top three B/A are Ni-62, Fe-56, Cu-63, and Ag-107 8.554 and Sn-120 8.505 are present. Q(U-235 → Ba-141 + Kr-92 + 3n) is 173.3 MeV (1784 → 1957). Per-nucleon values: 0.85 and 3.52 MeV. Tea: 62.9 kJ, 7.0·10⁻¹³ kg.
