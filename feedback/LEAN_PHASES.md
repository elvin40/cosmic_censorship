# Lean: the topological and Baire-category parts of the phase diagram and of restricted strong censorship (`lean/Phases`) (2027-01-02)

**Link to WCC/SCC:** these are the abstract parts of two groups of results. The first group concerns the boundaries between dispersal, visible collapse, and hidden collapse (weak censorship, WCC). The second group concerns the reduction of the restricted form (R) of strong censorship (SCC) to a density statement. A Lean build is the campaign's standard for the word "theorem".

**Result:** `lake build Phases` passes, with no `sorry` and no new axiom. All four requested items are proved in abstract form.
- [DT] Theorem 2 (a) and (b), and the last topological step of (c).
- [TS] Theorem 1, with the same restriction for its last statement.
- [TS] Theorem 2, all parts. The separation theorem for the square, which [TS] cites, is now proved too.
- [RS] Theorem 2 (d) as corrected in [RS2] (Corollary 2′ and Theorem 2 (d′)), and [RS2] Theorem C.
- Not formalized: [DT] Theorem 2 (c), steps 1 to 4 (paths that avoid submanifolds), [DT] Theorem 2 (d) (dimension), [TS] Corollary 2.1, [TS] Theorem 5, and [RS2] Theorems A and B.
- One error was found: [TS] Corollary 2.1 is false as stated (Section 4). No listed theorem depends on it.

**Implication:** the topology and the category arguments have no logical gap. What remains outside Lean is the geometry: openness and disjointness of the phases, existence of a connecting path, openness of the sets 𝒪, and the flux criterion. The density statements (D-loc) and (D-Φ) stay open.

**Verdict: good** for the abstract parts. **Neutral** for WCC and for SCC.

One author (AI), no second reader. [DT] = DISPERSAL_THRESHOLD.md, [TS] = THRESHOLD_STRUCTURE.md, [RS] = RESTRICTED_SCC.md, [RS2] = RESTRICTED_SCC_2.md.

**Scope.** These are the abstract parts only. No vacuum data, no Einstein equations, and no spacetime occur in the Lean files. X is an arbitrary topological space, and D, V, H are arbitrary subsets.

---

## 1. Files

| file | content |
|---|---|
| `lean/Phases/Threshold.lean` | the boundary of D and the first exit parameter on a path |
| `lean/Phases/Adjacency.lean` | the alternative for the closures of D and V |
| `lean/Phases/Square.lean` | the two-parameter theorem |
| `lean/Phases/Category.lean` | countable intersections, sections, and the criterion of decrease |
| `lean/Phases/Check.lean` | the `#print axioms` commands; not imported by the library |

`lean/Phases.lean` is the root file. `lean/lakefile.toml` has one new `[[lean_lib]]` entry. `lean/INDEX.md` was not changed.

## 2. Weak censorship: the phases

A path is a continuous map from [0,1] to X. In each table, "needs in addition" lists what the informal result uses and Lean assumes or omits.

### 2.1 The threshold ([DT] Theorem 2)

| Lean theorem | statement in words | informal statement | needs in addition |
|---|---|---|---|
| `threshold_set` | D open: ∂D is closed, has empty interior, and is disjoint from D and from each open set that does not meet D | (a) | openness of 𝓓, which holds by definition (𝓓 = int 𝓕) |
| `frontier_nonempty` | ∂D is not empty if a path joins D to its complement | (a) | the path of [DT] Theorem 1 |
| `frontier_invariant` | ∂D is invariant under each homeomorphism that preserves D | (a), dilations | dilations are homeomorphisms of X_J and preserve 𝓓 |
| `exitTime_spec` | D open, γ(0) ∈ D, γ(1) ∉ D: λ\* > 0 and γ(λ\*) ∈ ∂D | (b) | none |
| `threshold_on_path` | D and V open and disjoint, γ(0) ∈ D, γ(1) ∈ V: 0 < λ\* < 1, γ(λ\*) ∈ ∂D, and γ(λ\*) ∉ D∪V | (b) | 𝓥 is open (external papers, VI, Theorem 10.1); 𝓥∩𝓓 = ∅ (incomplete geodesics) |
| `exitTime_le` | if γ(λ) ∉ D for all λ ≥ λ₁, then λ\* ≤ λ₁ | (b), second sentence | data with λ ≥ λ₁ are incomplete; the norm bound is not in Lean |
| `compl_union_nonempty` | X connected, D and V open, disjoint, and nonempty: X∖(D∪V) is closed and nonempty | variant without a path | connectedness of X_J is not claimed in [DT] |
| `frontier_not_subset` | if a path from D to its complement avoids N, then ∂D ⊄ N | (c), step 5 | steps 1 to 4: such a path exists for a countable union of C¹ submanifolds of codimension ≥ 2 |

- λ\* is defined as in [DT]: the supremum of the λ with γ(μ) ∈ D for all μ ≤ λ.
- If only γ(1) ∉ D is known, Lean gives λ\* ≤ 1. The strict inequality uses that V is open and disjoint from D.
- No regularity of D beyond openness is needed.

### 2.2 The alternative ([TS] Theorem 1)

G denotes X∖(cl D ∪ cl V). In Lean it is `third D V`.

| Lean theorem | statement in words | informal statement | needs in addition |
|---|---|---|---|
| `adjacency` | D and V open and disjoint, some path joins them: exactly one case holds. (A) The closures meet, and the common points are in ∂D∩∂V. (B) The closures do not meet, G is open and nonempty, and each path from D to V has a nonempty open parameter interval in G | main statement | the path of [DT] Theorem 1; openness and disjointness of the phases |
| `interval_in_third` | the interval exists on each path without a common point of the closures | step 2 | none |
| `incomplete_dense` | if D = int F, the points of G outside F are dense in G | "incomplete data are dense in 𝓖" | 𝓕 = complete data, 𝓓 = int 𝓕 |
| `third_of_avoiding` | N contains the common points: each path from D to V that avoids N has an interval in G, so G ≠ ∅ | last statement | existence of such paths, as for `frontier_not_subset` |
| `third_nonempty` | X connected, D and V nonempty, closures disjoint: G ≠ ∅ | variant without a path | connectedness of X_J |

### 2.3 Two parameters ([TS] Theorem 2)

Q = [0,1]², p: Q → X is continuous, and U is the component of p⁻¹(D) that contains the left side.

| Lean theorem | statement in words | informal statement | needs in addition |
|---|---|---|---|
| `no_separation` | U contains the left side and does not meet the right side: ∂U is not covered by two disjoint closed sets, one that misses the top and one that misses the bottom | the cited separation theorem (Newman) | none |
| `exists_crossing_component` | for such a U, one connected component of ∂U meets the bottom side and the top side | step 2 | none |
| `square_continuum` | D open, left side into D, right side outside D: a component K of ∂U meets bottom and top, and p(K) ⊂ ∂D | (a) | a square family of data with these sides |
| `triple_point` | K meets cl p⁻¹(V) and cl p⁻¹(H). Then a point y of K is in both sets, p(y) ∈ cl D∩cl V∩cl H, and cl D∩cl V ≠ ∅. Or a point of K has a neighborhood without points of p⁻¹(V∪H) | (b) and (c) | that K borders both phases |

- **Proof of the separation theorem.** Mathlib was searched for the Jordan curve theorem, Brouwer's theorem, and unicoherence by name. No usable statement was found. Lean uses another proof. Let φ be 0 on one closed set and on the bottom, and 1 on the other closed set and on the top. Put g = e^{iπφ} on U and g = e^{−iπφ} outside U. Then g is continuous and has a continuous logarithm on the square. The logarithm is constant on the bottom and on the top. It increases by iπ along the left side and decreases by iπ along the right side. This is a contradiction.
- `triple_point` does not assume that V and H are open or disjoint.

## 3. Strong censorship: the category arguments

### 3.1 Countable intersections and lapses

L and Λ are natural numbers. P stands for the conclusion "no extension with a chart in which c is bounded".

| Lean theorem | statement in words | informal statement | needs in addition |
|---|---|---|---|
| `residual_of_open_dense` | X a Baire space, each 𝒪_{L,Λ} open and dense, P holds on the intersection: P holds on a residual set, and this set is dense | [RS] Theorem 2, Baire step | openness ([RS] (a), repaired in [RS2] 1.2), P on 𝓡ˡᵒᶜ ([RS] (b)), density (D-loc), which is **open** |
| `dense_iInter_iff` | the intersection is dense if and only if each 𝒪_{L,Λ} is dense | the hypothesis of (d) against (D-loc) | openness |
| `residual_section` | A ⊂ X×Y open and dense, Y second countable: for residual x the section of A is open and dense | Kuratowski–Ulam, as used in (d) | the space of lapses is second countable |
| `residual_lapse` | each 𝒪_{L,Λ} ⊂ X×Y open and dense: for residual data, the lapses for which P fails form a meager set | [RS2] Corollary 2′ | (D-loc) in the product; here P must be a statement on the pair (d,N₀) |
| `isOpen_forall_lapse` | K compact, A open: {x : {x}×K ⊂ A} is open | [RS2] Theorem 2 (d′), first sentence | openness in the product with the H^s topology on lapses |
| `residual_all_lapses` | if these sets are dense for compact sets K_k that cover Y, then for residual data P holds for all lapses | [RS2] Theorem 2 (d′), second sentence | compactness of 𝒩_k in H^s; the density, which is **open** |

- "Dense" in the informal text is relative to an open set 𝒰 of data. The Lean theorems apply with X = 𝒰.
- That the space of smooth vacuum data is a Baire space is assumed. It is not proved in Lean.
- A statement on residual data implies density only if the space of data is a Baire space. `residual_lapse` and `residual_all_lapses` state the residual form only.

### 3.2 Density and decrease ([RS2] Theorem C)

F_n: X → [0,∞] is a sequence of functions. It stands for F_Λ with Λ = n. This loses nothing, because F_Λ is nondecreasing in Λ.

| Lean theorem | statement in words | informal statement | needs in addition |
|---|---|---|---|
| `upperSemicontinuous_iInf` | F = inf_j Φ_j is upper semicontinuous if Φ_j(x) < ε implies that some Φ_{j′} is < ε near x | "𝒪^Φ is open, so F_Λ is upper semicontinuous" | the hypothesis is the content of the proof of Theorem A (a): Cauchy stability, Lemma 1, and Fatou's lemma |
| `dense_iff_drop` | X a first-countable Baire space, U open, each F_n upper semicontinuous. All sets {F_n < ε} are dense in U if and only if for each n and each x ∈ U with F_n(x) ≠ 0 there are x_j → x with lim inf F_n(x_j) < F_n(x) | Theorem C | upper semicontinuity of F_Λ; that the space of pairs (d,N₀) is a Baire space |
| `residual_zero_of_drop` | under the same condition, all F_n vanish on U outside a meager set | the proof of Theorem C | upper semicontinuity |
| `dense_iff_fraction` | 0 < θ < 1 and F finite, U open. All sets {F < ε} are dense in U if and only if each x ∈ U with F(x) ≠ 0 has points y arbitrarily near with F(y) ≤ θF(x) | "lower Φ by a fixed fraction" | finiteness of F_Λ |

- `dense_iff_drop` is the exact form of the report. The decrease can depend on the point, and no fixed fraction is needed.
- `dense_iff_fraction` needs no Baire space and no semicontinuity. Its proof repeats the decrease finitely many times. So with one fixed fraction, this step of the reduction does not depend on Theorem A (a).
- The Lean proof of `dense_iff_drop` uses the boundaries of the sets {F_n < q}, q rational. It does not use the theorem on continuity points.

## 4. Error in [TS] Corollary 2.1

**The corollary is false as stated.** It assumes that the closures of 𝓓, 𝓥, and 𝓗 cover p(Q). A point of K is always in cl 𝓓, so this does not exclude the second case of Theorem 2 (b).

*Counterexample (checked by hand, not in Lean).* Let X = Q and p = id. Put V = (½,¾)×[0,¼) and H = (½,¾)×(¾,1]. Let D be Q without cl V, cl H, the right side, and the line x = ½. Then:
- D, V, and H are open and disjoint, and their closures cover Q.
- U = [0,½)×[0,1], and K is the line x = ½.
- The first exit on the bottom side is in cl V, and the one on the top side is in cl H. Both are on K.
- cl V and cl H are disjoint, so there is no triple point.

*Repair.* Assume instead that cl p⁻¹(𝓥) and cl p⁻¹(𝓗) cover K. Then `triple_point` gives the triple point.

## 5. What a full formalization would have to prove

1. The space X_J of vacuum data, with its topology, and that smooth data with a lapse form a Baire space.
2. That the visible phase is open and disjoint from dispersal (external papers), and that a path joins them ([DT] Theorem 1).
3. Paths that avoid countably many C¹ submanifolds of codimension ≥ 2 ([DT] Theorem 2 (c)). This needs the Hilbert manifold structure.
4. The dimension statement [DT] Theorem 2 (d). It needs the theorem of Hurewicz and Wallman on separating sets.
5. Openness of 𝒪_{L,Λ} and of 𝒪^Φ_{ε,Λ}. This needs Cauchy stability and Lemma 1 of [RS2].
6. The flux criterion ([RS] Theorem 2 (b), [RS2] Theorem A (b)).
7. Lower semicontinuity of the first advanced time c\* ([TS] Theorem 5). Its content is geometric: Cauchy stability and a Cauchy surface Σ′.

## 6. Build and axioms

- Toolchain: `leanprover/lean4:v4.38.0-rc2`. Command: `cd lean && lake build Phases`.
- Output: "Build completed successfully (5209 jobs)." The remaining warnings concern the import style only.
- The files import single Mathlib modules. An import of all of Mathlib passed the memory limit of 3 GB.
- Command: `cd lean && lake env lean Phases/Check.lean`. Output (names without the prefix `Phases.`):

```
mem_of_lt_exitTime               [propext, Classical.choice, Quot.sound]
exitTime_spec                    [propext, Classical.choice, Quot.sound]
frontier_disjoint                [propext, Classical.choice, Quot.sound]
threshold_on_path                [propext, Classical.choice, Quot.sound]
exitTime_le                      [propext, Classical.choice, Quot.sound]
threshold_set                    [propext, Classical.choice, Quot.sound]
frontier_nonempty                [propext, Classical.choice, Quot.sound]
frontier_invariant               [propext, Classical.choice, Quot.sound]
compl_union_nonempty             [propext, Classical.choice, Quot.sound]
frontier_not_subset              [propext, Classical.choice, Quot.sound]
isOpen_third                     [propext, Classical.choice, Quot.sound]
interval_in_third                [propext, Classical.choice, Quot.sound]
common_subset                    [propext, Classical.choice, Quot.sound]
adjacency                        [propext, Classical.choice, Quot.sound]
third_nonempty                   [propext, Classical.choice, Quot.sound]
incomplete_dense                 [propext, Classical.choice, Quot.sound]
third_of_avoiding                [propext, Classical.choice, Quot.sound]
exists_log                       [propext, Classical.choice, Quot.sound]
log_sub_const                    [propext, Classical.choice, Quot.sound]
no_separation                    [propext, Classical.choice, Quot.sound]
exists_isClopen_separating       [propext, Classical.choice, Quot.sound]
exists_crossing_component        [propext, Classical.choice, Quot.sound]
square_continuum                 [propext, Classical.choice, Quot.sound]
triple_point                     [propext, Classical.choice, Quot.sound]
residual_of_open_dense           [propext, Classical.choice, Quot.sound]
dense_iInter_iff                 [propext, Classical.choice, Quot.sound]
residual_section                 [propext, Classical.choice, Quot.sound]
residual_lapse                   [propext, Classical.choice, Quot.sound]
isOpen_forall_lapse              [propext, Classical.choice, Quot.sound]
residual_all_lapses              [propext, Classical.choice, Quot.sound]
upperSemicontinuous_iInf         [propext, Classical.choice, Quot.sound]
Drop.frequently                  [propext, Classical.choice, Quot.sound]
drop_of_frequently               [propext, Classical.choice, Quot.sound]
residual_zero_of_drop            [propext, Classical.choice, Quot.sound]
dense_iff_drop                   [propext, Classical.choice, Quot.sound]
dense_iff_fraction               [propext, Classical.choice, Quot.sound]
```
