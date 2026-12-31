import Mathlib

/-! # (5.4), (5.5), (5.8) from an energy inequality and product estimates

INTERIOR_PROOF.md 5.2 and 5.5 derive these estimates from (a) the energy inequality for the linear
system whose coefficients depend on a small solution, and (b) product estimates in Sobolev spaces.
This file proves the derivation in an abstract form.

* `Y`: states `(U, ∂_τU)`. `n₀ ≥ n₁ ≥ n₂` are the norms of `X^k`, `X^{k-1}`, `X^{k-2}`.
* `G`: sources. `s₁ ≥ s₂` are the norms of `H^{k-2}`, `H^{k-3}`.
* `τ`: the time interval `[0, T]`, with first time `a` and last time `b`. Its structure is not used.
* `Sol W f`: "`W` solves the linearized system with source `f`".
* `B t v w`: the quasilinear perturbation, linear in `w`: `-(G(v) - G₁)∂²w + b(v)∂w + …`, after
  division by the coefficient of `∂_τ²`. The nonlinear system is `Sol U (B(U) U)`. -/

namespace Spectral

variable {τ Y G : Type*} [AddCommGroup Y] [Module ℝ Y] [AddCommGroup G] [Module ℝ G]

structure EnergyHyp (Sol : (τ → Y) → (τ → G) → Prop) (B : τ → Y → Y →+ G) (a : τ)
    (n₀ n₁ n₂ : Seminorm ℝ Y) (s₁ s₂ : Seminorm ℝ G) (C ε : ℝ) : Prop where
  C_nonneg : 0 ≤ C
  ε_pos : 0 < ε
  n10 : ∀ u, n₁ u ≤ n₀ u
  s21 : ∀ f, s₂ f ≤ s₁ f
  sub : ∀ (W W' : τ → Y) (f f' : τ → G), Sol W f → Sol W' f' → Sol (fun t => W t - W' t) (fun t => f t - f' t)
  B_zero : ∀ t w, B t 0 w = 0
  /-- Energy inequality at level `k-1` for the system with coefficients at `V`, uniform for
  `‖V‖_k ≤ ε`. `V` must be a solution of the nonlinear system: for an arbitrary function of time the
  coefficients have no time derivative, and the inequality is false for wave equations. `m` bounds the source (in place of its time integral; `C` contains `T`). -/
  energy₁ : ∀ (V W : τ → Y) (f : τ → G) (m : ℝ), Sol V (fun t => B t (V t) (V t)) →
    (∀ t, n₀ (V t) ≤ ε) → Sol W (fun t => B t (V t) (W t) + f t) →
    (∀ t, s₁ (f t) ≤ m) → ∀ t, n₁ (W t) ≤ C * (n₁ (W a) + m)
  /-- Energy inequality at level `k-2`, for the linearized system only. -/
  energy₂ : ∀ (W : τ → Y) (f : τ → G) (m : ℝ), Sol W f → (∀ t, s₂ (f t) ≤ m) → ∀ t, n₂ (W t) ≤ C * (n₂ (W a) + m)
  /-- `‖(G(v) - G(v'))∂²w‖_{H^{k-2}} ≤ C ‖v - v'‖_{k-1} ‖w‖_k`. -/
  prod₁ : ∀ t v v' w, n₀ v ≤ ε → n₀ v' ≤ ε → s₁ (B t v w - B t v' w) ≤ C * n₁ (v - v') * n₀ w
  /-- `‖(G(v) - G₁)∂²w‖_{H^{k-3}} ≤ C ‖v‖_k ‖w‖_{k-1}`. -/
  prod₂ : ∀ t v w, n₀ v ≤ ε → s₂ (B t v w) ≤ C * n₀ v * n₁ w

/-- The solution operators. Local well-posedness (A) and the bound (2.5) **at level `k` only**. -/
structure FlowHyp (Sol : (τ → Y) → (τ → G) → Prop) (B : τ → Y → Y →+ G) (a : τ)
    (n₀ : Seminorm ℝ Y) (nl li : Y → τ → Y) (K ε₁ : ℝ) : Prop where
  K_nonneg : 0 ≤ K
  ε₁_pos : 0 < ε₁
  nl_init : ∀ u, nl u a = u
  nl_sol : ∀ u, n₀ u ≤ ε₁ → Sol (nl u) (fun t => B t (nl u t) (nl u t))
  nl_bound : ∀ u, n₀ u ≤ ε₁ → ∀ t, n₀ (nl u t) ≤ K * n₀ u           -- (2.5) at level `k`
  li_init : ∀ u, li u a = u
  li_sol : ∀ u, Sol (li u) (fun _ => 0)

section
variable {Sol : (τ → Y) → (τ → G) → Prop} {B : τ → Y → Y →+ G} {a : τ}
  {n₀ n₁ n₂ : Seminorm ℝ Y} {s₁ s₂ : Seminorm ℝ G} {C ε K ε₁ : ℝ} {nl li : Y → τ → Y}

/-- If `x` is bounded and each bound `m` can be improved to `A + m/2`, then `x ≤ 2A`. -/
lemma absorb [Nonempty τ] {x : τ → ℝ} {A M : ℝ} (hM : ∀ t, x t ≤ M)
    (h : ∀ m, (∀ t, x t ≤ m) → ∀ t, x t ≤ A + m / 2) (t : τ) : x t ≤ 2 * A := by
  have hb : BddAbove (Set.range x) := ⟨M, by rintro _ ⟨t, rfl⟩; exact hM t⟩
  have h1 := ciSup_le (h (⨆ t, x t) fun t => le_ciSup hb t)
  linarith [le_ciSup hb t]

/-- **(5.5) in Lipschitz form**, for all times, on a small ball of `X^k`:
`‖U(t) - U'(t)‖_{k-1} ≤ 2C ‖u - u'‖_{k-1}`. With `u' = 0` it contains (2.5) at level `k-1`. -/
theorem lipschitz₁ (h : EnergyHyp Sol B a n₀ n₁ n₂ s₁ s₂ C ε) (hF : FlowHyp Sol B a n₀ nl li K ε₁) :
    ∃ ε₂ > 0, ε₂ ≤ ε₁ ∧ K * ε₂ ≤ ε ∧ ∀ u u', n₀ u ≤ ε₂ → n₀ u' ≤ ε₂ → ∀ t,
      n₁ (nl u t - nl u' t) ≤ 2 * (C * n₁ (u - u')) := by
  have hC := h.C_nonneg
  have hK := hF.K_nonneg
  have h1 := hF.ε₁_pos
  have h2 := h.ε_pos
  set d := 2 * (C * C) * K + K / ε + 1 / ε₁ + 1 with hd
  have hd0 : 0 < d := by positivity
  have key : ∀ x : ℝ, 0 ≤ x → x ≤ d → x * (1 / d) ≤ 1 := fun x _ hx => by
    rw [mul_one_div, div_le_one hd0]; exact hx
  have p1 : 0 ≤ 2 * (C * C) * K := by positivity
  have p2 : 0 ≤ K / ε := by positivity
  have p3 : 0 ≤ 1 / ε₁ := by positivity
  refine ⟨1 / d, by positivity, ?_, ?_, fun u u' hu hu' t => ?_⟩
  · have := key (1 / ε₁) p3 (by linarith)
    rw [one_div_mul_eq_div, div_le_one h1] at this; exact this
  · have := key (K / ε) p2 (by linarith)
    rw [div_mul_eq_mul_div, div_le_one h2] at this; exact this
  have e1 : 1 / d ≤ ε₁ := by
    have := key (1 / ε₁) p3 (by linarith)
    rw [one_div_mul_eq_div, div_le_one h1] at this; exact this
  have e2 : K * (1 / d) ≤ ε := by
    have := key (K / ε) p2 (by linarith)
    rw [div_mul_eq_mul_div, div_le_one h2] at this; exact this
  have e3 : C * C * (K * (1 / d)) ≤ 1 / 2 := by
    have := key (2 * (C * C) * K) p1 (by linarith)
    linarith
  have b1 : ∀ t, n₀ (nl u t) ≤ K * (1 / d) := fun t =>
    (hF.nl_bound u (hu.trans e1) t).trans (by gcongr)
  have b2 : ∀ t, n₀ (nl u' t) ≤ K * (1 / d) := fun t =>
    (hF.nl_bound u' (hu'.trans e1) t).trans (by gcongr)
  have hsol := h.sub _ _ _ _ (hF.nl_sol u (hu.trans e1)) (hF.nl_sol u' (hu'.trans e1))
  have hsol' : Sol (fun t => nl u t - nl u' t) (fun t => B t (nl u t) (nl u t - nl u' t)
      + (B t (nl u t) (nl u' t) - B t (nl u' t) (nl u' t))) := by
    refine cast (congrArg (Sol _) ?_) hsol
    funext t; rw [map_sub]; abel
  have : Nonempty τ := ⟨a⟩
  refine absorb (x := fun t => n₁ (nl u t - nl u' t)) (M := 2 * (K * (1 / d))) (fun t => ?_)
    (fun m hm t => ?_) t
  · refine (map_sub_le_add n₁ _ _).trans ?_
    linarith [(h.n10 (nl u t)).trans (b1 t), (h.n10 (nl u' t)).trans (b2 t)]
  · have hm0 : 0 ≤ m := (apply_nonneg _ _).trans (hm t)
    refine (h.energy₁ (nl u) _ _ (C * m * (K * (1 / d))) (hF.nl_sol u (hu.trans e1)) (fun t => (b1 t).trans e2) hsol'
      (fun t => ?_) t).trans ?_
    · refine (h.prod₁ t _ _ _ ((b1 t).trans e2) ((b2 t).trans e2)).trans ?_
      have := hm t
      gcongr
      exact b2 t
    · have := mul_le_mul_of_nonneg_right e3 hm0
      simp only [hF.nl_init]
      linarith

/-- **(5.4)**: `‖F(u) - Su‖_{k-1} ≤ C' ‖u‖_{k-1} ‖u‖_k`. -/
theorem quadratic (h : EnergyHyp Sol B a n₀ n₁ n₂ s₁ s₂ C ε) (hF : FlowHyp Sol B a n₀ nl li K ε₁) :
    ∃ C' ≥ 0, ∃ ε₂ > 0, ∀ u, n₀ u ≤ ε₂ → ∀ t, n₁ (nl u t - li u t) ≤ C' * n₁ u * n₀ u := by
  have hC := h.C_nonneg
  have hK := hF.K_nonneg
  obtain ⟨ε₂, h2, h21, hKε, hlip⟩ := lipschitz₁ h hF
  refine ⟨C * (C * (2 * C) * K), by positivity, ε₂, h2, fun u hu t => ?_⟩
  have hb : ∀ t, n₀ (nl u t) ≤ K * n₀ u := hF.nl_bound u (hu.trans h21)
  have hbε : ∀ t, n₀ (nl u t) ≤ ε := fun t => (hb t).trans (le_trans (by gcongr) hKε)
  -- the zero solution
  have hz : ∀ t, n₁ (nl 0 t) = 0 := fun t => by
    have := hF.nl_bound 0 (by rw [map_zero]; exact hF.ε₁_pos.le) t
    rw [map_zero, mul_zero] at this
    exact le_antisymm ((h.n10 _).trans this) (apply_nonneg _ _)
  have hl : ∀ t, n₁ (nl u t) ≤ 2 * (C * n₁ u) := fun t => by
    have e1 := hlip u 0 hu (by rw [map_zero]; exact h2.le) t
    rw [sub_zero] at e1
    have e2 := map_add_le_add n₁ (nl u t - nl 0 t) (nl 0 t)
    rw [sub_add_cancel, hz] at e2
    linarith
  have hsol := h.sub _ _ _ _ (hF.nl_sol u (hu.trans h21)) (hF.li_sol u)
  have h00 : Sol (fun _ => 0) (fun t => B t 0 0) := by
    simpa only [sub_self, h.B_zero] using h.sub _ _ _ _ (hF.li_sol u) (hF.li_sol u)
  have := h.energy₁ (fun _ => 0) _ (fun t => B t (nl u t) (nl u t))
    (C * (2 * (C * n₁ u)) * (K * n₀ u)) h00 (fun t => by rw [map_zero]; exact h.ε_pos.le)
    (by simpa only [h.B_zero, zero_add, sub_zero] using hsol) (fun t => by
      have := h.prod₁ t (nl u t) 0 (nl u t) (hbε t) (by rw [map_zero]; exact h.ε_pos.le)
      rw [h.B_zero, sub_zero, sub_zero] at this
      refine this.trans ?_
      have := hl t
      gcongr
      exact hb t) t
  rw [hF.nl_init, hF.li_init, sub_self, map_zero, zero_add] at this
  exact this.trans (le_of_eq (by ring))

/-- **(5.8)**: `‖F(u) - F(u') - S(u - u')‖_{k-2} ≤ C' (‖u‖_k + ‖u'‖_k) ‖u - u'‖_{k-1}`.
The proof uses the Lipschitz bound at level `k-1` for all times (`lipschitz₁`). -/
theorem difference (h : EnergyHyp Sol B a n₀ n₁ n₂ s₁ s₂ C ε) (hF : FlowHyp Sol B a n₀ nl li K ε₁) :
    ∃ C' ≥ 0, ∃ ε₂ > 0, ∀ u u', n₀ u ≤ ε₂ → n₀ u' ≤ ε₂ → ∀ t,
      n₂ (nl u t - nl u' t - li (u - u') t) ≤ C' * (n₀ u + n₀ u') * n₁ (u - u') := by
  have hC := h.C_nonneg
  have hK := hF.K_nonneg
  obtain ⟨ε₂, h2, h21, hKε, hlip⟩ := lipschitz₁ h hF
  refine ⟨C * (C * K * (2 * C)), by positivity, ε₂, h2, fun u u' hu hu' t => ?_⟩
  have hb : ∀ v, n₀ v ≤ ε₂ → ∀ t, n₀ (nl v t) ≤ K * n₀ v := fun v hv =>
    hF.nl_bound v (hv.trans h21)
  have hbε : ∀ v, n₀ v ≤ ε₂ → ∀ t, n₀ (nl v t) ≤ ε := fun v hv t =>
    (hb v hv t).trans (le_trans (by gcongr) hKε)
  set δ := n₁ (u - u') with hδ
  have hδ0 : 0 ≤ δ := apply_nonneg _ _
  have hsol := h.sub _ _ _ _ (h.sub _ _ _ _ (hF.nl_sol u (hu.trans h21))
    (hF.nl_sol u' (hu'.trans h21))) (hF.li_sol (u - u'))
  have := h.energy₂ _ _ (C * (K * (n₀ u + n₀ u')) * (2 * (C * δ))) hsol (fun t => by
    have e : B t (nl u t) (nl u t) - B t (nl u' t) (nl u' t) - 0
        = B t (nl u t) (nl u t - nl u' t) + (B t (nl u t) (nl u' t) - B t (nl u' t) (nl u' t)) := by
      rw [map_sub]; abel
    rw [e]
    have e1 : s₂ (B t (nl u t) (nl u t - nl u' t)) ≤ C * (K * n₀ u) * (2 * (C * δ)) := by
      refine (h.prod₂ t _ _ (hbε u hu t)).trans ?_
      have := hlip u u' hu hu' t
      have := hb u hu t
      gcongr
    have e2 : s₂ (B t (nl u t) (nl u' t) - B t (nl u' t) (nl u' t))
        ≤ C * (2 * (C * δ)) * (K * n₀ u') := by
      refine ((h.s21 _).trans (h.prod₁ t _ _ _ (hbε u hu t) (hbε u' hu' t))).trans ?_
      have := hlip u u' hu hu' t
      have := hb u' hu' t
      gcongr
    refine (map_add_le_add s₂ _ _).trans ((add_le_add e1 e2).trans (le_of_eq (by ring)))) t
  rw [hF.nl_init, hF.nl_init, hF.li_init, sub_self, map_zero, zero_add] at this
  exact this.trans (le_of_eq (by ring))

/-- **The fields `quad`, `cont` of `Reduced` and `diff2` of `Reduced₂`** (`Interior/Levels*.lean`) for
one `n`, if `Φⁿ` and `Tⁿ` are the solution operators at the last time `b` of an interval. The
composition of `n` half periods is not needed: use the interval `[0, 2πn]`. -/
theorem fields_of_energy {Y Y₁ Y₂ : Type*} [NormedAddCommGroup Y] [NormedSpace ℝ Y]
    [NormedAddCommGroup Y₁] [NormedSpace ℝ Y₁] [NormedAddCommGroup Y₂] [NormedSpace ℝ Y₂]
    {J : Y →L[ℝ] Y₁} {J₁ : Y₁ →L[ℝ] Y₂} {Sol : (τ → Y) → (τ → G) → Prop} {B : τ → Y → Y →+ G}
    {nl li : Y → τ → Y} {F S : Y → Y} (b : τ)
    (h : EnergyHyp Sol B a (normSeminorm ℝ Y) ((normSeminorm ℝ Y₁).comp (J : Y →ₗ[ℝ] Y₁))
      ((normSeminorm ℝ Y₂).comp ((J₁.comp J : Y →L[ℝ] Y₂) : Y →ₗ[ℝ] Y₂)) s₁ s₂ C ε)
    (hF : FlowHyp Sol B a (normSeminorm ℝ Y) nl li K ε₁)
    (hb : ∀ u, nl u b = F u) (hb' : ∀ u, li u b = S u) :
    (∃ C ≥ 0, ∃ ε > 0, ∀ u, ‖u‖ ≤ ε → ‖J (F u - S u)‖ ≤ C * ‖J u‖ * ‖u‖) ∧
    (∃ ε > 0, ∀ u, ‖u‖ ≤ ε → ∀ η > 0, ∃ δ > 0, ∀ u', ‖u'‖ ≤ ε →
      ‖J (u' - u)‖ < δ → ‖J (F u' - F u)‖ < η) ∧
    ∃ C ≥ 0, ∃ ε > 0, ∀ u u', ‖u‖ ≤ ε → ‖u'‖ ≤ ε →
      ‖J₁ (J (F u - F u' - S (u - u')))‖ ≤ C * (‖u‖ + ‖u'‖) * ‖J (u - u')‖ := by
  obtain ⟨C₁, hC₁, e₁, he₁, h1⟩ := quadratic h hF
  obtain ⟨e₂, he₂, -, -, h2⟩ := lipschitz₁ h hF
  obtain ⟨C₃, hC₃, e₃, he₃, h3⟩ := difference h hF
  have hC := h.C_nonneg
  refine ⟨⟨C₁, hC₁, e₁, he₁, fun u hu => ?_⟩, ⟨e₂, he₂, fun u hu η hη =>
    ⟨η / (2 * C + 1), by positivity, fun u' hu' hd => ?_⟩⟩, C₃, hC₃, e₃, he₃, fun u u' hu hu' => ?_⟩
  · have := h1 u hu b; rw [hb, hb'] at this; exact this
  · have h4 := h2 u' u hu' hu b
    rw [hb, hb] at h4
    have h5 : ‖J (F u' - F u)‖ ≤ 2 * (C * ‖J (u' - u)‖) := h4
    rw [lt_div_iff₀ (by positivity)] at hd
    have := norm_nonneg (J (u' - u))
    exact h5.trans_lt (lt_of_le_of_lt (b := ‖J (u' - u)‖ * (2 * C + 1)) (by linarith) hd)
  · have := h3 u u' hu hu' b; rw [hb, hb, hb'] at this; exact this

end

/-! ## Consistency: one explicit Euler step of `u' = u²` -/

namespace EnergyExample

/-- Times `0` (`false`) and `1` (`true`); `W(1) = W(0) + f(0)`. -/
def Sol (W f : Bool → ℝ) : Prop := W true = W false + f false
noncomputable def B (_ : Bool) (v : ℝ) : ℝ →+ ℝ := AddMonoidHom.mulLeft v
def nl (u : ℝ) (t : Bool) : ℝ := bif t then u + u * u else u
def li (u : ℝ) (_ : Bool) : ℝ := u
noncomputable abbrev N : Seminorm ℝ ℝ := normSeminorm ℝ ℝ

theorem energyHyp : EnergyHyp Sol B false N N N N N 2 1 where
  C_nonneg := by norm_num
  ε_pos := one_pos
  n10 _ := le_rfl
  s21 _ := le_rfl
  sub W W' f f' h h' := by
    show W true - W' true = W false - W' false + (f false - f' false)
    have h : W true = W false + f false := h
    have h' : W' true = W' false + f' false := h'
    rw [h, h']; ring
  B_zero _ w := zero_mul w
  energy₁ V W f m _ hV hW hf t := by
    have hW : W true = W false + (V false * W false + f false) := hW
    have h1 : |V false| ≤ 1 := hV false
    have h2 : |f false| ≤ m := hf false
    show |W t| ≤ 2 * (|W false| + m)
    have h3 := abs_nonneg (W false)
    have h4 := (abs_nonneg _).trans h2
    cases t with
    | false => linarith
    | true =>
      rw [hW]
      have h5 := abs_add_le (W false) (V false * W false + f false)
      have h6 := abs_add_le (V false * W false) (f false)
      have h7 : |V false * W false| ≤ 1 * |W false| := by
        rw [abs_mul]; exact mul_le_mul_of_nonneg_right h1 h3
      linarith
  energy₂ W f m hW hf t := by
    have hW : W true = W false + f false := hW
    have h2 : |f false| ≤ m := hf false
    show |W t| ≤ 2 * (|W false| + m)
    have h3 := abs_nonneg (W false)
    have h4 := (abs_nonneg _).trans h2
    cases t with
    | false => linarith
    | true => rw [hW]; have := abs_add_le (W false) (f false); linarith
  prod₁ _ v v' w _ _ := by
    show |v * w - v' * w| ≤ 2 * |v - v'| * |w|
    rw [← sub_mul, abs_mul]
    have : 0 ≤ |v - v'| * |w| := by positivity
    linarith
  prod₂ _ v w _ := by
    show |v * w| ≤ 2 * |v| * |w|
    rw [abs_mul]
    have : 0 ≤ |v| * |w| := by positivity
    linarith

theorem flowHyp : FlowHyp Sol B false N nl li 2 1 where
  K_nonneg := by norm_num
  ε₁_pos := one_pos
  nl_init _ := rfl
  nl_sol _ _ := rfl
  nl_bound u hu t := by
    have hu : |u| ≤ 1 := hu
    show |nl u t| ≤ 2 * |u|
    have h3 := abs_nonneg u
    cases t with
    | false => show |u| ≤ _; linarith
    | true =>
      show |u + u * u| ≤ _
      have h1 := abs_add_le u (u * u)
      rw [abs_mul] at h1
      have := mul_le_mul_of_nonneg_right hu h3
      linarith
  li_init _ := rfl
  li_sol u := (add_zero u).symm

theorem example_quadratic : ∃ C' ≥ 0, ∃ ε₂ > 0, ∀ u, N u ≤ ε₂ → ∀ t,
    N (nl u t - li u t) ≤ C' * N u * N u := quadratic energyHyp flowHyp
theorem example_difference : ∃ C' ≥ 0, ∃ ε₂ > 0, ∀ u u', N u ≤ ε₂ → N u' ≤ ε₂ → ∀ t,
    N (nl u t - nl u' t - li (u - u') t) ≤ C' * (N u + N u') * N (u - u') :=
  difference energyHyp flowHyp

end EnergyExample
end Spectral
