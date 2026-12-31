# Compact limit sets, growth, and genericity for smooth naked data (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, smooth data, regular center. One author, one session, no second reader. Script and log: `growth_b/checks.py`, `checks.log`. GROWTH_A.md was not read.
Labels: PROVED (argument here, from the named inputs), PROOF OUTLINED, CONDITIONAL (statement named), REFUTED, NUMERICAL, CITED, OPEN. PROVED does not mean refereed.
Notation of EXIT_ECHO.md ("EE"): u = proper time at the center, h = ∂_r(rφ), T = −log(u_*−u), x = r/(u_*−u), H(T,x) = h, flow (2.2) of EE. C = past cone of the first singular point O, t = −log r_C, a = μ/(1−μ), b(t) = t−∫a_C, D_c = lag function of DRIFT.md 3.1. (H3): D_c is bounded for some c > 0. X^j = C^j([0,X])/constants. Φ_T = flow. h_top = topological entropy per unit T. A set is meager if it is a countable union of nowhere dense sets.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **Smooth generic weak censorship is not closed.** | – |
| 1.2 | **Theorem 1.** Smooth data are meager if (i) their limit set is compact in the smooth topology with a uniform blueshift gap, (ii) the linearized flow over it has a dominated growing direction with rate λ that is not only the choice of u_*, and (iii) h_top of the limit set is less than λ. Cycles, connecting orbits, and quasi-periodic limits have h_top = 0, so (iii) holds for them. | PROVED (Section 3) |
| 1.3 | **Converse picture.** If such data are not meager, the limit set contains a connected set of more than one point whose points have the same past and separate at rate λ. For the abstract theorem the condition h_top < λ is sharp. | PROVED (3.6, 3.8) |
| 1.4 | "Every compact invariant set has an unstable direction because the blueshift is positive, or because of scaling": **REFUTED.** The collapsing homogeneous state k² = 1/3 is smooth, has κ = 1/3 > 0, and its exact list of exponents is 1 (choice of u_*), then −4n/3, n ≥ 1, each double. An open set of smooth data converges to it. | PROVED (Section 4). Its exterior is trapped, so it is not naked |
| 1.5 | Smooth changes of the data strictly outside C have growth exponent **−∞** near C, not a positive one. This holds without (H3). So they remove the topology mismatch, and they also remove all growth. | PROVED (Section 5) |
| 1.6 | The limit set is compact in the smooth topology if (H3) holds, limits have regular centers, and interior rays of limits come from C. Without these conditions compactness is not available. | PROVED (Section 2) |
| 1.7 | **The third open case is a part of the second.** If (H3) fails for a generic smooth naked datum, its limit set carries two different invariant measures: one with mean a_C ≥ 1 and one with mean a_C ≤ k/(k+1). So limit sets with a single invariant measure (one echoing solution, quasi-periodic) always have (H3). | PROVED (2.4) |
| 1.8 | Echoing limits that are not C^∞ at C, such as the C^5 examples of RISING.md, are nowhere dense or meager in every C^j, W^{1,q}, and little Hölder class, **without any growing mode**. | PROVED (Section 6) |
| 1.9 | "A C^∞ naked echoing solution must have a growing mode" is still OPEN. It is the first failing line. | Section 7 |

1.10 **Plain meaning.** A naked singularity with a growing disturbance is exceptional, also if it never settles to one repeating pattern, unless its history is very random. But nothing in the light-cone geometry forces a growing disturbance. A smooth, collapsing, stable example shows this. The difference between that example and a naked singularity is only outside the cone, and smooth outside changes do not grow. So the missing fact must join the inside to the outside.

1.11 **Prior work.** PRIOR_WORK_4.md (D.3) and PRIOR_WORK_5.md contain no statement like 1.2 or 1.7. Two web searches today found none. That is a weak search. The abstract content of Theorem 1 is close to standard hyperbolic dynamics ("the basin of a hyperbolic set has interior only if the set is an attractor") [memory]. I claim no novelty.

## 2. Question 1: compactness of the limit set

2.1 **What is always true [CITED, project].** On r > 0 the rescaled interiors are precompact, with strong L² convergence of the first derivatives, and a_C(t_n+·) converges locally uniformly (NOLIMIT.md 3.4, NODUST.md). Let Ω be the set of all limits in this weak sense. It is compact, metrizable, and invariant, and time translation is continuous on it.
- This topology is too weak for the linearized theory. The bound of Lemma 2.1 in EE needs C^j at C with j > κ/(1−κ).

2.2 **Proposition 1 [PROVED; inputs: EE Theorem 1, DRIFT.md Theorems 1, 2].** *Assume*
- (K1) (H3) holds with some c;
- (K2) every element of Ω extends smoothly to r = 0, at every time;
- (K3) on every element of Ω, every ray with r > 0 inside C enters each collar of C, to the past.

*Then the orbit is precompact in C^m([0,X]) for every m, center included, where [0,X] is slightly larger than the past cone.*

*Proof.*
1. *Collar.* D_c is bounded. DRIFT.md Theorems 1 and 2 bound all derivatives on a collar of fixed width on both sides of C.
2. *η r_C ≤ r.* The set [−L,0]×Ω is compact and entering a collar is an open condition. So by (K3) all these rays were in the collar a uniformly bounded time earlier. The derivatives solve linear equations along rays with bounded coefficients.
3. *Center.* Let q be the quantity of EE 3.2. By (K2) each z in Ω has δ(z) > 0 with q < ε/2 for r ≤ δ(z)r_C on a unit time window. Suppose that cores ρ_*(T_n) > 0 exist at radii below every fixed δr_C, T_n → ∞. Pass to a limit z. For each η, q < ε on η ≤ r/r_C ≤ δ(z) on [T_n−1,T_n], n large. The selection step in EE Theorem 1 moves the time by o(1) in this unit. So its proof applies and gives a contradiction. So there is a uniform δ with q < ε on r ≤ δr_C at late times. EE 5.2 step 4 then bounds all derivatives. ∎

2.3 **What can fail.**
- (K2): a limit can be singular at the center earlier than O in its own time. This happens if the orbit passes arbitrarily close to data with an earlier singular point. It can also have a singular center for all times (2.5).
- (K3): two different cones of a limit can end at the same point. I have no proof that this is impossible.
- *The lower bound of the mass ratio does not help here.* It gives a nonflat limit, but no upper bound of derivatives.

2.4 **Proposition 2 (failure of the gap) [PROVED; inputs NOLIMIT.md 3.1, 3.4; SYNTHESIS.md Theorem C for the second measure].**
- *(i) If (H3) fails for every c > 0, then Ω carries an ergodic invariant measure with ∫a_C ≥ 1.*
- *(ii) If the datum is smooth and interior to P_R in C^k, Ω also carries an invariant measure with ∫a_C ≤ k/(k+1).*
- *(iii) So if Ω has exactly one invariant probability measure, a generic smooth datum in P has (H3).*

*Proof.* (i) Fix c. D_c is unbounded, so there are t′_n < t_n with ∫_{t′_n}^{t_n}(1−a_C) ≤ c(t_n−t′_n) − n. Since a_C ≤ A, the length tends to infinity. Let m_c be a weak limit of the empirical measures of the translated orbit on these windows. It is an invariant measure on Ω, also if t′_n stays bounded, because each fixed initial part has weight tending to 0. a_C is a continuous function on Ω. So ∫(1−a_C)dm_c ≤ c. Let c → 0, and use compactness and the ergodic decomposition. (ii) By Theorem C there are s_n → ∞ with b(s_n) ≥ s_n/(k+1) − C log s_n. Use the windows [0,s_n]. (iii) One measure cannot satisfy both. So (H3) holds for some c. ∎

2.5 **The measure with mean 1 exists as an exact solution.** The static scale-invariant (Wyman) state a = 1, θ = 1, ζ = −1, W = 1 solves LIMITS.md (2.1) to (2.3) (checked). It has μ = 1/2, no regular center, and mean exactly 1. It satisfies all bounds that define Ω. LADDER.md finds it as the plateau of the echoing solutions of high number, numerically. **So compactness alone cannot exclude the failure of (H3).** An orbit that visits echoing solutions of higher and higher number would be of this type. OPEN.

## 3. Questions 2 and 3: the genericity theorem

### 3.1 Setting
Let 𝓚 be a compact invariant set of (2.2) of EE, compact in X^{k+1}, with full orbits, regular centers, no flat element, (K3), and a uniform gap c with (k−1)c > 1. So the essential growth rate in X^{k−2} and X^{k−1} is negative, uniformly on 𝓚 (3.3 (b)). All states are smooth on x ≤ X, X > x_C.
- *End of the interval.* On orbits that stay near 𝓚 for all later times, x_C is continuous by compactness. Put B(τ) = ∫₀^τ(1−a_C−c/2) along the orbit and w = δ∫₀^∞e^{−B}dτ. Then w′ = (1−a_C−c/2)w − δ < (1−a_C)w. So for small δ rays leave [0,x_C+w]. This inequality is strict, so the interval of a reference orbit is an outflow interval for all states near it.

E_tr(z) = ∂_Tz + x∂_xz is the derivative with respect to u_*. It satisfies S_T E_tr(z) = e^T E_tr(Φ_Tz), and it does not vanish, because a static state with a regular center is flat.

**Hypothesis (D).** There are a splitting X^{k−2} = E^u(z) ⊕ E^{cs}(z) over 𝓚, invariant under the linearized flow S, norm-continuous in z, dim E^u = d finite, and rates μ < λ, λ > 0, with
 (3.1) ‖S_Tv‖ ≥ c₀e^{λT}‖v‖ on E^u, ‖S_Tw‖ ≤ C₀e^{μT}‖w‖ on E^{cs},
and E^u is not the line of E_tr.
- E^{cs} can contain growing and neutral directions, and directions tangent to 𝓚. So (D) is weaker than hypothesis (NH) in EE 8.1: no manifold, no normal hyperbolicity.

### 3.2 Lemma 3 [PROVED]
*Either λ ≤ 1, d ≥ 2, and one may use E_tr ∈ E^u; or μ ≥ 1; or λ > 1 and E_tr ∈ E^{cs}.* More exactly: μ < 1 implies E_tr ∈ E^u. λ > 1 implies E_tr ∈ E^{cs}.
*Proof.* E_tr(z) = e^{−T}S_TE_tr(Φ_{−T}z). Its cs-part is at most Ce^{(μ−1)T} → 0 if μ < 1. The u-part of S_TE_tr(z) = e^TE_tr(Φ_Tz) is at least c₀e^{λT}‖P^uE_tr(z)‖ and at most Ce^T. So it is 0 if λ > 1. ∎
- Both cannot hold. So **(D) is used in one of two cases:** (A) μ < 1, E_tr ∈ E^u, d ≥ 2; (B) λ > 1, E_tr ∈ E^{cs}. The remaining case μ ≥ 1 ≥ λ is impossible since μ < λ.

### 3.3 Lemma 4 (cones) [PROVED]
Let H, H′ be bounded in X^k, H within ε of z ∈ 𝓚 in X^k, D = H−H′, ‖D‖_{k−1} ≤ δ₀. For fixed τ₀:
- (a) ‖D(τ₀) − S_{τ₀}D(0)‖_{k−2} ≤ C(τ₀)(ε+δ₀)‖D(0)‖_{k−1}, S along the orbit of z;
- (b) ‖D(τ₀)‖_{k−1} ≤ C₁e^{−ντ₀}‖D(0)‖_{k−1} + C(τ₀)‖D(0)‖_{k−2}, ν > 0.

These are (a), (b) of EE 2.4. The factor in (b) is exp∫(1−(j+1)(1−a)) along backward rays, up to constants. All rays tend to C uniformly by (K3), and the gap gives the rate 1−kc < 0 for j = k−1.
Put 𝒞 = {D : ‖P^{cs}D‖_{k−2} + η‖D‖_{k−1} ≤ ‖P^uD‖}.
*For each λ′ < λ there are τ₀, then η, then ε₀, δ₀, such that D(0) ∈ 𝒞 gives D(τ₀) ∈ 𝒞 and ‖P^uD(τ₀)‖ ≥ e^{λ′τ₀}‖P^uD(0)‖, while ‖D‖_{k−1} ≤ δ₀.*
*Proof.* Let α = ‖P^uD(0)‖. Then ‖D(0)‖_{k−1} ≤ α/η and ‖D(0)‖_{k−2} ≤ Cα. By (a), α′ ≥ c₀e^{λτ₀}α − C(τ₀)(ε+δ₀)α/η. The other side is at most [C₀e^{μτ₀} + C₁e^{−ντ₀} + ηC(τ₀) + C(τ₀)(ε+δ₀)/η]α. Choose τ₀ large (μ < λ, −ν < 0 < λ), then η with ηC(τ₀) ≤ 1, then ε+δ₀ much smaller than η. The change of the base point costs ω(ε), because P^u is uniformly continuous. ∎

### 3.4 Lemma 5 (u_* is continuous) [PROVED]
Let 𝒯 be the closed ε-tube of 𝓚 in X^k, for orbits that stay in it for all later times. If F_n is such a state rescaled to remaining lifetime 1+s_n, and F_n → F in X^{k−1}, F in 𝒯 with lifetime 1, then s_n → 0.
*Proof.* Lifetimes are lower semicontinuous, so liminf s_n ≥ 0. If s_n → s < ∞, the states with lifetime 1 are precompact in X^{k−1}, and a limit stays in the tube, so F has lifetime 1+s. So s = 0. If s_n → ∞, F is constant, so 𝒯 comes near a flat state. Excluded for small ε. ∎

### 3.5 Theorem 1 [PROVED; inputs: EE Lemma 6.1, continuous dependence on regular triangles]
Let 𝓝(𝓚) be the smooth data whose orbit, for some u_*, is precompact in X^{k+1} with limit set in 𝓚.

**Theorem 1.** *Assume (D). (i) If 𝓝(𝓚) is not meager in the smooth data, then 𝓚 contains a compact connected set Γ with more than one point such that all pairs in Γ satisfy ‖Φ_{−T}z − Φ_{−T}z′‖ ≤ Ce^{−λ″T}, T ≥ 0, with λ″ = min(λ′,1) in case (B) and λ′ in case (A). In case (B) Γ is not contained in one orbit. (ii) Then h_top(Φ|𝓚) ≥ λ. (iii) So if h_top(Φ|𝓚) < λ, 𝓝(𝓚) is meager.*

*Proof.*
1. *Pieces.* For rational q and integer j let A = A_{q,j,ε} be the data, regular up to central time q, for which a u_* in [q+1/j, j] exists such that the state is within ε of 𝓚 in X^k for all u in [q,u_*). 𝓝(𝓚) is in the union over q, j, for each ε. A is relatively closed in an open set (EE 6.2 step 2). If every A_{q,j,ε} has empty interior for one ε, then 𝓝(𝓚) is meager. So suppose that for each ε some A has an interior point h₀.
2. *A segment in the cone.* Let z ∈ 𝓚 be near the state of h₀ at time q. In case (A) choose a unit Y ∈ E^u(z) at a fixed angle from E_tr(z). In case (B) choose any unit Y ∈ E^u(z). By EE Lemma 6.1 there is a smooth change W of the data with normalized linear state V̂ at time q, ‖V̂−Y‖_{k−1} ≤ ε. Put h_p = h₀+pW, p in a small interval J. All h_p are in A. u_*(p) is continuous by Lemma 5.
 - *Case (A).* Let G_p(T) be the state of h_p rescaled about its own u_*(p). For p, p′ in J, at the start, G_p−G_{p′} = (p−p′)V̂ + sE_tr + O(ε)(abs(p−p′)+abs(s)) + o(abs(p−p′)+abs(s)), s proportional to u_*(p)−u_*(p′). E_tr and Y are in E^u at a fixed angle. So all differences are in 𝒞.
 - *Case (B).* Let F_p(T) be the state of h_p rescaled about the **one** time u_*(0). Then F_p−F_{p′} = (p−p′)(V̂+o(1)) is in 𝒞. As long as ‖F_p−G₀‖ ≤ δ₀, F_p is G_p rescaled by 1+s_p, and s_p is small by Lemma 5. So F_p is bounded in X^k and Lemma 4 applies to all pairs.
3. *Growth.* By Lemma 4 each difference grows at least like e^{λ′T} until it reaches size cδ₀. For each large n choose J_n ∋ 0, J_n ⊂ J connected, such that the largest diameter of the curve up to time T_n → ∞ is δ₀, reached at T_n up to a constant factor. Then J_n shrinks to 0. At T_n−τ the diameter is at most Ce^{−λ′τ}δ₀.
4. *Limit.* The curves {G_p(T_n) : p ∈ J_n} are connected, bounded in X^k, so precompact in X^{k−1}. All their earlier (after time q) and later states are within ε of 𝓚. Let n → ∞, then ε → 0, with δ₀ fixed (δ₀ does not depend on ε for ε ≤ ε₀). A Hausdorff limit Γ of compact connected sets is compact and connected. Every point has a full orbit in 𝓚.
5. *Γ has more than one point.* In case (A) the diameter passes to the limit. In case (B) let two points come from F, F′ with F−F′ ∈ 𝒞 of size at least cδ₀. If they were states G, G′ on one orbit at a small time distance, F−F′ would be s x∂_xG + s′∂_TG + O(s²+s′²). Its leading part is in E^{cs}, since E_tr and ∂_T are. So this is not in 𝒞 for small δ₀. The backward bound uses that s_p at time T_n−τ is s_p(T_n)e^{−τ}. This proves (i).
6. *Entropy.* Γ has diameter at least d₀ > 0 (for F in case (B)). A connected set of diameter d₀ contains at least d₀/ρ − 1 points with mutual distance at least ρ. Take ρ = C(δ₀)e^{−λ′T}. Every pair is a limit of pairs in 𝒞, so it reaches distance cδ₀ before the time T. In case (B) apply this to F, F′ rescaled about the u_* of one of them. By step 5 and compactness the states G, G′ are then at least c₁ > 0 apart. So Γ contains ce^{λ′T} points that are (T,c₁)-separated in 𝓚. So h_top ≥ λ′ for each λ′ < λ. ∎

### 3.6 Corollaries [PROVED]
- 3.6.1 *All limit sets together.* Let 𝓝₁ be the smooth data whose orbit is smoothly precompact, with (K1), and whose own limit set satisfies (D) with h_top < λ. **𝓝₁ is meager.** *Proof.* For 𝓚 = ω(h) there is ε(𝓚) such that all pieces are nowhere dense. The compact subsets of X^{k+1} with the Hausdorff distance form a separable metric space. If 𝓚′ is within ε(𝓚)/2 of 𝓚, orbits that tend to 𝓚′ enter the tube of 𝓚. By Lindelöf's theorem countably many 𝓚 are sufficient. Take all integers k. ∎
- 3.6.2 *One echoing solution.* 𝓚 is a circle, h_top = 0. (D) holds if and only if there is a physical growing mode. This is EE Theorem 5.
- 3.6.3 *Cycles.* If all recurrent orbits in 𝓚 are echoing solutions, h_top = 0 (variational principle, as in NOLIMIT.md 4.5). So cycles and chains of connecting orbits are covered, given (D). **No amplitude ordering (E_c), no finiteness, and no condition on K_c is used.**
- 3.6.4 *Quasi-periodic limits* have h_top = 0. They are covered, given (D).

### 3.7 Is (D) plausible for the known solutions? [NUMERICAL]
Exponents per unit T, without the symmetry directions. (Files with rays as reference show the shift as 1−⟨a⟩ instead of 1. The physical rates are the same.)

| solution | largest rate | next rate | count | largest rate > 1, isolated |
|---|---|---|---|---|
| echoing 1 | 2.674 | – | 1 | yes |
| echoing 2 | 2.877 | 1.761 | 3 | yes |
| echoing 3 | 3.093 | 2.191 | 5 | yes |
| drift solution P = 3.940 | 2.563 | 0.746 | 2 | yes |
| self-similar k² = 0.576 / 0.697 | 1.064 / 1.242 | – / 0.669 | 1 / 2 | yes |
| **self-similar k² = 1/3** | **−4/3** | | **0** | **no** |

- So at each of these states except k² = 1/3, case (B) of (D) holds with d = 1, although the numbers of growing modes differ. This is why (D) does not ask that all growing modes belong to E^u.
- On a cycle, (D) is an extra condition: the leading direction must continue along the connecting orbit without crossing. I did not test this.

### 3.8 The condition h_top < λ
- *Sharp for the abstract theorem.* The solenoid map (x,y) → (2x mod 1, y/4 + (cos 2πx, sin 2πx)/2) has h_top = log 2 = λ and an open basin (standard; simple run in `checks.py`). In physical terms this is a chaotic attractor made of naked solutions. Only the field equations can exclude it.
- *What it means.* If P_R contains a ball of data with (D), each limit set of a non-meager family contains whole pieces of unstable sets. Every solution that leaves in the leading direction would be naked again.

### 3.9 Without domination [CONDITIONAL on (Y)]
(Y) = the reparametrization lemma of Yomdin and Gromov for this flow, in a scale of spaces that loses one x-derivative for each derivative in the parameter. *Given (Y), if an open set of smooth data has its limits in 𝓚, then on almost every two-parameter family the sum of the two largest exponents is at most 1 + h_top(𝓚). So the physical exponent is at most h_top(𝓚).* This would replace (D) by "a positive physical exponent greater than h_top on each orbit". PROOF OUTLINED: count the windows of u_* (e^T) times the classes of histories (e^{h_top T}), and bound the volume in each class. **First failing line:** the lemma controls parameter derivatives only in the norm in which the set is small. The quasilinear flow needs higher norms. (b) should recover them. I did not write this.

## 4. Question 2: positive blueshift does not force growth

4.1 **Proposition 3 [PROVED].** *Let 𝔅 be the smooth self-similar interior k² = 1/3. For smooth perturbations, modulo constants, the exponents with real part above −∞ are exactly 1 (E_tr, simple) and −4n/3, n = 1, 2, ….*

*Proof.*
1. *Background.* This is the spatially flat, collapsing universe with a massless field: scale factor (−η)^{1/2}, η < 0 conformal time, O = (η = 0, center). μ_C = 1/4 and a_C = 1/3 (checked). The past cone of O is ρ := r/(−η) = 1. Central proper time satisfies u_*−u ∝ (−η)^{3/2}.
2. *One equation.* The slices φ = const have an intrinsic curvature perturbation ΔR. R satisfies R_ηη + R_η/η = ΔR [standard equation with z ∝ (−η)^{1/2}; from memory; it agrees with 4]. A perturbation with exponent Λ gives R = (−η)^sF(ρ), s = −3Λ/2.
3. *Kernel.* Let ΔR = 0. Then the slices are flat, and one can choose R = 0. The momentum constraint gives a lapse perturbation that depends on time only. So the solution is again a flat homogeneous one: a time shift and a field constant. This is E_tr, exponent 1, and the trivial constant.
4. *Other modes.* F = ₂F₁(−s/2,−s/2;3/2;ρ²), regular at the center. At ρ = 1 the second exponent is s+3/2, and its coefficient (or that of the logarithm for integer s+3/2 ≥ 1) is proportional to Γ(−s/2)^{−2}. If s+3/2 ≤ 0, F is unbounded there. So F is smooth at the cone only if s = 2n, n ≥ 0. n = 0 is ΔR = 0. So Λ = −4n/3, n ≥ 1. The zero of Γ(−s/2)^{−2} is double, and P_n log(−η) + Q_n is a second smooth solution. By EE Lemma 2.1 modes above the essential rate are smooth. ∎

4.2 *Checks.* Exact algebra for n ≤ 3. The linearized flow of EE at N = 76 gives 1, 0, −1.333, −1.333, −2.665, −2.669: the double eigenvalues are visible. This also explains the value −1.33 in EE 7.2.

4.3 **Corollary [PROVED; input EE Addendum 2.4, k = 3].** *An open set of smooth data has a first singular point whose rescaled interior converges exponentially to k² = 1/3.* So all of the following together do **not** imply a physical growing mode: smoothness, a regular center, a compact limit set, a uniform gap, mean blueshift κ > 0, λ → 0 on C, limsup 2m/r > 0, scaling symmetry, and the bound on the essential spectrum. Here naked and non-naked differ only in the exterior.

4.4 *The scaling symmetry* gives the exponent 1 of E_tr on every orbit. It moves the singular point and does not remove it. Theorem 1 must exclude this line for that reason.

4.5 *Nakedness as a condition.* For smooth data the exterior near C is fixed by the interior through the jets at C (EE 5.2 step 2). If a stable naked 𝔅 existed, the nearby smooth exteriors would converge to that of 𝔅 in each bounded range of σ. So nakedness there is stable too, and it gives no exponent by itself.
- *Other matter.* For relativistic fluids with a very soft equation of state, numerical and formal work reports a naked self-similar solution without a growing mode in spherical symmetry (larson_penston/NOTES.md 2.4.1, CITED). So "naked implies unstable" is not a general fact on spherically symmetric matter. A proof must use the scalar field equation.

## 5. Changes supported outside the cone

5.1 **Proposition 4 [PROVED; input DRIFT.md Theorem 2 and its proof].** *Let O be any first singular point of smooth data f. Let g be smooth, g = f for v ≤ V. For each N and c there are s_N > 0, C such that for late t and 0 ≤ σ ≤ s_Ne^{−D_c(t)}*
 (5.1) abs(θ_f − θ_g) ≤ Ce^{−Nt}.
*No gap is assumed. At times with D_c(t) = 0 the width is fixed.*
*Proof.* f and g have the same jets at C. So δ = θ_f−θ_g vanishes to every order at σ = 0, and both exteriors exist in the region of DRIFT.md Theorem 2. In its proof the residual term is absent for the difference. With E = sup of ρ₁^p abs(δ)σ^{−p}, the weighted propagator is at most exp(τ−Δb−pc₁τ+e′τ) ≤ e^{−(pc₁−A−2)τ}. The remaining terms are at most a small multiple of sup E if s is small, depending on p. So E decays at any rate below pc₁−A−2. Take p large. ∎

5.2 **Answer to the topology question.**

| perturbation | rate per unit t at C, regularity j | use |
|---|---|---|
| of class C^j at C, not better, j < e | κ − j(1−κ) > 0: grows | gives instability only in C^j, j < e |
| smooth, zero for v ≤ V | −∞ by 5.1 | none |
| smooth, zero for v ≤ V+δ | leaves each collar | none near O |
| smooth, inside C | the modes of S; no sign known | the only possible source of growth |

- A scale of spaces does not remove the mismatch. It moves the border e into the definition of the norm. For C^∞ all j are present, and only the last row is left. **REFUTED:** "exterior smooth perturbations have a positive exponent tied to κ".

## 6. Question 4: echoing limits that are not smooth at C

6.1 **Theorem 2 [PROVED; inputs: LIMITS.md Theorem 1 (so the 1991 criterion), stability of regular triangles].** *Let 𝔅 be echoing with a regular center, κ < 1, C¹ inside C, continuous at C, and not C^∞ at C from the inside. Let Y be X with C^j, W^{1,q} (q < ∞), or little Hölder convergence, so that smooth data are dense in Y. The data in Y whose rescaled interior tends to 𝔅 (C¹ on compact sets inside C with center, and μ uniformly up to C) are contained in a countable union of closed nowhere dense subsets of open sets. The same holds for the union over all such 𝔅.*

*Proof.*
1. Let A_{q,j,ε} be the data whose state is within ε of the orbit of 𝔅, in this sense, for all u in [q,u_*), u_* ∈ [q+1/j,j]. A is relatively closed: the tube bounds keep each interior triangle regular under limits, and the bounds pass to the limit.
2. *A contains no smooth datum if ε ≤ ε(𝔅).* In the tube a_C is close to that of 𝔅. So (H3) holds with constants that depend on 𝔅 only. O is a singular point, since μ does not tend to 0. For smooth data LIMITS.md Theorem 1 gives, at late times, bounds B_m for m derivatives of θ on [−d,0] that do not depend on the data, for each large m. Functions with these bounds form a compact set in C⁰. If 𝔅 is not C^m at C, it is not C^m at any phase, because the rough part is carried along rays and the orbit is periodic. The phases form a circle. So the distance of μ_𝔅 from the compact set is at least some 2ε(𝔅) > 0. Contradiction.
3. A is closed and misses a dense set. So it is nowhere dense. Lindelöf's theorem gives the union over 𝔅, as in EE 6.2 step 4. ∎

6.2 **Consequences.**
- The C^{5,0.88} example HT_25 of RISING.md (e = 5.88) is covered. No spectrum is necessary. Its nakedness (NUMERICAL, one method) does not give generic naked data in any class listed in 6.1.
- *Forced regularity.* In each of these classes a generic datum with an echoing limit has a limit that is **C^∞** at C. So there is no finite threshold at which stable rough examples become generic.
- *Relation to known statements.* For integer k, EE 7.3 and LIMITS.md 4.8 together already give the main part. Theorem 2 needs neither the extension preprint nor nakedness, and it covers W^{1,q} and little Hölder classes.
- *Full Hölder classes are excluded.* Smooth data are not dense there. So there is no conflict with the claims of stability at threshold regularity (arXiv:2605.16235).

6.3 **C^∞ echoing solutions without a growing mode.** All five echoing solutions known in the project have at least one growing mode (3.7; solution 4 has 7 or more, MODECOUNT.md). The only known smooth state without one is k² = 1/3, and it is trapped outside. So no example of a stable naked smooth state is known, and no proof excludes one.

## 7. The strongest combined statement, and the first failing line

7.1 **Theorem 3 [PROVED from the inputs of EE Theorem F′, Theorem 1, Propositions 1 and 2].** *There is a meager set of smooth spherical data such that each smooth datum f outside it satisfies one of these.*
- *(1) Future null infinity is complete.*
- *(2) f is interior to some P_R (untrapped singular data, SYNTHESIS.md 4.1), limsup a_C ≥ a_* > 0, and one of these holds:*
 - *(2a) the rescaled orbit is not smoothly precompact with a uniform gap. Then (H3) fails, and the limit set has an invariant measure with mean a_C ≥ 1 and another one with mean below 1; or a limit has no regular center; or a limit has a ray that never came from C;*
 - *(2b) the limit set is smooth and compact, but (D) fails: no dominated growing direction besides the choice of u_*. This includes every stable or neutral echoing limit;*
 - *(2c) (D) holds with rate λ, and the limit set has entropy at least λ.*

*Proof.* Add 𝓝₁ of 3.6.1 to the meager set of Theorem F′. If (K1) to (K3) hold, Proposition 1 gives compactness in every C^m. The limit set has no flat element or (D) fails: at the flat state there is no growing direction, and dim E^u is constant on the connected limit set. The rest is 2.4 and 3.6.1. ∎

7.2 **Answers.**

| question | answer |
|---|---|
| 1. compact limit set in a strong topology? | Yes under (K1) to (K3). In general not proved; the Wyman state shows that weak bounds are not sufficient |
| 2. always an unstable direction? | Trivially yes (E_tr). A physical one: not forced by blueshift, scaling, or smoothness (REFUTED, 4.3). For naked sets: OPEN |
| 3. does a positive exponent give a meager set? | Yes, if it is dominated and greater than the entropy (Theorem 1). A positive exponent alone is not sufficient (3.8) |
| 4. smooth echoing, no growing mode, naked? | Not smooth at C: meager without any growth (Theorem 2). C^∞: no example, no proof |

7.3 **First failing line.** "Let 𝓚 be a compact invariant set of smooth *naked* solutions. Then (D) holds." The proof stops at the first step that uses "naked": all available information on the exterior is a smooth function of the interior jets at C, and it is stable under convergence. No inequality in the project relates the untrapped exterior to the linearized interior flow.
- *What must be true for it:* some quantity must distinguish k² = 1/3 (trapped, 0 modes) from the naked echoing solutions (1, 3, 5, … modes). It cannot be κ alone, parity, or smoothness.
- *What it would imply:* only (2a), (2c), and non-dominated growth would remain. Its failure for one echoing solution would, given (N) of EE 7.4, disprove smooth weak censorship up to data in P with complete null infinity.

7.4 **Effect on the three remaining cases.**

| case | before | now |
|---|---|---|
| (i) one echoing limit, no growing mode | open | not C^∞: meager. C^∞: OPEN, and not accessible by arguments on the interior geometry alone |
| (ii) no single limit | needed (NH), or (E_c), (X), and (B) | meager if (D) and h_top < λ. Cycles and quasi-periodic limits need (D) only |
| (iii) gap only at record times | separate case | a sub-case of (ii) with at least two invariant measures, one with mean a_C ≥ 1 |

 **Implication:** the open part is smaller and stated exactly. Smooth generic weak censorship in this model is still **not proved**.

7.5 *Meager is not the exit lemma.* As in EE 6.3, a datum in 𝓝₁ can be a limit of other naked data.

## 8. Points to check first
1. Lemma 4: estimates (a), (b) uniformly on 𝓚, and the interval end in 3.1. EE proves them for one periodic orbit. Here only compactness is added.
2. Theorem 1 step 4: δ₀ does not depend on ε. Step 5, case (B): the claim that two points are not on one orbit.
3. Proposition 3 step 3: a flat slicing implies a homogeneous solution. Step 2 uses the standard perturbation equation; I did not derive it again from (2.2).
4. Proposition 1 step 3: the use of EE Theorem 1 with one time window.
5. Proposition 4: the absorption step for large p.
6. *Not checked:* the 1991 criterion, arXiv:2612.33501, Theorem F′, NODUST.md. The list of rates in 3.7 is copied from SECOND.md, THIRD.md, RISING.md, EE.

## 9. Judgment, best supported first
Proposition 3 (exact and numerical agreement); Proposition 2; Theorem 2; Proposition 4; Theorem 1 as an abstract statement; Proposition 1; Theorem 3 in full (long chain of inputs); 3.9 (outline only). I expect small repairs in Theorem 1 and no change of its statement.

## 10. Files
`growth_b/checks.py`, `growth_b/checks.log` (under one minute): modes and second solutions for n ≤ 3, μ_C of the homogeneous state, the Wyman residuals, eigenvalues at k² = 1/3 on five grids, the solenoid. Run with `../.venv/bin/python checks.py`.
