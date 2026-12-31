# Counting growing rates of a singular interior (2026-12-28)

> **Prior-work note (2026-12-29, from PRIOR_WORK_3.md Section 1).** Item 1.7 (a smooth self-similar interior in every integer interval of kappa, with the same rates) is also stated in a draft in the public repository nmoinvaz/choptuik-large-d (first commit dated 2026-12-25; unrefereed).


Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, no second reader. Scripts and logs: `counting/`.
Labels: PROVED (complete argument here, exact algebra by script where named), PROVED UNDER ASSUMPTIONS, FORMAL, NUMERICAL ONLY, REFUTED.

## 1. Results

Prior work (added 2026-12-28, see `PRIOR_WORK_2.md` item 5 and `REVIEW_COUNTING.md`): the cases n = 0 and n = 1 of 1.8 are published in gr-qc/0207096 (Sections II D and III A), numerically. Cite it in any write-up. Not found in the literature: n ≥ 2, and the proofs 1.2 and 1.3.

Notation: K = k², q = 1 − K, κ = K/q, λ = growth rate per unit of T = −log(u* − u). λ = 1 is time translation, λ = 0 is the field shift. In `kss.py`, σ = λ − 1. "Self-similar interior" means the center-regular one, which exists and is unique up to scale for every 0 < K < 1 (2.6).

| no. | statement | label |
|---|---|---|
| 1.1 | On every background of the model, the gauge-invariant perturbation X = δφ at fixed (r, m) satisfies one scalar equation ∇ₐ(Z ∇ᵃX) = 0, Z = r²A²/(A² − NB), with A = ⟨∇r,∇φ⟩, N = ⟨∇r,∇r⟩, B = ⟨∇φ,∇φ⟩. It is regular where Z has no zero or pole. | PROVED (exact algebra) |
| 1.2 | Self-similar interior, every 0 < K < 1: the modes with Re λ > 1 are the bound states of a self-adjoint Schrödinger operator on a half-line, with energy −(λ−1)². So they are real and simple, and their number equals the number of zeros of one real solution at λ = 1. | PROVED |
| 1.3 | Every such rate satisfies 1 < λ < 2. | PROVED |
| 1.4 | For 0 < K ≤ 1/3 no physical mode has Re λ ≥ 1. | PROVED |
| 1.5 | The sign at the time-translation rate is the sign of ∫₀^∞ (G²)′ g dξ (3.4), with G an explicit background function. A rate above 1 needs G to decrease somewhere. | PROVED |
| 1.6 | Number of rates above 1: 0 for K < 0.53452, 1 up to 0.85245, 2 up to 0.93086, then 3 and more. | NUMERICAL ONLY |
| 1.7 | For every integer n ≥ 1 there is a smooth self-similar interior with κ in (n, n+1). K = 1/3 is the only one with K ≤ 1/2. So smooth interiors form an infinite sequence with K → 1. | PROVED |
| 1.8 | The n-th smooth interior has exactly n growing rates that are not symmetries, all real (n = 0 to 7). | NUMERICAL ONLY; conjecture for all n |
| 1.9 | "One sign change of ∂_u h inside C implies a rate above 1", for all self-similar interiors. | REFUTED: 1/3 < K < 0.5345 has one sign change and no rate above 1 (numerical; see 5.5 for a proof near K = 1/3). These interiors are not smooth at C. |
| 1.10 | Number of rates above 1 equals, has the parity of, or is at most the number of sign changes of ∂_u h, on smooth interiors. | all three REFUTED (Section 5) |
| 1.11 | "F vanishes at σ = 0 and F′(0) < 0 is the criterion" (SMOOTH_CASE.md 5.2.2), for the double-null mode function F. | REFUTED: F(0) ≠ 0. The criterion is the sign of F(0) itself (3.6). |
| 1.12 | Nakedness makes the sign at the time-translation rate negative. | REFUTED in the self-similar class: every member with a naked exterior has K < 1/3, and by 1.4 its sign is positive. |

1.13 The strongest statements are 1.1 to 1.4 together. The strongest single conjecture is 1.8.

## 2. The scalar equation

2.1 **Reduction.** Where dr and dφ are independent, use (r, φ) as coordinates, and let m(r, φ) be the mass function. The equations ∂ₐm = r²(A φₐ − ½B rₐ) give
 A = m_φ/r², B = −2m_r/r², N = 1 − 2m/r.
So m determines the full inverse metric. The scalar wave equation becomes one equation for m:
 (2.1) 2D m_rφ + m_φ D_r − 2m_r D_φ = 0, D = A² − NB.

2.2 **Linearization.** Put δm at fixed (r, φ) equal to m_φ X. Then X = −δφ at fixed (r, m), up to sign convention. The linearization of (2.1), reduced modulo (2.1), is exactly 2A²r² (√D/Z) ∂ₐ(D^{−1/2} Z g^{ab} ∂_b X) with Z = r²A²/D (`sym_master.py`, difference 0). This proves 1.1.
- 2.2.1 In null coordinates Z = r²(ζ+θ)²/(ζ−θ)², with ζ = rφ_u/r_u and θ = rφ_v/r_v.
- 2.2.2 In the Bondi form of `evo.py`: Z = r²(ḡφ_r/φ_u − 1)², φ_u at fixed r.
- 2.2.3 Zeros of Z: ⟨∇r,∇φ⟩ = 0. Poles of Z: φ_u = 0 at fixed r, where (r, φ) are not coordinates.

2.3 **Symmetries.** Time translation gives X = 0. It is not a solution of the scalar equation; it is removed. Field shift gives X = constant. For a self-similar background scaling gives the same solution as the shift.

2.4 **Test on a background that is not self-similar** (`pde_test.py`). Threshold solution, perturbation from the validated linear evolution. Where Z has no zero or pole in the window, the residual is between 2e−9 and 6e−3 (it is smallest far from zeros and poles). With r¹ or r³ in place of r² in Z the residual is 0.05 to 0.3. The check fails, as expected, in windows that contain a zero or a pole.

2.5 **Answer to step 2.** The system has two exact gauge solutions at every rate. This removes two dimensions, and the constraint removes one. A second-order scalar equation remains. It is formally self-adjoint.

2.6 **Self-similar interior.** Let l = −log t (center l = 0, cone l = ∞), w = kH, p = −ρ_b as in FEEDBACK.md 3.2:
 w′ = κ(1−w) + pw(w²/K + 2w − 1), p′ = −p − p²(1 + 2w + w²/K).
- 2.6.1 Existence for all 0 < K < 1. (p, Y = pw) satisfies a polynomial system. p′ ≤ −p − qp², so p stays bounded. Y > 0 is preserved. The mass aspect g = μ/(1−μ) stays ≥ 0, so Y² ≤ Cp, and p cannot reach 0 at finite l. The origin is a stable node with rates 1 and 1/q. The strong direction has g = −1 and is excluded. So w → 1 and p ~ λ₀t.
- 2.6.2 ζ − θ = −(w+K)/(k(1+qp)) < 0. So Z has no pole.
- 2.6.3 Put S = w(1+2qp) − K. Then A = 0 exactly when S = 0. At the center S = κx/6 + O(x²) > 0. On S = 0: S′ = K(1+qp)(1+4p+4qp²)/(1+2qp)³ > 0. So S > 0 on the whole interior, and Z has no zero except at the center.

2.7 **Normal form.** Let ξ = l/(2q), T′ = −½log(−u) − (1/2q)log(−v). Put
 G = R(z)·S/(w+K) = R·abs(ζ+θ)/abs(ζ−θ), that is √Z divided by (−u).
A mode X = e^{λT′}e^{−ξ}g(ξ) satisfies, with ν = λ − 1,
 (2.7) (G²g′)′ = [(G²)′ + ν²G²] g.
With ψ = Gg: −ψ″ + Vψ = −ν²ψ, V = (G″ + 2G′)/G. G ~ ξ² at the center, so V ~ 2/ξ². At the cone G → q/(1+K) times a constant, and V → 0 exponentially.
- 2.7.1 The equation depends on λ only through (λ−1)². So it is symmetric under λ → 2 − λ. The explicit solution at λ = 0, ψ = e^ξG, is also the center-regular solution at λ = 2.

## 3. Self-similar class: counting

3.1 **Mode function.** Let g_ν be the center-regular solution, g_ν(0) = 1, and g_ν ~ γ(λ)e^{νξ} + (decaying part). For Re λ > 1, a physical mode has bounded δm, δr, δφ profiles (times e^{λs}) at the cone, so g is O(e^{−νξ}) and γ = 0. In the other direction, a decaying g gives δm at fixed (r, φ), and m gives the metric, so it reconstructs the perturbed solution. X = 0 means that the perturbation is a coordinate change, that is time translation or a reparametrization. This class is the same for smooth and non-smooth K.

3.2 **Proof of 1.2.** V is real and bounded below. The center is limit point because V ~ 2/ξ². So the operator is self-adjoint, and γ(λ) = 0 with Re ν > 0 holds exactly when −ν² is an eigenvalue. So ν is real. Eigenvalues are simple. V decays exponentially, so their number is finite, and by Sturm oscillation it equals the number of zeros of g₀ on (0, ∞), including one that has moved to infinity from sign(g₀) ≠ sign(g₀′) there. For ν² > −min V: ψ″ > 0, so γ > 0. This is the sign at large rate, for every 0 < K < 1. For ν = iω, ω ≠ 0, a real solution cannot be purely outgoing, so no mode has Re λ = 1 except λ = 1. ∎

3.3 **Proof of 1.3.** At ν = 1 the center-regular solution is e^ξG. It has no zero by 2.6.3. So no eigenvalue has ν ≥ 1. ∎

3.4 **Sign at the time-translation rate.** At ν = 0, (2.7) gives (G²g₀′)′ = (G²)′g₀, so
 **G_∞² g₀′(∞) = ∫₀^∞ (G²)′ g₀ dξ**, and sign of this = (−1)^{number of rates above 1}.
In the Bondi frame, translation adds a factor (λ − 1) to the mode function. So this integral is the derivative of the Bondi mode function at λ = 1, up to a positive factor. The operator is self-adjoint, so g₀ is its own adjoint solution.
- 3.4.1 If G² is nondecreasing, then g₀ ≥ 1, g₀ never vanishes, and no rate exceeds 1.
- 3.4.2 Variational form: a rate above 1 exists exactly when ∫(G²f′² + (G²)′f²)dξ < 0 for some f of compact support in (0, ∞).

3.5 **Proof of 1.4.** G′/G is a positive factor times
 n = 2K³(1−w) + Ks(K² + 6Kw² − 4Kw + 2w³ − w²) − 2s²w(K² + 2Kw² + w³), s = qp (`sym_css.py`, `barrier2.py`).
- 3.5.1 As a quadratic in s, n has one positive and one negative root for 0 < w < 1. The resultant of n and n′ (modulo n) is a nonzero factor times (w² − K)(w − 1)·T. T is positive: its coefficients in K are 4, 2 + 24w − 10w², w²(12w² − 32w + 43), 2w³(13w² − 18w + 12), 3w⁴(2w−1)², and only the last can vanish.
- 3.5.2 So n′ can vanish on n = 0 only at w = k. There the roots are s = 2K/(3k+1) and s = (k−1)/2. The remainder vanishes at the negative root. At the positive root it is 4k¹⁴(k+1)⁴(2k²+2k+1)/(3k+1) > 0. So n′ has one sign on the positive root for all 0 < w, K < 1, and that sign is +.
- 3.5.3 n > 0 near the center. For K ≤ 1/3, w < 1 on the whole interior (REVIEW_K.md 2.4; at K = 1/3 the curve I = 0 gives w < 1). So n > 0 is preserved, G increases, and 3.4.1 applies. For ν = 0, g₀ is increasing, so λ = 1 has no second mode. ∎
- 3.5.4 For K > 1/3, NUMERICAL ONLY: G has one maximum and then decreases to the cone. For K < 1/2 this is the overshoot w > 1, that is kθ > 1 near the cone.

3.6 **Relation to `kss.py`** (`compare_kss.log`). D(σ) = C(σ)(σ + K)γ(σ + 1), and C has one sign for σ > 0 at all tested K. The factor σ + K is the gauge solution G_σ. D(0) = −0.587, −0.537, −0.076, +0.098, +0.320 at K = 0.3, 1/3, 0.52, 0.55, 0.57613. So D does not vanish at σ = 0; the time translation is not admissible in that gauge. The sign of D(0) changes when a rate passes 1.

3.7 **Checks.** Rates from (2.7) against `kss.py`: 1.023964 and 1.023964 at K = 0.55; 1.063957 and 1.06396 at 0.57613. Against the Bondi spectra of `zoo.py`: 1.2421, 1.3391, 1.3994. All agree. `kss.py` fails for κ ≥ 1.5, so there I have no comparison with it.

3.8 **Numbers over the family** (`css_count.log`). The class for λ > 1 is that of 3.1.

| K | rates above 1 | sign changes of ∂_u h | sign changes of A | G monotone |
|---|---|---|---|---|
| 0.02 to 1/3 (7 values) | none | 0 | 0 | yes |
| 0.34 to 0.52 (6 values) | none | 1 | 0 | no |
| 0.55 | 1.0240 | 1 | 0 | no |
| 0.63 | 1.145 | 1 | 0 | no |
| 0.71 | 1.261 | 2 | 0 | no |
| 0.86 | 1.017, 1.468 | 2 | 0 | no |
| 0.94 | 1.029, 1.191, 1.574 | 2 | 0 | no |
| 0.98 | five | not computed | | |

- 3.8.1 ∂_u h is proportional to K + 2w² + w³/K + κ(1−w)/p. For K < 1/3 it is positive, because w < 1 [PROVED]. For K > 1/2 its value at the cone is (1+K)(1−2K²)/(K(1−2K)). So the number of sign changes is odd for 1/2 < K < 1/√2 and even for K > 1/√2 [PROVED]. This has no relation to the number of rates.

3.9 **Field-shift rate, smooth interiors.** Here γ(0) = 0. The Melnikov formula is
 γ′(λ=0) = G_∞^{−2} · f.p. ∫₀^∞ e^{2ξ}G² dξ, f.p. = finite part. [FORMAL: analytic continuation in ν]
- 3.9.1 γ has simple poles at λ = 1 − qj, j ≥ 1. For κ in (n, n+1), n + 1 of them lie in (0, 1). So the number of real rates above 0 (translation omitted) has the parity of n if the integral is positive, and of n + 1 if it is negative [PROVED UNDER ASSUMPTIONS: 3.9, all pole residues nonzero, no mode at a pole].
- 3.9.2 The integral is positive in all cases computed: 2.356, 2.073, 2.065, 2.091, 2.120, 2.147, 2.170, 2.190 for n = 0 to 7 (three matching points agree to 5 digits or better; `finite_part.py`). The predicted parity agrees with the counts in 4.2 for all eight.
- 3.9.3 For K < 1/3 the corresponding sign at λ = 0 is the sign of c > 0 (FEEDBACK.md 3.3). It gives the mode with rate about 2K, which is below 1.

## 4. Infinite sequence of smooth interiors

4.1 **Proof of 1.7.** The cone node has an analytic curve w = 1 + Σ A_j p^j, and the orbit is smooth exactly when the coefficient C(K) of p^κ is zero (κ not an integer).
- 4.1.1 With u = w − 1 the recursion is (κ−j)A_j = coefficient of p^{j−1} in (a+1) + 3(a+1)u + (3a+2)u² + au³ + (p u_p)(3 + a + (2+2a)u + au²), a = 1/K. All coefficients are positive. So at κ = n: A_j > 0 for j < n, and the obstruction R_n = (κ−n)A_n is positive.
- 4.1.2 Near κ = n, C = −R_n/(κ−n) + O(1). (Remove the first n − 1 terms, put w = … + pⁿy, and integrate y from a fixed p.) So C → −∞ as κ → n⁺ and C → +∞ as κ → (n+1)⁻. C is continuous between. So it has a zero in (n, n+1) for every n ≥ 1.
- 4.1.3 At κ = n the orbit contains pⁿ log p with coefficient R_n ≠ 0, so it is not smooth.
- 4.1.4 For 1/3 < K < 1/2: I > 0 is preserved (FEEDBACK.md 3.2.2 with κ > 1/2). The curve C = 0 has I/p → 3(1−3K)/(1−2K) < 0. So C ≠ 0. With REVIEW_K.md Section 2, K = 1/3 is the only smooth interior with K ≤ 1/2. ∎
- 4.1.5 `residues.py` confirms R_n > 0 for n ≤ 40 in exact arithmetic. I found one zero per interval; uniqueness is not proved.

4.2 **Table** (`smooth_seq.log`, `smooth_spec2.log`; 60 digits, resolutions 60 and 80). λ = 1 and λ = 0 are omitted.

| n | K | sign changes of ∂_u h | rates above 1 | rates in (0,1) | complex, Re > 0 |
|---|---|---|---|---|---|
| 0 | 1/3 | 0 | 0 | 0 | none |
| 1 | 0.5761319757 | 1 | 1: 1.06396 | 0 | none |
| 2 | 0.6968790018 | 1 | 1: 1.24205 | 1: 0.66940 | none |
| 3 | 0.7655895725 | 2 | 1: 1.33908 | 2: 0.81394, 0.49529 | none |
| 4 | 0.8093510178 | 2 | 1: 1.39945 | 3: 0.90724, 0.62400, 0.39463 | none |
| 5 | 0.8395110413 | 2 | 1: 1.44046 | 4: 0.97206, 0.71500, 0.51001, 0.32853 | none |
| 6 | 0.8615061528 | 2 | 2: 1.47007, 1.01960 | 4: 0.78239, 0.59637, 0.43272, 0.28164 | none |
| 7 | 0.8782358640 | 2 | 2: 1.49243, 1.05591 | 5: 0.83420, 0.66315, 0.51384, 0.37644, 0.247 (*) | none |
| 8 | 0.8913793176 | 2 | 2: 1.50990, 1.08454 | 6 or more, last ones not converged | not resolved |
| 9 to 13 | 0.90197, 0.91069, 0.91799, 0.92419, 0.92952 | 2 | 2 | not resolved | not resolved |
| 14 | 0.9341493438 | 2 | 3: 1.56619, 1.17831, 1.01052 | not resolved | not resolved |

(*) not converged at this resolution. For n ≥ 8 the raw lists contain complex pairs that move with the resolution; I do not count them.

4.3 For Re λ > 1 complex rates are excluded by 1.2 for every K.

## 5. Tests of the sign-change statements

| statement | smooth sequence | non-smooth members |
|---|---|---|
| number above 1 = sign changes | REFUTED (n = 3) | REFUTED (K = 0.4) |
| same parity | REFUTED (n = 3) | REFUTED (K = 0.4) |
| number above 1 ≤ sign changes | REFUTED (n = 14: 3 against 2) | REFUTED (K = 0.94) |
| number above 1 ≥ sign changes | REFUTED (n = 3) | REFUTED (K = 0.4) |
| no sign change ⇔ no growing rate except symmetries | holds for n = 0 to 14 [NUMERICAL ONLY] | REFUTED for 0 < K < 1/3 |
| at least one sign change ⇒ at least one rate above 1 | holds for n = 1 to 14 [NUMERICAL ONLY] | REFUTED for 1/3 < K < 0.5345 |

- 5.1 Nothing in the equations that I know bounds the number of sign changes of ∂_u h in general. In this sequence it stays at 2 up to n = 14, while the number of growing rates increases. So the two numbers are not linked.
- 5.2 Naked members, 0 < K < 1/3: zero sign changes [PROVED], and one growing mode with rate near 2K in the class of REVIEW_K.md Section 6 [existence PROVED there; exactly one is NUMERICAL ONLY]. So "zero sign changes ⇒ no growing rate" is false in that class. The mode's rate is below 1.
- 5.3 For 1/3 < K < 1/2 the same class has two rates in (0,1), for example 0.104 and 0.782 at K = 0.4 [NUMERICAL ONLY, `kss_low.log`]. The larger one continues the naked family's mode through K = 1/3 (0.6607 at 0.33, 0.6696 at 0.335). The values suggest that it is the same branch that passes 1 at K = 0.5345 and gives 1.064 at 0.57613.
- 5.4 The quantity that does count is the number of zeros of g₀ (3.2).

- 5.5 Proof for K slightly above 1/3 that a sign change does not give a rate above 1. At K = 1/3 the sign integral 3.4 is strictly positive, and it is continuous in K. So no rate above 1 exists for K in some interval above 1/3. There c < 0 (4.1.4) and κ < 1, so κ(1−w)/p → −∞ at the cone, while ∂_u h > 0 at the center. So ∂_u h has an odd number of sign changes. That this number is one is numerical.

## 6. Threshold solution

6.1 **Characteristic function** E(w) = det(w − P), P the half-echo map (`dss.log`; M = 48, 64, 96 nodes, 3 phases, 2 families, 18 runs).

| quantity | value in all 18 runs |
|---|---|
| E at large w | + |
| E just above the translation multiplier e^{Δ/2} ≈ 5.6 | − |
| E just below it | + |
| E′ at it | negative |
| real multipliers above it | one: 99.0 to 100.1 |
| real multipliers below −5.6 | none |

The parity argument reproduces the count. For a matrix this is an identity, so it is a consistency check and not evidence for a cause.

6.2 **Formula.** Let r and ℓ be the right and left vectors of time translation. For h(w) = 1/(c·(w−P)⁻¹b): h′(w_T) = (ℓ·r)/((c·r)(ℓ·b)). ℓ·r does not depend on the phase, so it is the mean over one period of ∫ℓ(T,x) ∂_uh(T,x)dx. The formula agrees with finite differences to 3 digits. But h has 1 to 3 sign changes above w_T, from zeros and poles, and the sign of h′(w_T) depends on b. So this formula alone does not give the parity.
- 6.2.1 Better: P acts on the quotient by the translation vector, and E′(w_T) = E_quotient(w_T). The quotient is the space of X. This is the analog of 3.4. I did not find an explicit integral for its sign.

6.3 **First failing step.** φ_u at the center changes sign each half echo. So Z has poles at some times inside C. Measured: one pole curve on (0, r_c) for 10 of 16 phases, and one or two zero curves of Z at every phase. The equation is then singular, the quadratic form is not positive, and 3.2 does not apply. The equation is also not separable.
- 6.3.1 The rate 2.674 is above 2. By 1.3 this cannot occur for a self-similar interior. The proof of 1.3 uses that Z has no zero and no pole. The threshold solution has both.

## 7. Step 4: what fixes the sign

7.1 In the self-similar class the sign is that of ∫(G²)′g₀dξ, G = r abs(ζ+θ)/(abs(ζ−θ)(u*−u)) on a slice u = const. A negative sign needs G to decrease on part of the slice, and enough of it (3.4.2).

| case | G | sign | rates above 1 |
|---|---|---|---|
| naked, K < 1/3 | increasing | + | 0 |
| homogeneous collapse, K = 1/3 | increasing | + | 0 |
| K = 0.57613 | decreasing near C | − | 1 |
| threshold solution | Z has zeros and poles | − (6.1) | 1 |

7.2 **Not implied by nakedness.** In the self-similar class a naked exterior needs K < 1/3 (REVIEW_SMOOTH_CASE.md 8.2). By 1.4 the sign is then positive. So here nakedness and a negative sign exclude each other. K = 0.57613 has a negative sign and is not naked.
- 7.2.1 No member is both smooth across C and naked. So the question for smooth naked solutions is empty in this class, and the class gives no evidence for it. I did not compute exteriors again; I used the reviewed result.

7.3 **Not implied by a count of sign changes** (Section 5).

7.4 **Sharpest true statement.** For a self-similar interior, a rate above 1 exists exactly when the inequality ∫G²f′² ≥ −∫(G²)′f² fails for some f. This requires that G is not monotone, which requires K > 1/3. Numerically it holds exactly for K > 0.5345. Every smooth interior except homogeneous collapse has K > 1/2.

7.5 **Consequence for the target.** For naked solutions the useful symmetry rate is λ = 0, not λ = 1. For K < 1/3 the sign at λ = 0 comes from the non-smooth coefficient c. For smooth interiors it is the finite-part integral 3.9.

## 8. Most promising lemmas

8.1 Every smooth self-similar interior with K > 1/3 has a rate above 1. By 4.1 all have K > 1/2. It is sufficient to give, for K ≥ 0.57, one trial function in 3.4.2, or a certified zero of g₀. First failing step: a trial function that works at K = 0.576, where the binding is weak (ν² = 0.004).
8.2 The n-th smooth interior has exactly n growing rates. Parity would follow from a positive finite part (3.9).
8.3 For periodic solutions: choose a variable that is regular at φ_u = 0. The dual variable has weight 1/Z and exchanges zeros and poles, so it is not sufficient, because both occur.

## 9. Not checked

- 9.1 No second reader. Read first: 3.1 (which modes the scalar equation describes), 3.5.2, and 4.1.2.
- 9.2 3.9 is formal. The residues at the poles were not computed.
- 9.3 1.6 and 1.8 are floating-point results, not certified. Rates below 1 are not converged for n ≥ 8, and for n = 7 the last one.
- 9.4 Uniqueness of the smooth interior in each interval (n, n+1).
- 9.5 "One maximum of G" for K > 1/3, and at least one sign change of ∂_u h for K > 1/√2, are numerical.
- 9.6 For λ < 1 the relation between γ = 0 and admissible modes was tested, not proved.
- 9.7 No literature search. The scalar equation 1.1 may be known.
- 9.8 Nonlinear statements and nonspherical perturbations.

## 10. Files (`counting/`, run with `../.venv/bin/python`)

sym_master.py (2.2), sym_css.py (2.6, 2.7), barrier2.py (3.5), css_count.py (3.8), compare_kss.py (3.6), kss_low.py (5.3), finite_part.py (3.9), residues.py (4.1), smooth_seq.py 14 28 40 and smooth_spec2.py (4.2), pde_test.py (2.4, 6.3), dss.py (6.1, 6.2). Logs have the same names.
