# Lean formalization of the countability theorem (SHARP2 Theorem 1) and of NOLIMIT Theorem 2 (2026-12-30)

Files: `lean/Countable/` (root `lean/Countable.lean`), one `[[lean_lib]]` entry `Countable` in `lean/lakefile.toml`. Lean v4.38.0-rc2 with Mathlib. No `sorry`, no `native_decide`, no new axioms. The PDE facts are hypotheses. Nothing here checks them.

## 1. Results

1.1 **SHARP2 Theorem 1 is proved in Lean** (`countable_of_echoing`, `countable_of_countably_many_pairs`). The informal proof needs one repair (3.1). It needs no new hypothesis for this theorem.

1.2 **Lemma 1 of SHARP2 overclaims.** Right continuity of v_* does not follow from (X) and (E_c). Lean has a counterexample (`not_right_continuous`). Theorem 1 does not use right continuity.

1.3 **NOLIMIT Theorem 2 is proved in Lean, except the two steps that use topological entropy and compactness** (`entropy_bound`). Their consequences are hypotheses.

1.4 **A variant of the sharpness example is proved in Lean** (`sharp_line`, `sharp_nonneg`, `sharp_uncountable`, `sharp_nonmonotone`).

Plain meaning: if the singularity repeats a fixed up-and-down pattern, only countably many amplitudes on a line can produce it. If the pattern is irregular, an interval of amplitudes is possible as far as these hypotheses go.

## 2. Statement and hypotheses of Theorem 1

`S` is the set of amplitudes, `V s` is v_*(s), `K y s` is K_c(y; s), and `k s` is the profile of `s`.

```lean
theorem countable_of_echoing (h : Line S V K) (he : Echoing S V K ρ β k)
    (hρ : 0 < ρ) (hρ1 : ρ < 1) (hβ : 0 < β) : S.Countable
```

| field | content | source |
|---|---|---|
| `Line.s_pos` | s > 0 | SHARP2 2.2, lines s·h |
| `Line.V_pos` | v_*(s) > 0 | cone labels |
| `Line.blowup` | K_c(y; s) is unbounded for y < v_*(s) | (X) |
| `Line.order` | (1 − e^{−K_c})/s² is nondecreasing in s while the ray arrives | (E_c) |
| `Echoing.cont` | the profile is continuous | weaker than C¹ (REVIEW_SIX 2.1.3) |
| `Echoing.period` | k(ρη) = k(η) + β log(1/ρ), same ρ and β on S | (3.1) |
| `Echoing.nonmono` | k(η₁) < k(η₂) for some η₁ < η₂ | 3.1, non-monotone |
| `Echoing.asym` | K_c(v_*(s) − η; s) − k_s(η) → 0 | referee condition: constant and phase converge |

`hypotheses_nonvacuous` shows that the two structures can hold together (one amplitude).

## 3. Findings on SHARP2

3.1 **Gap in Step 2: the sign of K_c.** The text says "(E_c) gives K_c(y;s) ≤ K_c(y;s′)". This follows only if K_c(y;s) ≥ 0. If K_c < 0, then 1 − e^{−K_c} < 0, and division by the larger s′² gives no order. Repair used in Lean: choose n so large that k_s(η₀) + nβ log(1/ρ) − c/2 ≥ 0. NOLIMIT 4.3 Step 4 has the same gap. Part (i) of NOLIMIT Theorem 2 has no growth assumption, so there I added the hypothesis K_c ≥ 0. I expect it to hold in the model (λ ≤ 1), but I did not check that.

3.2 **Right continuity (Lemma 1).** Counterexample: K_c(y;s) = −log(1 − (y/V(s))²), with V(s) = 1/s for s ≤ 1 and 1/(2s) for s > 1. It satisfies (X) and (E_c) for all s > 0, and V jumps at s = 1. The proof in the text uses "rays also arrive for s near s₀". This is a stability input. It is not (X) or (E_c). The PDE probably gives it, but it must be listed. SHARP2 Theorem 3 (5.3) uses right continuity. I did not search Sections 8 to 12 for other uses.

3.3 **The dense subset of C(I) is not needed.** Step 2 uses the approximation g only at the point η₀. One rational number q with |k_s(η₀) − q| ≤ c/2 is enough. So separability plays no role (REVIEW_SIX 2.1.1 says that it is used).

3.4 **What makes the set countable.** In each class, two labels differ by more than τ₀ρⁿ. So s ↦ ⌊v_*(s)/(τ₀ρⁿ)⌋ is injective on the class. The proof does not use disjoint intervals or discontinuities of monotone functions.

3.5 **Hypotheses that can be removed.** The bound v_*(s) ≤ R is not needed. C¹ of the profile is not needed.

3.6 **Hypotheses that must stay.** The pair (ρ, β) must be the same for both amplitudes in Step 2, so "countably many pairs" is a real hypothesis. The quantifier order in Steps 1 to 3 is correct.

## 4. NOLIMIT Theorem 2

4.1 **Proved in Lean.**

| name | content |
|---|---|
| `dimH_le_of_covers` | at most C e^{Ma} sets of diameter at most C e^{−Mb} give dimension at most a/b |
| `uniform_decrease` | Step 1: compact, translation invariant, no nondecreasing element gives a uniform window of decrease, also on a neighborhood O |
| `ncard_range_pair`, `refine_classes` | Step 3: the additive constant costs a factor 7^{M/b} |
| `separation` | Step 4 |
| `amplitude_close` | Step 5 |
| `entropy_bound` | for one piece: dim v_*(𝓔) ≤ h, and dim 𝓔 ≤ h/β under the growth bound |

4.2 **Not formalized.** (a) Topological entropy ≤ h gives the class count (`Piece.cover`). (b) ω(s) ⊂ Ω gives that late translates lie in O (`Piece.translates`); this needs precompactness from (B). (c) The countable union of pieces (`dimH_iUnion`) and β − κ for the liminf form. (d) Corollary 4.5.

4.3 **Notes on the hypotheses.**
- `Piece` uses one n for all κ and ε. In the text, the start of the covering property depends on them. With the Lipschitz constant from (B), the initial segment costs only a constant factor, so the form is satisfiable. This argument is not in Lean.
- `Piece.hist_cont` asks for a history on all of ℝ. So K_c needs an arbitrary continuous extension to labels y < 0.
- Steps 3 to 5 use only continuity of the history. (B) is used only for 4.2 (a) and (b).
- "Amplitudes away from 0" is not used. Only s > 0 and an upper bound are used.
- I found no error in Steps 1, 3, and 5. Step 4 has only the sign issue of 3.1.

## 5. Sharpness example

5.1 The Lean example is not the function of NOLIMIT 4.6. It replaces the smooth partition of unity by linear interpolation in η between dyadic points, with A = 200 and ε = 1/20, amplitudes s in [1, 1.1], and v_*(s) = 1/2 − 4 log s. So K_c is continuous and piecewise smooth, not C¹.

5.2 **Proved:** (X), (E_c), and K_c ≥ 0 on the whole interval, which is uncountable. In every dyadic block below v_*(s) there are two rays y₁ < y₂ with K_c(y₂) < K_c(y₁).

5.3 **Not proved:** (B), and the entropy value h = 1. So Lean shows that order, gap, and non-monotone blueshift do not give countability. It does not show that the condition h < β is sharp.

## 6. Build output and axioms

```
⚠ [18477/18485] Replayed Countable.Echoing
warning: Countable/Echoing.lean: imports `Mathlib` from package `mathlib`, which is designed for use with the module system; consider adding `module` to the start of this file
✔ [18481/18485] Built Countable.Examples (18s)
✔ [18483/18485] Built Countable (7.1s)
Build completed successfully (18485 jobs).
```

`Countable.Dimension` built in an earlier run of the same session and was not changed after it.

```
'Countable1.countable_of_echoing' depends on axioms: [propext, Classical.choice, Quot.sound]
'Countable1.countable_of_countably_many_pairs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Countable1.entropy_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Countable1.sharp_line' depends on axioms: [propext, Classical.choice, Quot.sound]
'Countable1.sharp_nonmonotone' depends on axioms: [propext, Classical.choice, Quot.sound]
'Countable1.sharp_uncountable' depends on axioms: [propext, Classical.choice, Quot.sound]
'Countable1.sharp_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'Countable1.not_right_continuous' depends on axioms: [propext, Classical.choice, Quot.sound]
'Countable1.hypotheses_nonvacuous' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## 7. Cost figures

| file | lines | build rounds until clean |
|---|---|---|
| `Countable.lean` | 3 | – |
| `Countable/Echoing.lean` | 256 | 1 |
| `Countable/Dimension.lean` | 583 | 4 |
| `Countable/Examples.lean` | 389 | 3 |

- The fixes were Lean syntax and typing errors (universe level, a missing `classical`, natural number subtraction, a set inclusion form). No proof needed a new mathematical approach.
