# From one end point of dispersal to black hole formation, and convexity without symmetry (2026-12-29)

Part 1: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, notation of REDSHIFT.md and PAIRING.md. Part 2: no symmetry. One author, no second reader. Scripts and logs: `sharp/`.
Labels: PROVED, PROVED UNDER ASSUMPTIONS, FORMAL, NUMERICAL (double precision), CONJECTURE, REFUTED, CITED (statement read, proof not checked).

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | Convexity (or (E)) and the extension theorem do not exclude an interval of naked data. An explicit function has all these properties and such an interval (3.6). | PROVED |
| 1.2 | **Naked data with blueshift K(y,V) not bounded by log 1/(V−y) + C have measure zero on every line through 0** (Theorem 1). For self-similar or echoing points this covers ⟨a⟩ > 1/2. | PROVED UNDER ASSUMPTIONS (extension theorem, (E) at fixed labels) |
| 1.3 | Under concavity of e^{−K} in the data, the same set is null for every nondegenerate Gaussian measure on the data space, and it has empty interior (Theorem 3). | PROVED UNDER ASSUMPTIONS |
| 1.4 | The remaining naked data are also null, if the amplitude perturbation grows faster than the time-translation perturbation (Theorem 2). The known threshold solution passes this test (rates 2.67 against 0.61). | PROVED UNDER ASSUMPTIONS |
| 1.5 | Convexity gives the transversality: h is never tangent to a C¹ surface of nondispersing data through h, of any codimension (Theorem 4). With one growing mode, data just above are trapped (Theorem 5). | PROVED UNDER ASSUMPTIONS |
| 1.6 | The trapped surface criterion of 1991 cannot be met by a small change of amplitude on a fixed cone. | PROVED (5.1); sizes NUMERICAL |
| 1.7 | No interval of naked data was found on 45 resolved lines (two codes, three resolutions). Median relative gap at 2000 cells: 3e−8. | NUMERICAL (Section 6) |
| 1.8 | Without symmetry: on the first cone from a vertex, the outgoing expansion is a concave function of the shear and the matter field, at every point. | PROVED (7.2) |
| 1.9 | "The set of data without a trapped surface up to a given cone is convex." | REFUTED for null dust shells (sections of the shell; exact), and FORMALLY for vacuum short pulses (Section 8) |
| 1.10 | "The set of vacuum data that stay regular up to a given point is convex." | REFUTED for colliding plane waves, an exact vacuum example without asymptotic flatness (Section 9) |
| 1.11 | Star-shapedness about 0 (one threshold per ray) survives all these examples. In the shell model the trapped side is convex in the squared field, and this fails for general data. | Section 15 |

1.12 **Plain meaning.** Convexity alone does not prove censorship in spherical symmetry. It does prove more than one end point: naked singularities with strong blueshift can then occur only for exceptional amplitudes. The open part is naked singularities with weak blueshift. Without symmetry, the general convexity statement is false in two natural forms.

## 2. Definitions and assumptions (Part 1)

2.1 **Data space.** X = C^k([0,R]), k ≥ 1. v_*(h) = first label whose ray does not arrive at a regular center (∞ if all rays v ≤ R arrive). For y < v_*(h) and V ≥ y:
 F(y,V;h) = ∂_v r = e^{−K(y,V;h)}, if all points (y′,v′) with y′ ≤ y, v′ ≤ V are regular with ∂_v r > 0; otherwise F = 0 and K = +∞.
- F = 0 with y < v_* means that a sphere with ∂_v r = 0, r > 0, exists on a cone y′ ≤ y. Then trapped spheres exist just after it, because r∂_u∂_v r = −Ω²/4 < 0 there. They come before the first singular point of the center.

2.2 **Three sets.** D: v_* > R. B: v_* ≤ R and F(y,R;h) = 0 for some y < v_*. N: the rest (naked candidates). D and B are open. So N is closed. This uses the standard fact that away from r = 0 the solution stays regular until ∂_v r = 0.

2.3 **Assumptions.**
- (X) If V = v_*(h) ≤ R, then K(y,V;h) → ∞ as y → V. [CITED: arXiv:2612.33501, Theorem 1.1, for the last ray, as recorded in papers/gemini/TWO_PREPRINTS.md. The C¹ form also uses arXiv:2610.20469.]
- (E) On the line s·h, for fixed labels and while y < v_*: (1 − F(y,V;s))/s² is nondecreasing in s > 0 where F > 0, and if F = 0 at some s, then F = 0 at every larger s. This is (E) of REDSHIFT.md at all labels and not only at arrival.
- (C) For fixed y ≤ V: the sets {v_* > y} and {v_* > y, F(y,V;·) > 0} in X are convex, and F(y,V;·) is concave on the second one.
- None of (E) and (C) is proved. Tests: 3.7.

- *Remark.* If V ≤ v_*(h), then F(y,V;h) > 0 for all y < V. Otherwise a trapped sphere would lie on a ray v < V, or on V and then, by openness, also on rays v < V. Such rays cannot arrive at a regular center.

2.4 **Lemma 1 [under (X) and (E)].** v_*(s) is strictly decreasing where it is finite, and continuous from the right.
- Proof. Let s₁ < s₂ and V = v_*(s₁) ≤ v_*(s₂). For y < V, F(y,V;·) > 0 at both values by the remark, so 1 − F(y,V;s₁) ≤ (s₁/s₂)². So K(y,V;s₁) is bounded. This contradicts (X). Continuity from the right: rays v ≤ y < v_*(s₀) also arrive for s near s₀. ∎

## 3. Continuation of ∂_v r through zero

3.1 **What happens at the end point.** Let s_V be the end of dispersal of the domain [0,V], and let V be the first singular ray at s_V. Then K(V;s) → ∞ as s increases to s_V. Under (C), e^{−K(V;s)} ≥ 1 − s/s_V.
- Proof. K(V;s) ≥ K(y,V;s) → K(y,V;s_V) for y < V, and the last value is arbitrarily large by (X). The bound is the chord of a concave function. ∎ PROVED UNDER (X), (C).
- So there is divergence and no jump on the first singular ray. For later rays V > v_*(s_V) this argument gives nothing.
- **This divergence happens at r = 0.** It is not a zero of ∂_v r at a sphere with r > 0. So it does not by itself give a trapped sphere for s > s_V.

3.2 **The correct continuation.** Fix a cone y < V and follow F(y,V;s) in s. This cone keeps its regular center until s reaches s_y > s_V, the value at which the ray y becomes the first singular ray. So there is a race between two events: F(y,V;s) reaches 0 (trapped sphere), or s reaches s_y.

3.3 **Theorem 1 [PROVED UNDER (X) and (E)].** Let s₀ satisfy V = v_*(s₀) ≤ R, and δ(y) = F(y,V;s₀).
- 3.3.1 If s₁ := s₀(1−δ(y))^{−1/2} < s_y for some y < V, then every s in [s₁, s_y) gives a trapped sphere.
- 3.3.2 Let N^> be the set of naked data with sup_{y<V}[K(y,V) − log 1/(V−y)] = ∞. Then N^> ∩ {s·h} has Lebesgue measure zero for every h.
- Proof. If F(y,V;s) > 0 for some s in [s₁,s_y), then F > 0 on [s₀,s], and (E) gives 1 − F(y,V;s) ≥ (s/s₀)²(1−δ) ≥ 1. This is a contradiction. So F = 0 there. This is 3.3.1.
 v_* is monotone, so it is differentiable at almost every s₀. At such s₀, v_*(s) ≥ V − c(s−s₀) for s slightly above s₀, so s_y − s₀ ≥ (V−y)/c for y near V. Also s₁ − s₀ ≤ s₀δ(y) if δ ≤ 1/2. If s₀ is in N^>, there are y_j with δ(y_j)/(V−y_j) → 0, and y_j → V because K is finite at each y < V. So N ∩ (s₀, s_{y_j}) lies in (s₀, s₁], and its relative length is at most c·s₀·δ(y_j)/(V−y_j) → 0. So s₀ is not a density point of N. By Lebesgue's density theorem, almost no point of N ∩ line is of this kind. ∎
- 3.3.3 *Self-similar and echoing points.* There K(y,V) = (⟨a⟩/(1−⟨a⟩))·log(1/(V−y)) + O(1). Reason: V−y scales as r_C^{1−⟨a⟩}, by ∂_v r = e^{−K} ~ r_C^{⟨a⟩}. So 1.2 covers ⟨a⟩ > 1/2. The second echoing solution has ⟨a⟩ = 0.661. The known threshold solution (0.386) and the rough k-family (k² < 1/3) are not covered.

3.4 **Theorem 2 [PROVED UNDER (X), (E), and concavity of F in s at fixed labels where F > 0].** Let κ = s∂_sK. The naked data on the line with sup_{y<V}(V−y)κ(y,V;s₀) = ∞ have measure zero.
- Proof. F lies below its tangent at s₀, so it reaches 0 at or before s₀(1 + 1/κ(y,V;s₀)), unless s_y comes first. Continue as in 3.3. ∎
- 3.4.1 *Interpretation [FORMAL].* A shift of the singular point along the rays changes K at the rate ∂_VK ~ 1/(V−y). So the condition says: the amplitude perturbation grows faster than the translation. Per unit of −log r_C the translation has the rate 1−⟨a⟩.
- 3.4.2 If κ ≥ c·e^{pK} on the first singular ray, the condition holds for ⟨a⟩ > 1/(1+p). Concavity gives p = 1. The threshold solution has p = 2.674/0.386 = 6.9, and the second one has p = 2.877/0.661 = 4.35, if h has a component along the largest mode. Weak echoing interiors have p ≈ 2 (ECHOING2.md 2.4).
- 3.4.3 κ ≥ c·e^{pK} with p > 1 cannot hold at **all** labels. At a trapped sphere with r > 0, F has a zero of first order in s if ∂_sF ≠ 0, so κ ~ e^K there. So the exponent may be used only on the first singular ray.
- 3.4.4 **Corollary.** If a line contains an interval of naked data, then for almost every s in it: K(y,V) ≤ log 1/(V−y) + C and κ(y,V) ≤ C/(V−y). An interval requires weak blueshift and an amplitude direction that acts like a translation. If all naked data on the line fail one of these conditions, N ∩ line is closed and null, so it is nowhere dense.
- 3.4.5 Such an interval is what an attracting naked solution would produce. In the fluid model, Larson–Penston is the candidate (PROPERTIES.md 4.6). So a proof for all ⟨a⟩ must show that every naked point has a growing direction beyond translation. This is route 1.

3.5 **Theorem 3 [PROVED UNDER (X), (C)].** N^> is null on every line that meets D. For every nondegenerate Gaussian measure on X (and every translate of it), N^> has measure zero. So N^> has empty interior. If N = N^>, then N is nowhere dense.
- Proof. *Lines.* Let h_b ∈ D, h₀ ∈ N^>, h_t = h_b + t(h₀−h_b), V = v_*(h₀). The sets {v_* > y} are convex and contain h_b, so v_* is nonincreasing for t ≥ 0. F(y,V;h_b) ≥ b > 0 for all y ≤ V. If v_*(h_{t₁}) = v_*(h_{t₂}) = V with t₁ < t₂, concavity gives F(y,V;h_{t₁}) ≥ (1−t₁/t₂)b, against (X). So v_* is strictly decreasing where finite. For t > 1, concavity gives F(y,V;h_t) ≤ δ − (t−1)(b−δ), so F reaches 0 at t−1 ≤ δ/(b−δ). By convexity of {F > 0} it stays 0 until s_y. The density argument of 3.3 applies.
 *Measure.* D contains a ball B(0,2ε). Let h* ∈ N^>. For x and f in B(h*,ε), the line x + tf contains x − f ∈ B(0,2ε). So N^> ∩ B(h*,ε) is null on every line with direction f ∈ B(h*,ε). The Cameron–Martin space of the measure is dense, so it contains such an f. The conditional measures on lines parallel to f have densities. So N^> ∩ B(h*,ε) has measure zero. X is separable, so countably many balls suffice. ∎
- This is a statement for smooth data and smooth perturbations. It does not use Christodoulou's rough perturbations. The perturbation is the datum itself or a nearby direction.

3.6 **Convexity is not sufficient [PROVED].** On one line put v_*(s) = 1/s and
 F(y,V;s) = 1 − s²y³/V, y ≤ V, y < 1/s.
- F > 0 for y < 1/s, F is concave in s, (1−F)/s² is nondecreasing, K increases with y, r = ∫_y^V F dv > 0, and K → ∞ at y → V exactly for V = 1/s. So (X), (E), and concavity hold, no sphere is trapped, and **every** s ≥ 1/R is naked.
- At V = 1/s, F = 1 − (y/V)³, so K = log 1/(V−y) + O(1). So the limit in Theorem 1 is sharp for this list of properties.
- This function does not come from the field equations. It shows that a proof must use one more property of the equations.

3.7 **Tests of (E) and concavity at fixed labels** (`labels.py`, `fss.py`). Exact s-derivatives of the discrete scheme. Range: below and above the threshold (s/s* − 1 up to 0.5), all cones before the singular ray, up to the trapped sphere, K up to 4.8.
- 10 lines, 300, 600, 1200 rays. Along s·h: smallest κ/(e^K − 1) = 2.010, 2.007, 2.006, and (E) needs 2. Largest s∂²_sF/abs(∂_sF) = −1.02, −1.01, −1.01, and concavity needs ≤ 0.
- Second direction h + 0.3·max(abs(h))·cos(…): largest value −0.73, −0.72, −0.72. No violation.
- All 48 lines, direction s·h, 300 rays only, s/s* − 1 = −0.001 and 0.0001, and part of the lines at 0.1 (`labels.csv`, run stopped early): smallest κ/(e^K − 1) = 2.006. So (E) has no violation.
- **Apparent violation of concavity.** Line ker at s/s* = 1.0001 and 1.001: ∂²_sF > 0 in the last cell before the trapped sphere, at K = 5 to 8, at 300, 600, and 1200 rays (`ker.py`). All cells three or more cones earlier are negative. On grids clustered at that cone the sign is negative at every cone (`ker2.py`, 400, 800, 1600 rays), but the size does not converge in about 60 cones next to the trapped sphere. So I attribute it to the grid. Concavity **directly at the trapped sphere** is not decided. (E) does not have this problem, and Theorem 1 uses only (E).
- The rough profile abs(1−r²)^{0.3}, which is not C¹, gave K_ss/K_s² between 0.94 and 1.04 near trapped spheres (concavity needs ≥ 1). The value changes with resolution. It is not decided.

## 4. Transversality and the relation to route 1

4.1 **Theorem 4 [PROVED UNDER convexity of D⁰].** Let D⁰ be convex, open, with B(0,ρ) ⊂ D⁰. Let h* be in the closure of D⁰, and let S be a set that contains h* and does not meet D⁰. Then no sequence in S tends to h* in a limit direction from the open cone −h* + B(0,ρ). So if S is a C¹ submanifold of any codimension ≥ 1, h* is not tangent to S at h*.
- Proof. The points (1−t)h* + tb, 0 < t ≤ 1, b ∈ B(0,ρ), are in D⁰. A tangent direction −h* gives a curve h* − th* + o(t) in S. It enters this cone for small t. Contradiction. ∎
- Under Lemma 1 this applies to **every** naked datum, not only to the boundary of D: take the dispersing set of the domain [0,V] with V = v_*(h*).
- Apply it to the stable manifold of a naked solution with fixed singular ray, if it exists and is C¹. Then h has a nonzero component outside its tangent space. This is the missing input of ECHOING2.md 6.4, now with convexity as the assumption. The component can be a growing mode or the translation.

4.2 **Theorem 5 [PROVED UNDER ASSUMPTIONS].** Let h* ∈ ∂D, and assume convexity of D and:
- (H1) near h* the set N is a C¹ hypersurface W;
- (H2) each of the two sides of W in a small ball belongs entirely to D or to B.
Then s·h* disperses for s slightly below 1 and forms a trapped sphere for s slightly above 1.
- Proof. By convexity, (1−ε)h* ∈ D. By 4.1 the line through h* crosses W. So the lower side is in D. If the upper side were in D, then (1+ε)h* ∈ D, and convexity would give h* ∈ D. This is false, so the upper side is in B. ∎
- *Which part does convexity supply?* The transversality, the choice of the dispersing side, and the fact that the other side does not disperse.
- *Which part does it not supply?* (H1): existence of a C¹ stable manifold of codimension one, modulo translation and scaling. This needs one growing mode, a spectral gap, and a nonlinear stable manifold theorem for the echoing solution. (H2): the unstable direction must lead to dispersal or trapping, and not to another naked solution. This is a finite calculation for the two branches.
- For the threshold solution, one mode is a numerical fact (100.153 per half period). For the second echoing solution there are three modes, so (H1) fails. Theorem 1 applies to it instead.

4.3 **Rates [FORMAL].** Under (C), 3.1 gives K(V;s) ≤ log 1/(1−s/s_V). Critical scaling gives K = (⟨a⟩/λ)·log 1/(1−s/s_V). So (C) implies λ ≥ ⟨a⟩ for the mode that h excites. The ratios ⟨a⟩/λ are 0.144 and 0.230.

4.4 **Check on the threshold run** (`growth.py`, control line, 1000 and 2000 rays, equal to 1 %). On the first singular ray, V−y from 0.5 to 0.0125: K grows from 1.24 to 4.36, and log κ from 7.5 to 23.9. The mean slopes against log 1/(V−y) are 0.85 and 4.5. Expected mean slopes over full periods: 0.63 and 4.36. The range is about two half periods, so agreement of K is only rough. (V−y)κ grows by a factor 3e5. Below V−y = 0.005 the run is limited by double precision.

## 5. The criterion for trapped surfaces

5.1 **Why a small change of amplitude is not sufficient [PROVED].** Criterion [CITED: Christodoulou 1991; An–Lim, arXiv:2005.04090, Theorem 1.1]: 2(m₂−m₁)/r₂ > E(d), d = r₂/r₁−1, E = d(1+d)^{−2}(log(1/(2d)) + 5 − d). I use the factor 2 of the 1999 paper. An–Lim write the mass input without it, so my test is the more favorable one.
- No cone before a naked point satisfies the criterion. If the largest ratio q on a cone is below 1, a change (1+ε) meets the criterion only for ε above a positive number that depends on the cone.
- On self-similar cones all scales are equal. On an echoing cone the ratio is periodic in log r. So a smaller scale on the same cone does not help.
- If μ is constant, the ratio is μ(1+d)/(log(1/(2d)) + 5 − d). It is at most 0.34μ for d ≤ 1/2, and it tends to 0 for d → 0.

5.2 **Values** (`crit.py`, d ≤ 1/2; largest ratio over all pairs of spheres on the cone, and smallest ε that satisfies the criterion).

| solution | largest ratio | smallest ε |
|---|---|---|
| threshold solution, 11 phases, smooth exterior, r ≤ 30r_C | 0.18 to 0.28 | none up to 6 |
| second echoing solution, 11 phases | 0.18 to 0.32 | none up to 6 |
| k-family, k² = 0.05, one naked exterior | 0.32 | 1.6 |
| k-family, k² = 0.1, one naked exterior | 0.25 | 2.0 |
| k-family, k² = 0.2, one naked exterior | 0.33 | none up to 6 |

- The best pair always has d near 1/2, the limit of the search. So the criterion is far from satisfied, as in ECHOING2.md 6.3 (0.18 to 0.29). On a cone with (1+ε)θ the function to test is exact, since the metric on the cone is computed again.

5.3 **What can work [FORMAL].** The criterion must be used on a later cone. The perturbation is ε·e^{λt} there, t = −log r_C. So it is met when t = λ^{−1}log(1/ε) + O(1), if the growing component has the correct sign. This needs the linear theory of route 1. The rate at which the ratio reaches 1 is not given by the criterion.
- The scale-critical criterion of An–Lim, Theorem 1.2 (ratio above 9d/2), needs flat data on the inner ingoing cone. It does not apply here. The vacuum criteria of An–Luk also start from flat or controlled ingoing data. The result of Li–Zhu (arXiv:2505.20766) uses perturbations of limited regularity at the past cone. It does not cover s·h for smooth h.

## 6. Search for an interval of naked data

6.1 **Method** (`gap.py`). A naked datum in a simulation collapses to the grid scale. So an interval of naked data would appear as an interval of s in which every run is unresolved. A run counts as resolved if at least 20 cells lie between the center and the maximum of μ, on every cone with max μ > 0.3. gap = (s_B − s_R)/s_R, where s_R and s_B are the last resolved dispersing run and the first resolved collapsing run.
- Codes: `dn` (scheme of review_scan/dn.py) and `ev` (scheme of scan/ev.py, central time, adaptive steps). 48 lines: 11 of PAIRING.md, 30 random, 5 profiles abs(1−r²)^p, 2 logarithmic profiles. Uniform grids.

6.2 **Result.**

| cells | dn: median, max | ev: median, max |
|---|---|---|
| 500 | 1.6e−5, 4e−2 (43 lines) | 9.9e−6, 4e−2 (43 lines) |
| 1000 | 7.1e−7, 2e−2 (45) | 4.8e−7, 1.1e−4 (45) |
| 2000 | 4.2e−8, 5e−3 (45) | 3.0e−8, 3.6e−5 (45) |

| line | dn 500, 1000, 2000, 4000 | ev 500, 1000, 2000 |
|---|---|---|
| control | 3.3e−6, 7.9e−8, 4.0e−9, 2.5e−10 | 3.0e−6, 7.9e−8, 4.5e−9 |
| rand3 | 1.2e−6, 2.6e−8, 1.4e−9, 8.8e−11 | 1.2e−6, 2.4e−8, 1.1e−9 |
| ker | 2.0e−2, 2.0e−2, 5.0e−3, 5.0e−4 | 2.7e−4, 8.9e−5, 3.6e−5 |
| rnd9 | 3.2e−4, 7.9e−4, 2.0e−4, not run | 6.3e−5, 2.2e−5, 1.1e−5 |

- The run dn at 4000 cells was stopped after 18 lines.
- With ev, the gap decreases from 1000 to 2000 cells on all 45 resolved lines.

- 6.2.1 The median factor of the decrease per doubling is about 22 (ev, 1000 to 2000). Critical scaling predicts N^{−λ/(1−⟨a⟩)} = N^{−4.36}, a factor 20.5. This agreement supports one threshold point with the known growing mode.
- 6.2.2 On about ten lines the gap falls slowly (ker, rnd9, rnd14, rand1, and the profiles with p ≥ 0.8), and for `dn` on some of them it does not fall at some steps. Cause (`diag.py`): the fixed step of `dn` jumps over the formation of a small horizon, and the run stops with an overflow, although 20 to 100 cells are resolved. These are not naked candidates. The adaptive code has gaps below 4e−5 there. They decrease by a factor 2 to 4 per doubling. On four of these lines the size of the first trapped region also falls with s − s* down to the grid scale.
- 6.2.3 Three lines are not resolved: the two logarithmic profiles and p = 0.3 (dn gap 1.6e−2 at 2000 cells). Their thresholds in the two codes differ by 3 to 11 % on uniform grids. They give no information.
- 6.2.4 **No candidate for an interval was found.** An interval shorter than the listed gaps is not excluded. Lines with weak blueshift (3.4.4) are the critical ones, and I did not find such smooth data.

6.3 **What is still missing for "N is nowhere dense".** Exactly these three items:
- 6.3.1 A proof of (E) or (C) at fixed labels. The numerical margin in (E) tends to 0 only for K → 0.
- 6.3.2 The extension theorem (X), now in preprints.
- 6.3.3 For naked points with K(y,V) ≤ log 1/(V−y) + C: proof that κ(y,V)(V−y) is unbounded. For smooth self-similar or echoing interiors with ⟨a⟩ ≤ 1/2 this is the statement "the amplitude direction excites a mode that grows faster than 1−⟨a⟩". It is false for general matter, by 3.4.5. So here the scalar field equation must be used.

# Part 2. No symmetry

## 7. Formulation

7.1 **Setting.** Let C₀ be the outgoing cone from a vertex o, with generators labeled by ω ∈ S², affine parameter v, normalized by a unit vector at o. Let ξ(v,ω) be the outgoing shear in a frame that is parallel along each generator, and let T_vv = ψ² for a scalar field. ξ and ψ are free data, and they form a linear space. (The conformal metric follows from ξ by a linear ODE along each generator.) q = ½trχ satisfies
 (7.1) q′ = −q² − e, e = ½abs(ξ)² + 4πT_vv ≥ 0, q ~ 1/v at o.
 Here e is quadratic in the data, the analog of θ².

7.2 **Theorem 6 [PROVED].** For every (v,ω) before the first focal point, q(v,ω) is a concave function of (ξ,ψ). So log of the area element is concave, and the set of data with trχ > 0 on all of C₀ up to v is convex.
- Proof. Let q₀, q₁ be solutions for two data and q̄ their mean with weights 1−t, t. Then q̄′ ≤ −q̄² − e_t, since −x² is concave and e is convex. The solution q_t for the mixed data satisfies (7.1) with e_t. So (q_t−q̄)′ ≥ −(q_t+q̄)(q_t−q̄), and q_t − q̄ → 0 at the vertex. So q_t ≥ q̄. ∎
- This replaces the average-of-exponentials argument of PAIRING.md 9.1, which holds in the area gauge. The gauge here is affine. Both are exact on the first cone.
- It holds on every outgoing cone from a vertex, but in terms of the shear on **that** cone. The shear on a later cone is a nonlinear function of the data.

7.3 **Second order at Minkowski space [FORMAL].** On a later vertex cone, the shear is linear in the data at first order. So at second order q = 1/v − v^{−2}∫₀^v w²e₂dw, with e₂ ≥ 0 a quadratic form in the data. So the second variation of q is ≤ 0 on every vertex cone. This is the analog of K₂ ≥ 0. It needs a rule that identifies vertices and directions between solutions (for example, a geodesic with a parallel frame and equal proper time). It says nothing about a neighborhood of 0 in which cubic terms are controlled in the same norm.

7.4 **Candidate statements.**
- (S1) The set of data without a trapped surface up to a given cone u = u₁ is convex. **REFUTED**, Section 8.
- (S2) The set of data that stay regular up to a given point, or disperse, is convex. REFUTED for plane waves (Section 9) and, numerically, for rotating fluids (10.1). For asymptotically flat vacuum data: open.
- (S3) In double null gauge, the set of data with trχ > 0 at **every point** of the region is convex. True on the first cone (7.2) and in the short-pulse limit (8.5). In general: CONJECTURE with weak support. It depends on the gauge.

## 8. Trapped surfaces: (S1) is false

8.1 **Null dust shells [exact model; CITED: Penrose; Gibbons; Pelath–Tod–Wald, gr-qc/9805051].** A shell with energy m(ω) per solid angle collapses on the past light cone of a point in Minkowski space. The inside is flat. A section r = R(ω) of the cone is trapped just outside the shell if and only if
 (8.1) R − ΔR + abs(∇R)²/R < ½M(ω), M = 16πm.
- Proof. In flat space the section has metric R²γ, so its curvature is R^{−2}(1−Δlog R), and the outgoing expansion is (2/R)(1−Δlog R). The shell subtracts M/R². ∎ For constant R this is R < 2·(total energy).
- *Vacuum.* Klainerman–Luk–Rodnianski, arXiv:1302.5951, Theorem 5, inequality (20) [read], have the same inequality with M(ω) = ∫₀^δ abs(χ̂₀)²du′ and error terms O(δ₀). There M is quadratic in the free shear.

8.2 **Definition.** T_b = set of M ≥ 0 for which (8.1) has a smooth solution with R ≥ b. "R ≥ b" says that the surface lies before the cone u = −b.

8.3 **Theorem 7 [PROVED].**
- 8.3.1 T_b is **convex** in M. So the trapped side is convex, not the untrapped one.
- 8.3.2 The set {a : a² ∉ T_b} of amplitudes without a trapped section is **not convex**, and neither is {M ≥ 0 : M ∉ T_b}.
- Proof of 8.3.1. P(R) = R − ΔR + abs(∇R)²/R is convex in R > 0, since abs(p)²/R is jointly convex. If P(R_i) < M_i/2, the mean of the R_i works for the mean of the M_i. ∎
- Proof of 8.3.2. Let a = A on a cap of angular radius ε and 0 outside. Put n = 1/sin²(ε/2), so the cap is the fraction 1/n of the sphere.
 *Step 1: lower bound for A.* Suppose R ≥ b solves (8.1) with M = a². Average R over rotations about the axis. By convexity of P the average is also a solution. Let w = log R and let θ′ be the angle from the antipode. Outside the cap Δw > 1, so w′ > tan(θ′/2) and w > log b − 2log cos(θ′/2). At the edge: R > bn and w′ > cot(ε/2).
 Inside the cap, g = −w + w(edge) satisfies Δg < Λe^g, g = 0 at the edge, and outward derivative above cot(ε/2), with Λ < A²/(2bn). In the coordinate x = tan(θ/2), the flat Laplacian satisfies Δ₀g < 4Λe^g. Let G solve Δ₀G = 4Λe^G with G = 0 at the edge x₀ = tan(ε/2). By the maximum principle g ≥ G, so the outward derivative of G is at least that of g. (G exists for every Λ.) Explicitly, x₀G′(x₀) = 4α/(1−α) with 4Λx₀² = 8α/(1−α)². So α/(1−α) ≥ k := (n−1)/(2n), and Λx₀² ≥ 2k(1+k). With x₀^{−2} = n−1 this gives
 (8.2) A² ≥ b(n−1)²(3n−1)/n.
 *Step 2: mean.* The mean of a over all rotations of the cap is the constant A/n. A constant amplitude c is in T_b if and only if c² > 2b. So the mean is trapped if A² > 2bn². For n ≥ 7, the right side of (8.2) is larger than 2bn². Choose A between the two values. Then every rotated cap datum has no trapped section with R ≥ b, and the mean has one. T_b is open, so a finite convex combination and smooth amplitudes also work. If all midpoints of the untrapped set were untrapped, iteration and openness of T_b would exclude this. So two data exist with a trapped midpoint. For M in place of a², the mean is A²/n, which is even larger. ∎
- Numerical value of the exact bound (`cap.py`): the threshold of A²/(2bn²) is 1.367 at n = 2, 1.469 at n = 7 (proved: 1.050), and it tends to 3/2. So two opposite hemispheres are already a counterexample: each has no trapped section, and their midpoint has one.

8.4 **Transfer to vacuum [FORMAL].** Take shears χ̂ = a(ω)·f(u′)·(fixed tensor), with two time intervals, so that the zeros of the tensor on S² do not matter. The mean datum has a trapped surface by Theorem 5 of that paper. That the single data have none is known only for surfaces in the last ingoing cone, to leading order. A complete proof must exclude other surfaces.

8.5 **What stays convex.** At leading order, trχ(u,δ,ω) = 2/r − M(ω)/r². So {trχ > 0 at every ω} = {M(ω) < 2r for all ω} is convex. {no sphere S_{u,δ} is trapped} = {min_ω M ≤ 2r} is a union of convex sets, and it is not convex. The change from "at some ω" to "at every ω" is the difference between trapped and not. In spherical symmetry the two agree. **This is the first thing that breaks.**

8.6 **Limits of this example.** The cutoff R ≥ b is given in one frame. A trapped surface in a cap datum is a boosted sphere. So Theorem 7 refutes (S1) as stated, "up to a given cone". For b → 0, every nonzero M is in T_b (as in Theorem 3 of that paper), and the example disappears. So it does not refute convexity of the dispersing set.

## 9. Colliding plane waves: regularity up to a point is not convex

9.1 **Exact reduction [standard; derived from Raychaudhuri].** One polarized wave has ψ″ = −h²ψ, ψ(0) = 1, ψ′(0) = 0, with free data h (half the derivative of the polarization function), and area element ψ². For a collision of two waves the area element is ψ₁(u)² + ψ₂(v)² − 1, because its mixed derivative is zero (Szekeres). The interaction region ends where it is zero. The end is a curvature singularity in general [search summary, not read].

9.2 **Theorem 8 [PROVED].** The set of pairs (h₁,h₂) for which the area element is positive for all u ≤ 1, v ≤ 1 is not convex.
- Proof. Let h² consist of two impulses (smoothed), 0.9 at time 0 and B/0.1 at time 0.9, B = 0.1/0.19. Then ψ(1) = 1 − 0.9 − B(1 − 0.81) = 0. For h/2 the impulses are divided by 4, and ψ(1) = 0.775 − (B/4)(0.7975) = 0.670. Take the data (ηh,0) and (0,ηh), η < 1 close to 1. Each is a single wave without focusing up to 1, so it is regular. Their midpoint is (ηh/2, ηh/2), with 2ψ(1)² − 1 = 2(0.449) − 1 = −0.102 < 0. ∎
- For constant h the condition is abs(h₁) + abs(h₂) < π/2, and that set is convex. So simple families do not show the failure. A random search found the first counterexample (`plane.py`: smallest threshold factor 0.983).
- −log ψ and −ψ′/ψ are convex in h (Theorem 6). arccos ψ is not. So the functional on one cone is convex, and the **sum of two waves** breaks the convexity of the regular set.
- Limits: plane symmetry, not asymptotically flat. Planes in the interaction region are trapped at once. So this is a statement about the time of the singularity.

## 10. Other models and what breaks

10.1 **Rotation.** Baumgarte–Gundlach, arXiv:1603.04373 [read: (6) to (8) and Figure 1]: for a radiation fluid with density amplitude η and rotation Ω, the threshold is η_* = 1.0184 + 0.36Ω². Take (η,±Ω) with η = 1.03 and Ω = 0.25. The threshold is 1.041, so both disperse. The midpoint has density 1.03 and momentum 0, and it collapses. The momentum density is linear in Ω (their (7), up to the conformal factor). So **the dispersing set is not convex for this fluid.** NUMERICAL, CITED, up to the factor in the constraints.
- *Test for fields.* In a two-parameter family that is even in Ω, convexity of dispersal needs ∂²η_*/∂Ω² ≤ 0. For a wave field the second component adds energy of order Ω². The angular momentum enters the balance as J² ~ η²Ω², which has the same order. So the sign is not determined by a simple argument. I found no published value for vacuum or a scalar field. This is the cheapest decisive test.

10.2 **Cylindrical waves (Einstein–Rosen) [PROVED, from the standard form].** ψ solves a linear wave equation, and γ = ∫₀^r r′(ψ_t²+ψ_r²)dr′. So the metric function γ(t,r) is exactly a positive quadratic form in the data, at every point. It is convex. But no cylinder is ever trapped, since the area gradient is spacelike. So the no-trapped set is everything, and the statement is empty.

10.3 **Vaidya with angular dependence.** An exact solution with general angular dependence is not known to me. The shell of 8.1 is the exact substitute. The functional is linear in m and not quadratic. The untrapped set is not convex.

10.4 **Robinson–Trautman.** The data are one conformal factor on a sphere, and the outgoing expansion of the shear-free congruence is fixed by the coordinate r. There is no dispersing regime near Minkowski space in the regular class. So the model does not test the statement. From memory, UNVERIFIED.

10.5 **Short pulses.** In Christodoulou's class and in An–Luk type results, the sufficient condition is a lower bound of M(ω) = ∫abs(χ̂₀)² for every ω, or near one ω. The condition "M(ω) ≤ c" is a sublevel set of a convex functional for each ω. The full criterion takes a minimum over ω, or an optimum over sections (8.1). So the answer to the question is: yes per generator, no for surfaces.

10.6 **List of what breaks.**

| item | effect |
|---|---|
| All directions are needed for a trapped surface | (S1) fails (8.3, 8.5) |
| Two transverse waves | regular set not convex (9.2) |
| Angular momentum | dispersing set not convex for a fluid (10.1); unknown for vacuum |
| Shear and expansion | no failure on one cone (7.2); on later cones the shear is a nonlinear function of the data |
| Same ray in two solutions | no canonical choice. In spherical symmetry the label is the initial radius. Without symmetry the generators move by lapse and shift, and the statement depends on a rule for the vertex, the frame, and the angle |
| Caustics | after the first focal point the cone is not smooth, and q → −∞ without strong field. (S3) then fails to describe collapse |

## 11. What such a convexity would give for weak censorship

11.1 It would give one end point of dispersal on each line through 0, and the transversality of Theorem 4, which uses only functional analysis.
11.2 It would not give a trapped surface above the end point. Theorem 1 uses a scalar F with two properties: F = 0 means trapped, and F → 0 at the singular point. Without symmetry no such scalar is known, since one zero of trχ is not a trapped surface (8.5).
11.3 A trapped surface is also not sufficient. Completeness of null infinity from a trapped surface is not known without symmetry [CITED through LIT.md 154].
11.4 No extension theorem of type (X) is known to me.

11.5 **Probabilities (my judgment; Part 2 is revised in 15.7).**
- (S1) true in the stated form: below 1 % (exact shell counterexample; the vacuum transfer is formal).
- (S3), in some fixed gauge up to the first caustic: 15 %. Useful for censorship: 3 %.
- The dispersing set of asymptotically flat vacuum data is convex: 5 %. True and useful for weak censorship without symmetry: below 2 %.
- In spherical symmetry, for C¹ data at fixed labels: (E) 85 %, concavity up to the trapped sphere 70 %.
- Recommendation: do not continue Part 2 as a route. Use 10.1 only as a cheap test. Continue 6.3.1 and 6.3.3.

## 12. Literature (short check: seven web searches; pages opened are named)

- 12.1 Read in part: arXiv:2005.04090 (Theorems 1.1, 1.2), arXiv:1302.5951 (Theorems 1 to 5), arXiv:1603.04373 (data and threshold fit), arXiv:2505.20766 (Section 1), gr-qc/9805051 (introduction), the 1999 paper (Theorem* and (2.10)).
- 12.2 One search for convexity of the set of data without trapped surfaces, or of the dispersing set, found no such statement. Closest: Luk–Moschidis, arXiv:2204.09855 [search summary], smallness in a critical norm excludes trapped surfaces. No novelty is claimed.
- 12.3 The convexity of the operator P(R) in 8.3.1 may be known. I did not search for it.

## 13. Not checked

- 13.1 No second reader. Read first: 3.3, 3.5, 4.1, and Step 1 of 8.3.2.
- 13.2 The proof of (X). It is used at the last ray for C^k data.
- 13.3 The measurability of N^> is used in 3.5. N^> is defined by continuous functions on sets that are countable unions and intersections of open and closed sets.
- 13.4 Machine load was high, so 3.7 has all lines at 300 rays only, and refinement on 10 lines. (E) and concavity were not searched adversarially at fixed labels. Only fixed lines and two directions were used.
- 13.5 The formal transfer in 8.4 and the constraint factor in 10.1.
- 13.6 The statement "h excites the largest mode" for the two echoing solutions in 3.4.2. ECHOING2.md 6.1 supports it for the first.

## 14. Files (`sharp/`, run inside with `../pairing/.venv/bin/python`, NUMBA_CACHE_DIR = `sharp/cache`)

gap.py, gap.csv, summ.py, summ.log, diag.py (Section 6); labels.py, labels.csv, fss.py, fss.log, lsum.py, ker.py, ker2.py (3.7); growth.py (4.4); crit.py, crit.log, kfam.py (5.2); cap.py (8.3); plane.py (Section 9); two_level.py, twofield.py, twofield.log (Section 15).

## 15. Weaker notions (added after a follow-up question)

15.1 **Results.** "Trapped side" = data that form a trapped surface up to the given cone. "Field" = shear and matter amplitude. "Energy variable" = E(v,ω) = abs(ξ)² + 8πT_vv = 2e, the square of the field per generator.

| notion | shells / short-pulse leading order | first cone of a vertex | colliding plane waves (regular up to a point) | spherical scalar field | rotating fluid |
|---|---|---|---|---|---|
| star-shaped about 0 (one threshold per ray) | PROVED | PROVED | PROVED | PROVED UNDER (E), at fixed cones | consistent with the published fit |
| untrapped side convex, field | REFUTED (8.3) | PROVED (7.2) | REFUTED (9.2) | supported, open | REFUTED numerically (10.1) |
| trapped side convex, field | REFUTED (15.3.1) | REFUTED | REFUTED | REFUTED | not tested |
| untrapped side convex, energy variable | REFUTED (8.3) | PROVED | REFUTED (15.4.3) | first cone only | not applicable |
| trapped side convex, energy variable | **PROVED** (8.3.1) | REFUTED (15.3.3) | REFUTED | REFUTED on the first cone | not applicable |

So star-shapedness is the only notion here that no example refutes. For general vacuum data it is OPEN.

15.2 **Star-shapedness.**
- 15.2.1 *Meaning of s·d.* On a characteristic cone the free data are unconstrained: the constraints are ODEs along the generators. So scaling is well defined after two choices: the affine parameter (normalized at the vertex or first sphere), and the variable that is scaled. The other initial cone must be flat, or its data must be scaled too. The solution must stay before the first focal point of the initial cone. On spacelike data the constraints are nonlinear. There s·d has a meaning only through a chosen parametrization, for example the conformal method.
- 15.2.2 *Two choices of variable give the same sign [PROVED].* (i) Shear in a parallel frame: e → s²e. (ii) Seed: conformal metric exp(sH), H symmetric and traceless. In the hyperbolic plane of such metrics, with polar coordinates (ρ,θ), the squared speed is s²ρ′² + sinh²(sρ)θ′². It is nondecreasing in s. So in both cases e(v,ω;s) is nondecreasing at every point.
- 15.2.3 *First cone [PROVED].* By comparison in (7.1), q decreases when e increases. So each inequality trχ > 0 holds for all smaller s.
- 15.2.4 *Shells [PROVED].* If R solves (8.1) for M, it solves it for every M′ ≥ M. So the untrapped set is star-shaped, and also closed under any pointwise decrease of M. If M is not identically zero, each ray has exactly one threshold: choose w with Δw > 1 where M is small, and then s large.
- 15.2.5 *Vacuum short pulses.* The same holds for (8.1) with M = ∫abs(χ̂₀)². The error terms O(δ₀) are not monotone in s, so the exact statement is FORMAL.
- 15.2.6 *Colliding plane waves [PROVED].* By Sturm comparison ψ_i decreases when h_i² increases. So ψ₁² + ψ₂² − 1 decreases in s, and the singularity comes earlier. The counterexample 9.2 to convexity is therefore not one to star-shapedness.
- 15.2.7 *Spherical scalar field.* On a cone y before the first singular ray, (E) says exactly that a trapped sphere at s stays when s increases. This does not include s beyond the value where ray y becomes singular (3.3), so it is not a statement for all s.
- 15.2.8 *Rotating fluid.* The data are density ρ_n and momentum density S proportional to Ωρ_n [read: (6), (7) of arXiv:1603.04373]. Linear scaling changes η and keeps Ω (up to the conformal factor). The fit gives one threshold η_*(Ω) on each such ray, for Ω ≤ 0.3.
- 15.2.9 *Rotation in vacuum [FORMAL].* Mass and angular momentum both scale as s² for small s. So J/M² scales as s^{−2}: rotation becomes less important as s grows. This favors star-shapedness and explains why rotation breaks convexity first.

15.3 **Convexity of the trapped side.**
- 15.3.1 *In the field: REFUTED for every field model [PROVED].* In every example here the outcome is the same for h and −h: the scalar field has the symmetry φ → −φ, and the shell, first-cone, and plane-wave conditions contain only squares. So h and −h are both trapped, and the midpoint 0 is not. For general vacuum data this symmetry is not exact.
- 15.3.2 *With a fixed sign it still fails* [NUMERICAL, `two_level.py`]. Shell amplitude A on a cap, o ≥ 0 outside. The threshold curve A_c(o) is strictly concave for cap fractions 1/2, 1/4, and 1/7, so there the trapped side is not convex. For fractions 1/20 and 1/100 the curve has both curvatures. So neither side is convex.
- 15.3.3 *In the energy variable, along one generator: REFUTED [PROVED].* This includes spherical symmetry. On the first cone take impulses e = κδ(v−v_i). One impulse with κ_i = 1/v_i gives trχ = 0. The mean of two such data (v₁ < v₂) gives ψ′ = (v₂−v₁)/(4v₂) > 0. So with slightly larger κ_i both data are trapped and the mean is not.
- 15.3.4 *Is there a contradiction with spherical symmetry?* No. Both sides are convex only if the boundary is a hyperplane. In the spherical field variable this is impossible, since D contains a ball around 0 and D = −D. In the shell model with constant M both sides are half-lines, so the two pictures agree there.
- 15.3.5 **Structure.** In the energy variable the curvature of the boundary has opposite signs in the two directions. Distribution along v: the untrapped side is convex. Distribution over ω: the trapped side is convex. So no sign holds for general data.

15.4 **Change of variables.**
- 15.4.1 **Shell functional [PROVED].** N_b(M) = sup over R ≥ b of min_ω M/(2P(R)), P(R) = R − ΔR + abs(∇R)²/R. Then T_b = {N_b > 1}. N_b is monotone in M, homogeneous of degree 1, and concave. Also
 (15.1) min_ω M/(2b) ≤ N_b(M) ≤ mean_ω M/(2b).
 Proof. T_b is convex and closed under scaling up, so N_b is superadditive. The lower bound uses R = b. For the upper bound divide (8.1) by R and integrate over the sphere: 4π < ∫M/(2R) ≤ ∫M/(2b). ∎
- So the boundary is a level set of a function that is monotone along rays. But its **super**level sets are convex, and not its sublevel sets as asked. The lower bound is the uniform criterion of Christodoulou, and the upper bound says that small total energy excludes a trapped section.
- 15.4.2 *The energy variable does not determine the outcome in the wave regime* [NUMERICAL, `twofield.py`]. Two spherical data with the same θ² on the first cone, and with opposite relative sign of the two parts, have thresholds 1.0975 and 0.9636 (800 cells; 1.0976 and 0.9637 at 400). So a functional of E alone cannot describe dispersal. It works only for one focusing pass, as in short pulses.
- 15.4.3 *Plane waves in E:* the regular set is not convex. With the data of 9.2, half of each impulse gives ψ(1) = 0.393, and 2(0.393)² < 1. For a **single** wave the unfocused set is convex in E, since it is the set where ∫(f′² − ef²) > 0 for all test functions f with f(1) = 0. PROVED.
- 15.4.4 *Modulo rotations.* The quotient has no linear structure, so midpoints need a rule. Rule: align the data first. Then the caps of Theorem 7 no longer give a counterexample. But the aligned family of 15.3.2 does: in (o²,A²) the threshold curve is strictly convex for all six fractions tested, so aligned untrapped data have trapped midpoints. In the field variable the same happens for small caps. REFUTED numerically.
- 15.4.5 *Boosts and supertranslations.* A change of the section or frame changes the cutoff b(ω). The cutoff is not invariant. Without a cutoff every nonzero M is trapped (8.6). So I found no invariant version in the shell model. For dispersal modulo these groups: OPEN, and no rule for midpoints is known to me.

15.5 **Extra test inside spherical symmetry.**
- *Two massless fields* (θ² → θ₁² + θ₂², `twofield.py`): 60 random pairs of critical data, three mixtures each. Smallest threshold factor 1.111 at 300 cells (convexity needs 1). One change of outcome on all 60 lines. At 600 cells: 1.111, and one change on all lines. So convexity survives a second massless field.
- *One massless and one massive field* [CITED: Kelson-Packer–Belz, arXiv:2108.06355, read in part]: data disperse with **both** amplitudes above their separate thresholds. With the symmetry ψ → −ψ of the massive field, the midpoint of (A,B) and (A,−B) is (A,0), and it collapses. **So the dispersing set is not convex there.** The massive field has T_uv ≠ 0. So convexity of dispersal is a special property of massless fields with T_uv = 0, and a proof must use this. These data do not refute star-shapedness.

15.6 **Convex results for nonconvex sets.** Two extensions work here.
- Theorem 1 uses only rays. So star-shapedness with the rate (E) replaces convexity. Theorems 3 to 5 need directions other than the ray. Theorem 4 holds if D is star-shaped about every point of a small ball around 0. That is weaker than convexity, and it is the natural target.
- Reason: the proof uses only segments from points near h* to that ball. For Theorem 3, (C) is needed only on lines that meet the ball.

15.7 **Revised probabilities (my judgment).**
- Star-shapedness of the untrapped set for vacuum characteristic data, in a fixed gauge and up to a given cone: 30 %. In the short-pulse regime with error terms: 75 %.
- Star-shapedness of the dispersing set for vacuum: 25 %. Convexity: 4 %.
- Some notion of this section is true and useful for weak censorship without symmetry: 4 % (before: below 2 %). The reason for the low value has not changed: one threshold per ray does not give a trapped surface just above it, and a trapped surface does not give a complete null infinity.
