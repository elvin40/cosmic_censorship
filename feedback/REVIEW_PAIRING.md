# Referee report on PAIRING.md (2026-12-30)

Scripts, tables, and logs: `review_pairing/`. All numerics are double precision and not certified. "Author" = the author of PAIRING.md. Notation as there. V is scaled to 1 in my tests.

## 1. Main results

1.1 **I could not refute the convexity of K in h₀, the inequality Hess K ≥ Hess K₂, or the concavity of e^{−K}.** Every apparent violation vanished under refinement. The three statements stay NUMERICAL.

1.2 **REFUTED numerically: conjecture (L) of 6.3**, dK[F(h)] ≥ dK₂[F(h)] for nondecreasing F. Also refuted: the weaker statement dK[F(h)] ≥ 0. Data: the second echoing profile at 0.9999 of threshold. dK[F] = −134.7 where dK₂[F] = +0.12. Two codes and three resolutions agree (Section 3.7).
- So the route in 10.2 (a kernel J_h ≥ 0) cannot work near the threshold.
- (M3) and (C1) are not affected. (M3) is only the case F(h) = h.

1.3 **The conditional theorem 7.2 is correct, and more is true.** Under the same assumptions the whole dispersing set is convex. There are no other components. The "Limit" at the end of 7.2 is not needed (Section 3.6).

1.4 **The analytic part is correct.** I rederived the current, the formula for K, the weak-field formula, and the split.

1.5 **Two numbers in the report are not bounds.**
- "Hess K ≥ (1+2K) Hess K₂ fits these data" (7.4.3) is false in general. The infimum of (eigenvalue − 1)/K for small K is **1.606**, not 2.01.
- The largest dK(Hess K)⁻¹dK is at least **0.627**, not 0.572. Concavity of e^{−K} needs at most 1.

1.6 **Plain meaning.** A mixture of two dispersing data disperses in every test. If convexity is proved, one threshold per line follows, and also the missing sign for the instability question. But a second conjecture of the report, on level sets, is false.

## 2. Verdicts

| item | statement | verdict |
|---|---|---|
| 1 | Conserved current, center, scaling, translation | CORRECT |
| 2 | K = ∫ζ²dr/r + log(1−μ₀) | CORRECT |
| 3 | Weak-field formula (6.1) and 6.2 | CORRECT |
| 4 | Split of s∂_sK | CORRECT (wording in 3.4) |
| 5.1 | K convex in h₀ | UNCHECKED as a theorem; NUMERICAL claim CORRECT, no violation |
| 5.2 | Hess K ≥ 1.002 Hess K₂ | CORRECT AFTER REPAIR: the constant is 1, attained as K → 0 |
| 5.3 | e^{−K} concave | no violation; the author's margin is too optimistic |
| 5.4 | Convexity in s² fails at fixed (u,v) | CORRECT, reproduced. At fixed labels: UNCHECKED |
| 6 | Conditional theorem | CORRECT, can be strengthened |
| 7 | Cumulant argument | CORRECT |
| 8 | Conjecture (L), 6.3 | **WRONG** (numerical counterexample) |

## 3. Details

### 3.1 Item 1: the current
- 3.1.1 Variation of (3.1) gives (r²)_uv = −Ω²/2, the wave equation, and r_uv + rω_uv = −rφ_uφ_v. These are the field equations. So (3.2) holds.
- 3.1.2 *Center.* With δr = 0 at r = 0, each of the three products in J^u and J^v is zero there. So there is no boundary term. CORRECT.
- 3.1.3 *Scaling.* (r,1,0) maps solutions to solutions, so it solves the linearized equations. No source. CORRECT.
- 3.1.4 *Formula (3.4).* I rederived it from p·q_v = (rr_v)_v and the transformation of the momenta as densities. All terms agree.
- 3.1.5 *Scaling identity (4.2).* On the first cone with δr = 0, the linearized constraint is δω_v r_v = rφ_vδφ_v. The flux is then 2∫rθ(ψ_t+ψ)dr − V²δω. The ray gives the same with the other sign, and δlogΩ² = −δlog(1−μ₀) at the corner. This is (4.2).
- 3.1.6 *Translation identity (4.3).* A shorter proof: (gδm)′ = ḡr²φ_rψ_r. The derivative of the right side is r²ψ′ḡφ_r − ψ[2r(rY)′ − (r²ḡφ_r)′], and the bracket is the wave equation. So (4.3) holds and contains only δm. CORRECT. D = Y − ḡφ_r is not the derivative along the ingoing ray, which has the factor 1/2. The report does not say this.
- 3.1.7 I also checked by hand the area identity, the multiplier φ, and the source of the pairing with (0,0,φ).

### 3.2 Item 2: the formula for K
- 3.2.1 The Raychaudhuri equation along the ray gives ∂_u log(−r_u/Ω²) = rφ_u²/(−r_u). With 1−μ = −4r_ur_v/Ω² and r_v = e^{−K}, integration from the first cone to the center gives (4.1).
- 3.2.2 *Numerical test* (`ident.py`, own evolution, four data sets, s/s* = 0.3, 0.8, 0.99, 400 to 1600 rays). Example "osc" at 0.99:

| identity | 400 | 800 | 1600 | size |
|---|---|---|---|---|
| (4.1) for K | 1.2e−5 | 3.1e−6 | 8.1e−7 | 1.57 |
| (4.1) for κ | 1.5e−2 | 4.0e−3 | 1.2e−3 | 48.7 |
| (4.2) | 1.5e−5 | 3.8e−6 | 9.6e−7 | |
| shift | −2.3e−6 | −5.8e−7 | −1.4e−7 | |

### 3.3 Item 3: the weak-field formula
- 3.3.1 P(y) = ∫_y^V(h−m)² holds, because both sides vanish at V = y and have the same V-derivative (h(V)−m)². The y-integral of ½(V−y)⁻³ gives ¼J.
- 3.3.2 Quadrature against evolution at amplitude 1e−3 (`misc.py`, 2000 points): 0.166666 and 0.166667; 0.611570 and 0.611571; 0.057731 and 0.057731.
- 3.3.3 6.2.1 and 6.2.2 follow, since (h−h′)(F(h)−F(h′)) ≥ 0. CORRECT.

### 3.4 Item 4: the split
- 3.4.1 κ = a + b + c is correct, and c ≤ 0 by Hardy's inequality. My values of a + b + c agree with κ to 1e−4 relative or better at 1600 rays.
- 3.4.2 b has both signs: b/κ = +0.092 (two pulses, 0.3) and −0.020 (same data, 0.8). CORRECT.
- 3.4.3 For a, only the integrand has no sign (negative share 0.15 in my examples). The integral a was positive in all of the author's tests and mine. The statement "two parts have no sign" is true for b, and for a only in this weaker sense.

### 3.5 Item 5: convexity

3.5.1 **Tools** (`core.py`). Own implementation, with an exact discrete gradient by a reverse sweep and an exact Hessian by complex step. The scheme is the label scheme of `dn.py`. So it is not a third discretization. `redshift/red.py` (central time, adaptive steps) is the independent one.

3.5.2 **Midpoint tests** (`mid.py`). 3,006 pairs, 24,048 midpoints, all rays, 300 rays. Twelve families: pulses, separated shells, oscillating packets, random spline fields (41 random steps), piecewise linear data (only C⁰), C¹ data with exponent 1.05, cosines, log-spaced features at the center and at the last ray, both exact echoing profiles at random phases, and cones late in nearly critical runs. Half of the pairs have one sign reversed. Factors 0.6 to 0.9999 of the own threshold. Near and far pairs.
- Negative midpoint gaps of K: **0**.
- Gap of K below the gap of K₂: 202 near pairs, by at most 2.1e−6 relative, except one row with 0.988 (pair 2949, two almost equal data). These are near pairs at 0.999 and 0.9999, where the second difference is of the size of the rounding error.
- Negative gaps for e^{−K}: 10 rows, 6 pairs. At 600 and 1200 rays all six pairs are positive.
- Threshold factor of the midpoint of two threshold data: smallest 1.000057 (pair 2949; 1.0000576 and 1.0000577 at 600 and 1200 rays).
- One midpoint "collapsed" (pair 2243, 300 rays). The critical ray lies between the last two rays there. At 600, 1200, and 2400 rays it disperses.

3.5.3 **Independent code** (`confirm.py`). 400 further pairs with `red.py`, 500 rays: 0 collapsing midpoints, 796 midpoints, smallest threshold factor 1.0040. Twelve pairs had negative gaps. With `core.py` none of these has a negative gap of K. I refined two of them with `red.py`: at 2000 rays the gaps are positive and agree with `core.py`. The cause is the noise of the adaptive step. The other ten were not refined with `red.py`.

3.5.4 **Search for a nonconvex dispersing set** (`csearch.py`, `gauge.py`).
- 48 searches over pairs, near and far, 8 bases, including perturbations of both echoing profiles. The normalized gap must be ≥ 0. Smallest refined value 6.5e−6. All are positive at 2x and 4x.
- 1/s* along 239 lines through threshold data, steps 0.1 to 1e−4: second difference positive in all cases. Smallest 0.036, equal at 300 and 600 rays.

3.5.5 **Directions of arbitrarily high frequency.** The author used at most 25 functions, so this part was open.
- For δ with short wavelength, Hess K acts as a multiplication operator plus a compact one (FORMAL). The multiplier is the response of K to a thin layer of null dust. So one number per radius decides all high frequencies.
- Checked against packets with k·w₀ = 25 to 400: ratio 135.7 (packet) and 138.0 (dust); 161.7 and 160.4; 298.2 and 296.1.
- Searches over data, with and without extra dust in the background: ratio − 1 always positive.
- **A warning.** The Hessian of the discrete scheme on all grid functions has large negative eigenvalues at every resolution (−85, −220, −491 at 100, 200, 400 rays). They come from directions that change at the scale of one cell near the center. They have no continuum meaning. Resolved packets at the same place give +11.6 and more. Splines with fewer than about 20 cells each show the same error. Refined, the example at −1.05 becomes +8.1 and +11.4 (640 and 1280 cells), and the example at −21.7 becomes +160 and +224.

3.5.6 **Search for small eigenvalues** (`hsearch.py`, 144 searches, six bases, s/s* = 0.5 to 0.999) and **special data** (`special.py`: both echoing profiles at 12 phases each, 12 double thresholds, 12 late cones; 0.99, 0.9999, 1−1e−6).
- No resolved negative eigenvalue. Smallest resolved ratio to Hess K₂: 1.0019, with K about 0.001.
- On the echoing profiles the smallest ratio is large, for example 3.0 at 0.99 and 19.6 at 0.9999.

3.5.7 **Quartic order: the sharp test for small K** (`alt.py`, `alt2.py`). For small data, Hess K − Hess K₂ is a form Q(h,h,δ,δ), quadratic in each argument and symmetric. So one can minimize over δ and h in turn, and each step is an exact eigenvalue problem.
- 10 starts lead to the same minimum: Q/(K₂(h)·Hess K₂) → **1.606** (1.6062 at 960 cells, 24 splines).
- Finer scales at the last ray do not lower it (1.605, 1.608 for core sizes 3e−3, 3e−4).
- Two codes at K = 0.0034 give 1.6162 and 1.6162.
- So convexity at the next order holds with a clear margin. This is the best support for 10.1 of the report.
- Consequence: the constant 1.002 in "Hess K ≥ 1.002 Hess K₂" is only the floor K = 0.001 of the tests. The ratio tends to 1 as K → 0. A form that fits all my resolved data is Hess K ≥ (1 + 1.6K) Hess K₂.

3.5.8 **Concavity of e^{−K}** (`conc2.py`, `special.py`). The quantity dK(Hess K)⁻¹dK must be ≤ 1.
- Largest resolved value: 0.627 (second echoing profile, 1−1e−6; 0.6269 and 0.6274 at 320 and 640 rays).
- Unresolved values up to 1.7 occur when the critical ray lies between the last rays. They fall below 1 with resolution: 1.70, 0.82, 0.53 at 320, 640, 1280 rays, and 1.59, 0.48 on clustered grids.
- Another late cone: 1.43 and 0.73 at 640 and 1280 rays (K = 4.7 on that ray). It still changes with resolution.

### 3.6 Item 6: the conditional theorem
- 3.6.1 *Line by line.* A is open (continuous dependence in C¹ on a compact segment). A is closed: K at the limit segment is a limit of bounded values for every ray before the first singular one, and K increases along each ray, so the supremum over the triangle is bounded. The extension theorem then applies. D⁰×D⁰ is connected. CORRECT. 7.2.2, 7.2.3, and 7.3 follow as written.
- 3.6.2 *Small gap.* If the first singular ray is R itself, the data must be extended beyond R in C¹. This is always possible.
- 3.6.3 **Strengthening [PROVED under the same assumptions].** Let D(V) = C¹ data for which all rays up to V arrive. Then D(R) is convex, and D(R) = D⁰.
  - Take h₁, h₂ in D(R). Let V₀ ≤ R be the supremum of the V for which the whole segment lies in D(V). V₀ > 0, because near the center the solution is a small perturbation of flat space, uniformly on the compact segment.
  - For V < V₀, K(V;·) is convex on the segment. So it is at most max(K(V;h₁), K(V;h₂)), and this is bounded for V ≤ R.
  - By the extension theorem and compactness, the segment lies in D(V₀+δ), or V₀ = R and all rays up to R arrive. So V₀ = R. ∎
  - This needs (C1) for every V ≤ R on segments inside D(V), as in the statement of 7.1. If (C1) is assumed only on the component of 0, take h₁ = 0 first. This shows that D(R) is star-shaped, so it is connected.
  - So the "Limit" in 7.2 is wrong in the pessimistic direction. Each line through 0 leaves the dispersing set once and does not return.
- 3.6.4 *Function space.* C¹([0,R]) is the class of the external theorem. Data with corners and |1−r²|^p are outside the theorem.
- 3.6.5 *Meaning of "dispersing".* It means that all rays up to R arrive. This is a statement on the past triangle of the ray R, and not on the whole space-time.
- 3.6.6 *Role of finiteness.* Dispersal is equivalent to a finite **supremum** of K(v) over all v before the first singular ray. Finiteness of K at the single ray R is not a criterion, because K is not monotone in v, and K(R) can stay moderate when an earlier ray becomes singular. The proof uses all rays, so it is correct. With K(V) = +∞ outside D(V), the extended function is convex exactly if D(V) is convex and K(V;·) is convex on it. The report does not state a convention. It should.
- 3.6.7 *Tangent direction.* 0 is an interior point of the convex set, ℓ(h) = 1 and ℓ = 0 on the tangent space. So h is transverse. CORRECT if the boundary is C¹ at h, as the report assumes. Without this, h still points out of every supporting half space.

### 3.7 Conjecture (L): counterexample
- 3.7.1 *Data.* h = exact profile of the second echoing solution on [0, r_C] (random phase, seed 14 in `mid.py`), times 0.9999 of its threshold. K = 2.80 at the last ray. F = ½(1 + tanh((h−1.598)/w)), a smooth nondecreasing step. The step is 1 near the last ray, for v > 0.70.

| code, rays | dK[F], w = 0.004·range | dK[F], w = 0.001·range |
|---|---|---|
| dn.py, 500 | −134.60 | −160.93 |
| dn.py, 1000 | −134.68 | −161.03 |
| dn.py, 2000 | −134.73 | −161.08 |
| red.py, 1000 | −134.64 | −160.98 |

  dK₂[F] = +0.1207 and +0.1201.
- 3.7.2 The violation is a property of the threshold: at 0.99 of threshold dK[F] = +0.43. Wide steps (w = 0.02 and 0.1) also give positive values.
- 3.7.3 *It changes the outcome* (`contract.py`). G(h) = h − (e/2)(1 + tanh((h−1.595)/0.01)) is nondecreasing with slope between 0 and 1. For e = 0.004, h disperses and **G(h) collapses**, in both codes at all resolutions (400 to 1600 rays). So the conclusion K(F(h)) ≤ K(h) of 6.3.1 is false, although K₂(G(h)) ≤ K₂(h) holds.
- 3.7.4 Not special to this solution. The known threshold solution at 0.9999 (another phase) gives a ratio of −298 at 300 and 600 rays. This case has one code only.
- 3.7.5 The author tested 11 lines and found 1.002. The lesson for (C1): agreement on a few lines is weak evidence. My tests of (C1) include these same echoing profiles.

### 3.8 Item 7: the cumulant argument
- (9.1), the convexity of the data term in σ, and the convexity of K_y at y = 0 are correct. All σ-derivatives of g₀ − ḡ₀ are ≥ 0. (9.2) is correct.
- Terms without a sign on later cones: 4∫ΘΘ′dr/r and 2σ∫ΘΘ″dr/r. The remaining term 2σ∫Θ′²dr/r is ≥ 0. In (9.2): M″, −2K_c′M′, and −K_c″M. CORRECT.
- 8.3 (fixed (u,v)) reproduced with my own evolution: second difference −0.00441 and −0.00447 at 800 rays, against −0.00437 in the report.

## 4. Overclaims and the weakest point
- 4.1 **Weakest point: (C1) has no analytic argument.** Everything in Section 7 depends on it. The report labels this correctly.
- 4.2 6.3 overclaims by context: "smallest ratio 1.002" was read as support for (L), and (L) is false.
- 4.3 7.4.3, "Hess K ≥ (1+2K)Hess K₂ fits these data": true for eight searches, false in general.
- 4.4 1.8 and 7.4: "1.002" and "1.0103" are effects of the floor in K and of the set of rays. They are not margins.
- 4.5 1.12, "more amplitude never helps dispersal": this does not follow from 7.2 as the report states it (other components). It follows from 3.6.3.
- 4.6 The second assumption is also open. The extension theorem is a preprint of October 2026, and nobody here checked its proof.
- 4.7 Most tests of the author and mine use one scheme (the label scheme of `dn.py`). Only `red.py` is independent, and its adaptive step makes it too noisy for small second differences below 1000 rays.

## 5. Not checked
- 5.1 The proof of the extension theorem, and the literature section.
- 5.2 Convexity in σ at fixed labels (8.2), R ≥ 1 (8.1), and the table in 9.3.
- 5.3 (C1) for K above about 5 at resolved rays, and data with three simultaneous thresholds.
- 5.4 The statement "multiplication operator plus compact operator" is FORMAL.
- 5.5 The searches are local, except the alternation in 3.5.7, where each step is exact.
- 5.6 The test spaces have 16 to 48 functions plus the high-frequency limit. Intermediate frequencies are covered only by the packets in 3.5.5.

## 6. Files (`review_pairing/`, run with `env.sh`)
core.py (gradient, Hessian, dust response), ident.py (3.2, 3.4), misc.py (3.3, scan of (L)), mid.py, midsum.py, flag.py, coll2.py (3.5.2), confirm.py, redflag.py (3.5.3), csearch.py, gauge.py (3.5.4), hf.py, dustcal.py, dust2.py, neg1.py, neg3.py (3.5.5), hsearch.py, special.py (3.5.6), alt.py, alt2.py, weakd.py (3.5.7), conc2.py, late1280.py (3.5.8), confL.py, confL3.py, contract.py (3.7), fixeduv.py (3.8), sum.py. dust.py and dsearch.py used the uncalibrated dust term and are superseded. `mid_first.jsonl` is a first run that counted the last three rays for e^{−K}.
