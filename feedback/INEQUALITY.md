# A lower bound for the growth rate of perturbations of a singular point (2026-12-28)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, no second reader. Scripts: `inequality/`.
Labels: PROVED (complete written argument in this file), PROVED UNDER ASSUMPTIONS, FORMAL, NUMERICAL ONLY, REFUTED.

## 1. Statements

Notation is in Section 2. a = μ/(1−μ) on the past cone of the singular point O, ⟨a⟩ its time average, A(t) = ∫₀ᵗ a, λ the growth rate per unit of T = −log(u* − u).

| no. | statement | label |
|---|---|---|
| 1.1 | Weak, slowly varying singular points: the top growth rate is λ = 2⟨a⟩(1 + O(ε²)). The growth can start from a smooth perturbation supported strictly inside the cone. | PROVED UNDER ASSUMPTIONS H1–H3 (Section 3) |
| 1.2 | k-self-similar family, all sufficiently small k: H1–H3 hold, so there is a growing perturbation with λ = 2k² + O(k⁴). | PROVED, given the background facts of FEEDBACK.md 3.2.1–3.2.4 |
| 1.3 | Every singular point in 1.1 satisfies 2∫₀¹ (1−x) (∂ₓh)² dx = 1 + O(ε²) at every time, x = r/r_cone. | PROVED UNDER H1–H3 |
| 1.4 | General background, no smallness: in the norm sup abs(δh), and in the Hölder norm C^α of δh, the linear flow grows at least at the rate ⟨a⟩ − α(1 − ⟨a⟩). | PROVED UNDER ASSUMPTIONS (bounds on a finite time interval; Section 5) |
| 1.5 | The rate is at least 2 × (cone average of a), for all singular points with a smooth cone. | REFUTED as a statement about smooth self-similar solutions: k² = 0.57613 has 1.064 < 1.152 [N]. It is not known that this solution is naked. |
| 1.6 | The rate is at least c⟨a⟩ for smooth singular points with some universal c > 0. | OPEN. No proof and no counterexample. |
| 1.7 | In the rate budget on the cone, the term C (ray displacement) equals 1 exactly. | REFUTED (Section 7) |

- 1.8 What 1.1 gives for the target: for every c < 2 there is ε₀(c) such that λ ≥ c⟨a⟩ when ε < ε₀. The sign of the O(ε²) correction is not determined, so 1.1 does not give c = 2 itself.
- 1.9 The class of 1.1 excludes backgrounds that are smooth across the cone (Section 6.2). So 1.1 does not cover the threshold solution, and it is not an instability theorem for smooth data.

## 2. Setting and exact equations

2.1 Let r_c(u) be the area radius of one ingoing ray (the past cone of O). Put t = −log r_c, x = r/r_c, ξ = −log(1−x). So ξ = 0 is the center and ξ = ∞ is the cone. Put w = ∂_ξ h = (1−x)∂ₓh, θ = h − h̄, m = μ/(1−μ) = g/ḡ − 1.

2.2 Definitions, all exact:
- γ(x) = ḡ(x)/ḡ(1) = exp(−∫ₓ¹ m dy/y), p = γm/x = ∂ₓγ, ρ = (1−x)⁻¹∫ₓ¹ p dy = (1−γ)/(1−x), a = m(x=1).
- θ(x) = (1/x)∫₀ˣ y ∂_y h dy, m = (1/(xḡ))∫₀ˣ gθ² dy.

2.3 Equations. The rays obey dx/dt = x − γ, that is dξ/dt = −(1−ρ). The field equation is
 ∂ₜh = (1−ρ)∂_ξh + pθ.
Differentiate in ξ, with ρ_ξ = ρ − p and ∂_ξh̄ = e^{−ξ}θ/x:
 (2.3) ∂ₜw = (1−ρ)∂_ξw + a w + 𝓔, 𝓔 = (2p − ρ − a)w − p e^{−ξ}θ/x + (∂_ξp)θ.

2.4 The frame. A perturbation is compared at fixed (t, ξ): the reference ray is the same ray label before and after. A dot denotes the linearization. The term "displacement of the cone" is then absent on the cone. The linearization of the equation in the brief was checked in this form (Section 4).

2.5 Symmetries in this frame. Shift of φ: ẇ = 0. Scaling: ẇ = ∂ₜw. Time translation changes the reference ray and has rate 1.

2.6 T and t. ḡ = 1 at the center, so T − t is bounded when a stays bounded and ∫m dy/y does. Rates per t and per T agree on average.

## 3. Theorem 1 (weak, slowly varying singular points)

**Assumptions.** w is a solution for all t ≥ 0. There are constants F, c, C₀ and ε > 0 with
- H1: abs(w) ≤ Fε.
- H2: abs(∂_ξw) ≤ Fε³.
- H3: ∫_{t₁}^{t₂} a dt ≥ cε²(t₂ − t₁) − C₀ for all t₁ ≤ t₂.

**Theorem 1.** There are ε₀, C depending only on F, c, C₀ such that for ε < ε₀:
- (i) 2∫₀^∞ w(t,ξ)² dξ = 1 + O(ε²) for every t.
- (ii) For every perturbation with sup abs(ẇ) < ∞: limsup A(t)⁻¹ log ‖ẇ(t)‖ ≤ 2 + Cε², ‖·‖ = sup over ξ.
- (iii) There is an open set of perturbations, and in it smooth ones supported in x < 1 − δ (up to a constant), with ‖ẇ(t)‖ ≥ C′ exp((2 − Cε²)A(t)), C′ > 0.
- (iv) This growth is not produced by the symmetries.

So the top growth rate is 2⟨a⟩(1 + O(ε²)) whenever the average ⟨a⟩ exists.

Constants C below depend only on F, c, C₀. C_L depends also on the window length L.

3.1 **Basic bounds.** The kernel in θ is positive, and w = 1 gives θ = θ̄(x) := −log(1−x)/x − 1. So abs(θ) ≤ Fε θ̄, with θ̄ ≤ 1 + 2ξ and θ̄ ≤ Cx near 0. Since θ̄² is integrable on (0,1): g = 1 + O(ε²), m ≤ Cε²x² for x ≤ 1/2, and m, p, ρ = O(ε²). From x∂ₓm = (1+m)(θ² − m) and ∂ₓγ = p: abs(∂ₓp) ≤ Cε²(1+ξ)², so ∂_ξp, p − a, ρ − a are O(ε²(1+ξ)²e^{−ξ}). Hence, with b(ξ) = (1+ξ)³e^{−ξ},
 abs(𝓔) ≤ Cε³ b(ξ), abs(𝓔̇) ≤ Cε²‖ẇ‖ b(ξ), abs(ρ̇) ≤ Cε‖ẇ‖.
Rays move with dξ/dt ≤ −1/2, so ∫b dt along a ray is bounded.

3.2 **Background along rays.** Let ξ₀(t,ξ) be the label at time 0 of the ray that is at ξ at time t, and z(t) = ξ₀(t,0). By (2.3), w(t,ξ) = e^{A(t)}w₀(ξ₀) + O(ε³). (The error made at time s < t near the center is multiplied by e^{A(t)−A(s)} ≤ e^{Cε²(t−s)}, and b(ξ(s)) decays like e^{−(t−s)/2}.) Also ∂ₜξ₀ and ∂_ξξ₀ are 1 + O(ε²), because ∂_ξρ is O(ε²b) and ρ = O(ε²).

3.3 **Mass on the cone.** ∫₀¹θ̄² dx = π²/3 − 2·π²/6 + 1 = 1. By H2, θ = w(t,0)θ̄ + O(ε³(1+ξ)²). So
 a = w(t,0)² + O(ε⁴).

3.4 **Proof of (i).** By 3.2 and 3.3, w₀(z(t))² = e^{−2A}a + O(ε⁴e^{−2A}). Integrate over t. ∫₀^∞2a e^{−2A}dt = 1, because A → ∞ by H3. ∫ε⁴e^{−2A}dt ≤ Cε² by H3. And dz = (1 + O(ε²))dt. This is (i) at t = 0. H1–H3 are invariant under time shift. ∎

3.5 **Linear flow on a window** 0 ≤ t ≤ L/ε². Write M = ‖ẇ(0)‖ and Ȧ = ∫ȧ. Linearize (2.3) at fixed ξ:
 ∂ₜẇ = (1−ρ)∂_ξẇ + aẇ + ȧw − ρ̇∂_ξw + 𝓔̇.
- 3.5.1 abs(ȧ) ≤ Cε‖ẇ‖, so Gronwall gives ‖ẇ(t)‖ ≤ C_L M.
- 3.5.2 H2 gives ∫abs(ρ̇∂_ξw)dt ≤ C·ε·ε³·L/ε²·C_L M = O_L(ε²M). The 𝓔̇ term gives O_L(ε²M). With 3.2:
 (3.5a) ẇ(t,ξ) = e^{A(t)}[ẇ₀(ξ₀) + w₀(ξ₀)Ȧ(t)] + O_L(ε²M).
- 3.5.3 From 3.3, ȧ = 2w(t,0)∫₀^∞K(ξ)ẇ(t,ξ)dξ + O_L(ε³M). Here K(ξ) = y∫_y¹θ̄ dx/x at y = 1 − e^{−ξ}. K is positive, has finite moments, and ∫K dξ = ∫θ̄² dx = 1. No derivative of ẇ is used.
- 3.5.4 Insert (3.5a) and w₀(ξ₀(t,ξ)) = w₀(z) + O(ε³(1+ξ)). Use e^{2A}w₀(z)² = a + O(ε⁴). Then
 (e^{−2A}Ȧ)′ = 2w₀(z)∫K(ξ)ẇ₀(ξ₀(t,ξ))dξ + O_L(ε³M).
- 3.5.5 Integrate in t, exchange the integrals, and use ξ₀ as the variable at fixed ξ:
 (3.5b) e^{−2A(t)}Ȧ(t) = 2∫₀^{z(t)}w₀ẇ₀dζ + O_L(εM).
The main term has size up to M/ε, so the error is relative O(ε²).

3.6 **The growing functional.** Put ℓₜ(ẇ) = 2∫₀^∞w(t,ξ)ẇ(t,ξ)dξ. By H1, 3.2, and H3, abs(w(t,ξ)) ≤ Cε e^{−(A(t+ξ/2)−A(t))} up to constants, so ∫abs(w)dξ ≤ C/ε and abs(ℓ(ẇ)) ≤ (C/ε)‖ẇ‖. By (3.5a), the change of variable ξ → ξ₀, (i), and (3.5b):
 ℓₜ(ẇ) = e^{2A}[2∫_z^∞w₀ẇ₀ + Ȧ·2∫_z^∞w₀²] + O_L(εM), with 2∫_z^∞w₀² = e^{−2A} + O_L(ε²),
 so **ℓₜ(ẇ(t)) = e^{2A(t)}ℓ₀(ẇ₀) + O_L(εM).**

3.7 **The remaining directions.** Let ℓ₀(G) = 0. Then e^{−2A}Ȧ = −2∫_z^∞w₀G + O_L(ε‖G‖). For ζ ≥ z(t), abs(w₀(ζ)) ≤ Cεe^{−A(t)} and ∫_z^∞abs(w₀) ≤ (C/ε)e^{−A(t)}. So abs(w₀Ȧ) ≤ C‖G‖ in (3.5a), and
 ‖ẇ(t)‖ ≤ (C₁e^{A(t)} + C_Lε²)‖G‖, where C₁ does not depend on L.
The direction w itself is mapped to e^{2A}w(t) + O_L(ε³) in the sup norm.

3.8 **Proof of (ii), (iii).** Write ẇ = αw + G with ℓ(G) = 0 and put β = ε·abs(α). Over one window
 β₁ = e^{2A}β + O_L(ε²)(β + ‖G‖), ‖G₁‖ ≤ C₁e^{A}‖G‖ + O_L(ε²)(β + ‖G‖).
Fix L so large that C₁e^{A} ≤ ½e^{2A} on a window (possible by H3). Then take ε small. The set β ≥ ‖G‖ is mapped into itself, and in it β₁ = e^{2A}β(1 + O(ε²)). The number of windows up to time t is at most C(1 + A(t)). This gives (iii), and the same two lines give (ii). A smooth cutoff of w at large ξ is in the interior of the set, because the part that is cut off is at most Cεe^{−A}. It gives a perturbation of h that is constant near the cone. ∎

3.9 **Proof of (iv).** Shift: ẇ = 0. Scaling: ẇ = ∂ₜw is bounded by Cε³ for all time, so it does not grow. Time translation has rate 1 per unit t, and 2⟨a⟩ ≤ Cε² < 1. ∎

3.10 **Theorem 2 (nonlinear, finite interval; PROVED by 3.1–3.3).** Let w(0,ξ) = εf(ε²ξ), with f, f′ bounded by F. Let τ₁, δ > 0 be such that 1 − 2∫₀^τf² ≥ δ on [0,τ₁]. Then for ε < ε₀(F,δ,τ₁) and t ≤ τ₁/ε²:
 e^{−2A(t)} = 1 − 2∫₀^{ε²t}f(τ)²dτ + O(ε²).
Proof: 3.1–3.3 give (e^{−2A})′ = −2ε²f(ε²t)² + O(ε⁴). The bounds H1, H2 with F′ = CF/√δ hold by continuity (differentiate (2.3) once for H2; the source stays O(ε³b)). Continuation at the center uses the standard C¹ theory for small μ. ∎
- 3.10.1 Meaning. In this regime the amplification e^{A} is controlled by one number, the energy 𝓔₀ = 2∫w²dξ. If 𝓔₀ < 1 the amplification stays bounded, a → 0 when f decays. If 𝓔₀ > 1 the amplification reaches any fixed size and the solution leaves the weak regime. That it then forms a trapped sphere is FORMAL.
- 3.10.2 The factor 2 in λ = 2⟨a⟩ comes from the square in the energy. The response a is also increasing in 𝓔₀ and convex. This agrees with the one-sided second-order effect and the convex return map. For the threshold solution this agreement is only qualitative.

3.11 **Corollary (k-family; statement 1.2).** Here h = kt + H(ξ), so ∂ₜw = 0.
- 3.11.1 Let λ′ = −log|z| be the self-similar coordinate toward the cone, P = −∂log R/∂log|z| > 0, W = kθ. FEEDBACK.md 3.2.1–3.2.4 gives 0 < W < 1 and 2W(1+W)P < κ(1−W).
- 3.11.2 dx/dλ′ = Px and P′ ≤ −P give P ≥ log(1/x). So θ ≤ k/(2q log(1/x)).
- 3.11.3 The constraint is m = (k − qPθ)²/(1+qP) − qPθ². Since 0 < qPθ < k/2, m ≤ k² everywhere.
- 3.11.4 For x ≤ 1/2, 3.11.2 gives m ≤ Ck²/log²(1/x), and ∫₀^{1/2}m dx/x ≤ Ck². With 3.11.3, ρ ≤ Ck².
- 3.11.5 w ≥ 0, because W′ + PW = κ(1−W) + PW(W²/k² + 2W) > 0. From (1−ρ)w = k − pθ ≤ k: 0 ≤ w ≤ 2k. This is H1 with ε = k.
- 3.11.6 Stationarity of (2.3): (1−ρ)∂_ξw = −(k²w + 𝓔) = O(k³). This is H2. H3 holds since a = k².
- 3.11.7 Theorem 1 applies. The splitting in 3.8 is preserved by an autonomous linear flow, so the growing direction is one-dimensional and gives a real eigenvalue λ = 2k²(1 + O(k²)). Its ẇ is bounded.
- 3.11.8 The mode of THEOREM.md is excluded from bounded ẇ exactly by its two ingoing solutions, for which ẇ ~ |z|^{−λ/q} and |z|^{(k²−λ)/q}. Both are unbounded for λ > k². So the eigenvalue here is the admissible mode, σ* = −1 + λ. This identification of the two frames is a short argument, not a detailed proof.
- 3.11.9 This would close the open item "all sufficiently small k" in THEOREM.md 4.7 without the SZ estimates. It needs a second reader first. k₀ is not explicit.

## 4. Numerical checks

4.1 Solver `sim.py`: equations of 2.2–2.3 on a uniform ξ grid, RK4, linearization by complex step. It uses a different frame and code from kss.py and evo.py.

4.2 k-family (`t_kfam.py`, `kfam.log`). The background is taken from kss.py.

| k² | sup abs(∂ₜh − k) | sup w/k | sup abs(∂_ξw)/k³ | (2∫w² − 1)/k² | rate, this solver | σ*+1, kss.py | σ*+1 over 2k² |
|---|---|---|---|---|---|---|---|
| 0.01 | 1e-8 | 1.002 | 1.15 | 3.06 | 0.02019 | 0.02019 | 1.0095 |
| 0.02 | 4e-9 | 1.005 | 1.13 | 3.12 | 0.04072 | 0.04072 | 1.0180 |
| 0.05 | 2e-8 | 1.013 | 1.10 | 3.27 | 0.10373 | 0.10373 | 1.0373 |
| 0.1 | 4e-8 | 1.026 | 1.06 | 3.48 | 0.21037 | 0.21037 | 1.0519 |
| 0.2 | 2e-7 | 1.058 | 1.05 | 3.79 | 0.41658 | 0.41654 | 1.0414 |
| 0.3 | 6e-7 | 1.096 | 1.08 | 4.03 | 0.60621 | 0.60669 | 1.0112 |
| 0.57613 | 9e-7 | 1.267 | 1.47 | 4.74 | 1.058 | 1.064 | 0.9234 |

H1, H2, (i), and the rate hold with bounded constants as k → 0. The last row used a short run (length 4.3), so its rate is less accurate.

4.3 Theorem 2 with a background that is not self-similar (`t_weak.py`, `weak.log`). a/ε² oscillates by a factor 5.7. Largest error on τ ≤ 1.5, divided by ε²:

| ε² | error of e^{−2A} | error of e^{−2A}Ȧ, three perturbations |
|---|---|---|
| 0.08 | 3.60 | 3.30, 3.52, 1.41 |
| 0.04 | 3.45 | 2.79, 3.55, 1.59 |
| 0.02 | 3.14 | 2.13, 3.21, 1.58 |
| 0.01 | 2.92 | 1.61, 2.89, 1.69 |

The errors are O(ε²). The functional ℓ does not follow e^{2A} in this file (−33% at ε² = 0.01). The reason: these data are not on the threshold, so (i) is violated by O(ε²), and this violation grows like e^{2A}.

4.4 The same background tuned to the threshold (`t_weak2.py`, `w2_*.log`), A up to 1.5 to 1.57:

| ε² | (2∫w₀² − 1)/ε² | ln(ℓ/ℓ₀)/(2A), bump | ln(ℓ/ℓ₀)/(2A), oscillating | largest abs(ln(ℓ/ℓ₀) − 2A) |
|---|---|---|---|---|
| 0.08 (tuning not converged) | 4.86 | 1.086 | 0.820 | 0.31, 0.73 |
| 0.04 | 3.59 | 1.037 | 0.906 | 0.35, 0.35 |
| 0.02 | 3.03 | 1.030 | 0.969 | 0.24, 0.14 |
| 0.02, other phase | 5.37 | 1.027 | 0.925 | 0.21, 0.30 |
| 0.01 | 2.76 | 1.017 | 0.989 | 0.13, 0.06 |

The ratio tends to 1 for both perturbations. This supports 1.1 for backgrounds that are not self-similar.

4.5 Threshold solution (`t_chop.py`, `chop_a.log`, `chop_b.log`; two data families; steps 0.04 to 0.0035). Steps above 0.01 are too coarse: the background leaves the threshold.
- Over one half echo ⟨a⟩ = 0.386, sup m = 1.141, sup abs(θ) = 1.27, sup abs(w) = 7.4 to 14.3.
- Growth rate of δ(2∫w²) over the last half echo: 2.68 to 2.71, against 2.67. This validates the linearization in the full nonlinear regime.

## 5. Theorem 3 (general background, rough norms)

**Statement.** Let a solution have bounded w and m on [0,t] × [0,∞) in the variables of Section 2. Let U(t) be the linear flow for η = δh, modulo constants. Then ‖U(t)‖ ≥ c₁e^{A(t)} on C⁰, and ‖U(t)‖ ≥ c_α exp(A(t) − α(t − A(t))) on C^α([0,1]), 0 < α < 1, with constants independent of t.

Proof. Take η₀ = ψ(ξ − n), ψ a fixed bump, n → ∞. The linear equation along rays is dη/dt = p(η − η̄) + ṗθ − ρ̇w. While the support stays in ξ ≥ n′, the integrals of η over x are O(e^{−n′}‖η‖). So η̄, ġ, ṁ, ṗ, and ρ̇ (an average of ṗ) are O(e^{−n′}‖η‖). On the support, p − a and ρ − a are O(n′²e^{−n′}). For fixed t, n′ → ∞ as n → ∞. So η(t) → e^{A(t)} × (transported bump), uniformly. The bump has compact support, so a constant does not change the bound by more than a factor 2. The position of the bump is n − t + A(t) + o(1), so its width in x changes by e^{t−A(t)}. This gives the Hölder statement. ∎

- 5.1 If a has average ⟨a⟩, the exponent is ⟨a⟩ − α(1−⟨a⟩). It is positive for α < ⟨a⟩/(1−⟨a⟩). If U(t) is bounded on C^α for each t, the uniform boundedness principle gives unbounded growth for a residual set of interior perturbations with δh in C^α, that is δφ in C^{1,α}. I did not prove the boundedness of U(t) on C^α.
- 5.2 The exponent equals the one of Theorem A in FEEDBACK.md for exterior perturbations. Here the perturbations are interior, and the statement is linear.
- 5.3 The constant is 1 × the cone average, for every background. For smooth perturbations it gives nothing: a fixed smooth bump leaves the cone after a finite time.
- 5.4 Check on the threshold solution. The ratio sup abs(η)/e^{A} stays 1.0000 while sup abs(η) grows to 12.6 (n = 14), and within 0.2% up to 10.0 (n = 10). The bumps were followed only while the numerical background stayed on the threshold.

## 6. First step that fails for a general singular point

6.1 An exact identity replaces 3.6. With 𝓔₀(t) = 2∫w²dξ = 2∫₀¹(1−x)(∂ₓh)²dx, equation (2.3) gives for every solution
 d𝓔₀/dt = −2γ(0)w(t,0)² + ∫(6p − 2ρ)w²dξ + 4∫w[(∂_ξp)θ − p e^{−ξ}θ/x]dξ.
In the weak regime this is 2a(𝓔₀ − 1) + O(ε⁴). So 𝓔₀ = 1 is the threshold, and its distance grows at rate 2a.

6.2 **The failing step is 3.3**: the approximation of θ inside the cone by w(t,0)θ̄. It needs w to vary slowly in ξ. For a background that is smooth at the cone, w ~ e^{−ξ}, so H2 and H1 with small ε contradict each other. The remainder is then as large as the main term.

6.3 Measured on the threshold solution (both families agree):
- 𝓔₀ lies between 41 and 59, not near 1.
- The exact identity in 6.1 holds: residual 6e-4 at step 0.0035, for a largest derivative 53.
- The main part 2a(𝓔₀−1) has rms 38. The remainder has rms 51.
So no perturbative correction of Theorem 1 reaches this solution.

6.4 The remainder has no sign that I could prove. That is the missing input for a general inequality. The positivity route also needs it: the kernel K in 3.5.3 is positive, but the maps of 𝓔̇ and ρ̇∂_ξw are not positive in general.

6.5 The constant 2 is not universal. At k² = 0.57613 the ratio to the cone average is 1.85 (4.2 and kss.py). This solution is smooth at the cone and is known in the literature (scan.py cites the rate 1.0654).

## 7. The budget on the cone (terms A, B, C of `budget.py`)

7.1 C = 1 is not exact. The balance λ = [A + B + C] is also valid with the weight abs(η)^{p−2}η for every p > 1. With other weights (`t_budget.py`, family 0.35, window 2.30):

| p | A | B | C | sum |
|---|---|---|---|---|
| 1.2 | 0.232 | 1.462 | 0.974 | 2.668 |
| 2 | 0.260 | 1.395 | 1.006 | 2.661 |
| 6 | 0.328 | 1.245 | 1.093 | 2.666 |

C runs from 0.94 to 1.10 over all windows and weights. The value 1.00 belongs to p = 2.

7.2 C depends on the frame. At fixed (t, ξ) the transport coefficient vanishes on the cone, so C = 0 exactly. The budget is then d(δh)/dt = a δθ + θ δa (`t_comove.py`):

| solution | a δθ | θ δa | sum |
|---|---|---|---|
| threshold, family 0.35, p = 2 | 1.593 | 1.075 | 2.668 |
| threshold, family 0.6, p = 2 | 1.592 | 1.066 | 2.659 |
| k² = 0.01, share of the rate | 0.3335 | 0.6665 | 1 |

So the statement "the local blueshift term gives only 10% of the rate" holds in the fixed-radius frame only. In the comoving frame it is 60%. The size of A, B, or C alone is not evidence about a mechanism.

7.3 Sign of the mass response [PROVED in the weak regime]. The growing perturbation is parallel to w at leading order. Then δa = 2a·α > 0 and δθ = αθ, so θδa = 2·aδθ. This is the split 1/3 : 2/3. The mass response has the sign of θ times the amplitude because the mass is quadratic in the field.

## 8. Not checked

- 8.1 No second reader for Section 3 and Section 5. The weakest places are the error terms in 3.5.4–3.5.5, the uniformity of C₁ in 3.7, and the identification 3.11.8.
- 8.2 Whether singular points that satisfy H1–H3 exist besides the k-family. The tuned data in 4.4 suggest it; I have no proof. Theorem 1 does not need or show that O is visible from outside.
- 8.3 Lemma 1 of FEEDBACK.md (3.2.1–3.2.4) was used as given.
- 8.4 The sign of the O(ε²) correction to 2⟨a⟩. It is positive for the k-family below 1/3 (numerical) and unknown in general.
- 8.5 Whether the solution at k² = 0.57613 is a naked singularity.
- 8.6 A bound that uses the interior supremum of μ/(1−μ) instead of the cone average. In the weak regime the two agree to leading order, so the theorem does not distinguish them.
- 8.7 Existing literature on 2∫(1−x)(∂ₓh)²dx as a threshold quantity. No search was made.
- 8.8 The nonlinear end states after the weak regime.

## 9. Files

`sim.py` (solver), `t_kfam.py`, `t_weak.py`, `t_weak2.py`, `t_chop.py`, `t_budget.py`, `t_comove.py`. Run them inside `feedback/inequality/` with `../.venv/bin/python`. No existing file was changed.
