# Is the number of growing modes an oscillation count of the background? (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, regular center. One author, one session, no second reader. Scripts and logs: `index/`.
Labels: PROVED (argument here or in the named file; not refereed), CONDITIONAL (on a named statement), NUMERICAL (double precision, no error bounds), CONJECTURE, REFUTED, OPEN.
Notation of STABLE_NAKED.md. C = past cone of the singular point. N = number of growing modes without symmetries. K = k², q = 1−K, κ = K/q for self-similar solutions. e = ⟨a⟩/(1−⟨a⟩) for all solutions (e = κ if self-similar). Rates per unit of −log(u_*−u). (n,m) = label of STABLE_NAKED.md 4.4. P = period, k = drift. Each spectrum contains a coordinate mode of rate 1−⟨a⟩ (called "time shift" in STABLE_NAKED.md). It is not counted.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **The rule N = n+m−1 passed two new tests.** Two new echoing solutions, (5,1) and (6,1), have N = 5 and N = 6. The predicted sign of θ outside C is also right in both cases. | NUMERICAL (Section 3) |
| 1.2 | The open rates of the solution with P = 9.227 are resolved: N = 4 exactly. The next rates have real part −0.20. | NUMERICAL, three grids |
| 1.3 | **The label is not a winding number or a zero count of the background.** Eight such quantities, fixed before the computation, have equal values on solutions 2 and 3 (N = 3, 5), and equal values on (2,1), (3,1), and (4,1) (N = 2, 3, 4). | REFUTED as definitions, NUMERICAL (Section 4) |
| 1.4 | **Theorem 1.** No quantity that is constant along continuous paths of self-similar interiors, including interiors that are rough at C, gives N. The convergence may even be C^j up to C for each j < κ. | PROVED (4.3) |
| 1.5 | **Theorem 2.** For the smooth self-similar solutions K₀ = 1/3 < K₁ < …, N(K_n) = n, if γ has no zero on the imaginary axis except at 0 and if three further statements hold. | CONDITIONAL (5.2). Main condition NUMERICAL for 0.06 ≤ K ≤ 0.74 |
| 1.6 | **Theorem 3.** The Sturm–Maslov index of a self-similar interior is the number of rates **above 1**, not N. It is 0, 1, 1, 1, 1, 1, 2, … for n = 0, 1, 2, …. So the standard mechanism does not give N = n+m−1, even for m = 0. | equality PROVED; values NUMERICAL (5.1) |
| 1.7 | Echoing solutions have nonreal decaying modes, for example −0.956 ± 0.210i for (2,1). So no reduction to a self-adjoint, Sturm, or totally positive problem that keeps the whole spectrum exists. | NUMERICAL (6.2) |
| 1.8 | N ≥ 1 for each echoing solution. | **OPEN.** Not proved here, also not as an inequality |

1.9 **Plain meaning.** The counting rule is better supported than before: it predicted two new solutions correctly. But the two whole numbers in it are positions in a list. We could not read them from the shape of the solution. The usual proof method counts oscillations of the solution. It fails for two reasons: the oscillations are the same for solutions with different counts, and the method counts only the fast-growing disturbances.

 **Implication:** the first open case of censorship is not closed. A proof must use the smoothness at the past cone beyond a definite order, not only the shape of the field. **Verdict: good for the pattern, bad for the proposed proof.**

## 2. Prior work

2.1 *Channels:* web (3 queries), Zenodo (4), GitHub repositories (3) and code (3), README of the repository nmoinvaz/choptuik-large-d, and the lists in PARITY.md and STABLE_NAKED.md. The search is short. I did no arXiv full-text search. The Zenodo and GitHub repository queries returned nothing relevant.

| source | content used |
|---|---|
| Bizoń [math-ph/9910026](https://arxiv.org/abs/math-ph/9910026) | wave maps into S³: the number of growing modes equals the number n of the solution. The time-shift mode has rate 1 and n zeros. This is a Sturm argument |
| Bizoń–Wasserman gr-qc/0006034, gr-qc/0201046; Aichelburg–Bizoń–Tabor gr-qc/0512136 | with gravity: "exactly n unstable modes", numerical |
| [1705.03861](https://arxiv.org/abs/1705.03861) (search summary only) | the Maslov index gives the number of unstable eigenvalues for scalar reaction–diffusion equations |
| repository choptuik-large-d (unrefereed; README read) | solution n has 2n−1 growing modes for n = 1 to 11 at D = ∞ (certified for n = 1, 2). "Why … is not known". A code search for "maslov" gave no result |
| COUNTING.md, AMPLITUDE_CONE.md, FLOQUET_COUNT.md, MODECOUNT.md (this project) | Sturm count for self-similar solutions; pairing λ ↔ 2−λ; failure of nodal arguments; quantization condition for solutions (n,n) |

2.2 I found no Maslov index for critical-collapse spectra. No novelty is claimed.

## 3. Mode counts, and a blind test

3.1 **Method** (`index/small.py`). The collocation of `stable_naked/second.py`, with shift and invert at several real shifts. The artifacts of `floq.py` do not appear. *Controls:* (1,1), (2,2), and (3,3) give the known rates 2.674; 2.877, 1.761, 1.113; 3.092, 2.191, 1.679, 1.128, 0.713. The coordinate mode appears at 1−⟨a⟩ to 1e−4 or better if the grid in x is fine enough. I use it as the accuracy test.

3.2 **P = 9.227:** rates 2.558, 1.474, 1.183, 0.554; coordinate mode 0.2695 (expected 0.2696); next −0.196 ± 0.222i, which still moves with the grid. So N = 4. For (3,1) and (4,1) the largest unknown rates below 0.25 are also excluded: the next rates are −0.50 and −0.57.

3.3 **Prediction, written into this file before the search:** a solution (5,1) has N = 5 and θ·sign(k) < 0 where the exterior march ends. The solution (6,1) was found by accident in the same search. Its prediction, N = 6 and the sign +, follows from the rule, but I had not written it down.
- *Starts* (`next.py`): the shape of φ_c′ on its rising and falling piece, extrapolated linearly in n. No mode count enters.
- For (5,1) the converged run started from the pair (2,1), (3,1), with an overshoot of the target (4,1). For (6,1) it started from (3,1), (4,1), with an overshoot of the target (5,1). The numbers 5 and 6 come from the order in P, k, and ⟨a⟩ below, where e increases by about 1 per step. If a member of the list is missing, the labels change.

| label | P | k | ⟨a⟩ | e | growing rates | coordinate mode: found / expected | N | sign outside |
|---|---|---|---|---|---|---|---|---|
| (2,1) | 3.940 | 0.514 | 0.550 | 1.22 | 2.564, 0.746 | 0.454 / 0.450 | 2 | + |
| (3,1) | 4.580 | 0.695 | 0.682 | 2.15 | 2.450, 1.056, 0.556 | 0.3174 / 0.3179 | 3 | − |
| (4,1) | 5.15 | 0.782 | 0.758 | 3.12 | 2.370, 1.219, 0.734, 0.430 | 0.2426 / 0.2424 | 4 | + |
| **(5,1), new** | 5.65 | 0.832 | 0.805 | 4.13 | 2.316, 1.309, 0.870, 0.559, 0.347 | 0.1944 / 0.1951 | **5** | **−** |
| **(6,1), new** | 6.08 | 0.863 to 0.866 | 0.837 to 0.840 | 5.14 to 5.24 | 2.275, 1.364, 0.961, 0.677, 0.453, 0.294 | 0.1643 / 0.1629 | **6** | **+** |

- *Evidence.* Newton converges quadratically to 1e−13 in the collocation, on two or three grids each. Coarse grids in x give wrong periods (5.77 and 6.80), and there the coordinate mode is wrong by 10 % to 90 %. The time grids are 81 to 145 points.
- *Second formulation* (`sign.py`, harmonics): normalized residual 1.7e−2 for (5,1) and **1.2e−1 for (6,1)** at 28 harmonics. So it does not confirm (6,1) independently.
- *Exterior.* The march from C stops at 2m/r = 0.60 and 0.55, as for the known trapped solutions. I did not compute trapped spheres for the new solutions.
- *The next rates* are −0.28 for (5,1) and −0.25 ± 0.25i for (6,1).

3.4 *Observation.* ⟨a⟩ of (n,1) is close to K_{n−1}: 0.550, 0.682, 0.758, 0.805, 0.838 against 0.576, 0.697, 0.766, 0.809, 0.840. So (n,1) looks like the self-similar solution (n,0) with one short reversal per period, and one additional growing mode. [NUMERICAL]

3.5 (4,2) and (4,3) were not found (8 and 6 starts). So the rule has no new test for m ≥ 2.

## 4. Can the label be defined from the background?

4.1 **Definitions fixed first** (`labels.py`, two grids, equal results). Zeros of φ_c′ per period and zeros of θ on C were known before for six solutions. All others are new.

| quantity | (1,1) | (2,2) | (3,3) | (2,1) | (3,1) | (4,1) | (3,2) |
|---|---|---|---|---|---|---|---|
| **N** | **1** | **3** | **5** | **2** | **3** | **4** | **4** |
| L1 zeros of φ_c′ | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| L2 zeros of θ on C | 2 | 2 | 2 | 0 | 0 | 0 | 2 |
| L3 winding of (∂_tφ, θ) on C | −1 | −1 | −1 | 0 | 0 | 0 | −1 |
| L4 winding of (φ_c′, φ_c″) | −1 | −1 | −1 | −1 | −1 | −1 | −1 |
| L5 = L3−L4 | 0 | 0 | 0 | 1 | 1 | 1 | 0 |
| L6 most zeros in x of θ; of φ_u | 1; 1 | 1; 1 | 1; 1 | 2; 2 | 2; 2 | 2; 2 | 1; 1 |
| L8 extrema on C of a; of θ | 4; 2 | 4; 2 | 4; 2 | 2; 2 | 2; 2 | 2; 2 | 8; 2 |
| L7 floor(e) | 0 | 1 | 3 | 1 | 2 | 3 | 2 |
| L9 n+m−1 from the rounded lengths of the two pieces | 1 | 3 | 5 | 2 | **2** | **2** | **5** |

- L6 also contains the zeros of ∂_xh. Their maximum is 2 or 3 for the first six columns and moves with the grid for (3,2) (5, then 7). It is 3 for (2,2) and (3,3), so it does not separate them.
- **Mismatches.** L1 to L6 and L8 are equal on (2,2) and (3,3), and equal on (2,1), (3,1), and (4,1). So no function of them is N. [REFUTED]
- L9 fails on three of seven solutions, in bold.
- L7 is the only integer that changes along (n,1). It gives n = floor(e)+1 for all solutions with m ≤ 2, including the two new ones and K_n (there it is NM's definition). It fails for (3,3) and (4,4), where floor(e) = 3 and 4. It does not give m.
- **So (n,m) still has no independent definition for echoing solutions.**

4.2 **What L7 counts.** On C the j-th transverse derivative of a perturbation grows at the mean rate (j+1)⟨a⟩−j. This is positive exactly for j < e. So L7 is an order of smoothness. It is not an oscillation count.

4.3 **Theorem 1 [PROVED; inputs COUNTING.md 2.6, 4.1; AMPLITUDE_CONE.md 1.6].** *Let F be a quantity of center-regular interiors that is constant along paths that are continuous in C^∞ inside C and in C^{j,α} up to C, for all j+α < κ. Then F takes the same value at all K_n. So F does not determine N, given N(1/3) = 0.*
*Proof.*
1. For 0 < K < 1 the interior is the unique orbit from an analytic node, and it depends continuously on K. It has a smooth part and a term p^κ at C. So on [K_n, K_{n+1}] the path is continuous in C^{j,α} for j+α < κ(K_n), and κ(K_n) > n.
2. So F(K_n) = F(K_{n+1}) for each n.
3. N(K_n) ≥ 1 for n ≥ 1 (AMPLITUDE_CONE.md 1.6, computer-assisted). ∎
- *Input N(1/3) = 0:* rates ≥ 1 are excluded by proof (COUNTING.md 1.4). Rates in (0,1) are excluded by the closed form of γ in NAKED_MODE.md 3.4, which was matched and not derived.
- *Consequence.* Winding numbers of finitely many scale-invariant variables on the center, on C, or inside belong to this class, as long as the curve does not meet the excluded point on the path. A correct label must see the derivatives of order above κ at C.

## 5. Self-similar solutions: what index theory gives

5.1 **Theorem 3 [PROVED; COUNTING.md 3.2, AMPLITUDE_CONE.md 3.2, 4.1].** *For 0 < K < 1 these numbers are equal: the number of rates with Re λ > 1; the number of negative directions of E = ½∫(G²X_ξ² + (G²)_ξX²)dξ; the number of zeros of the center-regular solution g₀ at λ = 1; the number of times the Riccati variable σ, σ_ξ = (G²−σ)²/G², passes through infinity (a zero that has moved to the cone is included).* The last number is the Maslov index of the path of Lagrangian lines spanned by g₀.
- The equation contains λ only through (λ−1)². So λ = 1 is its only self-dual rate. A Sturm count can therefore compare only with the rate 1.
- **Values:** 0, 1, 1, 1, 1, 1, 2, 2 for n = 0 to 7, against N = n. For n ≥ 2 the difference is the number of modes in 0 < λ < 1. These are not eigenvalues of the self-adjoint problem. They are zeros of the continued coefficient γ (resonances). **This is the first place where the standard mechanism fails.**

5.2 **Theorem 2 [CONDITIONAL].** *Assume, for 0 < K < 1:*
- *(A) γ(iω;K) ≠ 0 for real ω ≠ 0, and no zero of γ comes from infinity in Re λ ≥ 0;*
- *(B) c(K) has exactly one zero K_n in κ ∈ (n,n+1), and it is simple;*
- *(C) γ(1±K_n;K_n) ≠ 0;*
- *(D) N(1/3) = 0.*

*Then N(K_n) = n for all n.*
*Proof.* Let Z(K) be the number of zeros of γ in Re λ > 0, with the convention of NAKED_MODE.md 3.5 for absent poles.
1. By (A), Z changes only at λ = 0. By (3.1) of NAKED_MODE.md, γ(0;K) is a nonzero multiple of c(K). So it changes only at K_n, or where κ is an integer.
2. At K_n: c → −∞ as κ → n⁺ for n ≥ 1, and c → +∞ as κ → (n+1)⁻ (COUNTING.md 4.1). For n = 0, c < 0 below 1/3. So the simple zero has c′ > 0. By Theorem 3 of NAKED_MODE.md one zero enters Re λ > 0. So Z increases by 1.
3. At κ = n: the pole λ_p = 1−q(n+1) = (κ−n)/(κ+1) passes through 0. Near it γ = r/(λ−λ_p) + regular part. γ(0;K) has the pole −r/λ_p there. By (3.1) this comes from the pole of c, with residue −R_n ≠ 0. So r ≠ 0, and no zero of γ is near 0. Z does not change.
4. At K_n itself, the zero near 1−K cancels with the pole, by (C) and NAKED_MODE.md 3.8. So N(K_n) = Z(K_n⁻) − 1.
5. (D) gives Z = 1 below 1/3 and Z = 2 above it. By induction Z(K_n⁻) = n+1. ∎
- *Meaning.* Here n is the **number of smooth solutions that the path has passed**. It is an intersection number with the set c = 0, not a winding number of one solution.
- *Evidence.* (A): `imag_axis.py`, 17 values of K from 0.06 to 0.74, 0.001 ≤ ω ≤ 6. No zero; for K < 1/3 the ratio of abs(γ) to its value at K = 1/3 is at least 0.34, and for K > 1/3 at least 1.01. Control at K = 1/3: closed form to 7e−6. The matching fails at K = 0.78. (B), (C): numerical for n ≤ 3 or more (COUNTING.md, NAKED_MODE.md). The absence of zeros from infinity is not proved.
- *Relation to the known parity theorem.* The identity (−1)^N = (−1)ⁿ sign c′(K_n) is proved without (A). Theorem 2 is compatible with it. (A) excludes pairs.

5.3 **Unconditional statement for this class [PROVED, computer-assisted, from AMPLITUDE_CONE.md 1.6].** Every smooth self-similar solution with K ≠ 0, 1/3 has N ≥ 1, with a rate above 1. With (D), N = 0 occurs only at K = 1/3.

## 6. Echoing solutions: Hamiltonian structure and where it fails

6.1 **What exists.** The gauge-invariant equation ∇ₐ(Z∇ᵃX) = 0 is Hamiltonian in the radial direction. The phase space is a space of functions of time over one period, with factor e^{λt}. The regular form is FLOQUET_COUNT.md (3.1). Center regularity and the condition at C are the two subspaces. The form pairs the rate λ with 2−λ.

6.2 **Obstructions, in the order in which they occur.**
1. *Self-duality only on Re λ = 1.* For real λ ≠ 1 the operator with ∂_t+λ−1 has the adjoint with ∂_t−(λ−1). In the self-similar case both are equal, because no term is linear in λ−1. With time-dependent coefficients they are different. So there is no path of self-adjoint operators in real λ, and crossings have no sign.
2. *Wrong line.* The line Re λ = 1 can count only the rates above 1. For (2,2), (3,3), (3,2), and (n,1), n = 2 to 6, these numbers are 3, 4, 3, and 1, 2, 2, 2, 2. N is 3, 5, 4, and 2, 3, 4, 5, 6.
3. *Infinite index.* In the time direction the quadratic form has both signs on infinite-dimensional spaces (FLOQUET_COUNT.md 4.1.2). A relative index must replace the Morse index.
4. *Nonreal spectrum* (1.7). At large D also growing pairs are nonreal (repository, cited in MODECOUNT.md 2.6). A self-adjoint, Sturm, or totally positive structure for all modes would make all rates real. A cooperative system would still allow a real leading mode, but the cones tested so far are not preserved (FLOQUET_COUNT.md 4.4).
5. *No reference solution.* In Bizoń's argument the time shift solves the equation at rate 1 and its zeros give the count. Here the time shift is X = 0 in the gauge-invariant equation.

6.3 **What survives: a winding number at complex rates [PROVED for self-similar solutions; FORMAL for echoing ones].** Put F(ν) = ν(1+ν)γ(1+ν). If F ≠ 0 on the axis, then
 number of rates above 1 = −(1/2π)·(change of arg F(iω) from ω = −∞ to +∞).
*Proof.* F is analytic in Re ν > 0 and tends to a nonzero limit at infinity, since γ ~ const·ν^{−2} from the center behavior V ~ 2/ξ². Use the argument principle. ∎ This is Levinson's theorem. It holds without self-adjointness. But it is a count of the linearized problem. It does not connect the count with the background.

6.4 **Inequality N ≥ 1.** Not obtained. *First failing line* of the energy argument: for a self-similar interior dE/dT = 2E − (square), so E < 0 is preserved. For an echoing interior the coefficients depend on T, and dE/dT has the additional term ½∫(∂_TG²X_ξ² + …), without a sign. The general statement "alternating and smooth implies N ≥ 1" is false for a neighboring wave equation (FLOQUET_COUNT.md 5.3). So a proof must use the field equations in this term.

## 7. Controls

| case | requirement | result |
|---|---|---|
| K = 1/3 | N = 0 | rule: (1,0) gives 0. Theorem 2 takes this as input (D). The Maslov index is 0 [PROVED] |
| self-similar family | parity identity of NAKED_MODE.md | compatible (5.2) |
| sigma model, n = 0, 1, 2 | N = 0, 1, 2 | the count is the Sturm count, with n = number of interior passages through π/2. All growing rates there are above 1 (PARITY.md 5.3), so the rate 1 is the right comparison. **It is a different mechanism**, although the formula N = n is the same. With gravity it is NUMERICAL |
| sigma model, n = 0, small coupling | naked with N = 0 | Theorems 1 to 3 do not conflict with it. They say nothing about nakedness |

## 8. Strongest statements, first unproved line, consequences

8.1 **Strongest proved statement on the question:** Theorem 1. The rule N = n+m−1 is not refuted. The form "N is a homotopy invariant of the background curve" is refuted.
8.2 **CONJECTURE.** (i) N = n+m−1. New support: two new solutions, one with a prediction written before. (ii) Every smooth solution except K = 1/3 has a real rate above 1. In all 10 echoing solutions with computed rates the largest rate is real, between 2.27 and 3.21. (ii) is sufficient for the first open case and does not need a label. For self-similar solutions it is proved (5.3).
8.3 **First unproved line:** "Let 𝔅 be a smooth echoing solution. Then E, or a form equivalent to it, decreases below zero on some perturbation over one period." For the count itself it is condition (A) of Theorem 2, and for m ≥ 1 a definition of m.
8.4 **Genericity.** Nothing new is proved for smooth generic censorship. If (ii) is proved, smooth data whose rescaled interior converges to one naked echoing solution are meager (EXIT_ECHO.md Theorem 5). Limit sets that are not one orbit stay open (PARITY.md 8.1).
8.5 **Next step.** The solutions (n,1) approach self-similar values of ⟨a⟩ (3.4). For large n one can try to construct (n,1) from (n,0) with one reversal, and to transfer the proved rate above 1. This would give N ≥ 1 for infinitely many echoing solutions. All of them are expected to be trapped, so this does not reach the naked ones.

## 9. Check first
1. Theorem 2, step 3 (pole crossing), and the convention for absent poles.
2. The solution (6,1): the grids still differ by 0.003 in ⟨a⟩.
3. The numbers of rates above 1 depend on rates near 1. The value 1.056 of (3,1) is stable on all grids. The rate 0.961 of (6,1) is 0.969 to 0.975 on the other two grids.
4. For (3,3) one grid shows a pair 0.02 ± 0.07i with large tails. I treat it as an artifact. Earlier winding counts give N = 5.
5. L1 to L9 were not computed for the two new solutions, except the zeros of φ_c′ (2 each).

## 10. Files (`index/`)
With `$PY` after `. refcode/env.sh`: `labels.py` (4.1), `lengths.py` (L9), `small.py STATE NT NE K shifts` (3.1 to 3.3; `small*.log`), `next.py`, `coll.py`, `coll2.py` (search), `sign.py` (3.3). With `../.venv/bin/python`, inside `index/`: `imag_axis.py` (5.2). Solutions: `sol/last_s51_81.npz` (5,1), `sol/last_s61_81.npz` and `last_s61_113.npz` (6,1).
