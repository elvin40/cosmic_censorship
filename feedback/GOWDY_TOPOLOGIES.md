# Gowdy data on S²×S¹, S³, lens spaces, and on tori with any lattice: the paper part (2026-12-31)

One author (AI). No second reader. No Lean file was changed. Script: `gowdy_topologies/check.py`, output `check.log`.
Marks: **PROVED** = argument written here, one reader. **CITED** = text opened, identifier given. **OUTLINE** = steps named, not written. **OPEN**.

**Link to WCC/SCC.** Strong cosmic censorship (SCC) concerns generic vacuum data on every closed 3-manifold. The machine-checked Gowdy cases of the repository live on T³ with a rectangular lattice. This file treats all other shapes that a Gowdy spacetime can have. The class still has two commuting Killing fields. Weak censorship (WCC) is not touched.

## 0. Result

| part | result | level |
|---|---|---|
| (A) S²×S¹, polarized | Theorem 1: no continuous extension through either singularity, for an open dense set of data | **PROVED**, given the inputs of 0.1 |
| (B) S³ and lens spaces, polarized | Theorem 1, the same | **PROVED**, given the inputs of 0.1 |
| (A), (B), two polarizations | Theorem 2: the same, if two bounds hold. The bound at the axes is not known for generic data | conditional; **OPEN** at the axes (Section 7) |
| (C) T³, any lattice, any constants g^a, ℓ | Theorem 3: the two T³ theorems hold without the restriction to rectangular lattices | **PROVED**, given the T³ theorems |

New facts used, all short:
1. **The two ends determine each other** (3.3). If U = p(θ) ln sin t + O(1) at t → 0, then the coefficient at t → π is −p(π−θ).
2. **The interval argument alone does not work at the axes.** All boundary points of a chart could lie over one axis. The capture lemma (Lemma 5) excludes this. It needs a bound on the light cones only in the wedge θ ≤ Kt, and the polarized solutions have it.
3. **At an axis the limit exponents are forced: flat Kasner, or (−1,2,2)/3.** The flat case occurs for an open set of data. So the axis cannot be removed by genericity.

**Implication:** for polarized Gowdy data the result no longer depends on the shape of space. **Verdict: good for this class, neutral for the conjecture without symmetry.**

### 0.1 Inputs that are not proved here
- [GLS] arXiv:1704.00353, Lemma 3.2: ∂⁺M ∪ ∂⁻M ≠ ∅ for each C⁰-extension (quoted through REVIEW_LEAN_GOWDY.md 4.3, Section 5).
- [Sb] Sbierski arXiv:2007.12049, boundary charts (quoted through REVIEW_SCC_CASES.md 1.2).
- [Lean] `Flrw.Gen.no_past_point` (LEAN_PERTURBED.md): no boundary point over a label with Kasner-like bounds.
- [C90] for the reduction of generic data to the form R = c sin t sin θ.

The expansions, the structure of the constraints, openness, and density are proved here. They do not rest on [CIM] or [IM].

### 0.2 A correction to the wording of the task
The constants g^a in the T³ metric are **not** the twist constants. The twist constants are c_a = ε_{αβγδ}X₁^αX₂^β∇^γX_a^δ. They vanish for every Gowdy spacetime by definition. If c_a ≠ 0, the spacetime is T²-symmetric and not Gowdy, and its behavior is different. **This file covers all g^a. It does not cover c_a ≠ 0.**

## 1. Sources

[C90] = P. T. Chruściel, Ann. Phys. (NY) 202 (1990) 100 (open scan on the author's page; read by optical character recognition, so I give the content of the statements and correct obvious recognition errors). [CIM] = Chruściel, Isenberg, Moncrief, Class. Quantum Grav. 7 (1990) 1671 (author copy). [R] = Ringström, Living Rev. Relativity 13 (2010) 2. [St] = Ståhl, gr-qc/0109011. [Ga] = Garfinkle, gr-qc/9906019. [BH1] = Beyer–Hennig, arXiv:1106.2377. [BH2] = arXiv:1401.0954. [CUS] = Cacciatori–Ursino, arXiv:2612.31023v1. [Ann] = Ringström, Ann. Math. 170 (2009) 1181. [IM] = Isenberg–Moncrief, Ann. Phys. 199 (1990) 84: **not opened**, used by [CIM] as [13].

### 1.1 Metric form
- [CIM] (1): "g = L²{e^{−2U}[e^{2A}(−dt²+dθ²)+R²dy²]+e^{2U}dx²}". "For an open dense subset [9] of the Σ³ = S³ or Σ³ = S²×S¹ solutions, we have R(θ,t) = sin θ sin t (with θ ∈ [0,π])."
- [C90] Proposition 5.1 (content): the set of generic U(1)×U(1) symmetric data on S²×S¹ or S³ is open and dense in a C^k topology on the set of all U(1)×U(1) symmetric data. *Generic* means: each null derivative of the orbit area has exactly one zero, and the zero is simple. Theorem 6.1 with Remark 1: genericity is "both necessary and sufficient" for the form R = λ sin T sin ψ; "Gowdy's claim [10] that this result holds under more general conditions is incorrect". Theorem 6.3: the maximal development contains (0,π)×Σ with ds² = e^{2B}(−dT²+dψ²)+λ_ab dx^a dx^b, det λ_ab = λ sin T sin ψ (normalization of the determinant as in [R] (3)). Remark there: one expects the boundaries T = 0, π "to contain" either curvature singularities, or Cauchy horizons, or both.
- [R] (3) gives the same form, and says that "it is not claimed that the coordinates … cover the entire MGHD".
- [R] 2.2.1: "In the case of S²×S¹, S³ and Lens space topology, the twist constants have to vanish due to the existence of the axes."

### 1.2 Asymptotics
| statement | class | source |
|---|---|---|
| U = ρ ln(sin t)+μ+O(sin²t \|ln sin t\|), A = ρ² ln(sin t)+α+…, with all θ-derivatives (S²×S¹) | **every** polarized solution | [CIM] (5a), (5b), from [IM] |
| X = λ ln(sin t)+ψ+…, B = ¼(λ²−1) ln(sin t)+…, X := 2U−ln(sin θ sin t)+ln tan(θ/2), B := A−U (S³) | every polarized solution | [CIM] (6a), (6b) |
| curvature: the exceptional set is {ρ ∈ {0,1}, ρ′ = ρ″ = 0} or {λ = ±1, λ′ = λ″ = 0}, for θ ∈ (0,π); "we are not (for brevity's sake) discussing what happens at the rotation axes" | polarized | [CIM], Step 2 |
| open dense set of data on T³, S³, S²×S¹ whose development "is inextendible"; differentiability: smooth extensions | polarized | [CIM], Theorem and Step 4 |
| axis: "k = ±2 there, and the velocity ν = 1−k must tend to −1 or 3 along the axis" | polarized | [St] 2.4.1 |
| families with four free functions for 0 < k < 1 near an axis; but these do not satisfy the constraints at the axis: "for regular asymptotically velocity dominated solutions of the full Einstein equations the asymptotic velocity must be −1 or 3 (k = ±2) at the axes" | two polarizations, constructed solutions | [St] Theorems 4.2 to 4.5 and Section 5 |
| the matching conditions in [St] are "ignored"; the assumption that they hold "is vacuous" | criticism of [St] | [BH1] 3.3.1 |
| behavior like T³ away from isolated points | S²×S¹, two polarizations, **numerical only** | [Ga] |
| away from the axes: local reduction to T³; residual set, C² inextendibility | S³, two polarizations | [CUS] Theorem 1.1, Lemmas 3.2, 5.1 (preprint) |

**There is no published theorem on the asymptotics of generic solutions with two polarizations at the axes.** I read [St]'s theorems as existence statements for reduced equations only.

### 1.3 Solutions that extend (controls)
- [BH1] Theorem 3.1: for S_\*\*, Q_\* ∈ C^∞(S²), rotationally symmetric, S_\*\*(0) = S_\*\*(π), there is a unique smooth Gowdy-symmetric generalized Taub–NUT solution on (0,π)×S³ with "R e^L = t²e^{S_\*\*(θ)}+O(t⁴), Q = cos θ+Q_\*(θ) sin²θ+O(t²)". It has a past Cauchy horizon at t = 0. "none of the solutions of Theorem 3.1 is polarized". [BH2]: a three-parameter exact family.
- [St] 2.4.2: the region of Kerr between the horizons is Gowdy on S²×S¹; the interior of Schwarzschild is polarized Gowdy, "ν → −1 at the horizon and ν → 3 at the curvature singularity".
- [CIM] Section 4: if the exceptional set contains an open interval, smooth extensions exist through that interval. For S³ polarized: "no extensions, Ricci flat or otherwise, which admit a compact Cauchy horizon".

### 1.4 Tori
- [R] (1), all T³ Gowdy: "g = e^{2B}(−dt²+dθ²)+ℓt n_ab(dx^a+g^a dθ)(dx^b+g^b dθ). Here t ∈ (0,∞), θ, x^a ∈ [0,2π] mod 2π, B and n_ab are functions of t and θ, ℓ > 0 is a constant, det n_ab = 1 and the g^a are constants." See [C90] (4.9), (4.12), Theorem 4.2.
- [C90] Theorem 4.2 (1): the other case, constant orbit area, is ℝ×T³ with the metric −dt²+g_ij dx^i dx^j, g_ij constant.
- [R] 2.3.2: "The values of the constants ℓ and g^a in Equation (1) are of no importance in practice."

### 1.5 Prior work on the statement (search result, not priority)
The C² or smooth form of Theorem 1 is [CIM]. The volume argument of [CUS] Lemma 3.2 excludes a constant angular endpoint, also at an axis, for **C²** extensions. For interior angles with ρ ∉ {0,1} the continuous form follows from hexagon:2612.08052 as in REVIEW_LEAN_GOWDY.md 6.4. An arXiv query (abstract "Gowdy" with censorship, extension, or inextendible; 9 records) and one web query gave no continuous-metric statement for S²×S¹ or S³. MathSciNet and zbMATH: not searched.

## 2. Setting for (A) and (B)

Σ = S²×S¹ or S³. M = (0,π)×Σ,
 **g = e^{2A−2U}(−dt²+dθ²)+e^{2U}dx²+R²e^{−2U}dy², R = sin t sin θ**, U, A functions of (t,θ), (2.1)
up to a constant factor. y has period 2π. Put f_± = f_θ ± f_t. The vacuum equations are
 (R U_t)_t = (R U_θ)_θ, A_±R_± = ½R_±±+R U_±². (2.2)
**Check (script, part 1):** with (2.2) all ten Ricci components vanish at a generic point (1e−15), and the two equations for A are compatible. This is the sign control for this file.

**S²×S¹.** x is the S¹ coordinate. ∂_y vanishes at both axes θ = 0, π. Regularity: U is a smooth function on S² for each t, and A = ln sin t at θ = 0 and at θ = π.

**S³.** ∂_y vanishes at θ = 0 and ∂_x at θ = π. Both have period 2π. Put 2U = P+ln R and P = X−ln tan(θ/2). Regularity: X is a smooth function on S². Then near θ = 0, 2U = X+ln sin t+ln(2cos²(θ/2)) is smooth, and the condition on A is the same as for S²×S¹ up to a constant. **So a neighborhood of θ = 0 has the form (2.1) with the regularity of S²×S¹.** At θ = π the same holds after the exchange x ↔ y, P → −P.

**Common equation.** ln tan(θ/2) is a static solution. So V = U (for S²×S¹) and V = X (for S³) both solve
 (1/sin t)(sin t V_t)_t = Δ_{S²}V, V rotationally symmetric and smooth on S². (2.3)

## 3. Asymptotics, constraints, and generic data

### 3.1 Expansion up to and including the axes (PROVED)
**Lemma 1.** *For each smooth solution of (2.3) there are smooth rotationally symmetric functions p, μ on S² with V = p ln sin t+μ+u, where u = O(t²|ln t|) in every C^k(S²) for t → 0, and (t∂_t)^i u has the same bound.*
*Proof.* Put dτ = −dt/sin t, so sin t = 1/cosh τ and V_ττ = sin²t ΔV. For t < π/2, E_k = ½∫_{S²}(|∇^kV_τ|²+sin²t|∇^{k+1}V|²) (with powers of Δ) satisfies E_k′ = −sin²t cos t ∫|∇^{k+1}V|² ≤ 0. So V_τ is bounded in every C^k, V = O(1+τ), and V_ττ = O((1+τ)e^{−2τ}) in every C^k. Integrate twice from τ = ∞. Finally τ = −ln sin t+ln(1+cos t). ∎

**Lemma 2.** *(V,V_t)|_{t=π/2} ↦ (p,μ) is an isomorphism of C^∞ spaces of rotationally symmetric functions on S².*
*Proof.* On the mode P_l(cos θ) the solution is aP_l(cos t)+bQ_l(cos t). Near t = 0, P_l(cos t) → 1 and Q_l(cos t) = −ln sin t+ln 2−H_l+o(1), H_l the harmonic number. So p_l = −b and μ_l = a+b(ln 2−H_l). The values and derivatives of P_l, Q_l at 0 are bounded by a power of l, and their Wronskian there is 1. So the map and its inverse are polynomially bounded in l. ∎

### 3.2 Constraints in terms of (p,μ) (PROVED)
R_− = sin(t−θ) and R_+ = sin(t+θ) vanish on θ = t and on θ = π−t. There ½R_±± = −1. So (2.2) has a smooth solution A only if (sin t U_−)² = 1 on θ = t and (sin t U_+)² = 1 on θ = π−t. By (2.2), sin t U_− is constant along θ = t. Its limit for t → 0 is −p(0), where p is the coefficient of ln sin t in U. In the same way the other condition is p(π) = ±1. Conversely, under these conditions the numerators in (2.2) vanish on the simple zeros of R_±, so A is smooth and even at the axes, and A_t = cot t at both axes. What remains is one number: the difference of the two axis values.

| | S²×S¹ (V = U, p = p) | S³ (V = X, p = λ, μ = ψ) |
|---|---|---|
| axes | p(0) = ±1, p(π) = ±1 | λ(0) ∈ {1,−3}, λ(π) ∈ {−1,3} |
| matching | F = ∫₀^π [2pμ′+(1−p²)cot θ]dθ = 0 | F₃ = ∫₀^π [½λψ′+((3−λ²)cos θ−2λ)/(4 sin θ)]dθ−½(ψ(0)+ψ(π)) = 0 |

For S³ use U = p ln sin t+… with p = (1+λ)/2 near θ = 0, and p = (1−λ)/2 near θ = π after the exchange.
*Derivation of F.* The defect ∫₀^πA_θdθ does not depend on t. With D = sin²θ−sin²t,
 A_θ = {sin θ cos θ+R[2U_θU_t sin θ cos t−(U_θ²+U_t²)cos θ sin t]}/D. (3.1)
For 2t ≤ θ ≤ π−2t insert Lemma 1. The terms sin θ cos θ(1−p²cos²t)/D are bounded by a constant, since 1−p² = O(sin²θ), and converge to (1−p²)cot θ. The cross term is 2pU_θ cos²t sin²θ/D → 2p(p′ ln sin t+μ′), and ∫2pp′ ln sin t dθ = ln sin t·[p²]₀^π = 0. The other terms and the regions θ ≤ 2t, θ ≥ π−2t (there A_θ = O(t|ln t|), by 3.4) contribute o(1). F₃ follows in the same way for B = A−U, with the axis values B(0) = ½(ln sin t−X(t,0)−ln 2) and B(π) = ½(ln sin t+X(t,π)−ln 2). ∎
**Check (script, parts 2 and 3):** for exact Legendre solutions the defect at t = 1.1, 0.6, 0.1 equals F within 1e−6; the same for F₃ with all four pairs (λ(0),λ(π)).

### 3.3 The two ends (PROVED)
**Lemma 3.** *Let V = p ln sin t+O(1) at t → 0. Then V = −p(π−θ) ln sin t+O(1) at t → π.*
*Proof.* P_l(−c) = (−1)^lP_l(c), Q_l(−c) = (−1)^{l+1}Q_l(c). So the coefficient at t → π of the mode l is (−1)^{l+1}p_l, and P_l(cos(π−θ)) = (−1)^lP_l(cos θ). ∎
Control: Schwarzschild interior, p = −1 at the singularity, +1 at the horizon.

### 3.4 Kasner exponents
In a slice direction with coefficient t^a (coordinate time) and lapse t^b:

| | lapse and θ | x | y |
|---|---|---|---|
| interior angle | p²−p | p | 1−p |
| axis, p = 1 | 0 | 1 | 0 (disk directions) |
| axis, p = −1 | 2 | −1 | 2 (disk directions) |

p = 1 at an axis: the limit is −dt²+dX²+dY²+t²dx², **flat** Kasner. p = −1: exponents (−1,2,2)/3. **The sign of p(0) is constant on connected sets of data. So flat axis limits occur for a nonempty open set.** Interior angles: flat exactly for p ∈ {0,1}.

**Bounds away from the axes (PROVED).** On a compact J ⊂ (0,π), (3.1) and A_t = R[(U_θ²+U_t²) sin θ cos t−2U_θU_t cos θ sin t]/D+(geometric term O(t)) give, with Lemma 1,
 |A−p² ln sin t| ≤ B, A−p² ln sin t Lipschitz in θ with constant k, uniformly for small t. (3.2)

**Bounds in the axis wedge (PROVED).** Let 0 ≤ θ ≤ Kt, p₀ = p(0) = ±1. Then
 U = p₀ ln t+μ(0)+O(t²|ln t|), U_θ = O(t|ln t|), A = ln sin t+O(t²|ln t|), A_θ = O(t|ln t|). (3.3)
*Proof.* p−p₀ and μ−μ(0) are O(θ²), so E = U−p₀ ln t−μ(0) satisfies |∂_t^i∂_θ^jE| ≤ Ct^{2−i−j}|ln t| for i+j ≤ 2. For U = p₀ ln t, R = tθ, p₀² = 1 one has A_+ = 1/t and A_− = −1/t exactly. The numerator N_− of A_− vanishes on θ = t. Its difference from the model numerator is O(t²|ln t|) and has first derivatives O(t|ln t|). So the quotient by R_− = −sin(θ−t) changes by O(t|ln t|). The same holds for A_+, whose denominator is ≥ ct. Thus A_θ = ½(A_++A_−) = O(t|ln t|). Integrate from the axis, where A = ln sin t. ∎ (Script: (A−ln sin t)/(t²|ln t|) at θ = 3t is 9.94 at t = 0.05 and 9.92 at t = 0.005.)

### 3.5 Generic data (PROVED)
𝒫(Σ) = polarized smooth data of the form (2.1) with the constraints, C^∞ topology. By 3.1 to 3.3 it is the set of pairs (p,μ) with the conditions of the table in 3.2 (times trivial constants). Let Z = {−1,0,1} for S²×S¹ and Z = {−1,1} for S³ (with λ in place of p). Z contains the exceptional values of **both** ends, by Lemma 3.
> **Lemma 4.** *Let 𝒪 be the set of data for which |p−c|+|p′|+|p″| > 0 on [0,π] for each c ∈ Z. 𝒪 is open and dense in 𝒫(Σ). For data in 𝒪, {p ∈ Z} has no interior point.*

*Proof.* Open: a positive minimum on a compact interval, stable in C². The last sentence is clear.
Dense: let η = sin²θ and p_s = p+sη. The axis values do not change. On (0,π), p_s = c means s = (c−p)/η. By Sard's theorem, for almost every s all zeros of p_s−c in (0,π) are simple, for each c ∈ Z. At an axis p_s″ = p″+2s ≠ 0 except for one value of s. So p_s satisfies the condition for almost every small s.
Now restore the matching condition. F is affine in μ, with linear part ℓ_p(μ) = ∫2pμ′ = [2pμ]₀^π−∫2p′μ. It is not zero, since p(0) = ±1. For S³ the linear part is [½λψ]₀^π−½∫λ′ψ−½(ψ(0)+ψ(π)). If it vanished for all ψ, then λ′ = 0, λ(π) = 1, a contradiction to λ(π) ∈ {−1,3}. Fix ν with ℓ_p(ν) ≠ 0. For small s, ℓ_{p_s}(ν) ≠ 0, and μ_s = μ−F(p_s,μ)ν/ℓ_{p_s}(ν) satisfies the condition and tends to μ. ∎

**All polarized data.** By [C90] Proposition 5.1 the canonical form holds for an open dense set of all U(1)×U(1) symmetric data. For the polarized subset I rely on the sentence of [CIM] in 1.1.

## 4. Extensions near a singular end

### 4.1 Setting
Let ι : M → M̃ be a C⁰-extension. As in REVIEW_LEAN_GOWDY.md Section 5 steps 1, 2 we may assume that M̃ is time oriented, and that ∂⁻M ≠ ∅ (otherwise reverse time). By [Sb] there is a chart around a point of ∂⁻M with values in a box 𝒱 ⊂ ℝ⁴, points (y⁰,ȳ), and a Lipschitz function f on a ball B ⊂ ℝ³, such that:
- g̃ is close to η, so each timelike curve in 𝒱 satisfies |Δȳ| ≤ 1.1|Δy⁰|; ∂_{y⁰} is future directed;
- W = {ȳ ∈ B, y⁰ > f(ȳ)} ⊂ ι(M), graph f ∩ ι(M) = ∅, and the Lipschitz constant of f is < 3.

Put φ = ι^{−1} : W → M, and t = time of φ. The slabs {a ≤ t ≤ b} ⊂ M, 0 < a ≤ b < π, are compact. So:
- **(a)** If z_j ∈ W, z_j → z ∈ 𝒱, and t(z_j) ∈ [a,b], then z ∈ W. (The limit is in ι(M) and is on or above the graph.)
- **(b)** On each vertical line, t is monotone and tends to 0 or to π at the graph. By reversal of t we may assume 0. The set of ȳ with limit 0 and the set with limit π are open, so the limit is 0 on all of B. By monotonicity t → 0 for every sequence in W that converges to a point of the graph.
- **(c)** φ is a homeomorphism onto an open set. If c is a curve in M with c([0,1]) ⊂ φ(W), then φ^{−1}∘c is its image in the chart.

**Angular end point.** |dθ/dt| ≤ 1 on causal curves of M. So on the vertical line over ȳ the limit Θ(ȳ) ∈ [0,π] of θ exists, and |θ−Θ(ȳ)| ≤ t. Θ is continuous: at the height h over the graph, θ and t are continuous in ȳ, so limsup|Θ(ȳ′)−Θ(ȳ)| ≤ 2t(f(ȳ)+h,ȳ), and h is arbitrary.

**The corner.** The (t,θ) block is conformally flat and its null rays are dθ/dt = ±1. So Θ(ȳ) = 0 if and only if the vertical line stays in θ ≤ t. If the interval Θ(B) contains more than one point, it contains interior angles. The case that must be excluded is Θ ≡ 0 or Θ ≡ π on B: the chart reaches only the corner. Volume does this for C² extensions ([CUS] Lemma 3.2). For continuous metrics I use the next lemma.

### 4.2 Capture
**Cone hypothesis (CH) at X′₀.** In M there are coordinates (t,X′,X″), X′ ∈ ℝ^m, X″ ∈ ℝ^{3−m} (X″ may be periodic, or the whole coordinate domain may be divided by isometries that preserve t), such that the metric does not depend on X″, and there are K, L, C, T > 0 such that for 0 < t < T, on the wedge |X′−X′₀| ≤ Kt:
1. each future timelike v has |v′| ≤ 1.1v⁰ and |v″| ≤ (C/t)v⁰;
2. if v is future timelike at (t,X′₁), then (v⁰,(1−ϑ)v̄) is future timelike at (t,X′₂) for each ϑ ∈ [0,1) with ϑ ≥ L t^{−1/2}|X′₁−X′₂|.

> **Lemma 5 (PROVED).** *Assume (CH). Let q ∈ graph f, a_k ∈ W, a_k → q, s_k = t(a_k), and |X′(a_k)−X′₀| ≤ k₁s_k with k₁+7 ≤ K. Let e_k ∈ ℝ^m, |e_k| ≤ 2s_k. For λ ∈ [0,1] let m_k(λ) ∈ M be the point φ(a_k) shifted by λe_k in X′. Then for large k, m_k(λ) ∈ φ(W) for all λ, and φ^{−1}(m_k(λ)) → q uniformly in λ.*

*Proof.* Let q = 0. Let r > 0 be small, so that the ball of radius 10r is in the box. The path S_k(λ) = φ^{−1}(m_k(λ)) starts at a_k. By (a) and (c) it exists as long as it stays in a compact part of the box. If the lemma is false for this r, then for a subsequence there is λ_k with |S_k(λ)| ≤ r on [0,λ_k] and |S_k(λ_k)| = r. We may assume S_k(λ_k) → z, |z| = r. Since t(S_k) = s_k → 0, z is on the graph.

*Claim 1: |z̄| ≤ −1.1z⁰.* Let 0 < v < r be small and P = (v,0̄) ∈ W, σ = t(P) < T. For large k the segment from a_k to P has slope ≤ 1/3 from the vertical. So it is timelike and stays in W. Its image in M, parametrized by t, is c_k(t) = (t,X_k+∫_{s_k}^t w), t ∈ [s_k,σ]. By (CH).1 it stays in the wedge with constant k₁+1.1. Let ϑ_k(t) = 3Ls_kt^{−1/2} and
 c_{k,λ}(t) = (t, X_k+λe_k+∫_{s_k}^t (1−λϑ_k)w).
The X′-distance of c_{k,λ}(t) and c_k(t) is ≤ λ(2s_k+3.3Ls_k∫₀^σu^{−1/2}du) ≤ 3λs_k for small σ. So by (CH).2 c_{k,λ} is timelike. Its end point differs from φ(P) by at most 3s_k in X′ and by at most
 ∫_{s_k}^σ 3Ls_ku^{−1/2}·(C/u)du ≤ 6LC s_k^{1/2} in X″. (4.1)
This tends to 0. **Here the weight t^{−1/2}|ΔX′| and the speed C/t are used; the speed itself is not integrable.** So for large k the end points are in φ(small ball around P).
Let Λ be the set of λ ∈ [0,λ_k] with c_{k,λ} ⊂ φ(W). 0 ∈ Λ, and Λ is open by compactness. Λ is closed: for λ ∈ Λ the image in the chart is a timelike curve from S_k(λ) to a point near P. So it stays in the ball of radius 6r. If λ_j → λ, each limit of points of these curves is in W by (a), because t ≥ s_k. So c_{k,λ} ⊂ φ(W). Hence λ_k ∈ Λ, and S_k(λ_k) is joined to a point near P by a future directed timelike curve in the box. For k → ∞: |z̄| ≤ 1.1(v−z⁰). Now v → 0.

*Claim 2: |z̄| ≤ 1.1z⁰.* Exchange the roles: start at S_k(λ_k) → z, use P′ = z+(v,0̄), and shift back by −λe_k. The path S_k stays in |·| ≤ r, and it ends at a_k → 0. The wedge constant is at most (k₁+2)+1.1+3 < K. The argument of Claim 1 gives |0−z̄| ≤ 1.1(v+z⁰−0). Now v → 0.

The two claims give z = 0, a contradiction. ∎

One can apply the lemma N times. So shifts of size 2Ns_k are allowed, if (CH) holds for all K.

### 4.3 (CH) holds for all polarized solutions, at all angles and at the axes (PROVED)
*Interior angle θ₀, m = 1, X′ = θ, X″ = (x,y).* The conformal metric is −dt²+dθ²+e^{4U−2A}dx²+e^{−2A}R²dy². By Lemma 1 and (3.2) the last two coefficients are t^{2(2p−p²)} and t^{2(1−p²)} up to bounded factors. The speeds are ≤ Ct^{(p−1)²−1} and ≤ Ct^{p²−1}, so ≤ C/t **for every real p**. The logarithms of the coefficients have θ-derivatives O(|ln t|) ≤ Lt^{−1/2}. ∎
*Axis θ = 0, m = 2, X′ = θ(cos y,sin y), X″ = x, X′₀ = 0.* The conformal metric is
 −dt²+|dX′|²+H(X′₁dX′₂−X′₂dX′₁)²/θ²+e^{4U−2A}dx², H = e^{−2A}sin²t sin²θ/θ²−1.
By (3.3), H = O(t²|ln t|), H_θ = O(t|ln t|), and H = 0 on the axis. So the third term is Lipschitz in X′ with constant Ct|ln t|. e^{4U−2A} = const·t^{4p₀−2}(1+O(t²|ln t|)), with logarithmic derivative O(t|ln t|). The speed in x is ≤ Ct^{1−2p₀} ≤ C/t. Both parts of (CH) follow, for every K. ∎ For S³ the axis θ = π is the same after x ↔ y.

### 4.4 The end point is not constant (PROVED)
> **Lemma 6.** *Assume (CH) with every K at each interior angle and at both axes. Then Θ(B′) contains a nonempty open interval for each ball B′ ⊂ B.*

*Proof.* Let ȳ₀ be the center of B′, θ_\* = Θ(ȳ₀), and a_k the points of the vertical line over ȳ₀ with t(a_k) = s_k → 0. So |θ(a_k)−θ_\*| ≤ s_k. If θ_\* is interior, shift θ by 4s_k. If θ_\* is an axis, shift X′ by 4s_k radially outward (any direction if X′ = 0). By Lemma 5 the result b_k is in W and b_k → q. So its base point b̄_k is in B′ for large k. In the interior case Θ(b̄_k) ≥ θ(b_k)−s_k = θ(a_k)+3s_k > θ_\*. In the axis case the distance of Θ(b̄_k) from the axis is ≥ 4s_k−s_k > 0. So Θ(b̄_k) ≠ θ_\*. Θ(B′) is connected. ∎

### 4.5 Exclusion of one good angle (PROVED, given `no_past_point`)
> **Lemma 7.** *Let θ₁ ∈ (0,π) with p(θ₁) ∉ {0,1}. Then θ₁ ∉ Θ(B).*

*Proof.* Let Θ(ȳ₁) = θ₁. By |θ−Θ| ≤ t and the continuity of Θ there is a smaller box 𝒱′ around q₁ = (f(ȳ₁),ȳ₁) in which W′ = W ∩ 𝒱′ is the part above the graph over a ball, and t < T′, |θ−θ₁| < ϱ on W′. W′ is contractible. So φ lifts to ψ : W′ → M₀ = {0 < t < T′, |θ−θ₁| < ϱ} × ℝ², an injective local isometry. By (a) the field `closed` of `ExtChart` holds. So (𝒱′,W′,ψ) is an `ExtChart` of M₀.
*`KasnerOn` on M₀ (small T′, ϱ).* Exponents relative to the lapse: 0 for θ, 2p−p² for x, 1−p² for y. Speeds t^{−a} with a > these numbers; a < 1 is possible since 1−(2p−p²) = (p−1)² > 0 and 1−(1−p²) = p² > 0. Cones: relative change O(|ln t||Δθ|), so any e < 1 with a_j+e ≤ 1 is allowed. Expanding direction: θ if 0 < p < 1 (exponent p²−p), x if p < 0 (exponent p), y if p > 1 (exponent 1−p). The bounds are (3.2) and Lemma 1.
*`PastPoint`.* t → 0 at q₁ by (b). On the vertical line the speeds are integrable, so (θ,x,y) converges, with limit angle θ₁.
This contradicts `Flrw.Gen.no_past_point`. ∎
**The substitution "t replaced by sin t" is not a problem**: `KasnerOn` uses only bounds, and sin t/t is smooth and positive. Alternatively ρ = sin t sin θ, z = cos t cos θ give the exact T³ form with areal time ρ in the region t < θ < π−t, since −dρ²+dz² = (sin²θ−sin²t)(−dt²+dθ²) ([CUS] (4)).

## 5. The theorem for S²×S¹, S³, and lens spaces

> **Theorem 1 (PROVED, given 0.1).** *Let Σ = S²×S¹ or S³, and let g be a smooth polarized vacuum Gowdy metric (2.1) on M = (0,π)×Σ. Let p (for S²×S¹) or λ (for S³) be the coefficient of ln sin t in U or X at t → 0.*
> *(i) If {p ∈ {0,1}} (or {λ = ±1}) has no interior point in (0,π), no C⁰-extension has a boundary point in ∂^±M at which t → 0.*
> *(ii) If {p ∈ {−1,0,1}} (or {λ = ±1}) has no interior point, (M,g) has no extension to a connected Hausdorff manifold with continuous Lorentzian metric. In particular (M,g) is the maximal globally hyperbolic development.*
> *(iii) The condition in (ii) holds for an open dense set of the polarized data of the form (2.1), C^∞ topology.*
> *The extension need not be symmetric or a solution.*

*Proof.* (i) By 4.3 and Lemma 6, Θ(B) contains an open interval. By hypothesis it contains θ₁ with p(θ₁) ∉ {0,1}. For S³ and interior θ, p = (1+λ)/2, so the exceptional values are λ = ±1. Lemma 7 gives a contradiction. (ii) At t → π apply (i) to the time-reversed solution, whose coefficient is −p(π−θ) by Lemma 3. A C⁰-extension has a boundary point in ∂⁺M ∪ ∂⁻M ([GLS]). By compactness of the slabs t → 0 or t → π there. **No statement on geodesic completeness is needed.** An inextendible globally hyperbolic development is maximal. (iii) Lemma 4. ∎

**Sharpness (CITED).** If p ≡ 0 or 1 on an open interval, [CIM] Section 4 gives smooth extensions through this interval at t = 0. If p ≡ −1 there, the same holds at t = π by Lemma 3. So for the metrics (2.1) the condition in (ii) is necessary and sufficient, given [CIM].

> **Corollary (lens spaces, PROVED).** *Theorem 1 holds for Σ = L(m,n).*

*Proof.* L(m,n) = S³/Γ, Γ finite cyclic, a subgroup of the isometry group ([C90], footnote 7). Γ acts as a subgroup of the torus of (x,y)-translations of S³, since the lifted torus action commutes with Γ and the action is unique up to equivalence. So each T²-symmetric datum on L(m,n) lifts to a T²-symmetric datum on S³. Conversely, every such datum on S³ is invariant under Γ. The data spaces and the open dense sets are the same.
Extensions: M/Γ has compact slabs, so 4.1 holds for M/Γ without change. (CH) permits division by isometries that preserve t: a neighborhood of an axis is a quotient of D²×ℝ by one rotation combined with a translation in x, and the curves c_{k,λ} are computed in D²×ℝ and projected. In Lemma 7 W′ is contractible, so the chart lifts to M₀. **So no extension of the covering space has to be constructed; only the chart is lifted.** ∎

**The same remark covers every quotient by isometries that preserve t and has compact slabs.** This is the general principle for (C).

## 6. (C) T³ with any lattice

### 6.1 Normal form of the covering space (PROVED)
Let g be [R] (1) with constants ℓ > 0, g^a. On the universal cover (0,∞)×ℝ³ put
 y^a = √ℓ (x^a+g^aθ). (6.1)
Then g = e^{2B}(−dt²+dθ²)+t n_ab(t,θ)dy^ady^b, which is [Ann] (1) with g^a = 0, ℓ = 1. B and n_ab have period 2π in θ. The deck group consists of the translations by
 Γ = ℤ(0,2π√ℓ,0) ⊕ ℤ(0,0,2π√ℓ) ⊕ ℤ(2π, 2π√ℓ g¹, 2π√ℓ g²). (6.2)
*Polarized case.* There are two orthogonal Killing fields, constant combinations of ∂_{y^a}. They need not have closed orbits. So there is a constant S ∈ GL(2,ℝ) with SᵀnS diagonal. Scale the columns so that det S = ±1. Then SᵀnS = diag(e^P,e^{−P}), and t, θ, B do not change. Put y = Sy′. This gives the form (G) of REVIEW_LEAN_GOWDY.md with Γ replaced by its image under diag(1,S^{−1}).
**In all cases:** the covering space is ((0,∞)×ℝ³, 𝔥) with 𝔥 as in the Lean files, the deck group is a lattice Γ ⊂ ℝ³ of rank 3, and each element of Γ has a θ-component in Λ₀ℤ. So Γ preserves 𝔥.
Conversely, (P,Q,λ), periodic in θ, together with any such Γ define a Gowdy metric on T³. The equations and the constraint ∫(P_τP_θ+e^{2P}Q_τQ_θ)dθ = 0 do not contain ℓ, g^a, S. So the space of data is a product, and a set defined by a condition on (P,Q,P_τ,Q_τ) is open and dense if and only if this holds in the rectangular case.

**Finite covers are not sufficient.** The tilted torus and the rectangular torus have the same universal cover. They have a common finite cover only if the lattices are commensurable; for example not if g¹ is irrational. So one must use the universal cover, and the extension of a quotient does not give an extension of the universal cover. The chart lifts, and this is enough.

### 6.2 Theorem
> **Theorem 3 (PROVED, given the T³ theorems named).** *Let g be a T³ Gowdy metric [R] (1), with any ℓ > 0, g^a, and any orientation of the polarization axes in the orbits.*
> *(i) Polarized, and {v ≠ ±1} dense: no C⁰-extension. (ii) (P,Q) ∈ Ringström's set 𝒢_c: no C⁰-extension. Both conditions define open dense sets in the respective spaces of T³ Gowdy data with orbit area not constant.*
> *Data with constant orbit area give the flat metrics −dt²+g_ij dx^idx^j on ℝ×T³. These are complete, so they have no C⁰-extension.*

*Proof.*
1. *t → 0.* Suppose q ∉ ι(M) is a limit of points with t → 0. The proof of `TorusChart.exists_lifted` uses four facts: (α) slabs [a,b]×T³ are compact; (β) dt ≠ 0 on timelike vectors; (γ) the map from a contractible part of the chart to ℝ×T³ lifts to ℝ×ℝ³, because ℝ³ → ℝ³/Γ is a covering map; (δ) two lifts differ by an element of Γ, which preserves 𝔥. All four hold for each lattice Γ. The result is an `ExtChart` of ((0,c)×ℝ³, 𝔥) with a boundary point at which t → 0. **From here the lattice does not occur**: `no_corner_of_dense` and `no_corner_of_wedge` are statements on charts of ((0,c)×ℝ³, 𝔥). They exclude the point under the same hypotheses on (P,Q,λ).
2. *Intermediate times.* Compact slabs, as in REVIEW_LEAN_GOWDY.md 4.2.
3. *t → ∞.* The rectangular quotient of ((0,∞)×ℝ³, 𝔥) is future geodesically complete ([Ann], Remark in 1.4, quoted in LEAN_GOWDY.md 1.4). Completeness passes to the universal cover and from there to the quotient by Γ. So ∂⁺M = ∅ by [GLS] Theorem 3.6.
4. Conclude as in REVIEW_LEAN_GOWDY.md Section 5. The flat case: completeness in both directions and [GLS]. ∎

If the orbit area decreases, reverse time ([C90], footnote on the three components of the data space).
**Remark (OUTLINE).** The local argument does not use that P and Q are periodic, only that slabs are compact. So it should also apply to T²-bundles over the circle with monodromy in SL(2,ℤ) ("locally U(1)×U(1)"). Asymptotics and completeness for these were not checked.

## 7. Two polarizations on S²×S¹ and S³

> **Theorem 2 (PROVED as a conditional statement).** *Let g be a vacuum Gowdy metric of the form 1.1 on (0,π)×Σ. Assume at each end:*
> *(H1) at each θ₀ ∈ (0,π) the bounds `LowAt` hold (`KasnerOn` in a strip around θ₀), or `WedgeAt` holds and θ₀ is isolated among such angles, with the speed bound C/t;*
> *(H2) at each axis (CH) holds for some K ≥ 10, with X′ the disk coordinates in which the metric is regular.*
> *Then g has no C⁰-extension.*

*Proof.* If Θ(ȳ₀) is an axis, two applications of Lemma 5, with k₁ = 1 and k₁ = 3 (so K ≥ 10), and the proof of Lemma 6 give an interior value in Θ(B). For an interior value apply the argument of `no_corner_of_wedge` (LEAN_GOWDY_NP.md Section 3) in a small box, in which θ is near this value. That argument is local. ∎

| hypothesis | status |
|---|---|
| (H1) | by finite propagation and the T³ form in (ρ,z), a consequence of Ringström's theorems if the local T³ comparison solutions are in 𝒢. [CUS] Section 4 carries out this comparison for C² purposes. *An open dense set of S³ or S²×S¹ data with (H1) at all interior angles is not proved*: angles can accumulate at the axes, and [CUS] obtain a dense G_δ only |
| (H2) | **not known for generic data. This is the failing line for the two-polarization case.** [CUS] Lemma 6.1 has a small-data estimate on an axis cap, with derivative growth t^{−Cε} and decay t^{3/4} of the spatial derivatives. If it holds, relative changes of the cones are ≤ t^{−Cε}\|ΔX′\|, which is stronger than (CH).2 for small ε. So (H2) is plausible for their open set (OUTLINE) |

By [St] and by the argument of 3.2, the limit velocity at an axis is 1 or 3 if it exists in the regular sense. If a neighborhood of the axis has velocity below 1, the axis is a spike. This is the reason that T³ results do not transfer to the axes.

## 8. The solutions that extend, and where the argument stops

| solution | Lemmas 5, 6 | the line that stops the proof |
|---|---|---|
| Taub–NUT, [BH1], [BH2], at t = 0 | no contradiction | **no good angle.** R e^L = t²e^S+O(t⁴) and R = R₀ sin t sin θ give e^L = O(t) at each interior θ, with t∂_tL → 1; Q converges and e^{2L}(t∂_tQ)² → 0. So the velocity is 1 on all of (0,π), all angles are flat Kasner labels, and (H1) fails at every θ |
| Schwarzschild interior, horizon end | the lemmas hold; Θ is not constant | p ≡ 1 at this end, so (i) has no angle θ₁. At the other end p ≡ −1 and the theorem applies. Correct: the singularity is not extendible, the horizon is |
| Kerr between the horizons | not checked | velocity 1 at all angles by [St] 2.4.2, both ends |
| polarized S³, compact Cauchy horizon | – | would need λ ≡ 1 or λ ≡ −1; impossible since λ(0) ∈ {1,−3} and λ(π) ∈ {−1,3}. This agrees with [CIM] and gives a short proof |

So the escape is always the same: **an open interval of angles whose limit is flat Kasner.** The axis alone never decides.

## 9. What the Lean run needs

### 9.1 Part (C): small
**`TorusChart` does not have to change.** It accepts any metric 𝔥′ on V n that is periodic under the standard lattice. Let 𝓛 : V 3 ≃L[ℝ] V 3 fix e₀ and the coordinate 0, and map `lat Λ k` onto Γ. Then a chart of an extension of the tilted torus is a `TorusChart Λ I (𝓛^*𝔥)`. What changes is the metric in the theorem and one lemma. In order:
1. `pullMet (𝓛) (𝔥) : Met n := fun z u v => 𝔥 (𝓛 z) (𝓛 u) (𝓛 v)`, for `𝓛` with `(𝓛 z) 0 = z 0`.
2. `ExtChart.linear : ExtChart (tslab n I) (pullMet 𝓛 𝔥) → ExtChart (tslab n I) 𝔥`, with ψ ↦ 𝓛 ∘ ψ. The fields U, g, W do not change. `isometry` is the chain rule; `closed` uses `𝓛.symm`.
3. Split `no_big_bang_point_torus_dense` and `no_big_bang_point_torus_wedge` after the call of `exists_lifted`. The rest uses only (E′, δ, h0U, h0W, ht, hax) and becomes `false_of_lifted_dense`, `false_of_lifted_wedge`. No proof changes.
4. `no_big_bang_point_lattice_dense`, `…_wedge`: hypotheses on 𝔥 (`K`, `hi`, `hD`, `hK`, or `K`, `hang`), `hper : ∀ k z, 𝔥 (z + 𝓛 (lat Λ k)) = 𝔥 z`, and `E : TorusChart Λ (Ioi 0) (pullMet 𝓛 𝔥)`. Proof: `exists_lifted` for `pullMet 𝓛 𝔥`, then 2, then 3. Its hypothesis `hs` follows, since 𝓛 preserves the condition w 0 = 0.
5. `gowdyLat ℓ g¹ g² S`: the matrix of (6.1), (6.2), and S. Show `(𝓛 (lat Λ k)) 1 = k 0 * Λ 0`; so `hper` follows from the periods of P, Q, λ.
6. Final theorems for `gowdy` and `gowdyτ`, with the hypotheses of the two present theorems. Control: 𝓛 = id gives the present theorems.
7. `TorusExtension.toTorusChart` (`ManifoldTorus.lean`) applies to `pullMet 𝓛 𝔥` as it is stated, if its hypotheses are only periodicity and the Lorentzian property. To be checked.

### 9.2 Parts (A), (B): new files
Definitions:
1. `RegionChart`: a chart of an extension of a space M with a time function, given by finitely many coordinate regions N_i ⊂ V 3, each with a metric 𝔥_i and a group of isometries that preserves the coordinate 0. Fields as in `TorusChart`: `U, g, cont, lorentz, W, φ, inj, lift, closed`. **Do not build S²×S¹ or S³ as manifolds in the first version.** Three regions are sufficient: disk×ℝ at θ = 0, (θ₋,θ₊)×ℝ², disk×ℝ at θ = π.
2. `WedgeCone 𝔥 m X₀ K T C L` (Prop): (CH) with (1) `|v′| ≤ 1.1 v0`, `|v″| ≤ (C/t) v0`; (2) the contraction with weight `L t^(-1/2)|ΔX′|`; (3) translation invariance in X″. `ConeBd` is diagonal and has one coordinate X′; for the axis one needs X′ ∈ ℝ² and a cross term.
3. `PolExpansionS2 U A p μ T C`: |U−p ln sin t−μ|, |U_θ−p′ ln sin t−μ′|, |t U_t−p t cot t| ≤ Ct²|ln t| on [0,π]; (2.2) for A_t, A_θ; `A t 0 = ln sin t`, `A t π = ln sin t`; p, μ even and C² at the axes; `p 0 ^ 2 = 1`, `p π ^ 2 = 1`. **For the wedge one also needs second derivatives of U in (t,θ).** One can avoid them: put (3.3) in place of its derivation, as `AxisBounds`: |A_θ|, |U_θ| ≤ Ct|ln t| for θ ≤ Kt. The derivation is then a paper step (3.4).
4. `PolExpansionS3`: the same with λ, ψ; near θ = 0 it reduces to 3 with p = (1+λ)/2, near θ = π with p = (1−λ)/2 and x ↔ y.

Lemmas:
1. `coneBd_interior`, `kasnerOn_interior`: Lemma 1 and (3.2) ⇒ `WedgeCone` (m = 1) for every real p, and `KasnerOn` for p ∉ {0,1}. The algebra is that of `kasnerNear_gowdy` with v = 1−2p: then (v²−1)/4 = p²−p, (1−v)/2 = p, (1+v)/2 = 1−p.
2. `wedgeCone_axis`: `AxisBounds` ⇒ `WedgeCone` (m = 2). Real analysis; the cross term H is the only new part.
3. `capture_wedgeCone`: Lemma 5. Models: `limit_unique`, `capture_theta`, `PerturbedFamily.lean`. **This is the main work.** The proof here uses two cone inclusions and a set Λ that is open and closed; compare with the existing proof before writing.
4. `exists_interior_angle`: Lemma 6, from 3 and the continuity of Θ (model: `exists_angle`).
5. `no_past_point`: used as it is, on M₀ ⊆ pos 3.
6. `no_boundary_point_polarized_S2S1`, `…_S3`: Theorem 1 (i) for one end; then the other end by reversal t ↦ π−t.
7. Optional: Lemma 3 as a hypothesis at first; its proof needs Legendre expansions.
8. Controls in Lean: U = ±ln tan(t/2) (Schwarzschild interior, p = ±1) satisfies all fields; the set of good angles is empty for p = 1.

Lens spaces need no extra lemma if the group in `RegionChart` is arbitrary.

## 10. Not checked, and limits
- [IM] not opened. [C90] read through character recognition; formulas (6.21) and Proposition 5.1 should be compared with the printed page.
- The statement that canonical data are dense **within the polarized class** is quoted from [CIM], not proved.
- [GLS], [Sb] are quoted through project reports. The Lipschitz constant of the boundary graph is taken < 3.
- The equality "Γ is a subgroup of the torus" for lens spaces uses the classification of T²-actions quoted in [C90].
- The numerical checks have no error bounds. They support 3.2 to 3.4; the proofs are above.
- Theorem 1 needs a second reader, first for Lemma 5 and for (3.3).
- Not covered: data with c_a ≠ 0; non-canonical orbit area (a closed set without interior point, by [C90]); generic data with two polarizations on S²×S¹ and S³.
