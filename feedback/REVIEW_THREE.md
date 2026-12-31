# Referee report on ECHOING2.md Section 2, ECHOING.md, and SS_EXTERIOR.md (2026-12-29)

One referee. My repairs have no second reader. Scripts and logs: `review3/`. Notation is that of each document. "Rate" = growth rate per unit t = −log r_C. H = half period. "[N]" = floating point.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **1. Continuation theorem (ECHOING2 2.2)** | **CORRECT AFTER REPAIR. It stands.** The conclusion and the main hypotheses do not change. Compactness, continuity, and the count needed longer proofs, and sign and center support needed one argument each (Section 2) |
| 1.1 space, compactness, essential radius | CORRECT AFTER REPAIR (2.2, 2.3) |
| 1.2 continuity in s, also at s = 1 | CORRECT AFTER REPAIR (2.4) |
| 1.3 exactly one multiplier at the weak end | CORRECT AFTER REPAIR (2.5). The translation mode is not in the space there (2.6) |
| 1.4 real, simple, positive | Real and simple: CORRECT. Positive: CORRECT AFTER REPAIR (2.5.4) |
| 1.5 not a symmetry | CORRECT |
| ECHOING2 1.5, numerical barrier | CORRECT [N], with one inconsistent log entry (2.8) |
| ECHOING2 1.3, 3.1 to 3.4 (cone identity, scalar feedback equation, flux relation) | CORRECT |
| ECHOING2 1.11, 5.1 (cone and symmetry) | CORRECT |
| ECHOING2 1.7, 1.8, 1.9 (4.1, 4.2, 4.3) | CORRECT |
| ECHOING2 1.12, 5.3 (no quadratic energy) | CORRECT AFTER REPAIR: the statement in the table is too wide (2.9.5) |
| **2.1 weak theorem (ECHOING 1.3)** | CORRECT, with two wording repairs (3.1, 3.2) |
| 2.2 existence for every period | CORRECT AFTER REPAIR (3.3, regularity step written out) |
| 2.3 amplitude gap | CORRECT |
| 2.4 window condition | CORRECT as a cone condition. For growth one more condition is needed (3.5) |
| 2.5 2×2 counterexample | CORRECT |
| **2.6 nakedness of weak echoing interiors** | **YES, proved**, given Cicortas–Kehle as published and drift-free φ (Section 4) |
| 3.1 classification for 1/3 < K < 1 | CORRECT; known (Christodoulou 1994, Theorem 3.1) |
| 3.2 exceptional exterior never smooth | CORRECT, also for integer κ |
| 3.3 exteriors that are not self-similar | CORRECT AFTER REPAIR of brief steps. The hypothesis m > max(κ, 1) can be weakened to m > κ (5.4) |
| 3.4 final theorem | CORRECT. It includes every C^∞ exterior. Rougher exteriors: 5.5 |

## 2. Document 1: the continuation theorem

2.1 **Exact statement that I accept.** For s in [0,1] let w_s be alternating periodic interiors with a regular center and half period H(s) > 0. Assume:
- (A1) w_s and ∂_ξw_s are bounded and equicontinuous, uniformly in s. 1 − μ is bounded below by a positive constant. The backgrounds and H(s) are continuous in s, uniformly on compact sets of ξ.
- (A1′) ⟨a_s⟩ < 1 for every s. (The document uses this and does not state it.)
- (A2) w_0 satisfies abs(w), abs(w_ξ) ≤ Fε and ∫a ≥ cε²(t₂−t₁) − C₀. ε is below a bound that depends on F, c, C₀, **and on the ratio c(0)/⟨a₀⟩ > 1**.
- (A3) c(s) is continuous, c(s) > ⟨a_s⟩, c(0) < 2⟨a₀⟩(1 − C₀′ε²) with C₀′ from the weak theorem, c(1) > 1 − ⟨a₁⟩. No multiplier of 𝒫_s **in the space Y** has modulus e^{c(s)H(s)}.
- (A4) w_1 is smooth at C.

Then 𝒫_1 on Y has exactly one multiplier of modulus above e^{c(1)H(1)}, counted with algebraic multiplicity. It is real and positive, and it is not a symmetry. Smooth perturbations with δh constant near C, and also smooth ones with δφ supported strictly inside C, grow at this rate.
- The space is Y = {ẇ continuous, e^{−δξ}ẇ → 0}, one δ for all s. It contains every ẇ that comes from a smooth perturbation.
- The theorem is conditional. Nothing here proves (A3) for a path to a smooth interior.

2.2 **Compactness (1.1).** Write U(t,τ) for the linear flow, 𝒯 for the transport part with its multiplicative coefficient 2p − ρ, 𝒩 for the nonlocal rest. Then U = 𝒯 + ∫𝒯𝒩U, and 𝒦 = ∫₀^H 𝒯(H,τ)𝒩(τ)U(τ,0)dτ.
- 2.2.1 𝒩ẇ = ȧw − ρ̇w_ξ + (2ṗ−ρ̇−ȧ)w − ṗe^{−ξ}θ/x − pe^{−ξ}θ̇/x + (∂_ξṗ)θ + (∂_ξp)θ̇. The document says that every term contains integrals of ẇ against e^{−ξ}. That is not exact: θ̇ = x⁻¹∫(1−e^{−η})ẇdη has no weight, and it grows like e^{δξ}. But θ̇ occurs only with factors p e^{−ξ} or ∂_ξp or inside ∫(·)e^{−ξ}, which are O((1+ξ)^j e^{−ξ}). So the terms are bounded.
- 2.2.2 Center. The map ẇ → θ̇/x is invariant under dilations at x = 0, so it is **not** compact on continuous functions. This could break the claim. It does not: θ̇/x is multiplied by p = O(x), and ∂_ξṗ is multiplied by θ = O(x). These products tend to 0 at the center uniformly on the unit ball.
- 2.2.3 So 𝒩 maps the unit ball of Y to a bounded, equicontinuous set. (Equicontinuity of w_ξ is used here, for ρ̇w_ξ.) With the weight e^{−δξ} this set is relatively compact in Y. 𝒯 is jointly strongly continuous, so 𝒦 is compact.

2.3 **Essential radius, uniform in s.** On a ray, ξ₀ − ξ = nH(1−⟨a⟩) + O(1), and the factor of 𝒯 is e^{n⟨a⟩H + O(1)}. So
 ‖𝒯ⁿ‖ ≤ C exp(n[⟨a⟩ + δ(1−⟨a⟩)]H).
- This is the formula a − α(1−a) of the C^α norms with α = −δ. The space does not see the regularity at the cone, and so it is the same for rough s < 1 and smooth s = 1.
- C is uniform in s: ρ − a and 2p − ρ − a are O((1+ξ)²e^{−ξ}) with a constant that depends on sup abs(w), and compact sets of ξ leave through the center in a bounded time by continuity and compactness of [0,1].
- c − ⟨a⟩ is continuous and positive on [0,1]. So one δ works. Outside the barrier circle the spectrum is discrete with finite multiplicity.

2.4 **Continuity in s (1.2).** The document asserts that 𝒦_s is norm continuous, although 𝒯_s and U_s are only strongly continuous. Proof:
- 2.4.1 𝒩_s is norm continuous in s, because coefficients converge on compact sets of ξ and the weight controls large ξ. Smoothness at s = 1 plays no role; uniform convergence of w near C is not needed.
- 2.4.2 The functionals in 𝒩_s have densities in L¹(e^{δη}dη), and as ξ and s vary these densities form a compact set. The adjoint of 𝒯_s acts on densities by a C¹ change of variable. So it is strongly continuous on L¹. Hence 𝒩_s𝒯_s is **norm** continuous.
- 2.4.3 The Dyson series then gives norm continuity of 𝒩_sU_s, and 𝒦_s = ∫𝒯_s(𝒩_sU_s) is norm continuous, because a strongly continuous bounded family times a norm-continuous compact family is norm continuous.
- 2.4.4 For abs(z) ≥ e^{cH}, 𝒫 − z = −(z−𝒯)(1 − (z−𝒯)⁻¹𝒦). The first factor is invertible. The second is an analytic Fredholm family that tends to 1 as z → ∞ and is norm continuous in s. The operator form of Rouché's theorem (Gohberg–Sigal) gives a constant count with algebraic multiplicity. This replaces the Riesz projection of 𝒫_s, whose norm continuity is not available. ∎

2.5 **Weak end (1.3).** The weak theorem gives an invariant cone and a top rate. "Exactly one" needs the following.
- 2.5.1 Generalized eigenfunctions in Y with rate above ⟨a⟩ + δ are bounded: f = Σz^{−n−1}𝒯ⁿ𝒦f, 𝒦f is bounded, and 𝒯ⁿ on bounded functions grows only like e^{n⟨a⟩H}. The same holds step by step for generalized ones.
- 2.5.2 At least one: the window map contracts the slopes G/α in the cone (REVIEW_INEQUALITY.md 4.2). It has one fixed direction. 𝒫 commutes with a window of whole half periods, so this direction is an eigenvector of 𝒫.
- 2.5.3 At most one: let E be the finite-dimensional spectral space outside e^{cH}. In the splitting α, G over one window, the G part grows by at most C₁e^{A} + O_L(ε²). If dim E ≥ 2, a second multiplier over one window is at most C₁e^{A}(1+o(1)). It is below e^{cT} (T = window length) as soon as (c/⟨a⟩ − 1)A > log 2C₁ + O(1). This is possible because c(0)/⟨a₀⟩ > 1 is fixed first, then L, then ε. So dim E = 1.
- 2.5.4 Positive sign: the fixed slope is O(ε²) relative to β, so the eigenvector is D + O(ε³), D = w − w_ξ. By ECHOING 2.5.4, valid for every t ≤ L/ε², one half period maps D(0) to e^{2A}D(H) + O(ε³), and D(H) = −D(0). The reflection gives +e^{2A}. The document only says "starts positive".
- 2.5.5 Check [N] (`vecs.py`): the angle between the computed top mode and D is 2.6°, 1.3°, 1.2° at s = 0.05, 0.1, 0.2. The angle to w is 73°.

2.6 **The translation mode.** This was the main risk: at the weak end its rate 1 − ⟨a⟩ ≈ 0.95 to 0.99 is far above the barrier.
- 2.6.1 It is not counted, because it is not in Y. Its field is ẇ = (1−x)∂_x(xh_x). For a rough interior h_x ~ (1−x)^{ε₁−1}, ε₁ = ⟨a⟩/(1−⟨a⟩), so ẇ ~ e^{(1−ε₁)ξ}, times a periodic function that is not zero.
- 2.6.2 The document says "not in Y for a rough cone". This is true only for ε₁ < 1 − δ, that is ⟨a⟩ below about 1/2. For larger ⟨a⟩ the field is in Y. This does no harm: ẇ is in Y exactly when 1 − ⟨a⟩ < ⟨a⟩ + δ(1−⟨a⟩), so its rate is then inside the essential radius.
- 2.6.3 At a rough interior e^{(1−⟨a⟩)H} is therefore not a multiplier outside the barrier. No crossing by the symmetry occurs and the count is not two.
- 2.6.4 At s = 1 the field is in Y. Then e^{(1−⟨a₁⟩)H} is a multiplier outside the essential radius if ⟨a₁⟩ < 1/2. By 2.4 there is, for s close to 1, one multiplier close to it. That multiplier is **not** a symmetry for s < 1. It comes out of the essential disc at some s < 1.
- 2.6.5 So c(1) > 1 − ⟨a₁⟩ is necessary for the conclusion, not only for the proof. Without it the counted mode can be the symmetry. This happens at K = 1/3.

2.7 **Smooth data and symmetries.** The document uses compactly supported ẇ. Then δh is constant near C, but δφ = const + const/r. Repair: the functionals ∫(1−e^{−ξ})ẇdξ and ∫ẇdξ are unbounded on Y. So their common kernel in smooth compactly supported functions is dense in Y. One such function has a nonzero component on the mode, and its δφ is supported strictly inside C. The change of the mass on C remains. Field shift: ẇ = 0. Scaling: multiplier +1, rate 0. CORRECT.

2.8 **Numerical path** (`mults.py`: six vectors, 13 half periods, fit on ξ < 6, author's background and solver). Columns are rates; a complex pair is given by its common rate. Two grid steps, 0.04 / 0.02.

| s | ⟨a⟩ | 1.8⟨a⟩ | rate 1 | rate 2 | outside e^{⟨a⟩H} | 1−⟨a⟩ | translation in Y |
|---|---|---|---|---|---|---|---|
| 0.2 | 0.0517 | 0.093 | 0.109 / 0.109 | below 0 | 1 | 0.948 | no |
| 0.5 | 0.2639 | 0.475 | 0.729 / 0.729 | below 0 | 1 | 0.736 | no |
| 0.8 | 0.3940 | 0.709 | 1.825 / 1.826 | −0.02 | 1 | 0.606 | no |
| 0.9 | 0.3940 | 0.709 | 2.240 / 2.244 | 0.104 / 0.110, pair | 1 | 0.606 | no |
| 0.95 | 0.3905 | 0.703 | 2.452 / 2.457 | 0.198 / 0.209, pair | 1 | 0.610 | no |
| 0.98 | 0.3879 | 0.698 | 2.581 / 2.586 | 0.501 / 0.476, real | 2 | 0.612 | no |
| 1 | 0.3861 | 0.695 | 2.670 / 2.673 | 0.631 / 0.617, real | 2 | 0.614 | **yes: this is rate 2** |

- 2.8.1 At s = 1 the second vector is within 7° of the translation field on ξ < 5, and its rate tends to 1 − ⟨a⟩.
- 2.8.2 The document's table gives "not resolved" for s = 0.9 and 0.95. The cause is a complex pair, which two starting vectors do not resolve. `path.log` contains the value 0.716 at s = 0.95, step 0.02. It lies above the barrier 0.703 and contradicts 1.5 as written. My value is 0.209, so 0.716 is an artifact.
- 2.8.3 The pair becomes real, and one of the two crosses the circle e^{⟨a⟩H}, between s = 0.95 and 0.98. This is allowed. "Exactly one multiplier outside the essential disc along the path" is false.
- 2.8.4 The barrier 1.8⟨a⟩ has a margin of only 11 % at s = 1 (0.617 against 0.695). For s = 1.02 the author's log has a second rate 0.732 above 1.8⟨a⟩ = 0.692. Use a higher barrier near the smooth end, for example 0.75 × (rate 1): it is 1.54⟨a⟩ at s = 0.1 and 2.0 at s = 1.
- 2.8.5 All of this is a sample. It does not prove (A3) between the sampled values.

2.9 **Other items of ECHOING2.**
- 2.9.1 Cone identity: a′ = (1+a)(a−ζ²) gives 2a − a′ = a(1−a) + (1+a)ζ². ⟨a⟩ = ⟨ζ²⟩ since a′/(1+a) has mean zero. CORRECT.
- 2.9.2 Scalar equation (3.1): from ECHOING 2.5.1, e^{2A}q′ = a′ − 2a² + O(ε⁴). The coefficient is 2a − a′ + 2a² = a + ζ² + O(ε⁴), and O(ε⁴)·Ȧ = O_L(ε³M). CORRECT. The source β₀ has no sign, so comparison gives a sign of Ȧ only when β₀ ≥ 0. Flux relation 3.4: CORRECT, mean rate 1 + 2⟨a⟩ − ⟨ζ²⟩ = 1 + ⟨a⟩.
- 2.9.3 5.1 is the Krein–Rutman theorem for a map with essential radius below R (Nussbaum's form). If μ* = R, simplicity would put f* in ±K. CORRECT.
- 2.9.4 4.1: for a bump of width η of F, the local part of F f is b·f at height 1, and the nonlocal rest is O(η). b returns with the opposite sign, and the reflection leaves the product unchanged. CORRECT. 4.2: CORRECT. The missing line is that the cone contains an f with d₁(t₁) ≠ 0: put a narrow bump on the ray that reaches the center at t₁. 4.3: I derived (4.1) again. With I = ∫_y^r f ds/s, the source is (C/2r)∂_r(θ1_{r>y}), δh − δh̄ integrates to f(y)δ_y + f′ − I/r, and 2∫f(·) gives f(r)² + f(y)² − I². CORRECT.
- 2.9.5 5.3 proves this and no more: for the fixed slice energy Ω(X, 𝒫X) and one quadratic form B on a segment of C, no inequality of the stated type holds. Table line 1.12, "a quadratic energy with boundary terms on C exists: REFUTED", is wider than the proof. It also assumes Z > 0 regular, and for echoing interiors Z has poles.
- 2.9.6 UNCHECKED: 2.5, 4.4, 5.2, Section 6, Section 7.

## 3. Document 2: weak echoing interiors

3.1 **Theorem 1.3.** I repeated each step. All are correct:
- Kernel k, 2.3.1, and 2.3.2. 2Q[w,w] = 1 + O(ε²) from ∫2ae^{−2A} = 1.
- 2.5.1: the coefficient q − ½q′, and (e^{−2A}Ȧ)′ = 2β₀ − q′Ȧ + O_L(ε³M). The change of variable to the ray label is needed also for the term with w₀′, because w₀′ is only continuous. The text mentions it only for ẇ₀. The error is the same.
- 2.5.2: sizes ε²·M/ε and ε²·εM·L/ε². Both are O_L(εM).
- 2.5.3 needs ξ₀ = z + ξ + O(ε²) uniformly in ξ, because abs(w) has mass out to ξ ~ 1/ε². The text has O(ε²(1+ξ)), which is not enough there. The uniform form is true: ∂_ξξ₀ − 1 = O(ε²) times a function that decays like b(ξ), since ∂_ξρ = ρ − p = O(ε²b). Small repair.
- 2.6: C₁ does not depend on L. The final iteration is the refereed one.

3.2 **Two wording repairs.** (a) "Supported strictly inside the cone" holds for δh. For δφ add ∫xẇdξ = 0 by a wide, low correction (REVIEW_INEQUALITY.md 3.5). The support ends at 1 − x ~ exp(−K/ε²). (b) The rate of translation is 1 − ⟨a⟩ per unit t, and 1 per unit T of ECHOING. The conclusion is the same.

3.3 **Where slow variation was used before.** Three places of INEQUALITY.md: 3.3 (θ ≈ w(t,0)θ̄, so a ≈ w(t,0)²), 3.5.2 (the term ρ̇w_ξ dropped as O(ε⁴)·(1/ε)), and 3.5.4 (w₀(ξ₀) ≈ w₀(z)). Now a is the full quadratic form B(w,w), and the displacement term is kept. It is Ȧ times a total derivative, and one integration by parts in t makes it O_L(εM). So only w_ξ = O(ε) is needed.
- This is not new in ECHOING.md. REVIEW_INEQUALITY.md 3.4 states the same extension with the same functional (𝓔̃ = 2Q[w,w]) and the same integration by parts. ECHOING.md writes it in full. It should cite that section.

3.4 **Existence 2.7: CORRECT AFTER REPAIR.** The contraction holds as written, because every ray reaches the center and a ≥ 0 makes the backward factor at most 1. The set is closed in the weighted sup norm, so the fixed point is Lipschitz in ξ. Missing regularity step:
- 3.4.1 ∂_ξ𝓔 = (2p−ρ−a)w_ξ + J, where J contains w, θ, m, p, ρ and no derivative of w. J is continuous, also at x = 0, where ∂_ξ²p has size o(1)/x and multiplies θ = O(x).
- 3.4.2 So along rays w_ξ solves a linear ODE with continuous coefficients and continuous source. Its value at the center is w_ξ(t,0) = (εf′ − aεf − 𝓔)/(1−ρ), continuous.
- 3.4.3 Difference quotients of w satisfy the same equation in integrated form, with a ray map that is C¹. They converge to this solution. So w_ξ exists, is continuous, and is at most Fε. ∎ (f in C¹ is enough.)
- 3.4.4 The smallness of ε depends on f and P. The drift of φ at the center is ∫(1−ρ)εf dt. It is 0 for alternating f. For other f with ∫f = 0, add a constant of size O(ε²) to f; it exists by the intermediate value theorem. Without this step φ can have a drift.
- 3.4.5 The formula in 2.7.3 is right: ∫₀^∞ of 2k along ξ − η = d gives Σabs(f_n)²/(1+ω_n²).

3.5 **Remaining items.**
- Amplitude gap: CORRECT. The constants in the bounds are absolute because only abs(w) ≤ l is used. M may be arbitrary, because Me^{−(1−Cl²)τ} → 0. The interior must exist for all t ≥ 0, and this is part of the hypothesis. The result excludes weak smooth interiors. It gives no value of ε₀.
- Window condition: the cone statement is correct, and the solvability test (g > p, (g−p)² ≥ 4τσ) is correct. It gives **growth** only if Π(g_j − σ_jκ_j) → ∞. State this.
- 2×2 example: trace −1, determinant 7, eigenvalues −1/2 ± 2.598i, a₁ = 1. CORRECT. It refutes an argument that uses only S = Lh − h_t.
- 2.8: CORRECT.
- UNCHECKED: Sections 4, 5.3, 6.3 to 6.5, and 7.

## 4. Nakedness of weak echoing interiors (question 2.6)

4.1 **Answer: YES**, for weak periodic interiors in which φ itself is periodic (no drift). This includes every alternating one. No smoothness at the cone and no extra smallness is needed beyond ε < ε₁(f, P). The proof uses arXiv:2412.09540v1 as published. I read its Sections 1.6, 2, and 3.1 to 3.5 in part; I did not check all its estimates.

4.2 **Hypotheses of their exterior theorem.** Section 3 fixes Δ, C_data, and N ≥ 1. It treats **every** data set of their Definition 2.1, not only the compactly supported profile of their Proposition 2.4. κ must be below a bound that depends only on Δ and C_data.

| Definition 2.1 | weak periodic interior |
|---|---|
| φ(e^{−Δ}u, 0) = φ(u, 0), nonconstant | Δ = P; holds if φ has no drift. Constant φ on C would give ⟨a⟩ = ⟨ζ²⟩ = 0, against ∫a ≥ cε²t. So φ on C is nonconstant |
| κΔ = ∫(−u)(∂_uφ)²du over a period | κ = ⟨ζ₀²⟩ = ⟨a₀⟩, between cε² and Cε² |
| abs(φ) ≤ C_data√κ, abs(∂_uφ) ≤ C_data√κ/abs(u) | ζ₀² = a − a′/(1+a) = O(ε²), because a′ = 2B(w,w_t) + O(ε⁴) = O(ε²). Subtract a constant so that φ(p) = 0. C_data does not depend on ε |
| φ in C^{N+1} on the cone, N = 1 | φ on C is ∫₀¹h dx. h_t and h_tt are bounded and continuous, since w and w_ξ are |
| μ and the first transverse derivative periodic, rigid value at p | On C both equations have positive mean rate (1 + ⟨a⟩ and ⟨a⟩), so bounded solutions are unique and periodic. The interior has bounded a and θ up to C, so it has exactly these values (their Lemmas 2.7 and 2.8), and abs(θ₀) ≤ C√κ |
| exterior data on u = −1: C², size C_data√κ, decay (1+v)^{−2}, (1+v)^{−3} | free; choose them with the fixed value of ∂_vφ at p |

- 4.2.1 The data on C do not have to be small beyond κ ≪ 1, and self-similarity off the cone is not required.
- 4.2.2 The interior side is rough: θ has only a Hölder exponent ⟨a⟩/(1−⟨a⟩) at C. This does not enter the exterior problem, which depends on C and u = −1, v ≥ 0 only. φ is C¹ across C, because θ is continuous there. The glued solution is a C¹ solution of the characteristic problem.
- 4.2.3 The exponent 2κ/(1−κ) in their Remark 2.10 concerns the exterior data on u = −1. Our exterior data can be C². So the remark is not needed.
- 4.2.4 Consistency with SMOOTH_NAKED.md: here ⟨ζ₀⟩ = 0, so ⟨a₀θ₀⟩ = 0 and θ₀ is not ≥ 1 everywhere. Hypothesis (H) fails, and the theorem on trapped exteriors does not apply. With drift, weak data have abs⟨ζ₀⟩ of order ε against ⟨ζ₀²⟩ of order ε². For smooth exteriors SMOOTH_NAKED 3.3 then gives trapped spheres for small ε.
- 4.2.5 Check [N] (`vecs.log`): on s = 0.05, 0.1, 0.2, sup abs(ζ₀)/√κ = 1.60, 1.60, 1.59, sup abs(θ₀)/√κ = 0.75, oscillation of φ/√κ = 1.51, sup a/κ = 1.36 to 1.37, and ⟨a⟩ = κ to 4 digits. So C_data is uniform.

4.3 **Combined theorem.** Let P > 0, and let f be C², not zero, with f(t+P/2) = −f(t) (or any C² periodic f after the correction 3.4.4). For 0 < ε < ε₁(f, P) there is an asymptotically flat, spherically symmetric solution with these properties:
- (i) It has a regular center for u < 0 and no trapped sphere. Its past cone C of O is alternating periodic with period P.
- (ii) Future null infinity is incomplete. O is a true singular point: φ oscillates on C and has no limit.
- (iii) φ is C¹ away from O. At C from inside, θ has only a Hölder exponent, close to ⟨a⟩ ~ ε². The interior is never smooth at C, by the amplitude gap.
- (iv) The linearized interior flow has a growing solution at the rate 2⟨a⟩(1 + O(ε²)) in sup (1−x)abs(∂_xδh). It starts from a smooth perturbation with δφ supported strictly inside C. It is not a symmetry.

 The class is infinite-dimensional: f is a free function.
- 4.3.1 PROVED, given 2412.09540 and the repairs above.
- 4.3.2 (iv) is linear. No nonlinear instability by smooth perturbations is proved. Instability by rough perturbations is Christodoulou 1999.
- 4.3.3 The solution is rough at C. So this is not a counterexample or a contribution to the smooth problem.
- 4.3.4 I made no literature search on whether such periodic interiors are published. Do one before any claim of novelty.

## 5. Document 3: self-similar exteriors

5.1 **System.** I started from Christodoulou's equations (0.27a), (0.27b) with β = qρ and derived the system in (ρ, H), then (3.1) and (3.2). All residuals are 0 (`signs.py`). The classification 1.3 agrees with his Theorem 3.1. The equality β + κ = k/q makes (3.1) close.

5.2 **Lemma 3.2 and Section 3.3: CORRECT.**
- Ends: at S₋, P ~ z^{1/(1+k)}, B ~ z^{−β}, and C/B → 0. The integral for B converges at 0, because B(0) is finite. The integral for D converges at ∞, because D → 0 there. Only the exceptional orbit reaches z = ∞.
- Order 0: if C(z₁) ≤ 0, the terms BD and D² make C negative for z > z₁, and D(z₁) < 0. Contradiction.
- Induction: the right side of (3.2) at order i uses orders ≤ i. The integral forms give order i+1 for B and D. (−1)^{i+1}∂^{i+1}(1/P) follows from (1/P)_z = −B/P².
- (3.3): the integral has one strict sign and increases in size as z → 0. So ∂^{n+1}D ≥ const·z^{κ−n−1} in absolute value.
- The transfer to θ and to the coordinate s is correct: s = ½log P and P_z = B > 0.

5.3 **Integer κ.** The same formula gives ∂^{n+1}D ~ const/z, a term zⁿ log z with a coefficient that is not zero. In the node expansion this coefficient does not depend on the orbit. So for K > 1/3 **no** orbit is smooth when κ is an integer, inside or outside C. This is a second proof of COUNTING.md 4.1.3 for κ ≥ 1.
- Sign test, 80 digits, own code (`signs.log`):

| κ | orders | points | wrong signs | z^{n+1−κ}∂^{n+1}D near z = 1e−7 |
|---|---|---|---|---|
| 0.7 | 0 to 4 | 113 | 0 | −10.8 |
| 2 (integer) | 0 to 6 | 110 | 0 | −147 |
| 3.6 | 0 to 7 | 107 | 0 | +45407 |

 The signs are (−1)^{n+1}, as in 3.5. The sign rule 3.5 is CORRECT; the coefficient of z^κ in D is B(0) times that in H, because C and B have no term z^κ.

5.4 **Section 4: CORRECT AFTER REPAIR.**
- 4.2.1: I checked the difference equation, including −θ_ss′(W_ss − W). The bounds on δa, δζ, δW by ∫abs(δ) follow from Gronwall in s.
- 4.2.4: the term with δW is (m′/s)abs(δW). The document needs m′ ≥ 1 to bound ω/s. This is unnecessary: ω increases, so ∫₀^sω ≤ sω, and abs(δW)/s ≤ C·E·ω, which is bounded. **So 4.2 holds for every m > κ.** Only K = 1/3 (κ = 1/2) gains, since all other smooth interiors have κ > 1. Test at K = 1/3 [N] (`rough_third.log`): m = 0.7 and 0.9 decay at the predicted rates −0.133 and −0.267, and m = 0.4 grows at +0.067.
- 4.2.5: write that the supremum at time t uses only smaller s, that every ray with 0 < s ≤ s₁ comes from s ≤ ε, and that δ/ω → 0 as s → 0. Then the bootstrap closes.
- 4.2.6: written out. Rescale to u = −1 and take the characteristic rectangle over C and the outgoing data on [0, s₁]. On v = const, z = const·abs(u)^{−q} passes z\* at some u₁ < 0. There r > 0 and the self-similar solution is regular slightly beyond, with ∂_vr < 0 strictly. The data on C are equal, and the outgoing data converge in θ uniformly. Continuous dependence for r > 0 in the class φ in C¹ gives ∂_vr < 0. Discrete rescaling is not needed; this holds for all late times.

5.5 **Final theorem (3.4).**
- 5.5.1 It includes every C^∞ extension. At a sphere of C the one-sided derivatives of θ in s agree with those of the interior. The interior is analytic there, and its continuation is the solution without the z^κ term, which is θ_ss. So abs(θ − θ_ss) ≤ Ms^m for every m. An extension near one point of C is enough, because only s → 0 matters.
- 5.5.2 Exact scope: self-similar interior with a regular center, k ≠ 0, smooth at C; exterior θ in C^{j,α} up to C with j + α > κ (repair 5.4). Conclusion: trapped spheres in every neighborhood of O.
- 5.5.3 Exteriors of order ≤ κ: the conclusion "trapped" is false in general, because the exceptional exterior has order exactly κ and no trapped sphere. It is not naked either, since r → 0 on the outgoing cone. Self-similar exteriors of any regularity are not naked for K ≥ 1/3. Exteriors that are not self-similar and have order ≤ κ: OPEN. The theorem says nothing about them.
- 5.5.4 K ≥ 1 is excluded by Christodoulou's Proposition 1.2. K < 1/3 uses SMOOTH_CASE.md 1.7, which I did not repeat.
- 5.5.5 The region argument 2.3 was compared with the published theorem and not checked line by line.

## 6. Weakest points

- 6.1 Continuation theorem: hypothesis (A3). In the proof, step 2.4.2 (norm continuity through L¹ densities) deserves the next reading.
- 6.2 Weak interiors: the combined theorem depends on the estimates of 2412.09540, which I did not check completely. Inside our files, the C¹ step 3.4.
- 6.3 Self-similar exteriors: 4.2.6 cites standard continuous dependence. For K > 1/2 the result has no published counterpart to compare with.

## 7. Not checked

- 7.1 (A3) between samples, other paths, the exact threshold solution, and grid steps below 0.02 for the second rate. My path test uses the author's solver and background code, so it is not independent of them.
- 7.2 The items marked UNCHECKED in 2.9.6 and 3.5; all statistics in ECHOING.md Section 4; the positions of trapped spheres in SS_EXTERIOR.md 6.1.
- 7.3 The bounds of INEQUALITY.md 3.1 were used as refereed. The bound on ρ̇ − ȧ, which ECHOING.md 10.2 marks as not written, I checked: ∂_xṁ = O(εM(1+ξ)²), and ρ̇ − ȧ is an average of ṗ − ȧ over [x, 1].
- 7.4 Explicit values of ε₀, ε₁, and the constants.
- 7.5 SS_EXTERIOR.md was changed at 02:28 on 2026-12-29 by someone else. I read the version before that change. The change that I found is a citation note at the top.
- 7.6 Section 3 of 2412.09540 was read for its use of the hypotheses, not verified. The journal version was not seen.

## 8. Scripts (`review3/`, run with `../.venv/bin/python`)

mults.py (2.8), vecs.py (2.5.5, 2.8.1, 4.2.5), signs.py (5.1, 5.3), rough_third.py (5.4). Logs have the same names.
