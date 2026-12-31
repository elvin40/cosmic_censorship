# Lean plan for the cosmic censorship campaign (2026-12-30)

Lean 4.38.0-rc2, Mathlib commit 3b6ff0bc. New code: `lean/Certificates/`. Results of the first session: `feedback/LEAN_START.md`.

**How to read the estimates.** Size is in lines of Lean. "Session" means one agent session of about one hour and 2,500 to 3,900 lines, as in the first two rounds. The estimates hold only for proofs that are complete on paper.

**Rule for the reader who does not check the mathematics.** Lean checks that a conclusion follows from the written hypotheses. Lean does not check that the definitions describe gravity. For each target, a human must accept (i) the definitions and (ii) the hypotheses. Section 4 lists both.

---

## 1. Status of the first chain: W₄ ≥ (3/20) K₂²

**Complete (third round).** `positivity` in `Certificates/Main.lean`: the only hypotheses are that h is C¹ and that s is small, with an explicit bound. Details: `feedback/LEAN_START.md`.

| step | content | Lean name | status |
|---|---|---|---|
| 1.1 | finite certificate | `OneField.algebra` | proved |
| 1.2 | one-cone inequality | `OneField.one_cone` | proved |
| 1.3 | integration by parts, exchange of cones | `Profile.by_parts`, `W₄_eq` | proved |
| 1.4 | formula (2.1) equals formula (2.6) | `reduction` | proved |
| 1.5 | a priori bounds and expansion of the solution | `BondiSolution.good`, `expansion` | proved |
| 1.6 | existence and uniqueness of solutions for small s | `solution_exists_unique` | proved |

---

## 2. Target theorems in order (spherical model)

| no. | target | depends on | Mathlib coverage | estimate |
|---|---|---|---|---|
| 2.1 | Theorem B for the functional | – | complete | **done** |
| 2.2 | Two fields, one cone: Φ₂ ≥ (1/30)(E_f𝒦_h + E_h𝒦_f) | – | complete | **done** (`one_cone_two_fields`) |
| 2.3 | Two fields, sum over cones: E₁ ≥ (1/30) K₂(f)K₂(h), and the bound 31/30 of RAYMEAN.md | 2.2 | complete | **done** for the explicit functional (`theorem_C`, `raymean_two_fields`) |
| 2.4 | Interior labels (SQRTS.md Theorem 1) | one-cone positivity is proved (`PhiC_nonneg`); the sum over cones is a draft that was never compiled (`Certificates/drafts/`) | complete | compile and repair the draft; then a scaling argument for general rays, about 80 lines |
| 2.5 | ONECONE.md Theorem 1 (A ≤ 0.0165) | `OneCone.one_cone`, `Small.*` (done); Lemmas 2 to 4 there; ALLORDER.md 3.2 to 3.4 | complete | 1,000 lines, 1 to 2 sessions |
| 2.6 | Formula (2.1) = (2.6) | – | complete | **done** (`reduction`) |
| 2.7 | Small data: existence and uniqueness | – | complete | **done** (`system_exists`, `system_unique`) |
| 2.7.1 | Analytic dependence on s for small data (removes the hypothesis of `raymean_solutions`) | the same contraction for complex-valued fields, holomorphic in s | complete | about 1,000 lines |
| 2.7.2 | Continuation and analytic dependence for large data (ANALYTIC.md Theorem 1) | 2.7.1 and an implicit function argument | partial | 1,500 to 2,500 lines |
| 2.8 | Weak-field formula and `expansion` to O(s⁶) | existence of the solutions as hypothesis | complete | **done** (`expansion`, `o_rate6` at all labels) |
| 2.8.1 | The same expansion for several fields; E₁ is the α²β² coefficient of W | – | complete | **done** (`two_fields`) |
| 2.8.2 | RAYMEAN.md Theorem 1 for solutions | analyticity in s as hypothesis | complete | **done** (`raymean_solutions`, `raymean_two_solutions`) |
| 2.9 | Candidate ordering inequality (E) at arrival: (1 − e^{−K})/s² nondecreasing | **no proof exists on paper** | – | not possible now |
| 2.10 | Countability on each line (SHARP2.md Theorem 1) | hypotheses (X), (E_c) in abstract form | complete: countable sets, separability of C(I) | 300 to 500 lines, under 1 session |
| 2.11 | Random data, all laws (SMOOTHNOISE.md Theorem B) | 2.10; Fubini; measurability of the bad set | mostly complete | 300 lines, under 1 session, if measurability is a hypothesis |
| 2.12 | Random data, one Gaussian law (SMOOTHNOISE.md Theorem A; WCC.md Theorem 3) | 2.10; Gaussian measures on Banach spaces, equivalence under shifts (Cameron–Martin) | partial: Gaussian measures and processes, Fernique. No search was made for Cameron–Martin. "Shy" sets: not found | 1,000 to 2,000 lines, 2 to 3 sessions |

**Order recommended.** Build and repair the draft of 2.4, then 2.7.1.

### 2.a Statement sketches

- 2.3: `∀ f h, Admissible f → Admissible h → 1/30 * K₂ f * K₂ h ≤ E₁ f h`.
- 2.4: `∀ g, Admissible g → 1 < A → 1/2 * ∫ a in 1..A, E (cone g a)^2 ≤ W₄cut g A`.
- 2.7: `∀ h₀ : C¹[0,1], solution exists on [0,1] → ∃ δ > 0, s ↦ K_s is real-analytic near s = 1 as a map to C¹(triangle)`.
- 2.10, abstract form that needs no geometry:
  `v : ℝ → ℝ` (label of the first singular ray) and `Kc : ℝ → ℝ → ℝ` (label, amplitude), with
  (X) `Kc · s` is unbounded below `v s`, and
  (E_c) `(1 − exp (−Kc y s))/s²` is nondecreasing in s while `y < v s`.
  Conclusion: the set of `s` whose `Kc` is asymptotic to a non-monotone echoing profile with given ρ, β is countable.
- 2.11: `∀ μ : probability measure on data, {a | μ (bad set − scaled) > 0}` is countable.

### 2.b Results of others: hypotheses, never `axiom`

Each one becomes a named hypothesis (`structure` or `Prop`), so `#print axioms` stays clean and the reader sees the input in the theorem.

| input | source | form in Lean |
|---|---|---|
| extension theorem, uniform bound on the triangle | arXiv:2610.20469 (preprint) | hypothesis (X) of 2.10 |
| extension theorem, last cone only | arXiv:2612.33501 (preprint) | second form of (X) |
| trapped surface criterion | Christodoulou 1991 | `Prop` on mass and radius on two cones |
| completeness of future null infinity from one trapped surface | Dafermos | `Prop` on the maximal development |

The last two need a definition of the maximal development and of null infinity. In the spherical model these are statements on functions of two variables, so they can be written without manifolds. Estimate for the definitions: 300 to 600 lines.

---

## 3. INTERIOR.md

### 3.1 Theorem 1, the inequality j > 0: feasible

- 3.1.1 *Finite statement.* The data file `rigor/ref/RefA.dat` gives j as a finite sum of terms D_mn·exp(imτ/2)·cos(nθ), 1,027 nonzero coefficients. I computed the size of the tail: the 100 largest coefficients leave an error of at most 2.7·10⁻⁵ in j, the 50 largest leave 8.7·10⁻⁴. The margin is about 0.1 (NUMERICAL, double precision).
- 3.1.2 *Method.* Keep 100 coefficients as rational numbers. Bound the rest by the sum of absolute values. Evaluate on a rational grid with rational approximations of sine and cosine, and use a Lipschitz bound between grid points. The margin permits a grid near 100 × 200. That is about 2 million rational multiplications in the kernel. The two-field certificate of the first session has about 75,000 terms in its largest check, and Lean needed 2 minutes for that file. So the check must be split into about 20 files. No `native_decide` is necessary.
- 3.1.3 *Mathlib.* There is no general interval arithmetic in Mathlib. It is not needed for this method. Bounds for sine and cosine by Taylor polynomials exist.
- 3.1.4 *What Lean would prove.* "j > 0 for every function within the stated distance of the data file." The step "the exact solution is within that distance" is the theorem of Reiterer and Trubowitz (computer-assisted). It stays a hypothesis.
- 3.1.5 Estimate: 500 to 800 lines plus data, 1 to 2 sessions.
- 3.1.6 *From j > 0 to "no trapped null geodesics".* The lemma of INTERIOR.md 3.1 is elementary for the conformal metric −dT² + dX² + R²dσ². It can be written as a statement on solutions of two ordinary differential equations, without Lorentzian geometry. Estimate: 400 lines, 1 session. INTERIOR.md is under review, so nothing was started.

### 3.2 Theorems 2 and 3: not feasible now

| missing object | state in this Mathlib | cost |
|---|---|---|
| Lorentzian metrics, causal structure | absent (no file contains "Lorentz"); Riemannian metrics, covariant derivatives, and the Levi-Civita connection exist | large |
| Einstein–scalar system, wave gauge, constraints | absent | large; in fixed coordinates it is a finite system of equations and can be written |
| Sobolev spaces on a ball, traces, products, extension | three files on Sobolev topics; H^k on a bounded domain with these theorems was not found | very large |
| quasilinear wave equations, energy estimates | absent | very large |
| period map S and its spectrum | compact operators, spectral radius, and part of the Fredholm theory exist; I found no essential spectral radius | medium, after the rows above |
| microlocal defect measures | absent | very large |

- 3.2.1 Theorems 2 and 3 depend on theory that Mathlib does not have. I give no session count. The referee report calls Theorem 3 "proof outlined". Lean work must wait for a complete text.
- 3.2.2 *Useful small part.* The abstract end of the proof can be separated. "A bounded operator with essential spectral radius below ρ has finitely many eigenvalues outside radius ρ", and "a discrete-time map with a hyperbolic splitting has a finite-codimension stable set". Both are statements on Banach spaces. Estimate: 1,000 to 2,000 lines.
- 3.2.3 Hypothesis (M) of the first version is false (REVIEW_INTERIOR.md). Do not formalize Theorem 4 before the repair.

---

## 4. What a human must accept

- 4.1 *Definitions.* `Cone.lean`: J, B, N, S₀, S₁, P, E, 𝒦, `rate`, `Phi`. `ByParts.lean`: `source`. `FourthOrder.lean`: K₂, W₄. `FromData.lean`: P₀, `K2data`, `toG`, `BondiSolution`, `K₄`.
- 4.2 For the main theorem only `BondiSolution` and `K2data` must be compared. The formulas for K₄ and W₄ are now intermediate steps, connected by proofs.
- 4.3 *The equations.* `BondiSolution` is a transcription of ANALYTIC.md (2.1). A person who knows the model should compare it once with a printed source.

## 5. Rules for further Lean work

- 5.1 No `axiom`. No `native_decide`. No `sorry` is left in `Certificates/`.
- 5.2 Generated files come from `Certificates/gen/*.py`. Do not edit them by hand.
- 5.3 Kernel checks use `decide +kernel` on rational numbers. This adds no axiom.
- 5.4 In generated derivative proofs, a mismatch of brackets makes Lean run without end. Write each monomial as `c * (x * y * z)`.
- 5.5 `lake build Certificates` with `LEAN_NUM_THREADS=2`. A full build of the folder from zero takes a few minutes. Each file is saved after it is built.
