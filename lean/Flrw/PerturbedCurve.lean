import Flrw.VacuumSlice

/-! # Metrics comparable to Kasner metrics: hypotheses, limits of timelike curves, contracted curves

`KasnerOn S 𝔥` lists what the vacuum argument of `VacuumBoundary.lean` and `VacuumSlice.lean` uses. No
symmetry and no convergence of rescaled components is assumed.

`KasnerOn.follow` replaces the translations of the exact solution: a timelike curve is moved to a new start
point and contracted in space by a factor `1 - θ`, with `θ` of the size of the displacement in units of the
horizon radius. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {n : ℕ} {S M : Set (V n)} {𝔥 : Met n}

/-- **Kasner-like bounds on a set `S`** of points `(t,x)`, `t > 0`. The first group (`speed`, `cones`) concerns
only the light cones. The last field concerns the size of the metric in one coordinate direction. -/
structure KasnerOn (S : Set (V n)) (𝔥 : Met n) where
  /-- Upper exponents of the coordinate speeds: light moves in direction `j` with speed at most `C t^{-aⱼ}`.
  For a metric comparable to `t^{2pⱼ(x)}` in this direction and a bounded lapse, `aⱼ` is an upper bound of `pⱼ`
  on `S`. -/
  a : Fin n → ℝ
  /-- Constant of the speed bound. -/
  C : ℝ
  /-- Rate of the spatial variation of the light cones. -/
  e : ℝ
  /-- Constant of the spatial variation of the light cones. -/
  L : ℝ
  /-- The direction that expands toward the singularity. -/
  i : Fin n
  /-- Lower bound of the rate of this expansion. For a metric comparable to `t^{2pᵢ(x)}` in direction `i`,
  `-κ` is an upper bound of `pᵢ` on `S`. -/
  κ : ℝ
  /-- Constant of the expansion. -/
  c : ℝ
  /-- Any function of time. It bounds the lapse; no growth condition is made. -/
  Λ : ℝ → ℝ
  C_nonneg : 0 ≤ C
  L_nonneg : 0 ≤ L
  e_pos : 0 < e
  κ_pos : 0 < κ
  c_pos : 0 < c
  /-- Particle horizons: `aⱼ < 1`, so the coordinate speeds are integrable up to `t = 0`. One can always decrease
  `e`, so `aⱼ + e ≤ 1` is no additional restriction. -/
  a_le : ∀ j, a j + e ≤ 1
  /-- Future timelike vectors have coordinate speed at most `C t^{-aⱼ}` in direction `j`. -/
  speed : ∀ z ∈ S, ∀ v, FutAt 𝔥 z v → ∀ j, |v j.succ| ≤ C * z 0 ^ (-a j) * v 0
  /-- The light cones vary slowly in space: over a displacement of the size of the horizon, `|Δxⱼ| ~ t^{1-aⱼ}`,
  the cones at equal time change by a relative amount `O(t^e)`. Exactly: a timelike vector at `(t,x)` with its
  space part multiplied by `1 - θ` is timelike at `(t,x')`, if `θ ≥ L Σⱼ t^{aⱼ+e-1} |x'ⱼ - xⱼ|`. -/
  cones : ∀ z ∈ S, ∀ z' ∈ S, z' 0 = z 0 → ∀ θ : ℝ, 0 ≤ θ → θ < 1 →
    L * ∑ j : Fin n, z 0 ^ (a j + e - 1) * |z' j.succ - z j.succ| ≤ θ →
    ∀ v, FutAt 𝔥 z v → FutAt 𝔥 z' (vc (v 0) fun j => (1 - θ) * v j.succ)
  /-- Lower bound of the metric in direction `i`: `𝔥(w,w) ≥ c t^{-2κ} wᵢ²` for vectors `w` tangent to the slices
  `t = constant`. For other vectors a multiple of `(w⁰)²` is added. -/
  expand : ∀ z ∈ S, ∀ w : V n, c * (z 0 ^ (-κ) * w i.succ) ^ 2 ≤ 𝔥 z w w + Λ (z 0) * w 0 ^ 2

/-- `y` is in the chronological future of `x` in `(S,𝔥)`. -/
def Rel (𝔥 : Met n) (S : Set (V n)) (x y : V n) : Prop := ∃ γ, TL 𝔥 S γ x y

theorem Rel.time_lt {x y : V n} (h : Rel 𝔥 S x y) : x 0 < y 0 := by obtain ⟨γ, hγ⟩ := h; exact hγ.time_lt

namespace KasnerOn

/-- The bounds pass to subsets. -/
def mono (K : KasnerOn S 𝔥) {S' : Set (V n)} (h : S' ⊆ S) : KasnerOn S' 𝔥 :=
  { K with
    speed := fun z hz => K.speed z (h hz)
    cones := fun z hz z' hz' => K.cones z (h hz) z' (h hz')
    expand := fun z hz => K.expand z (h hz) }

variable (K : KasnerOn S 𝔥)
include K

theorem a_lt (j : Fin n) : K.a j < 1 := by linarith [K.a_le j, K.e_pos]

theorem spacelike (z : V n) (hz : z ∈ S) (w : V n) (hw : w 0 = 0) : 0 ≤ 𝔥 z w w := by
  have h1 := K.expand z hz w
  have h2 := mul_nonneg K.c_pos.le (sq_nonneg (z 0 ^ (-K.κ) * w K.i.succ))
  rw [hw] at h1; linarith

/-- `C t^{1-aⱼ}/(1-aⱼ)`: radius of the horizon in direction `j`. -/
noncomputable def rad (j : Fin n) (t : ℝ) : ℝ := K.C * ctime (K.a j) t

theorem rad_nonneg (j : Fin n) {t : ℝ} (ht : 0 ≤ t) : 0 ≤ K.rad j t :=
  mul_nonneg K.C_nonneg (div_nonneg (Real.rpow_nonneg ht _) (by linarith [K.a_lt j]))

theorem rad_mono (j : Fin n) {s t : ℝ} (hs : 0 ≤ s) (hst : s ≤ t) : K.rad j s ≤ K.rad j t := by
  have := K.a_lt j
  exact mul_le_mul_of_nonneg_left (div_le_div_of_nonneg_right (Real.rpow_le_rpow hs hst (by linarith))
    (by linarith)) K.C_nonneg

theorem rad_tendsto (j : Fin n) {ι : Type*} {l : Filter ι} {f : ι → ℝ} (hf : Tendsto f l (𝓝 0)) :
    Tendsto (fun s => K.rad j (f s)) l (𝓝 0) := by
  have := (ctime_tendsto (K.a_lt j) hf).const_mul K.C
  rwa [mul_zero] at this

theorem rad_continuous (j : Fin n) : Continuous (K.rad j) := by
  have := K.a_lt j
  exact continuous_const.mul ((Real.continuous_rpow_const (by linarith)).div_const _)

/-- **Integrated speed bound.** -/
theorem dx_le (hS : S ⊆ pos n) {γ : ℝ → V n} {x y : V n} (h : TL 𝔥 S γ x y) (j : Fin n) :
    |y j.succ - x j.succ| ≤ K.rad j (y 0) - K.rad j (x 0) := by
  let π : Fin (n + 1) → V n →L[ℝ] ℝ := fun i => ContinuousLinearMap.proj (R := ℝ) (φ := fun _ => ℝ) i
  have key : ∀ ε : ℝ, |ε| ≤ 1 → 0 ≤ (K.rad j (y 0) + ε * y j.succ) - (K.rad j (x 0) + ε * x j.succ) := by
    intro ε hε
    have hF : ∀ z : V n, 0 < z 0 → HasFDerivAt (fun z : V n => K.C * ctime (K.a j) (π 0 z) + ε * π j.succ z)
        (K.C • (z 0 ^ (-K.a j) • π 0) + ε • π j.succ) z := fun z hz =>
      ((HasDerivAt.comp_hasFDerivAt (f := π 0) z (hasDerivAt_ctime (K.a_lt j) hz) (π 0).hasFDerivAt).const_mul
        K.C).add ((π j.succ).hasFDerivAt.const_mul ε)
    have := h.length_le (Ω := fun _ => 0) (F := fun z : V n => K.C * ctime (K.a j) (π 0 z) + ε * π j.succ z)
      (fun t ht => (contDiffAt_const.mul (ContDiffAt.comp (g := ctime (K.a j)) (f := π 0) _
        (contDiffAt_ctime (hS (h.mem t ht))) (π 0).contDiff.contDiffAt)).add
          (contDiffAt_const.mul (π j.succ).contDiff.contDiffAt))
      (fun _ _ => le_rfl) (fun t ht v hv => by
        have h0 : 0 < γ t 0 := hS (h.mem t ht)
        rw [(hF _ h0).fderiv, zero_mul]
        change 0 ≤ K.C * (γ t 0 ^ (-K.a j) * v 0) + ε * v j.succ
        have h1 := K.speed _ (h.mem t ht) v hv j
        have h2 : |ε * v j.succ| ≤ |v j.succ| := by
          rw [abs_mul]; exact mul_le_of_le_one_left (abs_nonneg _) hε
        linarith [(abs_le.1 (h2.trans h1)).1])
    have e : length 𝔥 (fun _ => 0) γ = 0 := by simp [length]
    rw [e] at this; exact this
  have h1 := key 1 (by simp)
  have h2 := key (-1) (by simp)
  rw [abs_le]; constructor <;> linarith

/-! ## Limits -/

omit K in
/-- If the differences of `h` are bounded by the differences of `g`, and `g` converges, then `h` converges. -/
theorem exists_lim_of_dom {l : Filter ℝ} [l.NeBot] {g h : ℝ → ℝ} {G : ℝ} (hg : Tendsto g l (𝓝 G)) {s : Set ℝ}
    (hs : s ∈ l) (hd : ∀ x ∈ s, ∀ y ∈ s, |h x - h y| ≤ |g x - g y|) : ∃ H, Tendsto h l (𝓝 H) := by
  refine cauchy_map_iff_exists_tendsto.1 (Metric.cauchy_iff.2 ⟨inferInstance, fun ε hε => ?_⟩)
  have h1 := hg.eventually (Metric.ball_mem_nhds G (half_pos hε))
  refine ⟨h '' (s ∩ {x | g x ∈ Metric.ball G (ε / 2)}), image_mem_map (inter_mem hs h1), ?_⟩
  rintro _ ⟨x, ⟨hx, hx'⟩, rfl⟩ _ ⟨y, ⟨hy, hy'⟩, rfl⟩
  rw [Real.dist_eq]
  refine (hd x hx y hy).trans_lt ?_
  have a1 := abs_lt.1 (show |g x - G| < ε / 2 from hx')
  have a2 := abs_lt.1 (show |g y - G| < ε / 2 from hy')
  rw [abs_lt]; constructor <;> linarith [a1.1, a1.2, a2.1, a2.2]

theorem limit_of_time (hS : S ⊆ pos n) {l : Filter ℝ} [l.NeBot] {f : ℝ → V n} {a b : ℝ} (hl : Ioo a b ∈ l)
    (hf : ∀ s t : ℝ, a < s → s < t → t < b → Rel 𝔥 S (f s) (f t)) {T : ℝ} (hT : Tendsto (fun s => f s 0) l (𝓝 T)) :
    ∃ L, Tendsto f l (𝓝 L) := by
  have key : ∀ j : Fin n, ∃ H, Tendsto (fun s => f s j.succ) l (𝓝 H) := fun j => by
    refine exists_lim_of_dom (((K.rad_continuous j).tendsto T).comp hT) hl fun s hs t ht => ?_
    have aux : ∀ s t : ℝ, a < s → s < t → t < b →
        |f s j.succ - f t j.succ| ≤ |K.rad j (f s 0) - K.rad j (f t 0)| := fun s t h1 h2 h3 => by
      obtain ⟨γ, hγ⟩ := hf s t h1 h2 h3
      rw [abs_sub_comm (f s j.succ), abs_sub_comm (K.rad j _)]
      exact (K.dx_le hS hγ j).trans (le_abs_self _)
    rcases lt_trichotomy s t with h | h | h
    · exact aux s t hs.1 h ht.2
    · rw [h]; simp
    · have := aux t s ht.1 h hs.2
      rw [abs_sub_comm, abs_sub_comm (K.rad j _)] at this; exact this
  choose L hL using key
  refine ⟨vc T L, tendsto_pi_nhds.2 fun i => ?_⟩
  exact Fin.cases hT (fun j => hL j) i

/-- A chronological family with bounded time converges. -/
theorem limit_fut (hS : S ⊆ pos n) {f : ℝ → V n} (hf : ∀ s t : ℝ, 0 < s → s < t → t < 1 → Rel 𝔥 S (f s) (f t))
    {B : ℝ} (hB : ∀ t ∈ Ioo (0 : ℝ) 1, f t 0 ≤ B) : ∃ L, Tendsto f (𝓝[<] 1) (𝓝 L) := by
  refine K.limit_of_time hS (Ioo_mem_nhdsLT one_pos) hf
    (MonotoneOn.tendsto_nhdsWithin_Ioo_left (f := fun s => f s 0) (y := 0) (x := 1) ⟨1 / 2, by norm_num, by norm_num⟩
      (fun s hs t ht h => ?_) ⟨B, ?_⟩)
  · rcases h.eq_or_lt with h | h
    · rw [h]
    · exact (hf s t hs.1 h ht.2).time_lt.le
  · rintro _ ⟨t, ht, rfl⟩; exact hB t ht

/-- The same toward the past. -/
theorem limit_past (hS : S ⊆ pos n) {f : ℝ → V n} {r : ℝ} (hr : 0 < r)
    (hf : ∀ s t : ℝ, 0 < s → s < t → t < r → Rel 𝔥 S (f s) (f t)) : ∃ L, Tendsto f (𝓝[>] 0) (𝓝 L) := by
  refine K.limit_of_time hS (Ioo_mem_nhdsGT hr) hf
    (MonotoneOn.tendsto_nhdsWithin_Ioo_right (f := fun s => f s 0) (x := 0) (y := r) ⟨r / 2, by linarith, by linarith⟩
      (fun s hs t ht h => ?_) ⟨0, ?_⟩)
  · rcases h.eq_or_lt with h | h
    · rw [h]
    · exact (hf s t hs.1 h ht.2).time_lt.le
  · rintro _ ⟨t, ht, rfl⟩
    obtain ⟨γ, hγ⟩ := hf t ((t + r) / 2) ht.1 (by linarith [ht.2]) (by linarith [ht.2])
    have : 0 < f t 0 := hS (hγ.src ▸ hγ.mem 0 (by simp))
    exact this.le

/-! ## Contracted curves -/

omit K in
/-- `(t,z) ↦ (t, x + (1-θ)(z-y))`: moves `y` to `x` and contracts by `1-θ`. -/
def slide (x y : V n) (θ : ℝ) (z : V n) : V n := vc (z 0) fun j => x j.succ + (1 - θ) * (z j.succ - y j.succ)

/-- `2 L Σⱼ t^{aⱼ+e-1} |xⱼ - yⱼ|`: twice the relative change of the cones between `x` and `y`. -/
noncomputable def off (x y : V n) : ℝ :=
  2 * (K.L * ∑ j : Fin n, y 0 ^ (K.a j + K.e - 1) * |x j.succ - y j.succ|)

theorem off_nonneg {x y : V n} (hy : 0 < y 0) : 0 ≤ K.off x y :=
  mul_nonneg zero_le_two (mul_nonneg K.L_nonneg (Finset.sum_nonneg fun _ _ =>
    mul_nonneg (Real.rpow_nonneg hy.le _) (abs_nonneg _)))

/-- `B = L C Σⱼ 1/(1-aⱼ)`. -/
noncomputable def B : ℝ := K.L * (K.C * ∑ j, 1 / (1 - K.a j))

theorem B_nonneg : 0 ≤ K.B := mul_nonneg K.L_nonneg (mul_nonneg K.C_nonneg
  (Finset.sum_nonneg fun j _ => one_div_nonneg.2 (by linarith [K.a_lt j])))

theorem sum_rad {t : ℝ} (ht : 0 < t) :
    K.L * ∑ j, t ^ (K.a j + K.e - 1) * K.rad j t = K.B * t ^ K.e := by
  have e : ∑ j, t ^ (K.a j + K.e - 1) * K.rad j t = K.C * ((∑ j, 1 / (1 - K.a j)) * t ^ K.e) := by
    rw [Finset.sum_mul, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    have : t ^ (K.a j + K.e - 1) * t ^ (1 - K.a j) = t ^ K.e := by rw [← Real.rpow_add ht]; congr 1; ring
    rw [rad, ctime, ← this]; ring
  rw [e, B]; ring

/-- If `x` and `y` are at distance `≤ D` horizon radii, the cones differ by `O(t^e)`. -/
theorem off_le {x y : V n} (hy : 0 < y 0) {D : ℝ}
    (h : ∀ j : Fin n, |x j.succ - y j.succ| ≤ D * K.rad j (y 0)) : K.off x y ≤ 2 * D * (K.B * y 0 ^ K.e) := by
  have h1 : ∑ j : Fin n, y 0 ^ (K.a j + K.e - 1) * |x j.succ - y j.succ| ≤
      ∑ j : Fin n, D * (y 0 ^ (K.a j + K.e - 1) * K.rad j (y 0)) := Finset.sum_le_sum fun j _ => by
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left (h j) (Real.rpow_nonneg hy.le _)
  rw [← Finset.mul_sum] at h1
  have h2 := mul_le_mul_of_nonneg_left h1 K.L_nonneg
  rw [mul_left_comm, K.sum_rad hy] at h2
  rw [off]; linarith

/-- **Contracted curves are timelike.** `γ` runs from `y` to `y₁`. The new curve starts at `x`, at the same time
as `y`. -/
theorem follow (hS : S ⊆ pos n) {γ : ℝ → V n} {x y y₁ : V n} (h : TL 𝔥 S γ y y₁) (hx : x 0 = y 0) {θ : ℝ}
    (hθ : K.off x y ≤ θ) (hθ1 : θ < 1) (hsm : ∀ z ∈ S, K.B * z 0 ^ K.e ≤ 1 / 2)
    (hm : ∀ t ∈ Icc (0 : ℝ) 1, slide x y θ (γ t) ∈ S) :
    TL 𝔥 S (slide x y θ ∘ γ) x (slide x y θ y₁) := by
  have hyS : y ∈ S := h.src ▸ h.mem 0 (by simp)
  have hy : 0 < y 0 := hS hyS
  have hθ0 : 0 ≤ θ := (K.off_nonneg hy).trans hθ
  let π : Fin (n + 1) → V n →L[ℝ] ℝ := fun i => ContinuousLinearMap.proj (R := ℝ) (φ := fun _ => ℝ) i
  let c : Fin (n + 1) → ℝ := Fin.cons 1 fun _ => 1 - θ
  let A : V n →L[ℝ] V n := ContinuousLinearMap.pi fun i => c i • π i
  have hφ : slide x y θ = fun z => vc 0 (fun j => x j.succ - (1 - θ) * y j.succ) + A z := by
    funext z i
    refine Fin.cases ?_ (fun i => ?_) i
    · simp [slide, A, c, π]
    · simp [slide, A, c, π]; ring
  have hd : ∀ z, fderiv ℝ (slide x y θ) z = A := fun z => by rw [hφ]; exact (A.hasFDerivAt.const_add _).fderiv
  have hA : ∀ v, A v = vc (v 0) fun j => (1 - θ) * v j.succ := fun v => by
    funext i; refine Fin.cases ?_ (fun i => ?_) i <;> simp [A, c, π]
  have hsx : slide x y θ y = x := by
    funext i; refine Fin.cases ?_ (fun i => ?_) i
    · simp [slide, hx]
    · simp [slide]
  have key := h.map (g' := 𝔥) (U' := S) (φ := slide x y θ)
    (fun t _ => by rw [hφ]; exact contDiffAt_const.add A.contDiff.contDiffAt) hm (fun t ht v hv => by
      rw [hd, hA]
      have hz := h.mem t ht
      have hz0 : 0 < γ t 0 := hS hz
      refine K.cones _ hz _ (hm t ht) rfl θ hθ0 hθ1 ?_ v hv
      -- the point `γ t` is reached from `y`
      have h1 : ∀ j : Fin n, |γ t j.succ - y j.succ| ≤ K.rad j (γ t 0) ∧ y 0 ≤ γ t 0 := fun j => by
        rcases ht.1.eq_or_lt with h0 | h0
        · rw [← h0, h.src, sub_self, abs_zero]; exact ⟨K.rad_nonneg j hy.le, le_rfl⟩
        · have h2 := h.sub le_rfl h0 ht.2
          rw [h.src] at h2
          exact ⟨(K.dx_le hS h2 j).trans (by linarith [K.rad_nonneg j hy.le]), h2.time_lt.le⟩
      have h2 : ∀ j : Fin n, γ t 0 ^ (K.a j + K.e - 1) * |slide x y θ (γ t) j.succ - γ t j.succ| ≤
          y 0 ^ (K.a j + K.e - 1) * |x j.succ - y j.succ| + θ * (γ t 0 ^ (K.a j + K.e - 1) * K.rad j (γ t 0)) := fun j => by
        obtain ⟨h3, h4⟩ := h1 j
        have h5 : γ t 0 ^ (K.a j + K.e - 1) ≤ y 0 ^ (K.a j + K.e - 1) :=
          Real.rpow_le_rpow_of_nonpos hy h4 (by linarith [K.a_le j])
        have h6 := Real.rpow_nonneg hz0.le (K.a j + K.e - 1)
        have e : slide x y θ (γ t) j.succ - γ t j.succ = (x j.succ - y j.succ) - θ * (γ t j.succ - y j.succ) := by
          simp only [slide, vc_succ]; ring
        have h7 : |slide x y θ (γ t) j.succ - γ t j.succ| ≤ |x j.succ - y j.succ| + θ * K.rad j (γ t 0) := by
          rw [e]
          refine (abs_sub _ _).trans (add_le_add le_rfl ?_)
          rw [abs_mul, abs_of_nonneg hθ0]; exact mul_le_mul_of_nonneg_left h3 hθ0
        calc _ ≤ γ t 0 ^ (K.a j + K.e - 1) * (|x j.succ - y j.succ| + θ * K.rad j (γ t 0)) :=
              mul_le_mul_of_nonneg_left h7 h6
          _ ≤ _ := by
              have := mul_le_mul_of_nonneg_right h5 (abs_nonneg (x j.succ - y j.succ))
              rw [mul_add]; linarith
      have h3 := mul_le_mul_of_nonneg_left (Finset.sum_le_sum fun j (_ : j ∈ Finset.univ) => h2 j) K.L_nonneg
      rw [Finset.sum_add_distrib, ← Finset.mul_sum, mul_add, mul_left_comm K.L θ, K.sum_rad hz0] at h3
      have h4 := mul_le_mul_of_nonneg_left (hsm _ hz) hθ0
      rw [off] at hθ
      linarith)
  rwa [hsx] at key

end KasnerOn

end Flrw.Gen
