import Mathlib

/-! # Statement of the abstract stability theorem (INTERIOR_PROOF.md, Section 5)

This file contains only definitions and statements. The theorems are in
`Interior/Theorems.lean`, their proofs in `Interior/Main.lean`.
A reader who trusts Lean has to check (1) that the statements below say what is wanted, and
(2) that the hypotheses `Hyp` and `DiffHyp` hold for the concrete objects. (2) is analysis, and
Lean does NOT check it.

Concrete objects (not defined in Lean):
* `Y`     = `X^k = H^k(B) × H^{k-1}(B)`, perturbations `(U, ∂_τ U)` of the data of solution 1 on the
            ball `B = {|x| ≤ ξ₁}`, `ξ₁ > 1`. The norm of `Y` is the norm of `X^k`. `k ≥ 5`.
* `low`   = the norm of `X^{k-1}`, restricted to `X^k`.
* `low2`  = the norm of `X^{k-2}`, restricted to `X^k` (only for uniqueness, `k ≥ 6`).
* `F`     = `Φ^{n₀}`, the nonlinear evolution over `n₀` half periods of the Einstein–scalar system in
            the gauge of Section 2. It is defined for small data only. Lean needs a total function;
            its values outside the ball `‖u‖ ≤ ε₁` are arbitrary and no hypothesis mentions them.
* `S`     = `Σ = S^{n₀}`, the linearized map.
* `M`     = `{𝒞 = 0}`, the data that satisfy the constraints and the gauge condition.
* `Pr`    = `Π = 1 - R D𝒞(0)`, the projection onto `Z = ker D𝒞(0)`. Here `z ∈ Z` is `Pr z = z`.
* `Psi`   = `Ψ`, the chart of `{𝒞 = 0}` over `Z` (Lemma 4.2).
* `E`     = the generalized eigenvectors of `S` in `Z` with `|z| > ρ`; finite-dimensional.
            Its norm is the norm of `X^{k-1}`. `e` is the inclusion `E → X^k`.
* `P`     = the spectral projection for `|z| > ρ`, restricted to `Z` (all hypotheses on `P` are on
            `Z` only, because on the whole space its range is larger than `E`).
* `r`     = `ρ^{n₀}`.
* `C, ε₁` = one common constant and one common radius for all estimates. They may depend on `n₀`.
-/

namespace Interior

/-- The objects. -/
structure System (Y E : Type*) [NormedAddCommGroup Y] [NormedSpace ℝ Y]
    [NormedAddCommGroup E] [NormedSpace ℝ E] where
  low : Seminorm ℝ Y
  F : Y → Y
  S : Y →ₗ[ℝ] Y
  M : Set Y
  Pr : Y →ₗ[ℝ] Y
  Psi : Y → Y
  e : E →ₗ[ℝ] Y
  P : Y →ₗ[ℝ] E

variable {Y E : Type*} [NormedAddCommGroup Y] [NormedSpace ℝ Y]
  [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- Hypotheses for existence. The numbers refer to INTERIOR_PROOF.md. The condition `r < 1`
(`ρ < 1`) is a separate argument of the theorems, because Theorem A uses `Hyp` also with `r ≥ 1`. -/
structure Hyp (D : System Y E) (r C ε₁ : ℝ) : Prop where
  r_pos : 0 < r
  C_nonneg : 0 ≤ C
  ε₁_pos : 0 < ε₁
  low_le : ∀ u, D.low u ≤ ‖u‖                                     -- `X^k ⊂ X^{k-1}`
  -- the projection `Π` (4.2, 4.3)
  Pr_idem : ∀ u, D.Pr (D.Pr u) = D.Pr u                           -- `Π² = Π`
  Pr_low : ∀ u, D.low (D.Pr u) ≤ C * D.low u                      -- `Π` bounded on `X^{k-1}`
  -- the linear map and its spectral splitting (Theorem 2, 5.2)
  S_low : ∀ u, D.low (D.S u) ≤ C * D.low u                        -- `Σ` bounded on `X^{k-1}`
  S_Z : ∀ z, D.Pr z = z → D.Pr (D.S z) = D.S z                    -- `ΣZ ⊂ Z` (4.1)
  e_norm : ∀ p, D.low (D.e p) = ‖p‖                               -- norm of `E`
  e_Z : ∀ p, D.Pr (D.e p) = D.e p                                 -- `E ⊂ Z` (5.2)
  P_e : ∀ p, D.P (D.e p) = p                                      -- `P = 1` on `E`
  P_low : ∀ z, D.Pr z = z → ‖D.P z‖ ≤ C * D.low z                 -- `P` bounded on `X^{k-1}`
  P_S : ∀ z, D.Pr z = z → D.e (D.P (D.S z)) = D.S (D.e (D.P z))   -- `PΣ = ΣP`
  contract : ∀ z, D.Pr z = z →
    D.low (D.S (z - D.e (D.P z))) ≤ r / 4 * D.low z               -- (5.2), first part
  expand : ∀ p, 4 * r * D.low (D.e p) ≤ D.low (D.S (D.e p))       -- (5.2), second part
  -- the nonlinear map
  top : ∀ u, ‖u‖ ≤ ε₁ → ‖D.F u‖ ≤ r / 4 * ‖u‖ + C * D.low u       -- (5.3) = Prop. 3.3
  quad : ∀ u, ‖u‖ ≤ ε₁ → D.low (D.F u - D.S u) ≤ C * D.low u * ‖u‖ -- (5.4)
  cont : ∀ u, ‖u‖ ≤ ε₁ → ∀ η > 0, ∃ δ > 0, ∀ u', ‖u'‖ ≤ ε₁ →
    D.low (u' - u) < δ → D.low (D.F u' - D.F u) < η               -- (5.5)
  -- the constraint set (4.1, Lemma 4.2)
  M_zero : 0 ∈ D.M                                                -- `𝒞(0) = 0`
  M_inv : ∀ u ∈ D.M, ‖u‖ ≤ ε₁ → D.F u ∈ D.M                       -- Lemma 2.1
  Psi_M : ∀ z, D.Pr z = z → ‖z‖ ≤ ε₁ → D.Psi z ∈ D.M              -- Lemma 4.2
  Pr_Psi : ∀ z, D.Pr z = z → ‖z‖ ≤ ε₁ → D.Pr (D.Psi z) = z        -- Lemma 4.2
  Psi_quad : ∀ z, D.Pr z = z → ‖z‖ ≤ ε₁ → ‖D.Psi z - z‖ ≤ C * ‖z‖ ^ 2 -- Lemma 4.2
  tangent : ∀ u ∈ D.M, ∀ u' ∈ D.M, ‖u‖ ≤ ε₁ → ‖u'‖ ≤ ε₁ →
    D.low ((u - u') - D.Pr (u - u'))
      ≤ C * (D.low u + D.low u') * D.low (u - u')                 -- (4.1) at level `k-1`

/-- Additional hypotheses for uniqueness (`k ≥ 6`), with the same `r` (same `n₀`). -/
structure DiffHyp (D : System Y E) (low2 : Seminorm ℝ Y) (r C ε₁ : ℝ) : Prop where
  low2_le : ∀ u, low2 u ≤ D.low u                                 -- `X^{k-1} ⊂ X^{k-2}`
  Pr_low2 : ∀ u, low2 (D.Pr u) ≤ C * low2 u
  S_low2 : ∀ u, low2 (D.S u) ≤ C * low2 u
  P_low2 : ∀ z, D.Pr z = z → ‖D.P z‖ ≤ C * low2 z                 -- `P` bounded on `X^{k-2}`
  contract2 : ∀ z, D.Pr z = z →
    low2 (D.S (z - D.e (D.P z))) ≤ r / 4 * low2 z                 -- (5.2) on `X^{k-2}`
  expand2 : ∀ p, 4 * r * low2 (D.e p) ≤ low2 (D.S (D.e p))        -- (5.2) on `X^{k-2}`
  diff_low2 : ∀ u u', ‖u‖ ≤ ε₁ → ‖u'‖ ≤ ε₁ →
    low2 (D.F u - D.F u' - D.S (u - u')) ≤ C * (‖u‖ + ‖u'‖) * D.low (u - u')  -- (5.8)
  diff_low : ∀ u u', ‖u‖ ≤ ε₁ → ‖u'‖ ≤ ε₁ →
    D.low (D.F u - D.F u') ≤ r / 4 * D.low (u - u') + C * low2 (u - u')       -- (5.9)
  tangent2 : ∀ u ∈ D.M, ∀ u' ∈ D.M, ‖u‖ ≤ ε₁ → ‖u'‖ ≤ ε₁ →
    low2 ((u - u') - D.Pr (u - u'))
      ≤ C * (low2 u + low2 u') * low2 (u - u')                    -- (4.1) at level `k-2`

/-- Two more properties of the chart, for the graph statement only (Lemma 4.2). -/
structure ChartHyp (D : System Y E) (C ε₁ : ℝ) : Prop where
  Pr_top : ∀ u, ‖D.Pr u‖ ≤ C * ‖u‖                                -- `Π` bounded on `X^k`
  Psi_Pr : ∀ u ∈ D.M, ‖u‖ ≤ ε₁ → D.Psi (D.Pr u) = u               -- small `u ∈ M` is `Ψ(Πu)`

/-- `f` is an admissible datum: `f ∈ Z` and `Pf = 0`. -/
def System.Adm (D : System Y E) (f : Y) : Prop := D.Pr f = f ∧ D.P f = 0

/-- The orbit `u₀ = Ψ(f + b)`, `u_{n+1} = F(u_n)`. -/
def System.orbit (D : System Y E) (f : Y) (b : E) (n : ℕ) : Y := D.F^[n] (D.Psi (f + D.e b))

/-- **Theorem 3 (i), existence.** For each small admissible `f` there is `b` of size `O(‖f‖²)` such
that the orbit stays in the domain ball of `F`, satisfies the constraints, and decays like `rⁿ`. -/
def Existence (D : System Y E) (r ε₁ : ℝ) : Prop :=
  ∃ ε₀ > 0, ∃ K ≥ 0, ∀ f, D.Adm f → ‖f‖ ≤ ε₀ → ∃ b : E, ‖b‖ ≤ K * ‖f‖ ^ 2 ∧
    ∀ n, D.orbit f b n ∈ D.M ∧ ‖D.orbit f b n‖ ≤ ε₁ ∧ ‖D.orbit f b n‖ ≤ K * ‖f‖ * r ^ n

/-- **Theorem 3 (ii), uniqueness and Lipschitz dependence**, in the stronger form of the review
(5.4 there): the Lipschitz constant is `L ε`. With `f = f'` it gives `b = b'`. -/
def Lipschitz (D : System Y E) (r : ℝ) : Prop :=
  ∀ K ≥ 0, ∃ ε₀ > 0, ∃ L ≥ 0, ∀ ε ≤ ε₀, ∀ f f' b b', D.Adm f → D.Adm f' →
    ‖f‖ ≤ ε → ‖f'‖ ≤ ε → ‖b‖ ≤ K * ε → ‖b'‖ ≤ K * ε →
    (∀ n, ‖D.orbit f b n‖ ≤ K * ε * r ^ n) → (∀ n, ‖D.orbit f' b' n‖ ≤ K * ε * r ^ n) →
    ‖b - b'‖ ≤ L * ε * D.low (f - f')

/-- **Theorem 3 (ii), graph.** There is a function `β` with `β(f) = O(‖f‖²)` and Lipschitz constant
`O(ε)` on the `ε`-ball such that, for small `u ∈ M` with `Πu = f + b`, the orbit of `u` decays
(`≤ K‖f‖rⁿ`, any fixed `K ≥ K₀`) if and only if `b = β(f)`. -/
def Graph (D : System Y E) (r : ℝ) : Prop :=
  ∃ β : Y → E, ∃ K₀ ≥ 0, ∃ ε₀ > 0,
    (∀ f, D.Adm f → ‖f‖ ≤ ε₀ → ‖β f‖ ≤ K₀ * ‖f‖ ^ 2) ∧
    (∀ ε ≤ ε₀, ∀ f f', D.Adm f → D.Adm f' → ‖f‖ ≤ ε → ‖f'‖ ≤ ε →
      ‖β f - β f'‖ ≤ K₀ * ε * D.low (f - f')) ∧
    ∀ K ≥ K₀, ∃ ε₂ > 0, ∀ u ∈ D.M, ‖u‖ ≤ ε₂ → ∀ f b, D.Adm f → D.Pr u = f + D.e b →
      ((∀ n, ‖D.F^[n] u‖ ≤ K * ‖f‖ * r ^ n) ↔ b = β f)

/-! The theorems in `Interior/Theorems.lean`, for finite-dimensional `E`:

* `existence  : Hyp D r C ε₁ → r < 1 → Existence D r ε₁`
* `lipschitz  : Hyp D r C ε₁ → r < 1 → DiffHyp D low2 r C ε₁ → Lipschitz D r`
* `graph      : Hyp D r C ε₁ → r < 1 → DiffHyp D low2 r C ε₁ → ChartHyp D C ε₁ → Graph D r`
-/

end Interior
