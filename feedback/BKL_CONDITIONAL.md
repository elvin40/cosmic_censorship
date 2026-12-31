# "BKL behaviour implies no continuous extension through the singularity": a conditional theorem without symmetry (2026-12-31)

One author (AI), one session, no second reader. Levels: **PROVED** (argument here or in the named project file, not refereed); **OUTLINE**; **CITED** (text opened, its proof not checked); **OPEN**.

**Link to WCC/SCC.** Strong cosmic censorship for generic vacuum data in 3+1 dimensions, without symmetry, for extensions with continuous metric, in the direction of a spacelike singularity. Generic singularities are expected to oscillate (BKL). This is not proved. This file reduces the continuous-extension statement at such a singularity to one asymptotic statement. Nothing here concerns weak censorship, the expanding direction, or null singularities inside black holes.

## 0. Result

1. **Theorem 1 [PROVED].** Vacuum, closed Cauchy slices, no symmetry. If along each timelike curve into the past end *some* sequence of rescalings converges to *one* suitable nonflat model on a box of fixed rescaled size, then no continuous extension to the past exists. No particle horizons, no rate, no bound on the boost, and no statement on other times are needed.
2. **Which limits are suitable [PROVED].** Suitable: Kasner with three distinct exponents, and every vacuum Bianchi II solution that is not locally rotationally symmetric. Not suitable: flat Kasner. Suitable except in two null directions: Kasner (−1,2,2)/3. The exact condition is that no null geodesic of the limit follows a principal null direction of its Weyl tensor.
3. **Theorem 2 [PROVED from (S), (Hom)].** With particle horizons, it is sufficient that the good points of the singularity are **dense**. "Almost every timeline", which is the wording of BKL, is more than enough. So spikes on a set with empty interior do no harm.
4. **Corollary 3.** BKL in the form (X) of Section 4 implies strong censorship toward the singularity, continuous class.
5. **State of (X).** Known for no open set of vacuum data in 3+1 dimensions. A preprint of December 2026 (hexagon:2612.10818v2, AI-generated, not refereed) claims open sets of data without symmetry for which the oscillation occurs at singular points of relative volume > 1−ε. What is missing there for our conclusion is density of the good points, not full measure of another kind (Section 5).

**Implication:** a proof of BKL needs to deliver much less than BKL for this use: one good time sequence at a dense set of singular points. **Verdict: good as a reduction, neutral for the conjecture itself, since (X) is open.**

**What is not new.** The four-point argument and its treatment of the null case are Li's (hexagon:2612.05769v1, Theorem 10.3, which lists its local assumptions). New here, as far as the searches in Section 7 show: no horizon assumption, the criterion for the limits, the dense-set theorem, and the formulation for general data.

## 1. Setting and hypothesis (H)

(M,g): smooth vacuum, globally hyperbolic, dimension 4, with a time function t: M → (0,T), t → 0 to the past, whose level sets are **closed** Cauchy surfaces. An extension is a C¹ isometric embedding onto a proper open subset of a connected Hausdorff 4-manifold with continuous Lorentzian metric g̃. ∂⁻M = the end points in the extension of past directed timelike curves of M that leave M.

A **past end** is a past directed timelike curve γ in M with t → 0.

> **(H) at γ.** There are points bₙ ∈ γ with t(bₙ) → 0, numbers τₙ > 0, a fixed δ > 0, and embedded charts (s,X) about bₙ on the box s ∈ [1−δ,1], |X| < δ, bₙ = (1,0), with
> (i) the slices s = const of the box lie in level sets of t, with s increasing in t;
> (ii) gₙ = τₙ⁻²g → g_∞ in C¹, with curvature converging in C⁰, uniformly on the box; g_∞ is a smooth vacuum metric with ∂_s timelike and the slices spacelike;
> (iii) g_∞ is **suitable** at (1,0): its Weyl tensor is not zero there, and no null geodesic segment that starts at (1,0) to the past is tangent to a principal null direction at each of its points.

- (H) asks for a subsequence of times only. Between these times anything is permitted: spikes, long eras, times near flat Kasner states, unbounded curvature ratios.
- The boxes are in coordinates adapted to the slices ("comoving"). γ can be boosted without bound relative to them. **No uniformity in the boost is required.**
- (H) does not follow from pointwise bounds on metric components (`comparable_not_sufficient` in LEAN_PERTURBED.md). It is a statement on convergence.

### 1.1 Weaker variants
- **Bounded boost.** If the speed of γ relative to the box at bₙ stays below c < 1 along the sequence (in the sense that the segment of γ between s = 1−ℓ and s = 1 has a timelike chord in the limit), then (iii) can be replaced by "g_∞ is not flat near (1,0)". C¹ convergence with bounded curvature is sufficient in (ii). [PROVED, Step 5, timelike case]
- **Known limit direction.** In (iii) only the null directions that occur as limits of the chords of γ matter.
- **The boost cannot be assumed bounded.** Control: −dt²+t^{2p}dx² in 1+1 dimensions, 0 < p < 1, has a continuous extension (LEAN_FLRW.md), and all its rescaled limits are itself, hence not flat. By the first variant the axis of the extension chart must have unbounded boost there. In 1+1 dimensions a null geodesic has no transverse direction, so (iii) has no analog. So the null case is a real case, and it is where the transverse dimensions are used.

## 2. Theorem 1

> **Theorem 1 [PROVED].** *Let (M,g) be as in Section 1. If (H) holds at every past end γ, then ∂⁻M = ∅ in every continuous extension. If also ∂⁺M = ∅ (for example if M is future timelike geodesically complete), then M has no continuous extension.*
>
> *Local form: no past end at which (H) holds for all past ends with the same set I⁺(γ) can have an end point in an extension.* (Steps 2 to 5 use (H) only for a vertical axis that ends at the same point q.) The local form needs that the axis has the same I⁺ as γ; this is Lemma 4 (b).

The last sentence of the theorem uses Galloway–Ling–Sbierski arXiv:1704.00353, Lemma 3.2 (∂⁺M ∪ ∂⁻M ≠ ∅) and Theorem 3.6 [CITED].

*Proof.* It follows MIXMASTER.md, Section 3. I state what replaces homogeneity.

**Step 1.** Let q ∈ ∂⁻M, reached by the past directed timelike curve γ ⊂ M. γ is past inextendible in M: a limit in M would equal q. Since each level set of t is a Cauchy surface, t → 0 along γ. *(Homogeneity was used here in MIXMASTER; the Cauchy property is sufficient.)*

**Step 2 (axis).** Take a chart box B about q = 0, g̃(0) = m, ∂₀ timelike, that does not meet the compact slice {t = t₁}. Let W be the component of M∩B that contains the end of γ, oriented so that t increases along ∂₀.
*(P) A future directed timelike curve in B that starts in W stays in W.* If it leaves M at a first point, the part before it is future inextendible in M, so it meets {t = t₁}, which B excludes.
So the axis σ̂(v) = (v,0), 0 < v ≤ v₀, lies in W (join γ(σ) to it by straight segments). It is a past end: it is past inextendible in M, because its limit q is not in M. Apply (H) to σ̂. This gives bₙ on the axis.

**Step 3 (short diamonds).** Fix ℓ ≤ δ small, and let aₙ = the axis point at the level s = 1−ℓ. Follow a causal curve from bₙ to the past. In the box its speed |dX/ds| is ≤ C, uniformly in n, since the light cones converge. So it stays in |X| ≤ Cℓ until it reaches s = 1−ℓ. In particular this holds for the axis, so aₙ is in the box. By (i) a causal curve of M from aₙ to bₙ has t between t(aₙ) and t(bₙ). So **all** causal curves of M from aₙ to bₙ lie in the box in |X| ≤ Cℓ. No horizon and no global statement is used. For ℓ small this set lies in a convex normal neighborhood, uniformly in n (C¹ convergence and bounded curvature).
*(D) These curves lie, in the chart y, in a box of size 4Tₙ about aₙ, Tₙ = y⁰(bₙ)−y⁰(aₙ) → 0.* The proof is the open-closed argument of MIXMASTER Step 3: each such curve is deformed to the axis segment through causal curves with fixed ends, by geodesics in the convex neighborhood.

**Step 4.** As in MIXMASTER: rescale y about aₙ by 1/Tₙ. The metric tends to m, with no boost. So the time separations of points between aₙ and bₙ, divided by Tₙ, converge to Minkowski separations of the limits of their images. Let Dₙ be the gₙ-length of the geodesic αₙ from bₙ to aₙ. Then τₙDₙ/Tₙ → 1.

**Step 5.** αₙ → α, a nonconstant causal geodesic of g_∞ from (1,0), defined on [0,1]. Let F be minus the square of the exponential separation. For a unit vector eₙ ⟂ α̇ₙ(u) and Bₙ = exp(εDₙeₙ),
 Dₙ⁻²F(αₙ(t′),Bₙ) = (u−t′)² + ½ε²(Hₙ(t′)+o_ε(1)),
uniformly in n. This needs only a uniform modulus of continuity of the Hessian of F, which follows from C⁰ convergence of the curvature, because the Hessian is given by Jacobi fields. By Step 4 the second differences of the limit H are zero. So
 **(\*) ⟨R(e,k)k,e⟩ = 0 for all e ⟂ k = α̇, at each point of α.**
- *α timelike.* The four-point argument applies in the same way to the geodesic between any two chronologically related points of the limit diamond near (1,0): for these pairs Dₙ stays bounded below, and Step 4 holds for internal pairs. The chords fill an open set of timelike directions at each point of an open set, and (\*) is polynomial in k. So the sectional curvature form vanishes for all k there. Hence g_∞ is flat on this open set, whose closure contains (1,0). Contradiction to (iii), and also to the weaker hypothesis of 1.1. (With C¹ convergence and bounded curvature only: separations converge locally uniformly, so the limit separation on the diamond is isometric to a constant multiple of a Minkowski separation, and g_∞ is flat.)
- *α null.* For e ⟂ k modulo k, ⟨R(e,k)k,e⟩ is, in vacuum, a trace-free symmetric form on the 2-dimensional screen: the component Ψ₀ for k. It vanishes exactly if k is a principal null direction. So α follows principal null directions. This contradicts (iii). ∎

**Where vacuum is used:** only in the last item. With matter, (iii) must say that the full form (\*) is not zero along null geodesics.

## 3. Which limits are suitable

| limit g_∞ | suitable? | reason |
|---|---|---|
| flat Kasner (1,0,0), Minkowski | **no** | curvature 0. Taub–NUT has this limit and has a smooth extension |
| Kasner, three distinct exponents | **yes** [PROVED: Li, MIXMASTER Step 6] | type I. The four principal null directions have n_b = 0 and n_a²/n_c² constant, but on a geodesic this ratio is proportional to s^{2(p_c−p_a)} |
| Kasner (−1,2,2)/3 | **except along the axis** [PROVED] | a multiple of the identity on n^⊥ for d = (−4,2,2)/9 forces n = ± the first axis, and these two congruences are geodesic. (H) then holds for ends γ whose chords do not become null along the axis |
| Bianchi II, not locally rotationally symmetric | **yes** [PROVED, Lemma 3] | |
| Bianchi II, locally rotationally symmetric (from the state (−1,2,2)/3 to a flat state) | except along the axis | type D; the axis null directions are principal and geodesic. Other null directions not needed here and not checked |

> **Lemma 3 (closure) [PROVED].** *Let g be an analytic vacuum metric such that along each inextendible null geodesic some sequence of rescalings converges smoothly, on boxes about points of the geodesic, to Kasner metrics with three distinct exponents. Then g is suitable at each point.*

*Proof.* If (\*) holds on a segment of a null geodesic α, it holds on all of α, by analyticity. (\*) is invariant under rescaling and passes to the limit, with directions chosen convergent on the compact sphere. So a null geodesic of the limit Kasner metric satisfies (\*), a contradiction. If the Weyl tensor were zero at one point, then (\*) would hold there only; in this case choose the point of the box differently. For Bianchi II and Kasner solutions that are not flat it is never zero. ∎

For Bianchi II: a vacuum type II orbit joins two Kasner states. Both are in the set {flat points, (−1,2,2)/3 points} only for the orbits between Qᵢ and Tᵢ (MIXMASTER, Lemma 2). These are the locally rotationally symmetric ones. So every other orbit has an end with three distinct exponents. Null geodesics in type II solutions exist for all t, since the slices are complete and homogeneous. So Lemma 3 applies.

**Consequence.** Let 𝒜 = Kasner circle ∪ vacuum type II orbits, Cᵢ = the closed segment between Qᵢ and Tᵢ. Let the rescaled state along a timeline converge to 𝒜 and let its limit set ω be connected and invariant. **Then a suitable limit fails to exist only if ω ⊂ C₁, C₂, or C₃.** So the only thing to exclude is permanent approach to the Taub family. Repeated approach to the flat states, with arbitrarily long eras, is harmless. "Nonflat epochs infinitely often" is sufficient. The bound u ≤ golden ratio of MARGIN Theorem 5 is not needed; it gives in addition compactness of the limits.

## 4. Exceptional points: Theorem 2, and the form (X) of BKL

### 4.1 Labels
**(AS) Asymptotic silence.** M = (0,T) × Σ, Σ a closed 3-manifold with a Riemannian distance d, and causal curves satisfy |ẋ| ≤ h(t), ∫₀h dt < ∞. Put l(t) = ∫₀ᵗh. Each past end γ then has a **label** Y(γ) = lim x ∈ Σ, and d(x(γ(t)),Y(γ)) ≤ l(t).

**(S) One ideal point per label.** Two past ends with the same label have the same I⁺ in M.
**(Hom)** Two timelike curves of M near the singularity with the same end points are homotopic through timelike curves with these end points (the field `homotopy` of the Lean structure `Causal`).

*When (S) and (Hom) hold.* If the light cones vary slowly over horizon distances (the field `cones` of `KasnerOn`): for (Hom) see LEAN_PERTURBED.md. For (S) [OUTLINE]: let γ₁, γ₂ have the label Y. Start at γ₁(t′) and follow γ₂ shifted by γ₁(t′)−γ₂(t′), of size O(t′^{1−aⱼ}) in direction j. The speed loss that makes this timelike has total size → 0 for t′ → 0, because ∫t^{aⱼ−a_k+e−1}dt · t′^{1−aⱼ} → 0. The remaining small gap to γ₂(s) is covered on [s/2,s], where γ₂ has a fixed distance from the light cone. So γ₂(s) ∈ I⁺(γ₁). For oscillating exponents the analogous statement needs relative cone variation θ(t) over horizon distances with a corresponding integral that tends to 0; I did not write it.

### 4.2 The map from boundary points to labels
Let q ∈ ∂⁻M, B, W, as in Step 2. By (P), W∩B near q is the region above the graph of a Lipschitz function f of y ∈ U ⊂ ℝ³ (as in Galloway–Ling–Sbierski, Corollary 3.7). For y ∈ U let σ̂_y be the vertical line that ends at (f(y),y), and λ(y) := Y(σ̂_y).

> **Lemma 4 [PROVED].** *(a) (AS) implies that λ: U → Σ is continuous. (b) (AS), (S), (Hom) imply that λ is injective. So λ is a homeomorphism onto an open subset of Σ.*

*Proof.* (a) Given η choose v with l(t(σ̂_y(v))) < η. The point σ̂_{y′}(w) at the same y⁰ depends continuously on y′, so do its t and x, and d(λ(y′),λ(y)) < 3η for y′ near y. (b) Let λ(y₁) = λ(y₂), y₁ ≠ y₂. By (S), for each v″ there is v with σ̂₁(v) ∈ I⁻(σ̂₂(v″)), and for this v there is v′ < v″ with σ̂₁(v) ∈ I⁺(σ̂₂(v′)). So a timelike curve of M runs from σ̂₂(v′) through σ̂₁(v) to σ̂₂(v″). By (Hom) it is homotopic to the axis segment of σ̂₂, and the open-closed argument (D) keeps it in a box of size 4v″ about (f(y₂),y₂). For v″ → 0 this box does not contain points near (f(y₁),y₁). Contradiction. The last sentence is invariance of domain. ∎

> **Theorem 2 [PROVED from the stated hypotheses].** *Let (M,g) be as in Section 1 with (AS), (S), (Hom). Let 𝒢 ⊂ Σ be the set of labels Y such that (H) holds at each past end with label Y. If 𝒢 is dense in Σ, then ∂⁻M = ∅ in every continuous extension. If 𝒢 is dense in an open set Ω, no past end with label in Ω has an end point.*

*Proof.* If q ∈ ∂⁻M with label λ(0), then λ(U) is open, and it contains some Y ∈ 𝒢 (for the second statement: λ(U)∩Ω is open and not empty). Then the vertical line over λ⁻¹(Y) is a past end with (H) that has an end point. Steps 2 to 5 give a contradiction. ∎

- Full measure implies dense. A residual set is dense. So each usual meaning of "generic timeline" is sufficient.
- Spike surfaces, timelines with rational u (which reach a flat state), and permanent spikes can form any set with **empty interior**, also of positive measure.
- This is the argument for true spikes of Gowdy solutions: a chart at a spike contains the ends of regular timelines.
- (S) and (Hom) are not needed if 𝒢 = Σ.

### 4.3 The statement (X)

> **(X) = (AS) + (S) + (Hom) + (X2).** *(X2): for a dense set of Y ∈ Σ there are tₙ → 0, tₙ depending on Y, such that on the set of points of {t = tₙ} within the particle horizon of Y, enlarged by a fixed Hubble distance, the Hubble-normalized state satisfies: S = S_∞ + o(1) uniformly, with S_∞ ∈ 𝒜 ∖ (C₁∪C₂∪C₃), and all Hubble-normalized frame derivatives of S and of log H tend to 0 uniformly.*

> **Corollary 3.** *(X) implies ∂⁻M = ∅: no continuous extension through the singularity. If (X) holds for a residual (or open and dense) set of data in a class, strong censorship toward the singularity holds in the continuous class for generic data of this class.* [PROVED from Theorem 2 and Lemma 5]

> **Lemma 5 [OUTLINE].** *(X2) implies (H) at each past end with label Y ∈ 𝒢.*

*Outline.* S consists of the Hubble-normalized shear, spatial connection (N_{αβ}, A_α), frame rotation, and lapse gradient. The orthonormal frame for H²g has commutators given by S and the derivatives of log H. Uniform convergence gives convergence of the frame in C⁰ and of its commutators, so C¹ convergence of the metric in coordinates built from the frame. The curvature is polynomial in S and first in its frame derivatives. The evolution equations give time derivatives. So (ii) holds on a box of fixed size about each point of the enlarged set; continuous dependence extends it a little to the past. A past end with label Y is within the particle horizon of Y at tₙ, so its point at tₙ is a possible center bₙ. (i) holds with s a function of t if the lapse converges, that is r_α, U̇_α → 0. If the slices are only nearly level, one replaces s by t.

### 4.4 Comparison with published formulations

| source | what it says | relation to (X) |
|---|---|---|
| Uggla–van Elst–Wainwright–Ellis, gr-qc/0304002, Section 4 [CITED] | silent singularity = limits (82)–(84): E_α^i → 0, r_α → 0, **∂**_αY → 0 "along typical timelines"; Conjecture 1: "For almost all cosmological solutions of Einstein's field equations, a spacelike initial singularity is silent."; Conjecture 3: the local past attractor = Kasner set ∪ transition sets | Conjectures 1 and 3 give (X2) **if** (a) the limits are uniform on particle-horizon neighborhoods (they argue this heuristically: "up to the particle horizon scale a solution is asymptotically SH"), and (b) the limit set is not in one Cᵢ. The attractor statement alone does not contain (b), since C₁ ⊂ 𝒜. In vacuum the frame transitions are Kasner states in a rotating frame, so they add no new limits |
| Heinzle–Uggla–Röhr, gr-qc/0702141, Section 4 [CITED] | asymptotically local along a timeline: E → 0, **∂**(S,r,U̇) → 0, (r,U̇) → 0; "it may not be the case for all timelines" because of recurring spikes | the same. Recurring spikes are harmless twice: at other times on a good timeline, and at a set of labels with empty interior. E → 0 alone "is not sufficient for asymptotic silence", so (AS) is a separate condition |
| Damour–Henneaux–Nicolai billiards (hep-th/0212256) [not opened in this run] | motion of the logarithmic scale factors in a chamber, at each spatial point | a statement on diagonal components at each point. It gives the sequence of exponents and not the convergence on horizon neighborhoods. By `comparable_not_sufficient`, a pointwise statement on components does not imply inextendibility. So (X2) must be added |
| Lott arXiv:2008.02674, Theorems 1.6, 1.7 [CITED] | CMC flow, curvature O(t⁻²), scalar curvature asymptotically ≤ 0, volume density not O(t^{1+β}): along a trajectory, outside a set of times with lim inf of density 0, the rescaled flow is close to a class 𝒦 of Kasner-like flows, in C^{1,α} | convergence is close to (ii), and at base points on every normal trajectory, without symmetry. Missing for (H): **nonflatness** of a limit; C⁰ convergence of the curvature (only weak W^{2,p}) in the null case; base points on every past end and not only on normal trajectories; members of 𝒦 are not known to be Kasner in general (his remark). For a bounded boost only the nonflatness and the base points remain |
| Ringström, geometric formulation by the expansion-normalized Weingarten map [not opened in this run] | convergence of the normalized map with integrable errors | non-oscillating case. Distinct eigenvalues of a nonflat limit at a dense set of points give (X2) |

**Exact use of each part of BKL.** "Local" gives (X2) on horizon neighborhoods. "Vacuum-dominated" is not needed in vacuum. "Oscillatory" is **not** needed: a limit that is one Kasner state with distinct exponents is sufficient. Oscillation is needed only because in vacuum without symmetry it is the expected behaviour.

## 5. Tests

| case | (H) or (X) | conclusion |
|---|---|---|
| Bianchi IX, not locally rotationally symmetric; VIII, class Attract | (H) at every end, without horizons (MIXMASTER Lemmas 2, 3) | Theorem 1 gives MIXMASTER Theorem 1 |
| Taub–NUT; flat Kasner | every limit is flat; (H) fails | extension exists. Correct |
| 1+1 FLRW | no transverse direction | extension exists. Correct (1.1) |
| T³ Gowdy, polarized and generic | exponents (v²−1, 2(1−v), 2(1+v))/(v²+3). Three distinct exponents for v ∉ {0,±1,±3}. (X2) holds at the angles where this is true and the expansion is uniform nearby | Theorem 2 applies if these angles are dense. True spikes and v = ±1 (finitely many for generic data) cause no problem. **Not covered:** data with v = 0 on an interval, where the limit is (−1,2,2)/3 and Theorem 1 needs the boost information. The direct theorem of the project (`no_big_bang_point_generic_gowdy`) covers it. Consistent |
| 3+1 near Kasner, U(1) polarized (arXiv:2012.05888) | one Kasner limit at each label, distinct exponents by closeness | consistent with ledger 6.9 (c) |

### 5.1 Inhomogeneous oscillating solutions in the literature
All hexagon items are declared as primarily AI-generated and have no referee. I read statements and the proofs of the inextendibility parts only. **Each conclusion below is conditional on them.**

1. **Li, "Prescribed BKL oscillations in vacuum spacetimes without local symmetries", hexagon:2612.05769v1.** Theorem A: for each admissible sequence of eras there are analytic vacuum data on a cube, with five free functions, whose past inextendible causal curves all read this sequence. Proposition 10.1: for *any* sequence of centers a subsequence of the normalized metrics "converges smoothly on compact boxes to a Kasner or a vacuum Bianchi II metric"; nonflat limits of both kinds occur on every curve. So (H) holds at **every** end, and Theorem 1 (local form) gives his Theorem 10.3. The paper says: "Stability under general vacuum perturbations remains open."
2. **"Stability of BKL oscillations in vacuum without symmetry", hexagon:2612.10818v2** (about 1800 pages).
 - *Theorem A:* a nonempty **open** set in H^q×H^{q−1} on T³, no local Killing fields; for every datum a continuum of incomplete causal geodesics with infinitely many Weyl transitions. Theorem B (5): these geodesics leave every compact set of a continuous extension (Theorem 61.1, by a different nonflat limit, a wave with two Killing fields). So nonflat limits other than Kasner and Bianchi II serve the same purpose; this agrees with 1.1.
 - *Theorem D:* another open set; for every datum a compact set 𝒢₀ of labels of volume greater than 1−ε, at each of which there are either infinitely many eras of ordinary transitions or convergence to a nonflat Kasner state; for generic data in the set all selected labels oscillate. Proposition 82.2: at successive transitions the metric approaches a Bianchi II metric on boxes of increasing size, in C^j.
 - *Theorem 288.1:* for every datum of an open ball in a Besov class the labels with infinitely many eras of ordinary transitions have relative volume greater than 1−ε. *Theorem H:* analytic data on every closed oriented three-manifold for which every causal curve oscillates and none has an end point in a continuous extension (not an open set).
 - I found **no** statement in it on continuous extensions at the labels of Theorem D or 288.1 (text search for "extension", "inextendib", "every compact").
 - **Consequence [OUTLINE, conditional on Theorem D and Proposition 82.2].** For every datum in the open set of Theorem D no past end with label in 𝒢₀ has an end point in a continuous extension, provided that the boxes of 82.2 contain every timelike curve with this label. The paper proves this for geodesics with a distance test ((82.6)). For general timelike curves I did not verify it. The limits are suitable by Section 3, except when all limits on a timeline have u → ∞ or u = 1; a sequence of eras that tends to infinity needs centers at a transition of the last part of an era, where u is bounded.
 - **Not obtained:** ∂⁻M = ∅ for these data. By Theorem 2 this needs 𝒢₀ dense in the torus. "Volume greater than 1−ε" for one fixed ε does not give density. The complement can contain an open set of labels about which nothing is known.
3. **Vacuum Gowdy:** W. Li arXiv:2408.12427 (bounces for inhomogeneous data, finitely many by the structure of Gowdy), Zhao arXiv:2612.34109 (open sets with exactly N bounces; "the selected normals approach a nonflat Kasner singularity") [abstracts]. Consistent with (X2): one Kasner limit at the end.
4. **Surface symmetry with matter:** W. Li arXiv:2408.12434 [abstract]. Not vacuum.

## 6. What must be proved for generic data, and what is known

**Needed (weakest form found here), for a residual set of vacuum data on closed slices with a spacelike singular end:**
1. (AS): integrable light speeds toward the singularity. For homogeneous type IX this is known for almost every solution only (Brehm arXiv:1606.08058, through MIXMASTER.md). It is needed only to speak of labels. **If (H) holds at all ends, it is not needed.**
2. (X2) at a dense set of labels, one sequence of times each: convergence on horizon neighborhoods, with one derivative of the state. It must include the exclusion of permanent approach to C₁∪C₂∪C₃.
3. (S), (Hom): control of the variation of the light cones over horizon distances, at all labels, also bad ones.
4. The global premise: the singular end is of this type for generic data. In particular the past boundary is not partly a null singularity or a Cauchy horizon. For asymptotically flat black holes this premise is false (ledger 6.3 (g)). So the corollary concerns closed slices, or a spacelike part of the singularity.
5. The other time direction, separately.

**Known partial results** (search of this run and the project files):

| result | gives |
|---|---|
| Ringström; Heinzle–Uggla; Béguin; Liebscher and others; Brehm (homogeneous VIII, IX) | items 1, 2 for homogeneous data |
| Lappicy–Uggla arXiv:2410.10375 (type VI₋₁/₉) | heteroclinic networks; no attractor theorem read |
| Reiterer–Trubowitz arXiv:2005.03390 | formal series for one bounce, inhomogeneous |
| Fournodavlos–Luk; Athanasiou–Fournodavlos arXiv:2412.16630 | vacuum solutions without symmetry with prescribed Kasner data at the singularity, fewer free functions than generic. (X2) holds where the exponents are distinct [not checked in detail] |
| Petersen arXiv:2609.20809 | linear theory on Kasner without symmetry: decay "up to an explicit finite dimensional space of non-decaying self-similar solutions"; the fastest growing one is the linearized Bianchi II transition. This is the linear form of one bounce for one observer |
| Lott arXiv:2008.02674 | conditional Kasner-like regions without symmetry (4.4) |
| hexagon:2612.05769, 2612.10818 (unrefereed) | infinite oscillation without symmetry; open sets, at labels of volume greater than 1−ε. The second one names as open (its Section 408.4): a Sobolev open set where every datum has a geodesic with an infinite ordinary Bianchi II tail |

**Shortest remaining distance on the last line.** In the setting of Theorem D or 288.1: show that the good labels are dense for every datum of some open set. Two ways: (i) a construction with good labels in every open set of labels, in place of large volume; (ii) use weaker good behaviour on the rest. By 1.1 and Section 3 a bad label only needs one nonflat suitable limit, so one can also try to prove directly that "all rescaled limits are flat, or aligned of type D" cannot hold on an **open** set of labels for generic data. This is a statement on quiescent flat (Taub-like) ends and not on oscillation:

> **(F) [OPEN].** *For generic vacuum data, no open set of labels has only flat or aligned type D rescaled limits.*

Given (AS), (S), (Hom), and precompactness of the rescalings in the sense of (ii) (for example curvature O(t⁻²) with one more derivative), (F) with a suitable choice of the limit is **equivalent in use** to (X2): each open set of labels contains one good label. So BKL can be replaced by "scale-invariant bounds, plus no open set of flat ends". [OUTLINE. The step needs that each limit which is neither flat nor aligned is suitable at some center. For type I limits this is clear only if the exceptional null geodesics of the limit are excluded or the center can be moved.]

**Implication:** for continuous inextendibility the chaotic dynamics is not the obstacle. The obstacles are scale-invariant bounds up to the singularity, and exclusion of flat ends on open sets. **Verdict: good (a simpler target), but no part of it is proved for generic data.**

## 7. Lean
The criterion `Gen.no_local_extension` uses points in `endDia σ r` with scale ρ ≥ c·r. Here the diamond between aₙ and bₙ can be short compared with the chart height of bₙ, so ρₙ/r can tend to 0. A small generalization is needed: replace c·r by the chart distance r − r′ of the two tips on the axis, and the field `unit` by its uniform form (separation of σ(r′) and σ(r) divided by r − r′ tends to 1 for r → 0, uniformly in r′ < r). The proof of Step 4 gives this. (H) then enters as the existence of four-point configurations. Not done.

## 8. Weak points, search record
1. *Step 3:* that every causal curve of M between aₙ and bₙ is in the box. It rests on (i). Without (i) a curve could leave the box through the level s = 1−ℓ and return.
2. *Lemma 4 (b)* rests on (S) and (Hom), which are hypotheses on **all** labels. For an actual oscillating solution they are not verified here.
3. *Lemma 5* is an outline. The dependence of tₙ on Y is permitted; uniformity is needed only on one horizon neighborhood.
4. *Step 5, timelike case:* a density argument over chords, written briefly.

*Search:* web (5 queries: BKL without symmetry; bounces; Hexagon; Lott; "BKL implies inextendibility"), arXiv listing (7 queries), the two hexagon texts, gr-qc/0304002, gr-qc/0702141, arXiv:2008.02674, arXiv:1704.00353 (parts read). No text was found that states a conditional theorem of the form "BKL implies continuous inextendibility". Not searched: MathSciNet, zbMATH, Zenodo, other Hexagon items. This is a search result, not priority. The local assumptions listed in Li's Theorem 10.3 are the closest statement and must be cited.
