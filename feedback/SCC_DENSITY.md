# The density statement for strong cosmic censorship (vacuum, no symmetry)

30 December 2026. One author (AI), no second reader.

Evidence levels: **PROVED** (full argument here or checked line by line by me in the named source); **CONDITIONAL** (on a named statement); **CLAIMED** (in the source, not checked by me); **CONJECTURE / OPEN**.
[Rep] = github.com/SRestia/strong-cosmic-censorship, snapshot of 30 December 2026. [Red] = `FULL_SCC_REDUCTION.md`.

## 0. Result in short

1. **Proposition 8 of [Rep] is correct.** I checked every line. No repair is needed. So estimate (P8) in [Red], Theorem 3(2), changes from CLAIMED to PROVED.
2. **The reduction holds.** In the class "continuous metric, connection in L²_loc", strong censorship follows from one density statement (**D**, Section 1). It covers spacelike and null boundary pieces together, so S1, S2, and S3 are not needed as separate inputs.
3. **D is not proved and not refuted.** The full conjecture stays open.
4. **D has weaker equivalent forms (Theorem 2, PROVED).** It is enough to destroy 1% of the seeds, above a finite threshold, by one arbitrarily small perturbation in each open set.
5. **The test is not equivalent to extendibility (Theorem 3, PROVED).** A compact quotient of the interior of the light cone has tidal integral 0 on every incomplete geodesic and no extension. So D is sufficient for censorship. Its necessity is not known.
6. **D is not refuted near Kerr.** The exact L² form of the integral decides this. Weaker integrals are finite there and give false statements (Section 4).
7. **Linear blueshift alone cannot prove D by a soft argument**, however fast it is (Section 5.2, PROVED for an abstract model).
8. The "stronger S1 result" of [Rep] **is not a proof of S1**. It is a necessary condition for a spacelike contact.

---

## 1. What the repository states

**Coverage of my reading.** The snapshot has 1976 Markdown files, about 66 MB. A full reading was not possible. I read: README, progress.md, the problem statement, A0.md Sections 4–12 and 26–38, the group summary, the status file, "归约正本.md" Sections 0–4 and 8 in part, 辰2.md, 丑.md (R1) Sections 1–4, 辛7.md in part, R3-C Section 7, and the internal checks of Proposition 8 (未2.md, 巳.md, 癸5.md). I used text searches for the rest. "Not found in [Rep]" below has this limit.

**Formulation (README, problem statement).**
- Data: smooth, complete, asymptotically flat vacuum data (h, K) on each allowed connected 3-manifold, with finitely many Euclidean ends. ∂^j(h−δ) = o(r^{−σ−j}), ∂^j K = o(r^{−1−σ−j}), all j, for a fixed σ with 1/2 < σ < 1. Closed 3-manifolds are listed as a separate problem.
- Generic: residual (Baire) in this weighted C^∞ topology.
- Extension: smooth isometric open embedding in a larger connected spacetime with a continuous nondegenerate metric and Γ ∈ L²_loc. No equation outside. Both time directions.
- Status by its own words: "The original problem is not solved" ("原题未解决").

**Definitions.** A *seed* is a unit future timelike vector on Σ, z ∈ TΣ. T(z) is the lifetime of its geodesic ξ in the maximal development. E_i is a parallel orthonormal spatial frame. The *tidal integral* is

 ℐ(z) = Σ_{ij} ∫₀^T | ∫₀^s R(E_i, ξ̇, E_j, ξ̇) dt |² ds.

"Almost every" means: for any smooth positive measure on TΣ (6-dimensional). All such measures have the same null sets. Only the tidal (electric) part of the curvature is used.

**Proposition 8 (A0.md, Section 30; my translation).** *In the vacuum interior of any future extension with C⁰ metric and Γ̃ ∈ L²_loc, one can take a set of initial labels z of positive measure whose future unit timelike geodesics have lifetime T < ∞ and satisfy ℐ < ∞ in any parallel orthonormal spatial frame. In each boundary box below the graph, almost every such geodesic that reaches the graph with uniformly small spatial slope and bounded coordinate speed has this property.*

**Consequence (A0.md, Section 31).** *If for a dense set of data almost every unit timelike geodesic of finite lifetime violates ℐ < ∞, then the future conclusion of the problem holds.*

**D (the density statement).** *For a dense set of data, almost every seed has max(T, ℐ) = ∞.*

**Other main statements, and their status**

| statement | place | status in [Rep] |
|---|---|---|
| Two-ended near-Kerr, all 1/2 < σ < 1, both time directions: residual inextendibility in a small ball | 卯5 §9, 申3 §6 | conditional on external preprints |
| Corollary T′: the full problem follows from (I) exclusion for compact causal past, (II) exclusion of slow blueshift, (III) coverage for fast blueshift, (IV) transfer from model waves to vacuum | 归约正本 §8 | implication argued; **none of (I)–(IV) is proved** |
| At generic data, lifetime and curvature primitive are continuous in measure | 辰2, Theorem 1 | proved; I checked it, correct |
| Existence of a stable smooth self-similar vacuum solution with four listed properties refutes the conjecture | 辰2, Theorem 4; 巳8 §7 | conditional; existence unknown |
| For a weak chart class (‖g−η‖_∞ ≤ ε₀, ∂g ∈ L²), data with such charts form a countable union of closed sets | 丑 (R1), Lemma 4, Theorem C | proved there; I did not check Lemma 4 fully |
| Same for extensions with one fixed modulus of continuity | R3-C, Theorem 7.1 | proved there; not checked by me |

---

## 2. Referee report on Proposition 8

| step | content | verdict |
|---|---|---|
| 2.1 | Exit graph, positive measure of geodesics that reach it | holds |
| 2.2 | Volume deficit estimate (40) | holds |
| 2.3 | Passage to one geodesic at all small scales | holds |
| 2.4 | From the Riccati variable to ℐ | holds |
| 2.5 | Baire step | holds |

**Low-regularity geodesics are avoided.** All geodesics are geodesics of the smooth metric in M. Only their endpoint lies on ∂M. The curvature is used only inside M, where it is smooth. The number ℐ is an improper integral up to the endpoint. The proof never uses a geodesic or a curvature distribution of the continuous metric. So non-uniqueness of C⁰ geodesics plays no role.

**2.1 Positive measure (A0 Section 4, Lemma 2).** Take phase points at depth ε to 2ε below the Lipschitz graph, with small spatial velocity. Their phase volume is ≥ cε. The flow time to the graph is ≤ Cε. By invariance of the Liouville measure, ∫∫|Γ̃| dτ over all of them is ≤ Cε·∫_{layer}|Γ̃| = o(ε). So most of them keep a bounded velocity and hit the graph. A geodesic that reaches ∂M has finite lifetime in M, because M̃ is Hausdorff. Going back to Σ is a flow-box map, so the set of seeds has positive measure. Holds.

**2.2 Estimate (40).** In a unit box with g smooth and close to η in C⁰, put A = ∫|Γ|². Let Δ(q, w) = 1 − det D(b)/b³, where D is the Jacobi matrix with D(0) = 0, D′(0) = I along the geodesic from q with coordinate velocity w; Δ = 1 when there is a conjugate point. Claim: ∫Δ dq dw ≤ C A for vacuum. This is the critical step, because a direct estimate gives only A^{1/2}. My check:
- *Raychaudhuri.* With C = D′D⁻¹ − I/s and Ric = 0: (s² tr C)′ = −s²|C|². So log(s³/det D) = ∫₀^s t(1−t/s)|C|² dt ≥ 0, and 0 ≤ Δ ≤ 1.
- *Exceptional parameters.* The flow keeps the measure |det g| dx dv. Parameters with ∫|Γ|² ≥ δ along the geodesic have measure O(A).
- *Maximal geodesics with large initial speed.* The elapsed coordinate time is bounded, so ṫ is bounded at some moment. The part with bounded ṫ costs O(A) by flow invariance. The Jacobian of a maximizing branch is ≤ 1, so the exceptional endpoint pairs have measure O(A).
- *Covering.* Almost every pair (q, p) of the support is joined by a maximal geodesic without conjugate points. The area formula gives I ≤ I_F − ∫ψΔ + CA. Here I is the volume integral of the pairs, and I_F is the integral over all good geodesics.
- *First-order cancellation.* With F(z, v, l) = ψ(z−lv, z+(1−l)v): ∂_pψ = l∂_zF + ∂_vF and ∂_lF = −v·∂_zF. Integration by parts gives I_F − I = ∫∫d²[l(1−l) ∂_μΓ^μ_{αβ}v^αv^β + (1−2l)γ_βv^β]F + O(A), γ = ∂log|det g|^{1/2}. Ric = 0 replaces ∂_μΓ^μ_{αβ} by ∂_αγ_β + O(|Γ|²). A second integration by parts gives ∫∫d² γ·v ∫₀¹∂_l(l(1−l)F) dl = 0.
- Every error term pairs two factors of size A^{1/2} in L². No derivative of Γ is used. Holds.

Two remarks. (a) The proof uses Ric = 0 only in M. (b) It needs ‖g−η‖_∞ ≤ ε₀ with a fixed small ε₀, and not continuity. So **Proposition 8 also holds for charts with a measurable metric, ‖g−η‖_∞ ≤ ε₀, and ∂g ∈ L²** (PROVED, same proof).

**2.3 All scales.** Divide the last part of the geodesic into intervals I of length ρ = (T−s)/M. A box of size ρ has ∫Δ ≤ Cρ²∫|Γ̃|². Averages over the starting time give ∫ Σ_I Δ̄_I/ρ dz ≤ C∫|Γ̃|² < ∞. So for almost every seed Σ_I Δ̄_I/ρ < ∞, and on each I a good starting point exists. The exponent is exactly right. An error A^{1/2} in 2.2 would not be summable. Holds.

**2.4 End.** Raychaudhuri gives ∫_{I*}|C_I|² ≤ CΔ/ρ, so the pieces C_I give a function in L²(ds). Then R = −C′ + F with |F| ≤ C(D_*/(T−s) + D_*²) and D_* ∈ L². The primitive of the first term of F is in L² by the dual Hardy inequality. The primitive of the second is bounded. So ℐ < ∞. Holds.

**2.5 Baire step.** T and ℐ are lower semicontinuous in (data, seed). The proof uses Cauchy stability only on compact pieces [0, s₀] with s₀ < T, and Fatou. The maximal development can jump at its boundary. Lifetimes can drop only in the allowed direction. So {data: J = ∞ a.e.} is a G_δ set ([Red], Lemma 3.3), and dense implies residual. This works for both data classes ([Rep] and [Red] 1.1), because only C^∞_loc convergence is used. Holds.

**Relation of incompleteness and extension.** Used direction: extension ⇒ a positive-measure set of incomplete geodesics with ℐ < ∞. This is what 2.1–2.4 prove. The converse is false (Theorem 3) and is not used.

**Null boundary pieces.** The slope of the graph enters only through its Lipschitz constant. So Kerr-type horizons, spacelike contacts, and compact-past null contacts are all covered.

**Theorem 1 (PROVED).** *Let X be "C⁰ metric, Γ ∈ L²_loc". If D holds for future and past, then the data whose maximal vacuum development has an extension in class X form a meagre set. The same holds for closed Σ in the C^∞ topology.*

---

## 3. Referee report on the claimed S1 result (A0.md, Sections 34–38)

**Statement.** At almost every point where the graph has a spacelike tangent plane, for each p > 2:
liminf_{h→0} h^{2−4/p} ‖Rm‖_{L^p(box of size h below the point)} > 0. (62)

| step | content | verdict |
|---|---|---|
| 34 | If g → η in C⁰, Γ → 0 in L², Rm → 0 in L^p, p > 4: control of a parallel coframe up to Lorentz transformations | read in full. The bootstrap, the rigidity of maps with DF ∈ SO⁺(1,3), and the BMO step are consistent. No error found |
| 35 | Correction to coordinates with C^{1,α} control | read; elliptic details not checked line by line. No error found |
| 36 | Contradiction with the bounded L² curvature theorem on a rescaled slice | holds, given 34–35 and the cited theorems (statements not opened by me). Same scheme as [Red], Theorem 4 |
| 37 | Exclusion of ‖Rm‖_{L^p} ≤ C r^{4/p−2−δ} for δ < (p−4)/(8(p−2)) | holds, given (62). I recomputed the exponents |
| 38 | From p > 4 to p > 2 | read; not checked line by line |

**What it does not give.** It does not exclude spacelike contacts in class X. It gives a lower bound for the curvature at every spacelike contact. **S1 stays open.**

**Corollary (CONDITIONAL on (62)).** *If the extension also has Rm ∈ L^p up to the boundary in chart components, for some p > 2, then the contact set has a null tangent plane almost everywhere.* Proof: at almost every contact point ∫_{box h}|Rm|^p = o(h³). So h^{2−4/p}‖Rm‖_{L^p} = o(h^{2−1/p}) → 0. This contradicts (62). This improves [Red], Corollary 5 (three derivatives of g in L²). I did not check whether [Rep] states it.

---

## 4. Is D false near Kerr?

**Answer: no known result refutes it, and the exact form of ℐ is the reason.**

**Exact model (PROVED).** Take a vacuum plane wave g = −2du dv + γ_AB(u)dx^A dx^B for u < 0, with a possible singularity at u = 0.
*For every timelike geodesic that reaches u = 0: ℐ < ∞ if and only if there is a Rosen chart near u = 0 in which γ extends continuously and nondegenerately with ∂_uγ ∈ L².*

*Proof.* In Brinkmann coordinates the curvature is H_AB(u). Along a geodesic u̇ = p is constant. Parallel frame vectors orthogonal to ξ̇ are ∂_A plus multiples of ∂_v, and one combination of ξ̇ and ∂_v. So the tidal matrix is −p²H in constant components, and ℐ = p∫|∫H du|² du up to the early part. Put Q = ∫H. If Q ∈ L², solve E″ = HE through Z = E′ − QE: E′ = Z + QE, Z′ = −QZ − Q²E. The coefficients are integrable. Start at u₀ close to 0 with E = I and E′(u₀) = 0. Then E stays close to I and E′ ∈ L². γ = EᵀE is the chart. Conversely, γ ∈ C⁰ with ∂_uγ ∈ L² gives B = E′E⁻¹ ∈ L² and Q = B + ∫B² + const ∈ L² + L^∞. ∎
([Rep], R5-G Prop. 17, and Zenodo 25243096 as quoted there contain related equivalences. I make no priority claim.)

**Weak null singularities.** Let the shear be |χ̂| ~ u⁻¹|log u|^{−q}, q > 1, the profile expected at the Cauchy horizon of perturbed Kerr. Then the tidal field is ~ u⁻²|log u|^{−q} and:

| test integral | value | is the density statement with this test plausible near Kerr? |
|---|---|---|
| max displacement: ∫(T−s)\|R\| ds | finite | **no**: it is finite on the generic C⁰-stable horizon |
| weighted: ∫(T−s)\|∫R\|² ds (A0, (39)) | finite | **no** |
| ℐ = ∫\|∫R\|² ds | **infinite** | yes |

So the Dafermos–Luk C⁰ stability does not contradict D. It contradicts the version with a weaker integral. For the full nonlinear problem near Kerr, ℐ = ∞ on almost every geodesic that reaches the horizon is CONDITIONAL on L² blow-up of the shear on almost every generator. In a small two-ended ball the residual statement is CLAIMED (near-Kerr manuscripts; [Rep], 卯5 §9).

**Restrictions on the form of D.**
- "For every datum in an open set" is false: `ROUND6_VACUUM.md` 60 gives data with smooth extensions in every neighborhood of the Kasner data (2,−1,2)/3. "Dense" does not conflict with this.
- D is true and empty on open sets of future complete data, for example near Minkowski data (Christodoulou–Klainerman). By [Red], Theorem 2, D needs a proof only inside the interior of the set of incomplete data.

### 4.1 Finite ℐ does not imply an extension
**Theorem 3 (PROVED).** *Let N = ℍ³/Γ be a closed hyperbolic 3-manifold and M = I⁺(0)/Γ the quotient of the open future cone in Minkowski space, with metric −dt² + t²h_N. Every past-directed timelike geodesic is incomplete with ℐ = 0. But M has no past extension in class X. (Reverse time for the future version.)*

*Proof.* The metric is flat, so ℐ = 0. The proper time to the past along a geodesic is at most t, so it is finite. Suppose an extension exists. By 2.1 there is a set Z of seeds of positive measure, in a compact set, whose last segments of proper length ε lie in one chart with bounded coordinate velocity. These segments fill a set of phase points of Liouville measure |Z|ε. At each point the velocities lie in a hyperbolic ball of bounded volume. So the points fill a spacetime volume ≥ cε. Lift one geodesic to x(s) = x_e + s u, with s the proper time from its end x_e on the light cone. For almost every seed x_e ≠ 0. Then t² = −⟨x, x⟩ = s² + 2s·(−⟨x_e, u⟩), and −⟨x_e, u⟩ is bounded on the compact seed set. So t ≤ Cε^{1/2} on the filled set. The volume of {t ≤ Cε^{1/2}} is C′ε². So cε ≤ C′ε², which is false for small ε. ∎

Meaning: the holonomy group, and not the curvature, stops the extension. A finite ℐ on every geodesic does not imply an extension. So D can be harder than censorship. The best possible test of this type is the weak chart class of [Rep] (丑, Theorem C). It gives: *data with no weak chart are dense* ⇔ *they are residual*, and this implies censorship. CONDITIONAL on Lemma 4 there. By remark 2.2(b), D implies this weaker density statement.

---

## 5. Attack on D

### 5.1 Weaker equivalent forms
**Theorem 2 (PROVED).** Let J = max(T, ℐ), let μ be the seed measure, and fix one η ∈ (0, 1), for example η = 0.01. The following are equivalent.
1. D.
2. For residually many data J = ∞ almost everywhere.
3. For every nonempty open set U of data, every ball O of seeds, and every K < ∞, there is **one** d ∈ U with μ(O ∩ {J_d ≤ K}) < (1−η) μ(O).
4. For every nonempty open U there is a non-meagre set of d ∈ U such that μ{J_d < ∞} = 0, or such that for some rational ball O and integer K the function d ↦ ∫_O min(J_d, K) dμ is discontinuous at d.

*Proof.* 1 ⇒ 2 is step 2.5. 2 ⇒ 3 is clear. 3 ⇒ 1: suppose J < ∞ on a set of positive measure for all d in some open U. For each such d, Lebesgue density gives a rational ball O and an integer K with μ(O ∩ {J_d ≤ K}) ≥ (1−η)μ(O). These conditions are closed in d and countable in number. By Baire's theorem one of them holds on a nonempty open U′ ⊂ U. This contradicts 3. 2 ⇒ 4 is clear. 4 ⇒ 1: the functions in 4 are lower semicontinuous, so all of them are continuous at residually many d. So in each U the first alternative holds for some d. ∎

Meaning: no perturbation must make ℐ infinite, and no perturbation must act on almost every geodesic. A jump of fixed size on 1% of the seeds is enough. The open set is a ball in finitely many derivatives, so this jump must beat a loss of any finite number of derivatives. (辰2, Theorem 1 of [Rep] has the continuity part.)

### 5.2 Idea (a): local perturbations and blueshift
Suppose that D fails. Then there are an open set U, a ball O, and a K such that J ≤ K on 99% of O for **all** d ∈ U.

*What follows (PROVED).* Along every smooth path d_ε in U and every linear functional X of P = ∫R with |X| ≤ K^{1/2} on good seeds: if dX/dε ≥ Λ > 0 on the whole path for a seed w, then w is good only for a set of ε of length ≤ 2K^{1/2}/Λ. So D follows from a lower bound with a fixed sign for the linear response along one path, for more than 2% of the seeds, with Λ large.

*What does not follow (PROVED).* Unbounded linear response at every datum is not enough. Model: for x ∈ ℝ let P_x(s) = Σ_n 2^{−n} sin(e^{2ⁿ}x) e_n(s), with e_n orthonormal in L² and supported in 1−2^{−n} < s < 1−2^{−n−1}. For each s < 1 it is smooth in x. ‖P_x‖ ≤ 1 and x ↦ P_x ∈ L² is continuous. But for every x the derivative is unbounded as s → 1. (If cos(e^{2ⁿ}x) is small for one n, use the family with a second component cos; then the derivative has size exactly 2^{−n}e^{2ⁿ} for every x.) So the data satisfy every soft property used here, they have superpolynomial linear instability everywhere, and D is false for them. ([Rep], 辛7, has a similar one-point example.)

*Exact failing step.* One needs nonlinear control of a perturbation until its effect has a fixed size. This is available near Kerr (CLAIMED). It is not available for a general boundary. A cost estimate: a pulse of amplitude a and frequency κ, seen with frequency shift ν, contributes about a²κν to ℐ. Smallness in k derivatives costs a ≤ κ^{−k}. So ν must exceed every fixed power of κ. (HEURISTIC.)

*Raychaudhuri.* A finite ℐ gives bounded Jacobi fields and det D ≥ cs³ up to the end (A0, Section 31; checked). This is consistent with incompleteness, because an extendible development has exactly this behavior. No contradiction with global hyperbolicity arises. Theorem 3 shows the same in a flat example.

### 5.3 Idea (b): infinitely many conditions
- Finite ℐ on a positive-measure set gives a limiting frame and limiting Jacobi data for each good geodesic. It gives **no** control of derivatives between different geodesics. So no trace of the metric exists on which constraint-like identities can be tested. This step fails at this line.
- Even a boundary datum with free functions would not show nowhere density: smooth spacetimes with a horizon can depend on free functions. Codimension must come from the interior evolution.
- What survives is Theorem 2: if D fails, it fails on a C^k ball, where even finitely regular data have the property (丑, Theorem C; not checked). So a failure of D is a stable phenomenon, and not a codimension phenomenon.

### 5.4 Idea (c): a counterexample
- Kerr-type horizons: no refutation (Section 4).
- Quotients as in Theorem 3: one datum only. Contracting perturbations of this datum are not controlled. I have no open set.
- **The main risk is compact causal past.** A smooth vacuum self-similar solution that is regular at the past cone, linearly stable modulo gauge, and extendible across a horizon would give an open set with ℐ < ∞ on a fixed set of seeds. Then D **and** the conjecture are false. Existence is unknown ([Rep], 辰2, 巳8). For such seeds, perturbations far away have no effect, and no blueshift from infinity is available.

---

## 6. Strongest theorem and remaining statements

**Theorem 4 (PROVED; collects Theorems 1 and 2).** *Suppose that for every nonempty open set U of incomplete data, every seed ball O, and every K, there is one d ∈ U such that at least 1% of the seeds in O have lifetime or tidal integral larger than K, in each time direction. Then strong cosmic censorship holds for vacuum without symmetry, in the class of continuous metrics with square-integrable connection.*

Remaining statement: the hypothesis of Theorem 4. By compact exhaustion it has two parts.

| part | seeds | what must be true | status |
|---|---|---|---|
| D-far | causal past on Σ not relatively compact | the frequency shift from infinity beats every power of the distance along a sequence, and a pulse can be controlled until its effect has fixed size; slowly shifting horizons (extremal type) must be non-generic or excluded otherwise | OPEN; near two-ended rotating Kerr CLAIMED |
| D-near | causal past relatively compact | no open set of data has a stable singularity or horizon with finite ℐ; no stable extendible smooth self-similar solution | OPEN; possibly false; no mechanism known |

The two parts correspond to S3 on one side, and to S2 and a part of S1 on the other. The unification is formal. It does not remove an analytic difficulty.

**What changed for the campaign.** The conditional item in [Red], Theorem 3(2) is now unconditional. A proof of the conjecture needs only finite, partial, quantitative instability. The next decisive question is D-near.

---

## 7. Prior work on D

Searches on 30 December 2026: three web queries, text searches in [Rep], and the record in [Red], Section 7.3. The search is brief.

| source | relation |
|---|---|
| [Rep], A0.md Section 31, B0.md Prop. 3, E1.md Prop. 5.2, D2.md Section 6 | states D and close variants; no proof of D |
| [Rep], 辰2, 丑 | continuity at generic data; weak chart class; no proof |
| arXiv:2301.00572 (abstract only) | opposite direction: if a low-regularity form of censorship holds, then a parallel frame component of the curvature blows up on generic incomplete timelike geodesics |
| Clarke–Królak type conditions (secondary sources) | integrals of the form ∫\|∫R\|² along null geodesics as strength conditions; no density in the space of data |
| near-Kerr manuscripts of 23 September 2026 | local case; CLAIMED |

I found no proof or refutation of D. I did not find Theorem 2(3) or Theorem 3 in the sources read. I make no novelty claim.
