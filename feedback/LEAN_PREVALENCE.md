# Lean formalization of the "almost every perturbation" arguments (2026-12-30)

Files: `lean/Prevalence/` (root `lean/Prevalence.lean`), one `[[lean_lib]]` entry `Prevalence` in `lean/lakefile.toml`. Lean v4.38.0-rc2 with Mathlib. No `sorry`, no `native_decide`, no new axioms. The PDE facts are hypotheses. Nothing here checks them.

## 0. Verdict

0.1 I found no error in the measure-theoretic core of NEXT_INTERIOR Theorem A, SMOOTHNOISE Theorem A, or SMOOTHNOISE Proposition 2. I found two small slips (4.1, 4.2).

0.2 The Gaussian statement is proved in infinite dimensions. No named hypothesis for Cameron-Martin theory is needed. The result is stronger than the task asked (4.3).

Plain meaning: the probability arguments are sound. The risk in both theorems is in the PDE inputs, not in the step "lines are thin, so random data miss the set".

## 1. Statements

### 1.1 Probe lemma and local version (`Probe.lean`)

X is a second countable real topological vector space with its Borel σ-algebra. This covers separable Banach spaces and C^∞.

| name | statement |
|---|---|
| `null_of_condLaw` | the noise is z(w) + T·Y, and κ(w) is the law of T given w. If κ(w){t : z(w)+tY ∈ A} = 0 for a.e. w, then the law of the noise gives A measure 0 |
| `null_of_countable_lines`, `null_of_null_lines` | T independent of Z. Countable sections and atomless T, or Lebesgue-null sections and absolutely continuous T |
| `IsShy` | A is Borel and there is a Borel probability measure ν with ν(A shifted by x) = 0 for all x |
| `isShy_of_null_lines` | Lebesgue-null sections imply shy. The probe is T·Y with T uniform on [0,1] |
| `interior_eq_empty_of_null_lines` | Lebesgue-null sections imply empty interior. Closedness is not used |
| `closed_once` | closed and at most one point on each line in direction Y imply nowhere dense and shy |
| `chart_closed_shy` | U and S closed, Ψ continuous on U, and at most one p with Ψ(z+pY) ∈ S and z+pY ∈ U. Then U ∩ Ψ⁻¹S is closed, nowhere dense, and shy |
| `chart_random` | under the same line condition and atomless conditional laws: almost surely, x ∈ U implies Ψ(x) ∉ S |

The local version needs the line condition only for pairs of points in U. This is how REVIEW item 4 reads Theorem A. "Shy" is then a property of the set of chart points z. It is not a statement about the constraint manifold.

### 1.2 Counterexamples (`Examples.lean`)

| name | content |
|---|---|
| `parabola_counterexample` | A = {y = f²} is closed and shy. The law of (f, f²), f uniform, has an atomless Y-component and gives A measure 1 |
| `gaussian_diagonal_counterexample` | A = the diagonal. The law of (g, g), g standard normal, has a Gaussian Y-component and gives A measure 1 |

The first one records that the hypothesis "atomless **conditional** law" is needed.

### 1.3 Gaussian measures (`Gaussian.lean`)

μ is any Gaussian measure on a separable Banach space. `CMPair μ Y f` says: f is an L² limit of continuous linear functionals L_n, and cov(L, f) = L Y for all functionals L. This is the definition of a Cameron-Martin vector Y with its Paley-Wiener variable f.

| name | statement |
|---|---|
| `CMPair.split` | Y ≠ 0: μ is the law of W + T·Y, with T real, Gaussian with nonzero variance, and independent of W |
| `CMPair.translate_null` | if every section {t : x+tY ∈ A} is Lebesgue-null, then μ gives measure 0 to **every** translate of A |
| `CMPair.quasiInvariant` | the law of x+Y is absolutely continuous with respect to μ (Cameron-Martin theorem, one direction) |
| `CMPair.chart_null` | the chart version of REVIEW 5.3 |
| `cmPair_dual` | every functional L₀ gives a pair, with Y = the covariance of L₀ with x. So the hypothesis is not empty |

### 1.4 SMOOTHNOISE Theorems A and B (`SmoothNoise.lean`)

Ω is the path space on [0,∞), μ is the law of Z, E(r) is 𝓔_r, D_l z = z(l·), and p = n+½. The structure `SmoothNoise Ω μ E D p R` has these fields.

| field | content | source in SMOOTHNOISE.md | checked here? |
|---|---|---|---|
| `R_nonneg`, `p_pos` | R ≥ 0, p > 0 | 4.1 | – |
| `borel` | E(R) is measurable | Lemma 2 (a) | no |
| `mono` | E(R) ⊆ E(lR) for l ≥ 1 | Lemma 2 (c) | no |
| `dil` | D_l z ∈ E(R) iff z ∈ E(lR) | Lemma 2 (b) | no |
| `D_meas`, `D_smul` | D_l is measurable and commutes with the amplitude | 4.1 | – |
| `amp` | for a.e. sample z, {s > 0 : sz ∈ E(R)} is Lebesgue-null | Lemma 1 and 4.3.3 | type (ii): `fast_growth_null`. Type (i): `Countable1.countable_of_echoing`. Type (iii): `Countable1.entropy_bound`. Not glued to E |
| `equiv` | law of D_l Z ≪ law of l^p Z | Step 4 | reduced by `step4` |

| name | statement |
|---|---|
| `SmoothNoise.null` | μ{z : az ∈ E(R)} = 0 for every a > 0 (Steps 2, 3, 5) |
| `SmoothNoise.shifted` | with γ = the law of the restriction to [0,R] Gaussian, and h₀ a Cameron-Martin vector of γ: μ{z : h₀ + a·res z ∈ A} = 0 (Step 1, from 1.3) |
| `step4` | Z = P+W, P and W independent, D and c additive, law(DP) ≪ law(cP), law(DW) = law(cW). Then law(DZ) ≪ law(cZ) |
| `gaussian_pi_equiv` | two products of centered Gaussians with nonzero variances are absolutely continuous |
| `ae_amplitude` | Theorem B: the set of a > 0 with P(aX ∈ A) > 0 is Lebesgue-null |
| `countable_amplitude` | Theorem B for type (i): the set of a with P(aX ∈ A) > 0 is countable |
| `fast_growth_null` | Lemma 1 (ii), from the structure `Countable1.Line` ((X) and (E_c)) |
| `null_of_resample`, `null_of_eventually` | WCC Theorem 3, the conditional independence identity of Step 3 and the Fatou argument of Step 5, in abstract form |

### 1.5 SMOOTHNOISE Proposition 2 (`NotShy.lean`)

`not_shy_line_once`: for every separable Banach space V there is a closed set A in c₀(ℕ×ℕ) × V that is not shy, does not contain 0, and meets each line through 0 at most once. The proof in the text is correct as written.

## 2. What is not formalized

| item | missing |
|---|---|
| Cameron-Martin space of γ_n = H^{n+1}(0,R) | the process Z = P + ∫(v−s)ⁿ/n! dB as a Gaussian measure on Cⁿ. I did not build Brownian motion integrals in Cⁿ |
| law(W(λ·)) = law(λ^p W) | same reason. It is the input `lawW` of `step4` |
| Proposition 2 in Cⁿ itself | Sobczyk's theorem, or a direct complemented copy of c₀ in C[0,1]. Mathlib has no Sobczyk theorem as far as I searched |
| WCC Theorem 3 | strong Markov property at the stopping time V, the scaling limit, and the trapping inequality |
| Theorem C (shy by (D′)) | not in the task. It needs "a countable union of shy sets is shy", which I did not prove |
| PDE inputs | (X), (E_c), Lemma 2, (Y), the estimates (3.1) and (3.2) of NEXT_INTERIOR |

Mathlib has Gaussian measures, Fernique, and independence of uncorrelated jointly Gaussian variables. It has no Cameron-Martin space or theorem that I found (text search for the name). Section 1.3 gets what is needed from independence.

I did not check that the `SmoothNoise` fields hold together for a nontrivial E. E = ∅ satisfies the set fields.

## 3. Build and axioms

```
⚠ [18486/18492] Built Prevalence.Gaussian (8.2s)
⚠ [18488/18492] Built Prevalence.SmoothNoise (10s)
✔ [18490/18492] Built Prevalence (5.4s)
Build completed successfully (18492 jobs).
```

`Probe`, `Examples`, and `NotShy` built in an earlier run of the same session and did not change after it. The warnings are style warnings (unused section variables, deprecated names, "consider adding module").

`#print axioms` gives `[propext, Classical.choice, Quot.sound]` for each of: `null_of_condLaw`, `null_of_countable_lines`, `isShy_of_null_lines`, `closed_once`, `chart_closed_shy`, `chart_random`, `parabola_counterexample`, `gaussian_diagonal_counterexample`, `CMPair.split`, `CMPair.translate_null`, `CMPair.quasiInvariant`, `CMPair.chart_null`, `cmPair_dual`, `ae_amplitude`, `countable_amplitude`, `SmoothNoise.null`, `SmoothNoise.shifted`, `step4`, `gaussian_pi_equiv`, `fast_growth_null`, `null_of_resample`, `null_of_eventually`, `not_shy_line_once`.

## 4. Findings

4.1 **SMOOTHNOISE 4.2, Step 5: wrong interval.** "So S contains [1,∞)" must be "S contains [a,∞)", because S contains λ^p a for λ ≥ 1. The contradiction stays.

4.2 **SMOOTHNOISE Lemma 1 (ii): negative ray label.** The proof takes y = V−2δ. This is negative if V < 2δ, and then (E_c) and the growth bound are not available. Repair: split also by V ≥ 1/m (countably many pieces). Lean does this.

4.3 **Gaussian noise: stronger statement.** If the lines in a Cameron-Martin direction Y are thin, then μ gives measure 0 to every translate of the set, for all shifts and not only Cameron-Martin shifts. The reason is that the line hypothesis holds for every base point. So the set is shy with probe μ. Full support is not needed.

4.4 **Gaussian noise: the direction matters.** "Noise with a nonzero component along Y" is not enough, also for Gaussian noise, if one knows only that lines in direction Y meet the set once (`gaussian_diagonal_counterexample`). REVIEW 5.3 is correct because it first proves the line property in the covariance direction V. That needs estimate (1.1) with the constant O(ε). NEXT_INTERIOR (3.2), with constant 1, does not give it (REVIEW 5.4 says this). So any short summary "Gaussian noise with a component along Y" must cite (1.1), not Theorem A (i).

4.5 **Theorem B for type (i) does not need Lusin-Novikov.** If uncountably many a had positive probability, that Borel set of amplitudes would carry an atomless measure. Fubini then gives a contradiction. This is shorter than the text.

4.6 **Step 4 needs one direction only.** law(Z(λ·)) ≪ law(λ^p Z) is sufficient.

4.7 **WCC 3.5, shy in C^{j,β}.** The Hölder space is not separable. My `IsShy` and lemmas assume a second countable space. The text's argument needs the remark that the noise lives in a separable subspace (the little Hölder space). I expect this is true; I did not prove it.

## 5. Cost figures

| file | lines | build rounds until clean |
|---|---|---|
| `Prevalence.lean` | 5 | – |
| `Prevalence/Probe.lean` | 116 | 3 |
| `Prevalence/Examples.lean` | 59 | 2 |
| `Prevalence/Gaussian.lean` | 241 | about 8 |
| `Prevalence/SmoothNoise.lean` | 359 | 4 |
| `Prevalence/NotShy.lean` | 376 | 2 |

The fixes were renamed Mathlib names (`NoAtoms` now means something else; the right class is `NullSingletonClass`), argument forms, and two elaboration timeouts. No proof needed a new mathematical approach.

