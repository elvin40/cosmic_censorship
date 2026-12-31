# Loss of regularity at the Cauchy horizon of a visible vertex: tensor version, genericity, and what it settles (2026-12-30)

One author (AI), no second reader. Scripts and logs: `horizon/echo_b.py`, `horizon/run_all.sh`, `horizon/echo_b.log`.
Labels: **PROVED** (argument here, not refereed); **CONDITIONAL** (on a named statement); **COMPUTATION** (floating point, resolutions given); **CITED**; **FORMAL**; **REFUTED**; **OPEN**.
[M] = MECHANISMS.md, [Bk] = SCC_BACKWARD.md, [Weak] = SCC_WEAKFORM.md, [Red] = FULL_SCC_REDUCTION.md, [VV] = VACUUM_VERTEX.md, [Mod] = MODES.md, [Rep] = github.com/SRestia/strong-cosmic-censorship.

**Notation.** O = visible vertex, N = its past cone, H = its future cone. A perturbation has rate ν if its size relative to the background is s^ν at distance s from O. w = transversal null distance to H with g(∂_w,∂_λ) = −1, λ = affine parameter of H, λ = 0 at O. 𝒟 = (area density)^{1/2} on a generator. α̲ = R(∂_w,e_A,∂_w,e_B).

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | The non-smooth term sits in α̲, for spin 2 with the **same** exponent as for spin 0: α̲ ~ b·\|w\|^{q−1}, q = (ν+a₊−j/2)/(1−a₊) | exponent law PROVED for the limit profile (Theorem 1); its existence is CONDITIONAL on (E) with drift |
| 0.2 | With drift, a₊ and j are the values at the **attracting** generator (or the mean over the attractor). C² fails if **ν < 1−2a₊−\|j\|/2** | same |
| 0.3 | Flat exterior, linearized gravity, no restriction on the angular dependence: each noninteger rate ν that is smooth at N has b ≠ 0 | PROVED (Theorem 2) |
| 0.4 | b(ν) is the Mellin transform of the radiation field on H. So its zeros are discrete. This does not use the flux identity of [M] | PROVED without drift; CONDITIONAL on (E) with drift (Theorem 3) |
| 0.5 | **The second proposed route is false.** A smooth compactly supported perturbation does *not* always excite the non-smooth branch. Minkowski space is a counterexample, although b(ν) ≠ 0 there for all noninteger ν | REFUTED (2.3.1) |
| 0.6 | The coefficient is L(d) = Σc_j(d)b(h_j) over the smooth decaying **modes** h_j. So knowledge of the mode spectrum cannot be avoided | PROVED for spherical backgrounds without drift, given the mode expansion at O |
| 0.7 | Echoing scalar solution, axial l = 2: **b ≠ 0**. Rate ν = 0.67318 − 1.67255i, a₊ = 1.47104·10⁻⁶. Weyl curvature ~ \|w\|^{−0.3268} at H | COMPUTATION, five runs |
| 0.8 | The vertex case is **not** closed in the C² formulation, not even at the linear level | OPEN; exact list in Section 3 |

**Plain meaning.** A visible singularity sends out a light cone. We asked if small gravitational disturbances always damage this cone. For a known example (with a scalar field) the answer is now yes, by computation: tidal forces become infinite there. There is no general rule, however. Empty space itself shows that disturbances can pass without damage. Whether damage occurs depends on how slowly disturbances die out near the singularity, and for pure gravity this is unknown.

**Implication:** the mechanism is confirmed for one gravitational case and has a tensor form. The missing statement concerns the spectrum of rates, not the horizon. **Verdict: good for the mechanism, neutral for the conjecture.**

---

## 1. Exponents at the horizon

### 1.1 Transport of α̲
On H, with ∂_λ geodesic, the vacuum Bianchi equations give
 (1.1) ∇_λα̲ + ½trχ α̲ = E, E = terms with ∇̸β̲, χ̲̂ρ, χ̲̂ρ\*, and products of β̲ with connection terms.
E contains no α̲. The remaining equations ∇_wβ̲ = div α̲+…, ∇_wρ = div β̲ − ½χ̂·α̲+…, ∇_wβ = ∇̸ρ+χ̂·β̲+…, ∇_wα = ∇̸⊗β + χ̂ρ+… (up to constants and signs) fix the other components.

If α̲ ~ |w|^{q−1}, the non-smooth parts are:

| component | exponent, shear χ̂ = 0 on H | exponent, χ̂ ≠ 0 on H |
|---|---|---|
| α̲ | q−1 | q−1 |
| β̲, and the shear χ̲̂ of the transversal direction | q | q |
| ρ, ρ\* | q+1 | **q** |
| β | q+2 | q+1 |
| α | q+3 | q+1 |
| metric h_AB | q+1 | q+1 |

So only α̲ can diverge for q > 0. (1.1) and this ordering are standard; [Rep], file N, Theorem 4, uses the same transport for jumps across N.

### 1.2 The map of generators
Let Φ be the homothety, Φ\*g = μ²g, μ > 1. (For a continuous homothety take any μ.) On H put Φ(λ,ϑ) = (e(ϑ)λ, ψ(ϑ)), ϑ ∈ S² = label of the generator. Then, at H, w goes to μ²e⁻¹w. Areas give 𝒟(Φp)² Jψ = μ²𝒟(p)². Write e = μ^A, a = A−1, Jψ = μ^j. For a flow K = fL+Y one has j = div Y at a zero of Y.

**(E)** *In a neighborhood of a compact set of generators, for |w| ≤ c·λ^{1−a}: E and its transport coefficients have the size given by the weights, and their non-smooth part has the exponents of the table. So λ ↦ 𝒟E is integrable to λ = ∞ at fixed w < 0, when q < 1.*

If (E) holds, the limit
 (1.2) Ψ(ϑ,w) = lim_{λ→∞} (parallel transport)⁻¹ 𝒟α̲(λ,ϑ,w)
exists. The smooth part of α̲ at H has 𝒟α̲ ~ μ^{(q−1)(1−a)n} → 0 for q < 1. So **Ψ contains exactly the non-smooth branch**.

> **Theorem 1 (PROVED given (E)).** *Let Φ\*h = μ^{2+ν}h. Let ψ have an attracting fixed point ϑ₊ with numbers a₊ < 1, j ≤ 0, and basin 𝔅. Then*
> *(i) Ψ(ψϑ, μ²e⁻¹w) = μ^{ν−3} e² Jψ^{−1/2} O(ϑ) Ψ(ϑ,w), O(ϑ) a rotation of trace-free symmetric 2-tensors;*
> *(ii) if Ψ(ϑ₊,·) ≠ 0, then for every ϑ ∈ 𝔅, |Ψ| has upper order |w|^{q−1}, with*
>  (1.3) **q = (ν + a₊ − j/2)/(1−a₊).**
> *It is C(ϑ)|w|^{q−1} for a continuous homothety, times a rotation by a multiple of log|w|. In the discrete case C also depends periodically on log|w|.*
> *(iii) So for q < 1 the curvature is unbounded along timelike curves through every point of every generator in 𝔅.*

*Proof.* (i) h and its linearized curvature have weight 2+ν as covariant tensors. Hence α̲(Φp) = μ^{2+ν}(μ²/e)^{−2}μ^{−2}Oα̲(p) = μ^{ν−4}e²Oα̲(p). Multiply by 𝒟(Φp) = μJψ^{−1/2}𝒟(p) and let λ → ∞. (ii) Iterate n times, with n chosen so that w is moved to size 1. This is possible since μ²e⁻¹ → μ^{1−a₊} > 1. ψⁿϑ → ϑ₊ exponentially, so the products differ from those at ϑ₊ by convergent factors. The factor per step is μ^{ν−1+2a₊−j/2}, which gives the exponent (ν−1+2a₊−j/2)/(1−a₊) = q−1. (iii) Ψ(ϑ₊,·) ≠ 0 on one period of w. So α̲ is unbounded near H on 𝔅, at each λ, by (1.1). A parallel frame on a timelike curve stays bounded relative to (∂_λ,∂_w,e_A), since the connection is integrable in w for q > −1. ∎

- *No drift:* L_Kg = 2g with K = fL on H gives χ̂ = 0, so frames do not rotate, and j = 0: this is (2.1) of [M]. *In vacuum, no drift also gives 𝒟″ = 0, so a₊ = 0.* The background itself then has the resonant value q = 0 (a possible logarithm).
- *Several attractors or attracting orbits:* replace a₊ and j by the means of log_μe − 1 and log_μJψ over the orbit, or over the invariant measure that attracts almost every generator.
- *Subleading terms:* the exponents increase by kρ/(1−a₊), where μ^{−ρ} are contraction rates of ψ at ϑ₊. So a zero of Ψ(ϑ₊,·) can hide a less singular term.
- *Repelling generators* have j > 0 and a **smaller** q. They form a null set.
- *Constraint.* 𝒟 ~ λ^{(1−j/2)/(1+a₊)} is concave. So **a₊ ≥ |j|/2** at an attracting generator.
- *Exact check with drift.* Minkowski space with K = scaling + boost of rapidity rate β: a₊ = β, j = −2β at the attracting direction, so 1+q = (1+ν+β)/(1−β). The transformation of a radiation field under boosts, Ψ_φ(ϑ′,w/D) = DΨ_φ(ϑ,w), D = e^{β log μ}, gives the same number.

**Scalar field = spin 0.** φ has weight ν, and 𝒟φ is transported: 𝒟φ ~ |w|^P with P(1−a₊) = ν+1−j/2, so P = 1+q. Two transversal derivatives give α̲. The spin does not enter the modulus of the exponent. It enters through the rotation O only.

### 1.3 When does the expansion exist?
- *Spherical background, no drift, continuous homothety:* an ordinary differential equation with a regular singular point at H. (E) holds. PROVED. *Echoing spherical case:* the characteristics are straight in the variables of Section 4 and the coefficients decay exponentially. (E) follows by integration along characteristics, PROVED for one l.
- *No drift, no spherical symmetry, linear equations:* H is a radial set for the wave operator divided by the homothety. Conormal regularity there is the theorem of Haber–Vasy ([1110.1419](https://arxiv.org/abs/1110.1419); statement known to me, hypotheses not checked line by line). In harmonic gauge the equation is □h+2Rm·h = 0, with the same principal part. CONDITIONAL on this check.
- *With drift* (every nonflat vacuum case with a₊ > 0): the dynamics inside the conormal bundle of H is not trivial and is not an isometry. I did not find a theorem that covers it. Expected from commutation with vector fields tangent to H, with a finite loss that is repaired by high order. **(E) is an assumption there.**
- *Resonances:* for q a nonnegative integer, a logarithm can occur, or b can vanish.

### 1.4 Thresholds

| extension class | fails for q | in terms of ν (attracting generator) | a₊ = 0, j = 0 |
|---|---|---|---|
| C², and C^{1,1} | q < 1 | **ν < 1−2a₊−\|j\|/2** | ν < 1 |
| Lipschitz metric | q < 0 | ν < −a₊−\|j\|/2 | ν < 0 |
| connection in L²_loc | q ≤ −½ | ν ≤ −(1+a₊+\|j\|)/2 | ν ≤ −½ |

- C^{1,1}: such an extension has curvature in L^∞_loc and unique geodesics, so divergence of α̲ in a parallel frame excludes it. Rows 2 and 3 are statements on the linear size; at such rates the perturbation grows and the vertex changes.
- **Background, ν = 0:** q_Z = (a₊+|j|/2)/(1−a₊) ≥ 0. So a self-similar vertex never destroys a Lipschitz extension by its own non-smooth branch. It destroys C² if b(Z) ≠ 0 and 2a₊+|j|/2 < 1.
- *Consequence of a₊ ≥ |j|/2:* the C² row is empty of decaying rates once |j| ≥ 2/3, since then 2a₊+|j|/2 ≥ 3|j|/2 ≥ 1.

---

## 2. Is b ≠ 0?

### 2.1 Flat exterior
> **Theorem 2 (PROVED).** *Let W be a linearized Weyl field (□W = 0, ∇^aW_{abcd} = 0, Bianchi) in {|t| < r}, homogeneous with metric rate ν > −1, ν not an integer, smooth across N. If W ≠ 0, then α̲ = r^{−1}|w|^{ν−1}A(ϑ)+(less singular), A ≠ 0. So it is unbounded at H for ν < 1.*

*Proof.* Each Cartesian component is a scalar wave, homogeneous of degree m = ν−2. Its projection to each spherical harmonic satisfies the formula of [M], Theorem 1: r^l(r⁻¹∂_r)^l[(c₁(r−t)^{m+1+l}+c₂(r+t)^{m+1+l})/r]. The formula and the factors (m+1+l)…(m+2) ≠ 0 hold for all noninteger m. Smooth at N means c₂ = 0. So some component has the leading term r⁻¹|r−t|^{ν−1}. Insert this in the divergence and Bianchi equations: the leading coefficient satisfies L^aA_{abcd} = 0 and L_{[e}A_{ab]cd} = 0. So it is of type N, and only α̲ is nonzero. ∎

### 2.2 b as a Mellin transform
> **Theorem 3.** *Let the exterior be homothetic, with κ_N < 1 on N and a₊ < 1. Assume (E) (proved without drift on spherical backgrounds). For real χ ∈ C_c^∞ on N let φ be the exterior solution with trace χ on N and no other incoming data, and Ψ_φ(w) its radiation field (1.2) at ϑ₊. Then φ̂_ν = ∫(rescaled φ∘Φ_τ)e^{−ντ}dτ is a solution of rate ν, smooth at N, and*
>  (2.1) **b(φ̂_ν) = c·∫₀^∞ |w|^{−P(ν)−1}Ψ_φ(w)d|w|, P(ν) = (1+ν−j/2)/(1−a₊), c ≠ 0.**
> *For a suitable χ, Ψ_φ ≠ 0. So ν ↦ b is meromorphic, not identically zero, and its zeros are discrete.*

(For spin 0, Ψ is the limit of 𝒟φ. For spin 2 use α̲ and P−2.)

*Proof.* 1. Near O the trace of φ on N vanishes. So φ is O(s^{−κ_N}) there: this is the first rate of an exterior solution with zero trace on N. The integral converges for Re ν < −κ_N at points off H, and continues meromorphically. 2. (2.1) is the substitution w → μ^{1−a₊}w in (1.2). 3. *Ψ_φ ≠ 0:* take χ oscillating with frequency ω, with support near the point where the past null geodesic close to the generator ϑ₊ meets N. By geometric optics the packet moves along these geodesics, and 𝒟∂_wφ is conserved up to ∫𝒟Δ̸φ dλ. This error is smaller by the factor 1/ω, and the integral converges at λ = ∞: |Δ̸φ| ≲ λ^{−2(1+ρ)/(1+a₊)}φ with ρ ≥ 0 the smallest contraction rate, and 2/(1+a₊) > 1. For gravity, χ is the free shear datum on N, so no constraint must be solved separately. 4. The Mellin transform of a nonzero function of this type is a nonzero meromorphic function. ∎

- This replaces the flux identity in [M], Theorem 2, which fails with drift. **So drift is no longer the obstacle for "b not identically zero"; (E) is.**
- *Limit.* Without spherical symmetry (and also in the echoing case at fixed l) the space of rate-ν solutions that are smooth at N is infinite dimensional. b is a linear functional on it. "Not zero" for the functional does not give "not zero" for the one element selected by the center. For one l on a continuous homothetic background the space has dimension one. Then b(h) = 0 for a mode requires that a point of the spectrum coincides with a zero of b.

### 2.3 Superposition of all rates
**2.3.1 [PROVED] The claim "a smooth perturbation always excites the non-smooth branch" is false.** In Minkowski space take any point O. Every smooth solution is smooth on the future cone of O. By Theorem 2, b(ν) ≠ 0 for every noninteger ν. There is no contradiction: a perturbation that is smooth at the center has near O only the rates of its Taylor polynomials, which are integers. ∎

**Theorem 4 (PROVED on spherical self-similar backgrounds without drift, one l, given (X₀)).**
*(X₀): a smooth solution near P∪N has the expansion φ = Σ_{Re ν_j<M}c_j(d)h_j + O(s^M) with M > 1−2a₊, with derivatives.* (Compactness of the flow in C^k; [M] 1.3(ii).)
*(i) A perturbation that is supported on the initial slice outside P∪N, at positive distance, is smooth at H.*
*(ii) The coefficient of the leading non-smooth branch is*
 (2.2) **L(d) = c_*(d)·b(h_*), h_* = the slowest mode with b(h_*) ≠ 0,** *c_*(d) = ⟨d, h_*^†⟩, h_*^† = the dual mode of rate −2−ν_\*.*
*(iii) L ≠ 0 as a functional if and only if such a mode exists. If every mode with Re ν < 1−2a₊ has b = 0, then every smooth perturbation has bounded curvature at H.*

*Proof.* (i) The solution vanishes near O in the exterior, up to N. Away from O the horizon is a regular null surface, and smoothness propagates along it. (ii) Subtract the finite sum. The remainder has rate M in the exterior, so its non-smooth part has q > 1 by dyadic summation of (1.2). (iii) A dual mode is a nonzero functional, because c_\*(h_\*) = 1. ∎

So the dual solution is explicit, but it is nonzero **only if the mode exists**. The generic loss is |w|^{q−1} with the exponent of h_\*. The strength of the loss is governed by the slowest rate, as expected, and the spectrum cannot be avoided.

- *No lower bound on the loss is available from soft arguments.* Two examples have gravitational spectra without low rates at a visible vertex: a regular point (integers ≥ 2 for the curvature part) and the sigma model at small coupling (near 2). OPEN for vacuum.

---

## 3. What this settles for strong censorship

### 3.1 Result
**Theorem 5 (CONDITIONAL).** *For smooth vacuum data and Λ = 0, C² (or C^{1,1}) extensions exist only for a meagre set of data if all of the following hold.*

Vertices, type (V) of [Bk] 3.3:
1. **(S_C²)** For every smooth visible homothetic or discretely self-similar vacuum vertex Z with 2a₊+|j|/2 < 1: b(Z) ≠ 0, or there is a smooth mode with ν < 1−2a₊−|j|/2 and b ≠ 0. The basins of the attracting generators are dense.
2. **(V₂)** Vertices with 2a₊+|j|/2 ≥ 1, where decaying modes do not suffice, are non-generic.
3. **(V₃)** Vertices without a self-similar limit, and singular edges with sections that do not shrink, are non-generic or have a horizon without C² regularity.
4. **(E)** with drift, and **(NL)** below.

Past-complete generators, type (P):
5. Kerr-type horizons: (K-a), (K-b) of [Weak] at exact Kerr; for open sets of data, the statement S3′ of [Red] 4.1.
6. Extremal horizons (surface gravity zero, unbounded causal past): no mechanism.
7. Imprisoned generators in a degenerate piece, or in a set without interior: no theorem.
8. Other null boundaries with slow blueshift, that are neither Kerr-type nor imprisoned.

*Proof.* Use [Bk] Theorem 4 with J replaced by the C² functional of [Red] Theorem 3, item 1. The three types (V), (P), (S) exhaust the boundary in a C² extension. Type (S) needs **no** statement: near a spacelike contact the slices have uniformly bounded curvature in L², so the bounded L² curvature theorem ([1204.1767](https://arxiv.org/abs/1204.1767), localized in [1807.08306](https://arxiv.org/abs/1807.08306), CITED) continues the smooth solution past the contact point. In type (V), items 1 to 4 give (X) of [M], Theorem 3, on an open set. So extendible data are nowhere dense there. Items 5 to 8 are the remaining cases. ∎

Items 2, 3, 6, 7, and 8 are not reductions. They are the parts of the conjecture for which no argument exists.

### 3.2 Is the vertex case closed at the linear level?
**No.** Closed: linear waves and linearized gravity on flat exteriors; the echoing scalar example (by computation). Open: (S_C²) for each vacuum vertex, because no such vertex is known and no bound on its spectrum is known.

### 3.3 The nonlinear step
> **(NL)** *Let the nonlinear solution approach Z at O, with slowest excited mode c·h of rate ν. Then up to H, α̲ = α̲_Z + c·α̲[h] + (terms whose non-smooth part at H has a larger exponent).*

- *Away from O.* For 0 < q < 1 the shear χ̲̂ ~ |w|^q stays bounded, and only α̲ diverges, integrably. This is weaker than the singularities treated for impulsive waves ([1209.1130](https://arxiv.org/abs/1209.1130), χ̲̂ with jumps) and for weak null singularities ([1311.4970](https://arxiv.org/abs/1311.4970)). So the local theory at a point of H exists [CITED]. (1.1) contains no α̲ in E, so the nonlinear transport of the leading coefficient is linear. This is the reason why (NL) is plausible.
- *Near O.* One needs weighted estimates that are uniform in s → 0, up to H. In log s the problem is a Fuchsian system with decaying source s^ν. Available: Ames–Beyer–Isenberg–LeFloch ([1205.2166](https://arxiv.org/abs/1205.2166)) for solutions with prescribed singular part, and Beyer–Oliynyk–Olvera-Santamaría ([1907.04071](https://arxiv.org/abs/1907.04071)) for the global initial value problem. Their hypotheses are symmetric hyperbolicity and a positivity condition on the singular matrix. In a double null gauge at H the weights are those of Theorem 1. **I did not verify the positivity condition with drift.** This is the first unproved line of (NL).
- *Backward construction ([Weak] Theorem 3).* It is not needed here. It produces large ℐ, but at a conical vertex ℐ ≤ Cθ²s ([Bk] Theorem 3). It can be used for one purpose: to construct one solution with prescribed c ≠ 0 from data near O. For a dense set of data, the coordinate c on the slowest mode is already an open map.

---

## 4. Computation: axial l = 2 on the echoing solution

**Equation.** F_uv = −(L−3m̂)Ω²F/(4r²), L = l(l+1), m̂ = 2m/r ([Mod] 2.1; metric −Ω²du dv+r²dω²). F = rΨ, and the metric perturbation is h_a = ±ε_a{}^b∂_bF/(L−2) (from the first-order equation in [Mod] 2.1). So α̲ of the perturbation has the leading term proportional to ∇_u∇_uF.

**Method.** Background: the series data of arXiv:1203.3766 used in `modes/`, evaluated on the line v/|u| = e^{z₁}, slightly outside N. Mode: `modes/polar.py`, evaluated on the same line. Then characteristic evolution in z = log(v/|u|) up to z = 22 or 24, Fourier grid in log v over half an echo. The covariant quantity G = F_UU−(log W)_U F_U (= w_U²F_ww) is evolved by its own equation, so no cancellation occurs. At H, G·|u|^{−p₀(1+ν)} tends to a function of log|u| only. It determines the branch F_sing = |u|^{p₀(1+ν)}B(log|u|). Normalization: max|F| = 1 on N, in units |u| = 1.

**Checks.**
- a₊ = mean of (dφ/d log r)² on H = **1.47104·10⁻⁶**. Then a₊/(1−a₊) = 1.47104·10⁻⁶. Published ε: 1.4710439(8)·10⁻⁶ (gr-qc/0304070). Independent code and data.
- Mean slope of log w against log r_C: 1−a₊ = 0.99999854.
- Flat control, l = 2, ν = ½, exact solution: |B| = 8.75000004, exact 8.75.
- Initial data satisfy the field equations to 10⁻¹⁰; the constraint stays below 10⁻⁷.

| run (grid, mode nodes, z₁, step) | ν | rms of B | min, max of \|B\| |
|---|---|---|---|
| 64, 36, −5, 0.004 | 0.6731756 − 1.6725540i | 1.367218 | 1.2627, 1.4739 |
| 128, 48, −5, 0.002 | 0.6731755 − 1.6725542i | 1.366997 | 1.2623, 1.4736 |
| 128, 48, −6, 0.002 | same | 1.366997 | 1.2623, 1.4736 |
| 128, 48, −4.5, 0.002 | same | 1.366997 | 1.2623, 1.4736 |
| 192, 60, −5, 0.0013 | same | 1.366979 | 1.2623, 1.4736 |

**Result [COMPUTATION]: b ≠ 0, at every phase of the echo.** For the axial l = 2 mode the Weyl curvature behaves like |w|^{−0.3268}, with an oscillation in log|w| because ν is complex. The metric perturbation is C^{1,0.67}. This confirms the heuristic number in [M] 2.6.

Other sectors (128 against 64 points): axial l = 3, ν = 0.95562 − 0.66578i, rms B = 1.4461 (1.4461), curvature ~|w|^{−0.044}; scalar test field l = 2, ν = 0.64069, rms B = 1.2851 (1.2851); l = 1, ν = 0.37127, rms B = 1.1833 (1.1834).

- *Meaning for data.* The echoing solution has a growing spherical mode. So this concerns perturbations of data on the threshold surface, at the linear level. Conditional on (NL) and on the count in [Mod], generic non-spherical threshold data have no C² extension across H.
- *Not computed:* the polar l = 2 mode, rate near −0.0174 ([Mod]). It would give nearly |w|^{−1}.
- *Limits:* the regular part of F on H is small and is not resolved (it changes between runs). It is not used.

---

## 5. Controls

| control | mechanism | result |
|---|---|---|
| Kasner vertices, k² = 1/3 (hidden) | trapped spheres enclose O before H could form. H does not exist, so (1.2) has no meaning | not applicable, harmless |
| regular point | rates are integers, b(ν) ≠ 0 between them | H smooth. This control refutes the claim in 2.3 |
| Kerr horizon | past complete, no vertex, no homothety | not applicable |
| self-similar scalar solution (k²) | ν = 0, a₊ = k²: 1+q = 1/(1−k²) | agrees with C^{1,κ/(1−κ)} in [2607.07134](https://arxiv.org/abs/2607.07134) |
| sigma model, stable | see below | consistent |

**Sigma model at small coupling α.** The map field has ν = 0.5425, a₊ = O(α), and b ≠ 0 at α = 0. So its second derivative diverges like |w|^{−0.46}. The metric does not follow, for two reasons.
1. *The source is quadratic in first derivatives.* Ricci ~ α∂f·∂f. Its perturbation is α∂f₀·∂δf, continuous, with non-smooth part |w|^ν. In (1.1) the matter terms are ∇_AT_{wB} and the trace-free part of ∇_wT_{AB}. Both contain at most one transversal derivative of δf (T_{AB} contains ∂_Af∂_Bf). So the source of α̲ is continuous. ∂_w²δf enters ∇_wT_{wA} and ∇_wT_{ww}, that is, only after one integration in β̲. So all curvature components stay continuous (non-smooth part |w|^ν or better) [PROVED at linear order, given the field expansion].
2. *The gravitational modes are fast.* Their rates are near 2 at small α ([Rep], CITED in TWIST.md), so ν > 1−2a₊, and their own branch is bounded.

**Does the loophole exist in vacuum?** Loophole 1 does not: α̲ is the second derivative of the field itself, and b enters at first order. **Loophole 2 does:** nothing excludes a vacuum vertex whose gravitational modes all have ν ≥ 1−2a₊−|j|/2, or with b = 0 below this rate. This is exactly the content of (S_C²).

---

## 6. Strongest theorem and first unproved line

**Strongest theorem.** Theorems 1 to 4 together: on a self-similar background with a₊ < 1 at the attracting generators and (E), a linear perturbation has a C² horizon if and only if its coefficients on all modes with b ≠ 0 and ν < 1−2a₊−|j|/2 vanish. If one such mode exists, bounded curvature at H is a nontrivial closed linear condition, so it is nowhere dense. (Unconditional on spherical backgrounds without drift, given (X₀); for Theorem 2, unconditional.)

> **First unproved line [OPEN].** *A smooth visible self-similar vacuum vertex with 2a₊+|j|/2 < 1 has b(Z) ≠ 0, or a smooth mode of rate ν < 1−2a₊−|j|/2 with b ≠ 0.*

It differs from the line in [M] in two points: the threshold contains the drift number j, and "b ≠ 0 for the functional" is no longer an obstacle, except through (E).

**What must be true for it.** A counterexample Z has b(Z) = 0 and a spectral gap: no smooth non-gauge mode below 1−2a₊−|j|/2 that reaches H. Two ways to exclude this:
1. *Background.* b(Z) = 0 is a tensor condition at the attractor, for a solution of a problem without free functions. Formally it is overdetermined [FORMAL]. Minkowski space satisfies it, so a proof must use that Z is not flat.
2. *Spectrum.* An upper bound for the lowest rate. For the echoing solution the lowest gravitational rates are 0.017 (polar) and 0.673 (axial); for flat space the bound fails. So a proof must connect nonzero curvature at scale one with a slow rate. I found no such inequality.

**Smallest useful next problems.** (a) (E) for scalar waves with drift, first on Minkowski space with K = scaling + boost. (b) The polar l = 2 coefficient on the echoing solution. (c) (NL) in spherical symmetry, where published stability results reach almost to H.

---

## 7. Prior work
*Searched on 30 December 2026:* six web searches; arXiv listing (one abstract query, 15 records); Zenodo (two queries; one record read); GitHub repositories (one query, 14 records); text search in a snapshot of [Rep]. Hexagon and Physics Commons: only one web search aimed at them, nothing found; my direct requests used guessed addresses and failed.

| source | relation | read |
|---|---|---|
| Martín-García–Gundlach, [gr-qc/0304070](https://arxiv.org/abs/gr-qc/0304070) | exponent ε at H for the echoing background, spherical only | passages |
| **[Rep], file N, 2.4–2.5** | **transport of the jump of α̲ (same equation as (1.1)); exponent 1/(2−f₊) of the background at H for constant f₊ and no area change.** This is the case ν = 0, j = 0 of (1.3) | passage |
| An–Wu, [2607.07134](https://arxiv.org/abs/2607.07134) | scalar field, no symmetry: C^{1,κ/(1−κ)+} inextendibility at H, by the background's own branch. Data are not smooth at N | first part, by automatic extraction |
| [2609.04723](https://arxiv.org/abs/2609.04723) | states that regularity of the inner Cauchy horizon in the vacuum case "remains open" | first part, same |
| Duffy–Nolan, [1108.1103](https://arxiv.org/abs/1108.1103); Nolan, [gr-qc/0608040](https://arxiv.org/abs/gr-qc/0608040), gr-qc/0210035, gr-qc/0603105 | dust: even modes diverge at H; Vaidya and scalar waves: finite. "Finite" is compatible with (1.3), which concerns derivatives. Dust is not covered here | abstracts, passages |
| Zenodo 24226610 | exterior of the echoing solution up to H; claims no regularity at H | description |
| Haber–Vasy; Hintz–Vasy at black-hole Cauchy horizons | conormal regularity and expansions at horizons; decay rate determines regularity | statements, not checked |

**Not found:** (1.3) with ν and drift, the Mellin formula (2.1), the value of b in Section 4. The search is limited. **No claim of novelty.**

## 8. Points for a second reader
1. (E): the weights of E in the drift case, and the claim that the smooth part of α̲ drops out of (1.2).
2. Theorem 3, step 1: the strip of convergence. With several zero-trace rates between −κ_N and the rate of interest, residues must be subtracted.
3. Theorem 3, step 3: geometric optics is uniform up to λ = ∞. I gave the scaling, not the full estimate.
4. Theorem 5: the use of [Bk] Theorem 4 for the C² functional; the localized L² curvature theorem at a contact point.
5. Section 5: the list of matter terms in the Bianchi equation for α̲.
6. Section 4: one code only for B. a₊ is confirmed by a published value; B is not.
