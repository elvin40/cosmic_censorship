# Conflict between our growing mode and the stability theorems of Singh–Zheng and Zheng

Date: 2026-12-28. One referee. Scripts and logs: `feedback/sz_conflict/`. No existing file was changed.
Labels: **PROVED** = a complete argument is written here or in the cited section. **NUMERICAL ONLY** = floating-point evidence. **UNCHECKED** = not tested here.
SZ = arXiv:2605.16095v1. Z = arXiv:2605.16235v1. Both were read as arXiv HTML; the downloads are deleted.

## 1. Verdict

1.1 **Their step is wrong.** The step is in the proof of SZ Proposition 5.38. It says that the field-shift solution (r̂, Ψ̂) = (0, r̊) at σ = −1 satisfies the outgoing condition "by Lemma 5.36" and is a multiple of Ψ_out,−1. It is not. PROVED (Section 4).

1.2 Lemma 5.36 is false at σ = −1. That value must be excluded, as σ = −q_k is. PROVED.

1.3 Proposition 5.14 (cancellation), Lemma 5.35 (exactly one zero), and estimate (5.110) are not the problem. The numerics agree with all three. W(σ, −1) has exactly one zero in the SZ box. The zero is at σ* = −1 + 2k² + O(k⁴), and not at −1.

1.4 `PRIOR_WORK_2.md` 2.2 item 3 needs a correction. It says that we have two zeros, σ = −1 and σ*, so that (5.110) must fail. That is wrong. W(−1, −1) ≠ 0: it is about −2k².

1.5 Our mode is in their class. It is not a gauge mode, not a change of k, and not an effect of the exterior extension. A second evolution code in another gauge gives the same rate.

1.6 Consequence. The single-pole expansion (5.119) and the contour argument (6.20) of SZ use the wrong pole. The proofs of SZ Theorems 3.1 and 3.2 fail, and so does the input of Z (Z Theorem 2.17). The decay bounds themselves are contradicted by the mode.

## 2. Exact statements of the papers

2.1 **Class** (SZ Definition 2.2; I = [−1, 0], α ∈ (1, 2)): 𝒞_N^{α,δ}(I) = { f ∈ C^N(I∖{0}) ∩ C¹(I) : |z|^{j−α} d^j f/dz^j ∈ C^{0,δ}, 2 ≤ j ≤ N }. "The function spaces with α > p_k are considered to be of high regularity in the paper."

2.2 **SZ Theorem 3.1** ("Fix k² to be a sufficiently small non-zero number"): data (r_p⁰, φ_p⁰) ∈ 𝒞_N^β × 𝒞_N^{p_k,δ}, β ∈ (p_k + 1/4, 2), N ≥ 5, φ_p⁰ = c₀φ̊ + φ₁. Then for i + j ≤ 1, |∂_u^i ∂_v^j (r_p − c₀ r_k)| ≤ C(…)(−u)^{α′q_k − i − q_k j} with α′ > p_k. So α′q_k > 1.

2.3 **SZ Theorem 3.2** has the same bounds with c₀ = 0 for φ_p⁰ ∈ 𝒞_N^α, α ∈ (p_k, 3/2), β ∈ (α + 1/4, 2).

2.4 **Z Theorem 3.1**: nonlinear, r = r_k on the initial cone, φ_p⁰ ∈ 𝒞̄_N^{p_k,δ}, N ≥ 6. Bound (3.5): |μ − μ_k| ≲ (−u)^{αq_k − 1}, with α > p_k. So the mass ratio must converge to the background.

2.5 **Proposition 5.14**: for σ ∈ I_[−1−η, −η] ∖ {−q_k} there are two outgoing solutions with leading terms (1, kq_k/σ) and (0, 1 + σ/q_k), with holomorphic coefficients. Its first-order relations are

 (5.44) a₁ = −(k²σ + k²(2+k²)) λ₀/(σ−k²) a₀ − 2kλ₀(1+k²)/(σ−k²) A₀,
 (5.45) A₁ = λ₀(k²A₀ + k³a₀)(σ + 2 + k²)/((σ−k²)(q_k+σ)).

Here (r̂, Ψ̂) = (a₀, A₀) + (a₁, A₁)(−z) + …, and λ₀ = r̊′(0).

2.6 **Lemma 5.35**: "For k sufficiently small and |η| ≤ 1/10, in the region I_[−1−η,−η] ∩ {|ℑσ| ≤ 1}, 𝒲(σ,−1) has only one solution σ = σ_*." **(5.110)**: det[r̂_out Ψ̂_out](−1) = (1 + σ/q_k) + O(k).

2.7 **Lemma 5.36**: "Fix σ ∈ I_[−1−η,−η]∖{−q_k}. Then (r̂_p, Ψ̂_p) satisfies the outgoing boundary condition if and only if (r̂_p, Ψ̂_p) ∈ C_z^α up to z = 0, where α is the smallest integer larger than −(σ+k²)/q_k."

2.8 **Proposition 5.38**: "𝒲(σ,−1) has only one zero at σ = −1." Its proof says: "Since r̊ ∈ C_z², we have that (0, r̊) also satisfies the outgoing boundary condition by Lemma 5.36. Then by our construction, (0, r̊(z)) is a multiple of Ψ̂_out,−1 …"

2.9 The cancellation discussion is in SZ Section 3.4.6, not 3.4.4.

## 3. Dictionary

| Theirs | Ours | Comment |
|---|---|---|
| s = −log(−u) | T = −log(u* − u) | same |
| k, k² | k, k² | same, no factor 2 |
| q_k = 1 − k², p_k = 1/q_k | q, 1 + κ with κ = k²/q | same |
| Laplace variable σ, fields e^{σs} | σ in kss.py | same |
| background r_k ~ e^{−s} | rate σ = −1 | relative rate ω = σ + 1 |
| bound (−u)^{α′q_k} on r_p | ω ≤ 1 − α′q_k < 0 | our mode has ω = 2k² + O(k⁴) > 0 |

3.1 **Factor 2: settled, no factor.** PROVED.
- SZ (2.1) prints Ric = 2∂φ∂φ. `PRIOR_WORK_2.md` 2.3 is wrong about SZ.
- Z (1.1) and (2.1) print Ric = ∂φ∂φ. This is a misprint. The reduced equations of Z, for example (2.6) with −2∂_uφ∂_vφ and the mass equations (2.10)–(2.11), belong to Ric = 2∂φ∂φ.
- Test on the cone v = 0. There F = r∂_rφ = −k, and SZ (2.9) gives μ = F²/(1+F²) = k²/(1+k²). This is our value. The range k² < 1/3 also agrees.

## 4. The wrong step

4.1 **Lemma 5.36 fails at σ = −1.** PROVED.
- The ingoing solution r_in behaves as (−z)^{e₁}(1, 1/k) with e₁ = −(σ+k²)/q_k. At σ = −1, e₁ = 1 exactly.
- So r_in = (−z)·(C² function) at σ = −1, with the C² property that the SZ proof itself states. It is C² at z = 0.
- The lemma requires α = 2 there. So C² regularity does not exclude r_in.
- The SZ proof argues only with the factor (−z)^{−σ/q_k}, which belongs to the other ingoing solution. The exclusion σ ≠ −q_k is not sufficient.

4.2 **(0, r̊) is not a multiple of Ψ_out,−1.** PROVED (algebra by hand and by sympy, `algebra.py`).
- Put σ = −1 in (5.44)–(5.45): a₁ = λ₀(k²a₀ + 2kA₀), A₁ = λ₀(A₀ + ka₀).
- Ψ_out,−1 has a₀ = 0 and A₀ = 1 − 1/q_k = −k²/q_k ≠ 0. So its first component has slope a₁ = −2k³λ₀/q_k ≠ 0.
- (0, r̊) has first component identically 0. Also A₁/A₀ = −λ₀ for (0, r̊), against +λ₀ for Ψ_out. So they are not proportional.
- (5.42) alone does not see this. At σ = −1 it reads 0·a₁ = 0, so a₁ is free there, and the freedom is exactly the addition of r_in. The holomorphic family that enters 𝒲 and Rouché's theorem fixes a₁ by (5.44).
- If one instead redefines Ψ_out,−1 as (0, r̊), the family is discontinuous at σ = −1 and Rouché's theorem does not apply to it.

4.3 This confirms THEOREM.md Section 7 and NOTES.md 5.2, which I read before I wrote this. The argument here uses only the printed SZ formulas.

4.4 **Direct computation of 𝒲(σ, −1).** NUMERICAL ONLY (`wronskian.py`). The script starts at −z = 10⁻⁹ with the SZ normalization and with (5.44)–(5.45), and integrates to the center. It does not use the cone series of kss.py, but it does use the matrix `linmat`.

| k² | 𝒲(−1, −1) | 𝒲(−q_k, −1) | zeros in the SZ box | zero σ* | (σ*+1)/k² | max of \|𝒲 − (1+σ/q_k)\| on the box boundary |
|---|---|---|---|---|---|---|
| 0.001 | −0.00199 | −0.00100 | 1 | −0.997999 | 2.001 | 0.34 k |
| 0.01 | −0.01954 | −0.00986 | 1 | −0.979810 | 2.019 | 0.98 k |
| 0.02 | −0.03817 | −0.01946 | 1 | −0.959281 | 2.036 | 1.27 k |
| 0.05 | −0.08851 | −0.04660 | 1 | −0.896270 | 2.075 | 1.60 k |

- Box: −1.1 ≤ Re σ ≤ −0.1, |Im σ| ≤ 1; argument principle with 240 points.
- The start points 10⁻⁹ and 10⁻⁷ give the same zero to 3·10⁻⁷ or better. The zero converges to the kss.py value as the end point approaches the center (difference 10⁻⁸ at k² = 0.01, distance 10⁻⁶). The table gives the zeros at distance 10⁻⁶ from the center. The log file also shows distances 10⁻³ to 10⁻⁵ for some k².
- On the boundary |𝒲 − (1+σ/q_k)| is smaller than |1+σ/q_k| (largest ratio 0.40). So the count of Lemma 5.35 holds at these k.
- At small k the data fit 𝒲 ≈ (1 + σ/q_k) − k². This is inside the O(k) error of (5.110). It moves the zero from −1 + k² to −1 + 2k². So (5.110) cannot locate the zero, and SZ do not claim that it does. They use (0, r̊) for this.
- At σ = −1, z = −0.1, k² = 0.01: Ψ_out/A₀ = (0.0276, 1.096), and the field-shift solution is (0, 0.9015).

4.5 The estimate for h_i in SZ (5.13) does not show the 1/r_k² factor at the center. A single outgoing solution has a logarithm there. The logarithm cancels in the determinant, and 𝒲(σ, z) has a finite limit at z = −1 (NUMERICAL ONLY). So this does not affect the verdict.

## 5. Is our mode in their class?

5.1 **Center.** The mode is analytic at z = −1, with r = Ψ = 0 there. This is the SZ Dirichlet condition. PROVED in THEOREM.md 2.6 (L1). I did not check that proof again.

5.2 **Past light cone.** The mode is a₀ + a₁(−z) + (−z)²·(analytic function of −z and (−z)^κ) in both r_p and Ψ_p. So r_p, Ψ_p ∈ 𝒞_N^α for every α < 2. PROVED in THEOREM.md L4 and REVIEW_K.md 4.7; I checked the row structure: at order (−z)¹ the forcing has no (−z)^κ term.

5.3 **The variable φ_p.** φ_p = (Ψ_p − φ̊ r_p)/r_k contains −a₀φ̊, with a₀ = r_p(z=0) ≠ 0. So φ_p⁰ is in the threshold class 𝒞_N^{p_k,δ} with c₀ = −a₀. This is allowed in SZ Theorem 3.1. In the Ψ form (Z Theorem 2.17) the mode itself is above the threshold.

5.4 **Localization.** The linear theorems use data on −1 ≤ z ≤ 0 only. No decay condition applies there. The exterior extension does not change the interior, because of the domain of dependence. PROVED.

5.5 **Gauge and change of k.** PROVED, except for one numerical input.
- On the cone v = 0 the background mass ratio is the constant k²/(1+k²). So its first-order perturbation is unchanged by u- and v-reparametrizations that keep v = 0.
- Linearize SZ (2.9) on v = 0 (`algebra.py`). For a solution e^{σs}: δμ = e^{(σ+1)s} · 2k(1+σ)(A₀ + ka₀)/((1+k²)(k²−σ)).
- This is 0 for pure gauge, for the scaling solution, and for the field-shift solution. It is not 0 for a mode with σ > −1 and A₀ + ka₀ ≠ 0.
- For our mode a₀/A₀ ≈ −2k, so A₀ + ka₀ ≈ (1 − 2k²)A₀ (NUMERICAL ONLY, SMALL_K.md Section 5). Section 6 confirms δμ ≠ 0 independently.
- A change of k gives δμ = 2kδk/(1+k²)², constant in s. A growing δμ is not a change of k.

5.6 SZ quotient out two solutions only: c∞(0, r_k) and c₀(r_k, Ψ_k). Both have σ = −1. Neither can absorb e^{σ*s} with σ* > −1. So the mode violates (3.2). PROVED, given that the mode exists.

## 6. Independent evolution test

6.1 `bondi.py` uses no mode ansatz and no code from kss.py. It uses another gauge: u is proper time at the center, and the area radius is transported along ingoing rays. It evolves the full equations dr/du = −ḡ/2, dh/du = (g−ḡ)(h−φ)/(2r). A complex step gives the exact linearization of the scheme.

6.2 Data: r is not perturbed on u = −1, and δh, with h = ∂(rφ)/∂r, is a smooth bump inside the cone. This is the setting of Z Theorem 3.1 with c₀ = 0. The observed quantity is δμ on the cone against S = −log r_cone. Bound (3.5) of Z requires decay.

6.3 Result, NUMERICAL ONLY (`bondi_conv.log`). δμ grows. The table gives the local growth rate for S → S+1, with bump (0.45, 0.08).

| k² | resolution (points per e-fold) | S = 7 | S = 8 | S = 9 | S = 10 | shooting rate σ*+1 |
|---|---|---|---|---|---|---|
| 0.02 | 400 | 0.0329 | 0.0329 | 0.0275 | 0.0098 | |
| 0.02 | 800 | 0.0342 | 0.0361 | 0.0361 | 0.0332 | |
| 0.02 | extrapolated | 0.0346 | 0.0372 | 0.0390 | 0.0410 | 0.0407 |
| 0.05 | 800 | 0.1003 | 0.1012 | 0.1011 | 0.0995 | |
| 0.05 | extrapolated | 0.1006 | 0.1019 | 0.1027 | 0.1035 | 0.1037 |
| 0.1 | 800 | 0.2096 | 0.2097 | 0.2095 | 0.2089 | |
| 0.1 | extrapolated | 0.2098 | 0.2100 | 0.2102 | 0.2103 | 0.2104 |

- The second bump (0.6, 0.06) gives 0.0395, 0.1029, 0.2101 at S = 10.
- The error is second order in the grid size (observed order 1.99) and grows with S. So the late rows need the extrapolated value. At k² = 0.02 the unextrapolated late values are not converged.
- The rate at S = 10 agrees with the shooting value to 3 percent, 1 percent, and 0.2 percent for the two bumps.
- An earlier version had an n-independent error at S > 7. The cause was a grid gap next to the cone ray. It is corrected; the background mass ratio now stays constant to 10⁻⁶ or better for n = 200.

6.4 Plain meaning: ordinary smooth data in the class of Z, with no special choice, start the growing mode.

## 7. Status

| Statement | Status |
|---|---|
| SZ Lemma 5.36 is false at σ = −1 | PROVED |
| (0, r̊) is not a multiple of Ψ_out,−1, so the proof of Proposition 5.38 fails | PROVED from the printed (5.44)–(5.45) |
| One zero in the SZ box, at −1 + 2k² + O(k⁴), k² = 0.001 to 0.05 | NUMERICAL ONLY here |
| Growing mode at k² = 1/10, 1/100, 1/1000, 1/10000 | computer-assisted proof in THEOREM.md 5; not rerun |
| Growing mode for all 0 < k² < 1/3 | hand proof in REVIEW_K.md; its Sections 4.2, 4.3, 4.6, and 4.7 still need a second full reading |
| Rate 2k² + O(k⁴) | NUMERICAL ONLY, plus the formal expansion in SMALL_K.md |
| Mode is in the class of SZ Theorem 3.1 and Z Theorem 2.17 | PROVED, using L1 and L4 of THEOREM.md |
| Mode is not gauge and not a change of k | PROVED, given A₀ + ka₀ ≠ 0 (numerical); THEOREM.md 6.6 has a separate proof |
| Linear growth in a second gauge with a second code | NUMERICAL ONLY |

## 8. Not checked

8.1 SZ Sections 4 and 5.2–5.6 and the nonlinear proof of Z were not checked line by line.
8.2 Z Theorem 3.1 is nonlinear. The linear mode contradicts it only if the solution map is differentiable at φ_k (assumption D, THEOREM.md 6.5). This is standard but not proved here.
8.3 The field-shift part e^{−s}(0, r̊) still appears in the solution. Because 𝒲(−1, −1) ≠ 0, it must come from the resolvent integrals near z = 0, where the exponent e₁ = 1 gives a factor 1/(1 − e₁). I did not derive this residue.
8.4 Constants uniform in k for k → 0 were not checked.
8.5 A corrected theorem (decay after the coefficient of the one growing mode is removed) is plausible. It is not proved.

## 9. How to rerun

`cd feedback/sz_conflict && .venv/bin/python algebra.py`; the same for `wronskian.py` (5 s), `bondi.py` (15 s), and `bondi_conv.py` (2 min, 8 processes).
