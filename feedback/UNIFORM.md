# Interiors without repetition, and approximation by long periods (2026-12-29)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, no second reader. Scripts and logs: `uniform/`.
Labels: PROVED (argument here, given the cited files), FORMAL (argument with a named gap), NUMERICAL (floating point), OPEN.

## 1. Results

1.1 **Status.** The idea works in one direction. A lower bound of the growth rate that is uniform over nearby periodic interiors transfers to interiors without repetition, for almost every limit of late times (Theorem 3). The uniform bound itself is OPEN. It is false without extra conditions, also at fixed amplitude (Section 5). So no growing direction is proved here for a strong interior without repetition.

1.2 **Notation.**
- C = past cone of the singular point O, r_C = its radius, t = −log r_C, x = r/r_C, ξ = −log(1−x). h = ∂_r(rφ), w = ∂_ξh, θ = h − φ. a = μ/(1−μ) on C, A = ∫a dt. ẇ = linear perturbation of w at fixed (t, ξ).
- U = −log(−u), u = proper time at the center. φ_c(U) = φ at the center. R_C = r_C/abs(u). Then t = U − log R_C. If R_C is bounded above and below, rates per unit U and per unit t agree.
- Y = {ẇ continuous, e^{−δξ}ẇ → 0}, norm sup e^{−δξ}abs(ẇ), δ > 0 small (ECHOING2.md 2.1). Y is separable.
- P = period. P₀ = 3.4455. For a periodic interior r_P = top rate in Y. ⟨·⟩ = time mean.
- Essential rate in Y: ⟨a⟩ + δ(1−⟨a⟩) (REVIEW_THREE.md 2.3). Rate of time translation: 1−⟨a⟩.

| no. | statement | label |
|---|---|---|
| 1.3 | Weak interiors without repetition: exponents exist as lower and upper limits and equal 2(1+O(ε²)) times the lower and upper limits of A(t)/t. No mean must exist. | PROVED (2.1) |
| 1.4 | Weak interiors without repetition exist for every central function f that is bounded in C² and not small on long windows. | PROVED (2.3) |
| 1.5 | A smooth interior with bounded ∂_xh and ∂_x²h either tends to flat space or has a(t) ≥ a_* > 0 at **every** time. a_* depends only on the bounds. | PROVED (2.4) |
| 1.6 | The linear flow over a fixed time has a norm in Y that is continuous in the central field (C³ on compact sets), although the flow is only strongly continuous. | PROVED (3.3) |
| 1.7 | Every recurrent interior in the closure of the late-time translates is a limit of periodic interiors whose periods tend to infinity. No existence hypothesis on artificial fields is needed. | PROVED (3.4) |
| 1.8 | **Transfer.** The top exponent of a limit is at least the limit superior of the top rates of the periodic interiors. | PROVED (3.5) |
| 1.9 | The lemma for **smooth** echoing interiors, even with a uniform constant, is not enough: the approximating periodic interiors have no reason to be smooth at C. | PROVED that the construction does not give smoothness; roughness is NUMERICAL (4.1, 5.5) |
| 1.10 | The bound transfers to limits of late times. It does not transfer to the given interior itself by soft arguments. | PROVED by example for general linear flows (4.4) |
| 1.11 | A finite list of window inequalities, uniform on a compact set, gives growth for every single interior. Periods play no role. | PROVED (4.5); inequalities OPEN |
| 1.12 | "r_P has a positive lower bound over all periodic interiors", also at fixed sup abs(φ_c). | REFUTED (PROVED, 5.1) |
| 1.13 | "r_P > 1−⟨a⟩ + const for all interiors that are smooth at C." | REFUTED (PROVED): homogeneous collapse k² = 1/3 has equality. Its φ_c is unbounded |
| 1.14 | Joining the two smooth echoing solutions in 9 sequences with periods up to 40: top rate 2.73 to 2.83, always at least 2.2 above 1−⟨a⟩, and equal to the time-weighted mean within 0.6 %. | NUMERICAL (5.4) |

1.15 **Plain meaning.** Long periods do not cause the difficulty. When a non-repeating interior is approximated by repeating ones, the growth rate cannot drop in the limit. The difficulty is to know a common lower bound for the repeating ones, and these include interiors that are not smooth at the cone. In the computed strong cases such a bound holds with a large margin.

## 2. What the weak-amplitude proof needs without periodicity

2.1 **Theorem 1 [PROVED, given ECHOING.md Section 2 with the repairs of REVIEW_THREE.md 3.1, 3.2].** Assume for all t ≥ 0:
- H1: abs(w) ≤ Fε. H2: abs(w_ξ) ≤ Fε. H3: ∫_{t₁}^{t₂}a dt ≥ cε²(t₂−t₁) − C₀ for all t₁ ≤ t₂.

For ε < ε₀(F,c,C₀) there is C such that
- (i) every ẇ with sup abs(ẇ(0)) < ∞ satisfies limsup A(t)⁻¹log‖ẇ(t)‖ ≤ 2 + Cε²;
- (ii) for an open set of data, which contains a smooth one supported strictly inside C, ‖ẇ(t)‖ ≥ C′e^{(2−Cε²)A(t)} for all t.

So with λ₋ = liminf and λ₊ = limsup of t⁻¹log‖ẇ(t)‖ for the data in (ii):
 λ₋ = 2(1+O(ε²))·liminf A(t)/t ≥ 2cε²(1−Cε²), λ₊ = 2(1+O(ε²))·limsup A(t)/t.
Proof. ECHOING.md 2.6 gives on every window of length L/ε², with ΔA = ∫a over the window,
 β₁ = e^{2ΔA}β + O_L(ε²)(β+‖G‖), ‖G₁‖ ≤ C₁e^{ΔA}‖G‖ + O_L(ε²)(β+‖G‖).
H3 gives ΔA ≥ cL − C₀ on every window, with the same L. So C₁e^{ΔA} ≤ ½e^{2ΔA} for one choice of L. The cone β ≥ ‖G‖ is preserved, and β is multiplied by e^{2ΔA}(1+O(ε²)). The number of windows up to t is at most C(1+A(t)). Multiply. Divide by A or by t. ∎

2.2 **Which quantities must exist.** Only the one-sided window bound H3. No limit of A(t)/t, no recurrence, and no period.

| step | uses periodicity? |
|---|---|
| kernel identities, 2Q[w,w] = 1+O(ε²), window formula (ECHOING.md 2.2 to 2.5) | No. 2Q = 1+O(ε²) uses the whole future: ∫2ae^{−2A}dt = 1. This needs H3 up to t = ∞ |
| cone argument 2.6 | No |
| statement "top rate 2⟨a⟩(1+O(ε²))" | Yes, in the wording: ⟨a⟩ must exist. Replace it by 2.1 |
| existence 2.7 | Written with periodicity. Not needed (2.3) |
| positive sign of the multiplier (REVIEW_THREE.md 2.5.4) | Uses alternation. Not needed for growth |
| amplitude gap 3.1 | No |
| nakedness (REVIEW_THREE.md Section 4) | **Yes.** The exterior theorem used there assumes a period. Without repetition, nakedness of weak interiors is OPEN here |

- 2.2.1 If H3 fails, for example when a is almost zero on windows of increasing length, the error ∫ε⁴e^{−2A}dt is no longer O(ε²). I did not treat this case. OPEN.

2.3 **Existence without repetition [PROVED].** Let f be bounded in C² on [0,∞), and let T₀, c₀ > 0 satisfy ∫_t^{t+T₀}f² ≥ c₀ for all t. For small ε there is an interior with w(t, center) = εf(t) and H1 to H3. Example: f = cos t + cos √2t.
- 2.3.1 The map 𝒯 of ECHOING.md 2.7 uses only that each ray reaches the center at a later time. The contraction in the norm sup e^{−ξ/4}abs(w) and the regularity step (REVIEW_THREE.md 3.4) hold on t ≥ 0. H1 and H2 follow.
- 2.3.2 H3: let g(t) = ∫₀^∞e^{−s}f(t+s)ds. On differences ξ−η = d, the kernels of B(f^t,f^t) and of g² have the same integral ½e^{−abs(d)}. So ∫B dt = ∫g²dt + O(1). The set of translates of f is precompact in C¹ on compact sets. If ∫g² over windows of length T₀ had infimum 0, a limit would have g = 0, so f = g − g′ = 0 on a window of length T₀. This contradicts the hypothesis. ∎

2.4 **Theorem 2: smooth interiors stay away from flat space [PROVED].** Let an interior exist for t ≥ 0 with abs(∂_xh), abs(∂_x²h) ≤ B. Then either w → 0 as t → ∞, or a(t) ≥ a_*(B) > 0 for all t ≥ 0. No repetition is assumed.
- 2.4.1 *Small once implies small later.* Let δ₁ = sup_ξabs(w(t₀,ξ)) and l = sup of abs(w) on [t₀,t]. On a ray with elapsed time τ, ECHOING.md 3.1 gives
 l ≤ sup_τ e^{Cl²τ}min(δ₁, Be^{−τ/2}) + Cl³.
 While l ≤ 3δ₁, the first term is at most 2δ₁: for τ ≤ 2log(B/δ₁) the factor is e^{Cδ₁²log(B/δ₁)}, and for larger τ the bound decreases. So l < 3δ₁ for δ₁ < ε₁(B). This closes for all later t. Then ECHOING.md 3.1 gives w → 0.
- 2.4.2 So without dispersal sup_ξabs(w(t)) ≥ ε₁(B) for every t. And a ≥ e^{−CB²}∫θ²dx. If a is small at one time, ∫θ² is small. By interpolation with the bound B, θ, θ_x, and h_x = θ_x + θ/x are small. This is a contradiction. ∎
- 2.4.3 Consequence: H3 holds automatically for smooth interiors, with a_* in place of cε², and 1−(mean of a) ≤ 1−a_*. The value of a_* is not explicit. Known values [NUMERICAL]: a ≥ 0.270 on the first solution and a ≥ 0.334 on the second one.
- 2.4.4 H1 with small ε still fails for smooth interiors. So Theorem 1 does not apply to them.

## 3. Strong amplitude: exponents and the transfer theorem

3.1 **The nonlinear flow is a shift.** The interior on the cone U depends only on φ_c on [U,∞) (PATH.md 2.1). So the evolution in similarity time is the translation (σ_sφ_c)(U) = φ_c(U+s). An approximating object is therefore defined by a changed **central field**, and the Einstein equations are solved from it. A periodic extension of h or of the metric is not used.

3.2 **Class.** 𝒢 = central fields with bounds, for fixed constants M, D, R*, ā < 1, C₀:
- half range ≤ M and C⁴ norm of φ_c′ ≤ D;
- the interior exists up to C, with R ≤ R*, and ∫a dt ≤ ā(t₂−t₁) + C₀ along every ingoing ray up to C.

For M < 1 the second line is automatic (PATH.md 3.4). For M ≥ 1 it is a hypothesis on the given interior. By PATH.md 3.1 to 3.3, 𝒢 is closed under limits on compact sets, and R → R_C with rate e^{−(1−ā)(V−U)}, uniformly. So R_C, a, and w (in Y) are continuous on 𝒢.
- 3.2.1 Let φ_c ∈ 𝒢 and let Ω be the set of all limits of σ_sφ_c, s → ∞, in C³ on compact sets. Ω is compact and invariant. Its elements are defined for all U ∈ ℝ. Each is an interior.
- 3.2.2 Φ_ω(τ): Y → Y is the linear flow over the time τ on ω ∈ 𝒢. Φ_{σ_sω}(τ)Φ_ω(s) = Φ_ω(s+τ). For an ergodic invariant measure m on Ω put
 Λ(m) = inf_τ τ⁻¹∫log‖Φ_ω(τ)‖dm = lim τ⁻¹log‖Φ_ω(τ)‖ for m-almost every ω (Kingman).
 For the measure on a periodic orbit, Λ = r_P (Gelfand). This is the top Lyapunov exponent in the space of the continuation theorem.

3.3 **Lemma 1 [PROVED].** If ω_n → ω in 𝒢, then ‖Φ_{ω_n}(τ)‖ → ‖Φ_ω(τ)‖.
- 3.3.1 Φ_ω = 𝒯_ω + 𝒦_ω with (𝒯_ωf)(ξ) = m_ω(ξ)f(q_ω(ξ)). q_ω is the ray map. By 3.2 and the bounds O((1+ξ)²e^{−ξ}) on ρ−a and 2p−ρ−a, m_{ω_n}/m_ω → 1 and q_{ω_n} − q_ω → 0, uniformly in ξ.
- 3.3.2 Let j_n be a homeomorphism of [0,∞) with j_n = q_{ω_n}∘q_ω⁻¹ on the range of q_ω, j_n → identity uniformly, and J_nf = f∘j_n. Then ‖J_n‖ and ‖J_n⁻¹‖ → 1, and 𝒯_{ω_n} = (m_{ω_n}/m_ω)𝒯_ωJ_n exactly.
- 3.3.3 𝒦_{ω_n} → 𝒦_ω in norm (REVIEW_THREE.md 2.4). That proof writes 𝒩𝒯 with densities in a compact set of L¹(e^{δη}dη). J_n acts on densities by a change of variable that tends to the identity, uniformly on such a set. So 𝒩𝒯J_n − 𝒩𝒯 → 0 in norm. The Volterra equation and Gronwall give 𝒩ΦJ_n − 𝒩Φ → 0, and so 𝒦_ωJ_n − 𝒦_ω → 0.
- 3.3.4 Hence Φ_{ω_n} = Φ_ωJ_n + o(1) in norm. ∎ The flow itself is not norm continuous (PATH.md 4.3.3); the factor J_n removes this difficulty.

3.4 **Lemma 2: closing [PROVED].** Let m be ergodic on Ω. There are P_k and P_k-periodic interiors ω^k, all in one class 𝒢′ (slightly larger constants), whose orbit measures tend to m. If m is not a periodic orbit, P_k → ∞. Every translate of ω^k is within η_k → 0 of Ω in C³ on [0,L_k], L_k → ∞.
- 3.4.1 Take ω′ generic for m. It is recurrent (Poincaré). So there are large P for which σ_Pω′ and ω′ differ by less than η in C³ on [−1, L+1]. On [P−1,P] change ω′ smoothly into σ_{−P}ω′, by a correction of size Cη. Repeat with period P.
- 3.4.2 *The interior exists.* Every translate σ_Uω^k is Cη-close on [0,L] to ω_U := σ_{U mod P}ω′ ∈ Ω. For l ≤ L use continuous dependence, uniform on the compact set Ω. For l > L put 𝒟 = R(U,V) − R_C(ω_U). As in PATH.md 4.1.2, 𝒟_U = (1−b)𝒟 + O(η′)abs(𝒟) + o(1), with b = aν/R on C of ω_U. The integral of 1−b over ΔU is at least (1−ā)ΔU − C. At each multiple of P there is one jump, of size o(1), because R_C is continuous on Ω. The sum over all jumps is geometric. So 𝒟 stays o(1), r stays finite, and the bound for ∫a holds with a slightly larger ā.
- 3.4.3 For continuous F, F(σ_Uω^k) − F(σ_Uω′) → 0 uniformly for 0 ≤ U ≤ P. ω′ is generic. So the orbit measures tend to m. ∎

3.5 **Theorem 3: transfer [PROVED].** Let ω^k be the periodic interiors of 3.4. Then
 (3.1) **Λ(m) ≥ limsup_k r_{P_k}**, and ⟨a⟩_{ω^k} → ⟨a⟩_m.
Proof. For every τ, r_{P_k} ≤ τ⁻¹∫log‖Φ(τ)‖dm_k → τ⁻¹∫log‖Φ(τ)‖dm by 3.3. Take the infimum over τ. ∎

3.6 **Corollary [PROVED, with one cited theorem].** Assume, for some σ₀ > 0, η > 0, and P₁:
 (3.2) **r_P ≥ max(⟨a⟩, 1−⟨a⟩) + σ₀ for every periodic interior in 𝒢′ with P ≥ P₁ whose translates are all η-close to Ω on [0,1/η].**
Then for every ergodic m on Ω, not supported on a periodic orbit of period below P₁:
- (i) Λ(m) ≥ max(⟨a⟩_m, 1−⟨a⟩_m) + σ₀.
- (ii) For m-almost every interior ω ∈ Ω a smooth perturbation with δφ supported strictly inside C grows at the exact exponent Λ(m). It is not a symmetry.
- (iii) For the original interior: for every n and ε there is a late time t such that the flow over [t, t+n] has norm at least e^{(Λ(m)−ε)n}.

Proof. (ii) The index of compactness of Φ(τ) is at most ‖𝒯(τ)‖. So its exponent is at most ⟨a⟩_m + δ(1−⟨a⟩_m) < Λ(m) for small δ. The cocycle is quasi-compact and strongly continuous, and Y is separable. The multiplicative ergodic theorem (González-Tokman–Quas, arXiv:1105.5609, Theorem A) gives a closed proper subspace outside which the exponent is Λ(m). The smooth functions of REVIEW_THREE.md 2.7 are dense, so one lies outside. Time translation has exponent 1−⟨a⟩_m, scaling 0, and the field shift has ẇ = 0. (iii) The late translates of φ_c tend to generic points of Ω; use 3.3. ∎

3.7 **In what must the bound be uniform?** In P, and over one neighborhood of Ω. The constants of 𝒢 (M, D, R*, ā) may be fixed. A bound on sup μ is not separate: sup μ ≤ 4M²/(1+4M²). Two conditions are not in 𝒢 and are necessary:
- 3.7.1 a must have a positive lower mean. Otherwise 5.1 applies. For smooth Ω this is Theorem 2.
- 3.7.2 φ_c must be bounded, with M fixed. Then Ω contains no self-similar interior with k ≠ 0, because its φ_c is unbounded. In particular Ω does not contain homogeneous collapse. If M is not fixed, long windows close to homogeneous collapse occur (5.3).

3.8 **The determinant.** For real z, D_n(zⁿ) = ∏D(ωz) (SIGN_D.md 1.8).
- 3.8.1 For period P and c above the essential bound, BARRIER.md 3.5 per unit time reads
 (3.3) (1/P)·mean of log abs(D_P) on abs(z) = e^{cP} = Σ_j(r_j − c)₊. [PROVED for each P]
 The right side has a limit version for a measure m, the sum over exponents above c. The analogue of (3.1) for sums of exponents needs volume growth in place of the norm. FORMAL.
- 3.8.2 The **sign** of D_P(e^{cP}) has no limit version. It counts real positive multipliers, and for an exponent of a non-periodic flow there is no multiplier. A multiplier −e^{r_P P} also means growth, and D_P(e^{cP}) > 0 is then possible. So the criterion D < 0 should be replaced by (3.3), whose left side is positive exactly when growth above c exists.

## 4. Exact obstructions

4.1 **Smoothness at C is lost.** If Ω consists of smooth interiors with abs(∂_xh) ≤ B, the approximants satisfy abs(w) ≤ Be^{−ξ} + o(1) and nothing better. Smoothness at C is a condition on the whole future of φ_c. A periodic change of φ_c does not respect it. So (3.2) is a statement about interiors that are rough at C and close to smooth ones. The lemma for smooth echoing interiors, with any uniformity, does not imply it.

4.2 **Semicontinuity has one direction.** (3.1) is an upper semicontinuity statement. So "every interior in a compact set has a growing direction" does not give a common lower bound: the infimum of an upper semicontinuous function on a compact set need not be attained. An isolated proof for each periodic interior (sign of D one by one) is therefore not sufficient.

4.3 **The converse direction.** For quasi-compact Hölder cocycles with a closing property, all exponents above the essential one are limits of exponents at periodic orbits (Backes–Dragičević, arXiv:1708.00487, Theorem 2.5). For general bounded operators this is false (Kalinin–Sadovskaya, arXiv:1608.05757, Proposition 1.5). If the first result can be adapted to our flow, (3.2) without the margin is also necessary. Not adapted: our flow is not norm continuous. FORMAL.

4.4 **One given interior.** Theorem 3 speaks about almost every limit of late times. The given interior can have a smaller exponent, as far as soft arguments show.
- 4.4.1 *Example [PROVED].* Let A_n = diag(2, ½), with an additional quarter turn after steps 1, 1+2, 1+2+3, …. The only invariant measure in the limit set is the constant sequence, with exponent log 2. The product over the first N blocks has norm 2^{O(N)} after about N²/2 steps. So its exponent is 0. Here the quarter turns occur with density 0. (`swap.py`)
- 4.4.2 In the example, periodic sequences with one quarter turn per long period have rate 0. So a lower bound over **all** periodic interiors in a neighborhood excludes it. If the flow over a window depended only on φ_c in that window, such a bound would give the result at once: the closed window W has e^{r_P P} ≤ C‖Φ_W‖, so ‖Φ_{φ_c}(P)‖ ≥ C⁻¹e^{cP} for every P.
- 4.4.3 *Missing estimate.* In our problem the flow at time U depends on all later values of φ_c, with weight e^{−(1−ā)(P−U)} near the end of the window. I have no bound for the accumulated effect on the product when the general upper exponent exceeds c + (1−ā). By domain of dependence the change acts only near C. This suggests that the estimate is true. OPEN.
- 4.4.4 Also, closing an arbitrary window (not a recurrent one) needs existence of the closed interior. This is proved for M < 1 only.

4.5 **What gives growth for every single interior [PROVED].** Fix a window length T. For ω ∈ Ω take the explicit axis e(ω) = w − w_ξ, and let g, τ, σ, p be the four numbers of ECHOING.md 5.2 for Φ_ω(T). Suppose that some κ and c satisfy, at every ω ∈ Ω,
 (4.1) τ + pκ < κ(g − σκ), log(g − σκ) > cT.
Then (4.1) holds, with the same κ and c, for σ_sφ_c with s large. So a perturbation of the given interior grows at least at the rate c, with liminf, for every φ_c with this Ω. If c > max(mean a, 1 − mean a) on long windows, it is not a symmetry.
- Proof. Φ_{ω_n} = Φ_ωJ_n + o(1), e(ω) is continuous in Y, and J_n → 1 strongly. For the norms p and σ, ‖AJ_n‖ → ‖A‖ as in 3.3. So the four numbers are continuous on the compact set, and strict inequalities persist. Apply ECHOING.md 5.2, with growth as in REVIEW_THREE.md 3.5. Here ⟨e_j,·⟩ must be a functional on Y that has a density in L¹(e^{δη}dη) and is continuous in ω, for example 2Q[w,·]/2Q[w,e]. The denominator is positive, since 2Q[w,−w_ξ] = B(w,w) > 0. Then the projection commutes with J_n up to o(1) in norm. ∎
- By compactness, (4.1) is a finite computation for a given Ω: finitely many central fields on [0, T+L]. Periodic interiors are then not needed.
- ECHOING.md 5.3 shows that (4.1) fails over one half echo for the norms tested. Longer T was not tested. The gap in 5.4 suggests that T of about 3.5 to 7 can be sufficient.

4.6 **The fluid example.** Theorem 3 does not contradict the Larson–Penston solution. For that solution the hypothesis (3.2) is what fails. The transfer uses one scalar-field property: the central field is a free function, so windows can be closed. For the fluid the central velocity gradient is fixed (ECHOING2.md 7), and this construction is not available. The property that must enter a proof of (3.2) is not identified here. The reported absence of growth in the fluid case is numerical literature (gr-qc/0101064, read through the project notes).

## 5. Dependence on the period

5.1 **No uniform bound over all periodic interiors [PROVED].** Fix A and let φ_c = A cos(2πU/P), P → ∞. Then abs(φ_c′), abs(φ_c″) ≤ Cε with ε = 2πA/P. For small ε the interior exists and satisfies H1 and H2 with fixed F (2.3.1), for every A. H3 holds with fixed c and C₀, because ∫a over one period is only O(ε²P) = O(A²/P) (mean of a: ECHOING.md 2.7.3). So r_P = 2⟨a⟩(1+O(ε²)) = ε²(1+O(P⁻²+ε²)) → 0. The amplitude of φ_c is fixed, and the period alone removes the growth. These interiors are rough at C. By Theorem 2 this cannot occur for smooth interiors with fixed B.

5.2 **Method** (`lyap.py`). Background from the central field (`echoing/per.py`), generator of `barrier/gen.py` applied to 5 vectors, orthogonalized every 0.5. Rate = mean over the last whole period. Controls: first solution 2.671 and 2.673 at steps 0.0125 and 0.01 (known 2.674); second solution 2.847 and 2.861 (known 2.877), second rate 1.792 and 1.779 (known 1.761); k² = 1/3: 0.6665; k² = 0.57613: 1.064. "Second" rates near or below the essential rate are not meaningful. C_E = proved bound for the flow without metric response (SIGN_D.md 1.3).

5.3 **Single and two-frequency central fields** (`exp2_table.log`) [NUMERICAL].

| central field | P/P₀ | ⟨a⟩ | top rate | C_E | 1−⟨a⟩ |
|---|---|---|---|---|---|
| 1.5(cos + ½cos(golden ratio·)), approximants 2/1, 3/2, 5/3, 8/5, 13/8, 21/13 | 1, 2, 3, 5, 8, 13 | 0.376, 0.384, 0.383, 0.385, 0.384, 0.384 | 2.213, 2.142, 2.185, 2.168, 2.174, 2.157 | 1.05, 0.98, 1.00, 0.99, 1.00, 1.00 | 0.62 |
| same, amplitude 0.8 | same | 0.239, 0.235, 0.237, 0.236, 0.237, 0.237 | 0.702, 0.688, 0.695, 0.692, 0.693, 0.693 | 0.68 to 0.70 | 0.76 |
| one cosine, amplitude 2.2 | 1, 2, 3, 4, 6, 8, 12 | 0.374, 0.618, 0.548, 0.390, 0.202, 0.119, 0.055 | 3.19, 1.63, 1.02, 0.710, 0.392, 0.239, 0.099 | 1.15, 0.93, 0.79, 0.70, 0.60, 0.56, 0.53 | 0.63, 0.38, 0.45, 0.61, 0.80, 0.88, 0.95 |
| one cosine, amplitude 1 | 1, 2, 3, 4 | 0.287, 0.213, 0.132, 0.085 | 0.818, 0.419, 0.253, 0.160 | 0.70, 0.61, 0.57, 0.54 | 0.71, 0.79, 0.87, 0.91 |

- 5.3.1 Quasi-periodic fields: the rate converges as the period of the approximant grows. At amplitude 1.5 the last three values are 2.17, 2.17, 2.16. The value at 21/13 uses a coarser grid (0.04, against 0.025 for 2/1 to 8/5). At 8/5 the coarser grid gives 2.159 against 2.168. So these differences are grid error.
- 5.3.2 One cosine: the rate tends to zero, as proved in 5.1. r_P falls below max(C_E, 1−⟨a⟩) at P = 6P₀ for amplitude 2.2.
- 5.3.3 Triangle waves with slope ±k and rounded corners. Their long windows are close to self-similar interiors.

| k² | rate at P = 14, 21, 28, 42 | rate of the self-similar interior | r_P − (1−⟨a⟩) at P = 14, 21, 28, 42 | limit value of this difference |
|---|---|---|---|---|
| 0.2 | 0.248, 0.305, 0.333, 0.362 | 0.4165 | −0.62, −0.54, −0.50, −0.46 | −0.38 |
| 1/3 | 0.410, 0.494, 0.537, 0.581 | 2/3 | −0.38, −0.25, −0.19, −0.13 | **0** |
| 0.576 | 0.672, 0.801, 0.867, 0.933 | 1.064 | +0.03, +0.23, +0.33, +0.44 | +0.64 |

 At P = 42 the half range M is 4.5, 5.8, and 7.7. So M grows with P here. The rates move toward the self-similar values from below. With slope 1/√3 the margin over the symmetry rate tends to zero. This supports 3.7.2: a uniform margin must depend on M.
- 5.3.4 Closed windows of two fixed random fields, 3 to 14 P₀: top rate 0.60, 0.54, 0.55, 0.49, 0.50 for one field and 0.17, 0.60, 0.64, 0.52, 0.57 for the other. The rate follows ⟨a⟩ of the window. It is below 1−⟨a⟩ (0.73 to 0.92) in every case. So (3.2) is false for general rough interiors of moderate amplitude.

5.4 **Sequences made of the two smooth solutions** [NUMERICAL]. A letter a = one period of the first solution (P = 3.445), b = one period of the second one (P = 7.696). The central fields are joined at upward zeros. A sequence without repetition in a and b gives a strong central field without repetition. The table shows closed parts. "Mean" = time-weighted mean of 2.671 and 2.847 (same grid).

| sequence | P | ⟨a⟩ | top rate | mean | smallest mean rate over windows ≥ 6.9 | 1−⟨a⟩ | C_E |
|---|---|---|---|---|---|---|---|
| ab | 11.1 | 0.592 | 2.779 | 2.793 | 2.50 | 0.41 | 1.11 |
| aab | 14.6 | 0.543 | 2.754 | 2.764 | 2.44 | 0.46 | 1.10 |
| abb | 18.8 | 0.622 | 2.807 | 2.815 | 2.47 | 0.38 | 1.12 |
| aaaab | 21.5 | 0.493 | 2.727 | 2.734 | 2.40 | 0.51 | 1.09 |
| aabb | 22.3 | 0.586 | 2.787 | 2.793 | 2.39 | 0.41 | 1.11 |
| abaab | 25.7 | 0.564 | 2.764 | 2.776 | 2.40 | 0.44 | 1.10 |
| aaabbb | 33.4 | 0.583 | 2.789 | 2.793 | 2.37 | 0.42 | 1.11 |
| bbbba | 34.2 | 0.640 | 2.825 | 2.829 | 2.42 | 0.36 | 1.12 |
| abaababa | 40.3 | 0.557 | 2.761 | 2.772 | 2.40 | 0.44 | 1.10 |

- 5.4.1 The rate does not decrease with P. Each join costs a bounded amount: P·(mean − rate) per change of letter is about 0.05 to 0.1. This is an expected property when one direction dominates uniformly.
- 5.4.2 Uniform dominance (`gap.log`): the leading vector grows faster than the next one by at least 0.77 per unit time on every window of length 3.45 or more, and by at least 0.41 at length 1.72, for ab, aabb, and abaab. For the two-frequency field of amplitude 1.5 it is 1.4 at 3.45. For moderate rough fields it is 0.13 to 0.34 and can be negative at 1.72. The gap comes from the orthogonalized vectors. It is not a bound of norms.
- 5.4.3 Small modulations of the first solution, factor 1+e·cos(2πU/(nP₀)), e = 0.01, 0.05, 0.2, n = 2, 4, 8 (step 0.04, where the unmodulated value is 2.639): top rate 2.638 to 2.702. No dependence on n at e = 0.01 (2.6386, 2.6385, 2.6386).

5.5 **Roughness of the approximants** [NUMERICAL]. sup_t e^ξabs(w) at ξ = 3 and 6. It stays bounded for a smooth cone. First solution 0.32, 0.27. Second 1.6, 1.4. Two-frequency field, amplitude 1.5: 17, 49. Random window: 45, 656. So these are rough. For the sequences: 4.0, 4.6 (abaab) and 4.2, 4.5 (aabb). There the rough part is small up to ξ = 6. I did not resolve it further, and no smooth non-repeating interior is known here.

5.6 **Answer on uniformity.** Near the two known smooth solutions the rate stays between 2.6 and 2.9 for all periods tested, and the margin over C_E and 1−⟨a⟩ is above 1.5. Over all periodic interiors no uniform bound exists. The deciding quantity is not the period. It is the strength of the interior on every long window (⟨a⟩, the size of w) and the bound M.

## 6. Literature check (short)

6.1 **This model, no self-similarity.** Li, arXiv:2508.07655, Theorem 1.3: general singular solutions have arbitrarily small interior perturbations, small in BV, that lead to a trapped surface. No period is assumed. The paper says that the perturbations cannot be expected to be small in a more regular norm, and it does not pursue support in the original interior. So instability of interiors without repetition is **known in the rough class**. The smooth class, which is our question, is not covered. Christodoulou 1999 has the same scope for exterior perturbations.
6.2 **Lyapunov exponents in critical collapse.** Hara–Koike–Adachi, gr-qc/9607010, Appendix D: Lyapunov analysis of the linear flow, with fixed points and limit cycles only ("We concentrate on these cases below"). A text search of the paper found no treatment of other invariant sets.
6.3 **Critical solutions that are not exactly periodic.** For the SU(2) sigma model, Thornburg–Lechner–Pürrer–Aichelburg–Husa, gr-qc/0012043, and the review 0711.4620 describe evolutions near the threshold with repeated self-similar episodes and no exact echoing. Read as search summaries only.
6.4 **Ergodic theory.** The closest tools are cited in 3.6 and 4.3. I read the statements in 1608.05757, 1708.00487, and 1105.5609, not the proofs.
6.5 I found no use of the multiplicative ergodic theorem for the instability of naked singularities. Five searches; this is not proof of absence.

## 7. Next steps, in order of value

7.1 Prove (4.1) with a fixed T for a neighborhood of one explicit set of central fields, for example all sequences in the letters a and b. This would give the first strong interiors without repetition with a proved growing direction. It needs no period, no sign of D, and no smoothness at C. It is a finite computation, but it needs interval bounds for four norms.
7.2 A numerical test of (4.1) with T = 3.5 and 7 and an adapted norm is cheap and should come first.
7.3 For general interiors the missing statement is a lower bound of r_P in terms of ⟨a⟩ and M for interiors with abs(w) ≤ Be^{−ξ} + η. This is the same missing lower bound as in SIGN_D.md. Long periods do not make it easier.

## 8. Not checked

- 8.1 No second reader. Read first: 3.3.3, 3.4.2, 4.5, and 2.4.1.
- 8.2 In 3.2 the bound for ∫a is assumed on all rays. For an interior that is known to satisfy it only on C, the extension to nearby rays should follow as in PATH.md 4.1.2. I did not write this.
- 8.3 I did not test (4.1) numerically. The gap in 5.4.2 is weaker evidence.
- 8.4 All rates are floating point, with about 1 % error for fields that contain the second solution. The two grids agree to 0.6 %. Central fields of the joined sequences are not solutions of a smoothness condition at C.
- 8.5 Sequences without repetition were tested through closed parts up to P = 40 only.
- 8.6 The solver is built from the generator of `barrier/gen.py`. It is not an independent code.
- 8.7 Nakedness of the joined and two-frequency interiors was not tested.

## 9. Files (`uniform/`, run with `.venv/bin/python`)

lyap.py (solver), fields.py (central fields), exp2.py, exp2.jsonl, and exp2_table.log (5.3, 5.4), modthr.jsonl (5.4.3, made with exp1.py; its other rows had too short a burn-in or too coarse a grid and were deleted), gap.py and gap.log (5.4.2, 5.5), t0.py and t1.py (controls), swap.py (4.4.1), show.py (table).
