import Certificates.FromData
import Certificates.ConeSwap

/-! # Dictionary between the labels `(u,z)` in `[0,1]` and the variables on one cone

`u = 1 − 1/a`, `z = 1 − 1/(a+s)`; `γ = cone (toG h) a`. This is W4_PROOF.md 2.4. -/

open MeasureTheory Set Filter Topology intervalIntegral

namespace Certificates

variable {h : ℝ → ℝ} {L a : ℝ}

/-- Mean of `h` on `[1 − 1/x, 1]`. -/
noncomputable def m₁ (h : ℝ → ℝ) (x : ℝ) : ℝ := x * ∫ t in (1 - x⁻¹)..1, h t

theorem mean_one (h : ℝ → ℝ) (x : ℝ) : mean h (1 - x⁻¹) 1 = m₁ h x := by
  unfold mean m₁; rw [show 1 - (1 - x⁻¹) = x⁻¹ by ring, div_inv_eq_mul, mul_comm]

theorem toG_one (h : ℝ → ℝ) {x : ℝ} (hx : 1 ≤ x) : toG h x = h (1 - x⁻¹) / x - ∫ t in (1 - x⁻¹)..1, h t := by
  simp [toG, max_eq_left hx]

theorem h_eq (h : ℝ → ℝ) {x : ℝ} (hx : 1 ≤ x) : h (1 - x⁻¹) = x * toG h x + m₁ h x := by
  have : x ≠ 0 := by linarith
  rw [toG_one h hx, m₁]; field_simp; ring

theorem prim_left_deriv {f : ℝ → ℝ} (hf : Continuous f) (u : ℝ) :
    HasDerivAt (fun u => ∫ t in u..1, f t) (-f u) u :=
  integral_hasDerivAt_left (hf.intervalIntegrable _ _)
    hf.stronglyMeasurable.stronglyMeasurableAtFilter hf.continuousAt

theorem label_deriv {x : ℝ} (hx : x ≠ 0) : HasDerivAt (fun x : ℝ => 1 - x⁻¹) (1 / x ^ 2) x :=
  ((hasDerivAt_inv hx).const_sub 1).congr_deriv (by field_simp)

theorem m₁_deriv (hc : Continuous h) {x : ℝ} (hx : 1 ≤ x) : HasDerivAt (m₁ h) (-toG h x) x := by
  have hn : x ≠ 0 := by linarith
  refine ((hasDerivAt_id' x).fun_mul ((prim_left_deriv hc (1 - x⁻¹)).comp x (label_deriv hn))).congr_deriv ?_
  rw [toG_one h hx]; simp only [Function.comp]; field_simp; ring

/-- `J(t) = m₁(a) − m₁(a+t)`. -/
theorem J_eq (hc : Continuous h) (ha : 1 ≤ a) {t : ℝ} (ht : 0 ≤ t) :
    J (cone (toG h) a) t = m₁ h a - m₁ h (a + t) := by
  have := integral_eq_sub_of_hasDerivAt (a := 0) (b := t) (f := fun s => -m₁ h (a + s))
    (f' := cone (toG h) a) (fun s hs => by
      rw [uIcc_of_le ht] at hs
      exact ((m₁_deriv hc (by linarith [hs.1] : 1 ≤ a + s)).comp_const_add a s).fun_neg.congr_deriv
        (by simp [cone]))
    (((toG_cont hc).comp (by fun_prop : Continuous fun s => a + s)).intervalIntegrable _ _)
  unfold J; rw [this]; simp; ring

theorem width (ha : 1 ≤ a) {s : ℝ} (hs : 0 < s) :
    (1 - (a + s)⁻¹) - (1 - a⁻¹) = s / (a * (a + s)) := by
  have : a ≠ 0 := by linarith
  have : a + s ≠ 0 := by linarith
  field_simp; ring

/-- `mean of h on [u,z] = m₁(a) + a J(s)/s`. -/
theorem mean_eq (hc : Continuous h) (ha : 1 ≤ a) {s : ℝ} (hs : 0 < s) :
    mean h (1 - a⁻¹) (1 - (a + s)⁻¹) = m₁ h a + a * (J (cone (toG h) a) s / s) := by
  have h0 : a ≠ 0 := by linarith
  have h1 : a + s ≠ 0 := by linarith
  have e : ∫ t in (1 - a⁻¹)..(1 - (a + s)⁻¹), h t
      = (∫ t in (1 - a⁻¹)..1, h t) - ∫ t in (1 - (a + s)⁻¹)..1, h t := by
    rw [eq_sub_iff_add_eq]
    exact integral_add_adjacent_intervals (hc.intervalIntegrable _ _) (hc.intervalIntegrable _ _)
  unfold mean
  rw [width ha hs, e, J_eq hc ha hs.le]
  unfold m₁
  field_simp; ring

/-- `h(z) − mean of h on [u,z] = (a+s) β(s)`. -/
theorem dev_eq (hc : Continuous h) (ha : 1 ≤ a) {s : ℝ} (hs : 0 < s) :
    h (1 - (a + s)⁻¹) - mean h (1 - a⁻¹) (1 - (a + s)⁻¹) = (a + s) * slope (cone (toG h) a) s := by
  rw [h_eq h (by linarith : 1 ≤ a + s), mean_eq hc ha hs]
  have := J_eq hc ha hs.le
  unfold slope
  rw [show cone (toG h) a s = toG h (a + s) from rfl]
  have e : m₁ h (a + s) = m₁ h a - J (cone (toG h) a) s := by linarith
  rw [e]; field_simp; ring

/-- `P₀(1 − 1/(a+s)) = ∫_s^∞ γ²`. -/
theorem P₀_tail (H : Data h L) (ha : 1 ≤ a) {s : ℝ} (hs : 0 < s) :
    P₀ h (1 - (a + s)⁻¹) = tail (cone (toG h) a) s := by
  rw [← E_eq_P₀ H (by linarith : 1 < a + s), (H.admissible.profile ha).tail_eq hs.le]
  unfold E cone
  rw [shift_Ioi (fun x => toG h x ^ 2) a s, shift_Ioi (fun x => toG h x ^ 2) (a + s) 0, add_zero]

theorem var_eq (hc : Continuous h) (u w : ℝ) (c : ℝ) : ∫ t in u..w, (h t - c) ^ 2
    = (∫ t in u..w, h t ^ 2) - 2 * c * (∫ t in u..w, h t) + c ^ 2 * (w - u) := by
  have i1 : IntervalIntegrable (fun t => h t ^ 2) volume u w := (hc.pow 2).intervalIntegrable _ _
  have i2 : IntervalIntegrable (fun t => 2 * c * h t) volume u w :=
    (continuous_const.mul hc).intervalIntegrable _ _
  have : ∫ t in u..w, (h t - c) ^ 2 = ∫ t in u..w, (h t ^ 2 - 2 * c * h t + c ^ 2) := by
    congr 1; ext t; ring
  rw [this, integral_add (i1.sub i2) (by simp), integral_sub i1 i2, intervalIntegral.integral_const_mul]
  simp; ring

/-- The variance of `h` on `[u,z]` is `P(s)`. -/
theorem P_eq (H : Data h L) (ha : 1 < a) {s : ℝ} (hs : 0 < s) :
    ∫ t in (1 - a⁻¹)..(1 - (a + s)⁻¹), (h t - mean h (1 - a⁻¹) (1 - (a + s)⁻¹)) ^ 2
      = P (cone (toG h) a) s := by
  have hc := H.cont
  have h0 : 0 < a := by linarith
  have h1 : 0 < a + s := by linarith
  have i0 : 0 < a⁻¹ := by positivity
  have i1 : 0 < (a + s)⁻¹ := by positivity
  have eG : G (cone (toG h) a) s = P₀ h (1 - a⁻¹) - P₀ h (1 - (a + s)⁻¹) := by
    rw [P₀_tail H ha.le hs, ← E_eq_P₀ H ha]; unfold tail; ring
  have eJ := J_eq hc ha.le hs.le
  have split : ∀ f : ℝ → ℝ, Continuous f → ∫ t in (1 - a⁻¹)..(1 - (a + s)⁻¹), f t
      = (∫ t in (1 - a⁻¹)..1, f t) - ∫ t in (1 - (a + s)⁻¹)..1, f t := fun f hf => by
    rw [eq_sub_iff_add_eq]
    exact integral_add_adjacent_intervals (hf.intervalIntegrable _ _) (hf.intervalIntegrable _ _)
  rw [var_eq hc]
  unfold P mean
  rw [eG, eJ, P₀_eq hc (by linarith), P₀_eq hc (by linarith), width ha.le hs, split _ hc,
    split (fun t => h t ^ 2) (hc.pow 2)]
  rw [show 1 - (1 - a⁻¹) = a⁻¹ by ring, show 1 - (1 - (a + s)⁻¹) = (a + s)⁻¹ by ring]
  unfold m₁
  generalize (∫ t in (1 - a⁻¹)..1, h t) = x
  generalize (∫ t in (1 - (a + s)⁻¹)..1, h t) = y
  generalize (∫ t in (1 - a⁻¹)..1, h t ^ 2) = X
  generalize (∫ t in (1 - (a + s)⁻¹)..1, h t ^ 2) = Y
  field_simp; ring

theorem q_eq (H : Data h L) (ha : 1 < a) {s : ℝ} (hs : 0 < s) :
    q h (1 - a⁻¹) (1 - (a + s)⁻¹) = P (cone (toG h) a) s / s ^ 2 * (a * (a + s)) ^ 2 := by
  have h0 : a ≠ 0 := by linarith
  have h1 : a + s ≠ 0 := by linarith
  unfold q; rw [P_eq H ha hs, width ha.le hs]; field_simp

/-- The profiles of Lipschitz data are Lipschitz. -/
theorem Data.lipProfile (H : Data h L) (ha : 1 ≤ a) : LipProfile (cone (toG h) a) L (2 * L) where
  toProfile := H.admissible.profile ha
  lip := by
    have hL : 0 ≤ L := H.admissible.C_nonneg
    have key : ∀ x y, 1 ≤ x → x ≤ y → |toG h x - toG h y| ≤ 2 * L * (y - x) := fun x y hx hxy => by
      have x0 : 0 < x := by linarith
      have y0 : 0 < y := by linarith
      have ix : 0 < x⁻¹ := by positivity
      have iy : 0 < y⁻¹ := by positivity
      have ix1 : x⁻¹ ≤ 1 := inv_le_one_of_one_le₀ hx
      have ixy : y⁻¹ ≤ x⁻¹ := inv_anti₀ x0 hxy
      have d : x⁻¹ - y⁻¹ ≤ y - x := by
        have : x⁻¹ - y⁻¹ = (y - x) * (x⁻¹ * y⁻¹) := by field_simp
        rw [this]
        have : x⁻¹ * y⁻¹ ≤ 1 := by nlinarith
        nlinarith
      have e : toG h x - toG h y = (h (1 - x⁻¹) - h (1 - y⁻¹)) * x⁻¹
          + ∫ t in (1 - x⁻¹)..(1 - y⁻¹), (h (1 - y⁻¹) - h t) := by
        rw [integral_sub (by simp) (H.cont.intervalIntegrable _ _), toG_one h hx, toG_one h (hx.trans hxy),
          ← integral_add_adjacent_intervals (H.cont.intervalIntegrable (1 - x⁻¹) (1 - y⁻¹))
            (H.cont.intervalIntegrable (1 - y⁻¹) 1)]
        simp only [intervalIntegral.integral_const, smul_eq_mul]
        field_simp; ring
      have b1 : |(h (1 - x⁻¹) - h (1 - y⁻¹)) * x⁻¹| ≤ L * (y - x) := by
        rw [abs_mul, abs_of_pos ix]
        have := H.lip (1 - x⁻¹) ⟨by linarith, by linarith⟩ (1 - y⁻¹) ⟨by linarith, by linarith⟩
        calc _ ≤ L * |1 - x⁻¹ - (1 - y⁻¹)| * 1 := by gcongr
          _ = L * (x⁻¹ - y⁻¹) := by
            rw [show 1 - x⁻¹ - (1 - y⁻¹) = -(x⁻¹ - y⁻¹) by ring, abs_neg, abs_of_nonneg (by linarith)]; ring
          _ ≤ _ := by gcongr
      have b2 : |∫ t in (1 - x⁻¹)..(1 - y⁻¹), (h (1 - y⁻¹) - h t)| ≤ L * (y - x) := by
        have := norm_integral_le_of_norm_le_const (a := 1 - x⁻¹) (b := 1 - y⁻¹) (C := L)
          (f := fun t => h (1 - y⁻¹) - h t) fun t ht => by
            rw [uIoc_of_le (by linarith)] at ht
            refine (H.lip _ ⟨by linarith, by linarith⟩ t ⟨by linarith [ht.1], by linarith [ht.2]⟩).trans ?_
            refine mul_le_of_le_one_right hL ?_
            rw [abs_le]; constructor <;> linarith [ht.1, ht.2]
        refine this.trans ?_
        rw [show 1 - y⁻¹ - (1 - x⁻¹) = x⁻¹ - y⁻¹ by ring, abs_of_nonneg (by linarith)]; gcongr
      rw [e]; refine (abs_add_le _ _).trans (by linarith)
    intro s hs t ht
    unfold cone
    rcases le_total s t with hst | hst
    · refine (key (a + s) (a + t) (by linarith [hs.1]) (by linarith)).trans_eq ?_
      rw [abs_of_nonpos (by linarith)]; ring
    · rw [abs_sub_comm]
      refine (key (a + t) (a + s) (by linarith [ht.1]) (by linarith)).trans_eq ?_
      rw [abs_of_nonneg (by linarith)]; ring

/-! ## Change of variables `z = 1 − 1/(a+s)` -/

theorem label_inj (ha : 0 < a) : InjOn (fun s : ℝ => 1 - (a + s)⁻¹) (Ici 0) := fun x _ y _ e => by
  simpa using e

theorem label_image (ha : 0 < a) {t : ℝ} (ht : 0 ≤ t) :
    (fun s : ℝ => 1 - (a + s)⁻¹) '' Ioi t = Ioo (1 - (a + t)⁻¹) 1 := by
  ext z; constructor
  · rintro ⟨s, hs, rfl⟩
    have hs : t < s := hs
    have : 0 < (a + s)⁻¹ := by have : 0 < a + s := by linarith
                               positivity
    have h2 : (a + s)⁻¹ < (a + t)⁻¹ := inv_strictAnti₀ (by linarith) (by linarith)
    constructor <;> dsimp only <;> linarith
  · rintro ⟨h0, h1⟩
    have hz : 0 < 1 - z := by linarith
    refine ⟨(1 - z)⁻¹ - a, ?_, by simp⟩
    have : a + t < (1 - z)⁻¹ := by
      rw [lt_inv_comm₀ (by linarith) hz]; linarith
    show t < (1 - z)⁻¹ - a; linarith

theorem label_image' (ha : 0 < a) {t : ℝ} (ht : 0 < t) :
    (fun s : ℝ => 1 - (a + s)⁻¹) '' Ioo 0 t = Ioo (1 - a⁻¹) (1 - (a + t)⁻¹) := by
  ext z; constructor
  · rintro ⟨s, hs, rfl⟩
    have h2 : (a + s)⁻¹ < a⁻¹ := inv_strictAnti₀ ha (by linarith [hs.1])
    have h3 : (a + t)⁻¹ < (a + s)⁻¹ := inv_strictAnti₀ (by linarith [hs.1]) (by linarith [hs.2])
    constructor <;> dsimp only <;> linarith
  · rintro ⟨h0, h1⟩
    have hp : 0 < (a + t)⁻¹ := by positivity
    have hz : 0 < 1 - z := by linarith
    refine ⟨(1 - z)⁻¹ - a, ⟨?_, ?_⟩, by simp⟩
    · have : a < (1 - z)⁻¹ := by rw [lt_inv_comm₀ ha hz]; linarith
      linarith
    · have : (1 - z)⁻¹ < a + t := by rw [inv_lt_comm₀ hz (by linarith)]; linarith
      linarith

theorem label_deriv' (ha : 0 < a) {S : Set ℝ} (hS : S ⊆ Ici 0) : ∀ s ∈ S,
    HasDerivWithinAt (fun s : ℝ => 1 - (a + s)⁻¹) (1 / (a + s) ^ 2) S s := fun s hs => by
  have : 0 ≤ s := hS hs
  exact ((label_deriv (by linarith : a + s ≠ 0)).comp_const_add a s).hasDerivWithinAt

theorem cv {S : Set ℝ} (hm : MeasurableSet S) (hS : S ⊆ Ici 0) (ha : 0 < a) (φ : ℝ → ℝ) :
    (∫ z in (fun s : ℝ => 1 - (a + s)⁻¹) '' S, φ z) = ∫ s in S, 1 / (a + s) ^ 2 * φ (1 - (a + s)⁻¹) := by
  rw [integral_image_eq_integral_abs_deriv_smul hm (label_deriv' ha hS) ((label_inj ha).mono hS)]
  refine setIntegral_congr_fun hm fun s hs => ?_
  have : 0 ≤ s := hS hs
  have : 0 < a + s := by linarith
  simp only [smul_eq_mul]; rw [abs_of_pos (by positivity)]

theorem cv_int {S : Set ℝ} (hm : MeasurableSet S) (hS : S ⊆ Ici 0) (ha : 0 < a) {φ : ℝ → ℝ}
    (hφ : IntegrableOn φ ((fun s : ℝ => 1 - (a + s)⁻¹) '' S)) :
    IntegrableOn (fun s => 1 / (a + s) ^ 2 * φ (1 - (a + s)⁻¹)) S := by
  have := (integrableOn_image_iff_integrableOn_abs_deriv_smul hm (label_deriv' ha hS)
    ((label_inj ha).mono hS) φ).1 hφ
  refine this.congr_fun (fun s hs => ?_) hm
  have : 0 ≤ s := hS hs
  have : 0 < a + s := by linarith
  simp only [smul_eq_mul]; rw [abs_of_pos (by positivity)]

end Certificates
