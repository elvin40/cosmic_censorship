# Dynamics near the flat Kasner state (P1) and local silence (L): an entry result, a flux criterion, and what remains (2027-01-01)

> **Review (2027-01-01).** See `REVIEW_FLAT_KASNER.md`. Theorems 1 and 2, Corollary 3, and Example 5 hold with corrections: Theorem 2 needs finite flux mu_0 (the control "flat FLRW excluded" is false without it; de Sitter in the flat slicing is a counterexample); the integrand is N(tr K - K(v,v)) with |v| < 1; the criterion cannot decide weak null singularities, where extensions with locally integrable connection exist; Corollary 3 is independent of the preprint (input: Ringstrom, Ann. Math. 2009), and its C^2 version is arXiv:2308.00080v4, Theorem 2.1; in Example 5 read "fraction of the harmonic label measure". Proposition 6 stays conditional.

**Link to WCC/SCC:** strong cosmic censorship for generic vacuum data without symmetry, 3+1 dimensions, continuous extensions, toward a spacelike singularity. Conditional on one preprint, the campaign has "most observers cannot be continued through the singularity" for an open set of data. "All observers" needs two open statements: (P1), dynamics near the flat Kasner state, and (L), local silence. A proof of both gives the first statement of SCC type for all observers on a generic subset of an open set of data without symmetry.

**Result:** does not close (P1). Does not close (L).
**Implication:** two parts of the problem are now smaller. (i) If the connection of the extension is locally integrable (this contains the class "continuous metric, locally square-integrable connection"), one divergent integral along a positive measure of curves replaces the arithmetic block of (P1) and the label map of (L). (ii) A part of the regime that OPEN_SET_GLUING called uncontrolled is controlled by Theorems 20.1, 22.1, and 23.1 of the preprint. The statement for all observers stays open.
**Verdict: bad for the target (both statements stay open, and the pure volume route is refuted by an example); good for the partial results (Theorems 1 and 2 do not depend on the preprint); neutral for the conjecture.**

One author (AI), one session, no second reader. [P] = hexagon:2612.10818v2 (1798 pages, declared as primarily AI-generated, not refereed), fetched again, deleted at the end. Levels: **PROVED HERE** (not refereed; "from [P]" = conditional on named statements of [P]), **CITED** (text opened), **OUTLINE**, **HEURISTIC**, **OPEN**, **REFUTED**. The singularity is in the future. Contraction is positive: K(X,Y) = −g(∇_X n,Y), θ = tr K, n the future unit normal. Script: `flat_kasner/check.py`.

## 0. Results

| no. | statement | level |
|---|---|---|
| 1 | Theorem 1. If a continuous extension has spacelike tangent planes on a boundary set of positive measure, then a positive measure of maximizing normal geodesics is incomplete with volume density that does **not** tend to 0 | PROVED HERE |
| 2 | Theorem 2. In harmonic time, an extension with Γ ∈ L¹_loc forces lim inf ∫(κ − k(v,v)) dt < ∞ for almost every vertical curve of a boundary chart. No assumption on curvature, silence, or labels | PROVED HERE |
| 3 | Corollary 3. For **every** smooth T³ Gowdy solution, such an extension through t = 0 requires asymptotic velocity exactly 1 on an open interval of angles | PROVED HERE from two quoted statements |
| 4 | Theorem 4. For data of [P], Theorem D, no event near a compact part of a boundary chart lies on the record of a selected label. So the labels of each tube finally lie in the complement, which has volume < ε | PROVED HERE from [P] |
| 5 | "Good labels have volume fraction > 1 − ε at every stage" excludes a boundary chart | REFUTED (Example 5) |
| 6 | Proposition 6. Blocks with ratio u from the stop value r(Q)^ω up to Q^{10ζ} satisfy the entry conditions of [P], Theorem 20.1. The passage is then close to an exact Gowdy solution until its speeds are bounded by an absolute constant, or for all time | PROVED HERE from [P] |
| 7 | Conditions "twist ≈ h^{3/2}" and "k₂₃ = 0" belong to Theorem 24.1 only. The Gowdy comparison does not need them | PROVED HERE (comparison of statements) |

## 1. Spacelike boundary points and volume density

**Chart (CITED: FULL_SCC_REDUCTION Lemma 2.1; Galloway–Ling–Sbierski arXiv:1704.00353, Lemma 3.2, Corollary 3.7).** At a future boundary point of a continuous extension (M̃,g̃) of a globally hyperbolic M there are coordinates (s,z), a ball D ⊂ ℝ³, and a Lipschitz f with W = {−d₀ < s < f(z), z ∈ D} ⊂ M, graph f ⊂ ∂M, ∂_s uniformly timelike and future directed. A *line* is a curve z = const in W. It is future inextendible in M. A past directed causal curve in the chart that starts in W stays in M.

For p ∈ M let τ(p) be the supremum of the lengths of future causal curves from p.

> **Lemma 1.1 [PROVED HERE].** *Let f be differentiable at z₀ with spacelike tangent plane. Then τ(s,z₀) ≤ C(z₀)(f(z₀) − s) for s near f(z₀). Also d(Σ₀,·) is bounded on the line near its end, and the pasts of its points meet Σ₀ in one compact set.*

*Proof.* Use linear coordinates x with g̃(q₀) = η, q₀ = 0. Near 0, W = {x⁰ < a·x + o(|x|)}, |a| < 1. Start at p = −hw, w = ∂_s timelike. A future causal curve from p has x = −hw + (σ,y), |y| ≤ (1+ε)σ. It stays below the graph as long as it is in the chart, since graph points are not in M. So σ ≤ (|a|+2ε)(1+ε)σ + Ch, hence σ ≤ C′h. So the curve never leaves a small box, and its length is ≤ C″h. To the past, causal curves from p cross {x⁰ = −h′} in a compact set {|x| ≤ (1+ε)h′} that is below the graph for small ε. This set is a compact subset K of M, and d(Σ₀,p) ≤ Ch′ + max_K d(Σ₀,·). ∎

> **Theorem 1 [PROVED HERE].** *Let M be globally hyperbolic with Ric(V,V) ≥ 0 for timelike V (vacuum is included), Σ₀ a smooth spacelike Cauchy surface, and M̃ an extension with continuous metric that has a boundary chart in I⁺(Σ₀). Let S ⊂ D be the set where the tangent plane of the graph is spacelike. For x ∈ Σ₀ let J(x,·) be the volume density of the normal geodesic ν_x up to its cut parameter s\*(x). If |S| > 0, then the set of x for which s\*(x) < ∞, ν_x is inextendible at s\*(x), and J(x,s) has a **positive** limit at s\*(x) has positive measure.*

*Proof.* J^{1/3} is concave in s (Raychaudhuri), so limits exist. By Lemma 1.1 and Egorov's theorem take S′ ⊂ S, |S′| > 0, with one constant C₀, d(Σ₀,·) ≤ m, and one compact set K₀ ⊂ Σ₀ of feet. Put A_r = {z ∈ S′, f(z) − r/C₀ < s < f(z)}. Then Vol(A_r) ≥ c|S′|r, and τ ≤ r on A_r. Each p ∈ A_r is ν_x(s) with s = d(Σ₀,p), x ∈ K₀ (maximizing normal). Since τ(ν_x(s)) ≥ s\*(x) − s,
 c|S′| ≤ ∫_{K₀} dA(x) · r⁻¹∫_{s\*−r}^{s\*} 1_{A_r}(ν_x(s)) J ds.
The inner average is bounded, since J ≤ (1 + m sup|θ|/3)³. If s\*(x) = ∞ it is 0. If ν_x(s\*) is a point p\* of M, then τ ≥ τ(p\*) > 0 on ν_x before s\*, so it is 0 for r < τ(p\*). In the remaining case its upper limit is at most lim J. Dominated convergence gives c|S′| ≤ ∫ lim J over the remaining set. ∎

- **Consequence.** If J → 0 along almost every maximizing incomplete normal geodesic, every boundary chart is null at almost every point. Statement S1 of FULL_SCC_REDUCTION (spacelike contact is not generic) follows if this holds for generic data. This is a statement on the development alone.
- J has a positive limit only if ∫(s\*−s)|σ|²ds < ∞, σ the shear. **A bound |σ| ≥ c/(s\*−s) on a set of infinite logarithmic measure gives J → 0. This covers all Kasner states, the flat one included.** So long epochs do not matter here.
- *Compared with* Chruściel–Klinger arXiv:1801.06037 (opened): they assume infinite diameters ("expanding singularity", Definition 2.4) and obtain "null wherever differentiable". Theorem 1 uses volume. It gives almost every point, and it assumes nothing on diameters.
- Null boundary charts are not excluded by Theorem 1. By silence one expects no null segment, but a Lipschitz graph can be null almost everywhere without null segments.

## 2. A flux criterion in harmonic time

Setting: a smooth function t with □t = 0 and timelike gradient on a region 𝓡 that contains J⁻(W)∩J⁺(Σ₀). This is the time of [P]. N is the lapse, n = N⁻¹∂_t at fixed labels, k = N K, κ = tr k. The measure dμ = dσ/N on slices is invariant along the normals (□t = 0). Put μ₀ = μ(J⁻(W)∩Σ₀), assumed finite (true for compact Σ₀). Assume that t tends to the same limit t\* ≤ ∞ along all lines over D.
Along a line let E = −g(∂_s,n), u = ∂_s − En, v = u/E, so |v| < 1.

> **Lemma 2.1 [PROVED HERE; checked symbolically on an inhomogeneous harmonic function].**
> (2.1) d ln(EN)/ds = −E(θ − K(v,v)) − g(∇_{∂_s}∂_s, n)/E, *and* dt = (E/N) ds.

*Proof.* dE/ds = −g(∇_{∂_s}∂_s,n) − g(∂_s,∇_{∂_s}n). With a = ∇_n n = grad ln N (along the slice), ∇_{∂_s}n = Ea + ∇_u n, so the last term is −E a(u) + K(u,u). Harmonic time gives n(ln N) = −θ. So d ln N/ds = −Eθ + a(u). **The terms a(u) cancel.** ∎

> **Theorem 2 [PROVED HERE].** *Let the interior Christoffel symbols in the boundary chart be integrable on W. This holds if g̃ is continuous and its connection is in L¹_loc, in particular in L²_loc, and for locally Lipschitz g̃. Then for almost every z ∈ D, along the line over z,*
> (2.2) lim inf_{t→t\*} ∫^t (κ − k(v,v)) dt′ < ∞.
> *So there is no such extension if each boundary chart has a set of lines of positive measure on which the integral tends to +∞.*

*Proof.* The second term in (2.1) is at most C|Γ|, since the chart components of n are at most CE. By Fubini ∫|Γ|ds =: c(z) < ∞ for almost every z. Integrate (2.1): EN ≤ C(z) exp(−I(t,z)), I the integral in (2.2). The lines cross the level set of t once. Its area element is √|det g̃| dz/E, so its μ-measure over D is ∫_D √|det g̃| dz/(EN) ≤ μ₀, because distinct points of one level lie on distinct normals. So ∫_D C(z)⁻¹ e^{I(t,z)} dz ≤ C μ₀ for all late t. Apply Fatou's lemma. ∎

**What the integrand is.** κ − k(v,v) ≥ κ − λ_max = the sum of the two smaller contraction rates (if λ_max ≥ 0). In a Kasner state with ratio u this is κ/(1+u+u²) > 0. It is 0 only for the flat state with v aligned to the contracting axis and |v| → 1. In general κ − λ_max ≥ −(2/3)N²R₊/κ for κ > 0, R the scalar curvature of the slice. [PROVED HERE, elementary; sampled in `check.py`]

> **(W) [OPEN].** *For generic data in the open set: each boundary chart has a set of lines of positive measure along which ∫(κ − k(v,v)) dt → ∞.*

By Theorem 2, (W) together with the setting above excludes every extension with connection in L¹_loc toward the singularity. (W) is weaker in kind than (P1) with (L): no digits, no admissible block, no limit label, no condition on neighboring labels. Long flat epochs contribute positively. A wait of bounded ratio and κ-length ≥ 1 contributes ≥ c(u). What must be excluded is a tube in which almost every line finally stays at the flat state, with finite total loss of transverse area. (W) needs a lower bound of the negative part also; (2.2) has no sign assumption.

**Controls.** Flat Kasner (extendible): in the Minkowski chart EN is constant along generators and (2.2) holds with a finite integral. Flat FLRW, n ≥ 2: the integrand is ≥ κ(n−1)/n, excluded. n = 1: the integrand tends to 0 for |v| → 1, no exclusion; extensions exist there.
*Relation to earlier work in this project:* astra/ROUND4_VOLUME 45.1 compares volume and tilt in the same class, with sup over slices of N(‖S‖+|a|). New: the harmonic measure removes the acceleration, and the sup is replaced by the rate along each line. So infinitely many good waits on a line are sufficient, whatever happens elsewhere on the slice.

### 2.1 Test: all T³ Gowdy solutions
> **Corollary 3 [PROVED HERE, from Ringström, Ann. Math. 170 (2009) 1181, Proposition 1, as quoted in LEAN_GOWDY_NP 1.2, and [P], Theorem 6.1].** *Let g be a smooth T³ Gowdy vacuum metric on (0,∞) × T³. Suppose that it has an extension with continuous metric and connection in L¹_loc with a boundary point at t → 0. Then v_∞ ≡ 1 on a nonempty open interval of angles. No genericity is assumed.*

*Proof.* τ = −ln t is harmonic and μ is finite on the torus. With |U|² = P_τ²+e^{2P}Q_τ² and |J|² = e^{−2τ}(P_θ²+e^{2P}Q_θ²), κ = (3+|U|²+|J|²)/4. The eigenvalues of k are (1±|U|)/2 and κ − 1. So κ − k(v,v) ≥ min{((|U|−1)²+|J|²)/4, 3/4} ≥ 0 (k(v,v) ≤ max(λ_max,0) for |v| ≤ 1, and κ ≥ 3/4). Hence I is nondecreasing, and by Theorem 2 it is bounded for almost every line.
On a line |dθ/dτ| ≤ e^{−τ}, so θ → θ_∞(z), continuous in z, and the line stays in the cone |θ−θ_∞| ≤ e^{−τ}. There |U| → v_∞(θ_∞), |J| → 0 uniformly. So v_∞(θ_∞(z)) = 1 for almost every z.
*(i) θ_∞ is constant on D.* Then μ(level ∩ W) ≤ Ce^{−τ} → 0. But EN ≤ C(z) gives μ ≥ c∫C(z)⁻¹dz > 0. Contradiction.
*(ii) θ_∞(D) contains an open interval 𝒥.* The set {v_∞ ≠ 1}∩𝒥 has no interior, since its preimage would be open and not empty. {v_∞ < 1} is open (v_∞² is a decreasing limit of continuous averages), so v_∞ ≥ 1 on 𝒥. By [P], Theorem 6.1, v_∞ is continuous on 𝒥, and so v_∞ ≡ 1. ∎

For Ringström's generic set this agrees with LEAN_GOWDY_NP (there for all continuous extensions). New here: no generic condition, in the smaller class of extensions. Example 5 shows that the exceptional case occurs.

## 3. The measure argument for (L)

> **Theorem 4 [PROVED HERE, from the inputs of OPEN_SET_BKL Theorem 1].** *Let d be a datum of [P], Theorem D, 𝒢 its compact set of selected labels, M̃ a continuous extension, D′ ⊂ D compact. Then there is δ > 0 such that no event (s,z), z ∈ D′, f(z) − δ < s < f(z), lies on the normal of a label in 𝒢 inside the blocks of its record.*

*Proof.* If not, there are such events p_j = (s_j,z_j) with f(z_j) − s_j → 0, labels ξ_j ∈ 𝒢, z_j → z, ξ_j → ξ ∈ 𝒢. The p_j leave each compact set of M, so their stage tends to ∞. By the confinement step of that Theorem 1, the part of the line over z_j before p_j is within CQₙ of ξ_j at each earlier stage n. For fixed n pass to the limit: the line over z is within C′Qₙ of ξ at stage n. So it arrives at ξ, and it ends at (f(z),z). This contradicts Theorem 1 of OPEN_SET_BKL. ∎

So each tube finally has all its labels in the complement of 𝒢. If ∫(κ − k(v,v))₋dt < ∞ on almost every line, and the connection is integrable, the proof of Theorem 2 also gives a **positive lower bound** for the μ-measure of the labels of the tube. So holes whose total measure tends to 0 cannot carry a tube. Only a fixed hole, present from a finite stage on, can.

> **Example 5 [PROVED HERE]: volume fractions do not exclude an extension.** *For each ε there is a smooth vacuum development with T³ slices in which the labels outside a set of volume fraction < ε tend to nonflat Kasner states, and which has a smooth extension through the singularity.*

*Proof.* Polarized T³ Gowdy solutions are parametrized by asymptotic data (v,φ) with ∫vφ′dθ = 0 (Isenberg, arXiv:1505.06390, Section 4, quoted from REVIEW_SCC_CASES). Take φ = 0, and v smooth, v = 1 on an interval of length < ε, 0 < v < 1 elsewhere. By uniqueness and finite speed P = τ exactly in the domain of dependence of this interval. There the metric is, up to constants, −dt²+dθ²+dσ²+t²dδ². With w = t², y = δ − ln t this is dw dy + w dy²+dθ²+dσ², smooth across w = 0. ∎

This solution is symmetric and not generic. It shows that the two inputs "most labels are good" and "the spacetime volume is small" are not sufficient. Genericity or the dynamics in the hole must enter. **So the proposal to bypass (P1) by volume alone is refuted.** Theorem 1 does not conflict: this boundary is null.

## 4. The passage near the flat state

### 4.1 What the theorems of [P] require (texts opened)

| theorem of [P] | entry conditions | conclusion |
|---|---|---|
| 20.1 | on a fixed label box: X = h²∂_x, X_⊥ = O(h⁴), U − U_T = O(h), c,d = O(h²), mixed fields V = O(h^{5/2−1/100}), polynomial bounds on frame and density; for the vacuum fit c − \|d\| ≥ c₀h³ | solution to t = θh⁻²; equal to an exact Gowdy family up to O(e^{−b/h²}) |
| 22.1 | the same | comparison to s = h²t ≤ S, each fixed S; error e^{−b₀/h²} |
| 23.1 | fitted G, g±b ≍ 1 on the segments | continuation to the first s₁ with s₁−s₀ = ϵΛ(s₁), Λ = h⁻²+∫(1+M²); error e^{−aΛ}; M(s₁) ≤ Cϵ^{−1/2}. If s₁ does not exist, the speed converges to some v, v² ≥ 2(ϵ⁻¹−1) |
| 24.1 | (24.1): shear e^{iφ}(hx + i h^{3/2}η + …), transverse plane with errors h^{3−ρ} | return to the **same class** at a smaller scale |

c = area rate, M = largest area-normalized current on the light cone of the label (times 1/√2).
**Answer to the question on Theorem 24.1.** The conditions "twist ≈ h^{3/2}" and "k₂₃ = O(h^{3−ρ})" are needed to *return to a shear reversal*. They are not in 20.1, 22.1, 23.1. There the transverse shear is any symmetric trace-free 2×2 matrix of size O(h). So a Gowdy comparison avoids them. It was not used in OPEN_SET_GLUING, and its sentence that [P] "has no estimate" after the stop is too strong.

### 4.2 Ordinary blocks enter Theorem 20.1

> **Proposition 6 [PROVED HERE, from [P], Propositions 75.1, Theorems 20.1, 22.1, 23.1].** *Let an ordinary step end with outgoing ratio v, r(Q₊)^ω < v ≤ Q₊^{10ζ} (so [P] stops by (81.4)), at a label where Proposition 75.1 gives an outgoing chart. For Q₀ large:*
> *(a) The chart satisfies (20.1) with h ≍ 1/v, and c − |d| ≥ c₁h², on a box about the label.*
> *(b) The solution continues near this label, within e^{−aΛ} of an exact Gowdy solution in the long direction, either for all time with speed tending to a constant ≥ (2(ϵ⁻¹−1))^{1/2}, or through an interval of Gowdy time of length ≥ c h⁻² on which M ≤ M₀, M₀ an absolute constant.*
> *(c) In the second case this interval contains a unit interval of Gowdy time on which, in mean square on the cone, |J| ≤ η(h) and ||U| − v̂| ≤ η(h) for a constant v̂ ≤ 2M₀, with η(h) → 0 for h → 0. So the contraction rates are close to those of one Kasner solution of speed v̂.*

*Proof.* (a) The chart has radius 20e^{a₊}, a₊ > v. Its derivatives are O(e^{−a₊}) per order, and its brackets are O(e^{−a₊}), up to the discrepancy e^{−Q₊}. The bound V(v) ≤ Q₊^{10ζ} ≤ J₊ keeps the condition a ≥ P\*(J+J₊+V+V(v)). In the unit κ = 1 the state is diag(1/(1+v), −1/v, −1)(1+O(1/v)) in the sign of [P], so U − U_T = O(h), c = κ/(1+v+v²) ≍ h², and the shear is O(h). Use labels with X = h²∂_x and transverse unit h⁻⁴. The box has optical size O(v⁴) ≪ e^{a₊}. A label derivative costs a power of v. All remaining terms are ≤ v^C e^{−a₊} ≪ h^{10}, and the density is constant up to such an error.
(b) c ± d ≥ c₁h² is preserved by the area equations, so g ± b ≍ 1 on fixed intervals of s. G decreases like the area, so for s₀ large the segment is inside the box. Apply 22.1 and 23.1. Let s′ be the first section with s′−s₀ = (ϵ/2)Λ(s′). There (1+M²)ϵ/2 ≤ 1. M is nonincreasing up to e^{−aΛ} (proof of 23.1). Since s₁−s₀ = ϵΛ(s₁) ≥ 2(s′−s₀), the interval [s′,s₁] has length ≥ (ϵ/2)h⁻². Gowdy time is ∫c ds, c ≍ 1. If s′ does not exist, neither does s₁.
(c) For the exact solution the average ⟨(|U|²+|J|²)/2 + sU·J⟩ on the cone is nonincreasing with rate −⟨|J|²⟩ ([P], Section 6.1), and it is in [0, M₀²]. So some unit interval has ∫⟨|J|²⟩ ≤ C h². For h → 0: F = U·J → 0 in L², and with e = (|U|²+|J|²)/2, e_τ = DF − |J|², F_τ = De − F show that weak limits of e are constant. e+F and e−F each have a bounded derivative along one characteristic family (D = e^{−τ}∂_θ), so the weak limit of (e+F)(e−F) = e² − F² is the product of the weak limits. So e converges strongly. ∎

- **Meaning.** A long epoch ends. The mechanism: along the long axis the two small rates satisfy c > 0, so the transverse area decreases, at rate about 1 in s. In area time the speed on the light cone is bounded, and the mean energy of the cone can only decrease. Gradients e^{−τ}∂_θ are damped.
- This removes the stop (81.4) for ratios in the stated range when the ratio is large. It uses no condition on the twist.
- *Larger ratios [OUTLINE].* The same count permits ratios up to about e^{a/4}: gradients e^{−a} ≤ h³, transverse unit h⁻⁴ ≤ e^{a}. The outgoing chart of 75.1 is not stated for such ratios, since a ≥ P\*(V) fails. In the unit κ = 1 no large number occurs, so I expect that 75.1 can be restated. For still larger ratios take h = e^{−a/3} and permit the shear to have zeros. Then c − |d| ≥ c₀h³ fails only near {shear = 0}, a set of codimension two.
- *Ratios near 1 [OPEN].* A stop with V(v) large because v is near 1 needs one more ordinary step at a ratio near 1.

### 4.3 In the Gowdy class itself
> **Proposition 7 [PROVED HERE, from the quoted theorems].** *For each solution in Ringström's open dense set 𝒢_c, every ball of labels contains labels with limit velocity v_∞ ∈ (0,1), that is, nonflat Kasner limits with bounded ratio. For an arbitrary smooth Gowdy solution and an open interval of angles, either some open subinterval has v_∞ < 1, or the solution is asymptotically polarized there: Q + ie^{−P} tends to one point ([P], Theorem 6.1).*

So spikes do not obstruct the first part of (P1) in this class. The exceptional case has open intervals and infinite codimension in the asymptotic data, not codimension one.
**Transfer to data without symmetry [PROVED HERE].** A nonflat state with v_∞(θ₀) ∈ (0,1) gives, at a finite time, a box of any prescribed size and accuracy near a nonflat Kasner state. By Cauchy stability the same holds for each vacuum datum near the Gowdy datum, without symmetry. The neighborhood depends on the ball and on the accuracy. So this does not give density in the open set of [P].

### 4.4 The exact distance to (P1)
(P1) asks for a box of fixed optical radius over O within e^{−L} of a Kasner state with ratio near K_A, and a limiting angle whose range meets E_A. After Proposition 6 the following are missing:

1. **(G1) Derivatives.** *On the interval of bounded speed the exact Gowdy fit satisfies |D^i(U,J)| ≤ C_i, i ≤ M, at some section that leaves a length → ∞.* In the proof of 23.1 the fields are bounded in C^k by e^{δΛ/10}, and ϵ is chosen after δ. The damping e^{−iτ} acts for a time of order ϵΛ. So it does not remove e^{δΛ/10} with this order of constants. With (G1) part (c) holds in C^M.
2. **(G2) Speed near 1.** v̂ near 1 is the flat state again, with a new long axis in the old transverse plane. Then the passage starts again, with a new scale. It must be excluded that this repeats at all labels of O. In the Gowdy class this is the case v_∞ ≡ 1 of Corollary 3.
3. **(G3) Entry** for ratios above Q^{10ζ}, for ratios near 1, and near {shear = 0}.
4. **(G4) Arithmetic.** The range of the limiting angle over the box must meet E_A for the A for which L ≥ L(A,M). If the angle is constant and rational on O, a perturbation by gluing (OPEN_SET_GLUING Lemma 1) is the natural tool [OUTLINE].
5. Zeros of the twist at ratios between A and r(Q)^ω are not treated here.

For (W) items 4 and 5 and the arithmetic in (P1) are not needed in this form. (W) needs (G1) in the weaker form "pointwise along lines", (G2), (G3), and control at every line of a tube.

## 5. Status of the two statements

| statement | status |
|---|---|
| (P1) | OPEN; missing (G1) to (G4) |
| (L) | OPEN. Theorem 4 locates the labels of a tube in a complement of volume < ε, and Example 5 shows that this is not a contradiction by itself |
| replacement for both, connection in L¹_loc | (W), OPEN |
| spacelike contact | excluded at almost every boundary point if J → 0 along almost every incomplete maximizing normal (Theorem 1). Not verified for the data of [P] outside 𝒢 |

**Supported wording:** "In harmonic time, a vacuum development with compact slices has no extension with continuous metric and locally integrable connection through its singular end if, in each boundary chart, the integral of (mean contraction minus contraction in the direction of motion) diverges on a set of curves of positive measure." "For every smooth T³ Gowdy solution such an extension requires asymptotic velocity identically 1 on an open interval." "Conditional on hexagon:2612.10818v2, ordinary blocks with ratio between the stop value and a small power of the scale pass the flat state close to a Gowdy solution until the speeds are bounded."
**Not supported:** "(P1)", "(L)", "no extension for generic data in an open set", "all observers".

**Next step:** prove (G1) by choosing ϵ before δ in the proof of Theorem 23.1, or by optical derivative estimates for the exact Gowdy fit that start from s₀. This gives a pointwise lower bound in (W) for each passage with |v̂ − 1| ≥ η.

## 6. Weak points and search record
1. Theorem 2 assumes that the gradient of t stays timelike in the past of the chart and that t has one limit on all lines. For the data of [P] this is known along records only. In (W) it is part of the statement.
2. Theorem 2 concerns connections in L¹_loc. For extensions with only continuous metric use BKL_CONDITIONAL Theorem 1, which needs smooth rescaled limits.
3. Corollary 3 uses [P], Theorem 6.1, only in case (ii) with v_∞ ≥ 1. I read its proof in part. The proposition of Ringström is quoted from project files; I did not open the journal text in this run. The same holds for Isenberg's parametrization in Example 5.
4. Proposition 6 combines statements from distant sections of [P]. I compared the hypotheses (20.1), (23.1), (75.2) and did not check their proofs. The step "C_J with V(v) ≤ J₊" in (a) and the constants in (b) need a second reader.
5. Sections of [P] read: 2 and 5 in part, 6 (6.1 closely), 19 and 20 (statements, 20.1 closely), 21 (statement and proof), 22 (statement, first estimates), 23 (statement and most of the proof), 24 (statement and start), 75 (statement), 81, 83, 84, 85, and 92 in part. **Not read, although requested:** 7 to 18 beyond the openings of 7 and 9, 25 to 30, 74, 76 to 80, 82, 105 to 118, and 404 to 408 (74 to 84 and 105 to 118 are used through OPEN_SET_GLUING).

*Search (2027-01-01).* arXiv interface, 5 abstract queries: inextendibility with volume (7 records), mean curvature (2), square integrable (1), and spacelike with continuous metric (2); cosmic censorship with spacelike and inextendibility (2). Hexagon search page: "inextendibility" (8 titles read); four longer queries returned no record. Web: 2 searches. Opened in part: arXiv:1801.06037, 1704.00353; hexagon:2612.02729v1 (T² symmetry with twist, class W^{1,4}; its abstract "leaves the general square-integrable case open"), 2612.13116v2 (Kasner-like, exponents < 1, volume of causal diamonds), 2612.12931v2, 2612.02703v1 (abstracts). Titles only: arXiv:2507.23097, 2508.03263, 2308.00080, 2609.05167. I found no statement of Theorem 1, Theorem 2, or Corollary 3 outside this project. This is a search result and not a claim of priority. A test of Theorem 2 in the twisted T² class is natural; there the logarithm of the area is not harmonic, and I did not examine it.
