# Direct search for smooth, exactly self-similar vacuum vertices (2026-12-30)

One author (AI), no second reader. Scripts, logs, and data: `vertex_search/`.
Labels: **PROVED** (argument here, not refereed); **SYMBOLIC**; **NUMERICAL** (resolution and residual given); **FORMAL**; **CITED**; **CONJECTURE**; **OPEN**.
[ST] = STRAIN_TRAP.md, [C] = CENTER.md, [Mod] = MODULI.md, [VV] = VACUUM_VERTEX.md, [Red] = FULL_WCC_REDUCTION.md, [Rep] = github.com/SRestia/strong-cosmic-censorship (public, read over the web).
O = vertex, N = past cone of O, K = homothety field (L_K g = 2g), sections of N = spacelike spheres in N.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **The three conditions (regular center, smooth N, no outer trapped section of N) do not exclude nonflat solutions.** Kasner (−1,2,2)/3 satisfies all three. An explicit invariant family of sections has outgoing expansion ≥ 0.1366 at every point | NUMERICAL, two independent codes, 64 to 512 points (Section 4) |
| 0.2 | The twisting family g_ε of [Rep] also satisfies them, checked at ε = 0.3 and 0.6 | NUMERICAL (4.2) |
| 0.3 | These solutions are **hidden**. Closed trapped spheres enclose O at every scale, just outside N | sign of the building blocks PROVED; closing the sphere NUMERICAL (Section 5) |
| 0.4 | **The twist window of [ST] 5.3 is empty.** For Y = f(θ)∂_φ, f not constant, no metric is C¹ up to N at a pole of N. This holds for every amplitude, so also for ε < 0.961. (Same theorem in [Rep], other derivation) | PROVED, SYMBOLIC (Section 6) |
| 0.5 | Search in the full axisymmetric class, with and without twist. From 1839 random seeds, 360 nonflat solutions were saved with residual < 3·10⁻³ at n = 8 or 10. **All but one have a second Killing field ∂_z to the accuracy of the run**: Kasner, g_ε, the untwisted solution g₂, and slowly converging approximations of the known untwisted family near g₂. The exception is flat space with a spike | NUMERICAL (Section 7) |
| 0.6 | No solution without ∂_z, no visible solution, and no smooth nonflat solution with pole rate κ > 1 was found. One unresolved run with κ > 1 is singular at the equator of N (7.6) | NUMERICAL. Not a proof of nonexistence |
| 0.7 | Kasner and g₂ have no smooth zero mode in the untwisted class. g_ε has exactly two in the twisting class: the change of ε, and K → K+α∂_φ | NUMERICAL (Section 3) |

**Outcome: (A), as numerical evidence.** Only hidden solutions exist in the part of the class that the search covers.

**Plain meaning.** We looked for a collapse of pure gravity that repeats itself, is smooth inside, and does not trap light on its past light cone. Such solutions exist, and the oldest one is the Kasner universe. But in every solution that we found, light is trapped directly outside the past light cone. So the point of collapse cannot be seen.

**Implication:** the test "no trapped section on N" does not separate visible from hidden vertices. The condition that decides is outside N. The search gives no candidate for a naked vacuum vertex. **Verdict: good for censorship, bad for any proof that uses N and the interior only.**

**Correction to earlier notes.** [C] 4.3 and [ST] 4.3 are correct that the outgoing expansion on the cut t = const of Kasner is −4/3 at the poles. This is a property of that cut. Other cuts of the same cone have positive expansion everywhere.

---

## 1. Formulation

1.1 *Coordinates.* K = ∂_s, g = e^{2s}G(y), y in the unit ball of ℝ³. G is a Lorentzian metric in (s,y) that does not depend on s. O is s → −∞. The line y = 0 is a central worldline, and a smooth G is regular there.
1.2 *Kasner* is a polynomial in this form:
 (1.1) G = −ds²+Σa_i²(dy_i+c_iy_ids)², c_i = 1−p_i.
Flat space is c_i = 1. Ric = 0 for c = (1/3,1/3,4/3): SYMBOLIC (`sym.py`). In the class (1.1) with c₁ = c₂, the only vacuum cases are c = (1,1,1), (1/3,1/3,4/3), and the flat case (1,1,0).
1.3 *Axisymmetry.* Kasner (−1,2,2)/3 is axisymmetric and twist-free about the axis of the negative exponent. General axisymmetric G: 10 functions of (z,ρ²), of which 7 are free of twist. Polynomials in (z,ρ²) with the correct tensor factors are regular at the axis and the center.
1.4 *Smoothness at N.* The boundary |y| = 1 must be spacelike: q = g⁻¹(dF,dF) < 0, F = (|y|²−1)/2. Then N is inside the ball, every causal curve toward O leaves the ball through |y| = 1, and **no boundary condition is needed**. The equation changes type at N. A solution with a logarithm or a noninteger power at N is not represented, and its polynomial approximations converge slowly.
1.5 *Exponents at N* ([Mod] (1.1), [BOTH_CONES.md] 2.1): regular branch, and |w|^{P}, P = (1−½j)/(1−κ_N), with a logarithm at integers. For K without drift, P = 1 and the coefficient of the logarithm is ½Δf. Smoothness means that this second branch is absent.
1.6 *Equations.* R_ab[g] = 0, all components, computed from (G,∂G,∂²G) without further reduction. Newton step: linearized Ricci, plus a de Donder condition on the step relative to the current metric. The de Donder operator on vector fields of weight 1 has a finite-dimensional cokernel (flat space: □u = 1/t gives t·log t). So affine sources (5, or 6 with twist) are free unknowns.
1.7 *Discretization.* Chebyshev products of total degree n in (z,ρ²), n = 6, 8, 10, 12, 14. This contains angular numbers up to l = n. Collocation with 3 more points in each direction, least squares, damped Gauss–Newton, Jacobian by complex step. **"Residual" = L² norm of the coordinate components of Ricci**, which are scale-free here. "Fine residual" = the same on a grid with 5 more points in each direction.

## 2. Count
2.1 The center leaves one electric and one magnetic constant for each (L,m), L ≥ 2 ([C] 2.2). In axisymmetry this is two functions of one variable, and one without twist. Absence of the second branch at N gives the same number of conditions. The formal index is 0 [FORMAL; also in [Rep]].
2.2 So the expected solution set is discrete, modulo gauge and modulo K → K+α∂_φ.
2.3 Index 0 does not imply isolation. The family g_ε is a curve.

## 3. Zero modes [NUMERICAL]
`kernel.py`, `kern2.py`: smallest values of q = |dRic h|/|h modulo Lie derivatives| over polynomial h.

| background, class | n | smallest q | smooth zero modes |
|---|---|---|---|
| flat, no twist | 4 to 12 | 10⁻¹², then 2.1 → 1.4 | 1: change of K by a boost |
| flat, twist | 4 to 12 | 10⁻¹³ (2 modes), then 1.5 → 1.1 | 2: boost and rotation in K |
| Kasner, no twist | 4 to 12 | 0.13, 0.11, 0.10, 0.08, 0.07 | **0.** The slow decrease belongs to a mode that is not smooth at N |
| Kasner, twist | 4 to 12 | 10⁻¹³ (2 modes), then 0.13 → 0.07 | 2: K+α∂_φ and ∂_ε |
| g_ε, ε ≈ 0.3 and 0.6 | 14 | 2·10⁻⁵, 2·10⁻⁴, then 2.1; 3·10⁻⁵, 5·10⁻⁴, then 1.3 | 2: the same |
| g₂, no twist | 8 to 14 | 0.04, 0.06, 0.10, 0.49 | **0** |
| g₂, twist | 12, 14 | 9·10⁻⁵, then 0.14 → 0.03, 0.28 | 1: K+α∂_φ. The second value decreases slowly, as for Kasner; not fully resolved |

So continuation from Kasner has one direction, and it leads to g_ε. These counts agree with [Rep].

## 4. The past cone: no outer trapped section

4.1 **Kasner (−1,2,2)/3.** N is ruled by exact null geodesics. Let (x₁,r₁) label a generator by its position at t = 1. Take the sections
 (4.1) t^{2/3}·(1+r₁²/6+0.3x₁²) = const.
They form an invariant family, and they are spacelike.

| points | min θ_out | max θ_out | max θ_in |
|---|---|---|---|
| 64 | 0.13676 | 0.4423 | −0.6186 |
| 128 | 0.13683 | 0.4430 | −0.6169 |
| 256 | 0.13667 | 0.4428 | −0.6164 |
| 512 | 0.13668 | 0.4430 | −0.6163 |

(`kas_simple.py`; normals with unit time part relative to the projection of ∂_t.) By [ST] Proposition 6 (ii), **no section of N is outer trapped**. After optimization over sections, θ_out lies between 0.56 and 0.66 with θ_in = −1 (`gjcone.py`, 31 to 61 points). So N is far from trapped. A third code (`coneN.py`, polynomial metric) also finds a section with positive expansion.

4.2 **g_ε** (`exact.py`, n = 14). Sections of the slice η²+0.3ρ² = const, then optimized. Both sides of the identity ∮(−κ̲)θ_L = 8π−2∮|ζ|² on the unoptimized section:

| ε | left | right | smallest θ_L after optimization | −κ̲ at the poles |
|---|---|---|---|---|
| 0 | 15.65982 | 15.65982 | 3.698 | 0.66667 |
| 0.3 | 15.50016 | 15.50019 | 3.623 | 0.66667 |
| 0.6 | 15.06936 | 15.06923 | 3.407 | 0.66667 |

(Area of the section 4.6 to 4.8, so for a flat cone θ_L would be about 5.4.) On the cut t = const of Kasner this code gives 14.00598 on both sides, against 14.002776 in [ST]. The difference comes from the polynomial representation of N on that cut; the exact-geodesic code of [ST] is more accurate.

4.3 **g₂ is not decided.** Its N has only finite regularity at the poles ([Rep]: C^{3,α}). The optimization over sections did not converge there.

4.4 **Other Kasner exponents [FORMAL].** All have an analytic metric and a regular center. The shape of N contains the powers u², (1+u)², (1+1/u)² of the coordinates near its axes ([VV] 3.2), u ≥ 1. If their coefficients are not zero, a smooth surface needs even integers. (1+1/u)² = 4 gives u = 1. (1+1/u)² = 2 gives u = 1+√2, where u² = 3+2√2 is not an integer. So only (−1,2,2)/3 has a smooth surface N. All of them are hidden by [VV] Proposition 3.

## 5. The exterior: trapped spheres

5.1 *Known families* (closed forms from [Rep]). With u = η−ρ, v = η+ρ, S = u^j+v^j, a = −√(2−1/j):
 g_j = S^{2a}dz²+S^{−2a}[(v^{2j}−u^{2j})²dφ²−j²2^{2/j}S^{2a²}du dv], g₁ = Kasner;
 g_ε = 𝒢(−dη²+dρ²)+(ℋ/𝒢)(dz+A dφ)²+(ρ²η²𝒢/ℋ)dφ², 𝒢 = η⁴+ε²ρ⁴, ℋ = η²+ε²ρ², A = ερ²η²(ρ²−η²)/ℋ.
Collapse is η → 0. The equator of N is u = 0. W = area density of the orbits of (∂_z,∂_φ): W = v^{2j}−u^{2j} for g_j, and W = ρη for g_ε.

5.2 **Cylinders [PROVED].** Outside the equator u < 0. There W_η−W_ρ = 4j|u|^{2j−1} > 0 (g_j), and 1/η−1/ρ > 0 for log W (g_ε). So both future expansions of each cylinder ρ = const are negative.
**Disks z = const [PROVED for g_j].** Their contraction rate is (a²−2a)S_η/S+W_η/W > 0 for 0 ≤ ρ < ∞, η > 0. For g_ε it was only evaluated.

5.3 **Closed spheres [NUMERICAL, ordinary differential equation].** Join a top and a bottom to a cylinder by a surface of revolution in the slice η = 1. The angle α(ρ) of its normal increases from 0 to π/2. Both expansions are negative if
 W_ρ/W·sin α+α′cos α < W_η/W·sin²α+(disk rate)·cos²α.
`hidden.py` integrates such an α. It reaches π/2 at ρ₁ = 1.48 (Kasner), 1.42 (g₂), 1.36 (g₃), decreasing to 1.29 (g₈); and at 1.49 to 2.65 for ε = 0.1 to 20. The equator of N is at ρ = 1. The height of the cylinder is free, so the sphere encloses the past of O. The homothety gives such a sphere at every scale. By [Red] Proposition 3.2, O is not visible from a regular part of null infinity.
- This includes the solutions g_ε and g_j with even j, whose exterior does not end at a curvature singularity but at a smooth Killing horizon. They also are not visible in the sense of weak censorship.

5.4 **The mechanism in this class.** Smoothness at u = 0 forces W = v^m−u^m with an integer m, and m = 1 gives only flat space (CITED, [Rep]; the scan for the case with twist there is numerical). For even m ≥ 2, W_u vanishes on N and is then negative toward the future outside. So orbits of the two symmetries stop to grow exactly at N and are trapped outside. **The past cone is at the limit in the direction of the equator, and trapping starts there.** Without ∂_z I have no quantity that replaces W. I did not find an inequality.

## 6. Data with rotation only: excluded

> **Proposition 1 [PROVED; SYMBOLIC, `pole.py`, `rot.py`].** *Let g be homothetic, axisymmetric, vacuum, and C¹ up to N, with N regular and Y = f(θ)∂_φ. Then f is constant, N is shear-free, and P is flat if N satisfies the hypotheses of [VV] Corollary 1.*

*Proof.* Use g = e^{2s}[2ds dv+H ds²+2X_A ds dx^A+γ_AB dx^A dx^B], N = {v = 0}, γ₀ = dθ²+r(θ)²dφ², γ₁ = ∂_vγ. The Ricci components tangent to N contain no second transversal derivatives (checked with general second-order terms). With h = Y^θ = 0 they are algebraic in γ₁. Elimination gives two trace-free equations for w = f′ and the trace-free part (t,u) of γ₁, t = ½(γ₁^{θθ}−γ₁^{φφ}), u = γ₁^{θφ}, both in the unit frame:
 (6.1) 4r²w″+12rr′w′+12(rr″−r′²)w+r²w(16t−8a+4ruw)+(cubic terms in w, w′, w″) = 0,
 (6.2) 64r u w = 16r²t w²+24r²ww″+20r²w′²+80rr′ww′+40rr″w²−36r′²w²+(quartic terms).
At the pole r ~ θ, and (6.1) has the exponents 1 and −3. So w = Aθ+o(θ). Then (6.2) gives 64Aθ²u = (20+80−36)A²θ²+o(θ²), that is u = A at the pole. A continuous trace-free tensor that is axisymmetric vanishes at the pole. So A = 0. Then w = 0 near the pole by uniqueness for (6.1), and everywhere, since r > 0 between the poles. ∎

- For f = ε cos θ on the round sphere, equations (6.1), (6.2), and the trace equation give t = 3/2 and u = −ε at the pole, for every ε ≠ 0. The trace part reproduces formula (5.5) of [ST] exactly.
- The same theorem is in [Rep] (R2, file 己7), with regularity C^{1,s}. The derivation here is independent (other gauge, other elimination).
- **Consequence:** the "window" ε < 0.961 of [ST] contains no solution that is C¹ at N. The rough solutions of Rodnianski and Shlapentokh-Rothman are not affected, since their Y is not of this pure form.
- *General Y* = h∂_θ+f∂_φ with h ~ mθ, m ≠ 0 (`pole2.py`): the expansion at the pole can be solved. The trace a₀ = ½θ_L at the pole follows from the data for m ≠ 1/3. At m = 1/3, the value for Kasner and g_ε, it is a free constant. So the pole alone gives no further exclusion.

## 7. Search

7.1 **Seeds.**
- *Type 1* (`search.py`): the form (1.1) with random rates c ∈ [0.2,2.2] plus random polynomials.
- *Type 2* (`searchB.py`): curved slices, random weights of η,ρ,z, and metric functions exp(random polynomials in ρ²,z), so no ∂_z. Amplitude 0.1 to 0.6 in the exponents. For half of the seeds, a lower bound on the curvature is imposed first and then released.
- *Type 3* (`kap.py`): the rates κ_N, κ_S of N at the poles (∇_KK = κK) are prescribed. Flat space needs κ_N+κ_S = 2.
Cone data of the type "twist only" were not used, by Section 6. Cone data with h ≠ 0 are free in all runs: the solver does not fix (γ,Y).

7.2 **Positive controls** (`control.log`). From exact Kasner, g_ε, g₂ plus noise the solver returns to the known solutions. Random seeds also find each of the three families without input. g_j for j ≥ 3 was never found. The test showed no suitable ellipsoid for g₃ in these coordinates, so **the search does not see g₃ or solutions of similar shape.**

7.3 **Results of the random searches** (residual at n = 8 or 10 below 3·10⁻³):

| batch | seeds | flat | Kasner | g_ε | g₂ | flagged, then refined | not converged at n = 6, or no seed |
|---|---|---|---|---|---|---|---|
| type 1, no twist (`pilot0`, `A0`) | 181 | 152 | 15 | – | 0 | 0 | 14 |
| type 1, twist (`pilot1`, `A1`) | 454 | 403 | 34 | 0 | 0 | 0 | 17 |
| type 1 with curvature bound, no twist (`P0`) | 78 | 47 | 8 | – | 0 | 3, not refined | 20 |
| type 2, no twist (`B0`) | 350 | 217 | 70 | – | 24 | 7 | 32 |
| type 2, twist (`B1`) | 776 | 445 | 143 | 35 | 41 | 28 | 84 |
| **sum** | **1839** | **1264** | **270** | **35** | **65** | **38** | **167** |

7.4 **Identification** (`ident.py`). A Killing field with [K,∂_z] = −c∂_z needs c = 2−κ. For each solution I computed the smallest value of |L_Vg|/|V| over polynomial fields V = e^{−cs}v(y) ("Killing defect"), and compared the curvature on the axis with the formula of [Rep] for metrics with ∂_z, max|Ψ₂g(K,K)|cos(phase) = ½(1−κ)(2−κ).

| residual | solutions | median Killing defect | next singular value, smallest | formula: median and largest error |
|---|---|---|---|---|
| < 10⁻⁵ | 31 | 3·10⁻⁵ | 1.0 | 10⁻¹¹, 1.0·10⁻⁵ |
| 10⁻⁵ to 10⁻⁴ | 148 | 2·10⁻⁴ | 0.7 | 2·10⁻⁸, 3.0·10⁻⁵ |
| 10⁻⁴ to 10⁻³ | 143 | 2·10⁻³ | 0.7 | 2·10⁻⁵, 3·10⁻⁴ |
| 10⁻³ to 10⁻² | 38 | 1·10⁻² | 0.9 | 10⁻⁴, 8·10⁻⁴ |

The defect goes to zero with the residual. κ is 2/3 (275 solutions: Kasner and g_ε) or between 0.62 and 0.65 (84 solutions). One entry near κ = 1 is flat space with an unresolved spike.
- **The group 0.62 to 0.65.** The value of g₂ is 0.62020. Between them lies the known untwisted family with ∂_z and a general exponent, which is not smooth at N ([Rep]; the self-similar cylindrical solutions of Harada–Nakao–Nolan are of this type). With increasing n these solutions move along this family toward g₂, and their residuals decrease only algebraically. Example (seed B0/113, n = 8 to 14): residual 1.4·10⁻³ → 9·10⁻⁵, axis curvature 0.2573 → 0.2598, g₂ has 0.2620.

7.5 **Flagged seeds** (`refine.py`, n up to 12 or 14): 35 runs. Kasner 2, the group above 13, g_ε 1, flat space 18, not converged 1. **None is a candidate.**
- Some of the "flat" runs keep a narrow curvature spike on the axis, inside N (`spikes.log`, n up to 16). There the scalar curvature is about 4·|tr Q²|^{1/2}, so the spike is not vacuum. For four of five checked seeds its height falls with n (example B1/383: 0.93, 0.20, 0.045 at n = 12, 14, 16). For B1/484 the height stays near 0.6 while the residual falls from 1.4·10⁻⁴ to 7·10⁻⁵. I read this as a singular worldline approximated by polynomials, not as a smooth solution [interpretation, not proved].
- B1/623 has the same type of spike and does not converge: residual 5·10⁻³ → 3·10⁻³ for n = 12 to 16.

7.6 **Prescribed pole rates** (n = 8, κ_N = κ_S, no twist, 228 runs):

| κ | runs | smallest residual | comment |
|---|---|---|---|
| 0.35–0.55 | 23 | 2·10⁻² | |
| 0.55–0.65 | 9 | 2·10⁻² | few runs. g₂ at 0.620 was missed |
| 0.65–0.75 | 19 | 2·10⁻³ | Kasner, and the nonsmooth family |
| 0.75–0.85 | 10 | 5·10⁻³ | nonsmooth family (formula fits to 10⁻³) |
| 0.85–0.95 | 10 | 2·10⁻² | |
| 0.95–1.05 | 18 | 4·10⁻⁴ | flat |
| 1.05–1.25 | 26 | 1.4·10⁻² | small curvature, no solution |
| 1.25–1.55 | 31 | 2.6·10⁻² | the same |

With twist and independent κ_N, κ_S in [0.35,1.9] (146 runs, `kn.log`), the three smallest residuals (1.3·10⁻⁴, 1.5·10⁻³, 3.7·10⁻³) have κ_N+κ_S = 1.99 to 2.00: flat space with a boost. All other runs stay above 10⁻².
**One run needed a separate check:** KN/137, κ = (1.457,1.820), curvature of order one, nearly type D. With fixed rates the residual at the nodes falls like 1.8·10⁻², 7.6·10⁻³, 3.4·10⁻³, 1.9·10⁻³ for n = 8, 10, 12, 14. But the fine residual stays at 2.7 to 3.0. The error sits in a narrow ring at the equator, |y| ≥ 0.88 (`cand137b.log`), where the largest curvature grows with n: 28, 38, 54. The null surfaces from the two poles run into this ring (`cand137c.log`). **So this run is not smooth at N, and it is not a candidate.** It has a regular center at this resolution, and it is singular, or at least not resolved, at the equatorial generators of N. I did not identify it with a known metric. It is the only strong-field structure with κ > 1 that appeared.
The residual includes the mismatch of κ. The prescribed runs converge less well than the free ones, as the row 0.55–0.65 shows. So this is weak evidence.

7.7 **What is not covered.** (a) No symmetry other than ∂_φ is assumed, but *non-axisymmetric* solutions are not searched. (b) Solutions that need n > 8 for a first approximation, or a domain far from an ellipsoid (g₃ is an example). (c) κ > 1: seeds were there, no run converged to a smooth nonflat solution (see KN/137 in 7.6). (d) Solutions with a small basin of attraction. (e) A strongly z-dependent solution could not be used as a positive control, since none is known.

## 8. Conclusion

8.1 **Mechanism.** Among nonflat solutions, regular center and smooth N always came with ∂_z in this search. With ∂_z, smoothness at N forces the orbit area W to have a critical point on N, and trapped spheres follow just outside (5.2 to 5.4). The obstruction is therefore outside N, and not on N.

8.2 > **Conjecture (first unproved line).** *A homothetic, axisymmetric vacuum metric with regular center and smooth past cone is flat or has a second Killing field ∂_z.*

With Section 5 this gives: no visible smooth homothetic vertex in the axisymmetric class, except for possible members with ∂_z outside the known list (excluded in [Rep] in part by a numerical scan).

8.3 **For the line [ST] 7.2.** Its hypothesis θ_L > 0 on N is satisfied by nonflat solutions (Section 4). So it is not empty, and it cannot be proved by showing that θ_L > 0 implies flatness. The conclusion "or the exterior contains an outer trapped sphere" is necessary, and it holds in all known cases.

8.4 **Smallest useful next problems.**
1. Prove 4.1 with interval arithmetic: a sign of an explicit function of one variable.
2. Prove 8.2 near the axis: find what a smooth N implies for the single free function on the axis (untwisted class).
3. Find a replacement for W at an attracting circle of generators without ∂_z.
4. Identify KN/137, and search κ > 1 with better resolution at the equator of N.
5. Search without axisymmetry with the same method (n = 8: about 1650 unknowns).

## 9. Prior work
Searched on 30 December 2026: three web queries (one aimed at Hexagon, Physics Commons, and Zenodo: nothing relevant), Zenodo (one query, the hits do not fit from their titles; the first, "Discretely self-similar exterior-naked singularities: rigidity to all orders …", was not opened), GitHub repositories (one query, none), arXiv abstracts, and 14 files of [Rep].

| source | relation |
|---|---|
| **[Rep], R2, files 癸3, 丑7 to 丑12, 辰12, 辰13, 己7** | **Did a search of the same type on the same day,** with polynomials in the same kind of coordinates and more than 3000 seeds, of which about 150 converged to nonflat solutions. Same final list: flat, Kasner, g_ε, g₂. Also the closed forms used here, Proposition 1, the zero-mode counts, and the statement that no solution with ∂_z has a complete regular future cone |
| Harada–Nakao–Nolan [0812.3462](https://arxiv.org/abs/0812.3462) | two-parameter family of self-similar vacuum solutions with cylindrical symmetry, contains Kasner (abstract) |
| Fackerell–Hartley [gr-qc/9809082](https://arxiv.org/abs/gr-qc/9809082) | Waylen's regular axisymmetric similarity solutions have a further, possibly homothetic, Killing field (abstract) |
| Wagh–Govinder [gr-qc/0201018](https://arxiv.org/abs/gr-qc/0201018) | axisymmetric, spatially homothetic metrics with matter (abstract) |

New here relative to [Rep], as far as read: the untrapped sections of N (Section 4), the closed trapped spheres for g_ε and g_j (5.3), the Killing-defect identification, and a solver with a much higher yield of nonflat solutions (about 2 to 3 seconds per seed). **No claim of novelty.**

## 10. Points for a second reader
1. 4.1: sign conventions of "outgoing". Check at the equator, where the section touches the cylinder ρ = η with zero expansion.
2. 1.4 to 1.6: the residual uses coordinate components. The table in 7.4 gives a check that does not depend on it.
3. 5.3: the ODE construction is numerical; the margin is small for j ≥ 3 near ρ = 1, although W_η−W_ρ > 0 there is exact.
4. 6: regularity needed at the pole is continuity of ∂_vγ.
5. Files: `vs.py` (solver), `inv.py` (invariants), `runs/*.jsonl` (each seed), `runs/sol/` (coefficients).
