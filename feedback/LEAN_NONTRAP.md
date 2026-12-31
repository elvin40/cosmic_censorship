# Lean check of the inequality j > 0 (2026-12-30)

## 1. The public libraries (read on GitHub, nothing cloned or built)

Ours: Lean `v4.38.0-rc2`, Mathlib `3b6ff0bc` (2026-12-27).

| library | Lean | Mathlib | size of default branch | `native_decide` |
|---|---|---|---|---|
| TauCeti | v4.38.0-rc2 (same) | `3b556f81` (2026-12-19) | ≥ 53,240 `.lean` files, ≥ 677 MB (GitHub cut the file listing); repository 2.1 GB | rejected by their axiom audit (lakefile comment) |
| LeanCert | v4.37.1 | `58f6e1ab` (tag v4.37.1) | 498 files, 5.4 MB | default trust mode; a `decide +kernel` mode exists |
| realfp | v4.37.1 | core: none. `RealFPMathlib/`: `58f6e1ab` | 820 files, 10 MB | core theorems use the kernel; some tactics (verified linear algebra, `interval_grid`) have only `native_decide` |
| RadiiPolynomial | v4.37.1 | `58f6e1ab`; requires LeanCert `66fb266a` | 1,338 files, 7.5 MB; no license found | at least one example uses it (README) |

- 1.1 **TauCeti is not on the same Mathlib revision.** Ours is 181 commits (8 days) ahead of theirs. `batteries` also differs. No TauCeti commit of its manifest history pins our revision; the newest bump is 2026-12-20.
- 1.2 **As a dependency (not tested).** If our Mathlib pin stays, Mathlib is not rebuilt, because the root project's pin wins. But TauCeti's build cache was made against their Mathlib. So Lean would compile the imported TauCeti modules locally, and some can fail on the 181 newer commits. A whole-library build does not fit on this disk: it is over 6 times the Mathlib source (102 MB, 7.1 GB built), and 11 GB are free. Importing a few modules is plausible.
- 1.3 **The three numerics libraries** would not rebuild Mathlib either, but they need a port from v4.37.1. realfp's README says not to move to v4.38.0-rc2 yet, mainly because of `native_decide` and bignum changes.

## 2. The inequality

### 2.1 What is proved

All in `lean/Nontrap/`, namespace `Nontrap`. The function is `j D μ τ ξ = 1 − ξ f/(2μ)`, `f = Σ_{m,n≥0} Re(D_mn e^{imτ/2}) T_n(ξ)`, with `D = (w2 − w3)(1 − (−1)^n) W`. `DA` is the data file (all 1,027 nonzero coefficients, exact). `DN` keeps the 100 largest, rounded to multiples of 2⁻³⁰. `muA = 722873400/2³²`.

```lean
theorem jN_lower (τ x : ℝ) (h0 : 0 ≤ x) (h1 : x ≤ 1) : (94 / 1000 : ℝ) ≤ j DN muA τ x

theorem abs_j_sub (D : ℕ × ℕ → ℂ) (hs : Summable fun p => cab (D p - DN p))
    (μ : ℝ) (hμ : 0 < μ) (τ x : ℝ) (h0 : 0 ≤ x) (h1 : x ≤ 1) :
    |j D μ τ x - j DN μ τ x| ≤ (∑' p, cab (D p - DN p)) / (2 * μ)

theorem j_lower (D : ℕ × ℕ → ℂ) (μ : ℝ)
    (hs : Summable fun p => cab (D p - DA p))
    (hD : ∑' p, cab (D p - DA p) ≤ 4 / 2 ^ 25)
    (hμ : |μ - muA| ≤ 86 / 2 ^ 40)
    (τ x : ℝ) (h0 : 0 ≤ x) (h1 : x ≤ 1) : (939 / 10000 : ℝ) ≤ j D μ τ x
```

`cab z = |z.re| + |z.im|`. `abs_fsum_sub` is the same truncation bound for `f`.

- 2.1.1 This is the full region, and it includes ξ = 0. The bound 0.0939 is stronger than the 0.088 of the ball-arithmetic run. The grid minimum is 0.1094.
- 2.1.2 No `sorry`, no `native_decide`, no new axiom:
```
'Nontrap.jN_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nontrap.abs_fsum_sub' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nontrap.abs_j_sub' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nontrap.j_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
```

### 2.2 Method

- 2.2.1 Put ξ = cos θ. Then j_N is a polynomial in ξ, cos τ, sin τ (degree ≤ 32 in ξ, 6 harmonics).
- 2.2.2 Each harmonic is bounded by its modulus, `A cos kτ − B sin kτ ≤ √(A² + B²)`. So τ disappears, and no sine or cosine is evaluated. The loss is small: the best bound by this method is 0.0943 against the true minimum 0.1094.
- 2.2.3 [0, 1] is cut into 52 boxes. On each box the polynomials are re-expanded at the center and bounded by absolute values, in exact rationals, by `decide +kernel`. The grid of about 2 million operations in PLAN.md 3.1.2 is not needed.

### 2.3 What a reader must accept

- 2.3.1 `hD` and `hμ` are my transcription of the Reiterer–Trubowitz error bounds, as used in `nontrapping.py`. I did not compare them with the paper. `hμ` allows twice their error.
- 2.3.2 The definition of `j` and the data in `Data.lean`. Check outside Lean: `Data.lean` evaluated in Python agrees with the formula of `nontrapping.py` to 5·10⁻¹⁵ on a 193 × 201 grid.
- 2.3.3 **Not proved in Lean:** that the exact solution exists; that j = (X/R) ∂_X R; that j > 0 implies no trapped null geodesics (INTERIOR.md 3.1).

### 2.4 Build

`LEAN_NUM_THREADS=2 lake build Nontrap`, full run:
```
⚠ [18479/18487] Built Nontrap.Check (12s)
✔ [18481/18487] Built Nontrap.Boxes (322s)
⚠ [18483/18487] Built Nontrap.Main (21s)
✔ [18485/18487] Built Nontrap (6.8s)
Build completed successfully (18487 jobs).
```
Last run, after adding `abs_j_sub`:
```
⚠ [18479/18487] Replayed Nontrap.Check
ℹ [18483/18487] Built Nontrap.Main (16s)
✔ [18485/18487] Built Nontrap (6.1s)
Build completed successfully (18487 jobs).
```
The warning on `Check` says only that `import Mathlib` could use the module system.

- 2.4.1 The kernel check of all boxes in one declaration failed, at about 16 GB of memory. One lemma per 4 boxes works. The largest process then used 4.6 GB.
- 2.4.2 Regenerate: `python3 -I lean/Nontrap/gen/gen.py feedback/rigor/ref/RefA.dat` (writes `Data.lean`, `Boxes.lean`).

## 3. Cost

| file | lines | kind |
|---|---|---|
| `Check.lean` | 177 | hand |
| `Main.lean` | about 345 | hand |
| `gen/gen.py` | 79 | hand |
| `Data.lean` | 1,058 | generated |
| `Boxes.lean` | 136 | generated |

Clean build of the folder: about 6 minutes.
