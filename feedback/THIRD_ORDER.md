# Frequency shift in vacuum: proof at second order, resonant terms at third order, and an exact identity (2026-12-30)

One author, no second reader. Scripts and logs in `third_order/`. Notation of SECOND_ORDER.md and LOG_ENERGY.md: ε_ν = ν^{3/2}‖P_νh‖_{L²}, X_p = ℓ^p sum over dyadic ν, ω = −p(T).
Levels: **PROVED** (argument here); **SYMBOLIC** (exact algebra); **PROVED, OUTLINE**; **NUMERICAL**; **CONJECTURE**.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | The second-order resonant formula (3.2) of SECOND_ORDER.md is **confirmed** by a separate derivation in light-cone gauge variables | SYMBOLIC; tensor code agrees to 10⁻¹⁴ |
| 0.2 | Closed form of the complete second-order kernel. It is a sum of explicit phases, one bounded term M⁰, and two simple poles. M⁰ is exactly the change of the first-order formula for a short wave that moves in the field of the long wave | algebra by hand; identity checked to 10⁻³⁰ on 4000 samples with 40 digits |
| 0.3 | **Theorem A.** Second order: log ω = [𝓕] + R₂, with \|R₂\| ≤ C_c Σ_{μ≤ν}(μ/ν)^c ε_με_ν for **every c < 1/2**, uniformly in time | PROVED from 0.2 |
| 0.4 | **Third order.** A resonant cubic term exists and is not zero. It vanishes if all three helicities are equal. Otherwise \|C₃\| = 2\|k_T\|d_i⁴/(\|d₁d₂d₃\|·\|K\|·R), (4.3) | formula: NUMERICAL identity (300 samples, median error 10⁻¹⁴); simplification: SYMBOLIC |
| 0.5 | For comparable frequencies and comparable angles to the ray the resonant cubic term is ≤ Cε_ν³: no secular logarithm or power | PROVED from (4.3) |
| 0.6 | If one wave is much longer, C₃ grows like ν/μ. At leading order this is the change of phase of the short waves. Such phases do not change the bound of the resonant quadratic form (Lemma 3) | growth: from (4.3); Lemma 3: PROVED; the complete subtraction at third order: **not proved** |
| 0.7 | All orders, N−1 helicities equal and one different: the resonant coefficient is a sum over spanning trees, (4.2) | NUMERICAL identity for N = 2, 3, 4; CONJECTURE for N ≥ 5 |
| 0.8 | **Theorem B (exact, no smallness).** ω(B)/ω(A)·(𝒟θ/2)(B) = 1 − ½∫𝒟\|σ\|²ds for the light cone of A. So ω(B)/ω(A) ≤ 2/(𝒟θ)(B) | PROVED |
| 0.9 | Theorem B does **not** give (T\*). Its flux term is not bounded by CΣε_ν² on single rays: it has size νs·ε_ν². The boundary term has the same size and cancels it | PROVED |
| 0.10 | In the mean over directions the flux is controlled by the Bondi mass of the cone, (5.3), with no smallness | PROVED from a published formula |

**Implication.** The first missing step of SECOND_ORDER.md 5.4 (operator bound at second order) is done, with a better exponent (1/2 instead of 1/4). Third order shows no new resonance that is harmful for comparable frequencies. A sign from the Raychaudhuri equation exists, but it controls the frequency together with the expansion of the light cone, not the frequency alone.
**Verdict: good, but limited.** (T\*) and (5.1′) are not proved. No case of censorship is proved.

## 1. Prior work

- *Searched:* web (8 queries, one naming Hexagon, Physics Commons, and Zenodo), arXiv API (5 queries, all empty, so no evidence), Zenodo API (1), GitHub API (1); no relevant hit in the last two. Absence is weak evidence. **No novelty claim.**
- Read in part: Chruściel–Paetz 1401.3789 (mass of light cones; formula (31) and its derivation). It is used in Section 5.
- From search extracts only: Domènech–Pi–Wang 2512.15704 (second-order strain measured with light signals); Misyura 2505.01878; Pusateri–Shatah 1109.5662; Huneau–Luk 1907.10743, 2403.03470, 2404.07659, and Touati 2402.17530, 2206.13062 with his survey (Comptes Rendus Mécanique 353, 2025) on high-frequency vacuum solutions; Nguyen–Spradlin–Volovich–Wen 0907.2276 (tree formula for graviton amplitudes); 2603.20963 (Raychaudhuri equation and observed redshift).
- The high-frequency literature treats one or several high frequencies on a smooth background. I found no bound that is uniform over dyadic scales at the critical norm.
- From memory, not looked up: Choquet-Bruhat's expansions; the soft-graviton theorems of Weinberg and Cachazo–Strominger; Hodges' determinant form of the tree formula.

## 2. Second order in closed form

**2.1 Variables.** Waves A_j = ε_j⊗ε_j with ε_j·p_j = ε_j·T = ε_j² = 0, helicity states, |ε_j|² = 2. Ray direction L = T+n. Let n_j be the direction of wave j, and
 t_j = p_j(T) = ±ρ_j, c_j = 1−n_j·n ∈ [0,2], d_j = p_j(L) = t_jc_j, m = 1−n₁·n₂, k = p₁+p₂, k_T = t₁+t₂, k_L = d₁+d₂,
 u = ε₁·L, v = ε₂·L, A = ε₁·n₂, B = ε₂·n₁, c = ε₁·ε₂.
Then |u|² = c₁(2−c₁), |v|² = c₂(2−c₂), |A|² = |B|² = m(2−m), p₁·p₂ = −t₁t₂m.
Put κ = c + Bu/c₁ + Av/c₂ − muv/(c₁c₂). This is ε₁·ε₂ in the gauge h(L,·) = 0. Therefore **κ = 0 for equal helicities, |κ| = 2 for opposite labels.** Also |c| = m or 2−m, respectively. (With one conjugate wave, "opposite labels" is "equal helicity" in SECOND_ORDER.md.)

**2.2 Why it is short.** The part of h₂ enters only as −h₂(Z,Z)/(2k_Tk_L), Z = k_TL−k_LT, Z·k = 0. This is a gauge-invariant contraction. T is geodesic to second order.

**Proposition 1 [algebra; `second_closed.py`, `theoremA_check.py`].** The second-order kernel M of log ω at a point of the ray is
 (2.1) M = 𝒫 + 𝒬 + M⁰ + T_b − T_a.
- 𝒫 = F₂·i p₂(x₁) + F₁·i p₁(x₂): the first-order formula at the displaced point of the ray. F₂ = −v²/(2c₂) is the first-order kernel, |F₂| ≤ 1.
- 𝒬 = (1/4m)[(B²u²/c₁)(t₁/t₂) + (A²v²/c₂)(t₂/t₁)]: the eikonal phase of each wave in the field of the other one.
- M⁰ = −u²v²/(4c₁c₂) + (1/4m)[B²u²/c₁ + A²v²/c₂ + 2c(Av+Bu) + (c²−κ²)c₁]. **It does not depend on the frequencies.**
- T_a = c²(c₁−c₂)t₁/(4m k_T), T_b = κ²c₁(c₁−c₂)t₁/(4m k_L).

*Derivation.* The quadratic part of Ricci, contracted twice with Z, is −½{(cw+k_T(av−bu))²+2p₁·p₂ck_T²uv}, with a = ε₁·p₂, b = ε₂·p₁, w = t₂d₁−t₁d₂. Add the terms of the displaced ray. For κ = 0 the numerator is divisible by k_L, by the identity cc₁c₂+Buc₂+Avc₁ = muv. For κ ≠ 0 the difference is −κ²c₁c₂t₁t₂k_T². Partial fractions give (2.1). The original tensor code and the scalar form agree to 5·10⁻¹³; (2.1) agrees with the scalar form to 10⁻²⁹, for all signs and helicities, frequencies over 6 decades, and angles down to 10⁻⁵.

**2.3 The resonant formula, checked again.** Only T_b has the pole k_L = 0. Its residue contains only κ². Equivalently, in light-cone variables Q_j (transverse momentum as a complex number) the resonant rate is
 (2.2) |C₂| = 2|k_T|d²/|Q₁+Q₂|², and 0 if κ = 0.
With ε normalized as here this is (3.2) of SECOND_ORDER.md: k_T = ½(p₁₊+p₂₊), |Q|² = p₊D up to signs. **Agreement, no discrepancy.** The formula is also what one obtains from the tree amplitude for a massless particle of very high energy that scatters one gravitational wave into another, times k_T (from memory; used only as a guide).

**2.4 The space-time resonant set.**
- *Along the ray:* 𝓡 = {d₁+d₂ = 0}, codimension 1. Here the phase of the product is stationary on the whole ray.
- *For the waves:* p₁·p₂ = 0, that is n₁ = n₂ (m = 0), codimension 2. Real null momenta have no other two-wave resonance. The factors 1/m are cancelled down to |c₁−c₂|/m ≤ 2/|n₁−n₂|. This is locally integrable on S².
- *For the observers:* k_T = 0, codimension 1. The term T_a is linear in L, since c₁−c₂ = (n₂−n₁)·n. So it is a change of velocity of the geodesic observers. It is not a resonance of the ray.
- *Why the resonant part is summable:* on 𝓡, ρ₂c₂ = ρ₁c₁ ≤ 2ρ₁. If ρ₁ ≪ ρ₂, then wave 2 is in a cap of area ~ρ₁/ρ₂ around the ray, and T_b has no growing factor. In η+h₁ without h₂ the coefficient has the additional factor ρ₂/ρ₁.

**2.5 M⁰ is the first-order formula on the exact short wave.** Let ρ₁/ρ₂ → 0. In the field of wave 1 the short wave has
- momentum p₂ + p₁a²/(2p₁·p₂) (eikonal equation);
- polarization changed by parallel transport along its own rays, plus a multiple of p₂ such that ε₂(T) = 0;
- the ray has direction L+ẋ₁−F₁L.

The change of F₂ under these three changes is **equal to M⁰** (checked to 2·10⁻³⁰, same 4000 samples). So M⁰ is not an error term. It belongs to the boundary functional.

## 3. Theorem A: the operator bound at second order

**Definition of 𝓕.** 𝓕(t) = the first-order formula Φ for all waves, evaluated at the actual point and direction of the ray at time t. Each wave (momentum, polarization, phase) is the one in the field of the waves of lower frequency. The separation is a smooth cutoff χ(log(ρ₁/ρ₂)), χ = 1 below −1, χ = 0 above 1, χ(x)+χ(−x) = 1. To second order the kernel of 𝓕 is 𝒫 + (eikonal phase + M⁰ of the pair, with weights χ).

**Bilinear operator.** Write h = Σ_±∫a(ξ)e^{ip·x}dξ and g(ρ,n) = ρ³a. Then ε_ν² ≃ ∫_{ρ~ν}|g|²dρ/ρ dn, and with x_j = log ρ_j
 (3.1) R₂ = [ ∫∫ g₁g₂ 𝒦(x₁−x₂;n₁,n₂)e^{i(p₁+p₂)·x(s)} dx₁dx₂dn₁dn₂ ]₀^s, poles as principal values.
The exponentials are products of unimodular functions of ξ₁ and of ξ₂. So a bound for the operator with kernel 𝒦 is uniform in s and in the ray.

**Theorem A [PROVED from Proposition 1 and 2.5].** For each c < 1/2, |R₂| ≤ C_cΣ_{μ≤ν}(μ/ν)^cε_με_ν ≤ C′_cΣε_ν². So to second order in the wave amplitude
 log ω|₀^s = [𝓕]₀^s + R₂.

*Proof.* By symmetry let wave 1 have the smaller frequency; r = ρ₁/ρ₂ = e^x.
1. *Kernel.* With weight χ the remainder is 𝒦 = T_b − T_a + (B²u²/(4mc₁))(t₁/t₂). For |x| ≤ 1 there is also the interchange (1↔2) with weight 1−χ. No other term is left, because M⁰+T_b−T_a is symmetric under the interchange.
2. *Last term.* |B|² ≤ 2m and |u|² ≤ 2c₁. So it is ≤ r, and contributes C(μ/ν)ε_με_ν.
3. *T_a.* The coefficient is ≤ |c₁−c₂|/m ≤ 2/|n₁−n₂|. The operator with kernel |n₁−n₂|^{−1} is bounded on L²(S²) (Schur, constant 4π). In x the kernel is χ(x)(1±e^{−x})^{−1}: a smoothly truncated principal value, so convolution is bounded on L²(ℝ), and it is O(e^x) for x < −1. Contribution C(μ/ν)ε_με_ν.
4. *T_b.* With λ = c₂/c₁ it equals a coefficient ≤ 2/|n₁−n₂| times k_λ(x) = χ(x)/(1±λe^{−x}). For fixed (n₁,n₂) this is a convolution in x. It is bounded on L² uniformly in λ, since translation by log λ gives the standard kernel. Between blocks ρ₁ ~ μ, ρ₂ ~ ν its norm is ≤ C min(1,(μ/ν)c₁/c₂) ≤ C·W(n₂), W = min(1,2(μ/ν)/c₂).
5. Put G_j(n) = ‖g_j(·,n)‖_{L²(dx)} on the block. The contribution is ≤ C∫(|·|^{−1}∗G₁)·W·G₂ dn. On S² the kernel |n₁−n₂|^{−1} maps L² to L^p for all p < ∞. By Hölder the bound is C_p‖G₁‖₂‖G₂‖₂‖W‖_{L^q}, 1/q = 1/2−1/p, q > 2. Since dn = dc₂dφ, ‖W‖_{L^q} ≤ C(μ/ν)^{1/q}. Let p → ∞.
6. *Comparable frequencies.* Steps 3 and 4 with (μ/ν) ~ 1. Poles k_T = 0 and k_L = 0 are separate terms in (2.1), so their coincidence at p₁ = −p₂ costs nothing more.
7. Schur's test for the matrix (μ/ν)^c gives the last inequality. ∎

**M⁰ itself is bounded:** |M⁰| ≤ C/|n₁−n₂|. *Proof.* All terms except (c²−κ²)c₁/(4m) follow from the sizes in 2.1. If c₁ ≥ 4c₂, then c₁ ≤ Cm. If c₁ < 4c₂, then |c−κ|c₁ ≤ |Bu|+|Av|c₁/c₂+m|uv|/c₂ ≤ Cm^{1/2}. ∎ So the interchange terms in step 1 are harmless.

**The exponent.** `lowhigh.py`: norm of the zero azimuth mode of T_b between two blocks, for log(ν/μ) = 2, 4, 6, 8: 0.473, 0.192, 0.0716, 0.0264 (sign +) and 1.53, 0.87, 0.34, 0.13 (sign −; coarser grid 1.51, 0.99, 0.37, 0.14). The rate tends to 1/2 [NUMERICAL]. The rate 1/4 in SECOND_ORDER.md 3.4 was a maximum of a weighted kernel over samples.

**Conditions.**
- The perturbation x₁, h₂ is the driven one. A free second-order wave and an initial change of the ray enter only through 𝓕 or through the choice of the straight ray.
- The data are Schwartz, so all integrals with 1/d_j converge. The bound does not use this.
- |𝓕| ≤ CΣ_ν(critical size of the exact short wave). At second order "exact short wave" has the critical size of the free wave up to a factor 1+O(Σε_μ). Propagation of the critical norm for the full solution is **not** proved.

## 4. Third order

**4.1 Method.** `cubic.py` solves the vacuum equations exactly in the ring with e_j² = 0: metric η+Σ_Se_SH_Se^{ik_S·x}, order by order, with the full nonlinear Ricci tensor and no truncation. It then solves the null geodesic equation in the same ring. C_N = the coefficient of e₁…e_N in d log ω/ds at Σd_j = 0. It does not depend on the gauge or on the observers when no proper partial sum of the d_j vanishes, because all changes are then total derivatives.

**4.2 Formula [NUMERICAL identity].** Let Q_j be the complex transverse momentum, z_j = Q_j/d_j, K = ΣQ_j = Σd_jz_j, k_T = Σt_j.
- All helicity labels equal: C_N = 0 (N = 2, 3, 4; values below 10⁻¹²).
- One label i different, the other N−1 equal:
 (4.2) C_N = (−1)^N·2i·k_T·(d_i⁴/Πd_j²)·K̄^{−2}·Σ_{trees}Π_{edges ab}d_ad_b(z̄_a−z̄_b)/(z_a−z_b)·(polarization phase), trees = spanning trees on N points. For the opposite majority exchange z and z̄.

| N | samples | median relative error | 95% |
|---|---|---|---|
| 2 | 300 | 9·10⁻¹⁶ | 1·10⁻¹⁴ |
| 3 | 300 | 2·10⁻¹⁴ | 3·10⁻¹¹ |
| 4 | 60 | 3·10⁻¹³ | 1·10⁻⁹ |

(Double precision. In a wider sample for (4.3) the largest relative error was 5·10⁻⁴; divided by the size of the intermediate terms all errors are at rounding level, see `rounding.log`.) At N = 3 these cases are **all** cases. At N = 4 the case of two and two is not zero (values in `cubic.log`), and I have no formula for it.

**4.3 Simplification at N = 3 [SYMBOLIC, `cubic2.py`].** With x = z₁−z₃, y = z₂−z₃, d₃ = −d₁−d₂, the tree sum is d₁d₂d₃K̄(x̄y−xȳ)/(xy(x−y)). Hence
 (4.3) **|C₃| = 2|k_T|·d_i⁴/(|d₁d₂d₃|·|K|·R)**, R = the radius of the circle through z₁, z₂, z₃.
- C₃ is not zero in general. It vanishes if z₁, z₂, z₃ are on one line, in particular if the ray and the three wave directions are in one plane.
- *Polarized axisymmetric waves, ray on the axis:* mean of C₃ over the azimuths. ρ = (1, 3, 0.404), D = (0.460, 0.182, 0.642): 0.0335i and 0.0337i (16 and 24 points per angle). ρ = (1, 10, 1.17): 0.04827i with both grids. **So the resonant cubic term is present also in this class.** One further example is not converged (`cubic2.log`) and is not used.

**4.4 Comparable waves [PROVED from (4.3)].** *Let the ρ_j be comparable to ν and the |d_j| comparable to D ≤ 2ν. Then the resonant cubic form ∫g₁g₂g₃C₃δ(Σd_j) is ≤ C(D/ν)^{3/2}ε_ν³.*
*Proof.* |K| ~ (νD)^{1/2} and R ~ (ν/D)^{1/2} are the natural scales, and |C₃| ≤ CνD/(|K|R) ~ D there. R is at least half of each side of the triangle. So C₃ has only integrable singularities: |K|^{−1} and (longest side)^{−1}. Split the kernel as a product of two square roots, with an additional factor |z₁₂|^{±η/2}. By Cauchy–Schwarz the form is ≤ ‖g₁‖‖g₂‖‖g₃‖·(A·B)^{1/2}. Here A = sup_{1,2}|z₁₂|^η∫C₃δ over wave 3, and B = sup₃∫∫C₃|z₁₂|^{−η}δ over waves 1 and 2. In A two singular points of order 1 in two dimensions give at most C|z₁₂|^{−η}. In B the total singularity has order 2+η in four dimensions. Both integrals are finite. The power of D/ν follows from scaling: angular area D/ν per wave, and δ gives 1/D. ∎
The sum over D and over ν (three comparable frequencies) is ≤ CΣ_νε_ν³ ≤ C(Σε_ν²)^{3/2}. **So no secular logarithm or power arises from comparable waves at third order.**

**4.5 One wave with small d₁.** (4.3) gives |C₃| ≈ |C₂|·|K|/(|d₁|R).
- If the odd helicity label is that of the soft wave, d_i⁴ gives a factor d₁³ and there is no growth.
- Otherwise C₃/C₂ ≈ d(ψ₁₂−ψ₁₃)/d₁ in absolute value, ψ_{ab} = (z̄_a−z̄_b)/(z_a−z_b). This grows like ν/μ. **The unsubtracted cubic term is not bounded by C(Σε²)^{3/2}.**
- Its origin is known from second order: the square-bracket identity ½(p₁·p₂)d₁(a/(p₁·p₂)−u/d₁)² = d₂·(unimodular factor) says that the long wave changes the phase rate of a short wave along the ray by a **relative** amount O(h₁). The difference of two such phases is the growing term. It is a phase, not an amplitude.

**Lemma 3 [PROVED] (such phases do not change the bound of the resonant quadratic form).** *Let σ₁, σ₂ be C¹ on [0,S], with derivatives between c_j/2 and 2c_j. Let g_j be supported in ρ ~ ν_j. For*
 J = ∫₀^S σ̇₁(s) ds∫∫g₁g₂ρ₁e^{i(ρ₁σ₁(s)−ρ₂σ₂(s))}dx₁dx₂
*one has |J| ≤ C min(1,(ν₁c₁/ν₂c₂)^{1/2})‖g₁‖‖g₂‖, C independent of S and of further derivatives of σ_j.*
*Proof.* Put u₁(τ) = ∫g₁ρ₁e^{iρ₁τ}dx₁ and u₂(τ) = ∫g₂e^{−iρ₂τ}dx₂. By Plancherel ‖u₁‖ ≤ Cν₁^{1/2}‖g₁‖, ‖u₂‖ ≤ Cν₂^{−1/2}‖g₂‖. Cauchy–Schwarz and the changes of variable τ = σ_j(s) give (ν₁c₁/ν₂c₂)^{1/2}. If this is > 1, use σ̇₁u₁(σ₁) = d/ds U₁(σ₁) and integrate by parts: the boundary term is ≤ C‖g₁‖‖g₂‖ (Bernstein), and the integral with σ̇₂u₂′(σ₂) is ≤ C(ν₂c₂/ν₁c₁)^{1/2}‖g₁‖‖g₂‖. ∎
T_b has this form with σ_j = c_js. With Lemma 3 and step 5 of Theorem A, T_b keeps a bound with every exponent c < 1/2 if the two waves have exact eikonal phases ρσ(n,s) of a long-wave background with small amplitude. The hypothesis on σ̇ is the factor 1+O(h) above. No bound on σ̈ is needed. That is essential, since σ̈ is not controlled at critical regularity.

**4.6 What is missing at third order.**
1. After subtraction of the phases, the next term of C₃ for μ ≪ ν is O(1)·C₂ with no gain. It should be the change of polarization and direction, as M⁰ at second order (the subleading soft theorem has this form). I did not prove that the remainder has a gain (μ/ν)^c with uniform control at small angles.
2. For each dyadic |d₁| ≪ D with comparable ρ_j the bound is uniform, but it has no gain in |d₁|/D [estimate, not written]. At second order the corresponding logarithm is removed by evaluation at the actual point of the ray (𝒫). The same is expected here.
3. Off the resonant set the third-order kernel has the pole (p₁+p₂+p₃)² = 0. This is a real resonance of three waves that are not parallel: scattering of two waves into two. It creates a free wave of third order. The pole affects the critical norm of the solution, not the ray equation. A bound Cε³ in the critical norm for this wave is needed.

## 5. An exact identity with a sign

**5.1 Theorem B [PROVED].** *Let N be a null hypersurface in a vacuum spacetime, γ a generator with affine parameter s, tangent p, and ω = −p(T). Let 𝒟² be the area element of the generators, σ the shear, and θ the expansion with respect to ℓ = p/ω = T+n. While N is smooth along γ:*
 (5.1) d/ds(ω·𝒟θ/2) = −½𝒟|σ|² ≤ 0, and log ω|_A^B = −[log(𝒟θ)]_A^B − ∫_A^B|σ|²_p/θ_p ds if θ > 0.
*For the future light cone of A, with s and 𝒟 normalized by ω(A) = 1:*
 (5.2) **(ω(B)/ω(A))·(𝒟θ/2)(B) = 1 − ½∫_A^B𝒟|σ|²ds ≤ 1.**
*Proof.* 𝒟′ = 𝒟θ_p/2 = ω𝒟θ/2. Raychaudhuri: 𝒟″ = −½|σ|²𝒟. At the vertex 𝒟′ = 1. ∎
- With matter that obeys the null energy condition the sign is the same.
- *Consequences without smallness.* (i) ω(B)/ω(A) ≤ 2/(𝒟θ)(B). **A blueshift by a factor Λ along a ray forces the light cone of A to have normalized expansion 𝒟θ/2 ≤ 1/Λ at B**: the cone is nearly marginally trapped relative to T. (ii) The same for the past cone of B: a redshift by Λ forces 𝒟θ/2 ≤ 1/Λ at A for that cone.
- *Cylindrical waves.* For the surfaces t−r = const the area element per dz dφ is r. The general equation is 𝒟″ = 𝒟(det χ_p − ¼θ_p²) with det χ_p = ¼θ_p²−½|σ|². With principal curvatures p(ψ) and p(r)/r−p(ψ) this gives log ω = [ψ−γ] of SECOND_ORDER.md. There the hypersurface has the symmetry of the waves, and the flux is exactly the C-energy. This is why the exact result is so simple.
- *A second exact statement.* If t_B(t_A) is the arrival time of light signals between two observers, then ω(B)/ω(A) = dt_A/dt_B. So the mean of ω(A)/ω(B) over an emission interval equals the quotient of the durations. A shift can persist only if the durations change by the same factor.

**5.2 Why (5.2) does not bound ω [PROVED].** *There is no C with ½∫𝒟|σ|²ds ≤ CΣε_ν² for single rays of vacuum solutions, even with one frequency.*
*Proof.* Take h of frequency ν and size ε_ν = ε, concentrated for time ~1/ν near the point of the ray at distance s₀, with α = R_{LALB} not identically 0 there. On the cone of A, σ(s) = −s^{−2}∫₀^ss′²α ds′ at first order. Near s₀ this is −∫α ds′, of size νε on a set of length ~1/ν. So ½∫𝒟|σ|² ≥ c·νs₀·ε², and νs₀ is arbitrary. For fixed νs₀ and ε → 0 the exact solutions exist (stability of Minkowski space) and have this leading term. ∎
- For the same solution log ω = O(ε) at first order and O(ε²) at second order by Theorem A. So log(𝒟θ/2)(B) contains −c·νs₀·ε², and the two terms cancel. The physical reason: a passing wave focuses the *neighbouring* rays. This accumulates with the distance, but the central ray does not see it.
- **So (5.2) is not a proof of (T\*) without perturbation theory.** The one-sided bound is real, but its boundary term is not controlled by the critical norm. It is controlled if νs ≤ C, that is if there are no frequencies above the inverse length of the ray.
- Another choice of N through the ray does not help in general. In (5.1) the initial expansion can be chosen, but the quantity −∫|σ|² is always present, and high frequencies always contribute νs·ε_ν².

**5.3 In the mean over directions the flux is controlled [PROVED from Chruściel–Paetz (31)].** *Let the future cone of A be complete and smooth, with θ > 0, no conjugate points at null infinity, in vacuum, with the asymptotic conditions of that paper. Let dn be the measure of directions at A, dn̂ the round measure at the cut of null infinity for which the mass m is taken. For ρ > 0*
 (5.3) ∫_{S²}(½∫_ρ^∞𝒟|σ|²ds)(dn dn̂)^{1/2} ≤ 8πm/ρ.
*Proof.* In vacuum their formula gives m ≥ (1/16π)∫∫|σ|²r𝒟̂ dn̂ dr, where r = Λ(n)s is the affine parameter normalized at infinity and 𝒟̂²dn̂ = 𝒟²dn. (Their exponential factor is r/𝒟̂.) The change of parameter gives m ≥ (1/16π)∫∫|σ|²s𝒟(dn dn̂)^{1/2}ds. The factors Λ cancel. Use s ≥ ρ. ∎
So outside a small set of directions ω𝒟θ/2 is nearly constant for s ≥ ρ, if m/ρ is small. This is an energy statement: it cannot see single rays, and CRITICAL_REG.md Prop. 1 shows that small m/ρ does not exclude concentration.

*Second-order version [PROVED, OUTLINE].* The mean over n of ∫𝒟|σ|²ds is ≤ CΣ_{μ≤ν}(μ/ν)^{1/3}ε_με_ν. (For frequency ν the cone flux is ≤ C·energy = Cε_ν²/ν, and |σ_ν| ≤ Csν²ε_ν near the vertex. For μ ≪ ν divide the cone at s = μ^{−2/3}ν^{−1/3}.) Not written: the cone flux bound for each frequency from the quadratic part of the mass formula.

**5.4 Is there a gauge in which the shift is an exact boundary term plus a positive flux?** (5.1) is this statement, but the boundary term is the expansion of a cone, which is a non-local quantity. In the gauge g(L,·) = const the ray has no frequency change at all, and the complete effect is in the relation between T and the gauge. The resonant coefficients of Section 4 are not positive: (2.2) is odd under exchange of the two waves, and C₃ is a complex number with a phase that can be chosen. So **no manifestly signed local quadratic form can represent the second-order shift on single rays without symmetry** [PROVED at second order: the resonant form T_b on helicity states takes both signs].

## 6. What follows

**6.1 Strongest theorem.** Theorem A (second order, no symmetry, all frequencies, uniform in time, exponent c < 1/2). Exact and without smallness: Theorem B and (5.3).

**6.2 First unproved line.** Statement (5.1′) of SECOND_ORDER.md for exact solutions, in the following corrected form:
 (6.1) [CONJECTURE] *log ω|₀^s = [𝓕]₀^s + R, with 𝓕 as in Section 3, all waves taken from the exact solution and modulated by the waves of lower frequency, and |R| ≤ CΣ(μ/ν)^cε_με_ν.*
In the order of a proof the first missing lines are:
1. **third order, one long and two short waves:** the remainder after subtraction of phases and of the third-order part of 𝓕 has a gain (μ/ν)^c, uniformly at small angles (4.6, items 1 and 2);
2. the critical norm of the exact solution stays ≤ Cε (4.6, item 3). For (5.1′) this is a hypothesis, but it is needed for one-time smallness;
3. a bound C^Nε^N at order N. (4.2) suggests it on the resonant set for one helicity sector (N^{N−2} trees, divided by N!). Two and two helicities at N = 4 have no bound here.

**6.3 Extension criterion.** Still conditional.
- With (6.1) and its version for curvature fields of finite frequency: as in LOG_ENERGY.md 6.3 (i).
- *New alternative for packets, without (T\*)* [PROVED, from (5.2)]: if all future light cones with vertex in a region have 𝒟θ/2 ≥ c₀ up to the points considered, no ray gains more than the factor 1/c₀ in frequency there. For packets the energy factor is ≤ c₀^{−3} (LOG_ENERGY.md (2.3)). So unbounded growth of packet energy requires cones with 𝒟θ/2 → 0. This is not an extension theorem: general curvature fields are not packets, and the hypothesis is not implied by small energy or small critical norm.

**6.4 S1 of FULL_WCC_REDUCTION.md.** I **confirm** LOG_ENERGY.md 6.3 (ii): only a dichotomy follows, and only conditionally. Theorem A does not change this, because S1 starts from small energy on a patch, and small energy does not give a small critical norm. (5.3) uses only energy, but it gives a mean over directions at distances ≥ ρ. It does not bound the angular derivatives in (8.4) there. So S1 is not improved.
**S2.** The statement "large blueshift forces nearly vanishing expansion" has the same direction as (5.1) of FULL_WCC_REDUCTION.md. It is a necessary condition along rays, not a construction of the cone required in S2.

**6.5 Corrections to SECOND_ORDER.md (not edited by me).**
- 3.4: the exponent c ≈ 1/4 refers to a weighted maximum. The operator bound has every c < 1/2.
- (3.4) and (5.1′): B must contain the change of momentum and polarization of the short wave (M⁰), not only the evaluation at the actual ray. Without M⁰ there is no gain.
- 3.4, "dist^{−2} at coincidence": this is the coincidence of the two simple poles k_T = 0 and k_L = 0. They separate by partial fractions.

## 7. Points for a second reader
- Proposition 1 rests on hand algebra with a high-precision check, not on a machine proof. The cancellation identity for κ = 0 is the main step. The equality M⁰ = change of F₂ is verified numerically (4000 random points of a rational identity), not simplified symbolically.
- Theorem A: principal values at k_T = 0 correspond to one choice of the geodesic observers. Another choice changes the initial velocity of the observers by a second-order term.
- Theorem A is a statement on the second-order coefficient. It is not an estimate with error O(ε³) uniform in the number of scales.
- (4.2) and (4.3) are numerical identities. The simplification from (4.2) to (4.3) is symbolic. 4.4 is proved only if (4.3) is accepted.
- 4.5: the identification of the growing term with the eikonal phase is made at leading order.
- (5.3) uses formula (31) of 1401.3789 as printed. I read the derivation only in part.

**Plain meaning.** Two weak gravitational waves change the frequency of a light ray by at most the sum of the squared wave strengths, apart from a change that depends only on the state at the two ends. This is now proved at this order for all wavelengths. Three waves can act together in a lasting way, but for similar wavelengths the effect is small. A long wave together with two short waves is not yet settled. There is also an exact law with a sign: if light gains much frequency, its light cone must almost stop expanding. This law does not solve the problem alone, because the cone also shrinks for reasons that do not change the frequency.
