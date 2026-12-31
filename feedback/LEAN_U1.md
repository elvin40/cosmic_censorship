# Lean: polarized U(1)-symmetric vacuum data on T³ near Kasner solutions (2026-12-31)

One author (AI). No second reader.

**Link to WCC/SCC.** Strong cosmic censorship asserts that maximal developments of generic vacuum data **without symmetry** cannot be extended in a weak class. The earlier Lean theorems concern generic vacuum data with two commuting symmetries (Gowdy, T³). This run concerns vacuum data with **one** symmetry: an open set in the polarized U(1) class near Kasner solutions, for continuous extensions, in the direction of the singularity only.

Section 1 was written before the Lean code of this run.

## 1. Sources and comparison with the Lean class

### 1.1 The text
[FRS] = Fournodavlos, Rodnianski, Speck, "Stable Big Bang formation for Einstein's equations: The complete sub-critical regime", arXiv:2012.05888v2; J. Amer. Math. Soc. 36 (2023), no. 3, DOI 10.1090/jams/1015. The arXiv record says: "This version is equivalent to the published version." I read the TeX source of v2 and compiled it to get the numbers. The JAMS file was not opened. ω below is the coframe (upright ω in the source), α̊ the size of the perturbation of the data.

| item | verbatim, with number |
|---|---|
| backgrounds | Theorem 6.6, (6.9): "Kasner exponents satisfying: Σq̃_I = Σq̃_I² = 1, max_{I=1,2,3} q̃_I < 1". So: every Kasner solution except the flat one with exponents (1,0,0) |
| symmetry of the data | Section 2.2: "all coordinate components of g̊ and k̊ are independent of x³ and such that g̊₁₃ = g̊₂₃ = k̊₁₃ = k̊₂₃ ≡ 0". Theorem 6.6: "polarized U(1)-symmetric initial data … for the Einstein-vacuum equations … and the CMC condition tr k̊ = −1 (see Remark 1.5)" |
| size of the set of data | (5.61), (6.2): α̊ := Σ‖g̊_ij−δ_ij‖_{H^{N+1}} + Σ‖k̊_ij+q̃_iδ_ij‖_{H^N} (no scalar field). Theorem 6.1: "N₀ ≥ 1 is a fixed positive integer (we are free to choose N₀)"; "A is sufficiently large in a manner that depends on D and the parameters q and σ"; "N is sufficiently large in a manner that depends on N₀, A, D, q, and σ"; "α̊ is sufficiently small in a manner that depends on N, N₀, A, D, q, and σ" |
| parameters | (6.10): "0 < 2σ < 2σ+max{\|q̃₁\|,\|q̃₂\|,\|q̃₃\|} < q < 1−2σ" |
| gauge | (2.1): **g** = −n²dt⊗dt + g_ab dx^a⊗dx^b; "The spatial coordinates … are said to be 'transported' because n^{−1}∂_t x^i = 0"; (2.17): tr k = −1/t. Frame (2.2), (2.8): D_{e₀}e_I = n^{−1}(e_I n)e₀. (2.5): ω_a^I e_J^a = δ_J^I, ω_j^A e_A^i = δ_j^i. Proposition 2.2: g_ij = ω_i^A ω_j^A |
| symmetry of the solution | Lemma 2.3: "relative to the CMC-transported spatial coordinates, **g** has the polarized form (2.37)", that is −n²dt² + Σ_{c,d=1,2} g_cd dx^c dx^d + g₃₃ dx³dx³, "and the lapse n, the coordinate components g_ij, and … k_ij … are all independent of x³". Lemma 2.4 and Theorem 6.6: e₃ = ∂₃/√g₃₃, L_{∂₃}e_I = 0. Proof of Lemma 5.11: "e₁³=e₂³=e₃¹=e₃²=ω₃¹=ω₃²=ω₁³=ω₂³=e₃e_I^i=0" |
| evolution of the frame | (2.23a): e₀e_I^i = k_IC e_C^i. (2.23b): e₀ω_i^I = −k_IC ω_i^C. Here e₀ = n^{−1}∂_t. Footnote of Proposition 2.2: these "are independent of the Einstein–scalar field equations" |
| estimates | Theorem 6.6: "the conclusions stated in Theorem 6.1 hold". (6.3a), for t ∈ (0,1]: Σt^q‖e_I^i−ẽ_I^i‖_{W^{N₀,∞}} + Σt^q‖ω_i^I−ω̃_i^I‖_{W^{N₀,∞}} + Σt^q‖γ_IJB‖_{W^{N₀,∞}} + Σt‖k_IJ−k̃_IJ‖_{W^{N₀+1,∞}} + … + t^{−σ}‖n−1‖_{W^{N₀+1,∞}} + Σt^{q−σ}‖e_I n‖_{W^{N₀,∞}} ≤ Cα̊. Background: ẽ_I^i = t^{−q̃_I}δ_I^i, ω̃_i^I = t^{q̃_I}δ_i^I, k̃_IJ = −(q̃_I/t)δ_IJ. The derivatives are ∂_{x^i} |
| limits | (6.4a): Σ‖tk_IJ(t,·)−κ_IJ^(∞)‖_{W^{N₀+1,∞}} ≤ Cα̊t^σ. (6.5): q_I^(∞) ∈ C^{0,1}(T^D) |
| no limit of the frame | Remark 6.2: "our proof does not yield (or require!) that the component functions {e_I^i(t,x)} … can be rescaled by powers of t so as to have non-trivial, regular limits as t ↓ 0". Section 1.7: "we close the proof with only very weak information about the orthonormal frame" |
| curvature | (6.8): Riem² = 4t^{−4}{…} + O(α̊t^{−4+σ}) |
| extension | Theorem 6.1: "The spacetime is past-inextendible as a C² Lorentzian manifold." Section 1.3 has no statement on continuous extensions of these solutions |

Data that are not CMC, and data that are polarized only in the geometric sense (sheared lattices): see REVIEW_KASNER_SCC 3.3. The wording of that report is used in 4.

### 1.2 Hypothesis by hypothesis: `KasnerOn` (Flrw/PerturbedCurve.lean) against (6.3a)

| field | what the Lean proof needs | what [FRS] gives | verdict |
|---|---|---|---|
| (i) `speed` | \|dx^j/dt\| ≤ Ct^{−a_j}, a_j < 1 | \|v^j\| ≤ Σ_I\|e_I^j\| n v⁰ ≤ C t^{−q}v⁰, q < 1 | **implied**, with a_j = q |
| (ii) `expand` | a coordinate xⁱ with \|dxⁱ\|_g ≤ Ct^κ, κ > 0 | *Case A, q̃₃ < 0 (the symmetry direction has the negative exponent):* ω³ = ω₃³dx³ exactly, and (2.23b) gives t∂_t ln ω₃³ = −tnk₃₃, so ω₃³ ≥ ct^{−κ} | **implied in Case A**, by (2.23b) and (6.3a). The bound \|ω−ω̃\| ≤ Cα̊t^{−q} alone does not give it, because t^{−q} is larger than t^{q̃₃} |
| | | *Case B, q̃₃ > 0, the negative exponent is q̃₁, say:* no transported coordinate has this property in general. The coframe ω¹ is not a multiple of dx¹ | **not implied in the given coordinates.** Implied in other coordinates, see 1.4 |
| (iii) `cones` | relative change of the light cones at equal time ≤ L Σ_j t^{a_j+e−1}\|Δx^j\| | \|∂ω\|\|e\| ≤ Ct^{−2q}. So the relative change is ≤ Ct^{−2q}\|Δx\|. In vacuum q > max\|q̃_I\| ≥ 2/3, so −2q < q−1 | **not implied by (6.3a) alone.** With (2.23) a better rate follows, t^{−(gap of the two exponents)}, still not sufficient for all backgrounds in the given coordinates |

### 1.3 Which uses of (iii) are essential
In `Perturbed*.lean` the field `cones` has one use: `KasnerOn.follow`, a timelike curve moved to a new start point stays timelike. It replaces the translations of the exact solution. `comparable_not_sufficient` shows that it cannot be omitted in general.
**In Case A it is not needed.** The metric does not depend on x³, so the translations in x³ are exact isometries, and x³ is also the direction that expands. A new argument uses only these isometries (Section 2). It needs no bound on the variation of the cones in x¹, x², and also no integrability of the speeds:
- a shift T_s by a small s moves the points of a vertical chart line near the boundary point q by a bounded chart distance only. Reason: T_s is close to the identity at two fixed points P₁, P₂ above q, and T_s preserves the lengths of the timelike curves that join a point p near q to the points above it;
- so the chart contains pairs of points with equal time t → 0 and with |Δx³| = s fixed. The slice estimate |Δx³| ≤ Cδ/m(t), m(t) → ∞, is then a contradiction.

### 1.4 Case B on paper
**Lemma U (paper proof, no second reader).** *Let q̃₁ < 0 < q̃₂, q̃₃. For N₀ ≥ 2 and α̊ small, each x₀ has a neighborhood with coordinates (y¹,y²,x³), y^i = y^i(x¹,x²) of class C², in which `KasnerOn` holds, expanding direction y¹.*

*Proof.* Put A_IJ = −tnk_IJ, I, J ∈ {1,2}. By (2.23b), t∂_tω^I = A_IC ω^C, and ω³ is separate. By (6.3a), |A−diag(q̃₁,q̃₂)| ≤ η and |∂^βA| ≤ η for 1 ≤ |β| ≤ N₀+1, η = Cα̊. Put G = q̃₂−q̃₁ > 0.
1. p = ω²₁/ω¹₁ satisfies t∂_tp = A₂₁+(A₂₂−A₁₁)p−A₁₂p². So |p| ≤ Cη down to t = 0, and the same for ∂^βp, |β| ≤ N₀. Then t∂_t ln ω¹₁ = A₁₁+A₁₂p, so ω¹₁ = t^{q̃₁} up to factors t^{±Cη}, and |∂^β ln ω¹₁| ≤ C(1+|ln t|).
2. d = det(ω^I_i) is t^{q̃₁+q̃₂} up to t^{±Cη}. m_t = ω¹₂/ω¹₁ satisfies t∂_tm_t = A₁₂d/(ω¹₁)² = O(ηt^{G−Cη}), with the same bound times (1+|ln t|)^{|β|} for ∂^β. So m_t → m in C^{N₀}, and r := m_t−m = O(t^{G−Cη}), derivatives included.
3. Let y¹ be constant on the integral curves of ∂₂−m∂₁, and y² = x². These functions are in C^{N₀}. dy¹ = f(dx¹+m dx²), f > 0.
4. In the new coordinates ω¹ = (ω¹₁/f)dy¹+ω¹₁r dy², ω² = (pω¹₁/f)dy¹+(D+pω¹₁r)dy², D = d/ω¹₁. The inverse matrix gives e₁(y¹), e₂(y¹) = O(t^{−q̃₁−Cη}) and e_I(y²) = O(t^{−q̃₂−Cη}). The first is `expand` with κ = |q̃₁|−Cη. Both, with e₃³ = O(t^{−q̃₃−Cη}), are `speed`, all a_j < 1.
5. The entries of ∂_y(ω)·e are O(t^{−Cη}), because each column of ω and the corresponding row of e have opposite exponents. |∂n| ≤ Cηt^σ. So the relative change of the cones is ≤ Ct^{−Cη}|Δy|, and `cones` holds for small e, because a_j+e−1 ≤ −Cη. ∎

The symmetry is used in step 1 (ω³ is separate) and in step 3 (two variables: each line field in the plane is integrable). (1.20) of [FRS], θ⁻∧dθ⁻ = 0, is the heuristic form of this fact.
**Not in Lean:** steps 1 to 5. Mathlib has the Lipschitz dependence of solutions of ordinary differential equations on initial values, but not the C¹ dependence that step 3 needs. So Case B is conditional on a named hypothesis in Lean.

## 2. The new argument for Case A (Lean, `KillingSlice.lean`, `KillingCapture.lean`)
Setting: chart of an extension, g̃ within 1/1000 of the Minkowski form near the boundary point 0; W the part of the chart in M; p the point of M at chart position v·e₀, 0 < v < a; P₁ = a·e₀, P₂ = 2a·e₀; T_s the shift x³ → x³+s, an isometry of M.
1. *Fixed points.* There is s₁ > 0 such that for |s| ≤ s₁ the points T_sP₁ and T_sP₂ are in the chart, within a/1000 of P₁ and P₂. s₁ does not depend on v (`shift_close`).
2. *Family 1.* As long as T_sp stays in a box of size 3a at chart position Q, the shifted vertical line from T_sp to T_sP₁ is a timelike curve in the chart (`OChart.confine`). So Q is in the past of a point near P₁.
3. *Family 2.* The segment from Q to P₂ is timelike and stays in W. Its shift by −s is a timelike curve in the chart from p to a point near P₂. So its length is ≤ (1+1/1000)(2a+a/1000). The length of the segment is at least √(0.99a²+1.9ah), h ≈ the height of P₁ above Q. So h < 2a, and Q is in the interior of the box (`shift_improve`).
4. By continuity in s, T_sp is in the box for all s ≤ s₁ and all v (`capture_shift'`).
5. p and T_{s₁}p have the same time t → 0 and |Δx³| = s₁. The slice estimate gives s₁ ≤ 9a/m(t) → 0. Contradiction (`no_corner_of_killing`).

**Not used:** the variation of the light cones, integrable speeds, particle horizons, convergence of the coordinates at the boundary point, uniqueness of ends, field equations, a hypersurface-orthogonal symmetry.

## 3. Lean statements (namespace `Flrw.Gen`)

### 3.1 Published estimate → Lean field (`FRSBounds Λ p q σ A N e ω k`, `Flrw/U1Frame.lean`)
p = q̃, A = Cα̊, N = n. Indices 0, 1, 2 are 1, 2, 3 of the source.

| Lean field | source | used for |
|---|---|---|
| `sum_one`, `sum_sq`, `lt_one` | (6.9) | statement of the class |
| `σ_pos`, `lt_q`, `q_lt` | (6.10) | q < 1, \|q̃_I\| < q |
| `dual` | (2.5) | speeds; ω₃³ ≠ 0 |
| `e_bd` | (6.3a), e, order 0 | speeds |
| `ω_bd` | (6.3a), ω, order 0 | at t = 1 only: ω₃³ ≥ 1−A |
| `k_bd` | (6.3a), k, order 0 | growth of ω₃³ |
| `N_bd` | (6.3a), n, order 0 | speeds, growth |
| `ev` | (2.23b) | growth of ω₃³ |
| `pol_ω` | (2.37), Lemma 2.4 | ω³ = ω₃³dx³ |
| `pol_k` | Lemma 2.3, Lemma 2.4 | growth of ω₃³ |
| `symm_N`, `symm_ω` | Lemma 2.3, Lemma 2.4 | the shift is an isometry |
| `per_N`, `per_ω` | domain (0,1]×T³ | quotient |

**Not used in Case A:** derivatives in x (so N₀ ≥ 1 is not needed), γ, the high-order norms, the limits (6.4a), the curvature (6.8), the field equations. The metric is `frsMet N ω` = −N²dt²+Σω^I⊗ω^I (Proposition 2.2). The fields for "all z" fix the functions for t ∉ (0,1] in a periodic way only; those values have no effect.

| hypothesis of the older class | from `FRSBounds` | what is missing |
|---|---|---|
| (i) integrable speeds | **proved**: `FRSBounds.intSpeed`, bound 3(1+A)²t^{−q} | nothing |
| (ii) expanding direction, q̃₃ < 0 | **proved**: `FRSBounds.coframe_growth`, ω₃³ ≥ (1−A)t^{−κ}, κ = (1−A)(\|q̃₃\|−A) | nothing |
| (ii) expanding direction, q̃₃ > 0 | not implied in the transported coordinates | a function y¹ with dy¹ in the decaying direction. [FRS] does not state it. Lemma U, paper only |
| (iii) slow variation of the cones | not implied | not needed for q̃₃ < 0. For q̃₃ > 0: Lemma U, paper only |

### 3.2 Statements
```lean
structure KillingGrowth (𝔥 : Met n) (T : ℝ) (i : Fin n) (m Λ : ℝ → ℝ) : Prop where
  symm : ∀ (s : ℝ) (z : V n), 𝔥 (z + Pi.single i.succ s) = 𝔥 z
  speed : LocSpeed 𝔥 T                        -- speeds bounded on t ≥ τ, for each τ > 0
  grow : ∀ z, 0 < z 0 → z 0 ≤ T → ∀ w, (m (z 0) * w i.succ) ^ 2 ≤ 𝔥 z w w + Λ (z 0) * w 0 ^ 2
  m_pos : ∀ t, 0 < t → t ≤ T → 0 < m t
  m_lim : Tendsto m (𝓝[>] 0) atTop

theorem no_big_bang_point_torus_killing (hP : ∀ j, 0 < P j) (hper : ∀ k z, 𝔥 (z + lat P k) = 𝔥 z)
    (hs : ∀ z ∈ tslab n I, ∀ w : V n, w 0 = 0 → 0 ≤ 𝔥 z w w) (hI0 : I ⊆ Ioi 0) (hc : 0 < c) (hI : Ioc 0 c ⊆ I)
    {i : Fin n} {m Λ : ℝ → ℝ} (K : KillingGrowth 𝔥 c i m Λ) (E : TorusChart P I 𝔥) {q : V n} (hq : q ∈ E.U) (hqW : q ∉ E.W) :
    ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε

theorem no_big_bang_point_U1_neg (X : FRSBounds Λ p q σ A N e ω k) (hA1 : A < 1) (hA : A < -p 2) (hΛ : ∀ j, 0 < Λ j) {I : Set ℝ}
    (hI1 : I ⊆ Ioc 0 1) {c : ℝ} (hc : 0 < c) (hI : Ioc 0 c ⊆ I) (E : TorusChart Λ I (frsMet N ω)) {q₀ : V 3} (hq : q₀ ∈ E.U)
    (hqW : q₀ ∉ E.W) : ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q₀, z ∈ E.W ∧ (E.φ z).1 < ε

theorem no_big_bang_point_U1 (X : FRSBounds Λ p q σ A N e ω k) (hA1 : A < 1) (hA : p 2 < 0 → A < -p 2)
    (hB : 0 ≤ p 2 → ∀ x₀, KasnerUpToCoord (frsMet N ω) x₀) …  -- same conclusion

theorem no_big_bang_point_torus_coord … (K : IntSpeed 𝔥 c) (hK : ∀ x₀, KasnerUpToCoord 𝔥 x₀) …   -- same conclusion, any n, no symmetry
theorem frsBounds_kasner … : FRSBounds Λ p q σ 0 …      -- the exact Kasner solutions satisfy the hypotheses
```
`KasnerUpToCoord 𝔥 x₀`: near (0,x₀) there is a C¹ change of the space coordinates, with continuous inverse, after which `KasnerNear` holds. `KasnerUpToCoord.of_near`: it contains the case of the given coordinates.

`#print axioms` (command `headlines` in `Censorship/Flrw.lean`), for each headline theorem of this run: `[propext, Classical.choice, Quot.sound]`. No `sorry`, no new axiom, no `native_decide`.

## 4. The resulting statement, with all inputs
**Case A.** *Let q̃ be Kasner exponents with q̃₃ < 0. Let (g̊,k̊) be smooth vacuum data on T³, tr k̊ = −1, independent of x³, g̊₁₃ = g̊₂₃ = k̊₁₃ = k̊₂₃ = 0, with α̊ sufficiently small. Let (0,1]×T³ be the solution of [FRS] Theorem 6.6. Then in every extension with continuous metric no point outside is a limit of points with t → 0.* The extension need not be symmetric. The points need not lie on a causal curve.

| input | status |
|---|---|
| [FRS] Theorem 6.6, Lemmas 2.3, 2.4, equations (2.5), (2.23b) | published; quoted; a hypothesis in Lean |
| Cα̊ < min(1, \|q̃₃\|) | follows from "α̊ sufficiently small" |
| step from an extension manifold to a chart (`TorusChart`) | definition; a human must check it (INDEX 5.7.3, 5.7.7) |
| everything else | proved in Lean |

- *Maximal development.* A chart of an extension of a larger development gives a `TorusChart` with I = (0,1): keep the points with t < 1. So the statement applies to the past of Σ₁ in the maximal development. If [FRS] missed a part of J⁻(Σ₁): REVIEW_KASNER_SCC 3.3.
- *The set of data.* It is nonempty and open, in the H^{N+1}×H^N topology, **in the class of CMC data of this coordinate form**. N and the size are not explicit. For data that are not CMC: Remark 1.5 of [FRS] with REVIEW_KASNER_SCC 3.3 (the CMC slice inherits the symmetry). It is not open in all vacuum data.
- *Backgrounds.* q̃₃ < 0 is one of three arcs of the Kasner circle. It contains (2/3,2/3,−1/3). So this part of KASNER_SCC Theorem 2(b) needs neither Proposition 2 of STRONG_REDUCTION nor the volume criterion.

**Case B.** *q̃₃ > 0:* the same conclusion, conditional in Lean on `KasnerUpToCoord` at each x₀. With Lemma U (1.4, paper, no second reader) the only published input is again [FRS]. Lemma U includes repeated positive exponents.

## 5. Answers to the questions of the task
1. **Is the symmetry used in the Lean argument? Yes, in Case A, and it is essential there.** The shifts in x³ must be isometries. This was not expected: the task expected a theorem that needs only the estimates. Polarization is used only for ω³ = ω₃³dx³; the general theorem needs |dx³|_g → 0 uniformly, so it also applies to a non-polarized symmetry if that bound is known.
2. **The theorem that needs no symmetry** is `no_big_bang_point_torus_coord`. It needs integrable speeds, and local coordinates with one expanding direction and slowly varying cones. It applies to any class for which these are published, and to 3+1 vacuum without symmetry if they were proved.
3. **It does not apply to the main theorem of [FRS] without symmetry.** With a scalar field in 3+1 dimensions the sub-critical exponents are all positive, so there is no expanding direction. In vacuum with D ≥ 10 there is a negative exponent, but the estimates give no function y with |dy|_g → 0; the condition θ⁻∧dθ⁻ = 0 is not implied. The paper results for these classes (KASNER_SCC Theorem 1) use other arguments and are not in Lean.
4. In 3+1 vacuum without symmetry θ⁻∧dθ⁻ ≠ 0 is the obstruction to Kasner-like behavior itself ([FRS], Section 1.7). So a class with estimates of this kind is not expected to be generic there.

**Implication:** the singularity half of strong censorship in the continuous class now has a machine-checked proof, conditional on one published theorem, for a nonempty open set of vacuum data with one symmetry. **Verdict: good for the class, neutral for the conjecture without symmetry.**

**Priority.** No literature search was made in this run. "First machine-checked case" is therefore not claimed. I recall from memory that Sbierski's proof for the exact Schwarzschild solution also uses a symmetry direction of unbounded length; the relation was not checked.

## 6. Not covered
- The expanding direction t → ∞. No statement on completeness was found for this class (SCC_CASES 1.3). So the full statement "inextendible" is not proved.
- Lemma U in Lean. Missing in Mathlib: C¹ dependence of solutions of ordinary differential equations on the initial value. For a scalar equation it can be proved directly; I did not start this.
- A weaker condition for Case B that was not worked out: the argument of Section 2 with approximate isometries. It would need the relative change of the metric only along the expanding direction, bounded by t^{−κ′} with κ′ < κ.
- The proof of [FRS]. That `frsMet` solves the vacuum equations.
- Data that are polarized only in the geometric sense (sheared lattices).
- The slab volume criterion (SCC_CASES Theorem 4) was not formalized. It was not needed.

## 7. Files, build, memory
`/usr/bin/time -l`, `LEAN_NUM_THREADS=2`.

| file | content | largest resident size |
|---|---|---|
| `Flrw/KillingSlice.lean` | `KillingGrowth`, `Stay`, slice estimate, 334 lines | 3.33 GB |
| `Flrw/KillingCapture.lean` | shifts in the chart, no boundary point, 369 lines | 3.45 GB |
| `Flrw/KillingTorus.lean` | torus theorems, `KasnerUpToCoord`, 182 lines | 3.24 GB |
| `Flrw/U1Frame.lean` | `FRSBounds`, theorems for polarized U(1), 314 lines | 3.28 GB |
| `lake build Flrw` | after the last edit | 3.30 GB |
| `lake build Censorship` | "Build completed successfully (18962 jobs)"; "8125 project declarations; axioms used: [propext, Classical.choice, Quot.sound]"; 197 s | 3.74 GB |

The largest process was 3.74 GB. The 4 GB limit was not exceeded. No existing theorem was changed; `Flrw.lean` and `Censorship/Flrw.lean` were extended.
`slice'` and `stay_of_loc` repeat the proofs of `Apex.slice` and `stay_of_speed` with weaker hypotheses. The older versions were left as they are.

Commands: `cd lean && LEAN_NUM_THREADS=2 lake build Flrw`, then `LEAN_NUM_THREADS=2 lake build Censorship`.
