# Referee report on MIXMASTER.md (continuous inextendibility for Bianchi IX and VIII vacuum) (2026-12-31)

One referee (AI), one session. No human expert has read the proof. Script: `feedback/review_mixmaster/check.py`, output `check.log`.
Convention: [R99] = Ringström gr-qc/9911115, [R00] = Ringström gr-qc/0006035, [B] = Brehm arXiv:1606.08058v1, [GLS] = Galloway–Ling–Sbierski arXiv:1704.00353, [Li] = hexagon:2612.05769v1.

**Link to WCC/SCC.** Strong cosmic censorship asserts that maximal developments of generic vacuum data cannot be extended in a weak class. The generic vacuum singularity in 3+1 dimensions is expected to oscillate. The statement refereed here concerns the oscillating spatially homogeneous vacuum models and extensions with continuous metric. These models are a finite-dimensional family. Nothing follows for data without symmetry, and nothing for weak censorship.

## 0. Verdict

| item | verdict |
|---|---|
| Theorem 1, type IX | **holds**, given [R00] Theorem 19.2, [R00] Theorem 1.1, and [GLS]. No gap found in the argument |
| Theorem 1, type VIII, class Attract | **holds**, given in addition [B] Theorems 2, 4, and 5 (an arXiv preprint; no journal version was found) |
| "no particle horizons are assumed" | holds; exact mechanism in 2.7 |
| novelty | method: Li. Almost every solution: follows from Li and Brehm. Added: removal of the horizon hypothesis, so that no null set is excluded in type IX. Not found elsewhere |
| corrections needed | three, none in the proof: description of the Taub–NUT limit (3.1), one wrong citation (1.3), and the statement of what is added (1.4). One small convention to fix (2.1) |

**Implication:** the theorem can be stated with its inputs named. **Verdict: good for the homogeneous class, neutral for generic data.**

## 1. Prior work

### 1.1 What the main sources state (texts opened)

| source | what it states | consequence |
|---|---|---|
| [Li] Theorem 10.3 | "Under any C¹ isometric embedding into a spacetime of the same dimension with continuous Lorentzian metric, no past inextendible causal curve of Theorem A has an accumulation point at its singular end." The proof lists its local assumptions: (a) a region \|X−Y\| ≤ 2l(s), where l(s) is the tail integral of a bound h for the coordinate speed of causal curves; (b) along each timelike curve in the region to the singular end, a sequence of centers with smooth rescaled convergence "to a Kasner metric with distinct exponents" | The four-point argument, the comparison of diamonds, the second variation, and the algebra of the null case are all in this proof. MIXMASTER Steps 2 to 6 follow it closely, and MIXMASTER says so. (a) is the particle-horizon assumption. Homogeneous models are not mentioned as an application |
| hexagon:2612.10818v2, Theorem H | on each closed connected oriented 3-manifold there are analytic vacuum data without local Killing fields for which "no such curve has an endpoint in a continuous Lorentzian extension" | constructed solutions; not types VIII, IX |
| [B] Theorem 3 (IX) | each solution is either in Attract, or in a Taub space for all times. Attract is open, dense, and its complement has measure zero | all solutions of type IX that are not locally rotationally symmetric are in Attract |
| [B] Theorem 4, 5 (VIII) | classes Attract, Taub₂, Except₁, Except₃. Attract is open, dense, with complement of measure zero. "It is currently unknown, whether the case Except in Bianchi VIII is possible at all" | MIXMASTER E2 is quoted correctly |
| [B] Theorem 2 | in Attract the ω-limit set "must contain at least three points in 𝒦", and the products N_jN_k tend to 0 | used in Lemma 2, type VIII |
| [B] Theorem 6 | for Lebesgue almost every initial condition ∫ max √\|N_iN_j\| < ∞, hence particle horizons | hypothesis (a) of Li, almost everywhere only |
| [B], introduction and section on phase-space volume | on Baire genericity: "We strongly suspect that the answer is no". On single solutions: "It is currently not known, whether there exist any solutions, which are attracted to 𝒜 and have infinite integral" | see 1.4 |
| [R00] Theorem 19.2 | "Consider a generic Bianchi IX solution x with 2/3<γ<2. Then it converges to the closure of the set of vacuum type II points … Furthermore, there are at least three non-special α-limit points on the Kasner circle." Generic = not of Taub type and not in seven listed sets | vacuum is included ("data with μ₀=0 are called vacuum data"). The seven listed sets consist of solutions with matter that converge to equilibrium points with positive density. So for vacuum, "generic" means exactly "not of Taub type" |
| [R99] Theorem 1 | non-Taub–NUT type IX and non-NUT type VIII: "C²-inextendible and the Kretschmann scalar is unbounded in the incomplete directions of inextendible causal geodesics" | C² only; all solutions |
| Miethke arXiv:2408.05257v1, Theorem 4.3 | "The Kasner spacetime (with a negative exponent) is C⁰-inextendible." | exact Kasner only |
| Chruściel–Klinger arXiv:1801.06037, Section 6.4 | the space-diameter of the slices "in all Bianchi IX vacuum models approaches zero"; for oscillating singularities with horizons: "Whether or not this can be used to infer that these spacetimes are C⁰ inextendible remains to be seen" | names the problem, no theorem. The second sentence stands in the next subsection, on generic spacelike singularities, and not in the one on type IX |
| Gunara arXiv:2607.14741v2 | multiply warped products; cites [Li] Theorem 10.3 "for certain oscillatory vacuum solutions"; no occurrence of "Bianchi" or "mixmaster" | no overlap |
| Gunara arXiv:2609.11979v2 | by its abstract: all vacuum data on compact Heisenberg quotients (type II) and their universal covers | type II only |

### 1.2 Channels searched by this referee
- arXiv listing: 23 queries (inextendibility or inextendible with Bianchi, vacuum, singularity, cosmological; "C⁰-inextendibility"; "continuous Lorentzian metric"; Bianchi IX and VIII since 2020 and 2024; strong cosmic censorship with homogeneous; and others). Queries with a truncated word (`inextendib*`) return nothing on that server, also where results exist, so only the queries with whole words count.
- Papers that cite [B], [R00], Miethke, and Chruściel–Klinger (citation index): titles read, about 110 entries. The texts of arXiv:2611.33287, 2603.13104, 2512.11375, 2602.02373, and 2501.13180 were searched for inextendibility statements: none concerns type VIII or IX with continuous metric.
- Hexagon catalog: "inextendible" (6 works), "Bianchi IX" (1 work: era statistics, hexagon:2611.00150), "mixmaster" (0).
- Five web queries; GitHub repositories (three queries: 0 relevant). Zenodo: code 429, no information. MathSciNet and zbMATH: not accessible.

**No text was found that states continuous inextendibility for Bianchi VIII or IX.**

### 1.3 Corrections to Section 1 of MIXMASTER.md
1. The row "Tanaka hexagon:2612.08052v1; hexagon:2612.12931v1: converging t·k with positive Ricci curvature of the limit" has a wrong identifier. That statement is **hexagon:2612.13116v1** (Vemprala, "focusing Kasner-like Big Bang"). It says itself that it does not cover vacuum Kasner-like singularities "nor oscillatory singularities". hexagon:2612.12931v1 is a different result (conformally regular power-law singularities).
2. hexagon:2612.08052 (Tanaka) assumes asymptotically Kasner-like collars with one expanding direction. It does not assume convergence of t·k in the sense above.
3. The search of MIXMASTER should list the 2026 papers on C⁰-inextendibility of Kerr (arXiv:2610.35012) and of S³ Gowdy solutions (arXiv:2612.31023, C² only) as opened or not opened. Neither covers types VIII or IX by its abstract.

### 1.4 Novelty status, precisely
[Li] with [B] Theorem 6 and Lemma 2 gives continuous inextendibility for **Lebesgue almost every** solution of types VIII and IX. I agree with MIXMASTER 1.3, and I found no text that says it. What Theorem 1 adds:
- Type IX: the exceptional null set is removed. The result is "all solutions that are not locally rotationally symmetric", which is sharp, since the others extend.
- Type VIII: "almost every" is replaced by the open dense set Attract of full measure. The set with finite horizon integral is not known to be open or residual.
- **A qualification that MIXMASTER omits:** it is not known whether any solution in Attract without particle horizons exists ([B], Question after Theorem 6). So the solutions that are added to "almost every" are those for which horizons are not *proved*. The gain is a theorem without exceptional set and without a hard input, and not a known new example.

## 2. The proof, step by step

### 2.1 Definition of extension, Step 1 — **holds after a small repair**
MIXMASTER allows C¹ embeddings. [GLS] Lemma 3.2 and Theorem 3.6 are stated for their class of extensions, with smooth timelike curves in M̃. Repair: state the theorem for the class of [GLS] (smooth isometric embeddings). For C¹ embeddings use piecewise C¹ timelike curves. Lemma 3.2 then still holds: near a boundary point one uses straight segments in a chart. I did not check Theorem 3.6 for C¹ embeddings; it matters only for type VIII.
The rest holds: t is strictly monotone on a timelike curve in M; if t tends to an interior value, then the curve has bounded speed with respect to a complete left-invariant metric and converges in M; M̃ is Hausdorff, so the end point is in M, a contradiction.

### 2.2 Time directions, E3 — **holds**
[R00] Theorem 1.1 and the remark after [R99] Theorem 1: type IX developments are past and future causally geodesically incomplete; type VIII developments with tr k < 0 are "future causally geodesically complete". For type VIII, tr k = 0 is impossible in vacuum ([R00] Theorem 1.1, item 1: only types I and VII₀), so a time orientation with tr k < 0 always exists. For type IX the end T₊ becomes T₋ under t → −t. The class "not locally rotationally symmetric" is preserved by the equations in both directions ([R00], remark after the definition of Taub type), so E1 applies at both ends.

### 2.3 Lemma 2 (limit state with distinct exponents) — **holds**
This is the point on which the word "every" depends.
- [R00] Theorem 19.2 gives convergence to 𝒜 and **three non-special** limit points on the Kasner circle for each vacuum solution not of Taub type. So the limit set cannot consist of the points Tᵢ only.
- Non-special does not exclude the points Qᵢ with exponents (−1/3,2/3,2/3). The connectedness argument excludes this case. I checked it: chords through −2Tᵢ whose ends both lie in {T₁,T₂,T₃,Q₁,Q₂,Q₃} are exactly QᵢTᵢ (script, item 2). For type IX this gives a unique type II orbit for each i. For a limit set inside C₁∪C₂∪C₃ connectedness gives one Cᵢ, which contains one non-special point. This contradicts "three".
- Each limit point off the Kasner circle lies on a type II orbit whose two end points are again limit points, since the limit set is closed and invariant. So no case is omitted.
- Vacuum points of type VII₀ with N₂ = N₃ ≠ 0 are not in 𝒜, so they do not occur for these solutions. They do occur for Taub–NUT (3.1).
- Type VIII: products N_jN_k → 0 and the constraint bound the N_i; [B] Theorem 2 gives three points of the Kasner circle. The same argument applies.
- Distinct exponents imply that none is zero: p_k = 0 gives p_ip_j = 0, a flat point, which has a repeated exponent.

**Can a solution that is not locally rotationally symmetric converge to a Taub point?** No, for all of them. [R99] Proposition 1: (Σ₊,Σ₋) → (−1,0) "only if it is contained in the invariant set Σ₋=0 and N₂=N₃". This is not a statement about generic solutions only.

### 2.4 Lemma 3 (convergence of the rescaled metric) — **holds**
The question was whether only the Wainwright–Hsu variables converge, or the metric. The metric does:
- The gₙ-orthonormal left-invariant frame has structure constants that are fixed multiples of N₁, N₂, N₃ at tₙ. They tend to 0.
- In the coordinates X ↦ x·exp(ΣXⁱEᵢ) the dual coframe is given by the power series (1−e^{−ad X})/ad X, which converges with all derivatives to dXⁱ on |X| < 1.
- The normalized scale factors aᵢ(t)/aᵢ(tₙ) solve an ordinary differential equation with converging data and coefficients, and the limit solution s^{pᵢ} exists on [1−2ℓ,1]. So they converge smoothly there.
- N_iN_j = const·(τₙ/a_k)² → 0 for each k gives embedding of the unit ball, also modulo a cocompact Γ. This uses that **all three** products tend to 0. For Taub–NUT one of them does not (3.1).
- Left invariance makes the convergence uniform in x ∈ G.

### 2.5 Step 2 (vertical axis) — **holds**
I checked the signs: γ is past directed and ends at 0, ∂₀ is future directed on W, so γ(σ) lies in the chart future of points (v,0) only for v small compared with γ(σ), and in the chart past of (v,0) for fixed v and σ near the end. The second is what is used. Property (P): a future directed timelike curve that starts in W and leaves M has at its first exit a limit of t in (T₋,t₁] (type IX) or in (T₋,T₊] (type VIII). The interior values are excluded by Step 1, and T₊ by ∂⁺M = ∅. The curve before the exit stays in the component W by connectedness.

### 2.6 Step 3, equality of diamonds — **holds**
- *From M to the comoving chart:* t is monotone on causal curves of M, so s ∈ [1−ℓ,1]; the coordinate speed is bounded, so a curve through bₙ cannot reach |X| = 1. No horizon is used, because the time interval is comparable to the remaining time and aₖ/τₙ → ∞.
- *From M to the extension chart:* a causal curve in M could leave the box B and return. The homotopy excludes this. Each intermediate curve is causal in M with the same ends. The set of parameters for which the curve lies in the open box of size 5Tₙ is open. It is closed, because a causal curve in B between these ends lies in the box of size 4Tₙ by the cone bound. It contains the axis segment. The deformation by longer initial geodesics is continuous in the uniform topology in a convex normal neighborhood. aₙ → 0 and Tₙ → 0 ensure that the box of size 5Tₙ lies in B.
- *From the extension chart to M:* needed only for straight timelike segments from points of W. (P) gives it.
- Constant: C must be fixed for one value ℓ₀ < ½ first, and then ℓ ≤ ℓ₀ is chosen small. MIXMASTER fixes them in the reverse order. This is wording only.

### 2.7 How homogeneity replaces the horizon hypothesis — **holds**
Li needs an integrable speed bound for two purposes: (i) causal curves near the singular end must stay in the region where the solution is controlled, and points with bounded time must converge; (ii) the spatial position of the centers bₙ must stay where the rescaled convergence is known. In a homogeneous model the control is uniform on all of G. For (i) completeness of G suffices, on compact intervals of t. For (ii) the position of bₙ is irrelevant: it may diverge in G or wind around S³ without limit, since each point has the same rescaled neighborhood. No step uses a bound of the coordinate speed down to t = T₋.

### 2.8 Step 4 (flat separations) — **holds**
Upper bound: each causal curve in M between x ≤ x′ in Dₙ can be extended to a causal curve from aₙ to bₙ, so it lies in the box; there −g̃(v,v) ≤ −m_ε(v,v) for a flat metric m_ε → m. Lower bound for a timelike limit: straight segment and (P). For a null limit the upper bound gives 0, and F ≥ 0. In the normal neighborhood F is the square of the largest length in M, since all competitors lie in that neighborhood. **Boosts:** the comoving frame can be boosted without bound relative to the chart. This does not matter: the comparison uses only the numbers F, which do not depend on a frame, and the ratio τₙDₙ/Tₙ → 1. Dₙ → 0 is allowed.

### 2.9 Step 5 (four points) — **holds**
- α is not constant, because its ends have s = 1 and s = 1−ℓ. It is causal, possibly null.
- The function F is smooth across null separation and converges with its derivatives. The third-order Taylor term is O(ε³Dₙ³)/Dₙ² = O(ε³Dₙ), and the second-order term is ½ε²Hₙ(t′) without a factor Dₙ. So the information survives when Dₙ → 0. This is the essential point for the null case.
- Bₙ ∈ Dₙ: fₙ(0) = u²+O(ε²) and fₙ(1) = (1−u)²+O(ε²) stay positive uniformly, and the time orientation is preserved by continuity in ε. The same holds for αₙ(t′) and αₙ(t′±r).
- Signs: with q = −m, q(a+d)+q(a−d)−2q(a) = 2q(d) = 2r². The term (u−t′)² has second difference 2r². So ½ε²·(second difference of H) = O(ε³) for each small ε, hence H is affine.
- H = −2(u−t′)⟨J′(u),e⟩ holds for null k as well: the gradient of F is −2(u−t′) times the tangent of the connecting geodesic. No division by g(k,k) occurs. An affine function with expansion −2+O((u−t′)²) at t′ = u is constant, so (*) holds, at each u ∈ (0,1).

### 2.10 Step 6 (algebra) — **holds**
- Timelike: (*) gives E = 0 relative to k, so I = −tr B² ≤ 0, while I = tr E² > 0 in the comoving frame of a nonflat Kasner metric.
- Null: p_ip_j = −d_k follows from Σp = Σp² = 1. The formula d(e,e)−d(w,w) is correct; the mixed terms vanish because the magnetic part is zero. A multiple of the identity on a plane is d_b, the plane contains the b axis, and n_a²/n_c² = (d_b−d_a)/(d_c−d_b).
- *A second description.* For null k, (*) says that k is a principal null direction of the Weyl tensor. A Kasner metric with distinct exponents has four of them at each point, and the null geodesics tangent to them do not stay tangent. Script, item 3: for 60 values of u in [1.05, 12] the formula gives a principal null direction, and after transport from s = 1 to s = 2 the relative defect is at least 0.012. For (−1/3,2/3,2/3) the directions ±e₁ are principal and preserved, so distinct exponents are used and are needed for this method.

### 2.11 Compact quotients — **holds**
[GLS] applies to Γ\M directly. Lemma 3 holds modulo Γ: if two points of the small ball are identified, then x⁻¹γx is close to the identity, which is excluded uniformly in x for cocompact discrete Γ. For S³ all Γ ⊂ SU(2) are finite. Quotients by isometries that are not left translations are not included in the statement.

### 2.12 "All scale factors tend to 0" — **holds**
[B], section on physical properties (bounded spatial metric coefficients), states it with a proof for solutions covered by the attractor theorems in both types: g_ii is a constant times |N_i|/(H²|N₁N₂N₃|), the denominator has logarithmic derivative N² (here the curvature term of the constraint) ≥ −4|N₁N₂N₃|^{2/3}, and "we can conclude lim g_ii(t) = 0". This source is better than the thesis cited in MIXMASTER, and it includes type VIII. Script, item 4 (another initial datum): the largest later value of all a_i decreases 0.95, 0.34, 0.25, 0.087. So an argument that needs an isometry whose displacement grows without bound does not apply. The bounce computation in MIXMASTER 1.2 is a heuristic approximation, consistent with this.

## 3. Controls

### 3.1 Taub–NUT — escapes, but MIXMASTER describes the reason **incorrectly**
MIXMASTER, Section 4, first row: "The state converges to a flat point Tᵢ." This is false as stated. Near the horizon a₁ ≈ κ(t−T₋) and a₂ = a₃ → const > 0, so N₁ → 0 but **N₂ = N₃ → a nonzero constant**. Script, item 1 (m = 1, l = 0.7): exponents (1,0,0), N → (0, 0.315, 0.315) in units of 1/θ, and a₁θ → 3.17. The state converges to a point of the line of flat type VII₀ states over Tᵢ, and not to a point of the Kasner circle.
Consequences:
- Lemma 2 fails, as claimed: there is no limit point on the circle with distinct exponents.
- Lemma 3 fails too: a₁/τₙ stays bounded, so the unit ball does not embed, and causal curves can go around the Hopf circle.
- The limit is flat, so (*) gives no contradiction.
- The theorem is not affected. The table must be corrected. The same correction applies to NUT solutions in type VIII.

### 3.2 Is "not locally rotationally symmetric" the exact hypothesis?
In type IX, yes. The locally rotationally symmetric vacuum solutions are the Taub–NUT solutions ([R00]; Chruściel–Rendall gr-qc/9410040), which extend smoothly. All others satisfy Lemma 2. So for left-invariant vacuum data on SU(2): *the development has a continuous extension if and only if the data are of Taub–NUT type.*
In type VIII, no. The solutions in Except, if any exist, are not covered. Their known limit points on the circle are Qᵢ and Tᵢ. The type II limits between them are locally rotationally symmetric, of Petrov type D, with a principal null geodesic congruence along the axis, so (*) can hold there. By [B] Theorem 4, limsup δᵢ > 0 in Exceptᵢ, so there are also limit states off 𝒜 with two nonzero N of opposite sign (type VI₀). There one product N_jN_k does not tend to 0, and the embedding in Lemma 3 fails in the form given. I did not investigate whether such centers can be used on the universal cover.

### 3.3 Other rows
Flat Kasner (1,0,0) and Kasner (−1/3,2/3,2/3): correct. The remark on types I, II, VI₀ in Section 4 is a sketch: **not checked**.

## 4. Not checked
The proofs of [R99], [R00], [B], [GLS], the recollapse theorem of Lin and Wald, and Li's construction; the numerical item 2 of `feedback/mixmaster/check.py` (code read, output read, not run again); Section 6 (Lean); Klinger's thesis (not opened; replaced by 2.12).

## 5. The theorem I would sign

> **Theorem.** *Let (M,g) be the maximal globally hyperbolic development of left-invariant vacuum data on G, or its quotient by a discrete cocompact subgroup Γ ⊂ G acting by left translations. Extensions are smooth isometric embeddings onto a proper open subset of a connected Hausdorff manifold of the same dimension with continuous Lorentzian metric.*
> *(IX) G = SU(2). If the data are not locally rotationally symmetric (that is, not of Taub–NUT type), then (M,g) has no extension.*
> *(VIII) G = the universal cover of SL(2,ℝ). If the solution belongs to the class Attract of Brehm, arXiv:1606.08058v1, Theorem 4, then (M,g) has no extension. This class is open and dense, and its complement has Lebesgue measure zero.*

*Inputs.* IX: Ringström gr-qc/0006035, Theorem 19.2 (limit set) and Theorem 1.1 (incompleteness); Galloway–Ling–Sbierski arXiv:1704.00353, Lemma 3.2. VIII: Brehm, Theorems 2, 4, 5; gr-qc/0006035, Theorem 1.1 (future completeness); arXiv:1704.00353, Lemma 3.2 and Theorem 3.6. *Method:* hexagon:2612.05769v1, proof of Theorem 10.3.

**Novelty status.** The argument is that of Li, who applies it to other oscillating vacuum solutions under an assumption of particle horizons. With Brehm's horizon theorem it already gives almost every solution of types VIII and IX, although no text found says so. New here, as far as this search shows: homogeneity makes the horizon assumption unnecessary, so the result covers every type IX vacuum solution that is not locally rotationally symmetric, and all of Attract in type VIII. Whether solutions without horizons exist in these classes is not known. The statement for types VIII and IX was not found in the channels of 1.2. This is a search result, not a claim of priority.

## 6. One line

**May the project state the theorem? Yes: "Every Bianchi IX vacuum solution that is not locally rotationally symmetric, and every Bianchi VIII vacuum solution in Brehm's class Attract, is inextendible with continuous metric, also after passage to compact quotients; one derivation and one AI review, no human referee; method of Li (hexagon:2612.05769, Theorem 10.3), with his horizon assumption replaced by homogeneity; inputs of Ringström, Brehm, and Galloway–Ling–Sbierski not re-proved." Not permitted: "the generic vacuum singularity", "all Bianchi VIII solutions", or "a new method".**
