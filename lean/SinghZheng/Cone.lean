/-
Singh–Zheng, arXiv:2605.16095v1: the printed equations (5.2), (5.3), (5.4), transcribed term by
term as residuals (left side minus right side) at one point z.

Dictionary. r = r̊(z), r' = r̊'(z), φ = φ̊(z), φ' = φ̊'(z), μ = μ̊(z), q = 1 - k².
Proposition 2.1 gives r_k = e^{-s} r̊ and φ_k = φ̊ + k s, so ∂_s r_k = -r_k and ∂_s φ_k = k.
All coefficients are homogeneous of degree 0 in e^{-s}, so they are written with s = 0.
Ψ_k/r_k = φ̊ (definition of Ψ_k in Section 2.4).
f, f', f'' = r̂_p and its z-derivatives; g, g', g'' = Ψ̂_p; m = m̂_p.
D = ∂_s r_k + q z ∂_z r_k = -r + q z r';  P = (∂_s + q z ∂_z) φ_k = k + q z φ'.
-/
import Mathlib

namespace SinghZheng

section rows
variable (k σ z r r' φ φ' μ f f' f'' g g' g'' m : ℝ)

/-- (5.2), left side minus right side. -/
noncomputable def row52 : ℝ :=
  let q := 1 - k ^ 2
  let D := -r + q * z * r'
  q * z * f'' + (q + σ - μ / (1 - μ) * ((-r + 2 * q * z * r') / r)) * f'
    + (-(μ / (1 - μ)) * (r' / r) * σ + μ * (2 - μ) / (1 - μ) ^ 2 * (D * r' / r ^ 2)) * f
    - 2 / (1 - μ) ^ 2 * (D * r' / r ^ 2) * m

/-- (5.3), left side minus right side. Ψ_k = r φ. -/
noncomputable def row53 : ℝ :=
  let q := 1 - k ^ 2
  let D := -r + q * z * r'
  let Ψ := r * φ
  q * z * g'' + (q + σ) * g' - μ / (1 - μ) * (D * r' / r ^ 2) * g
    - (1 / r ^ 2 * (μ / (1 - μ)) * Ψ * D + k) * f'
    + (μ * (3 - 2 * μ) / (r ^ 3 * (1 - μ) ^ 2) * D * r' - r' / r ^ 2 * (μ / (1 - μ)) * σ) * Ψ * f
    - 2 * Ψ * D * r' / (r ^ 3 * (1 - μ) ^ 2) * m

/-- (5.4), left side minus right side. -/
noncomputable def row54 : ℝ :=
  let q := 1 - k ^ 2
  let D := -r + q * z * r'
  let P := k + q * z * φ'
  σ * m + (r / D * P ^ 2 - q * z * (r / r') * φ' ^ 2) * m
    - ((1 - μ) * (r / D) * P * (σ * g + q * z * g') - q * z * (1 - μ) * (r / r') * φ' * g'
      - (1 - μ) * P * g + (1 - μ) * q * z * φ' * g
      - (1 - μ) * (1 / 2 * r ^ 2 * (P / D) ^ 2 + r * P / D * φ) * (σ * f + q * z * f')
      + q * z * (1 / 2 * (r / r') ^ 2 * φ' ^ 2 + r / r' * φ' * φ) * (1 - μ) * f'
      + (r * μ / 2 * (P ^ 2 / D) + (1 - μ) * φ + (1 - μ) * (k * r * P / D)) * f
      - q * z * (1 / 2 * (r / r') * φ' ^ 2 * μ + (1 - μ) * φ' * φ) * f)

end rows

/-- The field shift (r̂, Ψ̂, m̂) = (0, r̊, 0) at σ = -1. Equations (5.2) and (5.4) hold identically,
and (5.3) is exactly the printed background equation (5.114). -/
theorem shift_solves (k z r r' r'' φ φ' μ : ℝ) (hr' : r' ≠ 0)
    (hD : -r + (1 - k ^ 2) * z * r' ≠ 0) :
    row52 k (-1) z r r' μ 0 0 0 0 = 0 ∧ row54 k (-1) z r r' φ φ' μ 0 0 r r' 0 = 0 ∧
    row53 k (-1) z r r' φ μ 0 0 r r' r'' 0 =
      (1 - k ^ 2) * z * r'' + ((1 - k ^ 2) - 1) * r'
        - μ / (1 - μ) * ((-r + (1 - k ^ 2) * z * r') * r' / r ^ 2) * r := by
  refine ⟨by simp [row52], ?_, by simp [row53]; ring⟩
  simp only [row54]
  field_simp
  ring

/-- (5.9), (5.10), (5.11) for real σ. -/
noncomputable def d1R (k lam σ : ℝ) : ℝ :=
  -(k ^ 2 * (2 + k ^ 2) + k ^ 2 * σ) * lam * ((σ + 1) / (σ - k ^ 2))
noncomputable def d2R (k lam σ : ℝ) : ℝ := -(2 * k * lam * (1 + k ^ 2) / (σ - k ^ 2)) * (σ + 1)
noncomputable def d3R (k lam : ℝ) : ℝ := k ^ 2 * lam

/-- Check of the printed constants (5.9)–(5.11) against the printed system (5.2)–(5.4). At the cone
z = 0, r̊ = 1 and φ̊ = 0 (gauge of Proposition 2.1), r̊' = λ₀, and μ̊ = k²/(1+k²). Elimination of m̂ by
(5.4) turns (5.2) into the z = 0 case of (5.7), with the printed d₁, d₂.
Second row: the printed (5.3) (and (2.23), (2.27)) gives `-k f'`, but (5.8) prints `+k f'`. The two
printed signs disagree. The sign in (5.8) is the one that the paper uses later. The main theorems
use only the first row, so this does not affect them. -/
theorem cone_rows (k lam σ φ' f f' f'' g g' g'' m : ℝ) (hσ : σ - k ^ 2 ≠ 0)
    (h52 : row52 k σ 0 1 lam (k ^ 2 / (1 + k ^ 2)) f f' f'' m = 0)
    (h53 : row53 k σ 0 1 lam 0 (k ^ 2 / (1 + k ^ 2)) f f' g g' g'' m = 0)
    (h54 : row54 k σ 0 1 lam 0 φ' (k ^ 2 / (1 + k ^ 2)) f f' g g' m = 0) :
    (1 + σ) * f' + d1R k lam σ * f + d2R k lam σ * g = 0 ∧
    -k * f' + ((1 - k ^ 2) + σ) * g' + d3R k lam * g = 0 := by
  have hk : 1 + k ^ 2 ≠ 0 := by positivity
  have e : 1 - k ^ 2 / (1 + k ^ 2) = 1 / (1 + k ^ 2) := by field_simp; ring
  constructor
  · have : (1 + σ) * f' + d1R k lam σ * f + d2R k lam σ * g =
        row52 k σ 0 1 lam (k ^ 2 / (1 + k ^ 2)) f f' f'' m
        - 2 * (1 + k ^ 2) ^ 2 * lam / (σ - k ^ 2)
          * row54 k σ 0 1 lam 0 φ' (k ^ 2 / (1 + k ^ 2)) f f' g g' m := by
      simp only [row52, row54, d1R, d2R, e]
      field_simp
      ring
    rw [this, h52, h54]; ring
  · rw [← h53]
    simp only [row53, d3R, e]
    field_simp
    ring

/-- The value μ̊(0) = k²/(1+k²) follows from the printed mass equation (2.9) at v = 0, where
r_k = -u, φ_k = -k log(-u), m_k = (-u) μ̊(0)/2 (Proposition 2.1). -/
theorem cone_mu (k u μ : ℝ) (hu : u < 0)
    (h29 : -μ / 2 + (-u) / (-1) * (k / (-u)) ^ 2 * ((-u) * μ / 2)
      = 1 / 2 * ((-u) ^ 2 / (-1)) * (k / (-u)) ^ 2) :
    μ = k ^ 2 / (1 + k ^ 2) := by
  have hu' : u ≠ 0 := hu.ne
  have hk : 1 + k ^ 2 ≠ 0 := by positivity
  field_simp at h29 ⊢
  linarith

end SinghZheng
