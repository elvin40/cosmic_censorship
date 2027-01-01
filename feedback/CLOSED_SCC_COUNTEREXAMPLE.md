# Strong cosmic censorship on closed manifolds: does the vacuum collapse counterexample transfer? (2027-01-01)

**Link to WCC/SCC:** strong cosmic censorship (SCC) for vacuum data on a closed 3-manifold was treated as untouched by the preprints "Vacuum gravitational collapse I-VI". This file is a deliberate search for a counterexample in that remaining case. Weak censorship (WCC) has no meaning on a closed manifold and is not concerned.

**Result:** closes the question of transfer, in the negative direction for SCC, as a conditional statement. Case (a) of the task holds: **the mechanism transfers to every closed connected 3-manifold.** Two statements support this.
1. The authors already claim it. Paper V, Theorem C (Section 7): on each closed connected Σ and for each Λ there is a nonempty open set of vacuum data whose developments have a Cauchy horizon and a continuum of vacuum extensions of high finite regularity. A Lean theorem with this content is in the same repository. The campaign's earlier readings did not record it.
2. Theorem 1 below gives the version with **smooth (C^∞) extensions** for Λ = 0. It follows from Paper VI, Lemma 21.6 (a test on one compact ball), and a gluing theorem of Hintz (arXiv:2210.13960, Theorem 5.2 by source count, label ThmGlT). I did not find this corollary stated in the papers.

Status of both: **claimed, conditional on unreviewed preprints.** Nothing was built here.

**Implication:** if the preprints hold, SCC for generic smooth vacuum data is false on closed manifolds too, in every usual class (smooth, C², Lipschitz, continuous metric with L²_loc connection, continuous metric). It fails for each topology of Σ, and by changes of the data inside one arbitrarily small ball. Proof effort for "SCC for generic data on a closed manifold" has no target. Restricted forms survive (Section 5).

**Verdict: bad** for the goal "prove SCC on closed manifolds". **Good** as an answer to the question asked. **Neutral** for theorems in symmetric classes, near particular solutions, and toward a spacelike singular end.

One author (AI), one session, no second reader. Marks: **[PROVED HERE]** (argument written here, not refereed; its inputs are named), **[READ]** (read in the source and compared with its use), **[INFERENCE]**.
[I] to [VI] = the six papers, `build/main.tex` at commit a2bbc6fd79 of `openai/math`. Theorem numbers of [I] to [VI] were computed from the source by counting environments. They agree with the cross-references between the papers where I could compare them (for example [V, Lemma 7.2], [I, Theorem 7.2], [II, Theorem 8.3]). The long constructions in [I] to [IV] were **not** verified.

---

## 1. What the construction uses

### 1.1 Table

| question | answer | source |
|---|---|---|
| Which part of the data determines the singular end and the nearby horizon? | One closed ball ("launch disk") in Σ. "No condition is imposed on the data outside B." | [VI, Lemma 21.6 and proof] **[READ]**; [I, Proposition 5.1 (4)] (launch in the ball through r = 4) **[READ]**, statement |
| Is the past of the crossing region compact in Σ? | Yes. There is an open region Q with J⁻(Q) ∩ I⁺(Σ) = Q and J⁻(Q) ∩ Σ ⊂ int B | [VI, Lemma 21.6] **[READ]** |
| Why does the horizon depend only on the ball? | The horizon near the tip lies in an expanding annulus that receives its data through a spacelike rim from the contracting region. The side of the horizon that faces the rim has finite past. Points of the horizon off one generator have smooth vacuum neighborhoods, by propagation along past paths that stay near the horizon | [I, Proposition 2.1, chapter Aj (Aj2.3)], [VI, proof of Lemma 21.6] **[READ]**, estimates not checked |
| Is the asymptotically flat end used? | Only for statements on null infinity: last Bondi time, visibility from infinity, and the full last cut of the horizon | [I, Sections 3 and 6.3] **[READ]** |
| Is past completeness used? | No. It is a separate conclusion ([II, Theorem 15.1]). In [I, Theorem 3.1] it is used for the global form M of the development. The local argument in [VI, Lemma 21.6] does not use it | **[READ]** |
| Is incoming radiation from past null infinity used? | No. It is a second way to produce the same Cauchy data ([I, Theorem B]) | **[READ]** |
| Do the authors discuss closed Cauchy surfaces? | **Yes.** [V, Theorem C, Section 7, Corollary 7.3]: "Let Σ be any closed connected smooth three-manifold and Λ ∈ ℝ." Section 8 gives the extensions | **[READ]** |
| Cosmological remarks | Λ of any sign is permitted in [V], since "the rescaling makes the effective cosmological constant tend to zero at the singularity". A word search for "cosmolog", "closed", and "compact Cauchy" found no further statement on cosmological SCC | **[READ]**, search |

So the past of the approach to the horizon is a compact part of Σ. The reason in one line: the horizon is a part of the boundary of the future of the tip, and the tip has a compact past shadow.

### 1.2 The theorem of the authors

[V, Theorem C] **[READ]**, shortened. Σ closed and connected, Λ ∈ ℝ, J large, n ≥ 1. There is a nonempty relatively open set of H^J × H^{J−1} constraint data on Σ, with smooth data dense. Each development has n pairwise causally unrelated collapse regions. In each region an open set of observers receives light from all sufficiently late emissions and can cross a regular Cauchy horizon. A continuum of distinguishable extensions of level J, vacuum with the same Λ, crosses in all regions.

Its proof ([V], lines 4302 to 4748) **[READ in full]**. The steps are:
1. Lemma 7.1: each closed connected 3-manifold has smooth vacuum data with Λ = 0 and no Killing initial data (KIDs). Take a metric h of scalar curvature −6 with no conformal Killing field, and k = h.
2. Lemma 7.2: n rescaled asymptotically flat solutions are inserted in small balls. Inverse bounds come from three limit problems.
3. Openness: the test is a strict inequality on finitely many balls.
4. Extension: no sequence that tends to the horizon has a limit in the maximal development, because a compact causal diamond would contain unbounded curvature. So attachment gives a Hausdorff manifold.

I checked step 1 as follows. For k = h: R + (tr k)² − |k|² = −6 + 9 − 3 = 0, and div(k − (tr k)h) = 0. A KID (N,X) satisfies 𝓛_X h = −2Nh up to sign, so X is conformal Killing. With 𝓛_X h = 2fh and R = −6, one gets −4Δf + 12f = 0, so f = 0 on a closed manifold, and X is Killing. **[PROVED HERE, agrees with the source]** I found no gap in steps 2 to 4. They use [V, Theorem 3.1] (attraction), which I did not check.

**Limit of this theorem.** For smooth data the *development* is smooth, but the *extension* has level J only, with charts of class at least C^40 in the Lean statement. The authors say: "We do not deduce a smooth passage by taking J → ∞" ([V], after Theorem B) **[READ]**. This is sufficient to refute SCC in the classes C², Lipschitz, and "continuous metric with L²_loc connection". It does not give a C^∞ extension.

### 1.3 The Lean statement

`lean/ComparatorChallenges/MultipleVacuumSingularities.lean`, theorem `multipleVacuumSingularities` **[READ]**. For all large J, each closed connected 3-manifold, each Λ, and each n > 0 there is a nonempty open set (`Basin`, with dense smooth members) such that for each datum the maximal development exists and each maximal development has `MultipleCollapse`.
- This contains a family, indexed by [0,1], of extensions with `Good`: vacuum with the same Λ, connected, second countable, strongly causal, proper, isometric open embedding of the development, and horizon equal to the new boundary.
- Openness is in the H^J × H^{J−1} norms on finitely many compact chart sets, relative to all valid constraint data.
- The comparator file ends with `sorry` by design. The solution module `OAI/.../StableAttractors/MultipleVacuumSingularities.lean` derives it from `theorems_A_B_C` and has no `sorry` itself. A text scan of all 4650 modules of the repository that it imports, directly or not (69 MB, comments removed), found no `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, or `extern`. The word `unsafe` occurs in 2 modules, each time in tactic code that produces a proof term for the kernel. A text scan is not a kernel check.
- No kernel check of this theorem was made here.

---

## 2. Smooth extensions on closed manifolds

### 2.1 Inputs

**(A) [VI, Lemma 21.6], "A local test for a smooth crossing" [READ, statement and proof].** There are asymptotically flat smooth vacuum data d̂ = (ĥ,k̂) on ℝ³ without global KIDs, a closed ball B, and a finite order N. Let smooth vacuum data on a *connected slice Σ* be sufficiently close to d̂ on a copy of B at order N, after a fixed change of coordinates and length unit. Then the maximal development M has an open region Q as in 1.1, and "there is a strongly causal smooth vacuum extension across an open null patch of H⁺(Σ) whose earlier side lies in Q." Future causal curves that leave M do not return.
The data d̂ are the smooth datum of [I, Theorem 6.2 (2)] with an exact Schwarzschild end of positive mass **[READ]**.

**(B) Hintz, arXiv:2210.13960, detailed main theorem (label ThmGlT) [READ, statement and definitions].** Hypotheses: a manifold X (no completeness or compactness condition), a point p, a smooth vacuum datum (γ,k) on X, an asymptotically flat vacuum datum on ℝⁿ∖K̂° with Λ = 0 and a polyhomogeneous expansion of positive order at infinity, and a smoothly bounded precompact connected neighborhood U of p on which (γ,k) has no KIDs. Conclusion: for small ε there are vacuum data on X that equal (γ,k) outside U and equal exactly (ε²γ̂, εk̂) on {|x̂| ≤ R₀}, x = εx̂, for any fixed R₀ with K̂ ⊂ B(0,R₀). No constant mean curvature (CMC) condition, no smallness, and no KID condition on the asymptotically flat piece.

**(C) [I, Theorem 7.2] [READ, statement].** One strongly causal smooth vacuum extension through a smooth open part of the horizon (Hypothesis 7.1) gives 2^{ℵ₀} maximal smooth vacuum extensions, pairwise not conformally equivalent. The theorem is stated for any connected Σ and is "independent of all three companion papers".

### 2.2 Two lemmas

> **Lemma 1 [PROVED HERE].** *Let Σ be closed and connected, (h,k) smooth vacuum data without global KIDs, p ∈ Σ. Then p has a smoothly bounded connected neighborhood U with no KIDs.*

*Proof.* KIDs are the parallel sections of a smooth connection on a bundle of rank 10 over Σ (values and skew first derivatives). Take q ≠ p and small closed balls B_r(q). The KIDs on Σ∖B_r(q) inject into the fiber at p. These subspaces decrease as r → 0, so they are constant for small r, and equal to the KIDs on Σ∖{q}. A parallel section on Σ∖{q} extends over q, since the connection is smooth there and parallel transport on small spheres tends to the identity. So it is a global KID, hence 0. Take U = Σ∖B_r(q) with r small. It is connected, since the dimension is 3. ∎

> **Lemma 2 [PROVED HERE].** *The datum d̂ of (A) satisfies the conditions of (B), with K̂ empty or a small ball.*

*Proof.* Near infinity d̂ is a time-symmetric Schwarzschild slice. In isotropic or harmonic Cartesian coordinates, ĥ − δ has a convergent expansion in 1/r that starts at order 1, and k̂ = 0. So it is polyhomogeneous with positive order. If K̂ is a small ball, the glued data equal the rescaled copy near the ball, and the ball is filled with the same copy. ∎

### 2.3 Theorem

> **Theorem 1 [PROVED HERE, conditional on (A), (B), and for part (iii) on (C)].** *Let Σ be a closed connected smooth 3-manifold. There are a finite order N and a nonempty set 𝒪 of smooth vacuum data (Λ = 0) on Σ, open in the H^N × H^{N−1} topology relative to the smooth constraint set, such that for each datum in 𝒪:*
> *(i) the maximal globally hyperbolic development M has a strongly causal smooth vacuum extension through an open null part of the future Cauchy horizon of Σ;*
> *(ii) M contains a sequence of points in the past of the crossing points along which the Kretschmann scalar is unbounded;*
> *(iii) M has 2^{ℵ₀} maximal smooth vacuum extensions, pairwise not conformally equivalent.*
> *In the same way one obtains data with such extensions in both time directions.*

*Proof.* Take a datum of [V, Lemma 7.1] on Σ (checked in 1.2) and p ∈ Σ. Lemma 1 gives U. Apply (B) with d̂ and with R₀ such that B ⊂ B(0,R₀). For one small fixed ε this gives smooth vacuum data d_ε on Σ that contain an *exact* copy of d̂ on B, rescaled by ε. So d_ε passes the test in (A) with distance zero. Fix this copy and the length unit ε. For smooth vacuum data d on Σ near d_ε in H^N × H^{N−1}, the restriction to the copy of B is near d̂ at order N. So d passes the test. This gives 𝒪 and (i), (ii). Hypothesis 7.1 of [I] is the content of (i), so (C) gives (iii).
For both time directions, insert a second copy, of (ĥ,−k̂), at a point p′. To have room, first make the background free of KIDs on small disjoint neighborhoods of p and p′ (Beig–Chruściel–Schoen, gr-qc/0403042, Theorem Tmain). The crossing regions are disjoint and lie on different sides of Σ. ∎

**Corollary [PROVED HERE, same condition].** SCC in the form "for a dense set, or a residual set, of smooth vacuum data on Σ the maximal development is inextendible" is false for **every** closed connected Σ. It fails in the C^∞ topology and in each H^j topology, j ≥ N. The class of extensions can be smooth, C², Lipschitz, continuous metric with L²_loc connection, or continuous metric, since a smooth extension belongs to each.

*Proof.* A nonempty open set does not meet the complement of itself, and the constraint set with the C^∞ topology is a Baire space. Finer topologies keep 𝒪 open. ∎

> **Theorem 2 [PROVED HERE, conditional on (A) and (B)].** *Let d₀ be any smooth vacuum datum on Σ, p ∈ Σ, and U a neighborhood of p that satisfies the condition of (B) for d₀. Then there is a datum with property (i) that equals d₀ outside U. The data near it have property (i) also.*

*Proof.* The proof of Theorem 1 with d₀ in place of the background. ∎

So no condition on the data outside one arbitrarily small ball can restore SCC, as soon as the data have no KIDs near one point. The change inside the ball is large in scale-invariant norms, of order one. It is concentrated: as ε → 0 the data converge to d₀ smoothly off p, h_ε → h₀ in L^q for q < ∞, and k_ε → k₀ in L^q for q < 3. **[INFERENCE** from the expansions in (B): h_ε is uniformly bounded, and k_ε has size ε^{−1} on a ball of radius about ε, with decay outside.**]**

### 2.4 Check of the maximality step

The one step that could fail in a new global setting is the claim that the crossing points are not already in the maximal development of the closed data. I checked it again. **[PROVED HERE, given the two stated properties]**
Let z be a crossing point, and let p_i be the curvature peaks. Given: p_i ≪ z for large i, through the region Q, and |𝒦(p_i)| → ∞. Let x_n ∈ Q, x_n → z in the patch, and suppose x_n → q in M. Chronological relations are open, so p_i ≪ x_n for n ≥ n(i), within M. In a globally hyperbolic M the causal relation is closed, so p_i ≤ q. Also p_i ∈ J⁺(Σ). The set J⁻(q) ∩ J⁺(Σ) is compact, and 𝒦 is bounded on it. This is a contradiction. So no such q exists, the glued manifold is Hausdorff, and it is a proper extension. Nothing in this argument refers to infinity, to the topology of Σ, or to the region outside the ball.

### 2.5 The assumptions (E2) and (E3) of FLUX_FLAT.md, Section 7.3

FLUX_FLAT.md outlines the same transfer (Claim G) with two unchecked assumptions. Decisions:

| assumption | decision | reason |
|---|---|---|
| **(E2)** For an open set of the data, some horizon point q has a past that meets the initial slice in a bounded set, and the curvature is unbounded in this past | **holds as a claim of the source** | [VI, Lemma 21.6] **[READ]**: J⁻(Q) ∩ Σ ⊂ int B, uniformly for all data close to d̂ on B. In the proof, late peaks satisfy p_i ≪ z for each ordinary horizon point z, with \|𝒦(p_i)\| → ∞. The asymptotically flat form of the second part is [I, (3.1) and (3.3) in the proof of Theorem 3.1 (1)] |
| **(E3), decay and regularity** The open set contains data that satisfy the conditions of Hintz, Theorem 1.2 | **holds as a claim of the source** | [I, Theorem 6.2 (2)] **[READ]**: the open set contains a smooth datum with an exact Schwarzschild end of positive mass. Hintz requires: smooth; ĥ−δ and k̂ polyhomogeneous at infinity with weights δ and 1+δ, δ > 0; vacuum with Λ = 0 **[READ]**. Lemma 2 compares them. A general member of the open set, controlled only in H^j_{1/2} × H^{j−1}_{3/2}, need not be polyhomogeneous. One member is sufficient |
| **(E3), no KIDs in some annulus** | **holds as a claim of the source, and is not needed** | [I, Section 6.3, second correction] **[READ]**: a "connected compact annulus outside r = 4 containing the patch without a Killing field". KIDs propagate through connected sets, so this annulus and each larger connected one has none. An annulus that lies only in the Schwarzschild end does have KIDs and must not be used. Hintz puts no KID condition on the insert |

**Comparison of Claim G with Theorem 1.** Claim G proves openness by extending nearby closed data on B to asymptotically flat data, with a correction in the annulus. Lemma 21.6 makes this step unnecessary: its test uses B only. Both arguments are consistent. Step 1 of Claim G can be sharpened: Hintz's detailed theorem gives an *exact* copy on B, and not only convergence. Step 3 is correct and is the argument of 2.4. **So Claim G holds, conditional on the same inputs as Theorem 1, and (E2), (E3) can be removed from its list of assumptions in favor of (E1) and the two cited statements of [I] and [VI].** (E1) stays unverified.

---

## 3. Gluing theorems

Each source was opened, and the statement was compared with the use. Hypotheses in the table are shortened.

| source | hypotheses | use here |
|---|---|---|
| **Hintz**, arXiv:2210.13960, Theorems ThmI, ThmIG, ThmGlT **[READ]** | background: smooth vacuum, any Λ, no KIDs on one connected neighborhood. Insert: asymptotically flat, Λ = 0, polyhomogeneous. No CMC, no nondegeneracy | **exactly the use needed.** Exact copy of a prescribed ball |
| **[V, Lemma 7.2]**, [VI, Proposition 21.5] **[READ, with proofs]** | background and insert without global KIDs; separation of scales | the same purpose inside the preprints. Gives approximation on the ball, sufficient for the test. So Theorem 1 does not depend on (B) alone |
| **Corvino–Schoen**, gr-qc/0301071, Theorem 2 (local deformation) **[READ]** | formal adjoint of the linearized constraints is injective on Ω (no KIDs); change of the constraint map small and supported in Ω | alternative proof of openness: a nearby closed datum can be joined to the exact exterior of d̂ over an annulus without KIDs. Not needed, since (A) is a test on B alone. Their asymptotic theorems glue a Kerr end and do not close the manifold |
| **Chruściel–Delay**, gr-qc/0301073, Theorem TIMP **[READ]** | IMP setting, and no KIDs on the annuli Γ(t₁,2t₁) | localizes connected sums. Does not remove the asymptotically flat end |
| **Isenberg–Mazzeo–Pollack**, gr-qc/0109045, main theorem and the asymptotically Euclidean version **[READ]** | compact CMC data, second fundamental form not identically 0, nondegenerate (no conformal Killing field that vanishes at the points, in the cases that need it). Later version: tr K constant near the points | **not suitable.** d̂ is not known to be CMC, and a neck to a closed piece keeps the infinite end. The result has one end, and is not closed |
| **Chruściel–Isenberg–Pollack**, gr-qc/0403066, Theorem Tlgluingv **[READ]** | smooth vacuum data, no KIDs on Ω₁ and Ω₂; no CMC condition | exact data off small balls. Same limit: it connects d̂ to a closed manifold by a neck, and the infinite end stays |
| **Carlotto–Schoen**, arXiv:1407.4766, Theorem thm:main **[READ]** | asymptotically flat data; cones with vertex far out | gives data on ℝ³ that are exactly flat outside a cone. The infinite end stays, and the theorem does not give a closed manifold. Not needed |
| **Czimek–Rodnianski**, arXiv:2210.09663 **[READ, statements]** | nearly Minkowski sphere data; energy difference positive and larger than C times the differences of the other charges | glues to Kerr with larger mass far out, without the 10 obstructions. It does not close the manifold: the charge condition needs increasing energy outward. Not needed |
| **Aretakis–Czimek–Rodnianski**, arXiv:2107.02449 (statements **[READ]**), 2107.02441 (abstract only) | data near Minkowski; matching up to 10 charges | the same |
| **Mao–Oh–Tao**, arXiv:2308.13031, Theorems thm:gluing-annulus, thm:obs-free-unit, thm:obs-free-af **[READ, statements]** | nearly flat annuli; ΔE > \|ΔP\| and bounds on the other charges | the same. Related solution operators are used in [I, Lemma 10.5] |
| **Beig–Chruściel–Schoen**, gr-qc/0403042, Theorems T1global, Tmain **[READ]** | compact: CMC data, density of "no global KIDs"; Tmain: no KIDs on a compact manifold with boundary implies small perturbations without local KIDs | supplies many backgrounds |

**Why a positive-mass end is no obstruction.** A nonflat time-symmetric vacuum datum on T³ does not exist (positive mass theorem, scalar curvature on the torus). Here the closed background has k ≠ 0, and R = −6 can hold on every closed 3-manifold. The mass of the insert is balanced by a correction of order ε of the background, which exists when there are no KIDs. This is the only global condition. **[INFERENCE, consistent with (B)]**

---

## 4. Openness, recollapse, and choice of topology

**Openness.** The bad set is open on Σ because property (i) is a consequence of strict inequalities on one compact ball. Perturbations elsewhere have no effect on Q, by finite speed. All perturbations of the constraints on Σ are permitted. **[PROVED HERE from (A)]**

**Recollapse is not relevant.** Three reasons. **[PROVED HERE]**
1. SCC asks whether M has an extension at all. One open patch at one boundary point is sufficient. What happens at the rest of the boundary has no effect.
2. In units of the inserted data, the horizon patch is reached in bounded time. In units of the background this time is O(ε). The data outside U give a solution for a fixed time that does not depend on ε. So the crossing occurs before any recollapse or singularity of the background.
3. The background of [V, Lemma 7.1] has k = ±h. Both signs are permitted. So the large-scale behavior may be expansion or contraction toward the future, on each Σ, S³ included.

An observer who does not enter Q can still end at a big crunch. So the extension is partial: it continues some observers, and not all of them. No statement is made that all observers can be continued. In the asymptotically flat case [I, Theorem A] almost every observer crosses. In the closed case only a nonempty open set of launches is claimed.

**Choice of topology.** The most complete statement is "every closed connected Σ". For one manifold, **T³** is the best choice: the literature on cosmological SCC (Gowdy, T²-symmetric, Kasner) uses it. CMC data on T³ that are not flat have tr k ≠ 0, so the maximal-slice turning point of a recollapsing universe does not occur, and this removes a possible objection. S³ gives the same theorem with a background of scalar curvature −6, which is not near the round sphere.

---

## 5. Which cosmological forms of SCC survive

"Refuted" means: refuted if the preprints hold.

| form | status |
|---|---|
| generic smooth data on closed Σ, inextendible as a smooth, C², or Lipschitz manifold | **refuted** (Theorem 1; also [V, Theorem C] for finite regularity) |
| the same with continuous metric and L²_loc connection, or continuous metric only | **refuted** |
| the same for one fixed topology (T³, S³, S²×S¹, hyperbolic) | **refuted**, all |
| the same for Λ ≠ 0 | **refuted** up to C² and lower classes by [V, Theorem C]. C^∞ extensions with Λ ≠ 0: not stated; I do not claim it |
| "only one time direction", for example toward the big bang | **refuted** as a statement on the whole past boundary of M, by a time-reversed insert |
| data that contain no nearly flat region, or no region like an asymptotically flat end | does not help as it stands. The test concerns the ball B only, and the end is not used. Data that contain no copy of B can also develop one later. **[INFERENCE]** |
| SCC with a smallness condition in a scale-invariant norm at all scales below a fixed one | **not touched** |
| SCC in a neighborhood of a given solution (Kasner, FLRW-type, Milne) | **not touched.** Theorem 2 gives bad data that are close to such a solution outside a small ball (after a small change that removes KIDs). It gives none in a small H^N ball about the solution |
| SCC in symmetric classes (Gowdy, polarized U(1), homogeneous) | **not touched.** The construction has no symmetry |
| inextendibility **through the singular end** ("big bang end", tip): no boundary chart at points where a crushing time function tends to its end | **not touched.** For the new example itself the tip is C⁰-inextendible in the sense of [I, Lemma 3.2] **[READ, statement]** |
| "for an open set of data, M is inextendible" | **not touched.** Good open sets and bad open sets can coexist |
| "most observers cannot be continued" for generic data | not decided here. In each example an open set of observers continues, so "almost every observer" is **refuted**. |
| genericity in a topology of low regularity | **not decided.** Openness is claimed at high order only. For the linearized reduced equation, decay holds exactly above the order j_c = (ν−1)/(ν−2), and rough data can grow below it ([V, Corollary after Proposition prop:sharp-free]). The authors add: "We infer no instability among vacuum constraint data" **[READ]** |

**The form with the best prospects** is a statement at the singular end: for generic data on closed Σ, no point of ∂⁺M in a continuous extension is a limit of points along which a given crushing time function tends to its end. This is the setting of FLAT_KASNER.md, OPEN_SET_BKL.md, and the FLRW and Gowdy theorems.

**Effect on entries of this repository. [INFERENCE]**
- TOP_DOWN_4.md defines the class 𝒟 to include "closed Σ, C^∞ topology". So its conclusion on SCC (Theorem T-S) is false on closed Σ also, under the working assumption. Its assumed statements cannot all hold there.
- ESTABLISHED_2.md, entry 6.2 (compact Cauchy horizons are nowhere dense on closed slices), is not contradicted. The horizon patches here are noncompact, and their generators run back to the tip.
- GOWDY_TOPOLOGIES.md and FLAT_KASNER.md, Corollary 3, concern symmetric classes and are not affected.

---

## 6. The flux criterion on the transferred example

Criterion (FLAT_KASNER.md, Theorem 2; REVIEW_FLAT_KASNER.md, Sections 2.3 and 7): a harmonic time t with timelike gradient on the past of a boundary chart W, compact level sets, finite flux μ₀, and divergence of I = ∫N(tr K − K(v,v))dt on a set of vertical curves of positive measure. Conclusion: no extension with continuous metric and locally integrable connection.

**The criterion does not apply, and the hypothesis that fails is the divergence. [PROVED HERE]** Let W be a small boundary chart at a smooth crossing point, with W ⊂ Q.
1. The metric of the extension is smooth on a neighborhood of the closure of W. So the connection is bounded, and ∫_W |Γ| < ∞.
2. Finite flux holds for each harmonic time on J⁻(W) ∩ J⁺(Σ), since J⁻(W) ∩ Σ ⊂ B is compact.
3. If a harmonic time with the required properties exists on J⁻(W) ∩ J⁺(Σ), then Theorem 2, in the form of the review without the common limit, gives lim inf I < ∞ for almost every vertical curve. So I diverges on no set of positive measure.

There is no contradiction: Theorem 2 *is* the statement that divergence is impossible in the presence of such an extension. Two situations are possible.
- **t has a finite limit at the crossing points, with timelike gradient there.** Then N and K are bounded near the patch, and the range of t is finite. So I is finite directly. The patch is then not at the end of t, and the form of the criterion "at the end of t" fails also in its first hypothesis.
- **t → ∞ at the patch.** Then the slices approach a smooth null hypersurface and tilt without bound, as for flat Kasner, Misner, and the horizon cases in REVIEW_FLAT_KASNER.md, Section 2.4. There K(v,v)/tr K → 1 with an integrable difference.

**Check with the exact identity (FLUX_FLAT.md, Lemma 1). [PROVED HERE, from that lemma]** P(4κ−3P) = δ² − 2N²R, and for κ > 0 each timelike curve has I ≥ ¼∫(δ² − 2N²R)/κ dt. If a harmonic time as above exists near the patch with κ > 0, and ∫N²R₊/κ dt < ∞ along the curves, then the finite lower limit of I forces ∫d² κ dt < ∞ on almost every vertical curve, d the distance from the flat Kasner state. So toward the patch the geometry must approach the flat state in the mean-square sense. This is what a smooth null hypersurface does when the slices tilt toward it, as in the Taub–NUT row of FLUX_FLAT.md, Section 3. There is no conflict. At the tip the curvature is unbounded, but the vertical curves of W do not end at the tip.

**Check with Theorem D of FLUX_FLAT.md. [PROVED HERE, conditional on that theorem (unreviewed) and on Theorem 1]** Its part (b) says: a datum (h,K,N₀) in 𝓡 = ∩_L 𝒪_L has no future extension with continuous metric and Γ ∈ L¹_loc. Each datum in the set 𝒪 of Theorem 1 has one. So 𝓡 ∩ (𝒪 × {N₀}) is empty for **every** initial lapse N₀. By the Baire property there are a number L and a nonempty open set 𝒪′ ⊂ 𝒪 with 𝒪_L ∩ (𝒪′ × {N₀}) empty. For each datum in 𝒪′ and each t, either the harmonic levels do not form compact spacelike Cauchy slices up to t, or the infimum of I over timelike curves from Σ to the level t is at most L.
- So statement (D), density of 𝒪_L, is **false on 𝒪**. This confirms the consequence stated in FLUX_FLAT.md, Section 7.3, under the same conditions.
- It is consistent with Theorem D (c) and Corollary F there. 𝒪 is open and disjoint from 𝓡, so it is disjoint from the closure of 𝓡. Hence 𝒪 contains no class A datum and no T³ Gowdy datum in that closure. This agrees with the construction: the data in 𝒪 contain a localized region with large scale-invariant norm.
- It is consistent with Theorem 2. Theorem 2 changes a datum by a large amount in H^N inside a small ball. It gives no bad datum in a small neighborhood of a homogeneous datum.

**Existence of the harmonic time is a second open hypothesis.** For this example I know no proof that a harmonic time with compact Cauchy level sets exists up to the horizon patch. The criterion requires it. The example does not need it. **[INFERENCE]**

**At the tip** no extension exists ([I, Lemma 3.2]), and the criterion says nothing about it, since no boundary chart occurs there.

**Lesson for statement (W) of FLAT_KASNER.md.** (W) asks for divergence for generic data of a given open set near a spacelike singularity. (W) for generic data on all of a closed Σ is false under the working assumption. It must be restricted to an open set or to the singular end. **[PROVED HERE, by 3. above, when the harmonic time exists; otherwise (W) has no content at the patch]**

---

## 7. What the conclusion depends on

0. **Two levels of support.** The finite-regularity statement (1.2, 1.3) has a claimed complete Lean proof, including the attraction theorem. The C^∞ statement (Theorem 1) for closed Σ is not in that Lean theorem. It rests on the text of [VI, Lemma 21.6] and on Hintz's theorem.
1. **Load-bearing and not verified here:** the stable self-generated interior for smooth data at finite order N ([I, Proposition 5.1], with [III], [IV]), and the smooth horizon off one generator ([I, Proposition 2.1, chapter Aj]). See CHECK_OPENAI_COLLAPSE.md, Section 3, steps S1 and S2. Of S2, only the local part near the tip is needed. The matching to null infinity and the exterior stability theorem [II, Theorem 14.1] are **not** needed. So the closed case needs *less* than the asymptotically flat case.
2. **[V, Theorem C]** uses a different interior ([V, Theorem 3.1]) with the same tools [II], [III], [IV]. So the two routes to the closed case are not independent.
3. The gluing step has two different proofs: (B), and [V, Lemma 7.2]. I read the statement and definitions of (B), and the full proof of [V, Lemma 7.2]. The KID condition holds.
4. An obstruction (case (c)) would have to come from the gluing, from the past of the crossing region, or from maximality. None was found: the past is compact, the gluing needs only the absence of KIDs, and maximality is local (2.4).

**Next checks, in order of value.** (1) A kernel check of `multipleVacuumSingularities`, since its formal statement contains the failure of SCC on closed manifolds in the class C² and below. (2) A second reading of [VI, Lemma 21.6]. (3) Nothing further on gluing.

**Reading record.** Read in full: [V, Section 7]; [VI, Lemmas 21.4 and 21.6, Proposition 21.5] with proofs; [I, Lemma 10.5] with proof; [I, Theorem 3.1 (1)] with proof. Read in part: [I, Sections 1 to 3, 5 to 7, chapter Aj]; [V, Sections 1, 3, 4, 8]; [VI, Section 21]; the comparator file. Not read: the analytic parts of all papers. All downloads were temporary and are deleted.
