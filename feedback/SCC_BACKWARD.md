# Backward evolution as a method for strong cosmic censorship: general theorem, model boundaries, residual class

30 December 2026. One author (AI), no second reader.

Evidence levels: **PROVED** (argument here, given the cited theorems named in it); **CITED** (result of the named source; I say when I did not check it); **CONDITIONAL** (on a named statement); **HEURISTIC**; **OPEN**.
[Weak] = `SCC_WEAKFORM.md`, [Den] = `SCC_DENSITY.md`, [Red] = `FULL_SCC_REDUCTION.md`, [Astra n] = section n of `../astra/`, [Rep] = github.com/SRestia/strong-cosmic-censorship (snapshot of 30 December 2026). Script and log: `scc_backward/check.py`, `scc_backward/check.log`.

## 0. Result in short

1. **General backward theorem (Theorem 1, PROVED).** The gain is θ²ν/r. The worst-case loss is Λ_s = exp∫a_s dt, where a_s is computed from the deformation tensor and the curvature of the foliation with s derivatives. If gain beats loss, the weak form (W) holds at the datum. An approximate solution of high order removes the worst-case loss. Then only the backward size of the *chosen* perturbation counts.
2. **Model boundaries (Section 2).** The method works, or is not needed, at every Kasner datum on T³, at Schwarzschild, at Taub–NUT, at the flat quotient, and at the extendible data near Kasner (2,−1,2)/3 on the seeds that reach the horizon. For subextremal Kerr it stays conditional. It fails for extremal horizons (HEURISTIC) and for conical naked singularities.
3. **Why it fails at a conical vertex (Theorem 3, PROVED for the geometric-optics gain).** If the sections of the horizon shrink with the distance r from the vertex, the blueshift is bounded on all generators outside a set of small measure, and the gain of a packet made at scale r is ≤ Cθ²r → 0. This uses only focusing. [Rep] already contains the key inequality.
4. **Residual statement R (Section 4).** Strong censorship (class X) holds **if and only if** no open set of data has all of the listed properties. This is an exact reformulation with proved restrictions added. It is not a solution.
5. **R is OPEN.** First failing line: Section 4.4. Energy conditions, focusing, and blueshift alone cannot prove R (evidence: a fluid model, Section 4.3).
6. **Large overlap with [Rep]**, found by a text search during this work. See Section 6. I claim no priority for any part.

---

## 1. General backward theorem

### 1.1 Setting
d₀ ∈ 𝒟(Σ) smooth vacuum data with development (M, g). Σ_t, t ∈ (0,1], is a smooth foliation of a part of M by Cauchy surfaces, Σ₁ = Σ, and t → 0 is the direction of the boundary. If Σ is not compact, all Σ_t agree with Σ outside a compact set that can depend on t. Notation:
- n = lapse, T = unit normal, π = 𝓛_T g (it contains the second fundamental form and ∇log n), e = g+2T♭⊗T♭ (positive definite, used for all norms), D = connection of g;
- ρ(t) ∈ (0,1], ρ(1) = 1: a length scale chosen by the user, for example ρ = t;
- r_j = ρ(t_j) for times t_j → 0.

For s ≥ 5 define the number

 **a_s(t) = C_s [ sup_{Σ_t} n·ρ⁻¹(1+β_s) + |ρ′|/ρ ], β_s = Σ_{i≤s} ( ρ^{i+1}|D^iπ| + ρ^{i+2}|D^iRm| ),** (1.1)
 **Λ_s(t) = exp ∫_t^1 a_s(t′)dt′.** (1.2)

C_s depends on s and on the Sobolev constant S below. Λ_s is the *worst-case loss*. Energy of a symmetric tensor h on Σ_t:

 E_s(h;t)² = Σ_{i≤s} ρ^{2i−3} ∫_{Σ_t}|D^ih|² dvol (time derivatives included). (1.3)

It is dimensionless, and h of relative size θ at length scale ρ in a region of size ρ has E_s ≈ θ.

**(H1)** sup_{Σ_t} ρ^i|D^ih| ≤ S·E_s(h;t) for i ≤ s−2, with S independent of t. (Bounded geometry at scale ρ, no collapse at that scale.)

### 1.2 The theorem
**(H2) Approximate solutions.** For each j there is a smooth metric ĝ_j on the slab [t_j,1]×Σ. (1.1) and (H1) hold for ĝ_j with constants independent of j. Put F_j = Ric(ĝ_j). There are *exact* vacuum data on Σ_{t_j} whose difference e_j from the data of ĝ_j has size |e_j| in the norm (1.3). For noncompact Σ the difference has compact support, and F_j has compact support.

**(H3) Loss.** For every s: Λ_s(t_j)·( |e_j| + ∫_{t_j}^1 f_{s}(t)dt ) → 0, with f_s = sup n·Σ_{i<s}ρ^{i−1/2}‖D^iF_j‖_{L²(Σ_t)}. And the data of ĝ_j on Σ tend to d₀ in every C^k.

**(H4) Gain.** Let g′_j be the exact solution. There are ν_j ≥ 1, θ_j > 0, and a set G_j of phase points on Σ_{t_j} such that along each geodesic of g′_j through G_j there is a segment of proper length a r_j/ν_j with
 R_AB = θ_jν_j²r_j⁻²(q(y)+err), |q(0)| ≥ c, |q(y)−q(0)|, |err| ≤ c/4, y = ν_js/r_j ∈ [0,a],
in a fixed parallel 2-plane. The part of a seed ball O whose g′_j-geodesics pass through G_j has measure ≥ ημ(O). And **θ_j²ν_j/r_j → ∞**.

> **Theorem 1 (PROVED).** *(H1)–(H4) imply (W at d₀) for O and every K.*

*Proof.*
1. *Gauge.* Look for g′ = ĝ+h in harmonic gauge relative to ĝ: V^c = g′^{ab}(Γ′−Γ̂)^c_{ab} = 0. The reduced equations are
 g′^{ab}D_aD_bh = 2F + Rm∗h + Dh∗Dh (coefficients smooth in h, |h| ≤ 1/10). (1.4)
 The exact data on Σ_{t_j} give h and D_Th for the spatial components. Put zero for the remaining components of h and fix their T-derivative by V = 0. The constraints then give DV = 0, and V solves a linear homogeneous wave equation. So V = 0, and g′ is vacuum. Initially E_s ≤ C|e_j|.
2. *Energy.* Commute (1.4) with D^i, i ≤ s−1. The commutators are D^aRm∗D^bh with a+b = i, and D^ah∗D^bh with a+b = i+2, 1 ≤ b ≤ i+1. For s ≥ 5 one factor always has at most s−2 derivatives, so (H1) applies. Use the multiplier T. The multiplier and the norm e cost |π|. Each factor ρ is balanced by scaling. The result, as long as E_s ≤ c₀, is
 |dE_s/dt| ≤ ½a_s(E_s+E_s²)+C f_s.
3. *Comparison.* While E_s ≤ c₀ ≤ 1 this is linear: E_s(t) ≤ CΛ_s(t_j)(|e_j|+∫f_s). By (H3) the right side is < c₀/2 for large j. So the bootstrap closes and the solution exists on [t_j,1]. For noncompact Σ, h has compact support by finite speed.
4. *Return to Σ.* The data of g′_j on Σ differ from those of ĝ_j by o(1) in H^{s}×H^{s−1}, so in C^{s−2}×C^{s−3}. The slab is globally hyperbolic for g′_j, with Σ and Σ_{t_j} as Cauchy surfaces. So the maximal development of the data on Σ contains the one of the exact data on Σ_{t_j}. Hence d_j → d₀ in every C^k along a diagonal sequence.
5. *Gain.* [Weak], Theorem 3: ℐ ≥ c′θ_j²ν_j/r_j with c′ = c²a³/48. ∎

*Remarks.*
- The nonlinear terms cost no additional exponent. In (1.4) they are quadratic, and the linear loss already controls the bootstrap.
- (W) fixes the neighborhood first, so s is fixed. The sequence t_j can depend on s.
- Constraints: on a closed Σ with constant mean curvature slices, use the conformal method, as in [Weak] Theorem 4. On a fixed slice without Killing initial data, the linearized constraint map is onto, but the constant depends on the slice. It must be included in |e_j|. *Compact support in an almost flat region is not free*: exactly flat data outside a ball force the inside to be flat (positive mass). So a term of size θ² must be allowed to leave the ball.

### 1.3 Two consequences
**Corollary 1 (no approximate solution; PROVED).** Take ĝ_j = g, |e_j| = θ_j. The condition is
 **ν_j / ( r_j Λ_s(t_j)² ) → ∞ for every s.** (1.5)
With ρ = t, n ≤ C, β_s ≤ B_s one gets Λ_s = t^{−C_s(1+B_s)}. The exponent grows with s and is not sharp. So (1.5) decides only when ν grows faster than every power of 1/t.

**Corollary 2 (directional loss; PROVED).** Suppose that log Λ_s(t_j) ≤ C_s log(ν_j/r_j), and that for each N there are approximate solutions ĝ_j = g+θ_jh₁+…+θ_j^Nh_N with |e_j|+∫f_s ≤ θ_j^{N+1}(ν_j/r_j)^{ε} for each ε > 0 and large j. Let m_{j,k} be the C^k size at Σ of the terms divided by θ_j. Then (W at d₀) holds if (H4) holds for some θ_j with
 **θ_jm_{j,k} → 0 for all k, θ_j²ν_j/r_j → ∞, θ_j ≤ (ν_j/r_j)^{−δ}, δ > 0.** (1.6)
*Proof.* θ^{N+1}(ν/r)^{C_s+ε} → 0 for N > (C_s+ε)/δ. Use Theorem 1. ∎

So power-law losses in the estimate are harmless. The intrinsic condition is the size of the *chosen* perturbation: sup_j ν_j/(r_jm_{j,k}²) = ∞ for every k. With only the first-order term and m bounded, the quadratic remainder needs θ²Λ → 0, that is, ν/(rΛ) → ∞. This is half of the exponent in (1.5).

**Corollary 3 (necessary condition if D fails; PROVED).** *Let U, O, K be such that J_d ≤ K on more than (1−η)μ(O) of O for all d ∈ U. Then for every d ∈ U and all families with (H1)–(H3) and the first part of (H4): lim sup θ_j²ν_j/r_j ≤ K/c′.* (Otherwise d_j ∈ U with ℐ > K on a fraction η.)

---

## 2. Model boundaries

### 2.1 A test that does not depend on the boost
**Proposition 2 (PROVED given [Astra 49]).** *Let ξ be a timelike geodesic with T < ∞. Suppose that for one sequence s_j → T and scales r_j → 0 the metrics r_j⁻²g, in charts of fixed size around ξ(s_j), converge in C² to a Kasner metric with three distinct exponents. Then ℐ = ∞, with no bound on the boost ν_j of ξ in the chart.*

*Proof.* Use y = ν_js/r_j ∈ [0,a]. For a subsequence the curves converge to a timelike geodesic (bounded ν_j) or to a null geodesic. Transport a fixed parallel pair (E_A), bounded in the chart, as in [Weak] Theorem 4, step 5. The tidal matrix is ν_j²r_j⁻²(q(y)+o(1)) with q continuous. q is not identically zero on [0,a]: in the timelike case because the electric part of a nonflat Kasner metric does not vanish for any observer ([Red] 3.5), in the null case by [Astra 49], because a direction with zero transverse tidal field cannot be constant along the geodesic. So the distance of ∫q dy from the constants in L²(0,a) is δ > 0, and ℐ ≥ (r_j/ν_j)(ν_j/r_j)²(δ²−o(1)) = cν_j/r_j → ∞. ∎

For the exponents (−1,2,2)/3 the same holds if the limiting direction is not the axis with exponent −1/3.

### 2.2 Kasner
Exponents p₁ ≤ p₂ ≤ p₃, Σp = Σp² = 1, r = t, comoving momenta c_i ≠ 0, so ν ≈ |c₃|t^{−p₃}.

**(a) Nonflat triples: no perturbation is needed (PROVED).** ℐ_{d₀} = ∞ for almost every seed, by Proposition 2. (For (−1,2,2)/3 the limiting direction lies in the plane of the two equal exponents.) The rate is ℐ(t) ~ t^{−1−p₃}. Numerical check for five triples: agreement to 10⁻³.

**(b) Flat triple (0,0,1) (PROVED).** Here ℐ_{d₀} = 0 on the horizon seeds. Kasner data with exponents close to (0,0,1), distinct and nonflat, are exact solutions, converge to d₀ in C^∞, and have ℐ = ∞ almost everywhere. So (W at d₀) holds, with θ = the change of the exponents and loss m = O(1).

**(c) Gain against loss.**

| perturbation (fixed comoving profile) | relative size toward t = 0 | backward loss |
|---|---|---|
| diagonal, homogeneous (change of exponents) | 1, log t | O(1+\|log t_j\|) |
| off-diagonal, homogeneous | t^{±(p_a−p_b)} | worst case t_j^{−(p₃−p₁)} |
| twist that starts a Bianchi II transition | t^{2p₁}, grows if p₁ < 0 | none (it decays backward) |

- *Directional condition (1.6), diagonal perturbation:* gain θ²t_j^{−1−p₃}, loss O(log). **It holds for all triples.**
- *Worst-case condition (1.5) with the homogeneous loss:* θ = o(t^{p₃−p₁}) gives the requirement p₃−2p₁ < 1. **It fails for all triples** (p₃−2p₁ ≥ 1, with equality only for the flat triple).
- *First-order term with quadratic remainder:* the requirement is p₁ > −1. It holds for all triples (p₁ ≥ −1/3).

The first two table rows are exact. Inhomogeneous perturbations have the same rates at leading order (HEURISTIC). *Meaning:* the choice of the perturbation decides, and not the triple.

**(d) Comparison with [Astra].** [Astra 54, 56] exclude continuous extensions for generic Gowdy data and for special families. [Astra 60] shows extendible smooth data in every neighborhood of the triple (2,−1,2)/3. There is no conflict: (W at d₀) asks for one nearby datum with large ℐ, and d₀ itself has ℐ = ∞.

**Proposition 3 (the extendible data of [Astra 60] satisfy (W) on the horizon seeds; PROVED).** *Let d_b be such a datum and O a seed ball whose geodesics leave through the horizon piece in the patch. Then every neighborhood of d_b contains data with ℐ = ∞ on almost all of O.*

*Proof.* The construction in [Astra 60.1] has two constants C, D with K = ±(CD−F²/4)^{1/2}. The horizon belongs to C = D = 1. Take D = 1+δ in the whole construction, and adjust the constant pairs of the other two arcs. The constraints still hold, and the data converge to d_b as δ → 0. In the patch F is constant, so the metric is of Bianchi type II. With time τ (dt = abc dτ) the sums (log a_θ+log a_x)′ = D and (log a_y+log a_x)′ = C are constant, and (log a_x)″ < 0. Toward the end (log a_x)′ → +(CD)^{1/2}. So the limit exponents are proportional to (D−√(CD), C−√(CD), √(CD)). They are distinct and nonflat if and only if C ≠ D. The light travel time in θ stays finite, ∫a_ya_x dτ = ∫e^{Cτ}dτ, as for δ = 0. So the seeds of O (after removing a small set) stay in the patch and reach the end. Apply Proposition 2. ∎

(I re-derived the two sums from the constraint formulas in [Astra 60.1] and checked the limit numerically. The sign and labeling conventions there can exchange C and D. The conclusion is symmetric.)

### 2.3 Table for all models

| boundary | ℐ at d₀ | gain | loss | verdict for the method | level |
|---|---|---|---|---|---|
| Kasner, nonflat | ∞ | not needed | – | (W) holds | PROVED |
| Kasner, flat (Misner×T²) | 0 | θ²/t² | O(1) | works | PROVED |
| compact flat quotient | 0 | ε²\|p\|/t² | t^{+α} (a gain) | works | PROVED given Andersson–Moncrief, [Weak] |
| Schwarzschild, r = 0 | ∞ (limit (−1,2,2)/3) | not needed | – | (W) holds for seeds that end at r = 0 | PROVED by 2.1 |
| Taub–NUT on S³ | finite | nearby left-invariant non-Taub data have ℐ = ∞ | O(1) | works | PROVED given that non-Taub Bianchi IX orbits have a limit point with distinct Kasner exponents (Ringström) and uniform local charts; cf. [Astra 69] |
| other compact horizons, κ ≠ 0 | finite | log-type modes, θ²/s | O(1) expected | expected to work; not needed for censorship: a Killing field exists (2006.08934 with 1809.02580), so the data are non-generic | (W): HEURISTIC; non-generic: CITED |
| Kerr, subextremal, two ends | finite | v^{−2m}e^{κ₋v} | see below | works if (K-a), (K-b) of [Weak] hold | CONDITIONAL |
| extremal Kerr | finite | polynomial | polynomial, larger for large k | fails | HEURISTIC, [Weak] 3.5 |
| weak null, shear ∉ L² | ∞ | not needed | – | (W) holds | PROVED for plane waves ([Den] 4); expected in general |
| weak null, shear ∈ L² | finite | depends on the source of the horizon | – | not decided | OPEN |
| conical naked singularity, RSR type | see 2.4 | ≤ Cθ²r | ≥ 1 | **fails** | see 2.4 |

**Kerr, detail.** A *general* late perturbation evolved backward grows along the event horizon like e^{(s−1/2)κ₊v} at order s, because the redshift becomes a blueshift (HEURISTIC, by the usual commutation with the horizon field). The gain has rate κ₋ with κ₋/κ₊ = (r₊²+a²)/(r₋²+a²): 398, 13.9, 2.55, 1.33 for a/M = 0.1, 0.5, 0.9, 0.99. So the worst-case condition (1.5) needs (2s−1)κ₊ < κ₋ and fails for large s, for every a ≠ 0. This is the reason why scattering constructions from late times prescribe exponentially decaying data. The method must use a pulse that has nothing on the event horizon. Then the loss is polynomial, and (1.6) holds at the level of exponents.

### 2.4 Self-similar naked singularities
Let the horizon ℋ start at a vertex O and let r be the distance scale from O.
- *Geodesics that hit O.* They form a null set of seeds if the phase volume of the region at scale r tends to 0. This is so for a point-like vertex with bounded velocities. So only ℋ minus O matters.
- *Gain on ℋ.* A perturbation of relative size θ at scale r near O reaches ℋ at distance 1 with ℐ ≤ Cθ²r, outside a small set of generators (Theorem 3 below). Since θ ≤ 1, the gain tends to 0. In Minkowski space the value is exactly of order θ²r.
- *Loss.* A perturbation at scale r that is not a growing mode costs a positive power of 1/r in C^k for large k.
- So the backward method fails for every k ≥ 1, at the level of geometric optics. A growing mode does not change this while θ ≤ 1. It acts in another way: at θ ≈ 1 the vertex itself changes, and with it the end of all geodesics that cross ℋ.
- *The Rodnianski–Shlapentokh-Rothman solutions* (arXiv:1912.08478, 2204.09891) are only C^{1,s} across the past cone. They are not in 𝒟, and not in 𝒟_k for k ≥ 4. They are not a test case for smooth data. Their rates are close to the flat ones.

---

## 3. The residual class

### 3.1 What focusing gives
Let ℋ be a C² null hypersurface in the boundary of M in a C² extension. Vacuum holds on ℋ by continuity. On a generator with affine parameter λ let 𝒟(λ) = (area density)^{1/2} and θ = 2𝒟′/𝒟. Then 𝒟″ = −½|σ|²𝒟 ≤ 0.

For unit observers u along the generator let k = −g(∂_λ,u). A wave with phase constant on ℋ-parallel cones has frequency proportional to k. **ν(p→q) = k_q/k_p** is the blueshift from p to a later point q. Let ϑ_p = θ_p/k_p be the expansion measured by u at p.

**Theorem 2 (PROVED; each item is short, see Section 6 for [Rep]).**
1. *If the generator through q is past complete, then θ ≤ 0 along it.*
2. *If θ(q) > 0, the generator is past incomplete with affine length ≤ 2/θ(q). It is not contained in a compact set of the extension.*
3. *If θ(q) > 0, then for each earlier p: ν(p→q) ≤ 𝒟_pϑ_p/(𝒟_qϑ_q).*

*Proof.* 1. 𝒟 is concave and positive on (−∞,0]. If 𝒟′(0) > 0, concavity gives 𝒟(λ) ≤ 𝒟(0)+𝒟′(0)λ < 0 for large −λ. 2. The same inequality gives the length. A generator of a future Cauchy horizon that is past imprisoned in a compact set is past complete (Hawking–Ellis, Lemma 8.5.5; arXiv:2612.42649 for C^{1,1} metrics, abstract read). 3. 𝒟′_p ≥ 𝒟′_q means 𝒟_pk_pϑ_p ≥ 𝒟_qk_qϑ_q. ∎

*Meaning.* Unbounded blueshift from places with bounded ϑ𝒟 forces θ ≤ 0 on the horizon. Kerr, Misner, and Taub–NUT have θ = 0. An expanding piece of horizon comes from a singular vertex, and there the blueshift is bounded by a computable number.

### 3.2 Conical vertices
**(C)** ℋ has compact sections S_r, r ∈ (0,1], with S_r → O. With observers adapted to the scale: area(S_r) ≤ C r², and ϑ ≤ C/r on S_r. (Automatic for a homothetic or discretely self-similar horizon with a C² regular period.)

**Theorem 3 (PROVED).** *Assume (C). For each ε > 0 there are r₀(ε) and C(ε), such that for each r < r₀ all generators outside a set of measure ε in S₁ satisfy ν(S_r→S₁) ≤ C(ε), and a packet of relative size θ and wavelength r at S_r has geometric-optics tidal integral at S₁*
 **ℐ ≤ C(ε)θ²r.**

*Proof.* Normalize 𝒟 = 1 on S₁. Since ∫_{S₁}𝒟_r² = area(S_r) ≤ Cr², one has 𝒟_r ≤ C_εr outside a set of measure ε/3. By Fatou, lim inf_{r→0}𝒟_r = 0 for almost every generator. So 𝒟′ > 0 at some point p₀ of it. Choose r₀ and c > 0 such that, outside a set of measure ε/3, 𝒟ϑ ≥ c at a point p₀ on a section S_{r′}, r′ ≥ r₀. Theorem 2(3) from S_r to p₀: ν ≤ C𝒟_r/(rc) ≤ C′_ε. From p₀ to S₁ the blueshift and the area ratio are bounded by a constant, outside a set of measure ε/3. In geometric optics the amplitude times 𝒟 is constant. So the amplitude at S₁ is a ≤ Cθ𝒟_r ≤ C_εθr. The frequency there is ω ≤ C_ε/r. A packet of a few wavelengths gives ℐ ≈ a²ω ≤ C(ε)θ²r. ∎

So at a conical vertex:
- no 1% of a *fixed* seed ball can be reached with large ℐ by packets of scale r → 0;
- packets of a fixed wavelength give a fixed finite value ~θ²;
- (1.6) fails for every choice of m ≥ 1.

The theorem concerns geometric optics. For the full linearized equations [Rep] states a related bound (at most logarithmic growth of the transversal derivative on almost every generator, under additional bounds). I did not check that proof.

### 3.3 Definition of the residual class
**Definition.** *Let d ∈ 𝒟 and O a seed ball on which J_d < ∞ on a set of positive measure. The pair (d,O) is residual if for some k: sup over all families with (H1)–(H3) and the first part of (H4) of lim sup θ_j²ν_j/r_j is finite, where closeness on Σ is taken in C^k, and the constants c and a in (H4) are fixed.*

By Theorem 1, a non-residual pair satisfies (W at d) for O. By Corollary 3, every pair in an open set that violates (W) is residual, with one k and one bound.

**For C² extensions**, Theorem 2 gives these possible residual pieces of null boundary:

| type | description | what is known |
|---|---|---|
| (V) | past-incomplete generators, from a singular vertex or edge. This is automatic if θ > 0 somewhere (Theorem 2(2)) | bounded blueshift if conical (Theorem 3). Edges whose sections do not shrink are not covered |
| (P) | past-complete generators, θ ≤ 0, slow or no blueshift | imprisoned generators: θ = σ = 0 almost everywhere ([Rep], G, Prop. 5; area argument, checked by me). Compact and nondegenerate: Killing field, non-generic (CITED). Compact and degenerate: surface gravity can be normalized to zero (arXiv:2506.20004, abstract read); I found no proof of non-genericity in the refereed literature |
| (S) | spacelike contact, no generators | [Red], Theorem 4: excluded in C⁰∩W^{3,2}; open in class X |

In class X with less regularity, the generators and θ are not defined. So the table is a guide there, and not a classification.

### 3.4 Restrictions on self-similar vertices
1. **No solution near flat space (PROVED).** *A smooth (discretely) self-similar vacuum metric whose data on a slice through the past cone of O, extended slightly outside, are close to flat data in H⁴×H³ is flat.* Proof: by Cauchy stability O is a regular point. So the curvature is bounded near O. But |Rm| scales like (distance)⁻² along the homothety. So Rm = 0. ∎ (Also in [Rep], N, (6a).)
2. **No aligned solution (CITED, proof read in [Astra 44.4]).** If the homothety field is timelike inside the past cone and tangent to its null generators, and the metric is C³ up to the cone, the region is flat.
3. **Extension across ℋ is not overdetermined at the linear level (PROVED for scalar waves).** For self-similar waves of degree 0 on Minkowski space, φ = F(x)Y_l, x = t/r: (1−x²)F″+l(l+1)F = 0. The solution that is smooth at the past cone, F = (1−x²)P_l′(x), is a polynomial. So it is *automatically* smooth at the future cone. The obstruction is only at the center: this F is singular there. Consequence: **the regularity of the extension across ℋ gives no condition of its own in this model.** The conditions come from the center and the past cone. So an argument of the type "the extension satisfies one equation too many at ℋ" has no support here.
4. **Unique continuation.** Alexakis–Ionescu–Klainerman rigidity extends a Killing field from a horizon with θ = σ = 0. For type (V) with shear or expansion there is no candidate field, except the homothety itself. A generic perturbation does not keep the homothety. I found no usable statement.

---

## 4. Assembly

### 4.1 Statement R
> **R.** *There are no nonempty open U ⊂ 𝒟(Σ), seed ball O, and K < ∞ with all of these properties:*
> (R1) J_d ≤ K on at least (1−η)μ(O) of O, for **every** d ∈ U;
> (R2) the set of d ∈ U that have a future class-X extension, which at least (1−η)μ(O) of the seeds in O reach with ℐ ≤ K, is nonmeagre in every open subset of U. So it meets every residual set. In particular there are such d that are continuity points of the lifetime in measure, and, on the open set 𝒟₀ of data without global Killing initial data, such d without Killing fields on any open part of the development;
> (R3) all contacts in (R2) are of one type: spacelike, or null with compact causal past, or null with unbounded causal past;
> (R4) for each d ∈ U the pair (d,O) is residual, with one common k and one common bound K/c′.

**Theorem 4 (PROVED).** *Future strong cosmic censorship in class X holds if and only if R holds. The same holds for the past.*

*Proof.* Suppose that the set E of extendible data is not meagre. By [Den] (Proposition 8 of [Rep]) and [Red] 2.2, 3.2, E is the union of the countably many sets E_i(O,K): data with an extension such that at least (1−η)μ(O) of the seeds in O reach contact points of type i with J ≤ K. (Use Lebesgue density at a density point of the seeds of type i.) One E_i(O,K) is not meagre. By the Banach category theorem there is a nonempty open U in which it is nonmeagre in every open subset. E_i(O,K) lies in F(O,K) = {μ(O∩{J ≤ K}) ≥ (1−η)μ(O)}, which is closed ([Weak] 4.1). So U ⊂ F(O,K), which is (R1). (R2) and (R3) hold by construction, with [Red] Theorem 2 and Proposition 7.1 for the examples. (R4) is Corollary 3. So R is false. Conversely, if R is false, (R2) says that E is nonmeagre. ∎

**Is R weaker than the density statement D?** Its content is less: a set U that violates D but has no extensions (as the flat quotient could suggest) does not violate R. In this form R is equivalent to censorship, so no weaker sufficient statement exists. The gain is the list of properties that a counterexample must have.

### 4.2 What the restrictions exclude
A set U that violates R contains no
- data near which exact or approximate solutions satisfy (1.6) on O. This excludes the compact flat quotient for the bound K used, flat Kasner, the data of [Astra 60] on their horizon seeds, Taub–NUT, and Kerr under (K-a), (K-b);
- neighborhoods in which all extendible data have symmetric horizons (closed generators, compact nondegenerate horizons), by [Red] Theorem 6 and the cited rigidity theorems, inside 𝒟₀.

What remains for C² extensions: type (V), type (P) without fast blueshift, and (S). In class X also all null contacts of lower regularity.

### 4.3 Attack on R
1. **Type (P).** For imprisoned generators the open case is zero surface gravity, or a set of generators without interior. *First failing line:* no theorem gives a Killing field, or another non-generic property, for degenerate horizon pieces with positive measure.
2. **Type (V).** Theorem 3 shows that no perturbation at small scale can make ℐ large on ℋ. So R can hold only if small perturbations remove the vertex. For this one needs a growing smooth mode whose nonlinear evolution ends in dispersion or in trapped surfaces with ℐ = ∞.
 *Conditional statement (CONDITIONAL).* If the background is self-similar, if a smooth non-gauge mode grows like r^{−ω}, ω > 0, and if the solutions that leave along both signs or along one sign satisfy J > K on the seeds O, then (W) holds at this datum. The perturbation θr^{ω} at Σ tends to 0. (Proof: Theorem 1 with ĝ_j = the approximate solution of size θ at scale r. The exponents are power laws, so Corollary 2 applies with (H4) replaced by the hypothesis.) Existence of such a mode is not known for vacuum.
3. **A barrier.** Evidence from another model: for the Einstein–Euler system with a soft equation of state, self-similar naked singularities exist (Guo–Hadžić–Jang, arXiv:2112.10826), and numerical work in spherical symmetry reports that some are attractors (Harada–Maeda, gr-qc/0101064). [Rep] draws the same conclusion. I did not open these two papers. If the numerical result is correct, an argument that uses only energy conditions, focusing, area, category, and blueshift cannot prove R. The proof must use the vacuum equations in the linearized dynamics around the vertex.
4. **Type (S).** No generators and no blueshift. The missing step is the ε-regularity statement of [Red] 6.5.

### 4.4 First failing line
> *Let U violate R, and let d ∈ U have contacts of type (V). Then some d′ ∈ U has no vertex whose horizon is reached by O.*

I have no proof of this line, and no counterexample. It needs a non-gauge growing smooth mode for every smooth vacuum vertex solution that continues to a regular horizon. No such vertex solution is known. If a smooth one exists that is stable in an open set of data and extendible in class X, then R and the conjecture are false.

---

## 5. Controls

| step | compact flat quotient | exact Kerr | data of [Astra 60] near (2,−1,2)/3 |
|---|---|---|---|
| Theorem 1 | ĝ_j = the exact solutions from the stability theorem, e = F = 0. Consistent with [Weak] Theorem 4 | (1.5) fails, (1.6) possible with a special pulse | exact solutions with D = 1+δ, loss O(1) |
| ℐ < ∞ ⇒ extension? | no: ℐ = 0, no extension. R needs a true extension in (R2), so this datum alone is no violation | extension exists, θ = 0 | extension exists on part of the boundary, ℐ = ∞ elsewhere |
| Theorem 2 | no horizon, not applicable | past-complete generators, θ = 0, consistent with item 1. Item 3 gives no bound, as needed | closed generators, θ = 0. The same |
| Theorem 3 | not applicable | sections do not shrink: (C) false | (C) false |
| "every nearby datum is inextendible" | not claimed | not claimed | false, and not used |
| Theorem 4 | consistent: (R1) fails for large K in each neighborhood of d₀ | consistent under (K-a), (K-b) | consistent: non-generic by [Red] Theorem 6 |

Script: Kasner exponents, the minimum of p₃−2p₁, Bianchi II end states, κ₋/κ₊, and the polynomial solutions in 3.4 (l ≤ 5).

**Points for a second reader.** (1) Theorem 1, step 2: the commuted energy estimate is standard and not written term by term. (2) Proposition 3: the labels C, D and the size of the patch for δ ≠ 0. (3) Theorem 4: measurability and the choice of the type i in one ball. (4) Taub–NUT entry: uniform charts along boosted geodesics.

---

## 6. Prior work

Searched on 30 December 2026: arXiv (5 abstract queries), web (5 queries, one aimed at Hexagon), Zenodo (1), GitHub repositories (1), and a text search in [Rep] (partial reading of files G, M, N, K3, 戌2). No direct query to Hexagon or Physics Commons. The search is short. No full-text arXiv search was made.

| source | overlap |
|---|---|
| **[Rep], file 戌2.md, Section 6** | **the same backward idea**: put the perturbation at depth s near the boundary, evolve to the past, and compare the powers; condition "(PG^b)": the backward exponent must not grow with the number of derivatives. It is stated for returning horizons, with proof points only. Theorem 1 and Corollary 2 here have a more general form and an explicit loss. The idea is not new |
| **[Rep], file M.md, Theorem 8** | key inequality of Theorem 3: the affine frequency shift is bounded by the area radius, so blueshift is compensated by spreading on almost every generator. Stronger conclusion than mine, under more hypotheses |
| **[Rep], file N.md** | generators with bounded geometry are past complete; mean blueshift ≥ 1 on cones of vertices; aligned self-similar vertices are flat; no smooth vertex near flat space; Kasner points as smooth twisted vertices; list of conditions for a remaining vertex |
| **[Rep], file G.md** | positive measure of imprisoned generators ⇒ θ = σ = 0; Killing field if the imprisoned set has interior and an incomplete generator (not checked by me) |
| arXiv:2006.08934, 1809.02580, 1903.09135, 1802.10057 | compact nondegenerate Cauchy horizons: Killing field, non-generic |
| arXiv:2506.20004 | constant surface gravity for all compact Cauchy horizons, degenerate case included |
| arXiv:2205.11715 | formal expansions for twisted self-similar vacuum metrics at the past cone (summary read) |
| Andersson–Moncrief; Fournodavlos–Luk; Dafermos–Holzegel–Rodnianski | constructions from the singular or late boundary; existence, and not genericity |

I did not find Theorem 4 in this form, the half-exponent remark, the exponent comparison for all Kasner triples, or Proposition 3. The search is too short for a novelty claim.
