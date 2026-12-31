# Is the outcome monotone in independent content? Test in the round model and in axisymmetric vacuum (2026-12-31)

One author (AI), one session, no second reader. Scripts and logs: `independent/`.
Levels: **PROVED** (argument here, not refereed), **OUTLINED**, **SYMBOLIC**, **NUMERICAL** (double precision, grids given, no error bounds), **CITED**, **OPEN**, **REFUTED**.
Notation of GLOBAL_MONOTONE.md and ORDER_PROOF.md: labels (y,v), λ = ∂_v r = e^{−K}, ν = −∂_y r, K_y = aν/r, 𝓓_h(f) = coefficient of ε² in K when an independent field εf is added to the base h, K₂ = weak-field form. (F): 𝓓_h(f) ≥ e^K K₂(f). k = curvature of the target, Ric = 2G.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **(F-scalar) has no violation** in an adversarial search over base (one or two fields), added field, scales (10⁻⁵ to 1), amplitude, and label. The smallest margin occurs for thin pulses at the last ray, and there it is given exactly by d/(1−d), d = 1−y/v. It tends to 0 but is not negative | NUMERICAL, two grids (1.1, 1.2); thin-pulse formula OUTLINED and NUMERICAL (1.3) |
| 0.2 | **New, stronger statement that also survives:** at a fixed label, K increases for *every* added conserved stress with T_uv = 0 and the dominant energy condition, not only for waves | PROVED for V·sup abs(h′) ≤ 0.85 at arrival (2.2); NUMERICAL for strong data by cone programs (2.3) |
| 0.3 | It is false for T_uv ≠ 0. Pressureless dust at rest lowers K even on flat space | PROVED, SYMBOLIC (2.4) |
| 0.4 | It is false at fixed area radius, and it is false for the expansion (or 2m/r) on a later cone. Only the comparison at fixed *labels* survives | NUMERICAL, three grids each (2.5, 2.6) |
| 0.5 | The robust-control form (field 1 may respond in any way that conserves energy) is false | PROVED (2.1) |
| 0.6 | **The sign of the target curvature does not decide (F).** k > 0: (F) fails for every weak nonconstant base. k < 0: it fails for strong bases. **At k = −4, the vacuum value, the response is −0.0848 at K = 0.599**, by three independent computations | k > 0 PROVED; k = −4 NUMERICAL (3.2) |
| 0.7 | At k = −4 the *outcome* is reversed also: a base that traps disperses after the second polarization is added. By the torus reduction this is a statement on 5+1 vacuum | NUMERICAL, three grids (3.3) |
| 0.8 | **Exact lemma in 3+1 vacuum.** An Ehlers transformation turns a polarized axisymmetric solution into a twisted one with the same axisymmetric cones, the same area densities, the same trapped spheres, and the same proper time on the axis | PROVED (4.1) |
| 0.9 | **(F-vacuum) in the interior is false**, for the expansion and for the area of causal diamonds. For diamonds it fails on arbitrarily weak polarized bases, with a sign that is linear in the base | lemma PROVED, signs NUMERICAL, two grids (4.2, 4.3) |
| 0.10 | Kasner against g_ε: two natural tests give opposite signs | NUMERICAL (4.4) |

**Plain meaning.** In the round model, one more independent wave gives more collapse in every test. In pure gravity this rule is false. The reason: the second polarization is not independent of the first one. A part of it is only a rotated description of a change in the first polarization, and changes in one field have no fixed sign.

**Implication:** the inequality line was not closed too early for vacuum. The corrected ordering is a round-model fact and does not transfer to vacuum. **Verdict: good for the round model, bad for the full conjecture.**

---

## 1. Adversarial test of (F-scalar)

1.1 **Method** (`mf.py`, `adv.py`, `adv.jsonl`, `sumadv.py`).
- *What has to be tested.* K(h,√τf) has the τ-derivative "response to a third independent field f on the base (h,√τf)". So (F) for finite amplitude is (F) at second order on all bases with several fields (ORDER_PROOF.md 3.2). Bases with one and two fields were used.
- 𝓓 is the exact derivative of the discrete scheme. Checks: equal to `order_proof/two.py`; invariant under rotation of the base to 10⁻¹⁴; difference quotients on a two-field base agree to 10⁻⁵.
- For each base the minimum over f is an exact eigenvalue problem in a span of 8 bumps. An evolution strategy minimizes over the base: 4 pulses, amplitude up to 0.998 of the threshold, 105 labels. q = 𝓓/(e^K K₂). (F) says q ≥ 1. The sign statement says q ≥ 0. The target is J = (q−1)/K.
- Labels with K < 0.01 or K > 3 are excluded: rounding, or not resolved.

1.2 **Result** (values on 321 and 641 rays; search on 161 rays).

| grid (smallest scale), fields in the base | evaluations | smallest J | smallest q for K > 0.3 |
|---|---|---|---|
| center (10⁻⁵), 1 | 3000 | 1.626, 1.640 | none in range |
| center, 2 | 3000 | 1.320, 1.287 | 1.544 |
| last ray (10⁻⁴), 1 | 3000 | 0.0583, 0.0579 | 1.257 |
| last ray, 2 | 3000 | 0.0589, 0.0585 | 1.291 |
| uniform, 1 | 3000 | 0.502, 0.494 | 1.191 |
| uniform, 2 | 3000 | 0.470, 0.455 | 1.598 |
| last ray, 1, seed 10 | 7000 | **0.0232, 0.0226** at (0.987, 1) | **1.075** |
| last ray, 1, seed 12 | 7000 | 0.0468, 0.0464 | 1.274 |

- No q < 1 on the fine grids. High-frequency added fields on the worst bases of Section 2.3 also give q > 1 (`look3.py`, 481 and 961 rays).
- *High-frequency limit.* The response to a rapid wave converges to the response to null dust that passes the center (`dust2.py`, three bases, 161 to 641 rays). So positivity for dust on each ray is a necessary condition. It held.
- *Limits.* 8 completed searches; a planned longer list was stopped. Threshold shifts were not optimized again.

1.3 **Where the margin vanishes [OUTLINED; NUMERICAL, `narrow.py`, 321 to 1281 rays].** Let f and h be pulses of width w at the last ray v = 1, label y = 1−d, w ≪ d. Put σ = ∫θ². Then K₂ = σ(1/d−1), and the mixed fourth-order part E₁ of W has the terms
 ½(1/d²−1) (exponential g), +½(1/d²−1)−(1/d−1) (growth of the fields and compression of the layer), −(1/d−1)² (from W = 1−e^{−K}), each times σ_fσ_h.
 The sum is (1/d−1)σ_fσ_h. So **E₁/(K₂K₂) → d/(1−d).**
- Computed at w = d/100: 0.120 and 0.0392 for d = 0.1 and 0.03. Limits: 0.111 and 0.0309.
- So the constant in (F) is sharp at interior labels. A uniform bound E₁ ≥ cK₂K₂ with c > 0 is false for y → v from below. At arrival the minimum in the same span is 0.658. The Lean theorem `two_fields` (c = 1/30) concerns arrival.
- For f = h this is W₄ > 0 at interior labels (SQRTS.md Theorem 1).

---

## 2. Strong data: what is true for general added stress

2.1 **Robust control [REFUTED, PROVED].** Let the base field have the fluxes A = r²φ_v², B = r²φ_y², P = r²φ_yφ_v, with A_y = −2λP/r and B_v = 2νP/r. Let an adversary choose any P with P² ≤ AB.
- Take a weak base with P < 0 on an open set next to the target cone. Such pulses exist, since φ_yφ_v changes sign.
- The adversary sets P = +(AB)^{1/2} there. Then A decreases on the later cones, and K₂ = ∫∫A/(v−t)² decreases at first order, already with no added field. An added field of size ε changes K by O(ε²) only.
- So monotonicity cannot follow from conservation and the energy condition for the *base* field. Its wave equation is needed. ∎

2.2 **Corollary of ORDER2.md Theorem A [PROVED given that theorem].** That proof bounds the response to each unit source θ_χ² from below by a positive number. It does not use that the source is a wave. So for V·sup abs(h′) ≤ 0.85, K at arrival increases for every added stress with T_uv = 0 and T_vv ≥ 0.

2.3 **Strong data: cone program** (`socp2.py`, `adv2.py`, Clarabel) [NUMERICAL].
- Unknown fluxes A, B ≥ 0 and P, P² ≤ AB, with the two conservation laws and A = B at the center. Minimize the response over this convex cone. Waves and sums of waves are contained in it.
- *This decides the question left open in ORDER_PROOF.md 5.4.* By duality, positivity on this cone is equivalent (up to closure) to the existence of the multipliers (α,β) there.
- Fixed bases (8, among them the data of ORDER2.md 6.1 whose point response is negative; 0.5, 0.9, 0.99 of threshold; 25 and 41 rays): the minimum is positive in all 48 cases. Example: base ρ = 0.95 at 0.99 of threshold has negative point weights and the minimum +14.6.
- Adversarial bases, labels y/v = 1, 11/16, 6/16 on the ray v = 1: 12 searches of 1500 evaluations on 17 rays, final values on 33 and 49 rays. The smallest response divided by its flat value is about 0.5. No negative value on 33 or 49 rays. One negative value on 17 rays (−7·10⁴) is absent on 33 and 49 rays, so it is a grid error.
- **So pointwise positivity of the kernel is false, but positivity on conserved stresses survives.** A proof by local multipliers is not excluded.
- *Limit:* these grids are coarse, and near the threshold K is not converged on them.

2.4 **T_uv ≠ 0 [PROVED, SYMBOLIC].** Closed dust universe from its moment of rest, a = cos²(η/2), S = sin x. On the ray that starts at x = η = X:
 λ(arrival) = 2cos²X/(cos X + cos 2X) = 1 + X²/4 + O(X⁴) > 1, so K < 0.
- For a homogeneous fluid at the first order in ρ: K(arrival) = −(2π/3)(ρ−3p)X² + higher terms. The base is flat space and the added matter satisfies the dominant energy condition. So "(F) for all matter with that condition" is **REFUTED**. T_uv = 0 is the needed hypothesis. (This matches the known failure with mass, ORDER2.md 3.5.)

2.5 **Fixed area radius [REFUTED, NUMERICAL]** (`adv2_fixed_radius.jsonl`, `fixr.py`). Let I be the variation of K at fixed radius on the ray. On a stored base (0.988 of threshold), label (0.0467, 1), smooth added pulse at v = 0.05: I = −1.260, −1.260, −1.260 and dK at the label = +87.7, +87.9, +87.9, on 481, 961, 1921 rays. Two codes agree.
- At arrival the two notions coincide.

2.6 **The expansion on a later cone [REFUTED].** An added field that has passed the center leaves a changed base field behind.
- *Reason [PROVED at order ε²s²].* On a cone y₁ after the passage, the added field is zero. The change of the base slope there is linear in the base and contains its slope inside y₁. This inner part is invisible on the cone y₁. So the change of ∫θ² on y₁ has a term (inner slope)·(outer slope), and its sign can be chosen, if the coefficient is not zero. The table shows a nonzero coefficient.
- `mass.py`, 401, 801, 1601 rays, equal values. Slopes: inner 2, outer ±0.1; y₁ = 0.5:

| outer slope | dμ/dε² at r = 0.1, 0.2, 0.3, 0.4 (μ = 2m/r) | dK/dε² at four labels |
|---|---|---|
| +0.1 | −2.9e−5, −8.2e−5, −1.36e−4, −1.86e−4 | all positive, 0.06 to 0.17 |
| −0.1 | +4.8e−5, +1.28e−4, +2.08e−4, +2.80e−4 | all positive |

- So the literal analog of (F-vacuum), "never increases the expansion of later spheres", is false already for independent scalar fields. K at a label contains the passage of the added energy. The expansion on one later cone does not.

2.7 **What is proved for (F-scalar), and the first failing line.**
- Proved before: first cone, dust base, weak data, slope up to 0.85 (smaller constant), fourth order at arrival.
- From second order to finite amplitude there is no gap: the path √τf works if second order is known on all several-field bases.
- **First unproved line:** for a strong base there are α, β with D² ≤ r²(−α_y)β_v, D = r*−αλ−βν, and the boundary signs of ORDER_PROOF.md 5.4. Section 2.3 supports existence on grids. I have no formula for (α,β). OPEN.

---

## 3. Curved target: how the curvature enters

3.1 **Second-order form** (`ct.py`). Target dn²+f(n)²dx², f = 1−kn²/2+…, base along n = 0, added field n, data x fixed. All terms with k:
 - stress: θ_n² − k n²θ_x²;
 - n: □n = −k(∂x)²n;
 - x at second order: □δx = 2k n ∂n·∂x.
- **Identity [PROVED].** If n = c(x), c″ = −kc, the pair (x,εn) is again a map into a geodesic. So, up to an isometry, it is a one-field datum, and
 (3.1) 𝓓_{h,k}(c) = DK(h)[δ], δφ_v = w(φ)φ_v, w = ½(c′²−kc²).
 *Proof.* The arc length on the curve n = εc(x) is dx(1+ε²w). Isometries do not change the geometry. ∎
- The code satisfies (3.1) to 1.7·10⁻⁴ on 401 rays (k = −4 and 3).

3.2 **Consequences.** (3.1) reduces one direction of (F) to a change *in the same field*. That has no sign (GLOBAL_MONOTONE.md 4.3).
- **k > 0 [PROVED].** For n constant and a weak base, w = −k/2 at lowest order, so the response is −kK₂(h) < 0. (F) fails for every weak nonconstant base.
- **k < 0, small base.** For n constant the response is +abs(k)K₂(h) > 0. With K₂(n) ≥ 0 this gives a positive form if abs(k)^{1/2}·(amplitude) is small enough for the given profiles [OUTLINED].
- **k < 0, abs(k)^{1/2}·(amplitude) large [OUTLINED].** With c = e^{−abs(k)^{1/2}φ} the weight w selects the values of small φ. For an inner pulse I and an outer pulse J of equal sign the mixed term of K₂ is negative. The product then has the sign of a²G_II + abG_IJ < 0 for a/b below 0.64 (numbers of GLOBAL_MONOTONE.md 4.3).
- **k = −4 [NUMERICAL]** (`kneg.py`). Base φ = 𝓢(v;0.143,0.091)+1.999·𝓢(v;0.606,0.215), 𝓢 a logistic step (center, width), on [0,1], amplitude 0.9 of threshold, K(1,1) = 0.599, n ∝ e^{−2φ}:

| rays | second-order code with target curvature | DK[δ], one-field code | finite ε = 0.05, reference scheme |
|---|---|---|---|
| 401 | −0.08485 | −0.08471 | −0.08490 |
| 801 | −0.08484 | −0.08480 | −0.08492 |
| 1601 | −0.08484 | −0.08483 | −0.08492 |

- An independent optimizer over general n (`advk.py`, `lookk.py`) also found a negative response at k = −4, converged on 321 to 2561 rays (−0.0587 at K = 0.544). Its minimizer is almost pure e^{−2φ}.
- At k = −0.5 one short search found no violation (smallest normalized value 0.133).
- **So "(F) at second order holds if and only if k ≤ 0" is REFUTED.** Correct: fails for k > 0; survives at k = 0; for k < 0 it fails for strong bases.

3.3 **Outcome** (`kneg2.py`). Base s·φ, twist tanh(2n) = εe^{−2x} on the first cone. End of the regular interval in s, first trapped value:

| ε | 401 rays | 801 rays |
|---|---|---|
| 0 | 0.848491, 0.849051 | 0.848494, 0.848780 |
| 0.4 | 0.849222, 0.849782 | 0.849225, 0.849512 |
| 0.6 | 0.850318, 0.850879 | 0.850320, 0.850608 |

- At s = 0.8500 the base has a trapped sphere, and with ε = 0.6 all rays arrive (401, 801, and 1601 rays). So **the twist moves the outcome from collapse to dispersal.** The effect is 0.2 %.
- k = −4 with round 3+1 gravity is exactly 5+1 vacuum on T² (TARGET_CURVATURE.md 2.1). The twist is the off-diagonal torus component.
- The one-cone theorem (GLOBAL_MONOTONE.md 6.3) is not contradicted. It holds on the first cone only.

3.4 **3+1 vacuum is not this system.** The reduction by ∂_φ gives 2+1 gravity with the same target, k = −4, but no reduction to 1+1 without a second Killing field. With a second one (orthogonally transitive) the orbit area satisfies W_uv = 0. Then twist does not change the trapped cylinders at all: equality in (F-vacuum) [PROVED, trivial].

---

## 4. (F-vacuum)

4.1 **Lemma [PROVED].** *Let g = λ(dφ+A)²+λ^{−1}h be axisymmetric vacuum, polarized, regular axis, 𝓔 = λ. Let g′ be the metric with 𝓔′ = λ/(1+icλ). Then g′ is vacuum with regular axis where g is, λ′ = λ/(1+c²λ²), and*
 - *the null geodesics with p_φ = 0 have the same paths in the quotient, and ds′ = (1+c²λ²)ds for the affine lengths;*
 - *each axisymmetric sphere has the same area element. So θ′ = θ/(1+c²λ²): the signs of both expansions, and so the axisymmetric trapped spheres, are the same;*
 - *proper time on the axis is the same. So the area of ∂J⁺(o)∩∂J⁻(p) for o, p on the axis is the same.*

*Proof.* The transformation is an isometry of the target and leaves h unchanged. The null geodesics with p_φ = 0 are those of the quotient metric h/λ, which is conformal to h, with the stated change of affine length. The area element of an axisymmetric surface is λ^{1/2}·(length for h)·λ^{−1/2}. At the axis λ = 0 and λ/λ′ = 1. Regularity: A′ is generated by the twist potential −cλ²/(1+c²λ²), which vanishes at the axis to fourth order in the distance. ∎
- For Minkowski space this is the "swirling" metric (Astorino–Martelli–Viganò, 2205.13548; search extract). I did not find the statement on cones and areas there. No claim of novelty.
- The twist does not decay at infinity. The use below is local: by domain of dependence only a bounded region matters. An asymptotically flat extension is not constructed.

4.2 **Reduction [PROVED].** The twisted solution above has the geometry h of the *polarized* datum λ, but its own polarized part is smaller. So "add the twist n ~ λ and keep the polarized part x" equals, for diamond areas, "change the polarized datum by δx = κc²λ²", κ = ¼ (same position along the geodesic) or ½ (same λ), and nothing else.
- So (F-vacuum) for this twist is a *linear* response inside the polarized class. On flat space it is 0. On a polarized base ψ of size s it is linear in s, hence it **changes sign with ψ → −ψ** if it is not zero.

4.3 **Test on cylindrical waves** (`cyl.py`, `swirl.py`, `swirl2.py`). λ = R²e^{−2ψ}, ψ = s·exp(−(R/0.8)²), ψ_T = 0. The solver satisfies D″ ≤ 0 (Raychaudhuri), an equation that it does not use.
- *Diamond area* A/(πτ²), o at T = 0, derivative in κc², 401 and 801 points (equal to the digits shown):

| s | τ = 0.6 | τ = 1.2 | τ = 2 |
|---|---|---|---|
| 0 | 6e−10 | −6e−8 | −2.9e−5 (step error) |
| +0.02 | **+6.42e−5** | −2.04e−3 | −5.03e−2 |
| −0.02 | **−6.80e−5** | +1.64e−3 | +4.97e−2 |
| +0.4 | −6.2e−4 | −9.37e−2 | −0.955 |
| −0.4 | −1.24e−3 | −3.02e−2 | +0.620 |

 In the round model added energy makes this area larger at fixed τ, since τ = 2∫e^{−K}dV. So an ordering would need one sign.
- *Expansion* at equal affine length and equal proper time of the vertex, direction orthogonal to z. Near flat space the response is negative, as an ordering wants (−8c²s³/5 at affine length s, exact for the flat base). For ψ = +1·exp(…), vertex at T = 0.5, κ = ¼: +0.001, +0.012, +0.034, +0.066, +0.100, +0.128 (times c²) at six affine lengths from 0.15 to 0.9, on 401 and 801 points. With κ = ½ it is positive also for ψ = 0.5.
- **So (F-vacuum) is REFUTED in the interior** for both quantities. This is numerical evidence with two grids on top of 4.1 and 4.2.

4.4 **Kasner against g_ε** (`diamond.py`, `diamond2.py`, `diamond3.py`; exact cones). O at the same proper time for all ε. g_ε is the homothetic twisted solution. Its polarized part is not kept fixed, so this is not a pure test of (F-vacuum).

| test | result | sign for "twist adds trapping" |
|---|---|---|
| Diamond area, o at η = 1, p at η₁ = 0.225 | 1.02166 (ε=0), 1.02174 (0.3), 1.02251 (1), 1.02509 (2) | right, in all resolved cases |
| Area density on the outgoing cone before the marginal point, equal affine length | smaller with twist | right |
| Affine length to θ = 0, initial angle 45° | 0.23198 (0), 0.23265 (0.3), 0.23479 (0.6), 0.24019 (1) | **wrong**: the cone converges later, at all seven tested angles |
| Smallest optimized expansion on N (EXACT_CATALOGUE.md 4.1) | 0.965, 0.955, 0.866, 0.307 for ε = 0, 0.3, 1, 5 | right |

- *Small diamonds:* A/(πτ²)−1 = E²τ⁴/1080 + 0·B²τ⁴, E and B = electric and magnetic curvature at the center. E² coefficient: two metrics (Kasner; cylindrical waves, `coef.py`: 0.689 and 0.925 of it at τ/w = 0.4 and 0.2, tending to 1). B² coefficient: 0 to 10⁻⁴ relative on g_ε, and exactly 0 by 4.1 applied to flat space. **Twist gives no first contribution to this area.**
- Wang (1904.01034, formula (48), read) gives other coefficients for this area. I did not resolve the difference. Treat the coefficient as unconfirmed; 4.3 does not use it.
- On a flat base with twist only, the response form in the class of cylindrical waves has eigenvalues from −1.5·10⁻⁵ to 0.153 (`cylq.py`, 8 functions, 321 points). The negative value is at the level of the error. Undecided.

4.5 **What could replace (F-vacuum).**
- Keep the squared shear and only rotate its direction: false already for two free fields. The mixed term of K₂ is −p_a·p_b·a²/(V−a)², and a rotation changes its sign as one likes. PROVED.
- Remove the Ehlers directions, that is, compare only modulo target isometries. The response is continuous, so twist data near an Ehlers direction keep the wrong sign. This does not help as a pointwise condition.

---

## 5. Use for the full conjecture

5.1 Suppose (F-vacuum) were true. A visible twisted vertex would give a polarized comparison solution, evolved from the polarized part x of the data. It would be "less trapped". This gives no visible vertex there: the comparison solution can disperse. So one would get a contradiction only with a second statement: "each polarized solution that is less trapped is regular". That is what is to be proved.
5.2 *Known structure of the polarized class.*
- Andersson–Gudapati–Szeftel (1501.00616, abstract read): global existence for *equivariant* 2+1 Einstein–wave maps with a Grillakis target, so for *translational* symmetry plus equivariance. It does not cover axisymmetry about a vertex.
- Huneau–Luk (search extracts): polarized U(1) symmetry, local existence in an elliptic gauge and high-frequency limits. No global regularity.
- Berger–Chruściel–Moncrief: symmetry with two Killing fields (from memory, not opened).
- Polarized axisymmetric vacuum is *not* regular in general: Brill waves collapse. The threshold there is an open numerical subject (Marouda and others 2511.04649, search extract; it also says that little is known on twisting vacuum).
5.3 **Conclusion.** (F-vacuum) is false, and even if true it would not close the vertex case for axisymmetric vacuum.
5.4 *Without an axis* there is no global splitting into two fields. The linear response to a general perturbation is not zero and has both signs (GLOBAL_MONOTONE.md 6.3). A splitting by helicity carries no sign (ESTABLISHED.md 4.4). So no analog exists.
5.5 *Answer to "was the inequality line closed too early?"* For vacuum: no. The best corrected form was tested here, and it fails for a structural reason: the target isometries mix "independent" and "same-field" changes. For the round model the line is alive: 0.2 is stronger than (F) and has a precise dual form.

## 6. Prior work
Six web searches (comparison for several fields, polarized against twisting, Ehlers map of flat space, small diamonds, twisting critical collapse, Zenodo and GitHub). Hexagon and Physics Commons were not queried directly. Found: no monotonicity or comparison theorem in added matter, and no statement of 0.6 to 0.9. The search is short. **No claim of novelty.**

## 7. Status lines

- **(F-scalar): survived adversarial test only** (proved for weak data and at fourth order at arrival, by earlier files). It **does not close** the round case alone: compactness stays open (GLOBAL_MONOTONE.md 5.3).
- **(F-vacuum): refuted** in the interior (exact lemma plus numerical signs); true on one cone. **Does not close** the vertex case.
- Positivity for all conserved stresses with T_uv = 0, strong data: survived numerical test. **Does not close** anything alone; it would close (F-scalar).
- Existence of multipliers (α,β) for strong data (first unproved line of 2.7): OPEN. **Would close** the sign part of (F-scalar), not the constant e^K K₂.

## 8. Check first
1. 4.1: axis regularity of A′, and the local use without an asymptotically flat extension.
2. 4.2: "same polarized part" has two meanings, κ = ¼ and ½. The diamond result does not depend on κ.
3. 3.2 at k = −4: the three computations share the grid type but use three different codes.
4. 2.3: grids of 17 to 49 rays.
5. 1.3: the formula was derived for thin layers without error terms.

## 9. Next steps
1. Read the dual solution (α,β) of the cone program on fine grids and guess a formula. This is the only route here that can prove (F-scalar) for strong data.
2. Do not search for further orders between polarized and twisted vacuum data.

## 10. Files (`independent/`; `. ./env.sh`, then `$PY`)
mf.py (several fields, second order), adv.py, sumadv.py, adv.jsonl (1); narrow.py, e1int.py, e1int2.py, e1ray.py (1.3); hf.py, dust2.py (1.2); socp2.py, adv2.py, adv2.jsonl, look3.py (2.3); fixr.py, look2.py (2.5); mass.py (2.6); ct.py, advk.py, lookk.py, kneg.py, kneg2.py (3); cyl.py, cylq.py, swirl.py, swirl2.py, coef.py, diamond.py, diamond2.py, diamond3.py (4). Superseded: socp.py and dust.py as main programs (inaccurate at the center; socp.py is imported for `background`). swirl.py part (ii) uses a wrong normalization; use swirl2.py.
