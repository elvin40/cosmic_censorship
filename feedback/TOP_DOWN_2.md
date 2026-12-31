# Top-down proofs of weak and strong censorship, second version (2026-12-31)

One author (AI), no second reader. This file replaces TOP_DOWN.md. It is a consolidation: it proves only short connecting arguments, marked [HERE].
Vacuum, Λ = 0, 3+1 dimensions, smooth data, no symmetry, unless a line says otherwise.

**Neither conjecture is proved.** Three complete implications are written. All assumed statements are in Section 3.

**Evidence marks**

| mark | meaning |
|---|---|
| [PUB id] | published theorem or arXiv paper of human authors, used as stated; proof not checked here |
| [PRE id] | unrefereed preprint on which a step depends |
| [REV file; review] | proved in the project and read by one AI referee; repairs included |
| [PROJ file] | proved in the project by one author, not reviewed |
| [OUT file] | outline: all steps named, routine parts not written |
| [HERE] | short argument in this file, not reviewed |
| [NUM], [HEUR] | numerical; heuristic |
| [ASSUMED Mk] | assumed lemma k of Section 3 |
| [LEAN name] | the abstract statement builds in Lean 4 with only the three standard axioms; its hypotheses about gravity are not checked in Lean |

"Reviewed" never means refereed by a human expert. Theorem names: **T-W** (Christodoulou's definition), **T-W'** (per-direction definition), **T-S** (strong censorship, L² connection).

---

## 1. Definitions

### 1.1 Complete future null infinity

Let C₀⁺ be an early outgoing cone. In the data space X_R (smooth vacuum data equal to a slice of a Kerr metric outside the ball B_R) it lies in the exact exterior. X_R must be read with the repairs of REVIEW_WCC_REDUCTIONS 2.4: a fixed finite-dimensional family of Kerr slices, and a choice of B₀ that is local in the data.

**Definition W (Christodoulou 1999).** For each A > 0 there is a domain B ⊃ B₀ on the initial slice such that every null generator of the boundary of the domain of dependence of B has affine length ≥ A, measured from its intersection with C₀⁺. A generator counts until it leaves this boundary. B is an arbitrary domain.
- Functional: Λ_R(x) = sup over B ⊃ B_R of the least length, Λ = lim_{R→∞} Λ_R. Λ = ∞ implies completeness.
- *Variant Λ°:* the whole affine lifetime counts. Λ ≤ Λ°. *Variant Λ°_sph:* as Λ°, but B only a coordinate ball. Λ°_sph ≤ Λ°.

**Definition W' (Shlapentokh-Rothman, Definition 1.2, doi 10.5802/crmeca.284).** Let A(s,ω) be the maximal affine length of the incoming null geodesic that starts at parameter s on the generator ω of C₀⁺. Complete means: for **every** ω, lim_{s→∞} A(s,ω) = ∞.
- *Weaker per-direction version, W'':* for every ω, limsup_{s→∞} A(s,ω) = ∞.

| property | W, Λ, Λ°, Λ°_sph | W'' | W' |
|---|---|---|---|
| good set is a countable intersection of open sets | yes [REV FULL_WCC_REDUCTION; REVIEW_WCC_REDUCTIONS] | yes (proved in REVIEW_WCC_REDUCTIONS 1.2) | not in general; an abstract counterexample exists (same file 1.3) |
| density of good data implies genericity | yes | yes | **no** by semicontinuity alone |
| loss of null infinity only inside one open hemisphere of directions | **not detected** by Λ and Λ° [PROJ S1_WEAK Theorem 1]; Λ°_sph has no such freedom, one direction with short rays counts | one direction with short rays counts | same |

No implication between W and W' is proved in either direction (REVIEW_WCC_REDUCTIONS 1.5).

### 1.2 Extension classes for strong censorship

An extension of the maximal development M is a smooth isometric embedding onto a proper open subset of a connected Hausdorff 4-manifold. No field equation is imposed outside M.

| class | metric of the extension | note |
|---|---|---|
| **C²** | C² (or C^{1,1}) | smallest class |
| **Lipschitz** | locally Lipschitz | the 2026 preprints on Kerr Cauchy horizons conclude in this class (2603.17911, 2604.04877), given a lower bound of the tail |
| **class X** | continuous, Christoffel symbols in L²_loc | Christodoulou's class; T-S uses this class |
| C⁰ | continuous | the statement is false near Kerr, given exterior stability [PUB 1710.01722]; it holds for the spacelike singularities of Section 5 |

C² ⊂ Lipschitz ⊂ class X ⊂ C⁰. So exclusion in class X implies exclusion in the first two.

**Contacts.** Let f be the Lipschitz graph of the boundary of M in an exit chart of a class-X extension. At almost every point the tangent plane is spacelike (**type 1**), or null with relatively compact causal past on Σ (**type 2**), or null with noncompact causal past (**type 3**) [PROJ FULL_SCC_REDUCTION Lemmas 2.1 to 2.3].

**Tidal functional.** A *seed* z is a unit future timelike vector on Σ, ξ_z its geodesic, T its lifetime, and
J(z) = max(T, ∫₀^T |∫₀^s R(E_i,ξ̇,E_j,ξ̇)dt|² ds) in a parallel frame. μ is a smooth positive measure on seeds. (d,z) ↦ J is lower semicontinuous.

### 1.3 Data spaces, and genericity

Generic = the exceptional set is meagre.

| space | content | used in |
|---|---|---|
| X_R | Kerr slice outside B_R, C^∞ topology | T-W, T-W' |
| 𝒟 | weighted smooth data, h−h₀ = O(r^{−1}), k = O(r^{−2}) with derivatives; or closed Σ with the C^∞ topology | T-S |
| 𝒟_w, w = 3+ε₀ | Kerr plus tails of rate r^{−s}, all s < w | only for the result 5.1.5 |
| 𝒟_int | data on a hypersurface inside the hole that approach Kerr at a rate v^{−p}, p > 1 | only for the result 5.1.4 |

**𝒟_w is meagre in 𝒟** [PROJ SLAB_CAUCHY Lemma 8]. So a genericity statement in 𝒟_w says nothing about 𝒟.

### 1.4 Which theorem is stated for which definition

| theorem | definition or class | data space |
|---|---|---|
| T-W (2.1) | W, through Λ; so also Λ° | X_R |
| T-W' (2.2) | W'; a part of it gives W'' | X_R |
| T-S (2.3) | class X; the C² variant is 2.3.4 | 𝒟 |
| 5.1.1, 5.1.2, 5.1.3 | C⁰ extensions | closed Σ, relative smooth topology |
| 5.1.4, 5.1.5 | class X, part u < u_f of the Cauchy horizon only | 𝒟_int, 𝒟_w |
| 5.1.6 | smooth Ricci-flat extensions only | closed Σ |
| 5.1.8 | C², and C⁰∩W^{3,2}_loc | 𝒟 |
| hidden vertices (5.2) | "not visible from a regular segment of null infinity"; independent of W and W' | exact solutions, or data that contain a large enough copy |

---

## 2. The proofs

### 2.1 T-W: weak censorship, Christodoulou's definition

> **Theorem T-W [HERE, given M1, M2, M3, M4].** *The data in X_R with complete future null infinity in the sense of Definition W form a residual set.*

| step | statement | mark |
|---|---|---|
| 1 | If complete data are not residual, there is a nonempty open 𝒪 ⊂ X_R and m, R′ with Λ_{R′} ≤ m on 𝒪 | [REV FULL_WCC_REDUCTION Theorem A; REVIEW_WCC_REDUCTIONS]; abstract part [LEAN Reduction.reduction] |
| 2 | For x ∈ 𝒪 null infinity is lost in at least four directions, not in one closed hemisphere, at retarded time ≤ Λ(x) or arbitrarily little later | [PROJ S1_WEAK Theorem 1, Corollary 3.5] |
| 3 | For a nonmeagre set of x ∈ 𝒪 there is a terminal past set (TIP) with relatively compact trace, visible in some direction | [ASSUMED M1] |
| 4 | It contains a minimal one, P, with ideal end point p | [REV FULL_WCC_REDUCTION Lemma 4.1; same review]. Part (iii) of Lemma 4.2 there is not used |
| 5 | For a nonmeagre subset, P can be chosen noncollapsed with bounded normalized energy at all late scales | [ASSUMED M2] |
| 6 | There is a nonempty open 𝒪′ ⊂ 𝒪 on which one bound n holds for one end point of each datum, and the data of step 5 are nonmeagre in 𝒪′. (The end points of the other data of 𝒪′ need not be visible.) | [PROJ COMBINE Proposition 5] |
| 7 | The pairs (rescaled germ, curvature defect measure) lie in a compact metric space 𝒦 with a continuous semiflow Φ. Γ(y) = the singular end points of y with orbit in 𝒦 has a closed graph | [ASSUMED M3 (b), (c)]; compactness [OUT TOP_DOWN 7.2 (ii)] from [PUB 1204.1767, 1807.08306]; weak limits [PROJ L2_L3 Theorem 2.2] |
| 8 | Each limit set ω(x,p) of step 5 contains a nonflat germ: a log-time window of fixed length cannot have only flat limits | [PROJ TOP_DOWN Theorem 7.4 (c), given M3 (a)]; its form for one past set P is [OUT TOP_DOWN 7.4, local form]. Lower bound of the energy: [PROJ EPS_REGULARITY Theorem 1] |
| 9 | If p is visible, ω(x,p) contains no germ with an outer trapped sphere that encloses the past of the end point | [REV FULL_WCC_REDUCTION Proposition 3.2]; directional form [PROJ S1_WEAK Proposition 4]; openness of trapping |
| 10 | There is a residual G ⊂ 𝒪′: for x ∈ G, p ∈ Γ(x), each neighborhood V of the chain component C(x,p) ⊃ ω(x,p), and each neighborhood B of p, every y near x has q ∈ Γ(y)∩B with ω(y,q) ⊂ V | [PROJ COMBINE Theorem 2]; the continuity of the gauge was not verified there |
| 11 | Take x ∈ G that is also one of the data of step 5, with visible p. Then step 10 is false for x | [ASSUMED M4] |

Steps 10 and 11 contradict each other. So 𝒪 does not exist. ∎
*Same conclusion for Λ°, since Λ ≤ Λ°.*

**Dependence.** M1 → 3; M2 → 5 → 6; {6, M3} → 7, 8; 9 independent; {6, 7} → 10; {8, 9, 10, M4} → contradiction.
**Not used:** the outcome of an instability, a self-similar limit, S\* of FULL_WCC_REDUCTION, or a survival time.

**Weakest proved links** (they must be read by a second person before M1 to M4 are attacked): step 10 (gauge continuity), step 8 in its local form, step 9 in its directional form.

**Alternatives for a part of the chain.**
- *Statement (C):* scale-invariant bounds of curvature and one derivative, finite for one end point of nonmeagre many data. (C) implies M2 and makes M3 unnecessary. {M1, (C), M4} gives T-W. (C) is stronger than M2.
- *Lemmas L5 and L6 of TOP_DOWN* (a slowly growing dual solution at each visible end; bounded variation along lines) replace M3 and M4: [PROJ TOP_DOWN T-W2]. Nothing new was obtained on L5, L6.

### 2.2 T-W': weak censorship, per-direction definition

**What changes.**
1. Density of complete data does **not** imply genericity (Section 1.1). One must add a statement on single solutions: M11.
2. Step 2 of T-W is lost. Loss in one direction counts, so the freedom to choose B does not help.
3. M1 is replaced by M10, which must treat loss in a single direction.
4. Steps 4 to 11 do not change. They are local at the singular end.

> **Theorem T-W' [HERE, given M10, M11, M2, M3, M4].** *The data in X_R with complete future null infinity in the sense of Definition W' form a residual set.*

| step | statement | mark |
|---|---|---|
| 1' | The set of data with property W'' is a countable intersection of open sets | [REV: proved in REVIEW_WCC_REDUCTIONS 1.2]; by one referee, so one source |
| 2' | If W'' is not residual, there is a nonempty open 𝒪 on which every datum has a direction ω with limsup_s A(s,ω) < ∞ | from 1' [HERE]: the set is G_δ, so it is not dense |
| 3' | For nonmeagre many x ∈ 𝒪 there is a TIP with relatively compact trace, visible in some direction | [ASSUMED M10] |
| 4' | Steps 4 to 11 of T-W give a contradiction. So W'' is residual | [ASSUMED M2, M3, M4] and the marks there |
| 5' | On a residual set, W'' implies W' | [ASSUMED M11] |
| 6' | Intersect the two residual sets | [REV: REVIEW_WCC_REDUCTIONS 1.5, Proposition] ∎ |

*Without M11* the same proof gives the weaker theorem: **W'' holds for generic data, given M10, M2, M3, M4.** Here density is sufficient.

**The independent group's reduction of W'.** With data on their full weighted space, W' is equivalent to the pair {C, N}: C = "nonmeagre failure implies a common open set of data and directions with one lifetime bound at all late s"; N = "no such common set exists" [astra_b/REPORT_B2, internal checks only]. C contains the step that M11 supplies here. N contains the exclusion that M10 and M2 to M4 supply. The early cones that the definition needs exist for their whole space, given 2405.00735 [astra_b/REPORT_B1, internal checks only].

### 2.3 T-S: strong censorship, class X

> **Theorem T-S [HERE, given M2, M3, M4, M6, M7, M8, M9].** *The data in 𝒟 whose maximal development has a future extension in class X form a meagre set.* The past direction follows by (h,k) → (h,−k).

| step | statement | mark |
|---|---|---|
| 1 | Bad data E = E₁∪E₂∪E₃, by the type of a contact set of positive measure. T-S holds if and only if each E_i is meagre | [PROJ FULL_SCC_REDUCTION Theorem 1] |
| 2 | A class-X extension gives J < ∞ on a positive-measure set of seeds that end on the contact set | [PROJ SCC_DENSITY Section 2]: Proposition 8 of a public repository, derived again; the critical estimate was derived again in REVIEW_SLAB 4.4, the covering step in SLAB_CAUCHY 4.1 |
| 3 | If E_i is not meagre there is a **bad triple of type i**: a nonempty open U ⊂ 𝒟, a seed ball O, and K ∈ ℕ, such that the d ∈ E_i for which ≥ 99.5% of O has J_d ≤ K and ends on the type-i contact set are nonmeagre in every nonempty open subset of U | [HERE], from step 2: Lebesgue density, countable union, Baire category |
| 4 | For a bad triple, **every** d ∈ U has J_d ≤ K on ≥ 99.5% of O | [REV SCC_WEAKFORM 4.1; REVIEW_SLAB 4.2]: this set is closed |
| 5 | **Type 1** has no bad triple | [ASSUMED M9]; in class C² a theorem (5.1.8) |
| 6 | **Type 2.** For nonmeagre many d ∈ U, either (2a) at least 1% of O ends on the horizon of one singular end point p with compact trace, and p is not enclosed by outer trapped spheres at arbitrarily small scales, or (2b) not | [HERE], definition of the cases |
| 7 | Case (2a) is impossible: steps 5 to 8, 10, and 11 of T-W apply to p. Visibility was used there only in step 9. Here a trapped limit germ is excluded by the case itself, since trapping is open | [ASSUMED M2, M3, M4] |
| 8 | Case (2b) is impossible | [ASSUMED M8 (ii)]; compact horizons of smooth Ricci-flat extensions are a theorem (5.1.6) |
| 9 | **Type 3.** Let S(d) be the seeds that end on {v = ∞, u < u_f(d)} of an end that settles (Section 3, condition (Set)). Either (3a) nonmeagre many d ∈ U satisfy (Set) with 0 < \|a\| < M and μ(O∩S(d)) > 0.01 μ(O), or (3b) not | [HERE], definition of the cases |
| 10 | Black-hole seeds are led to case (3a): settling | [ASSUMED M6] |
| 11 | with \|a\| < M: the data with an extremal final hole are meagre | [ASSUMED M7] |
| 12 | At each d with (Set), 0 < \|a\| < M, the window property (P) holds: a small far pulse changes the tidal primitive in one late window by b_n, with b_n² ≫ the frequency shift | inside the hole [REV SLAB_FULL Theorems A, B′, C; REVIEW_SLAB]; arrival of the pulse from Cauchy data [PROJ SLAB_CAUCHY Theorem 1, Corollary 2], **not reviewed**. No longer assumed. No preprint is used here, because (Set) is a hypothesis on d |
| 13 | Case (3a) is impossible (Lemma 2.1 below) | [HERE] from step 12 |
| 14 | Case (3b), for all reasons other than M6 and M7, is impossible | [ASSUMED M8 (i)] ∎ |

> **Lemma 2.1 [HERE].** *Let (U,O,K) be a bad triple. Then U contains no datum d with (P) and μ(O∩S(d)) > 0.01 μ(O).*

*Proof.* Suppose d is one. Take a compact S ⊂ O∩S(d) with μ(S) > 0.01μ(O). By (P) there are d_n[t] → d, t ∈ [−1,1]. For z ∈ S outside a set of measure → 0, the set of t with J_{d_n[t]}(z) ≤ K has length → 0 (KERR_INTERIOR 4.2, reviewed). By Fubini, for large n some t has J > K on a part of S of measure > 0.01μ(O) − o(1), and more than 0.005μ(O). Since d_n[t] ∈ U, this contradicts step 4. ∎
The datum d need not be bad, and one datum in U is sufficient. This is the argument of SLAB_CAUCHY Proposition 9 with a weaker hypothesis on O.

**2.3.4 Variant in class C².** M9 is not needed. In case (2a) a weaker form of M4 is sufficient: the end may persist if its horizon loses C² regularity (HORIZON_LOSS, conditional on its items (E) and (NL)). M8 is still needed for compact horizons, because 5.1.6 assumes a smooth Ricci-flat extension and class C² does not.

**2.3.5 A different architecture with one assumed lemma.** The independent group proves that strong censorship in class X and in the Lipschitz class follows from one statement, C-A3: *in no relatively open part of a residual set of data does every datum carry a coherent packet of incomplete geodesics with fixed constants* [astra/REPORT_15, REPORT_16, internal checks only]. Their A3 is sufficient for the full conjecture and is not known to be weaker than it. The structural version ("full curvature rank excludes a packet") is refuted by an example on closed vacuum data (REPORT_16, 16.5). So this reduces the number of statements, not the difficulty.

---

## 3. The assumed lemmas

**Conventions.** For a TIP P with compact trace and end p: s = remaining scale along a maximal foliation near the end, e = |E|²+|B|², 𝓔_R(s) = ∫e over the part of the slice within distance Rs of P. s𝓔_R is scale-invariant. *Noncollapsed:* volume ratio ≥ ½ at scales ≤ 4s, width of P ≤ Cs, lapse ≥ c₀. "Weaker" in the last line of each lemma means: a model of the same general type is known in which the lemma holds and censorship fails.

### M1. Null infinity (Definition W)

> *Let 𝒪 ⊂ X_R be nonempty and open with Λ_{R′} ≤ m on 𝒪. Then the set of x ∈ 𝒪 that have a TIP with relatively compact trace, contained in the past of a regular segment of null infinity over some open set of directions, is nonmeagre.*

- **Serves:** T-W step 3.
- **Known toward it.** A failure needs ≥ 4 lost directions not in a closed hemisphere [PROJ S1_WEAK Theorem 1]. On finite incoming cones the energy up to the loss time is bounded outside solid angle C M/v [PROJ S1_WEAK Theorem 2, from published monotonicity and positivity]. A failure at the first loss time u\* needs ‖∇^kΞ‖_{L²} ≥ c v^{k/2} on all late cones for each k ≥ 5, Ξ = r·(ingoing shear) [OUT S1_WEAK 4.2]. A loss that is self-similar about a point of null infinity is excluded [PROJ S1_VACUUM Theorem 4].
- **What remains.** Case (i): hidden black holes that reach null infinity in bounded retarded time; case (ii): incomplete rays that run to infinity. Common estimate: *no transfer of shear to angular scales ≲ v^{−1/2} on one sequence of late cones, for all directions outside one hemisphere.*
- **Refuted.** Energy, mass, or Bondi flux alone (ledger 4.2). The stronger statement "regular null infinity is lost only through a visible singularity" for general matter (S1_SCRI Theorem 3, photon rocket).
- **Controls.** Photon rocket: complete in the sense of W, so no counterexample to M1. Minkowski: empty. Four or more accelerating bodies that drop collapsing clumps: possible matter counterexample [HEUR].
- **Weaker than the conjecture?** Yes: the spherical sigma model has the analog of M1, and censorship fails there.

### M2. Bounded normalized energy

> *Let 𝒪 be an open set of data and let nonmeagre many x ∈ 𝒪 have a singular TIP with compact trace (visible for T-W, T-W'; with case (2a) for T-S). Then for nonmeagre many x one such P is noncollapsed, and limsup_{s→0} s𝓔_R(s) ≤ K_R(x) < ∞ for each R, with K_R of at most polynomial growth in R.*

- **Serves:** T-W step 5, T-W' step 4', T-S step 7. It is the entry to every local argument.
- **Equivalent and weaker inputs.** With bounded strain (s·sup(|k|+|∇log n|) ≤ A) it is equivalent to a bound of ∫∫|curl k|² over windows [PROJ L2_L3 Theorem 3.1]. The part of curl k at normalized frequency ≤ M is bounded [PROJ RATE_ONE Proposition 2]. So only high-frequency magnetic curvature remains. *Form along one sequence of scales:* sufficient for nonflat limits (step 8). The semiflow in step 7 needs the limsup form; no substitute is known.
- **Closed cases.** Curvature in which E or B dominates in the mean [PROJ L2_L3 Corollary 3.2]. Exact homothetic or echoing ends with compact smooth P∪N (trivial). Packets along the past cone when the corrected blueshift rate κ\* < 1 [PROJ exponents, packets HEUR; RATE_ONE Proposition 1]. κ\* > 1 is excluded at attracting hyperbolic generators of homothetic and echoing vertices [PROJ RATE_ONE Theorem 4, one step in outline].
- **First failing line.** Transport of high-frequency curvature along rays if only first derivatives of the metric are bounded.
- **Refuted.** A bound by strain in one window (plane waves, L2_L3 3.5). "Small normalized energy at one time implies regularity" (ledger 5.3). A uniform bound K over data. "κ < 1 on the past cone implies M2" (ledger 5.7). Any universal monotone functional (ledger 4.1). The Kenig–Merle method (ledger 5.1).
- **Controls.** Kasner (−1,2,2)/3: s𝓔 = 10.08 constant. A whole slice near a spacelike singularity: s𝓔 → ∞, so M2 must be local at P. Rough vacuum examples: s𝓔 = ∞.
- **Weaker?** Yes: holds at the stable naked sigma-model solution.

### M3. Continuity of the curvature energy

> *Vacuum slabs of unit size, noncollapsed, with energy ≤ K on slices, converging weakly in H²×H¹.*
> *(a) If the limit is flat: energy at the end − energy at the start + outgoing flux → 0.*
> *(b) In general: the limit and the microlocal defect measure of the curvature at the start determine this pair at the end, continuously.*
> *(c) The property "p is a singular end point" is closed under this convergence.*

- **Serves:** T-W steps 7, 8; T-W'; T-S step 7.
- **Known.** |E|²−|B|² and E·B pass to weak limits, so lost curvature looks like radiation [PROJ L2_L3 Theorem 2.2]. (a) holds if curvature is bounded in L^p, p > 12/5 [PROJ L2_L3 Theorem 4.1]. (a) holds with a rate if first derivatives of the metric are bounded in L²_tL^∞ [OUT L2_L3 Theorem 4.2]. The exact vacuum cancellation at second order was derived twice (ledger 5.4).
- **What remains.** For (a): remove a logarithm of the highest frequency. For (b): uniqueness of transport on limits with only H² regularity.
- **Refuted.** The critical estimate on non-vacuum backgrounds. A local cubic correction of the energy (L2_L3 Proposition 4.3). The published Burnett-type theorems do not contain (a).
- **Controls.** Oscillating plane waves: defect present, |E|² = |B|². D = 5: gain ν⁰; D = 6: wrong sign.
- **Weaker?** Yes: it says nothing on stability.

### M4. No stable limit set

> *Let x be smooth vacuum data, p a singular end point with compact trace, orbit in 𝒦, whose chain component C(x,p) contains a nonflat germ and whose limit set contains no enclosing trapped sphere. Then there are a neighborhood V of C(x,p) in 𝒦, a neighborhood B of p, and smooth vacuum data y_k → x such that no singular end point q ∈ Γ(y_k)∩B has ω(y_k,q) ⊂ V.*

(Two changes against L4 of TOP_DOWN: V is a neighborhood of the chain component, and **all** singular end points q count, not only visible ones. COMBINE Theorem 2 gives a q without visibility, so the older wording is not sufficient.)

- **Serves:** T-W step 11, T-W', T-S step 7. It is the final contradiction of every local argument.
- **Consequence of M4 alone [HERE, OUTLINE, in the setting of COMBINE 3.1].** *The data that have an untrapped singular end point with bounded rescaled geometry (statement (C) at this point) are meagre.* Reason: for such data M2 and M3 are not needed; use steps 6, 10, 11, and COMBINE Proposition 6 for nonflatness. This includes all ends with self-similar or echoing limits. It serves both conjectures.
- **Closed cases.** Homothetic vertices with an axis and a second Killing field, and all vertices of F(ε,c): the hypothesis is empty, since all are hidden (5.2.4, 5.2.5). Near flat space: empty (5.2.6). Searches (1,839, over 3,000, and 1,295 seeds) found no smooth axisymmetric vertex without a second Killing field; isolated ones are not excluded [NUM].
- **Exact tools in the exterior.** Each marginal sphere around a homothetic vertex satisfies ∮|ζ|²+½∮a|χ̂|² = 4π [PROJ EXTERIOR Theorem 1].
- **Two sufficient routes.** (T) Every nonflat smooth vertex has an enclosing trapped sphere: then M4 is empty for homothetic limits. (G) A linearized solution supported in the closed past of p that grows slower than e^{2t}: then some smooth perturbation grows. Growth gives M4 for a single hyperbolic limit only.
- **Refuted.** "Naked implies unstable" without vacuum (ledger 3.1). Arguments on the interior or the past cone alone (3.2). Canonical energy (4.4). "A growing mode is sufficient" for chaotic limit sets. Exterior smooth pulses as mechanism for κ\* < 1 (2.1). Inversion in four dimensions (INVERSION Theorem 1). Any order between polarized and twisted solutions (4.3). Scale-invariant pointwise monotone quantities conditioned on "untrapped" (3.8). A dimension-independent argument, for limit sets that contain a horizon (WHY_FOUR 6.1).
- **Controls.** Stable naked sigma-model solution: M4 is false there. Kasner, K = 1/3 scalar solution: trapped, not concerned. Six-dimensional cones: unstable [PROJ INVERSION Theorem 3].
- **Weaker?** Not established. The model "accelerating body" in COMBINE 1.2 no longer separates it for Definition W, since it is complete there. The other model (dimension ≥ 5) is numerical and contradicts M4 itself for limit sets with a horizon. Logically M4 is silent on M1 and on unbounded ends.

### M5. Horizon necks (a part of M2 and M4, not an additional hypothesis)

> *For generic data no singular TIP that is visible is reached along a tube of outermost marginally outer trapped spheres whose waist tends to 0.*

M2 asserts that nonmeagre many data have one end with bounded normalized energy, and M4 concerns every untrapped limit set. So necks are already covered there: they are cases in which M2 or M4 is most in doubt. M5 names this part, because it has its own theory.
- **Known.** Along a stable tube: ρ′ ≤ ½⟨|V|²⟩^{1/2} + (2√2)^{−1}⟨f|χ̂₋|⟩ρ, ρ = λ₁^{−1/2} [PROJ NECK2 Theorem 1]. So a pinch between parts of fixed area is excluded if
 **(5a)** ∫sup|χ₊|dt < ∞ and ∫sup(f|χ̂₋|)dt < ∞ up to the singular time, in the normalization α = 1.
 (5a) holds under the hypotheses of 5.2.8. No pinch at a regular time [PUB 0811.4721].
- **(5a) is not all of M5.** Also open: parts whose area tends to 0, horizon jumps that accumulate at the singular time, a slicing that reaches it, necks of the event horizon without a tube.
- **Refuted.** Every inequality on initial data by mass, area, or Hawking mass ("diameter ≤ C·mass" is false in vacuum: Miao–Xie, NECK Theorem 1). Area law, flux law, and the flat-cylinder limit as sufficient inputs (NECK2 Section 5: null data proved, tube in outline).
- **Controls.** Mergers in 3+1: stable horizons annihilate and do not pinch [NUM]; an unstable tube pinches, so stability is necessary. D ≥ 5 pinches [NUM]: the argument must use two-dimensional sections.
- **Weaker?** Yes.

### M6. Settling

**(Set)** at d: the maximal development has an end whose exterior satisfies the decay condition (S′) of SLAB_CAUCHY 2.1, including its bound on ∂_t g, with J_♯(a,M) derivatives and convergence to Kerr(M,a) at a rate v^{−1−δ} for r₁ ≤ r ≤ R, and the hypothesis of SLAB_FULL Theorem 1 inside the hole.

> *Let (U,O,K) be a bad triple of type 3. Suppose that for nonmeagre many d ∈ U more than 1% of O enters the black hole region of an end and ends on a null boundary piece whose past contains the late part of an event horizon. Then nonmeagre many d ∈ U satisfy (Set) with 0 < |a| ≤ M (rate and derivatives required only if |a| < M), with more than 1% of O entering that hole.*

- **Serves:** T-S step 10.
- **Known.** Near Kerr: 2104.11857 for small |a| [PUB]; 2606.28253 for |a| < M in 𝒟_w and 2609.40068 for tails r^{−3/2−δ} [PRE]. (S′) follows from 2606.28253 [PROJ SLAB_CAUCHY 2.1].
- **What is no longer needed.** A tail or Price law, a lower bound on the horizon, closeness to Kerr on Σ, openness of settling, uniform constants near d, density of data with Kerr ends.
- **First failing line in 𝒟.** Settling for a dense set of data with r^{−1} tails, also near Kerr (SLAB_CAUCHY 3.3).
- **Refuted.** Transfer from 𝒟_w to 𝒟 (Section 1.3). "Linear theory gives a nonzero nonlinear tail coefficient" (KERR_INTERIOR 5.2).
- **Controls.** Exact Kerr is a bad datum with (Set). a = 0: no Cauchy horizon.
- **Weaker?** Yes: in the charged spherical model settling holds, and it says nothing on local singularities.

### M7. Extremal holes are thin

> *The set ℰ ⊂ 𝒟 of data with a final black hole that settles to extremal Kerr is meagre.*

- *Sufficient for one final hole:* ℰ ⊂ closure(𝒪_B), 𝒪_B = data with a trapped surface S as in 5.1.9 and Area(S) > 8π m_B(u)² at one retarded time u, **and** (W): null infinity exists up to u for nearby data and the news depends weakly continuously on the data. Several final holes need an additional argument.
- **Serves:** T-S step 11.
- **Known.** 5.1.9, 5.1.10, 5.1.11, 5.1.12. Openness of the subextremal set is not needed for one hole. The extension to data that are exactly extremal after a finite retarded and advanced time, with earlier radiation, is an outline conditional on (W) (REVIEW_EXTREMAL 2.4).
- **First failing line.** Compare a pulse of size ε (area gain ~ε, mass cost ~ε²) with the remaining radiation of the hole.
- **Refuted or withdrawn.** "Every extremal datum is a limit of data exactly extremal Kerr after finite time" (its scalar analog is false, ledger 6.5). "κ continuous and open implies a null zero set" (DEGENERATE Lemma 2).
- **Controls.** Neutral scalar model: M7 is a theorem there [PRE 2603.10378]. A small extremal hole next to a large one is not seen by the area criterion. Extremal data exist in vacuum [PRE 2610.35836].
- **Weaker?** Yes.

### M8. Other null boundary pieces

> *(i) Let (U,O,K) be a bad triple of type 3 with case (3b), and suppose that M6 and M7 do not lead to (3a): its hypothesis fails, or it leads to subextremal holes and at most 1% of O ends on the parts u < u_f. Then some d ∈ U has J_d > K on more than 1% of O.*
> *(ii) The same for a bad triple of type 2 in case (2b): generators imprisoned in a compact set toward the past; ends enclosed by trapped spheres at arbitrarily small scales; pieces that do not issue from one end point.*

(By step 4 the conclusion is a contradiction. So M8 is a density statement.)
- **Serves:** T-S steps 8, 14.
- **Known.** Compact horizons of smooth Ricci-flat extensions (5.1.6, 5.1.7). Near two-ended Kerr, u_f can be made arbitrarily large by closeness; a neighborhood of the bifurcation sphere remains [PROJ SLAB_CAUCHY Proposition 11]. Near flat closed quotients the seed test J ≤ K is unstable [PROJ SCC_WEAKFORM Theorem 4, given its cited input].
- **Open cases, by name.** The part u ≥ u_f of the Cauchy horizon; one-ended holes away from timelike infinity; noncompact pieces with an imprisoned complete generator; compact horizons of extensions that are not smooth or not Ricci-flat.
- **Refuted.** "Every nearby datum is inextendible" (astra/ROUND6_VACUUM 60). Completeness of any list of boundary types (ledger 1.3): this is why M8 is written as a remainder.
- **Weaker?** Yes, as M6. It is the least precise lemma.

### M9. Spacelike contact in class X

> *No bad triple of type 1 exists. (Sufficient: E₁ is meagre.)*

- **Serves:** T-S step 5. Not needed in class C² or C⁰∩W^{3,2}_loc.
- **Known.** At almost every spacelike contact point the curvature on boxes of size h satisfies liminf h^{2−4/p}‖Rm‖_{L^p} > 0 for each p > 2 [public repository; read and accepted in SCC_DENSITY Section 3, partly line by line]. So such a contact needs unbounded transfer to high frequency almost everywhere.
- **First failing line.** Small-data regularity for metrics in H¹, below the critical level H^{3/2}.
- **Controls.** High-frequency weak limits of vacuum metrics need not be vacuum.
- **Weaker?** Yes: it says nothing on null contact.

### M10. Null infinity, one direction (Definition W')

> *Let 𝒪 ⊂ X_R be nonempty and open such that each x ∈ 𝒪 has a direction ω with limsup_{s→∞}A(s,ω) < ∞. Then nonmeagre many x ∈ 𝒪 have a TIP with relatively compact trace, contained in the past of a regular segment over some open set of directions.*

- **Serves:** T-W' step 3'. M1 and M10 are not comparable: no implication is proved.
- **Known.** The energy bound and the exclusion of self-similar loss of M1. If one ray system fails at ω, regular segments over a neighborhood of ω end at finite retarded time [HERE, from the definition].
- **Controls.** The photon rocket loses regular null infinity in one direction, but its rays are complete [OUT S1_VACUUM 7.4 and NUM]. A rocket that drops infinitely many collapsing clumps is a possible matter counterexample [HEUR]. So vacuum must be used.
- **Refuted.** As for M1. The gain of S1_WEAK Section 3 is not available.
- **Weaker?** Yes, as M1.

### M11. Persistence of short lifetimes

> *For a residual set of x ∈ X_R: for each ω, limsup_{s→∞}A(s,ω) = ∞ implies lim_{s→∞}A(s,ω) = ∞.*

- **Serves:** T-W' step 5'.
- **Known.** It is necessary for T-W'. A comparison of this type holds under a logarithmic moment hypothesis (astra/ROUND8_ACTION, as read in REVIEW_WCC_REDUCTIONS 1.5). Reason to expect it [HEUR]: a visible loss at one sphere lies in the past of all later incoming cones.
- **Refuted.** The implication from lower semicontinuity alone (Section 1.1).
- **Weaker?** Yes: a property of single solutions; it does not exclude loss of null infinity.

---

## 4. Dependence

### 4.1 Lemma × item

"×" = the lemma is used for this item. "(×)" = only through a part or only for one definition.

| | null infinity | vertex | non-vertex, neck | black-hole interiors | extremal | compact horizons |
|---|---|---|---|---|---|---|
| M1 | × (W) | (×) entry, weak | (×) entry, weak | | | |
| M2 | | × | × | | | |
| M3 | | × | × | | | |
| M4 | | × | × | | | |
| M5 | | | × (part of M2, M4) | | | |
| M6 | | | | × | (×) | |
| M7 | | | | (×) | × | |
| M8 | | (×) trapped limits, strong | (×) remainder, strong | × (u ≥ u_f, one-ended) | | × (class X and C²; smooth Ricci-flat case closed) |
| M9 | | | (×) spacelike contact, class X | | | |
| M10 | × (W') | (×) entry | (×) entry | | | |
| M11 | × (W') | | | | | |
| closed without assumption | | 5.2.4 to 5.2.6 | 5.2.8 | (P) at settled data | 5.1.9 to 5.1.12 | 5.1.6, 5.1.7 |

### 4.2 Smallest sets

| conjecture | set | number |
|---|---|---|
| weak, Definition W | **M1, M2, M3, M4** | 4 |
| weak, version W'' | M10, M2, M3, M4 | 4 |
| weak, Definition W' | M10, M11, M2, M3, M4 | 5 |
| strong, class X | **M2, M3, M4, M6, M7, M8, M9** | 7 |
| strong, class C² | M2, M3, M4, M6, M7, M8 | 6 |
| both, W and class X | **M1, M2, M3, M4, M6, M7, M8, M9** | 8 |
| both, W and class C² | M1, M2, M3, M4, M6, M7, M8 | 7 |

- TOP_DOWN needed eight for W and class C². The window lemma L8 left the list: it is now a proof, with one part not reviewed (T-S step 12). If that part fails, L8 returns as an assumption.
- "Smallest" means: within these architectures I found no redundant lemma. Joining lemmas gives a smaller number and no gain, for example (C) for {M2, M3}, or C-A3 alone for strong censorship.

### 4.3 The common dependence (ledger 6.7)

The vertex case (M4), the neck case (M5), and the extremal case (M7) each need control of the exterior region up to null infinity. Arguments confined to the interior, the past cone, the horizon, or non-radiating data do not close them. Precisely:

| item | what is needed in the exterior |
|---|---|
| vertex | a trapped sphere between the past cone and the future cone, or instability that uses vacuum and the regular center |
| neck | shear of the horizon integrable in normalized time: a decay estimate outside |
| extremal | the remaining radiation of the hole compared with a pulse, and continuity of the news |

**These are three different estimates.** No single lemma in the list supplies them together, and none is implied by M1: M1 concerns finite retarded time and v → ∞, and gives neither decay at a horizon nor continuity of the news (S1_VACUUM Section 8).

### 4.4 Which single lemma closes the most

- **No single assumed lemma closes either conjecture**, except by renaming it (C-A3).
- **M4 closes the most by itself.** It is used in all three theorems, as are M2 and M3. In contrast to M2 and M3 it gives a theorem alone: ends with bounded rescaled geometry, which include all self-similar and echoing vertices, become non-generic for both conjectures (outline in Section 3, M4). M2 or M3 alone closes no item.
- **M6 closes the most outside the local problem.** The bad data among those with (Set) are already meagre near timelike infinity (5.1.5a). M6 would extend this from settled holes to all non-extremal holes of generic data.
- *M2 is first in logical order* inside the local problem. Without it M4 covers only bounded ends.

---

## 5. What is actually closed

"Closed" means: the project can state a theorem today, with the scope and support given. No line is a case of a full conjecture for generic asymptotically flat vacuum data without symmetry.

### 5.1 Strong censorship

| no. | statement and scope | support |
|---|---|---|
| 5.1.1 | **Vacuum T³ Gowdy.** For an open dense set of smooth data (Ringström's set G_c), the maximal development has no continuous extension in either time direction. Symmetry class only | independent group, astra/ROUND5_GOWDY; [REV; REVIEW_ASTRA_GOWDY], no failing line. Inputs: Ringström 2009 and Galloway–Ling–Sbierski 1704.00353 [PUB]. Algebraic core in Lean (5.4) |
| 5.1.2 | **Einstein–scalar field on S³, not vacuum.** Every smooth datum without symmetry in one open set, near the recollapsing homogeneous solution, has no continuous extension at either end | astra/ROUND4_DIAMOND, ROUND4_SCALE; [REV; REVIEW_ASTRA_S3]. Inputs: 2309.11370 and Cauchy stability. In vacuum this argument gives nothing |
| 5.1.3 | One fixed scalar potential, every closed 3-manifold: an open set of data without symmetry, no continuous extension. Not vacuum | astra/ROUND5_THIRD, internal checks only; not reviewed by the project |
| 5.1.4 | **Black-hole interior, data given inside the hole.** In 𝒟_int, 0 < \|a\| < M, p > 1: the data with a class-X extension that a positive-measure set of timelike geodesics ending on {v = ∞, u < u_f} reaches are meagre. No smallness on a Cauchy surface, no tail, no 2026 preprint | [REV SLAB_FULL, SLAB_INPUTS Theorem 1, KERR_INTERIOR, SCC_DENSITY; REVIEW_SLAB 6.1], with three small repairs stated there |
| 5.1.5 | **The same for Cauchy data near Kerr.** 0 < \|a₀\| < m₀, data close to Kerr on r ≥ m₀ at one end, arbitrary elsewhere, space 𝒟_w | [PROJ SLAB_CAUCHY Theorem 4], conditional on [PRE 2606.28253]. Not reviewed. Part u ≥ u_f open. Unrefereed manuscripts (family 264) claim a larger statement for two-ended data |
| 5.1.5a | **The same in the large space 𝒟, for settled data.** Among the data that satisfy (Set) of Section 3, M6, with 0 < \|a\| < M, those with an extension as in 5.1.4 are meagre in 𝒟. No smallness, no preprint. The statement has content only if the settled data are not meagre, which is open | [PROJ SLAB_CAUCHY Theorem 3]. Not reviewed |
| 5.1.6 | **Compact Cauchy horizons.** On closed Σ, the data with a smooth Ricci-flat extension and nonempty compact Cauchy horizon are nowhere dense; the horizon always has nonzero surface gravity | [PROJ DEGENERATE Theorem B, Corollary 6] with 1809.02580, 2108.04056 [PUB] and astra/ROUND9_COMPACT. The exclusion κ = 0 is also in two preprints |
| 5.1.7 | For asymptotically flat data a compact component of the Cauchy horizon does not exist (same regularity of the extension) | [PROJ DEGENERATE 4.3] |
| 5.1.8 | No spacelike contact of positive measure, for **every** datum, in class C² and in C⁰∩W^{3,2}_loc | [PROJ HORIZON_LOSS, FULL_SCC_REDUCTION Corollary 5] from [PUB 1204.1767, 1807.08306] |
| 5.1.9 | **Extremal holes, area criterion.** One final hole, complete null infinity, complete horizon generators, M_f ≤ m_ADM (invariant mass). If an outer trapped S bounds a mean-convex foliation of the exterior in a slice and Area(S) > 8πm_ADM², the final Kerr state is not extremal. This condition is open in the data | [REV EXTREMAL; REVIEW_EXTREMAL S1]. Same mechanism earlier in 1311.3156 |
| 5.1.10 | Data whose exterior is exactly extremal Kerr after finite advanced time are nowhere dense. These data send **no** radiation to infinity | [OUT EXTREMAL Theorem A; REVIEW_EXTREMAL S2 accepts the outline] |
| 5.1.11 | Horizon data with prescribed limit: {\|a\| = M} is closed and nowhere dense | [REV EXTREMAL Theorem B; REVIEW_EXTREMAL S4]. It does not concern Cauchy data |
| 5.1.12 | One-ended axisymmetric vacuum data that converge to Kerr have a_f = 0 | [PROJ DEGENERATE Proposition 3] |

### 5.2 Weak censorship, vacuum

| no. | statement and scope | support |
|---|---|---|
| 5.2.1 | Definition W: generic completeness ⇔ density of complete data ⇔ no open set with Λ_R bounded | [REV FULL_WCC_REDUCTION Theorem A; REVIEW_WCC_REDUCTIONS]; abstract step [LEAN Reduction.reduction] |
| 5.2.2 | An outer trapped surface that bounds a compact region of a Cauchy hypersurface hides that region from every regular segment of null infinity. No predictability is assumed | [REV FULL_WCC_REDUCTION Proposition 3.2; same review]. Directional form [PROJ S1_WEAK Proposition 4] |
| 5.2.3 | Λ(x) < ∞ requires loss of null infinity in at least four directions that do not lie in one closed hemisphere | [PROJ S1_WEAK Theorem 1] |
| 5.2.4 | A smooth homothetic vertex with an axis, a regular center, generators of finite affine length, **and a second Killing field** is flat, g_ε, or g_j. Each nonflat one has an explicit closed trapped sphere around the vertex: hidden | [PROJ HIDDEN Theorems 1, 2]; interval check. Hiding needs agreement with the exact solution out to the sphere |
| 5.2.5 | Every vertex of the exact family F(ε,c), one Killing field, 0 ≤ c < c\*(ε), is hidden. For c > c\* there is no regular past cone. c = c\* not examined | [PROJ FAMILY_SPHERES], analytic reduction plus one interval-type program; [PROJ FAMILY] |
| 5.2.6 | No smooth or echoing vertex near flat space; a vertex with shear-free regular past cone is a regular point | [PROJ CENTER, VACUUM_VERTEX, INTERFERENCE], ledger 3.3 |
| 5.2.7 | No solution self-similar about a point of null infinity has finite Bondi momentum, unless flat (class of S1_VACUUM Section 5) | [PROJ S1_VACUUM Theorem 4] |
| 5.2.8 | Neck of a stable marginally outer trapped tube between parts of fixed area: excluded if the normalized time is finite and the bounds (b) to (e) of NECK2 Theorem 2 hold; excluded in axisymmetry with J ≠ 0 and bounded area | [PROJ NECK2]; second part from [PUB 1306.1019] |
| 5.2.9 | Open sets of vacuum data with complete null infinity: known stability theorems (small data; near Kerr, 2104.11857 for small \|a\| [PUB], 2606.28253 for all \|a\| < M [PRE]). The independent group's version with uncontrolled core is a corollary of 2104.11857 and gives no information on the core | [REV astra/ROUND6_EXTERIOR; REVIEW_ASTRA_EXTERIOR] |

**No new generic case of weak censorship in vacuum without symmetry is closed.** Lines 5.2.4 and 5.2.5 concern exact solutions, not generic data.

### 5.3 Matter models (controls, not cases of the vacuum conjectures)

| statement | support |
|---|---|
| Round massless scalar field: linear growth of the blueshift at every first singular point of smooth data, with a universal rate; naked data are meagre in the closure of smooth functions in a Hölder class of small order | [REV GROWTH_A Theorems 2, 3; REVIEW_GROWTH_A]. The smooth class is open |
| Round model: the mean blueshift rate has lower limit ≤ 1 at every first singular point; an open set of bad smooth data contains only the type with linear gap | [PROJ RATE_ONE Theorems 1 to 3] |
| Near the first echoing solution, without symmetry: data that keep this singularity form a closed, nowhere dense, shy set | [PROJ WCC_NEAR Theorem 1; REVIEW_WCC_NEAR: correct with repair], given the interior theorem; the repair is not re-reviewed |
| Einstein–Maxwell–neutral scalar field, spherical, near Reissner–Nordström: the extremal set is a C¹ hypersurface | [PRE 2603.10378] |

### 5.4 What is machine-checked

Build: `lake build Censorship`, 5,852 declarations, 150 headline theorems, axioms `propext`, `Classical.choice`, `Quot.sound` only.

| part | Lean names | what is not in Lean |
|---|---|---|
| density ⇔ residual for a lower semicontinuous lifetime on a Baire space | `Reduction.reduction`, `Reduction.residual_iff_dense`, `Reduction.residual_of_jump` | that Λ_R is lower semicontinuous; every fact about spacetimes |
| rigidity of the limiting diamond (Gowdy theorem, Section 48) | `Rigidity.lorentz_of_dense`, `Rigidity.LimitData.flat`, `Rigidity.LimitData.derivatives_vanish` | existence of the limit and its listed properties |
| Kasner step (Gowdy theorem, Section 49), complete | `Rigidity.kasner_no_tidal_free_null_segment`, `Rigidity.riemann_kasner`, `Rigidity.kasner_ricci` | convergence to Kasner |
| boost and volume steps (S³ theorem, Section 46), algebra | `Rigidity.IsBoost.bivSq_le`, `Rigidity.boosted_error`, `Rigidity.volume_contradiction` | volume bounds, charts |
| averaged holonomy bound of an external near-Kerr manuscript | `KerrW1s.lemma_3_2`, `KerrW1s.corollary_3_3_combined_geom` | its geometric and evolution inputs; not used in Section 2 |
| round-model and measure results | `Certificates.*`, `Countable1.*`, `Prevalence`, `Interior.*`, `Spectral`, `Assemble.main` | all statements on the field equations that enter as hypotheses |

**No theorem of Sections 5.1 or 5.2 is completely machine-checked. No step of Section 2 other than the abstract category step has a Lean proof.**

---

## 6. Corrections to earlier files

The earlier files were not edited. Where two files disagree, this list follows the later reviewed one; if neither is reviewed, the later one, and the line says "not reviewed".

### 6.1 TOP_DOWN.md

| statement there | replaced by |
|---|---|
| L1: null infinity is lost through a visible TIP | M1: visible in some direction is enough; loss in one hemisphere is harmless for W (S1_WEAK, not reviewed) |
| 8.1: "photon rocket: L1 false" | the rocket is complete for Λ and Λ° (S1_WEAK 3.6, not reviewed). It refutes regular null infinity only |
| L2 with bounded strain as a separate hypothesis | M2; the high-frequency magnetic part alone (L2_L3, RATE_ONE, not reviewed) |
| 7.3, outline with Coulomb gauge | proved without a gauge (L2_L3 Theorem 2.2, not reviewed) |
| 7.5: "no small factor" | a normal form gives a small factor; a logarithm remains (L2_L3 4.2, outline) |
| L4: "no **visible** end point y_k in B has its limit set in V", V a neighborhood of the limit set | all singular end points, and V a neighborhood of the chain component. COMBINE Theorem 2 gives no visibility [HERE] |
| L8 assumed | proved for data with (S′): interior reviewed, arrival not reviewed (SLAB_FULL, REVIEW_SLAB, SLAB_CAUCHY) |
| L9 as (A1), (A2) | M7; openness of the subextremal set is not needed for one hole (REVIEW_EXTREMAL) |
| T-S1 step 3.2: compact horizons are non-generic in class C² | proved only for smooth Ricci-flat extensions (DEGENERATE 4.5, item 2). The rest is in M8 [HERE] |
| T-S1 step 3.3: L7 gives "one bad datum" | one datum with (Set) in U is enough; it need not be bad (Lemma 2.1; SLAB_CAUCHY Proposition 9) |

### 6.2 Weak censorship: reduction and null infinity

| file | statement | replaced by |
|---|---|---|
| FULL_WCC_REDUCTION 0.1, Theorems A, B | "complete null infinity" without a definition | Definition W only (REVIEW_WCC_REDUCTIONS, item 0.3) |
| same, Lemma 2.1; 2.4; (iv) ⇒ (iii) | proofs incomplete | repaired in the review 2.2 to 2.4 |
| same, Lemma 4.2 (iii) | false without a causality condition on the extension | add strong causality near the point (review 4.2) |
| same, 3.4 | dust example for all past sets; numbers 5039, 987 | only spherically symmetric past sets; new numbers in the review 3.3 |
| LOCAL_DENSITY Theorem 1 (ii), Corollary 1.1 | proof fails at step 1 | add that the enclosure does not meet the cone T_c (review 6.1) |
| LOCAL_DENSITY Proposition 2.1 | C³×C² | C⁴×C³, j ≥ 4 |
| LOCAL_DENSITY 0.5 | "proved" for vacuum | conditional on a Hilbert manifold of higher order |
| S1_VACUUM 7.1 | Λ° is version 1.2.2 of the review | it is not, since B is free (S1_WEAK 2.3) |
| S1_VACUUM 7.3, 7.5 | infinitely many TIPs = infinitely many black holes; one rocket with clumps is a counterexample to S1° | neither is correct (S1_WEAK 2.3, 3.6) |
| S1_VACUUM, Lemma E | assumed | removed outside a small set of directions (S1_WEAK Theorem 2, Corollary 4.2) |
| COMBINE 1.2, row W6, model (b) | the accelerating body separates (S) from the conjecture | not for Definition W, since it is complete there [HERE] |
| COMBINE 6.2; SCC_BACKWARD 3.3 | degenerate compact horizons are open | closed for smooth Ricci-flat extensions (DEGENERATE) |
| COMBINE 6.3 | Theorem 1 there applies to the tail response | not to a quadratic response (KERR_INTERIOR 5.2) |
| COMBINE Proposition 8 | square-root law of the surface gravity needed | not needed (DEGENERATE 3.4) |
| README 2.4 | both reductions end at one open case, a smooth vertex | the assumed set is 4.2 here; M1, M6, M7, M8, and M9 are not vertex statements |

### 6.3 Vertices

| file | statement | replaced by |
|---|---|---|
| CENTER 4.3, STRAIN_TRAP 4.3 | the past cone of Kasner has negative expansion at the poles | true for the cut t = const only; other cuts are untrapped (VERTEX_SEARCH, EXACT_CATALOGUE) |
| STRAIN_TRAP 5.3, 5.4 | twist window; "the window is empty for smooth N and regular center" | the twist window for pure rotation is empty (VERTEX_SEARCH Proposition 1); the second statement is refuted by Kasner |
| EXACT_CATALOGUE Section 1 | all points of the singular line have the same past cone | the cones are isometric, not equal (HIDDEN 1.2, FAMILY 1) |
| EXACT_CATALOGUE 0.9, 2.3, table | F(ε,c) for larger c open; center curve; N possibly smooth | no past cone for c > c\*; all vertices for c < c\* hidden; the named center curve is null; N has finite regularity for c ≠ 0 (FAMILY, FAMILY_SPHERES) |
| VACUUM_VERTEX 3.2 | regularity exponent (1+u)²/u² | EXACT_CATALOGUE Section 5 |
| FAMILY Proposition 4 | every tube on 𝓗 is outer trapped | false; true for the elliptic tubes (FAMILY_SPHERES Section 5) |
| FAMILY 3.3 | no trapped sphere found at (2, 0.97c\*) | failure of the search; spheres exist (FAMILY_SPHERES) |
| VERTEX_SEARCH 7.6 | run KN/137 unresolved | singular on a ring; not a vertex (AXIS_SEARCH) |
| HIDDEN 2.4 | pole rates 4/5, 6/7 as preferred targets | they concern smoothness of N as a surface only (AXIS_SEARCH 2.2) |
| L2_L3 3.6 | failure needs blueshift rate β ≥ 1 | on the past cone the border number is κ\* = κ_N − contraction rate (RATE_ONE) |
| DIRECTION 1.3 | y_j = p_j − p_k on the axis of p_k | only if 2p_j ≤ 1+p_k (RATE_ONE Section 7) |
| INTERFERENCE 2.1, reading as scattering | "small data scatter" | smoothness of null infinity is what excludes the inverted echo (INVERSION 1.5) |

### 6.4 Necks and dimension

| file | statement | replaced by |
|---|---|---|
| WHY_FOUR 6.2 | Conjecture N, "diameter ≤ C·mass" | false in vacuum (NECK Theorem 1, from Miao–Xie). Proposition 1 there has a false hypothesis. Theorems A, B are not affected |
| WHY_FOUR 4.4, 5.3 | a long neck needs mass proportional to its length | true for the Liu–Yau mass, false for the ADM mass (NECK 3.3) |
| NECK 5.3 | a slicing with k_Σ = 0 on the horizon removes q | impossible where the ingoing expansion is not zero (NECK2 3.1) |
| NECK (5.1) | remaining statement, depends on the slice | (8.1) of NECK2 = (5a) here, written on the tube |
| COMBINE 7.5 | the upper bound (C) must use dimension 3+1 | not shown by the pinch; the statement (S) for limit sets with a horizon must use it (WHY_FOUR 6.1) |

### 6.5 Black-hole interiors and extremal holes

| file | statement | replaced by |
|---|---|---|
| SLAB, Lemmas 1 to 4, (C), (S_ext) | outlines, conditional inputs | SLAB_FULL; REVIEW_SLAB 3.2 (construction of the pulse) |
| SLAB_FULL Theorem A | only ε ≤ ε₀ | add n ≥ n₀ (REVIEW_SLAB, link 7) |
| SLAB_INPUTS Lemma 4; Theorem 2, step 3 | error C/λ; one-sentence change of gauge | fails as written (REVIEW_SLAB 3.8). New proof in SLAB_CAUCHY Section 2 (not reviewed) |
| SLAB_INPUTS (S′) | no condition on ∂_t g | the condition is necessary for the proof (SLAB_CAUCHY 2.1) |
| SLAB_INPUTS Theorem 3 | meagre near Kerr, conditional on 2604.04877 Prop. 6.56 and uniform constants | neither is needed for the meagreness statement; both the space 𝒟_w and the words "reached by a positive-measure set of geodesics ending on u < u_f" are part of it (REVIEW_SLAB, SLAB_CAUCHY). The "almost every pulse" form still needs uniform constants |
| KERR_INTERIOR 6.1, (F); row K1′ | first failing line: comparison in one late slab | proved inside the hole (SLAB_FULL) |
| IDEA_PROBABILITY 6.2 | a continuous tail functional is needed | not needed (KERR_INTERIOR 3) |
| DEGENERATE 0.3, 0.7 | A1 needed; first failing line is decay on extremal Kerr | A1 not needed for one hole; the first failing line is ℰ ⊂ closure(𝒪_B) (REVIEW_EXTREMAL). Linear decay on extremal Kerr is claimed in an unrefereed record (Zenodo 25398891) |
| EXTREMAL 0.4, 0.7, Section 4: (R), (R′), Corollary 5 | the remaining statement | **withdrawn**: false in the neutral scalar model (REVIEW_EXTREMAL 3) |
| EXTREMAL Proposition 2, variant with Bondi mass | Bondi energy tends to M_f | use the invariant mass; fails for a hole with recoil otherwise |
| EXTREMAL 0.3 | "this part of ℰ" | only data that send no radiation to infinity; one final hole |

### 6.6 Orders and round model

| file | statement | replaced by |
|---|---|---|
| GLOBAL_MONOTONE 6.3 | adding twist to polarized data lowers the expansion on one cone; read as a rule for vacuum | true on one cone only; false in the interior (INDEPENDENT 4, ledger 4.3). The ordering for independent fields survives only for a flat target |
| SHARP2 Lemma 1 | right continuity of the first singular ray | does not follow; Lean counterexample `Countable1.not_right_continuous`. The main theorem does not use it |
| WCC_NEAR Lemma 1.3 step 4; Theorem 4 (b) | proof; junction of two hypotheses | repair in REVIEW_WCC_NEAR 1.3; Theorem 4 (b) has a gap |

---

## 7. The plan

### 7.0 First: second readings
No new estimate is useful if these fail. In this order:
1. SLAB_CAUCHY Sections 2.3 to 2.7 (T-S step 12). If it holds, the interior item rests on M6 to M8 only.
2. COMBINE Theorem 2, with the gauge and closed-graph conditions (T-W step 10). All local arguments depend on it.
3. TOP_DOWN Theorem 7.4 for one past set P (T-W step 8), and the compactness 7.2 (ii).
4. S1_WEAK Theorems 1 and 2, Proposition 4 (weakest form of M1).
5. HIDDEN Theorem 1 and FAMILY_SPHERES (second implementation of the interval program).

### 7.1 Order and parallel work

- **Group 1, local problem:** M4 and M3 (a) in parallel. M2 after M3 (a), since both need transport of high-frequency curvature. M3 (b) after M2.
- **Group 2, interior:** M7 and the horizon part of M8 in parallel. M6 is independent of all others.
- **Group 3, infinity:** M1. M10 uses the same estimate. M11 is separate and small enough for one worker.
- **Last:** M9, M8 (ii).
- *Decision to make before Group 3:* which definition is the target. W has the weaker assumed lemma, W'' keeps density and counts each direction, W' needs M11 in addition. I recommend to state results for W and W''.

### 7.2 First theorem for each lemma (statements only)

| lemma | first theorem to aim at | method at present? |
|---|---|---|
| M4 | *On each exact twisted vertex g_ε (as a germ on P∪N) there is a linearized vacuum solution, supported in the closed past cone and not pure gauge, that grows slower than e^{2t}; and the same follows from "nonzero shear on N, regular center, vacuum" for every smooth homothetic vertex.* The first half is a test: a growing mode of rate 2/3 is known there | **none** for the second half. Energy, inversion, interior, and past-cone arguments are excluded |
| M4, route (T) | *A nonflat homothetic vacuum vertex, smooth on P∪N with regular center, has in its smooth exterior a sphere with θ ≤ 0 and ∮\|ζ\|²+½∮a\|χ̂\|² ≥ 4π* | exact identity only; no lower bound |
| M3 (a) | *Vacuum slabs with energy ≤ K and ∫‖∂g‖²_{L^∞}dt ≤ ℓ²: \|∫∫k·Q\| ≤ C K ℓ^N(‖∂g‖^c_{L^∞L²}+‖g−η‖^c_{C⁰})*, written completely | yes, outline exists |
| M2 | *On a fixed homothetic vacuum background with smooth P∪N, linearized curvature with smooth data satisfies liminf_{σ→0}∫∫\|P_{>M}B\|² < ∞ for one M.* Then: *for a vacuum foliation with strain ≤ A/s near P, liminf_{σ→0}∫∫_{[σ/2,σ]×B_{Rσ}}\|curl k\|² < ∞* | first part yes; second part **none** |
| M5 | *Near a slowly changing distorted static horizon of length L, solutions with finite energy have horizon shear in L¹ of normalized time, with a constant that does not grow with L* (first for perturbations of Schwarzschild) | linear redshift theory; uniformity in L **no method** |
| M7 | *Data that are exactly extremal Kerr in {v ≥ v₁, u ≥ u₁}, with arbitrary earlier radiation, lie in closure(𝒪_B)*, with a proof of (W) for one finite u. Then: *decay of linearized gravity on extremal Kerr, all azimuthal modes, sufficient to compare with a pulse of size ε over a time that is a power of 1/ε* | first yes; second only claimed linear results |
| M8 | *For data near two-ended Kerr, bounds of the type of SLAB_FULL Theorem 1 hold up to the bifurcation sphere.* Next: *a noncompact null boundary piece of a smooth vacuum extension of asymptotically flat data has no imprisoned future-complete generator* | first yes; second and one-ended interiors **none** |
| M6 | *Near Kerr, for a dense set of data in an open set of 𝒟 (r^{−1} tails), condition (Set) holds.* For large data: *a vacuum exterior that stays bounded and noncollapsed for infinite time converges locally to a stationary solution along a sequence of late times* | first: extension of 2609.40068; second **none** (final state problem) |
| M1 | *For x ∈ X_R with Λ(x) < ∞ and no TIP visible in some direction, some lost direction ω and all late cones satisfy a lower bound of the shear at angular scale ≲ v^{−1/2}; and in vacuum this is impossible for concentrations with mass/size → 0.* | first half is near (outline in S1_WEAK 7.3); second half is dispersion of weak concentrations; strong objects **none** |
| M10 | the same for one lost direction, with W'' | as M1 |
| M11 | *For x ∈ X_R: if a TIP with compact trace lies in the past of a regular segment over a neighborhood of ω, then A(s,ω) is bounded for all late s* | comparison of affine lengths on finite cones; partial result under a moment condition |
| M9 | *If in addition Rm ∈ L²_loc up to the boundary in exit charts, no spacelike contact of positive measure exists* | near the bounded L² curvature theorem; class X itself **none** |

### 7.3 Frank assessment
- **No method at present:** M4 (general vertex and chaotic limit sets), M2 for the full equations, M6 for large data, M8 for one-ended interiors, M9 in class X.
- **A method exists and work is missing:** M3 (a), the near-Kerr part of M8, the first step of M7, M11, second readings of 7.0.
- Progress on M5, M7, and M8 does not reduce the main difficulty. That difficulty is M4 together with M2.
- Every assumed lemma can be false. A stable smooth naked vacuum end with bounded rescaled geometry refutes M4 and weak censorship, and also strong censorship if its future cone has a class-X extension. No result here excludes it.

---

## 8. Limits of this file
1. No external source was opened. All statements on published papers are quoted from the project files.
2. New here, and not reviewed: the statements M4, M6, M8, M10 in this form; Lemma 2.1 and steps 3, 6, 9 of T-S; steps 2' and 3' of T-W'; the consequence of M4 alone; two entries of 6.1 and one of 6.2 marked [HERE].
3. Files that I read only in part (results tables, corrections, and open lines; not every proof): SLAB, SLAB_FULL, SLAB_INPUTS, S1_CONFORMAL, EXTREMAL, EXTERIOR, VERTEX_SEARCH, EXACT_CATALOGUE, FAMILY, AXIS_SEARCH, INVERSION, HIGHER_DIM, MONOTONE_VACUUM, GLOBAL_MONOTONE, INDEPENDENT. The other files of the reading list were read in full. For SLAB_FULL, SLAB_INPUTS, and EXTREMAL I rely on the reviews, which I read in full. Files outside the reading list (for example HORIZON_LOSS, S1_SCRI, SCC_DENSITY, the reviews of the independent group) were read only where they are cited.
4. The internal checks of the independent group are not project reviews. Only its Gowdy theorem, S³ theorem, and exterior theorem have project reviews.

**Plain meaning.** We now have one list of eight unproved statements that together give both conjectures. One statement from the first version is gone, because the wave experiment at the inner horizon was carried out on paper; a part of that proof still needs a second reader. The central gap is unchanged: nobody can show that a repeating collapse of pure gravity, seen from outside, is always unstable.
**Implication:** the structure is cleaner and several steps are weaker than before. **Verdict: good for the structure, neutral for the conjectures.**
