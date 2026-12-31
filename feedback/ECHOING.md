# Growing directions of echoing interiors (2026-12-29)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, no second reader. Scripts and logs: `echoing/`.
Labels: PROVED (argument in this file, given the cited reviewed bounds), PROVED UNDER ASSUMPTIONS, FORMAL, NUMERICAL ONLY (floating point), REFUTED (by proof or numerically, as stated).

## 1. Results

1.1 **Status of the lemma.** For echoing interiors that are smooth at the past cone the lemma stays OPEN. It is now proved for weak echoing interiors, and these are never smooth at the cone. Two proposed ways to a proof are refuted.

1.2 **Notation.** r_C = radius of the past cone C of O. t = −log r_C, x = r/r_C, ξ = −log(1−x). h = ∂_r(rφ), w = h_ξ, θ = h − (1/x)∫₀ˣh. A dot is a linear perturbation at fixed (t, ξ), so ẇ = ∂_ξ δh. a = μ/(1−μ) on C, A(t) = ∫₀ᵗa, ⟨·⟩ = time mean. P = period, P₀ = 3.4454 (threshold solution). "Alternating" means h → −h after P/2. "Translation" is v = ∂_u h at fixed r. S = L h − h_t is the source of the amplitude perturbation (AMPLITUDE_CONE.md 1.2). For a norm N, a₁ = ⟨ĥ, S⟩/N(ĥ), ĥ = h modulo translation. The criterion of AMPLITUDE_CONE.md 7.2 is a₁ > 0. λ = growth rate.
 k(ξ,η) = (1−e^{−min(ξ,η)})e^{−max(ξ,η)}, B(f,g) = ∬k f g dξdη,
 (1.1) Q[f,g] = ½∬e^{−abs(ξ−η)}(1−e^{−min(ξ,η)})² f(ξ)g(η) dξdη.

| no. | statement | label |
|---|---|---|
| 1.3 | **Weak singular points, periodic or not, no slow variation needed.** If abs(w) ≤ Fε, abs(w_ξ) ≤ Fε, and ∫a ≥ cε²(t₂−t₁) − C₀, then for small ε the top growth rate in the class of bounded ẇ is 2⟨a⟩(1+O(ε²)). A smooth perturbation supported strictly inside the cone has this growth. It is not a symmetry. | PROVED (Section 2), given INEQUALITY.md 3.1 (refereed) |
| 1.4 | Such echoing interiors exist: for every period P and every nonzero C² function f of period P, there is one with w(t, center) = εf(t), ε small. If f alternates, the interior alternates. | PROVED (2.7); the C¹ step is brief |
| 1.5 | On this class the growing direction is ẇ = w − w_ξ, that is δh = h − (1−x)h_x, up to O(ε³). | PROVED (2.5) |
| 1.6 | On this class 2Q[w,w] = 1 + O(ε²), and a₁ = 2a(1+O(ε²)) at every time in the norm Q. So there the criterion is equal to the growth rate. | PROVED (2.4, 2.8) |
| 1.7 | **Amplitude gap.** There is an absolute ε₀ > 0: a nontrivial periodic interior, of any period, with bounded ∂_x h has sup (1−x)abs(∂_x h) > ε₀. So 1.3 contains no interior that is smooth at the cone. | PROVED (Section 3) |
| 1.8 | "Naked ⇒ period mean of a₁ > 0." | REFUTED numerically, for interiors that are rough at the cone, in four weights, modulo translation (4.3) |
| 1.9 | "a₁ > 0, at every time or in the mean, implies growth", from S = Lh − h_t alone | REFUTED by a 2×2 example (5.1) |
| 1.10 | "Growth implies a₁ > 0 in the mean" | REFUTED numerically, same class and weights (4.3) |
| 1.11 | A sufficient condition with four numbers per time window, without periodicity | PROVED (5.2). It fails at most phases of the threshold solution for the norms tested |
| 1.12 | "λ ≥ 2⟨a⟩ for alternating interiors" (suggested by 1.3 and by 36 random cases) | REFUTED numerically: ratio 0.922 (4.4) |
| 1.13 | λ > ⟨a⟩ on all 68 alternating interiors computed and on the threshold solution; smallest λ/⟨a⟩ = 1.84 | NUMERICAL ONLY |
| 1.14 | The time mean of the potential in the gauge-invariant equation exists on alternating interiors | REFUTED (PROVED, Section 6) |
| 1.15 | A soft argument that uses only scaling, smoothness, nakedness, and stability | No contradiction found. A published fluid example blocks it, if its numerics are right (Section 7) |

## 2. Weak echoing singular points

2.1 **What is new.** INEQUALITY.md, Theorem 1, assumes abs(w_ξ) ≤ Fε³ (slow variation). An echoing solution with period O(1) has w_ξ of size ε. Then the term ρ̇w_ξ, the displacement of the rays, is as large as the main term. I keep it. The proof then gives the same rate.

**Assumptions**, for all t ≥ 0: H1: abs(w) ≤ Fε. H2: abs(w_ξ) ≤ Fε. H3: ∫_{t₁}^{t₂}a dt ≥ cε²(t₂−t₁) − C₀.
Constants C depend on F, c, C₀ only; C_L also on a window length L. M = sup abs(ẇ(0)).

2.2 **Equations** (INEQUALITY.md 2.3, 3.1). w_t = (1−ρ)w_ξ + aw + 𝓔. With b = (1+ξ)³e^{−ξ}: abs(𝓔) ≤ Cε³b, abs(𝓔̇) ≤ Cε²Mb, ρ and ρ−a are O(ε²) and O(ε²b), abs(ρ̇−ȧ) ≤ CεMb. These bounds use H1 only. Differentiate once: the source of w_ξ is O(ε³b) under H1 and H2. Let ξ₀(t,ξ) be the label at time 0 of the ray at (t,ξ), and z(t) = ξ₀(t,0). Then
- 2.2.1 w = e^A w₀(ξ₀) + O(ε³), w_ξ = e^A w₀′(ξ₀) + O(ε³), and ξ₀ = z + ξ + O(ε²(1+ξ)), z′ = 1+O(ε²).
- 2.2.2 At ξ = 0, for ζ = z(t): abs(w₀(ζ)) + abs(w₀′(ζ)) ≤ Cεe^{−A(t)}. So ∫_{z(t)}^∞abs(w₀) ≤ (C/ε)e^{−A(t)} by H3.

2.3 **Mass on the cone.** a = ∫₀¹θ²dx + O(ε⁴) and θ = x⁻¹∫₀^ξ(1−e^{−ξ′})w dξ′. Exchange the integrals: a = B(w,w) + O(ε⁴), ȧ = 2B(w,ẇ) + O(ε³M). The size of w_ξ is not used. Write f^z(ξ) = f(z+ξ). Two exact facts:
- 2.3.1 Q[f,g] = ∫₀^∞B(f^s,g^s)ds. (For fixed ξ < η, ∫₀^ξ(1−e^{−σ})e^{−σ−(η−ξ)}dσ = ½e^{−(η−ξ)}(1−e^{−ξ})².)
- 2.3.2 B(f,f_ξ) and Q[f,f_ξ] are boundary terms: 2B(f^z,(f_ξ)^z) = d/dz B(f^z,f^z), and 2Q[f,f_ξ] = −B(f,f).

2.4 **Sum rule: 2Q[w,w] = 1 + O(ε²) at every time.** By 2.2.1, a = e^{2A}q(z) + O(ε⁴) with q(z) = B(w₀^z,w₀^z). H3 gives A → ∞, so ∫₀^∞2ae^{−2A}dt = 1. The errors give ∫ε⁴e^{−2A}dt = O(ε²). Use 2.3.1. The assumptions do not change under a time shift. ∎

2.5 **Linear flow on a window t ≤ L/ε².** Let Ȧ = ∫ȧ. Then abs(ȧ) ≤ Cε sup abs(ẇ), and Gronwall gives sup abs(ẇ) ≤ C_LM. Integrate ẇ_t = (1−ρ)ẇ_ξ + aẇ + ȧw − ρ̇w_ξ + 𝓔̇ along rays. Use ρ̇ = ȧ + O(εMb), and ∫b dt ≤ C on a ray:
 (2.1) ẇ(t) = e^A[ẇ₀ + Ȧ(t)(w₀ − w₀′)](ξ₀) + O_L(ε²M).
- 2.5.1 Insert this in ȧ = 2B(w,ẇ). With β₀(z) = B(w₀^z,ẇ₀^z): ȧ = 2e^{2A}[β₀ + Ȧ(q − ½q′)] + O_L(ε³M). So
 (e^{−2A}Ȧ)′ = 2β₀ − q′Ȧ + O_L(ε³M).
 ẇ₀ is only bounded. So use the ray label as the integration variable; k is Lipschitz.
- 2.5.2 The displacement term is a total derivative: ∫q′Ȧ = [qȦ] − ∫qȧ. Here q = O(ε²), Ȧ = O_L(M/ε), ȧ = O_L(εM), and the window has length L/ε². So it is O_L(εM). Therefore
 (2.2) e^{−2A}Ȧ = 2∫₀^{z(t)}β₀dz + O_L(εM).
- 2.5.3 Put ℓ_t(ẇ) = 2Q[w(t),ẇ(t)]. By (2.1), 2.3.1, 2.3.2, 2.4, and (2.2):
 (2.3) **ℓ_t(ẇ(t)) = e^{2A(t)}ℓ₀(ẇ₀) + O_L(εM).**
 The term −2Ȧe^{2A}Q[w₀^z,(w₀′)^z] is ȦB = O_L(εM).
- 2.5.4 D := w − w_ξ. ℓ(D) = 1 + O(ε²), so (2.2) gives Ȧ = e^{2A} − 1 + O_L(ε²), and (2.1) gives that D(0) is mapped to e^{2A}D(t) + O_L(ε³). The amplitude w itself is mapped to w + (e^{2A}−1)(w−w_ξ).

2.6 **End of the proof.** If ℓ₀(G) = 0, then e^{−2A}Ȧ = −2Q[w₀^z,G^z] + O_L(ε‖G‖). By 2.2.2 this is at most (C/ε)e^{−A}‖G‖. Then (2.1) gives ‖G(t)‖ ≤ (C₁e^A + C_Lε²)‖G‖, and C₁ does not depend on L. Write ẇ = αD + G, β = ε·abs(α). On one window
 β₁ = e^{2A}β + O_L(ε²)(β+‖G‖), ‖G₁‖ ≤ C₁e^A‖G‖ + O_L(ε²)(β+‖G‖).
- 2.6.1 These are the two lines of INEQUALITY.md 3.8. Choose L with C₁e^A ≤ ½e^{2A} on a window, and then ε small. The top rate is 2⟨a⟩(1+O(ε²)). Growth occurs from every datum with ‖G‖ ≤ Rβ, ε < ε₀(R).
- 2.6.2 A smooth cutoff of w at large ξ is such a datum: ℓ = 1 + O(ε²) + O(e^{−A}), and ‖·‖ ≤ Cε.
- 2.6.3 Not a symmetry: the field shift has ẇ = 0; scaling has ẇ = w_t, which stays bounded; translation has rate 1 per unit T, not 2⟨a⟩, and unbounded ẇ if the background is rough at the cone. ∎

2.7 **Existence.** Let f be C², period P, not zero. Take the set of w(t,ξ), period P in t, with abs(w), abs(w_ξ) ≤ Fε, F = 4(sup abs(f) + sup abs(f′)). Let 𝒯w be the solution of the transport equation 2.2 with a, ρ, 𝓔 computed from w, and center value εf(t). It exists, because each ray reaches the center at a later time.
- 2.7.1 𝒯 maps the set to itself: errors are O(ε³), and w_ξ(t,0) = O(ε) by the equation.
- 2.7.2 Use the norm sup e^{−ξ/4}abs(w). θ, a, ρ, and 𝓔 are integrals against e^{−ξ}, so their changes are controlled by this norm. A change ‖δw‖ changes exponents and arrival times along a ray of length ξ by at most Cε(1+ξ)‖δw‖. So abs(δ𝒯w) ≤ Cε²(1+ξ)‖δw‖, and 𝒯 is a contraction. C¹ regularity follows from the same estimate for differences (written briefly).
- 2.7.3 H3: over a period the mean of a is ε²Σ_n abs(f_n)²/(1+ω_n²) + O(ε⁴) > 0, with f_n the Fourier coefficients and ω_n = 2πn/P.
- 2.7.4 If f(t+P/2) = −f(t), uniqueness gives the same symmetry for w, and φ at the center is periodic without drift. ∎
- 2.7.5 At the cone h_x ~ (1−x)^{−1+⟨a⟩}·(oscillation) at leading order. So h is absolutely continuous and is not C¹.
- 2.7.6 **Nakedness.** On C, ⟨φ_t⟩ = 0. The notes in PRIOR_WORK_2.md 4.3 say that Cicortas–Kehle (2412.09540) construct naked exteriors for small data that are periodic in φ. If that theorem applies to these cone data, 1.3 and 1.4 give naked, alternating singular points with a regular center that are unstable to smooth interior perturbations. PROVED UNDER THIS ASSUMPTION. I did not check the match of norms.

2.8 a₁ in the norm Q. Differentiate the family (1+s)w: S_ξ = ȧ(w−w_ξ) + O(ε³b) with ȧ = 2a + O(ε⁴). So 2Q[w,S_ξ] = 2a(1+O(ε²)), because the remainder pairs with w to O(ε⁴). Translation has infinite Q-norm on these backgrounds, so no projection is made. ∎

2.9 **Test** (`weak.py`, `check_per.py`). The periodic background is computed by a march from the center (4.1).

| center function | ε | ⟨a⟩ | (2Q−1)/⟨a⟩ | mean a₁/(2⟨a⟩) | growth exponent of Ȧ per unit of A |
|---|---|---|---|---|---|
| one harmonic, P₀ | 0.40 | 0.0592 | −1.09 to −1.04 | 1.064 | 2.118 |
| | 0.28 | 0.0296 | −1.02 to −1.00 | 1.030 | 2.057 |
| | 0.20 | 0.0152 | −0.98 to −0.97 | 1.015 | 2.030 |
| | 0.14 | 0.0075 | truncated domain | 1.007 | 2.014 |
| three harmonics, 2P₀ | 0.40 | 0.0673 | −0.64 to −0.57 | 1.042 | 2.046 |
| | 0.20 | 0.0171 | −0.46 to −0.45 | 1.009 | 2.023 |

The deviations are proportional to ⟨a⟩ ~ ε² (the last entry has a short run). ⟨a⟩ agrees with 2.7.3: 0.003835 against 0.003844 at ε = 0.1.

## 3. The amplitude gap

3.1 **Theorem.** There is an absolute ε₀ > 0. Let an interior exist for all t ≥ 0, with abs(∂_xh) ≤ M for a constant M, and with limsup_t sup_ξ abs(w) ≤ ε₀. Then w → 0 as t → ∞. In particular a periodic one is trivial.
Proof. Let l be the limsup. Trace a ray back by a time τ. There ξ ≥ τ(1−Cl²), and abs(w) = (1−x)abs(h_x) ≤ Me^{−ξ}. Sum the source Cl³b along the ray with the amplification e^{Cl²(t−s)}. So l ≤ Me^{−(1−Cl²)τ} + Cl³. Let τ → ∞. Then l ≤ Cl³, so l = 0 if ε₀ is small. ∎

3.2 Meaning: an interior that is smooth at the cone cannot be weak. So no expansion in the amplitude reaches the lemma. This is the first failing step of Section 2 for smooth interiors, now as a theorem. ε₀ is not explicit. The threshold solution has sup abs(w) = 12.5.

## 4. Nakedness as a hypothesis

4.1 **Interiors from data on the center** (`per.py`). For any periodic φ(center) the interior is computed exactly periodically: march outward in the ray label and use periodicity in time. The result is second order in the step (ratios 3.8 to 4.0).
- 4.1.1 Control: the center function of the threshold solution gives ⟨a⟩ = 0.3861, max abs(θ₀) = 0.463, max μ = 0.5328, and rate 2.673 and 2.674 at two resolutions. The known values are 0.386, 0.460, 0.533, and 2.67.
- 4.1.2 An interior for prescribed **smooth** naked cone data cannot be generated in this way. The interior has one free periodic function, and smoothness at C is one more functional equation (SMOOTH_NAKED.md 2.4). In all 36 random cases below the rough part at the cone is not zero (0.012 to 8.3). For the threshold solution it is below 4e−4. So this section tests the statement on a larger class.

4.2 **What "naked, smooth exterior, periodic" gives on C.** For alternating data, ⟨ζ₀⟩ = 0, ⟨a₀θ₀⟩ = 0, and θ₀ has a zero. In general (H) of SMOOTH_NAKED.md fails. These facts restrict only the values on C.
- 4.2.1 **First failing step.** γ̇ = 0 and γ̇_x = ṁ ≥ 0 at C. So the sign of ṁ there holds for every background and carries no information on nakedness. a₁ is an integral over the interior, and I found no identity that ties it to ⟨ζ₀⟩, ⟨a₀⟩, or θ₀.

4.3 **Counter-construction.** a₁ is tested in the norm Q (no projection) and in the weights x^p(1−x)^q, (p,q) = (0,3.5), (1,3.5), (2,3.5), (1,5), modulo translation. For these q translation has finite norm on rough interiors.

| set | naked | mean a₁ with weights |
|---|---|---|
| 36 random alternating interiors, P = P₀/2, P₀, 2P₀, ⟨a⟩ from 0.02 to 0.53 (`ensemble.csv`) | 36 of 36 | positive in all four weights. At single times it is negative for 6 cases |
| 96 center functions with drift, φ = κU + A cos, κ = 0.1 to 0.62 (`drift.log`) | 4 | positive for the 4 naked ones. For the weight (1,3.5) it is negative in 15 cases, all trapped, all close to constant data |
| 32 alternating interiors, P = 2P₀, 3P₀, 4P₀, 6P₀ (`longp.log`) | 27 | **negative in all four weights for 9 naked cases** |

- 4.3.1 Example: φ = cos(2πU/P), P = 4P₀, ⟨a⟩ = 0.0852. Naked at three settings of the ray code. Means −0.063, −0.056, −0.046, −0.085, equal at two resolutions to 1e−4. The measured growth rate is +0.168. So nakedness does not imply the sign, and growth does not need the sign.
- 4.3.2 In the norm Q the mean is positive in all 164 cases. But it is also positive for 3000 random profiles, and an adversarial search over polynomials of degree 10 found no negative value (`negcheck.log`, `qsign.log`). So without the projection this sign holds for backgrounds of every kind. It cannot separate anything. With the projection it is −0.556 for k² = 1/3, and +1.22, +1.37, +1.46, +1.54 for n = 1 to 4, and +0.70 to +4.08 on the threshold solution.
- 4.3.3 What stays possible: "naked ⇒ mean of a₁ > 0" for interiors that are **smooth** at the cone. The threshold solution is the only known test. It gives 1.59 to 3.13.

4.4 **Growth rates** (`rates.csv`, `longp.log`). The background is reset to the periodic solution 12 times per half period. Every one of the 68 alternating interiors has a growing smooth interior perturbation.
- 4.4.1 First set: λ/(2⟨a⟩) = 1.001 to 4.51. Two grid spacings agree to 1 %. Second set: 0.922 to 1.143, one grid spacing (0.02).
- 4.4.2 So 2⟨a⟩ is not a lower bound. λ > ⟨a⟩ holds in all cases, with smallest ratio 1.84.

## 5. Sufficiency of the criterion

5.1 **It is not sufficient [PROVED].** Take L = [[1, −3],[3, −2]] and the constant background h = (1,0). Then S = Lh − h_t = (1,3) and a₁ = 1 > 0 at every time. The eigenvalues have real part −1/2. So S = Lh − h_t and a₁ > 0 do not give growth. The missing information is the action of L on the complement of h.

5.2 **Window proposition [PROVED].** Let P_j be the flow over consecutive windows, modulo translation, and e_j unit axes. Put
 g_j = ⟨e_{j+1},P_je_j⟩, τ_j = norm of the part of P_je_j orthogonal to e_{j+1}, σ_j = norm of f ↦ ⟨e_{j+1},P_jf⟩ on e_j^⊥, p_j = norm of the map e_j^⊥ → e_{j+1}^⊥.
 If κ_j > 0 satisfy
 (5.1) τ_j + p_jκ_j ≤ κ_{j+1}(g_j − σ_jκ_j), g_j − σ_jκ_j > 0,
 then the cone {‖f^⊥‖ ≤ κ_j⟨e_j,f⟩} is mapped into the next one, and ⟨e_j,f⟩ grows at least by Π(g_j − σ_jκ_j). No periodicity is used.
 Proof: insert f = αe_j + f^⊥, ‖f^⊥‖ ≤ κ_jα. ∎
- 5.2.1 For a period map, (5.1) has a solution with constant κ exactly when g > p and (g−p)² > 4τσ (σ > 0). For the amplitude axis on an echoing background, g = 1 + ⟨e, ∫P S⟩ after normalization. So a₁ enters only g. **The extra bounds that are needed are τ, σ, and p.**
- 5.2.2 Is one of them controlled by the background? None is, at present. τ is the flow applied to one explicit function, S. σ needs the adjoint flow, and p needs the flow on the whole complement of h. I have no bound for them in ⟨a⟩, sup μ, or ζ.

5.3 **Numbers over one half echo** (`daxis.log`, two resolutions). Ratio = (g−p)·abs(g−p)/(4τσ); it must exceed 1. "Cone" is the margin of the sharper quadratic-form test.

| background | axis h, x(1−x): ratio; cone | axis D = h−(1−x)h_x, x(1−x)^{1.5}: ratio; cone |
|---|---|---|
| control k² = 1/3 | −6.4; none | −12; none |
| n = 1, 2, 3, 4 | 0.55, 0.63, 0.49, 0.37; +0.11, +0.17, +0.14, +0.10 | 0.72, 0.97, 0.82, 0.61; +0.17, +0.26, +0.22, +0.17 |
| threshold, 12 phases | 0.23 to 1.70, above 1 at 2 phases; +0.30 to +0.55 | 0.25 to 1.16, above 1 at 1 phase; +0.18 to +0.58 |

- 5.3.1 So the four norms are not enough at one half echo. The directions of the vectors are needed. This agrees with AMPLITUDE_CONE.md 5.2.
- 5.3.2 The direction D from the weak theorem is closer to the growing mode than the amplitude. In the weight x(1−x) the angles to the mode are 10° to 22° for D and 32° to 37° for h on the threshold solution (6 phases), and 19° against 37° for n = 1. D uses no computed eigenvector. In the norm Q the amplitude is closer at one phase (4.86).
- 5.3.3 The norm Q is not usable for smooth backgrounds: σ and p increase by a factor of about 30 from degree 20 to 32. So the flow appears not to be bounded in it.

## 6. The gauge-invariant equation for V = δm at fixed (r, φ)

6.1 **Correction to the premise.** The equation ∇ₐ(ρ∇ᵃV) = UρV has ρ = 1/(r²D), and D = 0 where φ_u = 0. So its weight is singular there. It is regular only at ⟨∇r,∇φ⟩ = 0 (FLOQUET_COUNT.md 1.1).
6.2 **Every echoing interior with periodic φ at the center has such a zero [PROVED].** The time derivative of a periodic function vanishes at some time, and φ_u = 0 there at the center.
6.3 **Energy identity.** Put ψ = √ρV, 4ψ_uv = −𝒱ψ, in coordinates adapted to scaling. Where 𝒱 is regular, the identity (3.2) of AMPLITUDE_CONE.md gets one more term:
 E′ = 2E − (cone square) + ½∫(∂_T𝒱)ψ²dξ (time derivative at fixed ξ; ψ here includes the factor e^T, so that it equals √ρV/(u*−u)).
6.4 **First failing step: the time mean of 𝒱 does not exist [PROVED for simple zeros on a spacelike curve].** Near the curve s = 0, ψ_uv = (2s_us_v/s² + O(1/s))ψ (STRUCTURAL_CONE.md 5.2). On a spacelike curve s_us_v > 0. So −𝒱 ≥ c/s², and ∫𝒱dT = −∞ at every ξ that the curve crosses. On the threshold solution it crosses all of them once per half echo. The "oscillating part" is then not smaller than the mean; both are infinite.
6.5 **A cutoff mean gives a wrong conclusion [PROVED].** If abs(s) < δ is removed, the mean is of size −C/δ, which looks like strong growth. The model of FLOQUET_COUNT.md 2.5 has the same pole (coefficient 2, once per period), and all its multipliers have modulus 1. So no rule "negative mean of 𝒱 implies growth" is correct at such poles. The energy is also infinite for smooth perturbations on slices that cross the curve (REVIEW_CONE.md 5.4).

## 7. Soft argument

7.1 Suppose that a smooth echoing naked interior has no growing direction. Assume also decay modulo symmetries in C^k and a nonlinear closing argument (both are extra assumptions). Then all C^k-close smooth data give a singular point with nearly the same cone data. If the smooth exterior is also stable, naked singularities occur for an open set in C^k.
7.2 Comparison with proved theorems:
- 7.2.1 Christodoulou 1999. As quoted in LIT.md, the exceptional set has positive codimension in the class of absolutely continuous data. A C^k ball has empty interior in that class. So an open C^k set can be inside the exceptional set. **The quantifier fails here:** the theorem gives, for each datum, a rough perturbation, small in the variation norm and not in C^k.
- 7.2.2 Trapped-surface criteria give trapping under a lower bound on the mass in a shell. Such a bound is an open condition, and naked data do not satisfy it. No contradiction.
- 7.2.3 The cone theorem gives constraints on the cone data. They are open conditions near alternating data, so a stable family satisfies them.
- 7.2.4 Continuity between dispersal and collapse shows that the boundary is not empty. It does not show that the boundary has no interior.
7.3 **Example that blocks the scheme.** Harada–Maeda (gr-qc/0101064, quoted in PRIOR_WORK.md) report no growing mode for the relativistic Larson–Penston solution, a smooth naked self-similar solution of Einstein–Euler. It is numerical, and it is not periodic. If it is right, scaling, smoothness, nakedness, and generic trapping do not imply a growing direction. A proof must use the scalar field itself.
7.4 Statement 1.3 also shows that in the class of absolutely continuous data the weak alternating singular points are unstable already by smooth interior perturbations. This is consistent with 7.2.1 and does not use it.

## 8. First failing step of each approach, ranked by how far it gets

| approach | result | first failing step |
|---|---|---|
| time windows and the functional 2Q[w,ẇ] | full proof for weak echoing interiors, also without periodicity | 2.3: w small. Section 3 proves that this excludes smooth cones |
| sufficiency of the criterion | exact window condition (5.1) | σ and p are not controlled by the background; norms alone fail at 10 of 12 phases |
| nakedness as a hypothesis | implication refuted on rough interiors; constraints act only on C | 4.2.1: no identity between a₁ and the cone data |
| soft argument | no contradiction | 7.2.1: small in variation is not small in C^k |
| energy for V | identity 6.3 | 6.4: the time mean of the potential is infinite |

## 9. Most promising remaining target

9.1 For a smooth alternating periodic interior, let P be the half-period map with reflection, modulo translation. Let N(f) = ∫₀¹x(1−x)f_x²dx and q(f) = ⟨h,f⟩² − c²N(h)N(f). Prove that for one phase there are c ∈ (0,1), t > 1, and m > 0 with
 (9.1) **q(Pf) ≥ t·q(f) + m·N(h)N(f) for all f, and ⟨h,Ph⟩ > 0.**
 This implies the lemma (REVIEW_CONE.md 2.7, 2.8). It holds numerically at all 12 sampled phases of the threshold solution and for n = 1 to 4. It fails for k² = 1/3, as it must.
9.2 A weaker statement in terms of the background: λ > ⟨a⟩, that is, for one smooth perturbation supported inside the cone, limsup_{t→∞} t⁻¹log abs(Ȧ(t)) > ⟨a⟩, modulo translation. The proof in Section 2 gives it for weak interiors. ⟨a⟩ is the rate of the rough part along the cone. So a mode above it is produced by the mass response only, and it is as smooth at the cone as the background [FORMAL]. Smallest measured λ/⟨a⟩: 1.84. The control has ⟨a⟩ = 1/3 and no such mode except translation. So a proof must use alternation or exclude homogeneous collapse in another way.

## 10. Not checked

- 10.1 No second reader. Read first: 2.5.1 and 2.5.2 (errors with a perturbation that is only bounded), 2.6, and 2.7.2.
- 10.2 The bounds of 2.2 are cited from INEQUALITY.md 3.1. The bound on ρ̇ − ȧ is not written there; REVIEW_STRUCTURAL.md 2.2 states the related decay.
- 10.3 Whether the theorem of Cicortas–Kehle covers the cone data of 2.7. I did not open the paper.
- 10.4 All signs and rates in Sections 4 and 5 are floating point. The second set in 4.4 has one grid spacing. The threshold solution was tested in one data family.
- 10.5 No second smooth echoing interior is known. So no test here separates "smooth and naked" from the threshold solution.
- 10.6 The sign ⟨h,S⟩ ≥ 0 in the norm Q for every profile: no proof.
- 10.7 ε₀ in 1.3, 1.4, and 1.7 is not explicit.
- 10.8 The identity 6.3 was derived by hand and not tested numerically. The potential 𝒱 was not computed.
- 10.9 Statement 7.3 depends on numerical literature that I read only through the project notes. No literature search was made.

## 11. Files (`echoing/`, run inside the folder with `../.venv/bin/python`)

per.py (periodic interiors, forms), check_per.py (order), weak.py (2.9), rough.py (4.1.2), ensemble.py 36 (4.3; its rate columns use a coarse grid and are superseded by rates.csv), drift.py (4.3; its lines "fine" are superseded too), longp.py (4.3, 4.4), negcheck.py and qsign.py (4.3.1, 4.3.2), rates.py (4.1.1, 4.4; threshold control in rates.log), blocks.py (4.3.2, 5.3.2, 5.3.3), daxis.py (5.3), abstract.py (5.1, 5.2). Logs have the same names; rates2.log is the complete run of rates.py.
