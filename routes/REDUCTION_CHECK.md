# Referee check and Lean formalization of the lifetime reduction (2026-12-27)

Object: IDEAS.md Section 4.1 (survivor 1), with the corollaries in 3.2 and 3.3.
Labels: [RV] = read verbatim by me in this session. [DM] = derived by me, no second reader. [UV] = unverified. [LEAN] = checked by the Lean kernel.

## 0. Summary

1. The abstract core of 4.1.3 and 4.1.4 is CORRECT. Lean now checks it. The proof does not iterate the jump. It uses the Baire category theorem, so the gain c may depend on the datum.
2. The geometric frame has three gaps. None refutes the idea. Each one changes the statement.
   - 2.1 The lifetime l is not one function on X. The reference sphere depends on the datum. The reduction must be stated on a countable open cover (Section 4). Lean checks this localized form also.
   - 2.2 The Baire property holds for the class "all weighted seminorms finite". It is not proved for the strongly asymptotically flat class. The existence of the reference cone is then necessary in the larger class. This is a new hypothesis (E).
   - 2.3 The target {l = infinity} implies complete null infinity. The converse is not proved. So the result is "(E), (L), and (J) imply the weak form". It is not an equivalence with the weak form. IDEAS.md 0.3 item 1 says "equivalent"; that word is too strong.
3. (J) for all data is equivalent to "{l = infinity} is dense" when (L) holds [LEAN]. So (J) is not a weaker statement than density. It is the same statement in a form that needs control for a finite Bondi time only.
4. (L) is plausible and I found no counterexample. It is an open far-zone stability statement. It is not proved.
5. The Lean theorem says nothing about (E), (L), or (J). The weak conjecture stays open.

## 1. Check of the definition of l (task item 1)

### 1.1 The source definition
1. I could not get Christodoulou's 1999 paper (Class. Quantum Grav. 16, A23). I read the restatement in Li-Zhu, arXiv:1406.0048, Section 1.1 [RV]: "Christodoulou then defined the phase 'possessing a complete future null infinity' in [3] as if for every large A > 0, we can find some Omega containing Omega_0 such that the boundary of the domain of dependence dD^+(Omega) of Omega has the property that, each of its futre null geodesic generators has an affine length measured from dD^+(Omega) cap dJ^+(Omega_0), of at least A." Reference [3] of that paper is Christodoulou 1999 [RV]. The misspelling is in the source.
2. Li-Zhu do not state the normalization of the affine parameter. I did not read it in a primary source [UV].
3. I tried Kehle-Unger, arXiv:2402.10190. The text I extracted does not contain the definition. It uses the conformal-diagram notion in symmetry.
4. ROUTES.md 1.2 item 4 gives the form of Shlapentokh-Rothman (YSR Definition 1.2), condensed. I did not read YSR again. IDEAS.md uses this form.

### 1.2 The two forms are different
1. Christodoulou form (through Li-Zhu): for each A there is one large region Omega such that all generators of the ingoing cone dD^+(Omega) have length at least A. This is "sup over Omega of min over generators = infinity". The geodesics are the generators of an ingoing null cone from a sphere in Sigma.
2. YSR form: A(p(s)) tends to infinity along each generator of C. This is a pointwise limit. The geodesics have the tangent Lbar that is parallel along the generators of C. In general they are not normal to the sections of C, so they do not generate an ingoing cone [DM].
3. I did not prove that the two forms are equivalent [UV]. The reduction must name its target. I use the YSR form, because l uses the YSR geodesics.

### 1.3 Verdicts on 4.1.1
| Item | Verdict | Reason |
|---|---|---|
| 4.1.1 item 2, "Lbar is the conjugate null normal, parallel along the generators" | GAP | The two properties agree only on the first sphere. Corrected text: L is the null generator of C with L = T + N on S (T = unit normal of Sigma, N = outward unit normal of S in Sigma). Lbar = T - N on S. Lbar is then parallel along the generators. |
| Normalization | CORRECT after the fix above | A constant factor a on L changes l to a l. The set {l = infinity} does not change. (L) and (J) for all B and all d do not change. The fix above removes the freedom. |
| Choice of far points | CORRECT | l = infinity means: for each A there is s_0 such that A_d(s, omega) >= A for all s >= s_0 and all omega. This does not depend on the sections of C. The minimum over omega can be replaced by the infimum, so no semicontinuity in omega is necessary. |
| Dependence on the sphere | GAP | "For d in X fix a large sphere" makes S depend on d. The cone C must have complete generators, and the necessary radius grows with the datum. So l is a family l_S, and each l_S is defined on a subset X_S of X. The finite values of l_S depend on S. I did not prove that {l_S = infinity} is independent of S [UV]. The corrected statement in Section 4 does not need this independence. |
| 4.1.1 item 4, direction used | CORRECT | Used and proved: l_S(d) = infinity implies YSR completeness. Proof: A(p(s)) >= min over omega of A_d(s, .), and the right side tends to infinity. One line [DM]. |
| Converse | not proved, not used | Completeness is pointwise in omega; l is uniform in omega. So "{l = infinity} residual" is a sufficient condition for the weak form, and possibly a stronger statement. |
| Relation to the Christodoulou form | GAP | l_S = infinity gives long geodesics from every far point of C. To get the Christodoulou form one must compare the Lbar-geodesics with the generators of dD^+(Omega). Not done [UV]. |

### 1.4 A check against a known case [DM]
Schwarzschild exterior data. On a radial outgoing cone, Lbar is proportional to d_t - (1 - 2M/r) d_r, and its energy -g(Lbar, d_t) tends to a constant. The affine length of the ingoing radial geodesic from radius r to r = 0 is r divided by that energy. So A tends to infinity and l = infinity. The definition does not give a finite lifetime only because a black hole is present.

## 2. Check of the equivalence proof 4.1.4 (task item 2)

### 2.1 Line by line
| Step | Verdict | Remark |
|---|---|---|
| 1. {l > B} open, so {l = infinity} is G_delta | CORRECT [LEAN `isGδ_infSet`] | No Baire property is necessary. |
| 2. (1) implies (2) | CORRECT [LEAN `residual_iff_dense`] | Needs the Baire property. |
| 3. (2) implies (3) | CORRECT | Trivial inclusion. |
| 4. (3) implies (1) | CORRECT | Countable intersection of open dense sets. |
| 5. (1) implies (4) | CORRECT | Uses step 2, so it needs the Baire property. |
| 6. (4) implies (1) | CORRECT [LEAN `dense_continuousAt`, `dense_of_no_finite_continuity`] | The frontier of the closed set {l <= q} is closed with empty interior. The points outside all these frontiers (q rational) are dense. At such a point l is upper semicontinuous. Lean proves the stronger fact that continuity points of l are dense in X. |
| 7. (4) is equivalent to (5) | CORRECT in a metrizable space [LEAN `not_continuousAt_of_jump`, `jump_of_seq`, `jump_of_dense`] | Failure of upper semicontinuity at d gives a net. In a first-countable space it gives a sequence. X is metrizable, so the sequence form is correct. |

### 2.2 The direction (J) implies dense: is iteration sufficient?
1. The proof in IDEAS.md does not iterate. This is correct and it is necessary.
2. An iteration d, d_1, d_2, ... with gains c(d), c(d_1), ... does not prove density [DM]. The gains can have a finite sum. More important: l is lower semicontinuous only, so the limit of the iteration can have a smaller l than the terms. The limit can be a datum with finite l.
3. The Baire argument avoids both problems. If {l = infinity} is not dense, then l <= B on a nonempty open set V. V contains a continuity point x of l. (J) at x gives points y near x with l(y) >= l(x) + c. Continuity at x gives l(y) < l(x) + c near x. Contradiction.
4. So no uniform gain and no lower semicontinuous gain is necessary. The gain c can depend on the datum in any way [LEAN `dense_of_jump`].
5. The question "is the limit of the iteration inside the neighborhood" does not occur, because no limit is taken.

### 2.3 Is X a Baire space?
1. Let F be the space of pairs (h, K) of smooth tensors on Sigma with all seminorms p_m finite (weights rho^{1+j} on derivatives of h - g_ref and rho^{2+j} on derivatives of K). F with the seminorms p_m is a Frechet space [DM, standard: a p_m-Cauchy sequence converges in C^m on compact sets, and the weighted bounds pass to the limit].
2. The constraint set is closed in F [DM]. The constraint operators are differential operators of order 2. Convergence in p_2 gives pointwise convergence of the constraint expressions.
3. The condition "h is a Riemannian metric" is open in F, not closed. For a positive definite h in the class, h is uniformly equivalent to g_ref outside a compact set, so h is complete.
4. So X is an open subset of a closed subset of a complete metric space. A closed subset is complete. An open subset of a Baire space is a Baire space. Verdict: CORRECT, with this proof. "Completely metrizable" is also true (a G_delta subset of a complete metric space), but only the Baire property is used.
5. GAP. The class in item 1 has h - g_ref = O(1/rho) with no further structure. It is larger than the strongly asymptotically flat class of YSR Definition 4 (remainder o(r^{-3/2}) after the mass term). The strongly asymptotically flat data are not closed in the p_m topology, and I do not know that they form a Baire space [UV]. So the reduction must use the larger class. In the larger class the existence of a complete outgoing cone C_S for each datum is not given by Klainerman-Nicolo. The decay is inside the class of Bieri's stability theorem (h - delta = o(r^{-1/2}), K = o(r^{-3/2})) [UV, memory], so the statement is plausible. It is hypothesis (E) in Section 4.

## 3. Is (L) plausible? (task item 3)

### 3.1 What (L) says [DM, sketch]
1. Fix S, d with l_S(d) > B, and B' with B < B' < l_S(d). Let N be the set of points on the Lbar-geodesics of length at most B from the points of C with s >= s_0.
2. The past of N in the development is contained in two parts: a compact part J^-(T) cap J^+(Sigma), where T is a compact piece of a timelike cylinder r = R_0 inside the region that the geodesics of length B' cover; and a far part {r >= R_0} of finite retarded-time thickness. The compact part is compact by global hyperbolicity.
3. On the compact part, Cauchy stability gives the perturbed solution. On the far part one needs a stability estimate about the given solution, for a finite retarded-time interval and for all advanced times. (L) is this estimate, plus continuity of the cone C_S and of the transported frame Lbar.
4. This is a perturbative statement about a known solution on a region of finite thickness. It is of the type of W2.1 and it is easier than an existence theorem. It is open.

### 3.2 Attempts to make l jump down without a singularity
| Mechanism | Result |
|---|---|
| Far perturbation at radius R that reaches the reference cone late | A perturbation with p_1 <= eps has first derivatives at most eps/R^2 at radius R. A pulse of thickness lambda then has energy E <= eps^2 lambda / R^2 [DM]. Trapped surface formation needs E of order lambda or more. So the pulse cannot collapse when eps is small, for any wavelength. No jump. |
| High frequency: small low seminorms, large high seminorms | (L) lets us choose the neighborhood, so we can make finitely many seminorms small. The energy bound above uses p_1 only. No jump found. |
| Slow decay in the weighted topology | A perturbation that is small in p_m is O(eps/rho), the same rate as the background. The supremum bounds give finite weighted L^2 norms of Bieri type with a margin (K = O(rho^{-2}) against the threshold rho^{-3/2}) [DM]. I found no divergence. This item depends on (E) in the O(1/rho) class [UV]. |
| Change of the frame Lbar at infinity | The transported Lbar changes by a factor 1 + O(eps). This changes l by a small factor. It does not give a jump. |
| Data near a threshold | The threshold datum has finite l and its neighbors have l = infinity. The limit point has the smaller value. This agrees with lower semicontinuity. |
| IDEAS.md 4.1.6, items 1 to 5 | Each item is consistent with (L). I agree. Items 2 and 3 are in other function classes or with matter. |

### 3.3 Verdict on (L)
1. Not refuted. Plausible. Open.
2. As stated in 4.1.2 it is not well formed, because l needs S and "the sphere is fixed on that neighborhood" needs that the admissible data for S form an open set. The corrected form is (L_k) in Section 4, together with (E).
3. The G_delta property needs openness of {l > B} only for a sequence of values B that tends to infinity. The jump step needs it for a dense set of values B. I keep the full form because the far-zone argument gives it.

## 4. Corrected statement of the reduction (task item 4)

### 4.1 Setting
1. X = smooth vacuum data (h, K) on Sigma with h Riemannian and all p_m finite, with the topology of the seminorms p_m. X is a Baire space (Section 2.3).
2. S_k = the coordinate sphere of radius k, k = 1, 2, ....
3. X_k = the data d in X for which the outgoing null hypersurface C_k(d) from S_k in the maximal development has complete generators and satisfies the conditions of the completeness definition (YSR Definition 1.2).
4. l_k(d), for d in X_k: L = T + N and Lbar = T - N on S_k; L is geodesic; Lbar is parallel along the generators; A_d(s, omega) = maximal affine length of the geodesic with initial tangent Lbar at the point with affine parameter s on the generator omega; l_k(d) = liminf as s tends to infinity of the infimum over omega of A_d(s, omega). Values in [0, infinity].

### 4.2 Hypotheses
1. **(E)** Each X_k is open in X, and the union of the X_k is X.
2. **(L_k)** For each k and each B < infinity, the set {d in X_k : l_k(d) > B} is open.
3. **(J_k)** For each k and each d in X_k with l_k(d) < infinity there are c > 0 and data d_n in X_k that tend to d with l_k(d_n) >= l_k(d) + c. The number c may depend on d and on k.

### 4.3 Theorem [LEAN for the topology, DM for item 1]
1. If d is in X_k and l_k(d) = infinity, then future null infinity of d is complete in the sense of YSR Definition 1.2.
2. Assume (E), (L_k), and (J_k) for all k. Then the data with complete future null infinity contain a residual subset of X. This is the weak form in the class X with the p_m topology.
3. For a fixed k, assume (E) and (L_k). Then {l_k = infinity} is a G_delta set in X_k; it is residual in X_k if and only if it is dense in X_k; and it is dense in X_k if and only if (J_k) holds.

### 4.4 What the theorem does not give
1. It is not an equivalence with the weak form. The weak form can hold while (J_k) fails, if completeness holds without the uniformity in omega. I know no example.
2. The target is the YSR form of completeness. The Christodoulou form needs the comparison of Section 1.3.
3. By item 3 of 4.3, (J_k) is as strong as density of {l_k = infinity}. IDEAS.md 4.1.5 item 7 ("(J) is weaker than hiding the singularity for all time") is true at one datum. It is not true for the statement over all data. The gain of the reduction is the form: each use of (J_k) needs one perturbed solution up to a finite Bondi time.

## 5. The corollaries

### 5.1 IDEAS.md 3.2 (regularity ladder)
1. The step "lower semicontinuity gives l <= B on the whole ball of X_m" is CORRECT: {l <= B} is closed in X_m and contains a dense subset of the open ball.
2. GAP: smooth data with all p_j finite are not dense in the weighted C^m class with the p_m norm [DM]. A smoothing with a radius that tends to zero at infinity converges in p_m, but the higher seminorms of the result can be infinite. Correction: define X_m as the p_m-closure of X. Then density holds by definition and the argument is correct.
3. The key lemma then holds with "for arbitrarily large m" in place of "for all large m". It needs (L) in X and in each X_m, and it needs l well defined on X_m (the localized form of Section 4) [UV].

### 5.2 IDEAS.md 3.3 (far-zone singular TIP)
1. CORRECT: the past of a future-inextendible causal curve in a strongly causal spacetime is not the past of a point.
2. GAP: "each such geodesic stays at large radius" and "its past meets Sigma in a bounded set" use that the region within bounded affine distance of the far part of C is near Minkowski. That is the far-zone control of (L) and W2.1. It is not proved. IDEAS.md marks the step [UV]; I agree.
3. The remark is not used by the reduction.

## 6. Lean formalization

### 6.1 Files and build
1. `<repo>/lean/Reduction/Lifetime.lean` (definitions, theorems, examples).
2. `<repo>/lean/Reduction/Audit.lean` (`#print axioms`).
3. `<repo>/lean/Reduction.lean` (root), and a new `[[lean_lib]] name = "Reduction"` entry at the end of `lakefile.toml`. The other entries and files are unchanged.
4. Build: `cd <repo>/lean && LEAN_NUM_THREADS=4 lake build Reduction`. Result: "Build completed successfully". No `sorry`, no `axiom`, no `native_decide`. The values are in `ℝ≥0∞` (written `[0, ∞]`), so no coercion from the reals occurs in the statements.

### 6.2 Definitions
```lean
def OpenSuperlevels (l : X → ℝ≥0∞) : Prop :=
  ∀ B : ℝ≥0∞, IsOpen {x | B < l x}

def Jump (l : X → ℝ≥0∞) : Prop :=
  ∀ x, l x ≠ ∞ → ∃ c : ℝ≥0∞, 0 < c ∧ ∀ U ∈ 𝓝 x, ∃ y ∈ U, l x + c ≤ l y

def InfSet (l : X → ℝ≥0∞) : Set X := {x | l x = ∞}
```
1. `OpenSuperlevels l` is (L). For B = infinity the set is empty, so only finite B have content. `openSuperlevels_iff_lowerSemicontinuous` proves that it is Mathlib's `LowerSemicontinuous l`.
2. `Jump l` is (J): at each point x with finite l there is a gain c > 0, which may depend on x, such that each neighborhood of x contains a point y with l(y) >= l(x) + c. The point y is never x, because l(x) is finite and c > 0.
3. `InfSet l` is the set {l = infinity}.

### 6.3 Main theorems (X is any topological space; `[BaireSpace X]` where shown)
```lean
theorem isGδ_infSet {l : X → ℝ≥0∞} (hL : OpenSuperlevels l) : IsGδ (InfSet l)

theorem residual_iff_dense [BaireSpace X] {l : X → ℝ≥0∞} (hL : OpenSuperlevels l) :
    InfSet l ∈ residual X ↔ Dense (InfSet l)

theorem dense_continuousAt [BaireSpace X] {l : X → ℝ≥0∞} (hL : OpenSuperlevels l) :
    Dense {x | ContinuousAt l x}

theorem dense_of_jump [BaireSpace X] {l : X → ℝ≥0∞} (hL : OpenSuperlevels l) (hJ : Jump l) :
    Dense (InfSet l)

theorem jump_of_dense {l : X → ℝ≥0∞} (hd : Dense (InfSet l)) : Jump l

theorem reduction [BaireSpace X] {l : X → ℝ≥0∞} (hL : OpenSuperlevels l) :
    IsGδ (InfSet l) ∧
      (InfSet l ∈ residual X ↔ Dense (InfSet l)) ∧ (Dense (InfSet l) ↔ Jump l)

theorem residual_of_jump [BaireSpace X] {l : X → ℝ≥0∞} (hL : OpenSuperlevels l)
    (hJ : Jump l) : InfSet l ∈ residual X

theorem jump_of_seq {l : X → ℝ≥0∞}
    (h : ∀ x, l x ≠ ∞ → ∃ c : ℝ≥0∞, 0 < c ∧ ∃ u : ℕ → X,
      Tendsto u atTop (𝓝 x) ∧ ∀ n, l x + c ≤ l (u n)) : Jump l

theorem residual_of_local_jump [BaireSpace X] {U : ℕ → Set X} {l : ℕ → X → ℝ≥0∞} {G : Set X}
    (hU : ∀ k, IsOpen (U k)) (hcov : ⋃ k, U k = univ)
    (hL : ∀ k, ∀ B : ℝ≥0∞, IsOpen {x | x ∈ U k ∧ B < l k x})
    (hJ : ∀ k, ∀ x ∈ U k, l k x ≠ ∞ →
      ∃ c : ℝ≥0∞, 0 < c ∧ ∀ V ∈ 𝓝 x, ∃ y ∈ V, y ∈ U k ∧ l k x + c ≤ l k y)
    (hG : ∀ k, ∀ x ∈ U k, l k x = ∞ → x ∈ G) : G ∈ residual X
```
Plain-English reading.
1. `isGδ_infSet`: under (L), {l = infinity} is a countable intersection of open sets. No condition on the space.
2. `residual_iff_dense`: under (L) on a Baire space, {l = infinity} is residual if and only if it is dense.
3. `dense_continuousAt`: under (L) on a Baire space, the points where l is continuous are dense.
4. `dense_of_jump`: under (L) on a Baire space, (J) implies that {l = infinity} is dense. The gain may depend on the point.
5. `jump_of_dense`: the converse. If {l = infinity} is dense, then (J) holds with gain 1. It needs neither (L) nor the Baire property.
6. `reduction`: items 1, 2, 4, and 5 in one statement: G_delta, and residual if and only if dense if and only if (J).
7. `residual_of_jump`: (L) and (J) on a Baire space give that {l = infinity} is residual.
8. `jump_of_seq`: the sequence form of (J) in IDEAS.md implies `Jump`.
9. `residual_of_local_jump`: the localized form of Section 4.3 item 2. X is a Baire space with a countable open cover U_k. Each l_k satisfies (L) and (J) on U_k only; its values outside U_k are not used. G is any set that contains each point of each U_k with l_k = infinity. Then G is residual. With U_k = X_k and G = the data with complete null infinity, the hypotheses are (E), (L_k), (J_k), and item 1 of 4.3.

### 6.4 Vacuity checks [LEAN]
1. `exL_residual_and_proper`: on the real line, l(0) = 0 and l(x) = infinity for x != 0. (L) and (J) hold (`exL_openSuperlevels`, `exL_jump`), the theorem applies, and the point 0 is not in {l = infinity}. So the hypotheses are satisfiable with a finite value present, and the conclusion is not "the whole space".
2. `const_zero_not_jump`: the constant function 0 satisfies (L), (J) fails, and {l = infinity} is empty. So (J) is not automatic and (L) alone gives nothing.
3. `jump_of_dense` shows that (J) is not stronger than the conclusion it gives.

### 6.5 Axiom audit
The build prints, for each of the 14 audited theorems (the 9 of Section 6.3, `openSuperlevels_iff_lowerSemicontinuous`, `not_continuousAt_of_jump`, `dense_of_no_finite_continuity`, and the two example theorems): `depends on axioms: [propext, Classical.choice, Quot.sound]`. No other axiom occurs.

## 7. What the Lean theorem says and does not say about the conjecture

1. It says: in any Baire space, for any function with values in [0, infinity] that satisfies (L), density of the infinite-value set is equivalent to (J), and density is equivalent to residuality. It also gives the version on a countable open cover.
2. It contains no spacetime, no Einstein equation, and no definition of the lifetime. It does not prove that the data space is a Baire space (Section 2.3 is [DM]).
3. It does not prove (E), (L_k), or (J_k). It does not make any of them more probable.
4. It does not prove the step "l_k = infinity implies complete null infinity". That step is one line [DM], for the YSR form of the definition only.
5. So the weak cosmic censorship conjecture is open after this work. The reduction replaces the leaves {W1.1, W1.2, W2.1, W2.2} on the weak route by {(E), (L_k), (J_k)}. (J_k) has no known strategy, and by Section 4.4 item 3 it has the full strength of the density statement.

## 8. Not verified
1. Christodoulou 1999, the primary definition and its affine normalization (read through Li-Zhu only).
2. YSR Definition 1.2 verbatim (taken from ROUTES.md).
3. Equivalence of the YSR and Christodoulou forms of completeness.
4. (E): existence and openness of the complete reference cone in the O(1/rho) class.
5. Independence of {l_S = infinity} of the sphere S (not needed).
6. The sketch in Section 3.1 (decomposition of the past of N) and the energy bound in Section 3.2.
