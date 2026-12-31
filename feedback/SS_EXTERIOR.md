# Smooth self-similar interiors have no naked exterior (2026-12-29)

Citation note (2026-12-29, from `papers/CHRISTODOULOU_1994.md`): item 1.1 (every self-similar exterior with 1/3 < K < 1 is trapped except one) is Christodoulou 1994, Theorem 3.1 and Proposition 3.2; K ≥ 1 is his Proposition 1.2; K = 1/3 in closed form is on his pp. 624–625. Not in that paper: non-smoothness of the exceptional exterior for K > 1/2, the derivative signs, the sign rule for n ≥ 1, and exteriors that are not self-similar. His Proposition 3.1 (monotonicity) can replace step 3.2.3. Later papers still need a search.

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, no second reader. Scripts and logs: `ss_exterior/`.
Labels: PROVED (complete argument here or in the named refereed file; exact algebra by script), PROVED UNDER ASSUMPTIONS, FORMAL, NUMERICAL ONLY, REFUTED.

## 1. Results

1.1 **Notation.** O is the singular point, C its past light cone, u < 0 before O. K = k², q = 1−K, κ = K/q, n = floor(κ), β = k/(1+k). Take k > 0 (k → −k, φ → −φ is a symmetry). z = similarity coordinate outside C (z = 0 on C, constant on self-similar curves), L = log z. r = area radius, r_C = its value on C at the same u, s = log(r/r_C), t = −log r_C.
 ρ = ∂_L log r, X = ∂_L φ, H = X/ρ, w = kH. H is the quantity θ of the earlier files. S₋ is the equilibrium ρ = X = 1/(2(1+k)), and S₊ is ρ = −X = 1/(2(1−k)). Both have μ = 1/2.

1.2 **Answer.** (T1) holds for every n. (T2) is refuted.

| no. | statement | label |
|---|---|---|
| 1.3 | For every 1/3 < K < 1, a self-similar exterior reaches a marginally trapped sphere at finite z, with r > 0 and r decreasing beyond it, except for one exterior, which tends to S₋. | PROVED (Section 2) |
| 1.4 | For every 1/3 < K < 1 the exceptional exterior is not smooth at C. Its θ is not C^{n+1}, and not C^{n,α} for α > κ−n. So **every smooth self-similar exterior is trapped.** | PROVED (Section 3) |
| 1.5 | Exterior data that are not self-similar: if θ on one outgoing cone is C^{j,α} up to C with j+α > κ (and j+α > 1), the exterior has trapped spheres in every neighborhood of O. | PROVED (Section 4), using standard local well-posedness |
| 1.6 | **(T1):** a smooth self-similar interior with k ≠ 0 has no smooth exterior in which O is naked. | PROVED (Section 5) |
| 1.7 | n = 0 to 14: position of the trapped sphere, r\*/r_C between 1.08 and 1.20 (6.1). | NUMERICAL ONLY; two settings agree |
| 1.8 | The smooth exterior is trapped with sign(X) = (−1)ⁿ at the trapped sphere. | PROVED for κ not an integer (3.5); seen in all 83 values computed |

1.9 The proof does not use the list of smooth interiors, the certified barrier, or the uniqueness of the smooth value in (n, n+1). It covers all n at once. So I did not make a certified computation or a separate large-n argument.

1.10 **Plain meaning.** A continuously self-similar collapse of this field that is smooth across the past cone always hides its singular point behind trapped spheres. A smooth naked singular point in this model must repeat in a different way (for example periodically, with a sign change) or not repeat.

## 2. Self-similar exteriors

2.1 **System.** (`algebra.py` checks every identity in Sections 2 and 3; all residuals are 0.)
 ρ′ = ρ − ρ² − 2kρX − X², X′ = X/q − kρ/q − 2ρX, ′ = d/dL.
 In (ρ, H): ρ′ = ρ(1 − ρ(1+2kH+H²)), H′ = (k/q)(kH−1) + ρH(H²+2kH−1).
- C is the origin. Orbits leave it with H → 1/k. A regular outgoing cone of O with r > 0 is (1/q, −k/q).
- ρ = 0 with X ≠ 0 is a marginally trapped sphere. There ρ′ = −X² < 0, so spheres with larger z are trapped.
- For 0 < K < 1 the equilibria are the origin, S₋, S₊, and (1/q, −k/q): at an equilibrium with ρ ≠ 0, (H²−1)(H+k) = 0.

2.2 **Uniqueness of the smooth exterior.** With w = kH, ρw_ρ(1−ρ(1+2w+w²/K)) = κ(w−1) + ρw(w²/K+2w−1). If κ is not an integer, the solutions with w → 1 are w = (analytic curve) + cρ^κ + higher terms, one per real c. ρ is an analytic function of z on the analytic curve. So exactly one self-similar exterior is C^{n+1}: c = 0. PROVED (standard node expansion). If κ is an integer, no smooth one exists (COUNTING.md 4.1.3).
- Uniqueness is only within self-similar exteriors. Smooth exteriors that are not self-similar exist in abundance; Section 4 treats them.

2.3 **Proof of 1.3.** Let K > 1/3 and ℓ = ρ(1+kH) − 1/2. This uses REVIEW_SMOOTH_CASE.md 8.2, which I checked again, and completes it with the trapping statement.
- 2.3.1 On ℓ = 0: ℓ′ = −(3K−1)(1+2(1−k)X)(1−2(1+k)X)/(4q). So ℓ′ < 0 there for abs(H) < 1, and ℓ′ > 0 for abs(H) > 1. On H = 1: H′ = k(2ρ − 1/(1+k)). On H = −1: H′ = k(2ρ − 1/(1−k)).
- 2.3.2 Four regions with ρ > 0: I = {H > 1, ℓ < 0}, II = {H > 1, ℓ > 0}, III = {abs(H) < 1, ℓ < 0}, IV = {H < −1, ρ < 1/(2(1−k))}. The orbit starts in I. From I it can go only to II or III, or reach ρ = 0 directly (then H → +∞). II is forward invariant. From III it can go only to IV. IV is forward invariant, because there H²+2kH+1 > 2−2k. The regular outgoing cone is in none of them.
- 2.3.3 An orbit that stays in ρ > 0 is bounded: ρ ≤ 1/q, and for large abs(X), ρ′ ≤ −(1−k)X²/2 while X changes by a bounded factor per unit of L. So a large abs(X) forces ρ = 0 at once.
- 2.3.4 None of the regions has an equilibrium in its interior. By Poincaré–Bendixson and the index theorem, an orbit that stays in one of them tends to an equilibrium on the boundary. The origin is a source. So the limit is S₋ or S₊.
- 2.3.5 Stable directions. The linear part at S₋ has trace k/q and determinant −1/q. Its stable eigenvalue λ is in (−1, 0). The stable branch with H > 1 has ρ < 1/(2(1+k)) and ℓ < 0. The branch with H < 1 has ℓ > 0. At S₊ the trace is −k/q, the determinant is −1/q, and the stable eigenvalue satisfies λ < −1/k exactly for K > 1/3. The branch with H > −1 has ℓ > 0. The branch with H < −1 has ρ > 1/(2(1−k)).
- 2.3.6 So II, III, and IV contain no orbit that tends to S₋ or S₊. Region I contains at most one, the stable branch of S₋ with H > 1. Every other orbit from C reaches ρ = 0 at finite L. r is positive there, because log r = ∫ρdL is finite. X ≠ 0 there, because the origin is an equilibrium. ∎
- 2.3.7 By-product: the exceptional orbit has H > 1 for all z > 0.

## 3. The exceptional exterior is not smooth

3.1 **A system with positive coefficients.** On an exterior orbit use the variable z, scaled freely, and P = exp(2∫ρdL) (that is, (r/r_C)² at fixed u) with P(0) = 1. Define
 B = P_z = 2ρP/z, D = B(H−1), C = βB + zB_z.
(From here to 3.5, C is this function, and the cone is called z = 0.) Then exactly
 (3.1) zB_z = C − βB, zD_z = κD − C,
 (3.2) **−C_z = (1/P)[ kBC + kCD + (1+k)(1+κ)BD + ((β+1)/2 + κ)D² ].**
All coefficients in (3.2) are positive. (The B² term cancels exactly for β = k/(1+k).)

3.2 **Lemma.** Let 1/3 < K < 1. On the exceptional orbit, (−1)^i times the i-th z-derivative of each of B, C, D, 1/P is positive for all z > 0 and all i ≥ 0. PROVED:
- 3.2.1 *Behavior at the ends.* At z = ∞ the orbit tends to a saddle point, P grows as z^{1/(1+k)}, and B = O(z^{−β}). All derivatives (z∂_z)^i of C and D are O(z^{−β}). At z = 0 the functions have expansions in z and z^κ (with logarithms if κ is an integer), and z^i∂^iC is bounded.
- 3.2.2 *Integral forms.* (3.1) gives
 B(z) = ∫₀¹ σ^{β−1}C(σz)dσ, D(z) = ∫₁^∞ τ^{−κ−1}C(τz)dτ.
 The second one holds because D is bounded at ∞. This is the only place where the exceptional orbit is used. Differentiation under the integral is allowed by 3.2.1.
- 3.2.3 *Order 0.* B > 0 because ρ > 0. D > 0 by 2.3.7. If C(z₁) ≤ 0, then (3.2) makes C·exp∫(k(B+D)/P) strictly decreasing, so C < 0 for all z > z₁. Then the integral form gives D(z₁) < 0. Contradiction. So C > 0.
- 3.2.4 *Induction.* Assume the signs up to order i. Differentiate (3.2) i times. By the product rule, (−1)^{i+1}∂^{i+1}C is a sum of positive terms of order ≤ i. So C has the correct strict sign at order i+1. The integral forms give B and D at order i+1. (1/P)_z = −B/P² gives 1/P at order i+1. ∎

3.3 **Proof of 1.4.** n+1 > κ. Differentiate the formula for D:
 (3.3) ∂^{n+1}D(z) = z^{κ−n−1} ∫_z^∞ σ^{n−κ} ∂^{n+1}C(σ)dσ.
By 3.2 the integrand has one strict sign. As z → 0 the integral does not tend to 0, and z^{κ−n−1} → ∞. So ∂^{n+1}D is unbounded, with rate at least z^{κ−n−1}. Then D is not C^{n+1}, and not C^{n,α} with α > κ−n. The same holds for θ = H = 1 + D/B: if H had this regularity, the equation for ρ would give it to ρ/z, B, and D. By 1.3 every other exterior is trapped. ∎

3.4 The proof includes integer κ. It also shows why a barrier argument at a single K is not needed.

3.5 **Sign.** Let κ be non-integer. By (3.3), the coefficient c in D = (analytic) + cz^κ satisfies cκ(κ−1)…(κ−n) = ∫₀^∞σ^{n−κ}∂^{n+1}C dσ. So sign(c) = (−1)^{n+1} for the exceptional orbit. The smooth orbit has c = 0. Orbits from the cone are ordered by c, and on the side of larger H they stay in H > 1, on the other side they enter III and then IV. So the smooth orbit reaches ρ = 0 with X > 0 for even n and with X < 0 for odd n. ∎

3.6 **Failure at K < 1/3.** There 2.3.1 changes sign, a window of c with a regular outgoing cone exists, and this section makes no statement. REVIEW_SMOOTH_NAKED.md 2 covers the smooth exterior there (its hypothesis (H) holds for constant data with K < 1/2).

## 4. Smooth exteriors that are not self-similar

4.1 **What is determined by the interior.** Take one outgoing cone u = u₀ and exterior data θ(s) on it.
- The data for s > 0 are free. So the exterior is **not** determined by the interior.
- If θ is C^{j,α} up to C, its first j derivatives at s = 0 are those of the interior. The interior curve is analytic there, and its continuation is the smooth self-similar exterior θ_ss. So abs(θ − θ_ss) ≤ Ms^m with m = j+α.
- The solution at a point with s ≤ s₁ and time t depends on the data only for s ≤ s₀(t), where s₀(t) → 0 as t → ∞, because rays leave C. So near O only the data at s → 0 matter, and there the two solutions differ by O(s^m).

4.2 **Theorem.** Let K ≥ 1/3, let the interior be self-similar and smooth, and let m > max(κ, 1). Then every exterior with data as in 4.1 tends to the smooth self-similar exterior on each set 0 ≤ s ≤ s₁ < s\*, where s\* is its trapped sphere. Trapped spheres exist in every neighborhood of O.
Proof. System (SMOOTH_NAKED.md 2.0): on rays ds/dt = 1−W, dθ/dt = W(aθ+ζ); on cones (log(1+a))_s = θ²−a, ζ_s = −aζ−θ, (log W)_s = a−1. On C, a = K, ζ = −k, θ = 1/k, W = 1 for both solutions.
- 4.2.1 Put δ = θ − θ_ss(s). Along a ray of the perturbed solution,
 dδ/dt = W(aθ+ζ) − W_ss(a_ssθ_ss+ζ_ss) − θ_ss′(W_ss − W).
 The coefficient of δ is W_ssa_ss ≤ K + C₁s. The other terms are bounded by C₁(abs(δa)+abs(δζ)+abs(δW)), and these are at most C₁∫₀^s abs(δ), while δ is bounded.
- 4.2.2 1−W_ss = qρ, with ρ = s + O(s²) and ρ ≥ c₀s on [0, s₁].
- 4.2.3 Choose m′ with max(κ,1) ≤ m′ < m, m′ > κ, and the weight ω = s^{m′}e^{Λs}. Then d(log ω)/dt = (1−W)(m′/s+Λ) ≥ qm′ − C₂s + qc₀Λs, up to a term with δW. Put 2ν = qm′ − K. It is positive exactly because m′ > κ.
- 4.2.4 E(t) = sup abs(δ)/ω over the controlled region. ∫₀^sω ≤ ω/Λ. So for Λ large the nonlocal terms are at most νE/2, and the sum of the terms linear in s is ≤ 0. The δW term gives C_ΛE², because ω/s is bounded for m′ ≥ 1. Result: E(t) ≤ E(t₀)e^{−ν(t−t₀)} if E(t₀) is small.
- 4.2.5 E(t₀) is small when the region is restricted at t₀ to s ≤ ε: E(t₀) ≤ Mε^{m−m′}. The region is bounded by the ray that starts at ε. This ray reaches s₁ in finite time, because ds/dt ≥ cs. After that time the region is all of [0, s₁]. A continuation argument closes the estimate.
- 4.2.6 Trapped sphere. Fix s₁ < s\*. The solution rescaled to u = −1 converges on 0 ≤ s ≤ s₁, with θ, a, ζ uniformly. The self-similar solution from these data is regular in double-null coordinates up to and slightly beyond a sphere with ∂_v r < 0: along v = const, z increases as u → 0 and passes z\*. Continuous dependence for the characteristic problem in a region with r > 0 gives a sphere with ∂_v r < 0 in the perturbed solution, for all large t. In scale it is at size e^{−t}. ∎
- 4.2.7 After a trapped sphere at each scale, every ray v = const > 0 close to C enters the trapped region before u = 0. So O has no future light cone with r > 0 next to C.

4.3 **So the conclusion depends only on the interior and on the regularity at C above the order κ.** For n ≥ 1 the smooth interiors need θ in C^{n,α} with α > κ−n. "C¹" is not enough.

4.4 **Sharpness.** The exceptional exterior has regularity exactly C^{n,κ−n} and no trapped sphere. So the threshold κ in 4.2 cannot be lowered for the statement "trapped". This exterior is not naked either: r → 0 along the outgoing cone of O. By REVIEW_SMOOTH_CASE.md 8.2, no self-similar exterior of any regularity is naked for K ≥ 1/3. Whether a rough exterior (below order κ) that is not self-similar can be naked for K ≥ 1/3 is OPEN.

## 5. Final theorem

5.1 **Theorem (T1).** Let the interior of C be self-similar with field shift k ≠ 0, with a regular center, a past cone C with r > 0, and smooth across C. Then K = 1/3 or K > 1/3 with κ not an integer. Let (𝓜, g, φ) be any extension to a neighborhood of one point of C, outside C, that is C^∞ across C. (It is sufficient that θ is C^{j,α} with j+α > max(κ, 1).) Then the maximal development has trapped spheres in every neighborhood of O, and O is not naked.
- 5.1.1 K ≥ 1 does not occur. For K > 1: just inside C, rays move away from C, so W > 1 there; but W = 1 and W_s = K−1 > 0 on C, a contradiction. For K = 1, in COUNTING.md 2.6 variables with w → 1, P_ξ = −P²(1+2w+w²) gives P ~ 1/(4ξ), so r/abs(u) → ∞ and there is no cone C with finite r. Brady's analysis (Class I) agrees [read].
- 5.1.2 K < 1/3: the interior is not smooth (SMOOTH_CASE.md 1.7, refereed).
- 5.1.3 K = 1/3: the smooth exterior is homogeneous collapse, with a trapped sphere at r\*/r_C = 1.088662. Use 4.2.
- 5.1.4 K > 1/3: 1.4 and 4.2. For integer κ no smooth interior exists. ∎

5.2 **Labels.**

| part | label |
|---|---|
| Self-similar exterior, n = 0 (K = 1/3) | PROVED, closed form |
| Self-similar smooth exterior, every n ≥ 1 | PROVED (Sections 2, 3) |
| All smooth exteriors, every n | PROVED, using standard local well-posedness in 4.2.6 |
| (T2) | REFUTED |
| Position of the trapped sphere | NUMERICAL ONLY |

5.3 **Consequence, exact wording.** A smooth naked singular point in this model is not exactly continuously self-similar inside its past cone. This says nothing about interiors that are only asymptotic to a self-similar one: cone data are then not constant, and 4.2 was not proved for them.

5.4 **Weakest steps.** First 4.2.4 to 4.2.6 (weighted estimate and the last step to the trapped sphere, written briefly). Second 3.2.1 (expansions at both ends, used for differentiation under the integral). Third 5.1.1.

## 6. Numerical checks

6.1 `table.py`: two settings (40 digits and 60 digits, with different start and step). For n = 0 the exact value is s\* = 0.0849495184. For n = 1 the published value is r\*/r_C ≃ 1.2 (gr-qc/0207096).

| n | κ | s\* | r\*/r_C | X at the trapped sphere |
|---|---|---|---|---|
| 0 | 0.5000 | 0.0849495184 | 1.088662 | +0.433013 |
| 1 | 1.3592 | 0.1780304767 | 1.194862 | -1.034398 |
| 2 | 2.2990 | 0.0936827844 | 1.098211 | +0.645358 |
| 3 | 3.2660 | 0.1349487506 | 1.144478 | -1.180612 |
| 4 | 4.2452 | 0.1060909682 | 1.111923 | +0.854703 |
| 5 | 5.2310 | 0.1318878305 | 1.140980 | -1.372885 |
| 6 | 6.2205 | 0.1153385018 | 1.122253 | +1.040132 |
| 7 | 7.2126 | 0.1335865088 | 1.142920 | -1.552216 |
| 8 | 8.2063 | 0.1222543599 | 1.130042 | +1.206493 |
| 9 | 9.2013 | 0.1360777395 | 1.145771 | -1.716050 |
| 10 | 10.1971 | 0.1275933036 | 1.136091 | +1.358167 |
| 11 | 11.1937 | 0.1385439754 | 1.148600 | -1.866618 |
| 12 | 12.1907 | 0.1318390840 | 1.140925 | +1.498257 |
| 13 | 13.1881 | 0.1407949660 | 1.151189 | -2.006241 |
| 14 | 14.1859 | 0.1353001277 | 1.144880 | +1.628968 |

The two settings differ by at most 2e−16 in s\*. K is taken from `counting/smooth_zeros.json`.

6.2 `smooth_ext.py`: 15 smooth values and 68 more values of κ from 0.31 to 8.69 (two of them have K < 1/3). All are trapped, with sign(X) = (−1)ⁿ. This was seen before the proof and led to it.

6.3 `sep_signs.py`: on the exceptional orbit, all signs of 3.2 hold, at every sampled z and to order n+3. The coefficient c, found separately by comparison with the analytic curve, has the sign of 3.5.

Values κ = 0.7, 1.359, 1.8, 2.299, 3.266, 5.231, 7.213, 14.186. For κ = 14.186 the first run (45 digits) gave one wrong sign, of scaled size 4e−43. The run with 90 digits (`sep_signs_hi.py`) gives all signs correct, with smallest scaled value 1.5e−70. So the first result was rounding.

6.4 `perturb_ext.py`: exteriors that are not self-similar, for n = 1, 2, 3, with θ − θ_ss = As^m cos 3s at the start. For m > κ the difference at 0.5 s\* decays. For m < κ it grows. The trapped sphere of the perturbed solution (a > 150 inside the grid) was seen in the three n = 1 runs with A < 0 only, at s = 0.1777, and s\* = 0.1780. The other runs lose the outer rays at the grid edge first. Example n = 1 (κ = 1.359): with m = 2 it falls from 5.9e−3 to 1.2e−4. The last rate is −0.27 per unit t, and the predicted rate K − qm is −0.27. With m = 0.96 it grows from 1.0e−4 to 2.2e−3. The code stops at a = 150, before the trapped sphere.

6.5 k² = 0.576. The statement "not naked in the scalar model" in FLUID.md comes from gr-qc/0207096, Section II C [read]: numerical integration to an apparent horizon at x₂ ≃ 1.2. My value is 1.194862. The argument there is numerical. Sections 2 to 4 now prove it.

6.6 Large n [FORMAL]. For κ → ∞ the smooth orbit follows w ≈ 1, where ρ = y/(1+4y), y ∝ z. The deviation is of size (4y)^κ/abs(sin πκ), up to powers of κ. It becomes large at y ≈ 1/4, that is at ρ ≈ 1/8. This gives s\* → (log 2)/4 = 0.173 as a guess. The proof does not use it.

## 7. Literature

| source | access | content |
|---|---|---|
| Brady, gr-qc/9409035 | [read: Sections II, III, Appendix C] | One-parameter family of self-similar continuations across C for 4πκ² < 1 (his 4πκ² is K). At K = 0.49 all continuations except one reach an apparent horizon; the exception tends to a stationary point. "While I have no analytic proof that all of these solutions contain black holes, the numerical results … suggest this is true." Smooth continuations are not singled out. K ≥ 1: no singular null cone in the past. |
| Brady–Choptuik–Gundlach–Neilsen, gr-qc/0207096 | [read: Sections II B, II C] | Analytic at C only for "isolated values"; K = 1/3 and 0.577 found. Apparent horizon for 0.577, numerically. |
| Bedjaoui–LeFloch–Martín-García–Novak, 1008.4238 | [read: introduction] | Report of Christodoulou 1994: naked for 0 < K < 1/3 and a range of the second parameter; for 1/3 ≤ K < 1 "the future light-cone of O collapses to a line". |
| Zhang–An, 1509.07954 | [read: Section IV B] | "Christodoulou's rigorous argument that … naked singularities only exist when κ² < 1/3." |
| Cicortas–Kehle, 2412.09540 | [read: Section 1.4] | For the self-similar naked examples the exterior construction restricts the regularity at C to C^{1,γ}. No theorem that excludes smooth ones. |
| Christodoulou 1994 | not accessible | Known only through the sources above. |
| An–Wu 2607.07134, Zheng 2605.16235, Li 2508.07655 | [abstract, through search results] | Stability, instability, and C^{1,κ/(1−κ)+} inextendibility for the naked range K < 1/3. Not opened. |

7.1 **Already known.** Self-similar exteriors with K ≥ 1/3 are not naked: Christodoulou 1994, as quoted. So (T1) for exactly self-similar exteriors follows quickly from that and from K ≥ 1/3 for smooth interiors. The cases n = 0 (closed form) and n = 1 (numerical) are published.
7.2 **Not found in this short search.** The proof that the smooth exterior is never the exceptional one, for all K in (1/3, 1); the positive system (3.2); the sign rule 3.5; the extension to smooth exteriors that are not self-similar; and (T1) as a stated theorem. Read Christodoulou 1994 before any claim of novelty.

## 8. Not checked

- 8.1 No second reader. Read 5.4 first.
- 8.2 Christodoulou 1994 was not read.
- 8.3 No interval arithmetic. The proof does not need it; the positions in 6.1 are not certified.
- 8.4 Interiors that only tend to a self-similar one, and cone data that are not constant. The 686 numerically naked cases with ⟨a⟩ ≥ 1/2 have nonconstant data and are not affected.
- 8.5 Rough exteriors below order κ that are not self-similar, for K ≥ 1/3.
- 8.6 Nonspherical extensions.

## 9. Files (`ss_exterior/`, run with `../.venv/bin/python`)

algebra.py (identities), smooth_ext.py (6.2), table.py (6.1), sep_signs.py and sep_signs_hi.py (6.3), perturb_ext.py (6.4). Logs have the same names.
