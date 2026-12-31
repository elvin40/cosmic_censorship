# Oscillating homogeneous vacuum singularities have no continuous extension (Bianchi IX and VIII) (2026-12-31)

One author (AI), one session, no second reader. Scripts: `feedback/mixmaster/`.
Levels: **PROVED** (argument here, not refereed); **CITED** (source text opened, its proof not checked); **NUMERICAL**; **OPEN**.

**Link to WCC/SCC.** Strong cosmic censorship asserts that maximal developments of generic vacuum data cannot be extended in a weak class. The cases that this project closed before have a singularity that does not oscillate. The generic vacuum singularity in 3+1 dimensions is expected to oscillate. This file treats the spatially homogeneous vacuum models with oscillating singularity, for extensions with continuous metric. They are a finite-dimensional family. Nothing follows for data without symmetry, and nothing for weak censorship.

## 0. Result

> **Theorem 1 [PROVED, given the cited inputs of 2.2].** *Let (M,g) be the maximal globally hyperbolic development of left-invariant vacuum data on G, or its quotient by a discrete cocompact subgroup Γ ⊂ G.*
> *(IX) G = SU(2), data not of Taub–NUT type (not locally rotationally symmetric). Then (M,g) has no extension with continuous Lorentzian metric, to the past or to the future.*
> *(VIII) G = the universal cover of SL(2,ℝ), data in the class "Attract" of Brehm's Theorem 4 (open, dense, full measure). Then (M,g) has no extension with continuous Lorentzian metric.*

- In type IX **every** solution that is not locally rotationally symmetric is covered. The excluded solutions are Taub–NUT, and these have a smooth extension.
- **No particle horizons are assumed.** This matters: see 1.3.
- **The method is not new.** It is the four-point argument of Li, hexagon:2612.05769v1, Theorem 10.3. The change here: homogeneity replaces his assumption of integrable light speeds (particle horizons).

**Implication:** the statement "no continuous extension" now holds for the standard oscillating model, not only "no C² extension". **Verdict: good for the homogeneous class, neutral for generic data.**

**Correction to the task.** This is not the first case of continuous inextendibility at an oscillating vacuum singularity. Li's preprint and hexagon:2612.10818v2 (Theorem H) state it for special inhomogeneous solutions.

## 1. Prior work

### 1.1 What the sources state

| source | statement | covers IX/VIII? |
|---|---|---|
| Miethke arXiv:2408.05257v1, Theorem 4.3 | "The Kasner spacetime (with a negative exponent) is C⁰-inextendible." | No. Exact Kasner only |
| Sbierski arXiv:1507.00601; Galloway–Ling arXiv:1610.03008; Galloway–Ling–Sbierski arXiv:1704.00353 | Schwarzschild; classes of FLRW; "timelike geodesically complete and globally hyperbolic is C⁰-inextendible" (Theorem 1) | No. The last one gives the expanding direction of VIII |
| Gunara arXiv:2607.14741v2, Theorem 1.1 | ends of multiply warped products; needs longitudinal expansion (1.4) or its alternative | No. All scale factors tend to 0 (1.2). He cites Li for oscillating solutions |
| Gunara arXiv:2609.11979v2, Theorem 1.1 | vacuum on compact Heisenberg quotients (dimension 3: Bianchi II): inextendible except for an explicit closed set | No. Type II only. The words IX, VIII, mixmaster do not occur |
| Chruściel–Klinger arXiv:1801.06037, Section 6.4 | for IX their criterion fails, because "the space-diameter of the surfaces of homogeneity in all Bianchi IX vacuum models approaches zero" (parts of two lines joined); on the use of horizons: "remains to be seen" | No. Named as open in 2018 |
| Klinger, thesis (Vienna), Section 3.3 | proof that all three scale factors of a generic IX solution tend to 0 | No theorem on extensions |
| Ringström gr-qc/9911115, Theorem 1 | non-Taub–NUT IX and non-NUT VIII: C² inextendible, Kretschmann scalar unbounded | C² only |
| **Li hexagon:2612.05769v1, Theorem 10.3** | "no past inextendible causal curve of Theorem A has an accumulation point at its singular end" in a continuous extension; the proof lists local assumptions | Not stated. See 1.3 |
| hexagon:2612.10818v2, Theorem H | oscillating solutions without Killing fields; "No such curve has an endpoint in a continuous Lorentzian extension" | Special solutions |
| Tanaka hexagon:2612.08052v1; hexagon:2612.12931v1 | Kasner-like ends; converging t·k with positive Ricci curvature of the limit in null directions | No. t·k does not converge here. The second also covers homogeneous models with convergent t·k |

The preprints on hexagonmath.org are declared as primarily AI-generated and have no referee.

### 1.2 All scale factors tend to 0
Klinger proves √(N₁n₂n₃) → ∞ with bounded N₁, hence a₁ → 0, and the same for a₂, a₃. The elementary form: in one bounce dt = a₁a₂a₃dη and a₁² = 2|p₁|Λ/cosh(2|p₁|Λη), where a₁a₂a₃ = Λt before the bounce. So the maximum is a₁² = 2|p₁|Λ, and Λ is multiplied by 1−2|p₁| < 1. The project's isometry argument (`KillingGrowth`, field `m_lim`: m(t) → ∞) therefore **fails for types VIII and IX at that field**. The length of an epoch does not help, since the maxima themselves decrease. [NUMERICAL: maxima 0.96, 0.66, 0.22, 0.20, 0.19, 0.17, …, 0.048 along one solution.]

### 1.3 Is Theorem 1 a corollary of known results?
Li's local assumptions are: (a) light speeds bounded by an integrable function, (b) a sequence of centers with smooth rescaled convergence to a Kasner metric with distinct exponents.
- *Almost every IX and VIII solution:* (a) is Brehm arXiv:1606.08058, Theorem 6: "Almost every solution in Bianchi VIII and IX vacuum forms particle horizons". (b) is Lemma 2 below. So the almost-everywhere version follows from Li with Brehm. I found no text that states this.
- *Every non-Taub IX solution, and generic in the sense of Baire:* it does not follow. Brehm calls the horizon question open there and writes "We strongly suspect that the answer is no". Theorem 1 covers these solutions.

**Search.** arXiv listing (8 abstract queries: inextendibility with Bianchi, homogeneous, mixmaster, continuous, cosmological, and variants); 4 web queries; Hexagon catalog (inextendibility, inextendible, Bianchi, mixmaster); GitHub repositories (3 queries) and issues of one public physics repository (3 queries). No text states continuous inextendibility for type VIII or IX. Zenodo: code 429, no information. MathSciNet and zbMATH not searched. This is a search result, not priority.

## 2. Setting and inputs

### 2.1 Metric
Class A vacuum data can be diagonalized (Ringström gr-qc/9911115, Lemmas 1, 2): M = (T₋,T₊)×G,
 g = −dt² + Σ aᵢ(t)² ωⁱ⊗ωⁱ, dω¹ = −n₁ω²∧ω³ and cyclic, nᵢ ∈ {−1,0,1}; IX: (+,+,+); VIII: (−,+,+).
Slices {t}×G are Cauchy surfaces. Left translations are isometries. K = Kasner circle, Tᵢ = its three flat points, Qᵢ = its three points with exponents a permutation of (−1/3,2/3,2/3). In the variables of Wainwright and Hsu (Σ±, Nᵢ) the singularity is at τ → −∞.

### 2.2 External statements and their use

| no. | statement | use |
|---|---|---|
| E1 | Ringström gr-qc/0006035, Theorem 19.2: a generic IX solution (2/3 < γ < 2) "converges to the closure of the set of vacuum type II points … Furthermore, there are at least three non-special α-limit points on the Kasner circle." Generic = not of Taub type and not one of the listed exceptional matter solutions. "Special" = Tᵢ | vacuum, not locally rotationally symmetric |
| E2 | Brehm 1606.08058, Theorems 2 to 5: for VIII in class Attract the products NⱼN_k tend to 0 and the limit set contains "at least three points in K". Attract is open, dense, of full measure. Outside it: the NUT solutions, and two classes "Except", for which it is unknown whether they are empty | VIII. (It gives IX again, all solutions outside the Taub spaces) |
| E3 | Ringström 0006035, Theorem 1.1: IX developments are past and future incomplete (recollapse, Lin–Wald); VIII with tr k < 0 is future causally geodesically complete | time directions |
| E4 | Galloway–Ling–Sbierski 1704.00353, Lemma 3.2: ∂⁺M ∪ ∂⁻M ≠ ∅ for each C⁰ extension. Theorem 3.6: globally hyperbolic and future timelike geodesically complete imply ∂⁺M = ∅ | existence of a boundary point; expanding direction |

∂^±M = end points in the extension of future (past) directed timelike curves that leave M. IX: apply E1 at both ends, with time reversed at T₊. A solution that is not locally rotationally symmetric is not so near either end, since the symmetry is preserved by the equations.

### 2.3 Lemma 2 (Kasner limit with distinct exponents)
> *For the solutions of Theorem 1 there are tₙ → T₋ such that the state at tₙ converges to a point of K with three distinct exponents, all nonzero.*

*Proof.* Let ω be the limit set for τ → −∞. The orbit is bounded (E1; for VIII the constraint bounds the Nᵢ when the products NⱼN_k tend to 0). So ω is nonempty, compact, connected, invariant, and contained in A = K ∪ {vacuum type II points}. Suppose ω∩K ⊂ {Tᵢ,Qᵢ}. A type II orbit in ω has both ends in ω∩K. In the (Σ₊,Σ₋) plane a type II orbit is a chord on a line through one of the three points −2Tᵢ. The line through −2Tᵢ and Tᵢ meets K again in Qᵢ = −Tᵢ; the lines from the other two of these points to Tᵢ are tangent to K; their lines through Qᵢ meet K again in a point with u = 2. So the ends lie in {Tᵢ,Qᵢ} only for the orbits between Qᵢ and Tᵢ. So ω ⊂ C₁∪C₂∪C₃, Cᵢ = the closure of the orbits between Qᵢ and Tᵢ. These sets are compact and disjoint, so ω is in one of them, and ω∩K has at most two points. E1 and E2 give at least three. So ω contains a point of K outside {Tᵢ,Qᵢ}. There the exponents are distinct. None is 0, since pₖ = 0 with Σp = Σp² = 1 gives a flat point. ∎

In a Kasner limit all Nᵢ → 0. Put τₙ = 1/θ(tₙ), θ = mean expansion Σȧᵢ/aᵢ. Then nᵢnⱼ(τₙ/a_k)² = ±NᵢNⱼ → 0 (up to fixed constants), so **aₖ(tₙ)/τₙ → ∞ for each k**.

### 2.4 Lemma 3 (rescaled geometry)
> *Fix ℓ ∈ (0,½). For n large and each x ∈ G there is an embedded neighborhood of (tₙ,x) in M with coordinates (s,X), s = 1+(t−tₙ)/τₙ ∈ [1−2ℓ,1], |X| < 1, in which gₙ = τₙ⁻²g converges in C^∞ to the Kasner metric −ds²+Σs^{2pᵢ}(dXⁱ)², uniformly in x.*

*Proof.* Let Eᵢ = (τₙ/aᵢ(tₙ))eᵢ be the gₙ-orthonormal left-invariant frame at tₙ. Its structure constants are multiples of the Nᵢ, so they tend to 0. X ↦ x·exp(ΣXⁱEᵢ) has coefficients τₙ/aᵢ(tₙ) → 0 with respect to the fixed basis eᵢ, so for n large it is injective on |X| < 1, also in Γ\G with Γ cocompact (positive injectivity radius). The coframe dual to Eᵢ converges smoothly to dXⁱ. The scale factors solve an ordinary differential equation whose data at s = 1 and coefficients converge. The Kasner solution exists on [1−2ℓ,1]. So the convergence is smooth there. ∎

## 3. Proof of Theorem 1
Suppose ι: M → M̃ is an extension: a C¹ isometric embedding onto a proper open subset of a connected Hausdorff manifold of the same dimension with continuous Lorentzian metric g̃. Identify M with ι(M).

**Step 1 (boundary point).** By E4 there is a timelike curve γ in M with end point q ∉ M. If t → t₀ ∈ (T₋,T₊) along γ, then the speed in G is bounded on compact time intervals and G is complete, so γ converges in M. This contradicts q ∉ M. So t → T₋ or t → T₊. For VIII, T₊ is excluded by E4 (Theorem 3.6) and E3. For IX take T₋, after a time reversal if necessary. So γ is past directed and t → T₋.

**Step 2 (vertical axis).** Choose coordinates y in a box B around q = 0 with g̃(q) = m (Minkowski), g̃ close to m, ∂₀ timelike. Let W be the component of M∩B that contains the end of γ. dt(∂₀) has one sign on W; orient so that it is positive.
*(P) A future directed timelike curve in B that starts in W stays in W.* For IX: shrink B so that it does not meet a compact slice {t₁}×G. Then t < t₁ on W. If the curve leaves M at a first point, t increases up to that point to a limit in (T₋,t₁], and Step 1 gives convergence in M, a contradiction. For VIII: a limit of t below T₊ is excluded in the same way, and t → T₊ is excluded by ∂⁺M = ∅.
For v > 0 small the straight segment from γ(σ), σ near the end, to σ̂(v) := (v,0) is timelike. By (P) the axis σ̂(v), 0 < v ≤ v₀, is in W. It is a timelike curve that ends at q for v → 0, so by Step 1 t(σ̂(v)) → T₋, continuously and monotonically.

**Step 3 (short diamonds).** Let bₙ = the axis point with t = tₙ (Lemma 2), and aₙ = the axis point with s = 1−ℓ. Let 𝒩ₙ be the neighborhood of Lemma 3 about bₙ. A causal curve in M from aₙ to bₙ has s ∈ [1−ℓ,1]. Its coordinate speed |dX/ds| is bounded by a constant C independent of n. So it lies in |X| ≤ Cℓ. Fix ℓ so small that this set lies in a convex normal neighborhood, uniformly in n (smooth convergence).
Let Tₙ → 0 be the difference of the y⁰ coordinates of bₙ and aₙ.
*(D) Each causal curve c in M from aₙ to bₙ lies in B, in a box of size 4Tₙ about aₙ.* In the convex neighborhood, replace c|[0,σ] by the geodesic from aₙ to c(σ). This deforms c through causal curves with fixed ends to the geodesic from aₙ to bₙ. Do the same for the axis segment. So c is joined to the axis segment through causal curves with fixed ends. A causal curve in B between these ends lies in the box of size 4Tₙ, by the cone bound of g̃. "Contained in the open box of size 5Tₙ" is an open condition in the deformation, and by the last sentence also a closed one. It holds for the axis segment.

**Step 4 (separations converge to flat ones).** Let Dₙ = {x : aₙ ≤ x ≤ bₙ}. For x, x′ in the convex neighborhood let F(x,x′) = −gₙ(exp_x⁻¹x′, exp_x⁻¹x′); if x′ is in the causal future of x this is the square of the largest length of causal curves from x to x′. Rescale y about aₙ by 1/Tₙ. The metrics converge to m uniformly on bounded sets, since g̃ is continuous at q. **No boost occurs.** For pairs x ≤ x′ in Dₙ whose images converge to Y, Y′:
 (τₙ/Tₙ)² F(x,x′) → −m(Y′−Y,Y′−Y).
Upper bound: by (D), applied to aₙ → x → x′ → bₙ, all causal curves from x to x′ are in the box, where g̃ is bounded by a flat metric with slightly wider cones. Lower bound: if Y′−Y is timelike, the straight segment is timelike for g̃ and is in W by (P). In particular the length Dₙ of the geodesic αₙ from bₙ to aₙ satisfies τₙDₙ/Tₙ → 1. So separations in units of Dₙ converge to flat separations, with tip separation 1.

**Step 5 (four points).** Parametrize αₙ on [0,1] from bₙ to aₙ. The end points converge in 𝒩 after choice of a subsequence, to points with s = 1 and s = 1−ℓ. So αₙ → α smoothly, a **nonconstant** causal geodesic of the Kasner metric, possibly null. Fix u ∈ (0,1), and a unit spacelike e ⟂ α̇ at α(u). Choose unit eₙ ⟂ α̇ₙ(u), eₙ → e. Put Bₙ = exp(εDₙeₙ) at αₙ(u). For 0 ≤ t′ < u the first variation vanishes, and
 fₙ(t′) := Dₙ⁻²F(αₙ(t′),Bₙ) = (u−t′)² + ½ε²Hₙ(t′) + O(|ε|³Dₙ), Hₙ(t′) = Hess₂F(αₙ(t′),·)(eₙ,eₙ).
For fixed r, t′ with 0 < t′−r < t′+r < u, and ε small, Bₙ is timelike related to αₙ(0), αₙ(1), αₙ(t′), αₙ(t′±r). So all these points are in Dₙ. By Step 4 the limits of the images of αₙ(t′−r), αₙ(t′), αₙ(t′+r) have separations r, r, 2r. Equality in the reverse triangle inequality makes the middle one the midpoint. For the limit of Bₙ the parallelogram identity gives fₙ(t′−r)−2fₙ(t′)+fₙ(t′+r) → 2r². The term (u−t′)² contributes exactly 2r². Divide by ε² and let ε → 0: the second differences of the limit H vanish. So H is affine on (0,u).
With the Jacobi field J(t′) = 0, J(u) = e one has H = −2(u−t′)⟨J′(u),e⟩ = −2 + ⅔(u−t′)²⟨R(e,k)k,e⟩ + O((u−t′)³), k = α̇(u). So
 **(*) ⟨R(e,k)k,e⟩ = 0 for all e ⟂ k, at each point of α.**

**Step 6 (Kasner contradicts (*)).**
- *α timelike.* (*) says that the electric part of the Weyl tensor relative to k vanishes. Then I = tr(E+iB)² = −tr B² ≤ 0. In the comoving frame B = 0 and E ≠ 0, so I > 0. I does not depend on the frame. Contradiction.
- *α null.* Scale k = ∂_s+n, |n| = 1, in the comoving orthonormal frame. Put dᵢ = pᵢ(1−pᵢ). Then s²⟨R(eᵢ,∂_s)∂_s,eᵢ⟩ = dᵢ, and the sectional terms are pᵢpⱼ = −d_k. For spatial unit e ⟂ n and w = e×n: s²⟨R(e,k)k,e⟩ = d(e,e)−d(w,w). So (*) says that d restricted to n^⊥ is a multiple of the identity. dᵢ−dⱼ = (pᵢ−pⱼ)p_k ≠ 0, so the three dᵢ are distinct, d_a < d_b < d_c say. A multiple of the identity on a plane must be d_b (interlacing), which forces n_b = 0 and n_a²/n_c² = (d_b−d_a)/(d_c−d_b), a fixed positive number. Along a null geodesic nᵢ is proportional to Pᵢs^{−pᵢ} with constants Pᵢ. So the ratio is proportional to s^{2(p_c−p_a)}, which is not constant on an interval. Contradiction. ∎

**Quotients.** The proof is the same for G and for its compact quotients: it uses only local homogeneity, completeness of the slices, and the uniform injectivity radius in Lemma 3. No lift is needed.

## 4. Controls: where the proof must fail

| solution | failing line |
|---|---|
| Taub–NUT, NUT (extension exists) | Lemma 2. The state converges to a flat point Tᵢ. The limit is flat and (*) holds |
| flat Kasner (1,0,0) (extension exists) | the same |
| Kasner (−1/3,2/3,2/3) (no extension, other proof) | Step 6, null case. d has a double eigenvalue, and (*) holds along the axis. So distinct exponents are used, and the method is not sufficient there |
| VIII, class "Except" | Lemma 2. The known limit points in K are Qᵢ and Tᵢ only |
| solutions without homogeneity | Lemma 3 at each point of the axis; Step 1, convergence of curves with t → t₀ |

*Other homogeneous types.* The proof applies to each solution of type I, II, or VI₀ on the simply connected group whose limit state has distinct exponents. E3 gives the future direction. Limit states Qᵢ are not covered by it. Type II is known (Gunara 2609.11979). I did not work out VII₀ or the exceptional limit states.

## 5. The strategies of the task
1. *Isometries with a growing scale factor:* fails, 1.2.
2. *Curvature blow-up plus homogeneity:* not used as such. What is used is the nonflat rescaled limit.
3. *Anisotropy ratios:* not an obstruction by themselves; not used.
4. *Diamonds with a tip at the singular end* (`Obstructed`): need control down to t = T₋, hence horizons. The proof uses diamonds between two interior points, at distance comparable to the remaining time. So it needs neither horizons nor the golden-ratio bound, and orbits with bounded and unbounded continued-fraction digits are treated alike.

## 6. Lean: what a formalization needs
- *Existing pieces that are close:* `OChart.confine`, `OChart.stay_of`, `ExtChart.exists_ochart_of` (Steps 1, 2, and the open-closed argument in (D)); `limit_isometry` and `minkowski_diamond_rigid` (Steps 4, 5: a limit of the chart maps that preserves separations). These must be compared with the needed hypotheses; I read the reports and not all of these files.
- *New, elementary:* the algebra of Step 6; the midpoint identity; Lemma 2 as a topological statement, given the limit set.
- *New, larger:* world function and its second variation for a converging sequence of smooth metrics (can be avoided for diagonal metrics on ℝ³ by explicit integrals, but types VIII and IX are not diagonal in coordinates); charts on SU(2); smooth dependence of solutions of ordinary differential equations on parameters.
- *As hypotheses:* E1, E2, E3 and E4.

## 7. Three places where an error is most likely
1. **Step 3, (D): the diamond in M equals the diamond in the chart.** Danger: a causal curve in M between aₙ and bₙ that leaves the chart. Checked: t is monotone on each causal curve in M, so s ∈ [1−ℓ,1] without any horizon; Lemma 3 embeds the ball because aₖ/τₙ → ∞, so a curve cannot go around S³ or a quotient. [NUMERICAL: at epoch midpoints the largest scaled structure constant decreases from 0.31 to 1.3·10⁻⁸.]
2. **Steps 4, 5: unbounded boost.** The axis can be boosted without bound relative to the comoving frame. Checked: the rescaling is done in the fixed chart by Tₙ, where the metric tends to m with no boost; in the source the end points of αₙ keep the distance ℓ in s, so α is not constant; the Taylor error is O(|ε|³Dₙ) and improves for Dₙ → 0. [NUMERICAL, four-point test with separately computed geodesics, second difference of H: Kasner u = 5/2: −0.0043 (at rest), −0.0014 (generic boost), +0.0056 (middle axis transverse); flat: 0 to five decimals; u = 1 along the axis: 0.00163, 0.00004, 0.00000 for momentum 1, 10, 40, so the null control behaves as in Section 4.]
3. **Lemma 2 and Step 6: the algebra of distinct exponents.** Checked: the null tidal formula against the Riemann tensor of the Kasner metric, 200 random directions, error 3·10⁻¹⁶; the numerical IX solution passes near states u = 3.4, 2.4, 1.4, 2.47 with distinct exponents. The connectedness argument uses "at least three points", which both E1 and E2 state.

**Not checked:** the proofs of E1 to E4 and of Li's theorem. E2 is a preprint of 2016; I did not look for a journal version. For type IX, E1 (published) is sufficient.

## 8. One line
**Generic Bianchi IX vacuum, continuous inextendibility: proved here for every solution that is not locally rotationally symmetric (one author, no referee), by the method of hexagon:2612.05769 Theorem 10.3 without its horizon hypothesis; Bianchi VIII: proved in class "Attract" (open, dense, full measure).**
