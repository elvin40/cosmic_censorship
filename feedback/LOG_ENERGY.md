# Bel–Robinson energy on a background that is small in the critical norm (2026-12-30)

One author, no second reader. Scripts and logs in `log_energy/`.
Labels: **PROVED** (argument here); **PROVED, OUTLINE** (all steps stated, routine parts not written); **CONDITIONAL**; **NUMERICAL**; **CONJECTURE**. [L] = taken from another file of this folder.
Notation of CRITICAL_REG.md: ε_ν = ν^{3/2}‖P_νh‖_{L²} for h a free wave (this controls (∂g,k) in Ḣ^{1/2}); X_p = ℓ^p sum over dyadic ν; s = distance in time to the focal point; e = |E|²+|H|²; E(t) = ∫e.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **Theorem 1.** For linear waves on Minkowski space the space-time error ∫∫k^{ab}Q_{ab00}[W] is an **exact boundary term** with a bounded multiplier, for every pair of frequencies and all Weyl fields, not only packets. Bound: Cε·log N·E if X_∞ ≤ ε | PROVED; algebra also checked numerically |
| 0.2 | **Theorem 2.** The proposed model statement is **false**. Background g = η+h, h an exact free wave on Minkowski space, X₁ norm ≤ ε at all times: the energy can grow by exp(cε²ν^{1/2}), ν = the background frequency. This is a power in the exponent, not a logarithm | PROVED for null geodesics; OUTLINE for Weyl fields; checked numerically |
| 0.3 | Reason: a high-frequency part that moves on the light cones of η can be resonant with a ray of g. Vacuum forbids this. So "linearized critical background" is not an admissible test | PROVED (that Ric(g) is large there); see 0.5 |
| 0.4 | **Theorem 3.** The logarithm is real: a background with X_∞ ≤ ε at all times and E ≥ c(s₀/s)^{cε}E(s₀), for the full metric and not only at first order | PROVED for null geodesics; OUTLINE for Weyl fields; checked numerically |
| 0.5 | **Theorem 4.** Corrected model with two frequencies: if the high-frequency part solves the linearized vacuum equations **on the low-frequency metric**, the loss exp(ε²ν^{1/2}) disappears. The change is ≤ Cε, uniformly in ν | PROVED, OUTLINE |
| 0.6 | A boost by O(ε log(1/s)) costs only s^{−Cε}. This is true, but it does not close the problem. No single frame Λ(x) removes the error, since the required boost depends on the direction of the wave | PROVED |
| 0.7 | Nonlinear: "small critical norm at all scales implies regularity" | CONDITIONAL on (5.1) for all frequencies |
| 0.8 | "Small critical norm at all later times" is **not implied** in S1 or S2. It is usable there only as a dichotomy | Section 6 |

**Implication.** The first-order part of the wanted estimate is true, with a logarithm. The second-order part is not a small correction: it is true only if the vacuum equations of the background are used at that order.
**Verdict: mixed.** Good: Theorem 1 covers all interactions, and a power loss is excluded at first order. Bad: the "first theorem in reach" of CRITICAL_REG.md 5.4 is false as worded. No case of censorship is proved.

---

## 1. Prior work
- *Searched:* arXiv API (19 queries: critical regularity and Einstein vacuum; Bel–Robinson and critical; spin-2 and scale-invariant; Wang; Szeftel parametrix; Czimek; Buchdahl; Bianchi and rough; log-Lipschitz; caloric gauge and Einstein; frequency shift), web (5, one of them restricted to Hexagon and the Physics Commons host, with no hits from these sites), Zenodo (2), GitHub (2, no hits). Several arXiv queries returned nothing, so absence is weak evidence. arXiv full text was searched only through the web engine.
- *Nearest (abstracts or search extracts only):* Burtscher–Grant–LeFloch 1105.0168 (energy inequalities for Weyl fields under one-sided bounds on the deformation tensor, subcritical); Andersson math/0307286; Klainerman–Rodnianski–Szeftel 1204.1767 and Szeftel 1204.1768–1771 (parametrix with L² curvature); Q. Wang, survey of low regularity (Comptes Rendus Mécanique 2025, doi 10.5802/crmeca.278); Lobato et al. 2103.02632 (frequency shift of light in a linear gravitational wave: the classical form of the first-order identity).
- I found no statement of Theorems 1 to 4. The first-order response formula is classical. **No novelty claim is made for the method of Theorem 1** (normal form with a null structure).

---

## 2. The model problem

**2.1 The background.** g = −dt² + (δ_{ij}+h_{ij})dx^idx^j, h transverse, trace-free, □_ηh = 0. T = ∂_t is geodesic with lapse 1. k = −½∂_tg. The norms X_p of h are conserved in t, so "small at all later times" is automatic.

**2.2 The Weyl field.** The equation D^aW_{abcd} = 0 is **overdetermined on a curved background**: differentiation gives algebraic conditions of the form (Weyl tensor of g)·W = 0 (Buchdahl). So "a Weyl field on a background" must be defined differently. I use the evolution part only. With J_{bcd} := D^aW_{abcd}, require that the symmetric trace-free parts of J_{i0j} and of its dual vanish. These are 10 equations for the 10 unknowns (E,H), a symmetric hyperbolic system. J is not zero in general, but only the parts that are set to zero enter D^aQ_{abcd}T^bT^cT^d. So the identity

 (2.1) dE/dt = 3∫_{Σ_t} k^{ab}Q_{ab00} dvol (sign for k = −½∂_tg)

is exact for smooth solutions. For another multiplier T′ the other parts of J enter too, with coefficients of size (curvature of g)·W.

**2.3 Which components enter.** Only π_{ab} = −2k_{ab}, tested with Q_{ab00}. For a wave packet in direction n, Q_{ab00} = e·n_an_b, and
 (2.2) d log E/dt = 3k_{nn} = 3·d log ω/dt, ω = the frequency −p(T) along the null geodesic of g.
So for packets **energy growth is the cube of the frequency shift** (conservation of wave action: Q = A²p⊗p⊗p⊗p with div(A²p) = 0). The shift compares two observers. So it does not depend on the multiplier between the end points.

**2.4 The claim to test.** (M) E ≤ C E(s₀)(s₀/s)^{Cε}, with C universal (s = time to the focal point). In one slab s₀/s = 2. Theorem 1 shows that already at first order the factor must also contain the background frequency. A form that is consistent with this is
 (M′) E(t) ≤ C‖W(t₀)‖²_{H^{Cε}} (norm at scale t₀),
because a factor N^{Cε} on the frequency N is a loss of Cε derivatives.

---

## 3. First order: Theorem 1

Let h be as in 2.1 and W a Weyl field on Minkowski space, F = E+iH. Write W_N, E_N for the part of frequency ~N.

**Theorem 1 [PROVED].** 𝒯 := ∫_{t₁}^{t₂}∫k^{ab}Q_{ab00}[W]dxdt = [B(t)]_{t₁}^{t₂}, where
 (3.1) |B(t)| ≤ C Σ_N E_N Σ_{ν≤8N} ε_ν + C Σ_ν ε_ν Σ_{μ≤ν} (μ/ν)^{1/2}(E_μE_ν)^{1/2} (E_ν: neighboring frequencies included).
Hence |𝒯| ≤ C X₁·E; |𝒯| ≤ CX₂Σ_N(log N/ν₀)^{1/2}E_N; and |𝒯| ≤ C X_∞Σ_N log(2+N/ν₀)E_N, for background frequencies ≥ ν₀.

*Proof.*
1. *Algebra.* The trace-free part of Q_{ab00} is a multiple of the trace-free part of Re F_{ac}F̄_{bc}. A plane wave of F with wave vector ξ and time factor e^{−iωt}, ω = ±|ξ|, satisfies ωF = iξ×F. So F = c·m⊗m, with m = m(n) the null vector normal to n = ξ/ω. The metric wave has k = −½∂_th = (iω₁/2)a, a = c₊m₁⊗m₁ + c₋m̄₁⊗m̄₁.
2. *Three waves,* ξ₁+ξ₂ = ξ₃, D := ω₁+ω₂−ω₃, θ_{ij} the angle between n_i and n_j. One has |m_i·m_j| = sin²(θ_{ij}/2) and |m_i·m̄_j| = cos²(θ_{ij}/2). Therefore
 |m₁m₁ : F₂F̄₃| = sin²(θ₁₂/2)cos²(θ₁₃/2)cos²(θ₂₃/2), and with m̄₁: cos²(θ₁₂/2)sin²(θ₁₃/2)cos²(θ₂₃/2).
3. *Denominator.* Four-momentum: p₁+p₂−p₃ = (D,0). Taking squares,
 4|ω₁ω₂| sin²(θ₁₂/2) = |D||ω₁+ω₂+ω₃|, 4|ω₁ω₃| sin²(θ₁₃/2) = |D||ω₁−ω₂−ω₃|.
4. The time integral of e^{−iDt} gives 1/D. So 𝒯 is a boundary term with a multiplier M,
 (3.2) |M| ≤ C(|ξ₁|+|ξ₂|+|ξ₃|)/min(|ξ₂|,|ξ₃|), for all signs and both helicities. The zeros of D are cancelled exactly.
5. *Sizes.* ν ≤ 8N: |M| ≤ C, and the trilinear form is ≤ ‖â_ν‖_{L¹}‖W‖² ≤ Cε_νE_N, since ‖â_ν‖_{L¹} ≤ ν^{3/2}‖â_ν‖_{L²}. Case |ξ₂| ~ μ ≪ ν ~ |ξ₃|: |M| ≤ Cν/μ and ‖Ŵ_μ‖_{L¹} ≤ μ^{3/2}E_μ^{1/2}. The form is ≤ C(ν/μ)μ^{3/2}ν^{−3/2}ε_νE_μ^{1/2}E_ν^{1/2}. ∎

*Check:* `multiplier.py`, 2·10⁵ random triples, scales from 10⁻³ to 10³, nearly parallel cases included. The identities hold to 10⁻¹⁵, and the constant in (3.2) is 1/4 (attained).

**3.1 Meaning.**
- This extends Lemma 5 of CRITICAL_REG.md from rays to all fields, and to the regimes "high × high" and "ν ≫ N", items 2 of its list 5.4. At first order they cost nothing.
- For W = the curvature of h itself, 𝒯 is the cubic part of the energy change in vacuum. So **at cubic order** a small solution has only a logarithmic loss.
- *Consistency with Prop. 6 of CRITICAL_REG.md.* That proposition gives a lower bound cJ^{1/2}E for J frequencies at fixed X₂. Theorem 1 has the same power of the logarithm. So (3.1) is sharp.

**3.2 Other quantities on a ray, at first order [PROVED].** Let L = ∂_t+n, h a wave with momentum ν(1,ξ̂), θ = angle(ξ̂,n). Then L acts as iν(1−cosθ) up to sign. Uniformly in θ:
- ∫∂_A h_{nn} (deflection): numerator νθ·θ², so the quotient is O(θ)|a|;
- the double integral of R_{LALB} (this governs shear and expansion of light cones): R_{LALB} = O(ν²θ⁴)|a|, so the quotient is O(1)|a|.
So all geometric quantities of light cones have boundary terms of size O(ε_ν) per frequency, without power loss.

**3.3 The corrected energy.** Ẽ = E − 3B(h,W,W) is constant up to terms that are quadratic in h. It is not positive when ε log N is not small. Then one must exponentiate in each direction n. Whether this is possible depends on the quadratic terms, that is on Section 4.

---

## 4. Second order: the model statement is false

### 4.1 Theorem 2
**Theorem 2.** There are c, C > 0 such that for ε small, 0 < δ ≤ ε, and ν ≥ Cε^{−1} there is a Schwartz free transverse trace-free wave h = h₀+h_ν, with
- h₀ of size ≤ Cε in X₁ and all higher norms, smooth at unit scale; h_ν of frequency ~ν with ε_ν ≤ δ. So X₁ ≤ C(ε+δ) at all times;
- a null geodesic of g on 0 ≤ t ≤ 1 with **ω(1)/ω(0) ≥ exp(cεδν^{1/2} − Cε)**. [PROVED]
- Solutions of the evolution system 2.2 with E(1) ≥ ½(ω(1)/ω(0))³E(0). [PROVED, OUTLINE]

*Proof.*
1. *Axisymmetry.* Take ĥ(ξ) = α(ρ,u)(e_θe_θ − e_φe_φ), ρ = |ξ|, u = cosθ. Then h is axisymmetric, and the axis {x = y = 0} is totally geodesic. On the axis
 h_{zz}(t,z) = Re ∫α(1−u²)e^{iρ(zu−t)}2πρ²dρdu; dz/dt = (1+h_{zz})^{−1/2}; d log ω/dt = −½∂_th_{zz}/(1+h_{zz}).
2. *Prescribe the ray:* z = vt, v = 1+ε. It is faster than 1 in coordinates. This only means h_{zz} < 0.
3. *High part.* α_ν = −iA·χ(ρ/ν)·φ(ρ(1−vu)), with bumps χ, φ ≥ 0, φ even, supp φ ⊂ [−1,1]. The support is at u ≈ 1/v, so 1−u² ≈ 2ε. On the ray the phase is −iρt(1−vu), which is bounded by 1. So
 −∂_th_{ν,zz}(t,vt) = A∫ρ(1−u²)χφ cos(ρt(1−vu))2πρ²dρdu ≥ c·A·ε·ν³ on [0,1].
 The norm: ε_ν² ~ ν³·A²·ν³·ν^{−1}, so A ~ δν^{−5/2}. The total shift is ≥ cεδν^{1/2}.
 The function h_{ν,zz}(t,vt) itself is bounded by Cεδν^{−1/2} with all t-derivatives.
4. *Low part.* Choose h₀ such that the total h_{zz}(t,vt) = v^{−2}−1. So h_{0,zz}(t,vt) must equal a given function f of size O(ε) in every C^K([0,1]). Extend f to a Schwartz function with f̂ = 0 near 0. Put h₀ as in 1 with angles θ ∈ [π/3,π/2]. On the ray its phase is ρ(1−vu)t, where 1−vu ∈ [1/3,1]. So any such f is obtained, with all norms ≤ Cε. Then z = vt is exactly the null geodesic, and h₀ changes log ω by O(ε).
5. *Fields.* For fixed (ε,δ,ν) let the packet frequency N → ∞. The evolution system has maximal speed 1, with constant multiplicity 2 for each direction (the speeds are 0, ½, 1). Standard geometric optics and (2.2) apply on the smooth metric g. ∎

**4.2 Numerical check** (`growth.py`, `check_curve.py`; explicit h₀ and the extremal h_ν for the actual ray; ε is the literal norm with factors of 2π, so the constant is small).

| ε | ν | ε_ν/ε | log(ω(1)/ω(0)) | shift/(ε_νε ν^{1/2}) |
|---|---|---|---|---|
| 0.2 | 1000 | 1 | 0.0144 | 0.0114 |
| 0.2 | 3000 | 1 | 0.0225 | 0.0103 |
| 0.2 | 10000 | 1 | 0.0400 | 0.0100 |
| 0.1 | 3000 | 1 | 0.0059 | 0.0107 |
| 0.1 | 10000 | 1 | 0.0101 | 0.0101 |
| 0.2 | 3000 | 60 | 1.351 | 0.0103 |

The shift without h_ν is < 5·10⁻⁵. For the rows ε = 0.2, ν = 1000, 3000 (both), an independent forward integration of the geodesic gives the same four digits. This includes the last row, where the energy factor is e^{4.05}. (The last row tests the exact equations at a large shift. Its norm is not small; to reach this shift with ε_ν = ε = 0.2 one needs ν ~ 10⁷.)

**4.3 Consequences.**
- (M) is false for every C: ν → ∞ in one slab. A smallness of X₁, stronger than X₂, does not help.
- The bound exp(Cε(log N)^{1/2}) of CRITICAL_REG.md 5.4 also fails [OUTLINE]. Fix K, let ε → 0, δ = ε, ν = (K/c)²ε^{−4}, N = ν^{A}. Then ε(log N)^{1/2} → 0, but log ω changes by K. The point to check is that a fixed A is sufficient. The linearized geodesic flow along the axis has size e^{CK}, because the phase of h_ν is in quadrature with the shift, so its transverse second derivatives nearly vanish on the ray.
- No choice of multiplier can repair this. For T′ with rapidity ≤ b relative to T at the two end times, the energies differ by at most e^{4b}. The growth in 4.1 is larger than any fixed e^{8b}.
- **Repeated use of Theorem 1 is therefore not possible.** The first failing line is the replacement of the ray of g by the ray of η in the multiplier: L_g(Φ_nh_ν) − k_{nn} = (γ̇−n)·∇Φ_nh_ν + …, with |γ̇−n| ~ ε and |∇Φ_nh_ν| ~ ν|h_ν|.

**4.4 The loss is not worse than this, for a given ray [PROVED].** *Let γ be a curve on [0,1] with |γ̇−n₀| ≤ η and ∫|γ̈|dt ≤ η ≤ c, |n₀| = 1. For a free wave of frequency ν,*
 |∫₀¹(∂_th_ν)(γ̇,γ̇)dt| ≤ Cε_ν(1 + ην^{1/2}(log(2+ην))^{1/2}).
*Proof.* Let θ = angle(ξ̂,n₀).
- θ ≥ C₀η^{1/2}: the phase has derivative ≥ cνθ² on γ. Integrate by parts. The boundary term is ≤ C‖â‖_{L¹}. The other terms are ≤ ∫|γ̈|dt·∫|â|θ^{−2}dξ ≤ Cη·ε_νη^{−1/2}, by Cauchy–Schwarz.
- θ ≤ C₀η^{1/2}: the numerator is O(νη). By TT*, with the kernel bound ν⁵η²·min(η,(ν|t−t′|)^{−1}), the L²_t norm is ≤ C(νη)·ν·(log)^{1/2}·ν^{−3/2}ε_ν. ∎
So the loss comes only from waves inside an angle ε^{1/2} of the ray. This is the answer to approach (c): Strichartz (trace) estimates are needed only in this small cone. There they lose ε·ν^{1/2}, and this is sharp. The loss must be removed by structure and not by a better Strichartz estimate.

### 4.5 What the example violates
Its Ricci tensor contains h₀^{ij}∂_i∂_jh_ν ~ εν²h_ν. In the critical space for Ricci, ‖Ric‖_{L¹_tH^{1/2}} ~ ε·ε_ν·ν → ∞. In vacuum h_ν moves on the light cones of η+h₀. Then a ray of g cannot stay in phase with it, except in the parallel case, where the numerator vanishes. **So the vacuum equation of the background, at second order and at high frequency, is a necessary part of the hypothesis.** Theorem 2 does not contradict (T\*) of CRITICAL_REG.md, which is a statement on exact vacuum solutions.

### 4.6 The logarithm occurs: Theorem 3
**Theorem 3.** There is c > 0 such that for ε small and each J there is a free wave with X_∞ ≤ ε at all times and a null geodesic of g with log(ω(t)/ω(t₀)) ≥ cε log(s₀/s) − Cε for 1 ≥ s₀ > s ≥ 2^{−J}, s = 1−t. [PROVED for the geodesic; OUTLINE for Weyl fields]
*Proof.* Take H axisymmetric as in 4.1, with α(ρ,u) = g(ρ)q(u), supp q ⊂ (−1,1), ∫q(1−u²)du = 0, and ∫q(1+u)du of the required sign and ≠ 0. So H_{zz}(0,0) = 0, while the boundary term of Lemma 5 does not vanish: ∫_{−∞}^0∂_tH_{zz}(s,s)ds = c₁ ≠ 0. Put h = ε Σ_{j≤J}H(2^j(t−1),2^j(x−e_z)).
- On the axis H decays rapidly near z = t, because q = 0 near u = 1. H = O(|·|) at 0. So |h| ≤ Cε on the ray, uniformly in J. The ray that arrives at (1,e_z) satisfies |z−t| ≤ Cεs.
- Replacing the ray by z = t changes the contribution of scale j by O(ε²). The sum is εc₁·(number of scales) + O(ε²)·(number of scales) + O(ε). ∎
For X₂ ≤ ε take the amplitudes εJ^{−1/2}: the shift is cεJ^{1/2}.
*Numerical check* (exact geodesic equation): ε = 0.05 gives 0.00345, 0.00589, 0.01077 for J = 4, 8, 16. The slope per scale between J = 8 and 16 is 0.0122·ε, equal to the first-order prediction 0.0122·ε. At ε = 0.5 the slope is 0.0121·ε.

So the allowed loss s^{−Cε} is optimal for X_∞. No estimate without this loss can be true.

---

## 5. The corrected model

**5.1 Theorem 4 [PROVED, OUTLINE].** Let g₀ = η+h₀ be a smooth metric on 0 ≤ t ≤ 1 with ‖h₀‖_{C^K} ≤ ε, K a fixed large number, T geodesic, and Ric(g₀) = 0. Let h_ν solve the linearized vacuum equations on g₀, with h_ν(T,·) = 0, frequency ~ν, and critical size ε_ν. Then for each null geodesic γ of g₀, with ω normalized to 1 at t = 0,
 |∫_γ k_ν(n,n)dt| ≤ Cε_ν, uniformly in ν.
*Proof.*
1. Use the parametrix h_ν = Σ_±∫e^{iρφ_±(t,x,ω)}a(ρω;t,x)ρ²dρdω with g₀-null phases φ. On a unit time interval, with g₀ close to η in C^K, it exists. The amplitude is transverse to ∇φ and trace-free to leading order. The remainder has critical size O(ε_ν/ν). By the Strichartz estimate its contribution is ≤ C(log ν)^{1/2}ν^{1/2}·ε_ν/ν.
2. Along γ with tangent p: p(φ) = g₀(p,∇φ), a product of two null vectors. So |p(φ)| ~ θ(t)², θ = the angle between p and ∇φ. **It has a sign, and it vanishes only if the two directions are parallel.** This is what fails in 4.1.
3. The numerator is |a(p,p)| ≤ Cθ²|a|.
4. |d(θ²)/dt| ≤ Cεθ², since ∇p = 0 along γ and p·∇(p(φ)) = Hess φ(p,p) = O(ε)θ². (Hess φ annihilates ∇φ, and p = c∇φ + O(θ).) The derivatives of a(p,p)/θ² are bounded in the same way.
5. Integrate by parts in t: boundary terms O(|a|), and an integral of size O(ε|a|). Then ‖a‖_{L¹_ξ} ≤ Cε_ν. ∎
The estimate remains first order in h_ν. The geodesic of the full metric g₀+h_ν instead of g₀ is not treated. For ε_ν ≤ ε fixed and ν → ∞ this is a real gap: the coupling of h_ν with itself (equal frequencies) is not separated by scales.

**5.2 The correct statement for all frequencies [CONJECTURE].**
 (5.1) *Let g be a smooth vacuum metric with critical norm X_∞ ≤ ε (or X₂ ≤ ε) at all times on the region. Then for each null geodesic |log(ω(t)/ω(t₀))| ≤ Cε(1+log(N₀s₀)+log(s₀/s)), where N₀ is a frequency that bounds the data at t₀. For linearized gravity on g: E(t) ≤ C(data at t₀)·s^{−Cε}.*

**5.3 First unproved line.** Step 4 with g₀ replaced by the part g_{<ν} of critical size. One needs, for g_{<ν}-null phases φ and rays γ,
 (5.2) |∫_γ θ^{−2}Hess φ(p,p)dt| ≤ C Σ_{μ<ν}ε_μ, instead of ∫_γ|Hess φ|dt.
- By Raychaudhuri-type equations Hess φ is the integral of R_{LALB} along the rays of φ. By 3.2 its double integral has, at first order, a bounded multiplier for each frequency. So (5.2) is true at first order.
- With absolute values inside, (5.2) loses a power, as in 4.1.
- So the induction must propagate *boundary terms* on the exact cones: the angle θ and the frequency ω together. For X_∞ the constants then grow like (ν/μ)^{Cε}. This is harmless if there is a gain (μ/ν)^{c} in each interaction of separated scales, as in (3.1). It is **not** harmless for interactions of comparable scales.
- **What must be true:** the sum of second-order terms over all frequencies is ≤ C Σε_ν². For vacuum the terms with comparable frequencies are not known to have this bound. Existence and uniqueness of cones, uniformly at the critical level, are also unknown.

**5.4 Approach (b): renormalization by a frame.**
- *What is true.* For a frame boosted by rapidity b, e^{−4b} ≤ Q(T′,T′,T′,T′)/Q(T,T,T,T) ≤ e^{4b}. The boost Φ_nh is O(ε log(1/s)). So the change of energy is s^{−Cε}, exactly the allowed loss.
- *What is missing.* The boost must depend on the direction n of the packet. With T′ = T+X(x), the frequency −p(T′) changes by the factor 1+X·n+O(X²), which is a polynomial of degree 1 in n. The needed function for one plane wave is Φ_nh = (1+cosθ)cos2φ·a up to a constant. It is orthogonal to all spherical harmonics of degree ≤ 1, because of cos2φ. **So a vector field that depends only on x does not remove any part of the first-order error** (in the mean square over n). This is different from Yang–Mills and wave maps only in the group; the direction dependence is the same as in Tao's and Tataru's constructions.
- *The remaining step.* A pseudodifferential weight e^{3Φ_nh} has commutator errors with the exact transport operator of g. In the incorrect model they contain the resonance of 4.1. In vacuum, (5.2) is the statement that they are summable.

**5.5 Approach (a): multipliers adapted to the background.** By 2.3 the growth is a comparison of two observers. An adapted multiplier can only distribute the error differently along the ray. It helps if its rapidity relative to the original one is bounded at the end times. By 5.4 it cannot remove the first-order error for all directions.

---

## 6. The nonlinear step

**6.1 Theorem 5 [first part PROVED; second part CONDITIONAL].** *Let a smooth asymptotically flat vacuum solution have a maximal foliation on [0,t\*), lapse → 1. Suppose for a sequence s_j → 0: volume ratio ≥ 1/2 at scales ≤ 4s_j, and s_jE(t\*−s_j) → 0. Then it extends past t\*.* This is the global form of Theorem 1 of EPS_REGULARITY.md [L].
*So: the energy bound (6.1a) E(t) ≤ C(data)s^{−θ} with some θ < 1, together with the volume bound, implies regularity.* The bound of type (5.1) for the curvature itself, with Cε < 1, is sufficient. A loss of Cε derivatives, as in (M′), is also harmless for smooth data.

**6.2 What must be added to (5.1) to pass to the Einstein equations.**
- *W determines h.* Cubic order is covered by Theorem 1. All orders need (5.2) in the frequency range ν ≥ N as well. There ε_ν ≤ Cν^{−1/2}E_ν^{1/2}.
- *A gauge in which the critical norm is defined,* and the volume bound. X₂ does not control g−δ in L^∞ (logarithm). EPS_REGULARITY Proposition 4 uses pointwise smallness and does not apply.
- *Lapse.* On a maximal foliation Δn = |k|²n. So ∇log n is quadratic in k. For X₂ it is formally O(ε²) per scale, square-summable. Not checked further.
- *One time versus all times.* (Q₂) of CRITICAL_REG.md needs also propagation of the critical norm. Theorem 2 warns that this is not a perturbative step: the second-order part must use the vacuum equations.

**6.3 Is "small critical norm at all later times" natural or circular?** It is an additional hypothesis, not circular as a criterion. Its negation is useful information.
- *(i) Extension criterion.* Natural. Conditional on (5.1) for curvature and the volume bound: at a first singularity the critical norm in the past of p is ≥ ε₀ at arbitrarily late times. This would be a statement of concentration at the critical level, weaker in content than the pointwise bound of EPS_REGULARITY Theorem 3 but at a much lower regularity.
- *(ii) S1, line (6.1) of S1_SCRI.md.* **Not implied.** If the first alternative in (3.1) there fails, one knows small *energy* in the boosted patch and a large norm with 5 derivatives. Small energy does not give small critical norm (An–Luk data, CRITICAL_REG Prop. 1 [L]). So (5.1) does not prove (6.1). What it would give: if u\* < ∞ without a visible singularity of compact trace, then on all late incoming cones some patch either has energy ≥ ε²v, or develops critical norm ≥ ε at some time in its future. The number of required derivatives goes from 5 to the critical level. The passage from local regularity in the patch to a neighborhood of null infinity would also be needed (a weighted form, as in Theorem 1 of S1_SCRI.md).
- *(iii) S2.* **Not implied, and only partly useful.** One gets that some frequency part is ≥ ε at a sequence of scales. S2 needs a lower bound of an energy-type quantity with a sign, summed over scales (blueshift). The critical norm has no sign. CRITICAL_REG 5.3 suggests that the second-order part Σε_ν² is this blueshift. So the unknown term in 5.3 and the quantity needed in S2 are of the same order. This is a formal observation.

---

## 7. Strongest results, corrections, hostile pass

**7.1 Strongest theorems.** Theorem 1 (all first-order interactions, exact); Theorem 2 (the model in its proposed form is false); Theorem 4 (its correct form for two separated scales).

**7.2 First unproved line:** (5.2). **What must be true:** second-order terms of comparable frequencies sum to at most CΣε_ν² on exact light cones of the vacuum metric.

**7.3 Corrections to other files (not edited by me).**
- CRITICAL_REG.md 5.4, last paragraph, and 6.3: the problem "on a fixed linearized background" has the answer *no* (Theorem 2). Replace "linearized background" by "background that solves the vacuum equations, at least □_{g_{<ν}}h_ν = 0".
- CRITICAL_REG.md 5.1: "X₁ small: bounded change" is correct at first order on Minkowski space only.
- EPS_REGULARITY.md, last paragraph of Section 7: the test on "a fixed background g with ‖g−δ‖_{critical} small" fails for the same reason. A Weyl field on such a background also needs the definition in 2.2.

**7.4 Points for a second reader.**
- Theorem 1, step 3: signs for all frequency combinations (the script draws all signs at random). Convergence at |ξ| → 0 for ν ≫ μ is by the weight μ^{1/2}.
- Theorem 2, step 4: the total h must be Schwartz with f̂ = 0 near 0; f contains the small restriction of h_ν. Step 5: characteristic speeds of the evolution system, from memory.
- The refutation of the bound with (log N)^{1/2} is an outline. The refutation of (M) needs only N → ∞ at fixed background.
- Theorem 4, step 1: the parametrix and gauge T-components are standard for smooth metrics, but not written. The remainder estimate is not written.
- Theorem 3 concerns a background that is not vacuum at second order. Its shift per scale is first order, so an O(ε²) change of the background per scale would not alter it. I did not construct the vacuum background.

**7.5 Next step.** The case of two **comparable** frequencies in vacuum: compute the second-order frequency shift of a ray for the second-order vacuum solution h+h⁽²⁾, and decide if it is bounded by Cε² per scale. In axisymmetry with polarization the axis is totally geodesic, and only one component enters. This is a finite computation, and a power loss there would refute (T\*).

**Plain meaning.** A short wave can gain energy when it crosses many weak long waves. Each doubling of scale can give a small fixed percentage, and this cannot be avoided. A much larger gain is possible if the long waves do not move at the exact speed of light of the curved space. Real gravitational waves do move at that speed. A proof must use this fact.
