# Independent check of the nonspherical growing mode (step4/STEP4.md, Section 2.4)

## 1. Protocol fixed before any evolution run (2026-12-29)

- 1.1 Primary quantity: Φ(T, x) at x = 0.5 x_c. Φ is the Gerlach–Sengupta gauge-invariant scalar-field perturbation,
  Φ = δφ − φ^{,A} p_A with p_A = h_A − ½ r² ∂_A G. Here h_A and G are the polar metric perturbations h_{A a} = h_A D_a Y and h_ab ∋ r² G D_a D_b Y.
  x = r/(−u), T = −log(−u), and x_c is the past cone of the singular point.
- 1.2 Secondary quantities, same fit: r²g²Ψ₀ (perturbed Weyl component, gauge-invariant because it is zero on the background), Φ at x = 0.3 x_c, and the Bondi-gauge p and J.
- 1.3 Data at T = 0: C^∞ bump exp(1 − 1/(1 − y²)), y = (x/x_c − 0.5)/0.3, so the support is 0.2 ≤ x/x_c ≤ 0.8. Set A: p = bump, J = 0. Set B: p = 0, J = bump.
- 1.4 Fit: least-squares slope of log|Φ| on 4 ≤ T ≤ 8.
  For the smooth-interior control (complex rate) the fit is A e^{aT} cos(ωT + c) on 4 ≤ T ≤ 12.
- 1.5 Convergence: three step sizes h, h/2, h/4. The scheme is designed for order 4. Accept if the measured order is between 3 and 5, or if the slope changes by less than 0.001.
- 1.6 Decision: CONFIRMED if the four ℓ = 2 slopes are within 0.02 of 0.961, 0.919, 0.825, 0.710.
  REFUTED if they are below 2k² + 0.05 at k² = 0.05 and 0.1. INCONCLUSIVE otherwise.
  Controls: slope of Φ below 0.02 at k² = 1/3; rate 0.189 and frequency 0.580, each within 0.02, at k² = 0.57613.

(Section 1 was written before the first evolution run. Everything below was written after the runs.)

## 2. Verdict

- 2.1 **Under the fixed protocol: INCONCLUSIVE.** With the fit window 4 ≤ T ≤ 8 of 1.4, the slopes do not all lie within 0.02 of the claim. Data set A fails at all four k². Data set B passes at k² = 0.05 and 0.1, and fails at 0.2 and 0.3.
- 2.2 **With a later window, chosen after I saw this: the claim holds.** On 12 ≤ T ≤ 16 all eight ℓ = 2 slopes are within 0.004 of the claim. For k² = 0.3 and T ≥ 16 they are 0.7100 to 0.7103.
- 2.3 The refutation condition is not met in any run. All controls pass. I found no discrepancy in the equations.
- 2.4 My window was too early. Slower parts of the perturbation (rate near 0) are still visible at T = 4 to 8. At fixed window the slopes are converged in h, so the difference is not a resolution error.
- 2.5 Meaning: the linear growing solution exists. It depends on the rough term of the background at the past cone, and the linear perturbation itself is rougher there than the background (5.2). So this is not yet an instability theorem in a standard function space.

## 3. Equations

- 3.1 `derive.py` linearizes Ric = 2 dφ dφ in Bondi gauge for symbolic L = ℓ(ℓ+1), using only Y″ = −cot θ Y′ − L Y. All five equations (a)–(e) of STEP4.md 6.2 are reproduced exactly, for general ℓ. STEP4.md had checked ℓ = 2, 3 only. I also rederived the background equation for θ by hand; it agrees.
- 3.2 Gerlach–Sengupta check: under a general polar gauge vector, p_A changes by ξ_A and Φ does not change (symbolic). The published condition k_A^A = 0 (no anisotropic stress at first order) is −2e^{−2β} times equation (d).
- 3.3 The u–θ Einstein equation is not used by the evolution. Evaluated on the numerical solution at k² = 0.1, its residual relative to the largest term falls as h = 0.04, 0.02, 0.01: 0.31, 0.078, 0.017 (set A) and 3e−2, 2e−4, 7e−6 (set B).

## 4. Method and results

- 4.1 `evolve.py`: time domain. The grid coordinate s obeys dx/ds = ḡ/2 − x, so ingoing null rays are exactly s + T = const. The hypersurface equations are integrated from the center with exact power weights and local cubics. No boundary condition is used: the outer end of the grid is given up at the speed of light. All grid points lie strictly inside the past cone. No mode ansatz, and the cone displacement is not a variable. step4 used a polynomial (Chebyshev) eigenvalue method with the displacement as an unknown.
- 4.2 Changes after the protocol. The first version (explicit Runge–Kutta, order 4) was unstable at the center for ℓ = 3 (`main_run1.log`). A variant was unstable for all ℓ (`main_run2_unstable.log`). The final version uses the trapezoidal rule along rays (order 2). For ℓ ≥ 3 the first nodes come from a least-squares cubic (`main_run3_l3unstable.log` is without it). For ℓ = 2 the first and final versions agree to 0.0003 at h = 0.01.
- 4.3 Slopes of log|Φ| at x = 0.5 x_c, ℓ = 2, h = 0.01:

| k² | claim | 4–8, set A | 4–8, set B | 12–16, set A | 12–16, set B | 1 − k² | 2k² + 0.05 |
|---|---|---|---|---|---|---|---|
| 0.05 | 0.961 | 0.9260 | 0.9537 | 0.9612 | 0.9612 | 0.95 | 0.15 |
| 0.10 | 0.919 | 0.8726 | 0.9083 | 0.9194 | 0.9194 | 0.90 | 0.25 |
| 0.20 | 0.825 | 0.7314 | 0.7966 | 0.8245 | 0.8248 | 0.80 | |
| 0.30 | 0.710 | 0.4254 | 0.5814 | 0.7069 | 0.7092 | 0.70 | |

- 4.4 ℓ = 3, 12–16 (sets A / B): 0.9559/0.9559, 0.9096/0.9097, 0.8103/0.8104, 0.7028/0.7030. Claim: 0.9559, 0.9097, 0.8105, 0.7033. ℓ = 4: 0.9536, 0.9056, 0.8054, 0.7012. Claim: 0.9536, 0.9057, 0.8055, 0.7015.
- 4.5 Convergence, h = 0.04, 0.02, 0.01, ℓ = 2. Window 12–16: slopes change by less than 0.00005, measured order 1.8 to 2.2. Window 4–8: the change from h = 0.02 to 0.01 is at most 0.0003 and the measured order is 1.3 to 2.4. This passes criterion 1.5 through the 0.001 condition. The order is 2 by design, not 4.
- 4.6 Shape at T = 16, ℓ = 2: p(0.3)/p(0.5), p(0.9)/p(0.5), and J(0.5)/p(0.5) agree with the step4 eigenvector within about 0.3 %. For k² = 0.1 they are 0.232, 17.12, −0.0751; step4 gives 0.2315, 17.13, −0.0753 after its factor x^ℓ is restored.
- 4.7 Control 1, k² = 1/3: ℓ = 2 slopes 0.0000 and 0.0002 (window 4–8), 0.0000 (12–16). ℓ = 3 decays at −0.667 (window 4–8, set A: −0.668). PASS.
- 4.8 Control 2, k² = 0.5761319757 (value taken from the campaign; my own estimate gives 0.5758 to 0.5764): rate 0.187 / 0.185, frequency 0.579 / 0.581 from Φ. PASS.

## 5. Attacks

- 5.1 **Gauge mode or symmetry image: no.** Φ and Ψ₀ are gauge-invariant and both grow at the same rate (Ψ₀: 0.9611, 0.9194, 0.8243–0.8247, 0.705–0.7085 on 12–16). Every pure gauge perturbation has Φ = Ψ₀ = 0. This includes every image of a symmetry. The shift of the singular time is ℓ = 0; translations and boosts are ℓ = 1.
- 5.2 **Roughness at the cone: the growth is caused by it, and this limits the claim.**
  - 5.2.1 Smooth data strictly inside the cone excite the mode. Data with support 0.05 ≤ x/x_c ≤ 0.35 give 0.9612, 0.9194, 0.8247, 0.7088 (Φ, set A).
  - 5.2.2 The growth is not confined to the cone. Slopes at x/x_c = 0.3, 0.5, 0.9 agree. The amplitude is largest near the cone.
  - 5.2.3 Mechanism (heuristic). The source (r v φ_r)_r contains φ_rr ~ (x_c − x)^{κ−1}, κ = k²/(1−k²). The metric perturbation v is nonzero at the cone at once, because the constraints carry it outward. Each ray then gets an amplitude (x_c − x)^{κ−1}, and the rays move inward at rate 1 − k². This gives growth at leading rate 1 − (1−k²)κ = 1 − k². Coupling supplies the small correction.
  - 5.2.4 If the rough coefficient is zero there is no such growth: both controls have 1 − k² = 0.667 and 0.424, and neither rate appears.
  - 5.2.5 At T = 4 the measured exponent of (rp)_r at the cone is −0.947, −0.889, −0.750, −0.573, against κ − 1 = −0.947, −0.889, −0.750, −0.571. So p is only C^κ at the cone for T > 0, although the data are smooth. The background φ is C^{1,κ}. The perturbation leaves C¹ immediately.
  - 5.2.6 For k² < 1/3 we have κ < 1/2, so ∫ (∂_r p)² dr diverges at the cone. The linear perturbation leaves the energy space for the complete family. The natural reading is that the rough surface moves by a small angle-dependent amount, and that first-order Taylor expansion is not valid within that distance of the cone. Inside this distance linear theory says nothing. At fixed x < x_c it is valid until the displacement is comparable with x_c − x.
- 5.3 **Resolution near the cone: persists.** Uniform s is uniform in log(x_c − x). Halving h twice changes the 12–16 slope by less than 0.00005. Moving the outer grid end from 3 to 8 units of s changes Φ(16) by 3e−13 relative. A different center closure gives the same slope.
- 5.4 **Physical quantity: yes.** The quantity r²g²Ψ₀ is dimensionless and constant in T for any self-similar field. Its growth means that the perturbed Weyl curvature grows relative to the background curvature. It uses the self-similar normalization of the outgoing null vector.

## 6. Literature (brief)

| Source | Status | Content |
|---|---|---|
| Li–Li 2609.15107 | [read in part, through a page reader] | Interior shear perturbations of this family, below threshold regularity C^{k²/(1−k²)}. No ℓ modes and no rate 1 − k² found. At and above threshold the question is open: "requests further studies on whether the k-self-similar naked singularity solutions are stable under small (anisotropic) perturbations" |
| Martín-García–Gundlach gr-qc/9809059 | [abstract] | Choptuik solution: all nonspherical perturbations decay |
| Gundlach–Martín-García gr-qc/9906068 | [abstract] | Gauge-invariant formalism, perfect fluid interior |
| Frolov gr-qc/9811001 | [search extract only] | Roberts solution: no growing nonspherical modes |
| Duffy–Nolan 1108.1103 | [abstract] | Self-similar dust, even parity: perturbation diverges on the Cauchy horizon. Different matter and different region |
| Duffy–Nolan 1012.2766, Waters–Nolan 0903.3243 | [search extract only] | Self-similar dust, odd parity finite; even parity modes finite |
| Singh–Zheng 2605.16095, Zheng 2605.16235 | [campaign notes] | Spherical perturbations only |

- 6.1 I found no publication of an ℓ ≥ 2 growing mode of this family or of the rate 1 − k². The search was four queries, so this is weak evidence of novelty.

## 7. Not checked

1. The nonlinear problem. No statement here shows that a nonlinear solution leaves the neighborhood of the background.
2. A function space in which the linear flow is well posed and contains this mode. This is the main gap (5.2.6).
3. ℓ from 5 to 16, ℓ = 1, and odd parity.
4. Rigorous error bounds. All numbers are floating point.
5. Rates for rough backgrounds with k² > 1/3: runs at 0.4, 0.45, 0.5 had not settled at T = 16 (`attack.log`, item 6).
6. The full text of most papers in Section 6.
7. The code was written after I read the step4 equations and scripts, and it uses the same gauge. No step4 code was imported or copied. A run in a second gauge was not made.

## 8. Files

`derive.py`, `evolve.py`, `main.py` (tables 4.3 to 4.8), `attack.py` (Section 5), `constraint.py` (3.3), each with a log. Total run time about 5 minutes. Own `.venv`.
