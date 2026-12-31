# Conserved pairing of linearized solutions, and convexity of K (2026-12-29)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, no second reader. Scripts and logs: `pairing/`.
Labels: PROVED (argument given here or cited), FORMAL (derivation without all analytic details), NUMERICAL (double precision, not certified).
Notation as in REDSHIFT.md: y = label of the ray at the center, v = initial radius, K, κ = s∂_sK, θ = rφ_r on outgoing cones, U = arrival time, s* = threshold on a line. σ = s².

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | The conserved current exists, and all identities from it are verified to discretization error (Sections 3 and 4). | PROVED, checked |
| 1.2 | The pairing with scaling has **no** source term, although the action is rescaled. The pairing with the solution φ itself has a source, −4rφ_yφ_v∂_sr. | PROVED |
| 1.3 | The pairing with u-translation contains only a boundary term. It gives the variation of the mass and nothing about K. | PROVED |
| 1.4 | **No identity found here gives a sign for κ.** So (M3) is not proved. The terms without a sign are in 5.3. | negative result |
| 1.5 | K on an ingoing ray is a positive quadratic integral of φ minus an explicit data term (4.1). | PROVED |
| 1.6 | Weak field: K₂(V) = ¼∬ J (h−h′)², with an explicit kernel J ≥ 0 (6.1). This gives more than monotonicity. | PROVED |
| 1.7 | New statement: **K(V;·) is convex as a function of the data h₀**, not only along lines through 0. All tests agree. | NUMERICAL |
| 1.8 | Stronger: Hess K ≥ Hess K₂, and e^{−K} is concave in h₀. | NUMERICAL |
| 1.9 | K is convex in σ, at the center and at fixed labels (y,v). At fixed (u,v) this is false. | NUMERICAL, both parts |
| 1.10 | Convexity in h₀ and the extension theorem of arXiv:2610.20469 imply: the component D⁰ of dispersing data that contains 0 is a convex set, and 1/s* is a seminorm. | PROVED UNDER ASSUMPTIONS (7.2) |
| 1.11 | The cumulant argument (log of a mean of exponentials) is exact on the first cone. It does not propagate to later cones (Section 9). | PROVED on the first cone; failure NUMERICAL |

1.12 **Plain meaning.** The conserved pairing is correct, but it does not decide the monotonicity. The tests led to a simpler and stronger statement: the blueshift integral is a convex function of the data. If this is proved, mixtures of dispersing data also disperse, and more amplitude never helps dispersal.

## 2. Literature (short check: seven web searches, one abstract page opened)

- 2.1 Symplectic structure of general relativity on null surfaces: Epp, gr-qc/9511060 [abstract page, read through an automatic summary]; Reisenberger, arXiv:1211.3880 [search summary: vacuum, free null data]. Neither summary mentions the spherical scalar field.
- 2.2 "A general variational principle for spherically symmetric perturbations in diffeomorphism covariant theories", gr-qc/0612121 [search summary]: the symplectic current gives a symmetric bilinear form for the reduced theory. This is the closest method found. It was not opened.
- 2.3 In our files, CONE_SEARCH.md 2.3 already has the pairing with time translation, and 5.2 has an energy form in self-similar backgrounds. PATH.md 3.4.5 uses the same ray relation as (4.1).
- 2.4 I found no use of such a current for monotonicity in the amplitude, no use in Christodoulou's instability proof, and no statement about convexity of the dispersing set. The search is not complete. No novelty is claimed.

## 3. The conserved current

3.1 **Reduced action.** Metric −Ω²dudv + r²dω², ω = log Ω. The equations for r, ω, and φ follow from
 (3.1) L = r_ur_v + r(r_uω_v + r_vω_u) − r²φ_uφ_v − Ω²/4. [PROVED, by variation]
The two Raychaudhuri equations r_vv − 2ω_vr_v = −rφ_v² (and the same with u) are constraints. In our labels Ω² = 4g e^{−K(y,v)−K_c(y)}.

3.2 **Current.** Momenta: p^u = (r_v + rω_v, rr_v, −r²φ_v), and p^v with u and v exchanged. For two linearized solutions,
 (3.2) J^a = δ₁p^a·δ₂q − δ₂p^a·δ₁q, ∂_uJ^u + ∂_vJ^v = 0. [PROVED]
- Gauge at the center: u = y and v = y there. Regular linearized solutions that keep the center at u = v have δr = 0 at the center, and the flux J^u − J^v is zero there. So there is no central boundary term.
- For each V: ∫₀^V J^u(0,v)dv = ∫₀^V J^v(y,V)dy (3.3).

3.3 **Gauge directions.** For ξ = ξ^v∂_v, J^u(δ,L_ξ) = ∂_vQ with
 (3.4) Q = ξ(rδr_v − rω_vδr − rr_vδω + r²φ_vδφ) − ½rδr ξ_v.
The proof uses p·q_v = (rr_v)_v, which is the constraint. [PROVED]
- With ψ = δφ at fixed r, the cone integral is −∫r²(ψ₁′ψ₂ − ψ₂′ψ₁)dr plus the values of Q at the corner.

3.4 **Scaling.** r → λr, Ω → λΩ gives L → λ²L. The field (r,1,0) solves the linearized equations, so (3.2) applies without a source. The rescaling appears elsewhere: the Noether current N^a = p^a·(r,1,0) is not conserved, ∂_aN^a = 2L. The pairing equals δN^a − 2p^a·δq. The two sources cancel. [PROVED]

## 4. Identities found

In 4.1 to 4.4, "in" is the ingoing ray v = V and "out" is the initial cone up to V. Both integrals run over r from 0 to V. t = log r, φ_t = r dφ/dr along the ray, ψ = s∂_sφ at fixed r.

4.1 **Ray formula.** D_in(V) = ∫_in φ_t² dr/r. Then
 (4.1) K(V) = D_in(V) + log(1−μ₀(V)), κ = 2∫_in φ_tψ_t dr/r + s∂_s log(1−μ₀(V)).
- Proof: 1−μ = −4r_ur_v/Ω², and ∂_u log(−r_u/Ω²) = rφ_u²/(−r_u). At the center μ = 0. ∎ PROVED.
- The first term contains the unknown. The second is data and is ≤ 0: log ḡ₀ changes by a weighted mean of values that are at most the change of log g₀(V). PROVED.
- So **(M3) says exactly: s∂_sD_in ≥ s∂_s log(1/(1−μ₀(V))).**

4.2 **Scaling identity.**
 (4.2) ∫_in rφ_t(ψ_t+ψ)dr + ∫_out rθ(ψ_t+ψ)dr = −½V² s∂_s log(1−μ₀(V)).
- On the initial cone ψ = φ₀. Proof: (3.3) with the scaling field, reduced to δr = 0 with (3.4). ∎ PROVED.
- Hand check: φ = u+v at leading order gives V⁴/3 on both sides.

4.3 **Translation identity.** On each outgoing cone, with Y = ∂_uφ at fixed r and D = Y − ḡφ_r:
 (4.3) g δm = ∫₀^r s²(ψ′Y − Y′ψ)ds − r²ψD. PROVED.
- It contains only the mass. The mass at fixed position is not monotone (REDSHIFT.md 6.1), so its sign cannot help.
- If the translation moves the center, the central flux contains δlog∂_vr twice with opposite signs, and it cancels.

4.4 **Other identities of multiplier type.** All PROVED.
- Shift φ → φ + c: ∫_in rφ_t dr + ∫_out rθ dr = 0.
- Multiplier φ: ∂_u(r²φφ_v) + ∂_v(r²φφ_u) = 2r²φ_uφ_v. The bulk term has no sign.
- Pairing with (0,0,φ): ∫_in r²(ψ_rφ − φ_rψ)dr − 2∫_in r²φ_r² ṙ dr = −4∬ rφ_yφ_v ṙ dydv, ṙ = s∂_sr at fixed labels.
- Conformal factor: (r²)_uv = −Ω²/2. So **∬Ω²dydv = 2V² for every solution**: the area of the past triangle in the (u,v) surface does not depend on the data. Consequence: ∂_sΩ² has mean 0 over every triangle, so it cannot have one sign.
- Cone variance: ∫₀^rθ²dr′ = ∫₀^r(h − φ(r))²dr′ on every outgoing cone.
- General multiplier X = X(r,ω,φ): ∂_a(p^a·X) = L-derivative along X. Each gives a bulk term. Only scaling, shift, and coordinate changes give none among those that I tried. This is not a classification.

4.5 **Adjoint form.** The symplectic form on the free data is nondegenerate. So κ is a pairing of h₀ with a fixed function of w: κ = ∫h₀(w)G_V(w)dw, G_V = δK/δh₀. This is FORMAL as a pairing with a linearized solution, because that solution is singular at the center (like log r / r).
- NUMERICAL: h₀G_V has both signs. The negative part is up to 7 % of the total absolute value (line rand3, s/s* = 0.05; 5 % at 0.8; 800 and 1600 rays agree).

4.6 **Checks** (`check1.log`; two lines, s/s* = 0.6 and 0.95). Errors at 200, 400, and 800 rays for "control", s/s* = 0.95:

| identity | 200 | 400 | 800 | size |
|---|---|---|---|---|
| (3.3), second solution = other data | 6.4e−5 | 1.8e−5 | 6.2e−6 | 0.0078 |
| (3.3), second solution = scaling | 2.9e−3 | 8.5e−4 | 2.5e−4 | 1.53 |
| (4.1) for K | 2.0e−4 | 3.8e−5 | 6.8e−6 | 0.137 |
| (4.1) for κ | 4.8e−3 | 1.3e−3 | 3.4e−4 | 0.915 |
| (4.2) | 4.9e−3 | 1.3e−3 | 3.3e−4 | 0.768 |
| (4.3) | 2.8e−4 | 7.1e−5 | 1.8e−5 | 0.377 |
| shift | 1.8e−4 | 5.1e−5 | 1.4e−5 | 0.318 |
| multiplier φ | 3.3e−4 | 8.3e−5 | 2.1e−5 | 0.075 |
| pairing with (0,0,φ) | 6.3e−5 | 3.1e−5 | 2.4e−5 | 0.476 |
| area | 3.3e−3 | 9.5e−4 | 2.7e−4 | 18 |

- The error in row 1 stops at 2.4e−5 (size 0.010) on the line rand1 at 0.95. There the step of the difference quotient in s dominates.

## 5. Why the identities give no sign

5.1 Combine (4.1) and (4.2). Use the shift identity to replace ψ by ψ̃ = ψ − φ₀(V):
 (5.1) κ = a + b + c,
- a = 2∫_in φ_tψ_t(1 − r²/V²) dr/r,
- b = −(2/V²)∫_in rφ_tψ̃ dr,
- c = −(2/V²)∫_out r[θ² − (φ₀−φ₀(V))²] dr.

5.2 **c ≤ 0 always.** This is Hardy's inequality ∫rf² ≤ ∫r³f_r² for f(V) = 0. PROVED. So the data term has a definite sign, but the wrong one.

5.3 **Terms without a sign** [NUMERICAL, `signs.csv`: 11 lines, s/s* = 0.3, 0.8, 0.95, 0.99, 91 rays each, 400 and 800 rays]. Values at 800 rays, relative to κ:

| quantity | smallest | largest |
|---|---|---|
| a | 1.01 | 1.72 |
| b | −0.321 (far, 0.99) | +0.671 (rand1, 0.3) |
| c | −1.31 | −0.0043 |
| negative share of the integrand φ_tψ_t | 0 | 0.472 (far, 0.99) |

- **First term without a sign: φ_tψ_t on the ray.** Its integral a is positive in all tests, but the integrand is not.
- **Second: b.** It takes both signs, also on one line (control at 0.8: −0.098 and +0.226 at different rays).
- **Third: the bulk term −4rφ_yφ_vṙ of 4.4.** Positive part 0.693, negative part −0.335 (control, 0.95).
- ∂_s log Ω² at fixed labels takes values from −13.8 to 4.0 (control, 0.95), as 4.4 requires.

5.4 **Reason.** All these identities are linear in the unknown ψ. They do not use that the data of ψ are h₀ itself, except in the data term. K increases only for special directions, so a proof must use the relation between ψ and φ inside the region. FORMAL.

## 6. Weak field: a formula that gives a sign

6.1 **Theorem [PROVED].** For h in C¹:
 (6.1) K₂(V) = ¼∫₀^V∫₀^V J(w,w′)(h(w) − h(w′))² dw dw′, J = (V − min(w,w′))^{−2} − V^{−2} ≥ 0.
- Proof. K₂ = ∫₀^V(V−y)^{−2}P(y)dy, P = ∫_y^Vθ₀²dw. Integration by parts gives P(y) = ∫_y^V(h − m)²dw, m = mean of h on [y,V]. So P = ½(V−y)^{−1}∬_{[y,V]²}(h−h′)². Integrate (V−y)^{−3} over 0 < y < min(w,w′). ∎
- Check: h = 2w gives V²/6, by both formulas. Against evolution at small amplitude (V = 1, 2, 3): differences 0.46 %, 0.15 %, 0.08 % at 2000 points; they decrease with resolution.

6.2 **Consequences [PROVED].**
- 6.2.1 dK₂(h)[F(h)] = ½∬J(h−h′)(F(h)−F(h′)) ≥ 0 for **every nondecreasing function F**. The amplitude derivative is the case F(h) = h.
- 6.2.2 K₂(F(h)) ≤ K₂(h) if abs(F(a)−F(b)) ≤ abs(a−b). For example, cutting off the peaks of h does not increase K₂.

6.3 **Nonlinear form of 6.2.1 [NUMERICAL].** Conjecture (L): dK(V;h)[F(h)] ≥ dK₂(V;h)[F(h)] for nondecreasing F. It contains (M3).
- F = smooth steps at 15 levels of h. Smallest ratio dK/dK₂: 1.002 on 11 lines at s/s* = 0.99, 0.999, 0.9999 (800 and 1600 rays). It is attained at the floor K = 0.001.
- Local search over 14 coefficients, 8 chains: 1.0021 to 1.0027 at 600 to 2400 rays, again at the floor.
- 6.3.1 If (L) holds on the path, then K(F(h)) ≤ K(h) for nondecreasing F with slope at most 1. PROVED UNDER (L): along h + t(F(h) − h), the direction is minus a nondecreasing function of the current data for t < 1.

## 7. Convexity of K in the data

7.1 **Conjectures.** On data for which all rays up to V arrive:
- (C1) K(V;·) is convex in h₀.
- (C2) e^{−K(V;·)} is concave in h₀. It implies (C1). It also says that the arrival time U = 2∫e^{−K}dv is concave.
- (C3) K − K₂ is convex. It implies (C1), and κ ≥ 2s²K₂ on the dispersing part of a line that contains s = 0.

7.2 **Theorem [PROVED UNDER ASSUMPTIONS: (C1), as nonnegative second variation, and the extension theorem].** Let D⁰ be the connected component, in C¹([0,R]), of the data for which all rays up to R arrive, with 0 in D⁰. Then:
- 7.2.1 D⁰ is convex, and D⁰ = −D⁰. For h₁, h₂ in D⁰, K(V;·) on the segment is at most the larger end value.
- 7.2.2 Each line through 0 meets D⁰ in one open interval (−s_R, s_R). K is nondecreasing for 0 < s < s_R.
- 7.2.3 1/s_R(h) is a seminorm. Under (C2) it is zero only for constant h, and W = 1 − e^{−K} ≤ s/s_R.
- Proof. Let A be the set of pairs in D⁰×D⁰ whose segment lies in D⁰. A contains (0,0), and it is open. A is closed: take pairs in A that converge to (h₁,h₂) in D⁰×D⁰. K is convex on these segments, so for V ≤ R it is bounded by its values near h₁ and h₂, which are uniformly bounded. By continuity the bound holds on the limit segment for all rays before the first singular one. The extension theorem then excludes a first singular ray. D⁰×D⁰ is connected, so A is everything. For 7.2.2: K ≥ 0 = K at s = 0, and a convex function with a minimum at 0 is nondecreasing for s > 0. For 7.2.3: the gauge of an open convex symmetric set is a seminorm. Under (C2), W is convex on the line, W(0) = 0, and W < 1. If h is not constant, W > 0 for some s, so W reaches 1 at a finite s. ∎
- **Limit.** Other components of the dispersing set are not excluded by local convexity. (M3) at all s, or the scans, exclude them on lines.

7.3 **Consequence for the open sign in SCAN.md 5.4.2 [PROVED UNDER THE SAME ASSUMPTIONS].** Let h be on the boundary of D⁰, with th in D⁰ for 0 ≤ t < 1. By Hahn–Banach there is a linear ℓ with ℓ ≤ 1 on D⁰ and ℓ(h) = 1. If the boundary of D⁰ is a C¹ hypersurface at h, its tangent space is the kernel of ℓ. So h is not tangent to the boundary, and it points out of D⁰. This is the missing sign, for the boundary of dispersal. It does not say that data just outside collapse.

7.4 **Tests of (C1) to (C3) [NUMERICAL].**
- 7.4.1 *Second variation* (`jet.py`): exact first and second derivatives of the discrete scheme. Smallest eigenvalue of Hess K relative to Hess K₂, in the span of 15 cosines and h. 11 lines, s/s* = 0.5 to 0.9999, 12 rays, 300 and 600 rays: **minimum 1.0103**. (C1) needs 0 and (C3) needs 1.
- 7.4.2 *Hard lines* (`jet2.log`): 24 double-threshold lines, 6 rough C¹ lines, abs(1−r²)^p, logarithmic profile, packet; s/s* = 0.9, 0.99, 0.999; 300 and 600 rays; 12 functions. Minimum 1.0023.
- 7.4.3 *Search* (8 chains): the smallest (eigenvalue − 1)/K is 2.01 to 2.34 after evaluation with more functions. So Hess K ≥ (1+2K)Hess K₂ fits these data.
- 7.4.4 *(C2)* (`conc.log`): dK(Hess K)^{−1}dK must be ≤ 1. Largest value 0.572 at 300 rays, and 0.558 at 1200 rays, for s/s* up to 0.9999 on nine lines. One run in 7.4.2 violated (C2) (abs(1−r²)^{0.7}, 300 rays, K = 4.4 on the last ray). The violation is absent at 600 rays and on clustered grids.
- 7.4.5 *Dispersing set:* 200 random pairs of threshold data, five mixtures each: smallest threshold factor 1.0022 (needed: 1). With the independent code `redshift/red.py`: 60 pairs, 0 violations for the midpoint, 0 for K on segments.
- 7.4.6 *Double thresholds:* if D⁰ is convex, the outer threshold b*(s) must be concave. The author's tables `scan/dbl_*.csv` (other code, 6 pulse pairs, 1200 and 2400 rays, distance down to 1e−5) show this at every step.
- 7.4.7 *K along lines:* convex in s for 1−s/s* down to 1.5e−5 on 11 lines, 800 and 1600 rays, 0 negative second differences.
- 7.4.8 *Local search for a nonconvex pair:* eight chains, all values positive (0.00007 to 0.86), equal at 500 to 2000 rays.
- 7.4.9 A first finite-difference Hessian gave negative values (`hess_first_steps_too_large.log`, `hess_fd.log`). They change by the square of the step or faster. The exact derivatives have none.

## 8. Added target: convexity in σ = s²

8.1 **At the center: no violation.** R = K_σσ/(K_σ)². Convexity needs R ≥ 0. Concavity of e^{−K} in σ needs R ≥ 1. The latter implies (E) of REDSHIFT.md, because W is then convex in σ with W = 0 at σ = 0.
- 46 lines (the 11 lines, 24 double-threshold lines, 6 rough C¹ lines, 3 powers, logarithm, packet), 750 and 1500 rays, σ up to 0.9999 of the threshold.
- Smallest R on C¹ lines: 1.56 (line ker). Rough C¹ lines: 1.64.
- Data below C¹, abs(1−r²)^{0.15} and abs(1−r²)^{0.05} at the singular ray: R between 0.58 and 1.76, and it does not converge with resolution (`rough.log`). REVIEW_SCAN.md 3.12.3 describes this error. K_σσ stays positive there. R ≥ 1 is not decided for such data.

8.2 **At fixed labels (y,v): no violation.** 46 lines, 20 values of σ up to 0.97, 300 and 600 rays, all (y,v) with K > 1e−4.

8.3 **At fixed (u,v): REFUTED numerically.** Line: strong pulse at 1 and narrow shell at 5.5 of opposite sign, near the double threshold. V = 5.429, u = 8.83, σ/σ* = 0.8730, 0.9215, 0.9700: K = 0.12710, 0.15320, 0.17484. Second difference −0.00388, −0.00437, −0.00446 at 300, 600, 1200 rays. So a proof cannot compare solutions at the same central time.

8.4 Convexity in σ and convexity in h₀ are different statements. Convexity in h₀ along a line is convexity in s, which is weaker than convexity in σ on that line. But it holds for all directions.

## 9. Search for a reason

9.1 **First cone: exact [PROVED].** log g₀(r) = σA(r) with A nondecreasing. ḡ₀(V) = (1/V)∫₀^Ve^{σA}dr. So
 (9.1) log(1−μ₀(V)) = sup over probability densities ρ on [0,V] of [σ∫Aρ − ∫ρ log(Vρ)] − σA(V).
This is a supremum of functions that are affine in σ. So the data term in (4.1) is convex in σ. Also g₀ − ḡ₀ has all σ-derivatives ≥ 0, because A(r) ≥ A(r′) for r ≥ r′. So K_y at y = 0 is convex in σ.

9.2 **First failing step in the ray formula.** K = D_in + (9.1), so convexity of D_in in σ would be enough. **It is false** [NUMERICAL]: line rand3, V = 4, σ/σ* = 0.3, 0.4, 0.5: D_in = 0.06065, 0.07965, 0.09836, second difference −2.93e−4 at 600, 1200, 2400 rays. The convexity of (9.1) compensates it. So the two parts cannot be treated separately.

9.3 **Transport equation.** At fixed v, with M = (g−ḡ)/r and primes for ∂_σ:
 (9.2) ∂_y K″ = e^{−K_c}[ M″ − 2K_c′M′ + ((K_c′)² − K_c″)M ]. PROVED.
- The source has no sign. −K_c″M ≤ 0 if K_c is convex, and −2K_c′M′ ≤ 0 if M increases. These terms come from the slower central clock. M″ also has negative values.
- NUMERICAL (`source.log`; second derivatives in units of σ²; 400 and 800 rays), at σ = 0.95σ*:

| line | min (log g)″ | min M″ | min of source | max of source | min K″ |
|---|---|---|---|---|---|
| control | −0.046, −0.051 | −1.41, −1.53 | −0.73, −0.80 | 520 | 0 to rounding |
| pair | −0.392, −0.397 | −3.65, −4.72 | −8.97, −9.01 | 473 | 0 to rounding |
| rand3 | −0.503, −0.505 | −2.50, −2.52 | −1.86, −1.87 | 216 | 0 to rounding |

- The negative values are small. They are present already at σ = 0.05σ* with the size of the next order, so they are not a strong-field effect.

9.4 **Why the induction along cones stops.** The cumulant argument needs, on each cone, log g = function that increases in r, with increments that are nondecreasing and convex in σ. On later cones log g = σ∫Θ²dr/r, where Θ = θ/s depends on σ. Then (log g)″ = ∂_σ²(σ∫Θ²dr/r) contains 4∫ΘΘ′dr/r + 2σ∫ΘΘ″dr/r. **These two terms have no sign.** Also (log g)′ takes small negative values (−0.0094 on the line pair). So the induction hypothesis is false on later cones.

9.5 **What remains positive.** K″ integrated from y = 0 is nonnegative at every (y,v). The negative source comes after a larger positive source on the same ray. A proof must integrate in y first. This is the same obstruction as REDSHIFT.md 4.4.

9.6 **Variational form.** Convexity makes K a supremum of affine functions, namely its tangents. This adds no information. I found no independent family of functions with this supremum, except on the first cone. The second variation of (4.1) is 2∫_in ψ_t²dr/r + 2∫_in φ_tχ_t dr/r + data, χ = second variation of φ. The first term is ≥ 0. The second has no sign (9.2). FORMAL.

## 10. What to try next

- 10.1 Prove (C3) or (L) at the next order: the quartic form K₄ of REDSHIFT.md (5.2), with the kernel J of (6.1). The claim is that K₄ is convex. The searches in 7.4.3 at small K support a margin.
- 10.2 Look for a nonlinear form of (6.1): dK(V;h)[δ] = ½∬J_h(w,w′)(h−h′)(δ−δ′) with J_h ≥ 0 for δ = F(h). (L) is equivalent to positivity on level sets.
- 10.3 Use labels (y,v), not (u,v).

## 11. Not checked

- 11.1 No second reader. Read first: 7.2, 6.1, and (4.2).
- 11.2 The proof of the extension theorem. 7.2 uses its bound at fixed end ray and its C¹ continuous dependence.
- 11.3 The Hessian tests use at most 25 functions. Directions with finer structure were not tested. Rays with K₂-eigenvalues below 1e−6 of the largest were removed.
- 11.4 `jet.py` differentiates one scheme. The other code tested only second differences on segments.
- 11.5 The searches are local, with 500 steps or fewer per chain. (C2) above K = 5 was not tested.
- 11.6 No physics or mathematics expert has seen (C1). The literature check is short.

## 12. Files (`pairing/`, run inside the folder with `.venv/bin/python`)

pair.py (fields and current), ev_lines.py (lines), check1.py (4.6), signs.py (5.3), kernel.py (4.5), level.py and attack.py (6.3, 7.4.6 to 7.4.8), convex.py (7.4.5), indep.py (7.4.5, other code), jet.py, jet2.py, conc.py (7.4.1 to 7.4.4), hess.py (7.4.9 and the sign of the bulk term), sigma.py, sigma2.py, rough.py (Section 8, 9.2), source.py (9.3). The first search seeds of 7.4.3 are in jet2_seeds01.log. level_400.csv is a first run with a bad normalization and is not used. Logs are about 1 MB. The folder also contains `.venv` (about 250 MB, numba).
