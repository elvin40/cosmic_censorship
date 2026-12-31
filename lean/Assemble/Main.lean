import Assemble.Slice
import Assemble.Affine
import Assemble.Tube
import Prevalence.Gaussian

/-! # The final abstract theorems

Spaces: `Y = X^k`, `Y₁ = X^{k-1}`, `Y₂ = X^{k-2}`, `Y₃ = X^{k-3}`; `J, J₁, J₂` are the inclusions.
`Φ` is the half-period map, `T, T₁, T₂` its linearization on three levels, `c` the constraint map,
`Pr = Π`. Equation numbers (H1)–(H21) are those of INTERIOR_PROOF_V2.md, Section 5.2.

Tags: [ML] microlocal ((3.6), (5.3), (5.9)); [EP] energy/product; [C] constraint;
[LT] linear algebra/topology.

Hypotheses on the linear and nonlinear evolution are in two structures:
`Spectral.Reduced₀` (levels `k`, `k-1`) and `Second` (level `k-2`).

`Reduced₀` fields (file `Spectral/Radii.lean`):
* `ρ_pos`                  (H1)        [LT]
* `J_inj`, `J_norm`        (H2)        [LT]  Sobolev inclusions
* `level`                  (H3),(H7),(H9 linear),(H19),(H21)  `Π² = Π`, `TZ ⊂ Z` [C];
                           Rellich [LT]; `‖Tⁿv‖ ≤ a‖v‖ + C‖Jv‖`, `a < ρ₀ⁿ` on `Z` [ML] (3.6)
* `level₁`                 (H4),(H6),(H7)   the same on level `k-1` [C], [LT], [ML] (3.6)
* `J_map`                  (H4),(H8)   [EP]  `T`, `Π` agree on the levels
* `constr`, `constr₁`      (H12),(H13) [C]   `𝒞` is `C²`, `D𝒞(0)` has a bounded right inverse
* `c_comp`, `R_comp`       (H13)       [C]
* `top`                    (H9)        [ML]  (5.3)
* `quad`                   (H10)       [EP]  (5.4)
* `cont`                   (H11)       [EP]  (5.5)
* `inv`                    (H12)       [C]   constraints propagate -/

namespace Assemble
open Spectral Interior Filter Topology Metric Module Set MeasureTheory ProbabilityTheory Prevalence

variable {Y Y₁ Y₂ Y₃ Q Q₁ Q₂ : Type*} [NormedAddCommGroup Y] [InnerProductSpace ℝ Y]
  [NormedAddCommGroup Y₁] [InnerProductSpace ℝ Y₁] [NormedAddCommGroup Y₂] [InnerProductSpace ℝ Y₂]
  [NormedAddCommGroup Y₃] [NormedSpace ℝ Y₃] [NormedAddCommGroup Q] [NormedSpace ℝ Q]
  [NormedAddCommGroup Q₁] [NormedSpace ℝ Q₁] [NormedAddCommGroup Q₂] [NormedSpace ℝ Q₂]

/-- The additional hypotheses on level `k-2`, at one radius `ρ₀`. -/
structure Second (Φ : Y → Y) (T Pr : Y →L[ℝ] Y) (T₂ Pr₂ : Y₂ →L[ℝ] Y₂) (J : Y →L[ℝ] Y₁)
    (J₁ : Y₁ →L[ℝ] Y₂) (J₂ : Y₂ →L[ℝ] Y₃) (c : Y → Q) (R : Q →L[ℝ] Y) (c₂ : Y₂ → Q₂)
    (R₂ : Q₂ →L[ℝ] Y₂) (jQ₂ : Q →L[ℝ] Q₂) (ρ₀ : ℝ) : Prop where
  J₁_inj : Function.Injective J₁                                  -- (H14) [LT]
  J₁_norm : ∀ u, ‖J₁ u‖ ≤ ‖u‖                                    -- (H14) [LT]
  level₂ : LevelEst T₂ Pr₂ J₂ ρ₀                                  -- (H14),(H15) [C], [LT], [ML] (3.6)
  J₂_map : LevelMap T Pr T₂ Pr₂ (J₁.comp J)                       -- (H14) [EP]
  constr₂ : ConstraintHyp c₂ R₂ Pr₂                               -- (H18) [C]
  c_comp₂ : ∀ u, c₂ (J₁ (J u)) = jQ₂ (c u)                        -- (H18) [C]
  R_comp₂ : ∀ q, J₁ (J (R q)) = R₂ (jQ₂ q)                        -- (H18) [C]
  diff2 : ∀ n : ℕ, ∃ C ≥ 0, ∃ ε > 0, ∀ u u', ‖u‖ ≤ ε → ‖u'‖ ≤ ε → -- (H16) = (5.8) [EP]
    ‖J₁ (J (Φ^[n] u - Φ^[n] u' - (T ^ n) (u - u')))‖ ≤ C * (‖u‖ + ‖u'‖) * ‖J (u - u')‖
  diff1 : ∀ᶠ n : ℕ in atTop, ∃ C ≥ 0, ∃ ε > 0, ∀ u u', ‖u‖ ≤ ε → ‖u'‖ ≤ ε → -- (H17) = (5.9) [ML]
    ‖J (Φ^[n] u - Φ^[n] u')‖ ≤ ρ₀ ^ n / 4 * ‖J (u - u')‖ + C * ‖J₁ (J (u - u'))‖

variable {Φ : Y → Y} {T Pr : Y →L[ℝ] Y} {T₁ Pr₁ : Y₁ →L[ℝ] Y₁} {T₂ Pr₂ : Y₂ →L[ℝ] Y₂}
  {J : Y →L[ℝ] Y₁} {J₁ : Y₁ →L[ℝ] Y₂} {J₂ : Y₂ →L[ℝ] Y₃} {c : Y → Q} {R : Q →L[ℝ] Y}
  {c₁ : Y₁ → Q₁} {R₁ : Q₁ →L[ℝ] Y₁} {c₂ : Y₂ → Q₂} {R₂ : Q₂ →L[ℝ] Y₂} {jQ₁ : Q →L[ℝ] Q₁}
  {jQ₂ : Q →L[ℝ] Q₂} {ρ₀ ρ₁ : ℝ}

lemma Second.reduced₂ (h : Second Φ T Pr T₂ Pr₂ J J₁ J₂ c R c₂ R₂ jQ₂ ρ₀) (h0 : 0 < ρ₀) {ρ : ℝ}
    (hρ : ρ₀ ≤ ρ) (hl : LevelHyp T₂ Pr₂ J₂ ρ) :
    Reduced₂ Φ T Pr T₂ Pr₂ J J₁ J₂ c R c₂ R₂ jQ₂ ρ := by
  refine ⟨h.J₁_inj, h.J₁_norm, hl, h.J₂_map, h.constr₂, h.c_comp₂, h.R_comp₂, h.diff2,
    h.diff1.mono ?_⟩
  rintro n ⟨C, hC, ε, hε, h1⟩
  refine ⟨C, hC, ε, hε, fun u u' hu hu' => (h1 u u' hu hu').trans (add_le_add ?_ le_rfl)⟩
  have := pow_le_pow_left₀ h0.le hρ n
  gcongr

/-! ## (a) The stable set: existence and Lipschitz graph -/

/-- **(a)** `Existence`, `Lipschitz`, `Graph` are defined in `Interior/Statement.lean`: for each small
admissible `f` there is `b = O(‖f‖²)` with decay `rⁿ`; `b` is unique and Lipschitz with constant
`O(ε)`; the decaying small data are exactly the graph. -/
theorem stable_set [CompleteSpace Y] [CompleteSpace Y₁] [CompleteSpace Y₂]
    (h : Reduced₀ Φ T Pr T₁ Pr₁ J J₁ c R c₁ R₁ jQ₁ ρ₀)
    (h₂ : Second Φ T Pr T₂ Pr₂ J J₁ J₂ c R c₂ R₂ jQ₂ ρ₀) (h01 : ρ₀ < ρ₁) (h1 : ρ₁ ≤ 1) :
    ∃ ρ ∈ Ioo ρ₀ ρ₁, ∃ (P : Pr.range →L[ℝ] Pr.range) (Psi : Y → Y), FiniteDimensional ℝ P.range ∧
      ∀ᶠ n : ℕ in atTop, ∃ ε₁ > 0, let D := mkSystem Φ T Pr J h.J_inj c Psi P n
        Existence D (ρ ^ n) ε₁ ∧ Lipschitz D (ρ ^ n) ∧ Graph D (ρ ^ n) :=
  h.main h₂.level₂ (fun _ hρ hl => h₂.reduced₂ h.ρ_pos hρ hl) h01 h1

/-! ## (b) The thinness theorem, with the symmetry orbit and no decay rate -/

variable {Γ W Θ : Type*} [NormedAddCommGroup Γ] [NormedSpace ℝ Γ]
  [NormedAddCommGroup W] [NormedSpace ℝ W] [NormedAddCommGroup Θ] [NormedSpace ℝ Θ]

/-- A finite-parameter affine symmetry (constant scaling of the metric and shift of the scalar
field). The symmetry modes are `σ = Ds(0)`. -/
structure AffineSym (Φ : Y → Y) (c : Y → Q) (J : Y →L[ℝ] Y₁) (J₁ : Y₁ →L[ℝ] Y₂)
    (Pr₁ : Y₁ →L[ℝ] Y₁) (Pr₂ : Y₂ →L[ℝ] Y₂) (A : Γ → Y → Y) (L : Γ → Y →ₗ[ℝ] Y) (s : Γ → Y)
    (a : Γ →L[ℝ] Γ) : Prop where
  affine : ∀ g v, A g v = L g v + s g                             -- [LT]
  A_zero : ∀ u, A 0 u = u                                         -- [LT] group action
  A_add : ∀ g g' u, A (g + g') u = A g (A g' u)                   -- [LT]
  smooth : ContDiffAt ℝ 2 s 0                                     -- [LT]
  lip : OpLip L (normSeminorm ℝ Y)                                -- [LT] bounded on level `k`
  lip₁ : OpLip L ((normSeminorm ℝ Y₁).comp (J : Y →ₗ[ℝ] Y₁))      -- [LT] on level `k-1`
  lip₂ : OpLip L ((normSeminorm ℝ Y₂).comp ((J₁.comp J : Y →L[ℝ] Y₂) : Y →ₗ[ℝ] Y₂)) -- [LT] `k-2`
  conj : ∀ n : ℕ, ∃ ε > 0, ∀ g u, ‖u‖ ≤ ε → Φ^[n] (A g u) = A (a^[n] g) (Φ^[n] u) -- [EP] covariance
  A_c : ∀ g u, c u = 0 → c (A g u) = 0                            -- [C]
  proper : ∀ η > 0, ∃ δ > 0, ∀ u g, ‖u‖ ≤ δ → ‖A g u‖ ≤ δ → ‖g‖ ≤ η -- [LT]
  modes : Function.Injective (fderiv ℝ s 0)                       -- [LT] independent modes
  proj₁₂ : ∀ v, J₁ (Pr₁ v) = Pr₂ (J₁ v)                          -- (H14) [EP]

/-- Data with parameters. `U θ z` satisfies the constraints; `Y₀`, `G₀` are its derivatives in the
direction `y` and in the parameters. -/
structure Data (T Pr : Y →L[ℝ] Y) (J : Y →L[ℝ] Y₁) (c : Y → Q) (σ : Γ →L[ℝ] Y)
    (U : Θ → W → Y) (y : W) (Y₀ : Y) (G₀ : Θ →L[ℝ] Y) (ρ₁ C ε : ℝ) : Prop where
  C_nonneg : 0 ≤ C                                                -- [LT]
  ε_pos : 0 < ε                                                   -- [LT]
  mem : ∀ θ z, ‖θ‖ ≤ ε → ‖z‖ ≤ ε → c (U θ z) = 0                 -- [C]
  size : ∀ θ z, ‖θ‖ ≤ ε → ‖z‖ ≤ ε → ‖U θ z‖ ≤ C * (‖θ‖ + ‖z‖)    -- [EP]
  line : ∀ ν ≤ ε, ∀ θ θ' z (h : ℝ), ‖θ‖ ≤ ν → ‖θ'‖ ≤ ν → ‖z‖ ≤ ν → ‖z + h • y‖ ≤ ν →
    ‖J (U θ (z + h • y) - U θ' z - (h • Y₀ + G₀ (θ - θ')))‖ ≤ C * ν * (|h| + ‖θ - θ'‖) -- [EP]
  /-- Transversality: no nonzero combination of the directions grows at most like `ρ₁ᵐ` modulo the
  symmetry modes. [LT] (a spectral fact on the concrete linearization; it is not automatic). -/
  indep : ∀ (h : ℝ) θ (g : ℕ → Γ) (B : ℝ),
    (∀ m : ℕ, ‖(T ^ m) (Pr (h • Y₀ + G₀ θ)) - σ (g m)‖ ≤ B * ρ₁ ^ m) → h = 0 ∧ θ = 0
  U_cont : ∀ (θ : ℕ → Θ) (z : ℕ → W) θ₀ z₀, (∀ j, ‖θ j‖ ≤ ε) → (∀ j, ‖z j‖ ≤ ε) →   -- [EP]
    Tendsto θ atTop (𝓝 θ₀) → Tendsto z atTop (𝓝 z₀) →
    Tendsto (fun j => ‖J (U (θ j) (z j) - U θ₀ z₀)‖) atTop (𝓝 0)
  ball_closed : ∀ (u : ℕ → Y) u₀ (M : ℝ), (∀ j, ‖u j‖ ≤ M) →                          -- [LT]
    Tendsto (fun j => ‖J (u j - u₀)‖) atTop (𝓝 0) → ‖u₀‖ ≤ M

/-- The bad set: small `z` such that, for some small `θ`, the orbit of `U θ z` stays for all time in
the `ν`-neighborhood of the symmetry orbit. No decay, no rate, unbounded drift allowed. -/
def BadSet (Φ : Y → Y) (A : Γ → Y → Y) (U : Θ → W → Y) (ν : ℝ) : Set W :=
  {z | ‖z‖ ≤ ν ∧ ∃ θ, ‖θ‖ ≤ ν ∧ ∀ m : ℕ, ∃ g, ‖A g (Φ^[m] (U θ z))‖ ≤ ν}

/-- **(b) Thinness.** The bad set lies in a closed set that meets each line in the direction `y` at
most once. -/
theorem thin [CompleteSpace Y] [CompleteSpace Y₁] [CompleteSpace Y₂] [FiniteDimensional ℝ Γ]
    [FiniteDimensional ℝ Θ] [MeasurableSpace W] [BorelSpace W]
    (h : Reduced₀ Φ T Pr T₁ Pr₁ J J₁ c R c₁ R₁ jQ₁ ρ₀)
    (h₂ : Second Φ T Pr T₂ Pr₂ J J₁ J₂ c R c₂ R₂ jQ₂ ρ₀)
    {A : Γ → Y → Y} {L : Γ → Y →ₗ[ℝ] Y} {s : Γ → Y} {a : Γ →L[ℝ] Γ}
    (hs : AffineSym Φ c J J₁ Pr₁ Pr₂ A L s a)
    {U : Θ → W → Y} {y : W} {Y₀ : Y} {G₀ : Θ →L[ℝ] Y} {C' ε' : ℝ}
    (hU : Data T Pr J c (fderiv ℝ s 0) U y Y₀ G₀ ρ₁ C' ε') (h01 : ρ₀ < ρ₁) (h1 : 1 < ρ₁) :
    ∃ ν₀ > 0, ∀ ν ≤ ν₀, ∃ K : Set W, BadSet Φ A U ν ⊆ K ∧ IsClosed K ∧ LineThin K y := by
  set σ : Γ →L[ℝ] Y := fderiv ℝ s 0 with hσ
  have s0 : s 0 = 0 := by
    have := hs.A_zero 0; rwa [hs.affine, map_zero, zero_add] at this
  have A0 : ∀ g, A g 0 = s g := fun g => by rw [hs.affine, map_zero, zero_add]
  have c0 : c 0 = 0 := h.constr.zero
  have sd : HasFDerivAt s σ 0 := (hs.smooth.differentiableAt (by norm_num)).hasFDerivAt
  -- the linearized symmetry: `Π σ = σ` and `T σ = σ a`
  have hPσ : ∀ g, Pr (σ g) = σ g := fun g => by
    have d1 : HasFDerivAt (fun g => c (s g)) ((fderiv ℝ c 0).comp σ) 0 := by
      have d0 : HasFDerivAt c (fderiv ℝ c 0) (s 0) := by
        rw [s0]; exact (h.constr.smooth.differentiableAt (by norm_num)).hasFDerivAt
      exact d0.comp 0 sd
    have e : (fun g => c (s g)) = fun _ => 0 := funext fun g => by rw [← A0]; exact hs.A_c g 0 c0
    rw [e] at d1
    have d2 : fderiv ℝ c 0 (σ g) = 0 := by
      have := d1.unique (hasFDerivAt_const (0 : Q) (0 : Γ))
      exact congrArg (fun B : Γ →L[ℝ] Q => B g) this
    rw [h.constr.proj, d2, map_zero, sub_zero]
  have hTσ : ∀ g, T (σ g) = σ (a g) := by
    obtain ⟨Cq, hCq, εq, hεq, hq⟩ := h.quad 1
    simp only [Function.iterate_one, pow_one] at hq
    have Φ0 : Φ 0 = 0 := h.J_inj (by
      have := hq 0 (by simpa using hεq.le)
      rw [map_zero, sub_zero, norm_zero, mul_zero] at this
      rw [map_zero]; exact norm_le_zero_iff.1 this)
    have d1 : HasFDerivAt (fun u => J (Φ u)) (J.comp T) 0 := by
      have d0 : HasFDerivAt (fun u => J (Φ u - T u)) (0 : Y →L[ℝ] Y₁) 0 := by
        refine Asymptotics.IsBigO.hasFDerivAt (𝕜 := ℝ) (n := 2) ?_ one_lt_two
        refine Asymptotics.IsBigO.of_bound Cq ?_
        filter_upwards [closedBall_mem_nhds (0 : Y) hεq] with u hu
        rw [mem_closedBall_zero_iff] at hu
        rw [sub_zero, Real.norm_of_nonneg (by positivity), sq, ← mul_assoc]
        exact (hq u hu).trans (by gcongr; exact h.J_norm u)
      have := d0.add ((J.comp T).hasFDerivAt (x := (0 : Y)))
      rw [zero_add] at this
      refine this.congr_of_eventuallyEq (Eventually.of_forall fun u => ?_)
      show J (Φ u) = J (Φ u - T u) + J (T u)
      rw [← map_add, sub_add_cancel]
    intro g
    have d2 : HasFDerivAt (fun g => J (Φ (s g))) ((J.comp T).comp σ) 0 := by
      have d1' : HasFDerivAt (fun u => J (Φ u)) (J.comp T) (s 0) := by rw [s0]; exact d1
      exact d1'.comp 0 sd
    have d3 : HasFDerivAt (fun g => J (s (a g))) (J.comp (σ.comp a)) 0 := by
      have sd' : HasFDerivAt s σ (a 0) := by rw [map_zero]; exact sd
      exact J.hasFDerivAt.comp 0 (sd'.comp 0 a.hasFDerivAt)
    obtain ⟨εc, hεc, hcj⟩ := hs.conj 1
    have e : (fun g => J (Φ (s g))) = fun g => J (s (a g)) := funext fun g => by
      have := hcj g 0 (by simpa using hεc.le)
      simp only [Function.iterate_one] at this
      rw [← A0, this, Φ0, A0]
    rw [e] at d2
    exact h.J_inj (congrArg (fun B : Γ →L[ℝ] Y₁ => B g) (d2.unique d3))
  -- the symmetry component `π`
  set σ₂ : Γ →L[ℝ] Y₂ := (J₁.comp J).comp σ with hσ₂
  have hinj : Function.Injective (σ₂ : Γ →ₗ[ℝ] Y₂) := (h₂.J₁_inj.comp h.J_inj).comp hs.modes
  set K₂ := LinearMap.range (σ₂ : Γ →ₗ[ℝ] Y₂) with hK₂
  set π₀ : Y₂ →L[ℝ] Γ := (LinearMap.toContinuousLinearMap
    (LinearEquiv.ofInjective _ hinj).symm.toLinearMap).comp K₂.orthogonalProjectionOnto with hπ₀
  have hπ₀ : ∀ g, π₀ (σ₂ g) = g := fun g => by
    have e : K₂.orthogonalProjectionOnto (σ₂ g) = LinearEquiv.ofInjective _ hinj g :=
      Submodule.orthogonalProjectionOnto_mem_subspace_eq_self (LinearEquiv.ofInjective _ hinj g)
    show (LinearEquiv.ofInjective _ hinj).symm (K₂.orthogonalProjectionOnto (σ₂ g)) = g
    rw [e, LinearEquiv.symm_apply_apply]
  set π₂ := π₀.comp Pr₂ with hπ₂
  set π₁ := π₂.comp J₁ with hπ₁
  set π := π₁.comp J with hπ
  have hP₂σ : ∀ g, Pr₂ (σ₂ g) = σ₂ g := fun g => by
    have := h₂.J₂_map.proj (σ g)
    rw [hPσ] at this; exact this.symm
  have hπσ₂ : ∀ g, π₂ (σ₂ g) = g := fun g => by
    show π₀ (Pr₂ (σ₂ g)) = g; rw [hP₂σ, hπ₀]
  have hπP₂ : ∀ v, π₂ (Pr₂ v) = π₂ v := fun v => by
    show π₀ (Pr₂ (Pr₂ v)) = π₀ (Pr₂ v); rw [h₂.level₂.idem]
  have hπP₁ : ∀ v, π₁ (Pr₁ v) = π₁ v := fun v => by
    show π₂ (J₁ (Pr₁ v)) = π₂ (J₁ v); rw [hs.proj₁₂, hπP₂]
  have hπP : ∀ v, π (Pr v) = π v := fun v => by
    show π₁ (J (Pr v)) = π₁ (J v); rw [h.J_map.proj, hπP₁]
  have hπσ : ∀ g, π (σ g) = g := hπσ₂
  have hP₁σ : ∀ g, Pr₁ (J (σ g)) = J (σ g) := fun g => by rw [← h.J_map.proj, hPσ]
  have hT₁σ : ∀ g, T₁ (J (σ g)) = J (σ (a g)) := fun g => by rw [← h.J_map.map, hTσ]
  have hT₂σ : ∀ g, T₂ (σ₂ g) = σ₂ (a g) := fun g => by
    have := h₂.J₂_map.map (σ g)
    rw [hTσ] at this; exact this.symm
  -- the two-level estimates on the slice
  obtain ⟨ι₀, e0⟩ := levelEst_slice (σ := σ) (π := π) (a := a) h.level hπσ hPσ hπP hTσ
  obtain ⟨ι₁, e1⟩ := levelEst_slice (σ := J.comp σ) (π := π₁) (a := a) h.level₁ hπσ₂ hP₁σ hπP₁ hT₁σ
  obtain ⟨ι₂, e2⟩ := levelEst_slice (σ := σ₂) (π := π₂) (a := a) h₂.level₂ hπσ₂ hP₂σ hπP₂ hT₂σ
  have m1 : LevelMap (qc σ π T) (qc σ π Pr) (qc (J.comp σ) π₁ T₁) (qc (J.comp σ) π₁ Pr₁) J := by
    constructor <;> intro v
    · rw [qc_apply, qc_apply, map_sub, ← h.J_map.map]; rfl
    · rw [qc_apply, qc_apply, map_sub, ← h.J_map.proj]; rfl
  have m2 : LevelMap (qc σ π T) (qc σ π Pr) (qc σ₂ π₂ T₂) (qc σ₂ π₂ Pr₂) (J₁.comp J) := by
    constructor <;> intro v
    · rw [qc_apply, qc_apply, map_sub, ← h₂.J₂_map.map]; rfl
    · rw [qc_apply, qc_apply, map_sub, ← h₂.J₂_map.proj]; rfl
  -- the two radii: `ρb > 1` on the slice, `ρa < ρb` for the original map
  have hρ0 := h.ρ_pos
  obtain ⟨ρb, hb, hbg⟩ := exists_good (((e0.finite_bad hρ0).union (e1.finite_bad hρ0)).union
    (e2.finite_bad hρ0)) (max_lt h01 h1)
  have hb0 : ρ₀ < ρb := (le_max_left _ _).trans_lt hb.1
  have hb1 : 1 < ρb := (le_max_right _ _).trans_lt hb.1
  simp only [mem_union, Set.mem_ofPred_eq, not_or, not_and, not_not] at hbg
  obtain ⟨⟨g0, g1⟩, g2⟩ := hbg
  obtain ⟨ρa, ha, hag⟩ := exists_good (h.finite_bad.union (h₂.level₂.finite_bad hρ0)) hb0
  simp only [mem_union, Set.mem_ofPred_eq, not_or, not_and, not_not] at hag
  have hR : Reduced Φ T Pr T₁ Pr₁ J J₁ c R c₁ R₁ jQ₁ ρa := hag.1 ha.1.le
  have hR₂ := h₂.reduced₂ (Φ := Φ) hρ0 ha.1.le (hag.2 ha.1.le)
  obtain ⟨E, e, Ps, hEf, hker, hsplit⟩ := slice_split (T := T) (Pr := Pr) (σ := σ) (π := π)
    (a := a) (hρ0.trans hb0) h.J_inj h₂.J₁_inj h.J_norm hπσ hπP hTσ (g0 hb0.le) (g1 hb0.le)
    (g2 hb0.le) m1 m2
  -- the original splitting
  obtain ⟨P, Psi, hP, -, -, hyp⟩ := hR.hyp
  have hfin : FiniteDimensional ℝ P.range := by
    obtain ⟨P', hP', hf⟩ := hR.level.split hR.ρ_pos
    have : P = P' := ContinuousLinearMap.ext fun x =>
      hP.intertwine hP' (ContinuousLinearMap.id ℝ _) (fun _ => rfl) x
    rw [this]; exact hf
  have hdiff := Reduced₂.diffHyp hR hR₂ hP hfin Psi
  -- the action
  have lowk : ∀ u, ‖J u‖ ≤ ‖u‖ := h.J_norm
  obtain ⟨K0, hK0, δ0, hδ0, act0⟩ := act_affine hs.affine hs.A_zero hs.smooth
    (p := normSeminorm ℝ Y) (fun _ => le_rfl) hs.lip
  obtain ⟨K1, hK1, δ1, hδ1, act1⟩ := act_affine hs.affine hs.A_zero hs.smooth
    (p := (normSeminorm ℝ Y₁).comp (J : Y →ₗ[ℝ] Y₁)) lowk hs.lip₁
  obtain ⟨K2, hK2, δ2, hδ2, act2⟩ := act_affine hs.affine hs.A_zero hs.smooth
    (p := (normSeminorm ℝ Y₂).comp ((J₁.comp J : Y →L[ℝ] Y₂) : Y →ₗ[ℝ] Y₂))
    (fun u => (h₂.J₁_norm _).trans (lowk u)) hs.lip₂
  -- the step `n`
  have hgap : ∀ᶠ n : ℕ in atTop, 2 * ρa ^ n ≤ ρb ^ n := by
    have hq : 1 < ρb / ρa := (one_lt_div hR.ρ_pos).2 ha.2
    filter_upwards [(tendsto_pow_atTop_atTop_of_one_lt hq).eventually_ge_atTop 2] with n hn
    rwa [div_pow, le_div_iff₀ (pow_pos hR.ρ_pos n)] at hn
  obtain ⟨n, ⟨⟨⟨hyp, hdiff⟩, hsplit⟩, hgap⟩, hn0⟩ :=
    ((((hyp.and hdiff).and hsplit).and hgap).and (eventually_gt_atTop 0)).exists
  obtain ⟨C0, ε0, hyp⟩ := hyp
  obtain ⟨C1, ε1, -, hε1, hdiff⟩ := hdiff
  obtain ⟨Cs, hsplit⟩ := hsplit
  obtain ⟨εc, hεc, hconj⟩ := hs.conj n
  set C := |C0| + |C1| + |Cs| + K0 + K1 + K2 + ‖π₂‖ + ‖σ‖ with hC
  have hC0 : 0 ≤ C := by positivity
  have big : C0 ≤ C ∧ C1 ≤ C ∧ Cs ≤ C ∧ K0 ≤ C ∧ K1 ≤ C ∧ K2 ≤ C ∧ ‖π₂‖ ≤ C ∧ ‖σ‖ ≤ C := by
    have := le_abs_self C0; have := le_abs_self C1; have := le_abs_self Cs
    have := abs_nonneg C0; have := abs_nonneg C1; have := abs_nonneg Cs
    have := norm_nonneg π₂; have := norm_nonneg σ
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> linarith
  obtain ⟨b0, b1, bs, bK0, bK1, bK2, bπ, bσ⟩ := big
  set ε := min (min ε0 ε1) (min (min δ0 δ1) (min δ2 εc)) with hε
  have hε0 : 0 < ε := by
    have := hyp.ε₁_pos
    positivity
  have small : ε ≤ ε0 ∧ ε ≤ ε1 ∧ ε ≤ δ0 ∧ ε ≤ δ1 ∧ ε ≤ δ2 ∧ ε ≤ εc := by
    have := le_refl ε
    conv at this => rhs; rw [hε]
    simp only [le_min_iff] at this; tauto
  obtain ⟨s0', s1', sd0, sd1, sd2, sc⟩ := small
  have H0 := hyp.mono b0 hε0 s0'
  have Hd := hdiff C b1 ε s1'
  set D := mkSystem Φ T Pr J h.J_inj c Psi P n with hD
  have Hsym : SymHyp D ((normSeminorm ℝ Y₂).comp ((J₁.comp J : Y →L[ℝ] Y₂) : Y →ₗ[ℝ] Y₂)) A
      ((a ^ n : Γ →L[ℝ] Γ) : Γ →ₗ[ℝ] Γ).toAddMonoidHom (σ : Γ →ₗ[ℝ] Y) (π : Y →ₗ[ℝ] Γ) C ε :=
    { C_nonneg := hC0
      ε_pos := hε0
      A_zero := hs.A_zero
      A_add := hs.A_add
      conj := fun g u hu => by
        show Φ^[n] (A g u) = A ((a ^ n : Γ →L[ℝ] Γ) g) (Φ^[n] u)
        rw [FunLike.coe_pow_eq_iterate]
        exact hconj g u (hu.trans sc)
      A_M := fun g u hu => hs.A_c g u hu
      proper := hs.proper
      act := act0 C bK0 ε sd0
      act1 := act1 C bK1 ε sd1
      act2 := act2 C bK2 ε sd2
      π_σ := hπσ
      π_low2 := fun u => (π₂.le_opNorm _).trans (mul_le_mul_of_nonneg_right bπ (norm_nonneg _))
      σ_le := fun g => (σ.le_opNorm g).trans (mul_le_mul_of_nonneg_right bσ (norm_nonneg _))
      π_Pr := hπP
      Pr_σ := hPσ }
  have Hs : SliceSplit D ((normSeminorm ℝ Y₂).comp ((J₁.comp J : Y →L[ℝ] Y₂) : Y →ₗ[ℝ] Y₂))
      (σ : Γ →ₗ[ℝ] Y) (π : Y →ₗ[ℝ] Γ) e Ps (ρb ^ n) C :=
    hsplit C bs D (fun _ => by rfl) (fun _ => by rfl) (fun _ => by rfl)
  -- transversality: the component in `E` of the directions is injective
  let w : ℝ × Θ →ₗ[ℝ] Y := (LinearMap.fst ℝ ℝ Θ).smulRight Y₀ + (G₀ : Θ →ₗ[ℝ] Y) ∘ₗ LinearMap.snd ℝ ℝ Θ
  let M : ℝ × Θ →ₗ[ℝ] E := Ps ∘ₗ (qc σ π Pr : Y →ₗ[ℝ] Y) ∘ₗ w
  have hM : LinearMap.ker M = ⊥ := by
    refine (Submodule.eq_bot_iff _).2 fun p hp => ?_
    set x := qc σ π Pr (w p) with hx
    have hx' : x = Pr (w p) - σ (π (Pr (w p))) := by rw [hx, qc_apply]
    have hxπ : π x = 0 := by rw [hx', map_sub, hπσ, sub_self]
    have hxP : Pr x = x := by rw [hx', map_sub, h.level.idem, hPσ]
    obtain ⟨B, hB, hdec⟩ := hker x hxP hxπ hp
    have hTm : ∀ (m : ℕ) g, (T ^ m) (σ g) = σ (a^[m] g) := fun m => by
      induction m with
      | zero => exact fun g => rfl
      | succ m ih =>
        intro g
        rw [pow_succ]; show (T ^ m) (T (σ g)) = _
        rw [hTσ, ih, Function.iterate_succ_apply]
    have key : ∀ m : ℕ, ‖(T ^ m) (Pr (p.1 • Y₀ + G₀ p.2))
        - σ (a^[m] (π (Pr (w p))) + π ((T ^ m) x))‖ ≤ B * ρ₁ ^ m := fun m => by
      have e : (T ^ m) (Pr (p.1 • Y₀ + G₀ p.2)) - σ (a^[m] (π (Pr (w p))) + π ((T ^ m) x))
          = (T ^ m) x - σ (π ((T ^ m) x)) := by
        have ex : (T ^ m) x = (T ^ m) (Pr (w p)) - σ (a^[m] (π (Pr (w p)))) := by
          rw [← hTm, ← map_sub, ← hx']
        rw [map_add σ, ← sub_sub]
        exact congrArg (fun z => z - σ (π ((T ^ m) x))) ex.symm
      rw [e]
      refine (hdec m).trans (mul_le_mul_of_nonneg_left ?_ hB)
      exact pow_le_pow_left₀ (hρ0.trans hb0).le hb.2.le m
    obtain ⟨k1, k2⟩ := hU.indep p.1 p.2 _ B key
    exact Prod.ext k1 k2
  obtain ⟨κ, hκ, hanti⟩ := LinearMap.exists_antilipschitzWith M hM
  have hU' : FamilyMod D (σ : Γ →ₗ[ℝ] Y) (π : Y →ₗ[ℝ] Γ) Ps U y Y₀ G₀ C' ε' := by
    refine ⟨hU.C_nonneg, hU.ε_pos, hU.mem, hU.size, ⟨(2 * κ : ℝ)⁻¹, by
      have : (0 : ℝ) < κ := hκ
      positivity, fun t θ => ?_⟩, hU.line⟩
    have a1 := hanti.le_mul_dist (t, θ) 0
    rw [dist_zero_right, map_zero, dist_zero_right, Prod.norm_def, Real.norm_eq_abs] at a1
    have e : M (t, θ) = Ps (D.Pr (t • Y₀ + G₀ θ) - σ (π (D.Pr (t • Y₀ + G₀ θ)))) := by
      show Ps (qc σ π Pr (t • Y₀ + G₀ θ)) = _
      rw [qc_apply]; rfl
    show _ ≤ ‖Ps (D.Pr (t • Y₀ + G₀ θ) - σ (π (D.Pr (t • Y₀ + G₀ θ))))‖
    rw [← e]
    have hκ' : (0 : ℝ) < κ := hκ
    have a2 := le_max_left |t| ‖θ‖
    have a3 := le_max_right |t| ‖θ‖
    rw [inv_mul_le_iff₀ (by positivity)]
    calc |t| + ‖θ‖ ≤ 2 * max |t| ‖θ‖ := by linarith
      _ ≤ 2 * (κ * ‖M (t, θ)‖) := by gcongr
      _ = _ := by ring
  obtain ⟨ν₀, hν₀, H⟩ := tube_closed H0 Hd Hsym Hs hgap hU' ⟨hU.U_cont, hU.ball_closed⟩
  refine ⟨ν₀, hν₀, fun ν hν => ?_⟩
  obtain ⟨K, hsub, hcl, hthin⟩ := H ν hν (fun _ => ν) (fun _ => le_rfl) ⟨max ν 0, fun m =>
    (le_max_left ν 0).trans (le_mul_of_one_le_right (le_max_right _ _)
      (one_le_pow₀ (one_le_pow₀ hb1.le)))⟩
  refine ⟨K, fun z hz => hsub ?_, hcl, hthin⟩
  obtain ⟨hz1, θ, hθ, ho⟩ := hz
  refine ⟨hz1, θ, hθ, fun m => ?_⟩
  show ∃ g, ‖A g ((Φ^[n])^[m] (U θ z))‖ ≤ ν
  rw [← Function.iterate_mul]
  exact ho (n * m)

/-! ## Consequences: nowhere dense, shy, probability zero -/

/-- A closed line-thin set is nowhere dense. -/
lemma nowhereDense_of_thin {S K : Set W} {y : W} (hS : S ⊆ K) (hK : IsClosed K)
    (ht : LineThin K y) : IsNowhereDense S := by
  have : IsNowhereDense K := by rw [IsNowhereDense, hK.closure_eq]; exact ht.interior_empty
  exact this.mono hS

/-- **Probability zero, any noise with an atomless component in the direction `y`.** The noise is
`z w + t y` with `t` independent of `w`. -/
lemma null_noise [SecondCountableTopology W] [MeasurableSpace W] [BorelSpace W] {S K : Set W} {y : W}
    (hS : S ⊆ K) (hK : IsClosed K) (ht : LineThin K y) {Ω : Type*} [MeasurableSpace Ω]
    (ρ : Measure Ω) [SFinite ρ] (ν : Measure ℝ) [SFinite ν] [NullSingletonClass ν] {z : Ω → W}
    (hz : Measurable z) : ((ρ.prod ν).map fun p => z p.1 + p.2 • y) S = 0 :=
  measure_mono_null hS (null_of_countable_lines ρ ν hz hK.measurableSet
    fun x => (ht.subsingleton x).countable)

/-- **Probability zero, Gaussian noise.** `y` is in the Cameron–Martin space of `μ`. Every translate
is allowed. -/
lemma null_gaussian [CompleteSpace W] [SecondCountableTopology W] [MeasurableSpace W] [BorelSpace W]
    {S K : Set W} {y : W} (hS : S ⊆ K) (hK : IsClosed K) (ht : LineThin K y)
    (μ : Measure W) [IsGaussian μ] {f : W → ℝ} (hy : CMPair μ y f) (b : W) :
    μ ((fun x => x + b) ⁻¹' S) = 0 := by
  refine measure_mono_null (preimage_mono hS) ?_
  by_cases h0 : y = 0
  · have : K = ∅ := eq_empty_of_forall_notMem fun z hz =>
      one_ne_zero (ht z 1 hz (by rwa [h0, smul_zero, add_zero]))
    rw [this, preimage_empty, measure_empty]
  exact hy.translate_null h0 hK.measurableSet
    (fun x => (ht.subsingleton x).countable.measure_zero _) b

/-- **From the hypotheses to probability zero** (one theorem). -/
theorem main [CompleteSpace Y] [CompleteSpace Y₁] [CompleteSpace Y₂] [FiniteDimensional ℝ Γ]
    [FiniteDimensional ℝ Θ] [CompleteSpace W] [SecondCountableTopology W] [MeasurableSpace W]
    [BorelSpace W]
    (h : Reduced₀ Φ T Pr T₁ Pr₁ J J₁ c R c₁ R₁ jQ₁ ρ₀)
    (h₂ : Second Φ T Pr T₂ Pr₂ J J₁ J₂ c R c₂ R₂ jQ₂ ρ₀)
    {A : Γ → Y → Y} {L : Γ → Y →ₗ[ℝ] Y} {s : Γ → Y} {a : Γ →L[ℝ] Γ}
    (hs : AffineSym Φ c J J₁ Pr₁ Pr₂ A L s a)
    {U : Θ → W → Y} {y : W} {Y₀ : Y} {G₀ : Θ →L[ℝ] Y} {C' ε' : ℝ}
    (hU : Data T Pr J c (fderiv ℝ s 0) U y Y₀ G₀ ρ₁ C' ε') (h01 : ρ₀ < ρ₁) (h1 : 1 < ρ₁)
    (μ : Measure W) [IsGaussian μ] {f : W → ℝ} (hy : CMPair μ y f) :
    ∃ ν₀ > 0, ∀ ν ≤ ν₀, IsNowhereDense (BadSet Φ A U ν) ∧ Shy (BadSet Φ A U ν) ∧
      ∀ b : W, μ ((fun x => x + b) ⁻¹' BadSet Φ A U ν) = 0 := by
  obtain ⟨ν₀, hν₀, H⟩ := thin h h₂ hs hU h01 h1
  refine ⟨ν₀, hν₀, fun ν hν => ?_⟩
  obtain ⟨K, hsub, hcl, ht⟩ := H ν hν
  refine ⟨nowhereDense_of_thin hsub hcl ht, ?_, null_gaussian hsub hcl ht μ hy⟩
  obtain ⟨m, p1, p2, S', p3, p4, p5⟩ := ht.shy hcl.measurableSet
  exact ⟨m, p1, p2, S', hsub.trans p3, p4, p5⟩

end Assemble

#print axioms Assemble.stable_set
#print axioms Assemble.slice_split
#print axioms Assemble.act_affine
#print axioms Assemble.thin
#print axioms Assemble.main
#print axioms Assemble.null_noise
#print axioms Assemble.null_gaussian
