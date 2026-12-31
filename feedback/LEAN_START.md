# Lean formalization of the fourth-order results (2026-12-30, third round)

Code: `lean/Certificates/`. Plan: `lean/PLAN.md`. One author, no second reader.

## 0. Definitions to compare with a printed source

Lean proves that the conclusions follow from these definitions. Lean cannot check that the definitions describe the model. A person must do this comparison once.

**Sources.** The system is formula (2.1) of ANALYTIC.md, and W4_PROOF.md 2.1. ANALYTIC.md 2.2 attributes local existence in this gauge to Christodoulou (1986), marked there as "from memory". Our notes do not contain a printed equation number for the evolution system. So no printed source was checked for lines 1 to 8 below. REDSHIFT.md identifies K along a ray with the blueshift γ of Christodoulou, Annals 149 (1999), equation (2.1), marked there as read.

**0.1 The equations.** Labels 0 ≤ y ≤ v ≤ 1: y is the outgoing cone, v is the ingoing ray. λ = ∂_v r = e^(−K).

| no. | quantity | ANALYTIC.md (2.1) | field of `BondiSolution` in `FromData.lean` |
|---|---|---|---|
| 1 | radius | r = ∫_y^v λ dw | `r_def` |
| 2 | mean field | φ = r⁻¹ ∫_y^v hλ dw | inside `th_def` |
| 3 | θ | θ = h − φ | `th_def` |
| 4 | metric factor | log g = ∫_y^v θ²λ/r dw | the exponential inside `K_y` |
| 5 | blueshift | K_y = e^(−K(y,y)) r⁻² ∫_y^v θ² g λ dw | `K_y`, for y < v |
| 6 | field | h_y = K_y θ | `H_y`, for y < v |
| 7 | data on the first cone | K(0,v) = 0, h(0,v) = h₀(v) | `K_init`, `H_init` |
| 8 | regularity | K, h, ∂_v h continuous up to the boundary of the triangle | `K_cont`, `H_cont`, `hv_cont`, `H_v` |

```lean
structure BondiSolution (h₀ : ℝ → ℝ) (K H hv r th : ℝ → ℝ → ℝ) : Prop where
  K_cont : ContinuousOn (fun p : ℝ × ℝ => K p.1 p.2) {p | 0 ≤ p.1 ∧ p.1 ≤ p.2 ∧ p.2 ≤ 1}
  H_cont : ContinuousOn (fun p : ℝ × ℝ => H p.1 p.2) {p | 0 ≤ p.1 ∧ p.1 ≤ p.2 ∧ p.2 ≤ 1}
  hv_cont : ContinuousOn (fun p : ℝ × ℝ => hv p.1 p.2) {p | 0 ≤ p.1 ∧ p.1 ≤ p.2 ∧ p.2 ≤ 1}
  H_v : ∀ y v, 0 ≤ y → y ≤ v → v ≤ 1 → y < 1 → HasDerivWithinAt (H y) (hv y v) (Icc y 1) v
  K_init : ∀ v ∈ Icc (0 : ℝ) 1, K 0 v = 0
  H_init : ∀ v ∈ Icc (0 : ℝ) 1, H 0 v = h₀ v
  r_def : ∀ y v, r y v = ∫ w in y..v, Real.exp (-K y w)
  th_def : ∀ y v, th y v = H y v - (∫ w in y..v, H y w * Real.exp (-K y w)) / r y v
  K_y : ∀ y v, 0 ≤ y → y < v → v ≤ 1 → HasDerivWithinAt (fun y => K y v)
    (Real.exp (-K y y) / r y v ^ 2 * ∫ w in y..v, th y w ^ 2 *
      Real.exp (∫ z in y..w, th y z ^ 2 * Real.exp (-K y z) / r y z) * Real.exp (-K y w)) (Icc 0 v) y
```

Here `H` is h, `hv` is ∂_v h, and `th` is θ. At y = v Lean uses 0/0 = 0. This value does not enter any integral or equation above.

**0.2 K₂ and W₄.**

| quantity | formula in W4_PROOF.md | Lean |
|---|---|---|
| mean of h on [u,w] | 2.2 | `mean h u w = (∫ t in u..w, h t) / (w - u)` |
| P₀(u) = ∫_u^1 (h − mean)² | Section 1 | `P₀ h u = ∫ t in u..1, (h t - mean h u 1) ^ 2` |
| K₂ = ∫₀¹ P₀(u)(1−u)⁻² du | Section 1 | `K2data h = ∫ u in Ioo 0 1, P₀ h u / (1 - u) ^ 2` |
| W = 1 − e^(−K) at arrival, W = s²W₂ + s⁴W₄ + O(s⁶) | Section 1 | the conclusion of `positivity` (0.4) |

W₄ also has an explicit formula, (2.6) of W4_PROOF.md (`W₄` in `FourthOrder.lean`). **The main theorem does not need it**: its statement contains only the equations, K₂, and the expansion. So lines 1 to 8 and `K2data` are all that must be compared for the main theorem.

**0.3 Derivation of the label system from Bondi coordinates.**

The equations in this paragraph are **quoted from memory** and from the task text. I did not open Christodoulou, Commun. Math. Phys. 105 (1986) 337. A reader must compare B1 to B4 with the paper. The steps after them are a complete argument on paper. They are not formalized in Lean.

Printed system (units in which the factor 4π is absorbed; u is proper time at the center; r is the area radius; h̄ is the field φ):
- B1: h = ∂_r(r h̄), so h̄ = (1/r)∫₀^r h dr′.
- B2: g = exp ∫₀^r (h − h̄)² dr′/r′, with g = 1 at the center.
- B3: ḡ = (1/r)∫₀^r g dr′.
- B4: D h = (g − ḡ)(h − h̄)/(2r), D = ∂_u − (ḡ/2)∂_r. D is the derivative along ingoing light rays.

Put θ = h − h̄.
1. *Label v.* The ingoing ray with initial radius v satisfies ∂_u r(u,v) = −ḡ/2, r(0,v) = v. Then D is ∂_u at fixed v. Put λ = ∂_v r and K = −log λ. At u = 0: λ = 1, so K(0,v) = 0 (line 7 of 0.1).
2. *Rate of K.* From B3, ∂_r ḡ = (g − ḡ)/r. Differentiate the ray equation in v: ∂_u λ = −½ (∂_r ḡ) λ. So ∂_u K = (g − ḡ)/(2r). With B4: ∂_u h = (∂_u K) θ at fixed v (line 6).
3. *Integral form.* By parts, g − ḡ = (1/r)∫₀^r r′ ∂_r g dr′. From B2, r′ ∂_r g = g θ². So ∂_u K = (1/(2r²)) ∫₀^r θ² g dr′.
4. *Label y.* The cone u gets the label y of the ray that arrives at the center at that time: r(u(y), y) = 0. Differentiate in y: −½ ḡ(center) u′ + λ(y,y) = 0. At the center g = ḡ = 1. So u′(y) = 2λ(y,y) = 2e^(−K(y,y)).
5. *Result.* On the cone y the radius is r = ∫_y^v λ dw (line 1), and dr′ = λ dw. So φ = r⁻¹∫_y^v hλ dw (line 2), log g = ∫_y^v θ²λ/r dw (line 4), and K_y = u′ ∂_u K = e^(−K(y,y)) r⁻² ∫_y^v θ² g λ dw (line 5). h_y = K_y θ (line 6). ∎
- Also ∂_y r = −½ ḡ u′ = −e^(−K(y,y)) ḡ. This is the measure on the ray in the definition of `TR` (`RayMean.lean`).
- The ray v = 1 is a normalization of the length unit.

**0.4 The main theorem, as Lean text** (`Main.lean`).

```lean
/-- Amplitudes covered. -/
noncomputable def eps (L : ℝ) : ℝ := 1 / (400000 * (L + 1))

theorem solution_exists_unique (hh : ContDiff ℝ 1 h) (D : Data h L) {s : ℝ} (hs : |s| < eps L) :
    ∃ K H hv r th, BondiSolution (fun v => s * h v) K H hv r th ∧
      ∀ K' H' hv' r' th', BondiSolution (fun v => s * h v) K' H' hv' r' th' →
        ∀ y v, 0 ≤ y → y ≤ v → v ≤ 1 → K' y v = K y v ∧ H' y v = H y v

theorem positivity (hh : ContDiff ℝ 1 h) (D : Data h L) :
    ∃ K H hv r th : ℝ → ℝ → ℝ → ℝ,
      (∀ s, |s| < eps L → BondiSolution (fun v => s * h v) (K s) (H s) (hv s) (r s) (th s)) ∧
      ∃ W, 3 / 20 * K2data h ^ 2 ≤ W ∧
        (fun s => 1 - Real.exp (-K s 1 1) - (s ^ 2 * K2data h + s ^ 4 * W)) =O[𝓝 0] fun s => s ^ 6
```

`Data h L` means: h is continuous, and |h(s) − h(t)| ≤ L|s − t| on [0,1]. Every C¹ function has such an L (`Data.of_contDiff`).

In words: let h be C¹ with Lipschitz constant L on [0,1]. For |s| < 1/(400000(L+1)) there is exactly one regular solution with data s·h on the whole triangle. For these solutions 1 − e^(−K(1,1)) = s²K₂ + s⁴W + O(s⁶) with W ≥ (3/20)K₂².

## 1. Result of the third round

- 1.1 **The main theorem has no hypothesis except "h is C¹" and the explicit smallness of s.** Existence and uniqueness are proved in Lean.
- 1.2 **Theorem C is a theorem on solutions** (`two_fields`). For the data s·(αf, βg) of two independent fields, the coefficient of s⁴α²β² is E₁(f,g), and E₁ ≥ (1/30)K₂(f)K₂(g).
- 1.3 **RAYMEAN.md Theorem 1 holds for solutions**, one field (`raymean_solutions`) and two fields with the bound 31/30 (`raymean_two_solutions`). One hypothesis remains: K(1,1) is a real-analytic function of s at s = 0. This is ANALYTIC.md Theorem 1. It is necessary here because the statement contains ∂_s K, and an O(s⁶) bound does not permit differentiation.
- 1.4 **SQRTS.md Theorem 1 (interior labels).** **Proved on one cone, not finished.** `PhiC_nonneg` (`CutCone.lean`, built) proves Φ(a) ≥ 0 for every cone and every cut: the identity (inner part plus outer part), the bounds of SQRTS.md 3.5 (`CutOuter.lean`), and the use of the three certificates. The last step is the sum over the cones and the link to solutions. It is written in `Certificates/drafts/Interior.lean.txt`, but **it was never compiled**. Do not treat it as proved.

**Plain meaning.** For weak waves the solutions exist, and the first nonlinear correction makes the light more blueshifted. This is now a complete machine-checked proof from the equations in 0.1. What a person must still check is that 0.1 is the right system. Strong waves and censorship are not touched.

## 2. What is proved

| no. | Lean name | file | plain statement |
|---|---|---|---|
| 2.1 | `solution_exists_unique` | `Main` | existence and uniqueness, one field, |s| < 1/(400000(L+1)) |
| 2.2 | `system_exists`, `system_unique` | `Existence` | the same for N fields, |s| < 1/(200000(N+1)(L+1)) |
| 2.3 | `positivity` | `Main` | 0.4 |
| 2.4 | `above_quadratic` | `Main` | if K₂ > 0, then 1 − e^(−K) > s²K₂ + (1/10)(s²K₂)² for small s ≠ 0 |
| 2.5 | `two_fields` | `Main` | expansion for data (αf, βg), E₁ is the α²β² coefficient, E₁ ≥ (1/30)K₂(f)K₂(g) |
| 2.6 | `raymean_solutions` | `RayMean` | ½κ − K − T = s⁴A + O(s⁶), A ≥ (13/20)K₂² + (157/519)∫E² (analyticity as hypothesis) |
| 2.7 | `raymean_two_solutions` | `RayMean` | the α²β² part of the same coefficient is ≥ (31/30)K₂(f)K₂(g) (same hypothesis) |
| 2.8 | `expansion_system`, `expansion_T` | `Target`, `RayMean` | expansions of K and T for N fields |
| 2.9 | `reduction`, `reduction₂` | `Reduction` | the coefficients from the equations equal the functionals W₄ and E₁ |
| 2.10 | `BondiSystem.good` | `SmallData` | bounds of the solution, derived from the equations |
| 2.11 | `theorem_B`, `raymean_theorem_1`, `TwoField.theorem_C`, `TwoField.raymean_two_fields`, `onecone_lemma_1` | several | the statements on functionals (rounds 1 and 2) |
| 2.12 | `OneField.algebra`, `OneCone.algebra`, `TwoField.algebra`, `Cut.*`, `Small.*` | several | the finite certificates |

- 2.13 *Definition for several fields.* `BondiSystem` in `SmallData.lean` is 0.1 with θ² replaced by Σθ_i², and one equation 6 for each field. For one field Lean proves that it is the same as `BondiSolution` (`BondiSolution.system`, `BondiSystem.solution`).
- 2.14 *Method for existence.* The integrated equations define a map on pairs (K, h_i) with |K| ≤ 1 and h_i Lipschitz. This map halves distances. The fixed point is C¹ in the label v because e^(−K)h_i has an explicit integral formula.

## 3. What is not proved

- 3.1 Analytic dependence on s (hypothesis of 2.6 and 2.7).
- 3.2 The derivation in 0.3 is on paper only.
- 3.3 ONECONE.md Theorem 1, except its Lemma 1, the two forms of Lemma 2, and the final arithmetic.
- 3.4 The extension of the functional to h ∈ L² with K₂ < ∞.
- 3.5 SQRTS.md Theorem 1: the draft of 1.4. It covers the last ray v = 1 and all cones 0 < Y < 1. General rays 0 < y < v < 1 need one more scaling argument (h(v) → h(cv)), which is not written.

## 4. Cost

- 4.1 Round 3 added about 3,600 lines net and rewrote about 1,000.

## 5. Files and build

- Read first: `Main.lean`, `RayMean.lean` (last two theorems), and the definitions in `FromData.lean`.
- Total: about 12,600 lines without the drafts, of which 2,850 are generated (`OneField`, `OneCone`, `TwoFieldData`, `Cut`; generators in `gen/`).
- Build: `cd lean && LEAN_NUM_THREADS=2 lake build Certificates`. One build of mine at a time.
- The older folders `KerrW1s/`, `KSelfSimilar/`, `Reduction/`, and `SinghZheng/` contain no `sorry`, `axiom`, or `native_decide`. I did not rebuild three of them.
- Lean 4.38.0-rc2, Mathlib commit 3b6ff0bc (2026-12-27).

## 6. Build output

- 6.1 Last full build (13:36, 2026-12-30): `Build completed successfully (18533 jobs).` No `sorry` warning. The audit file printed `[propext, Classical.choice, Quot.sound]` for each of these theorems: solution_exists_unique, positivity, above_quadratic, two_fields, system_exists, system_unique, raymean_solutions, raymean_two_solutions, BondiSystem.good, expansion, expansion_system, fourth_order_positivity, flat_solution, reduction, reduction₂, cone_swap, Profile.by_parts, W₄_eq, theorem_B, theorem_B_data, raymean_theorem_1, onecone_lemma_1, TwoField.one_cone_two_fields, TwoField.theorem_C, TwoField.raymean_two_fields, OneField.algebra, OneField.one_cone, OneCone.algebra, OneCone.one_cone, TwoField.algebra, Cut.inner, Cut.outer_pos, Cut.outer_neg, Small.lemma2_first, Small.lemma2_second, Small.final_arithmetic.
- 6.2 After that build I split one theorem in `ConeSwap.lean` (statement of `cone_swap` unchanged) and added `CutOuter.lean` and `CutCone.lean`. `ConeSwap`, `Reduction`, `CutOuter`, and `CutCone` were built after the change: `Build completed successfully (18510 jobs).`
- 6.3 **Not rebuilt after the change:** `Target`, `Main`, `RayMean`, and `Audit`. Their text is the text of 6.1. I expect no error, but the folder must be built once more. `CutCone` and `CutOuter` are not yet in `Audit.lean`, so their axioms were not printed. They contain no `sorry`, and their builds gave no `sorry` warning.
- 6.4 To finish 1.4: copy `drafts/Reduction_split.lean.txt` over `Reduction.lean`, copy `drafts/Interior.lean.txt` to `Interior.lean`, and build `Certificates.Interior`. The draft calls the main theorem file but no unproved statement.
- 6.5 My build files use about 170 MB.
