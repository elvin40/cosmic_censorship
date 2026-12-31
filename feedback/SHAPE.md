# Shape modes of a self-similar vertex: growth, splitting, and consequences (2026-12-30)

One author (AI), no second reader. Code, logs, and data: `shape/`. No interval arithmetic.
Labels: **PROVED** (argument here, not refereed); **NUMERICAL** (floating point, resolutions given); **CITED** (source opened at the passage); **FORMAL** (argument with unproved steps); **CONJECTURE**; **REFUTED**.
Notation as in ROUTE_NEAR.md: Ric = 2 dφ dφ, C = past cone of the singular point, r_C = its radius, t = −log r_C, P = period, κ = ⟨a⟩ = mean of (2m/r)/(1−2m/r) on C. Rate = growth exponent per unit of t. Polar = even parity, axial = odd parity.

## 0. Results

| no. | statement | label |
|---|---|---|
| 0.1 | Solution 1, polar l = 2: the linear mode decays. Our multiplier 0.9704 (half period, rate −0.0174) agrees with the published −0.02. Growth and two centers are reported only at large deformation, and one recent code does not see the growth. | CITED + NUMERICAL |
| 0.2 | Solution 2: growing polar modes for l = 1 to 7 and axial modes for l = 2 to 7. **The most unstable angular number is l = 2 (polar), rate +0.6064.** For l ≥ 8 nothing is decided. | NUMERICAL, 2 resolutions |
| 0.3 | Solution 3: polar l = 2 at +0.77 ± 0.02, and polar l = 1, 3 near +0.70 and +0.73 to +0.86 (not converged). The most unstable l is **not decided**: test-field and axial rates do not fall with l up to l = 4. | NUMERICAL, weaker |
| 0.4 | The unused Einstein equation now holds to 4·10⁻⁴ or better on the growing modes of solution 2 (l = 2, 3, 4). The old value 5·10⁻² came from the time step of the check. On solution 3 the residual is still 3·10⁻². | NUMERICAL |
| 0.5 | The growing l = 2 deformation does not stretch steadily. It changes between prolate and oblate about 9.5 times per period. | NUMERICAL |
| 0.6 | **"Modes of angular number l grow if and only if κ exceeds a threshold that depends on l" is REFUTED**, already inside the class of echoing solutions. | NUMERICAL (Section 3.2) |
| 0.7 | On the cone C the term l(l+1)/r² does not compete with the blueshift at all. So a threshold of that type cannot be derived there. | PROVED (3.1) |
| 0.8 | For the 7 echoing solutions, the rates at fixed l are ordered by the mean mass ratio **in the interior**, up to two near-ties. This does not extend to the self-similar solutions. | NUMERICAL, observed after the computation |
| 0.9 | K = 1/3 (homogeneous collapse): exact shape modes with rates −(2/3)(l−2) (polar) and −(2/3)(l−1) (axial). So polar l = 2 is **exactly marginal**. | PROVED (3.3) |
| 0.10 | Splitting is not the generic exit from a vertex in the scalar model: the fastest spherical mode is 4 to 5 times faster than the fastest shape mode. | FORMAL, rates NUMERICAL (Section 5) |

**Plain meaning.** We tested the idea that a collapse point which is not round breaks up by itself. For the second and third repeating solutions, disturbances of shape do grow. But they grow slowly, they swing between long and flat, and the ordinary round disturbance grows much faster. So such a point ends by dispersal or by a black hole before its shape matters. Splitting needs fine tuning. The proposed simple rule, "strong blueshift on the cone means growing shape", is false.

**Implication:** shape instability alone does not remove vertices, and it gives no proof for vacuum. **Verdict: bad** for the idea as a proof; **good** for the facts: the growing modes are now checked properly, and a wrong criterion is excluded.

---

## 1. Literature

### 1.1 Solution 1, l = 2, scalar field [CITED]

| source | what it reports |
|---|---|
| Martín-García–Gundlach, gr-qc/9809059 | Linear theory. "We find that all nonspherical perturbations decay." Slowest: polar l = 2, "λ ≃ −0.02 + 0.55i". Table values of κΔ for this mode: −0.06 to −0.08. (The value −0.09 is a rate for polar l = 1, marked noisy.) |
| Choptuik–Hirschmann–Liebling–Pretorius, gr-qc/0305003 | Axisymmetric evolution. Growth rate of l = 2: 0.05 to 0.15 for ε² = 2/3; 0.1 to 0.4 from truncation error alone at ε = 0. "The growth of the instability is sufficiently small that after 3 echoes we do not yet see a bifurcation for ε² ≤ 2/3; for ε² = 3/4 and ε² = 5/6 we see a bifurcation after approximately 2 and 1 1/2 echoes". For ε² = 1/3 and 1/2 the early evolution is "dominated by decaying modes". They leave open "a marginally stable mode that is rendered unstable by numerical approximation" and also a focusing effect of the data |
| Baumgarte, 1807.10342 | ε² = 0.01: slow decay and frequencies agree with linear theory. ε² = 0.5: no visible decay. ε² = 0.75: the deviation grows, then "two centers of collapse" on the axis. "perturbations that are stable in the linear regime can become unstable in the nonlinear regime". The grid does not resolve the new centers |
| Gundlach–Baumgarte–Hilditch, 2404.15839 | Up to their ε² = 0.75 (which they compare with 0.5 of the two papers above): period and exponent keep the spherical values, l = 2 decays "at roughly the rate predicted", and the amplitude is almost linear in ε² (factor 1.5 at the end). More deformed data could not be evolved |
| Marouda et al., 2402.06724 | Complex field. Two centers at high asphericity. "the bifurcated region does not appear to be a copy of the Choptuik solution" |
| Review 2507.07636, V A | The conflict "was resolved": decay for small, growth for large deformation. But 2404.15839 "sees significantly much smaller changes" at the same deformation. Deppe et al. did not see the bifurcation, perhaps because of less tuning |

- 1.1.1 **Reconciliation.** Rate −0.0174·(P/2) gives the multiplier 0.9704 per half period. All linear computations agree. The amplitude falls by only 6 % per full period, so a small nonlinear or numerical effect can change its sign. There is no conflict at small deformation.
- 1.1.2 **What "two centers" means.** The threshold solution first repeats about one center for 1.5 to 4 echoes. Then the extrema of the lapse, the field, or the curvature move off the origin to two points z = ±z_c on the axis. In gr-qc/0305003 each point then repeats on its own, "in phase", and the separation is related to the smallest scale reached before. It occurs in data tuned to the threshold.
- 1.1.3 **Status.** It is **not** a linear instability of solution 1. The best supported reading is a nonlinear effect at finite deformation. Whether the cause is an instability of the vertex or the focusing of the initial data is **unresolved**; the authors of gr-qc/0305003 say so themselves.
- 1.1.4 They also describe the possible continuation: each new center splits again, "an infinite 'random walk' of bifurcations on ever decreasing scales". This is their speculation.

### 1.2 Vacuum and electromagnetic waves [CITED]

| source | what it reports |
|---|---|
| Baumgarte et al., 2305.17171 | Three codes agree. No universality. Approximate self-similarity for some families only |
| Baumgarte–Gundlach–Hilditch, 2606.27431 | One more echo. Self-similarity "is not exact", "no evidence for a unique critical solution". Maxima alternate between the poles and the equator |
| Pretorius, 2612.21206 | He writes "we speculate that": the threshold state has about equal energy in both polarizations; "bifurcation is part of the threshold dynamics"; between bifurcations the core becomes "ever more prolate". The growth rate of curvature along the axis is about twice that along the equator (ratio 1.91 ± 0.15). He also states the alternative: the splitting can be an effect of the initial data, and then "there is only ever a single bifurcation" |
| Electromagnetic: 1909.00850 (abstract) and review 2507.07636, V E | Dipole data: one center, Δ ≃ 0.55, γ ≃ 0.145, not exact. Quadrupole data (Mendoza–Baumgarte): two centers. Reid–Choptuik confirm most results but find universal exponents. The original papers of the last two groups were not opened |

- 1.2.1 In vacuum no exact background is known. So "linear instability to splitting" has **no defined meaning** there yet. The alternation of 2606.27431 resembles 0.5. The steady stretching of 2612.21206 does not.

---

## 2. Solutions 2 and 3

### 2.1 Method and what is new
The equations are those of ROUTE_NEAR.md. New: the half-period map is compressed by the orthogonal projection of a weighted H^k norm with k = 2 and 3 (`rates.py`). In such a norm the modes that are rough at C have rates below κ−(k−½)(1−κ). This removes the grid modes. For solution 2 and l = 2 to 4 nothing else remains above about −0.3 in the best settings.

### 2.2 Solution 2 (κ = 0.661), 200 and 260 nodes, k = 2, 3 [NUMERICAL]

| l | polar: rate (phase/π) | axial | test field |
|---|---|---|---|
| 1 | +0.402 (1), +0.272 (1); gauge pair 0.500 | none | +0.3951 |
| 2 | **+0.6064 (0.759)**, +0.2707 (0.537) | +0.3152 (0.549) | +0.3578 |
| 3 | +0.4794 (0.633), +0.2656 (0.175) | +0.2776 (0.171) | +0.3054 |
| 4 | +0.3807 (0.114), +0.2221 (0.742) | +0.2270 (0.740) | +0.2468 |
| 5 | +0.294 | +0.170 | +0.185 |
| 6 | +0.21 | +0.11 | +0.12 |
| 7 | +0.14 (260 nodes only) | +0.047 (260 nodes only) | +0.06 (260 nodes only) |

- 2.2.1 The rows l = 5 to 7 are new for the polar sector, and l = 6, 7 for the axial sector. The rate falls by 0.05 to 0.07 per unit of l in the axial sector and for the test field, by about 0.1 in the polar sector.
- 2.2.2 The multipliers per half period are e^{3.848·rate}: 10.3 for the first l = 2 mode, 6.3 for l = 3, 4.3 for l = 4. Per full period: 106, 40, 19.
- 2.2.3 Count of growing real directions, with the additions l = 5, 6 polar and l = 6 axial: at least 157 + 74 = **231**. With l = 7: 291.

### 2.3 Solution 3 (κ = 0.768), 220 and 280 nodes, k = 2 [NUMERICAL, weaker]

| l | polar | axial | test field |
|---|---|---|---|
| 1 | near +0.70 | none | +0.597 |
| 2 | +0.77 ± 0.02 (phase 0.64 to 0.73 in most settings) | +0.5699 | +0.6169 |
| 3 | +0.73 to +0.86, not converged | +0.592 | +0.619 |
| 4 | not converged | +0.60 to +0.63 | +0.61 to +0.64 |

- 2.3.1 The background has a mismatch of 1.9·10⁻⁴ between its two halves. This limits the polar sector.
- 2.3.2 The rates do not fall with l up to l = 4. ROUTE_NEAR 1.5 expects growth to stop at finite l. That l is not known here, and it can be large.

### 2.4 Constraint residual, checked again
The u–θ Einstein equation is not used by the evolution. For exact solutions it holds identically, by the regular center. I evaluate it at 20 times on 0.05 < x ≤ 1. "Max ratio" = (largest residual)/(largest single term) at one time.

| mode | nodes | worst of 20 times | median |
|---|---|---|---|
| solution 1, l = 2 | 200 | 5.4·10⁻⁸ | 9·10⁻⁹ |
| solution 1, l = 3 | 200 | 4.4·10⁻⁸ | 2·10⁻⁸ |
| solution 2, l = 2, first | 200 / 260 | 1.1·10⁻⁴ / 1.5·10⁻⁴ | 6·10⁻⁶ / 8·10⁻⁶ |
| solution 2, l = 3, both | 200 / 260 | 5·10⁻⁵ / 1.0·10⁻⁴ | 4·10⁻⁶ / 9·10⁻⁶ |
| solution 2, l = 4, both | 200 / 260 | 1.6·10⁻⁴ / 3.7·10⁻⁴ | 2·10⁻⁵ / 2·10⁻⁵ |
| solution 3, l = 2 | 220 / 280 | 2.9·10⁻² / 3.1·10⁻² | 1.4·10⁻² / 0.8·10⁻² |
| **control:** solution 1, l = 2, shift field × 1.01 | 200 | 1.5·10⁻² | 1.2·10⁻² |

- 2.4.1 **Why the old check was weak.** It used a time-differentiation step of 4·10⁻⁴ and 200 evolution steps per half period. The differentiation step is too coarse; the evolution step adds to the error. With step 10⁻³ I get a residual of order 1. With 3·10⁻⁴ it is 2.9·10⁻³, and with 10⁻⁴ it is 1.5·10⁻⁴ (l = 2, 260 nodes). So the old values were errors of the check, not of the modes.
- 2.4.2 The control shows that an error of 1 % in one metric function would be seen at 10⁻².
- 2.4.3 *Limit.* The check tests the equations and the code. Any evolved data satisfy this constraint. It does not test that a rate is converged; 2.2 does that.
- 2.4.4 **Solution 3 does not pass at the same level.** The residual stays at 3·10⁻² for both resolutions and for the smaller step. So it is not a step error. The probable cause is the background mismatch of 2.3.1; I did not prove this. So the solution 3 polar rate has an unknown error of about this relative size. A better background is needed.

### 2.5 Shape of the deformation
**Definition.** The section of the perturbed past cone at one t has the metric r_C²[(1+2ζY)q + J Y_ab], with ζ = relative displacement of the cone, J = shear, Y_ab the traceless second derivative of Y. Put L = l(l+1). Its curvature perturbation is (L−2)(ζ+LJ/4)Y. So **the section is isometric to the surface R = r_C(1+εY) in flat space, ε = ζ+LJ/4** [PROVED to first order; ½∇^a∇^bY_ab = ¼L(L−2)Y]. For l = 2, m = 0: ε > 0 is prolate, ε < 0 is oblate.

| solution 2 mode | sign changes of ε per period P | ε : ζ : LJ/4 (root mean square) | fraction of t with ε > 0 |
|---|---|---|---|
| l = 2, +0.606 | 9.5 | 1 : 0.98 : 0.84 | 0.5 |
| l = 2, +0.271 | 10.8 | 1 : 0.95 : 0.85 | 0.5 |
| l = 3, +0.479 | 14.8 | 1 : 0.97 : 0.90 | 0.5 |
| l = 4, +0.381 | 19.8 | 1 : 0.98 : 0.84 | 0.5 |
| solution 1, l = 2, −0.017 | 4.7 | 1 : 0.91 : 0.36 | 0.5 |
| solution 3, l = 2, +0.77 (220 / 280 nodes) | 14.5 / 15.3 | 1 : 0.98 : 0.98 | 0.5 |

- 2.5.1 **Polar l = 2** (most unstable): the section changes between prolate and oblate. The time between two sign changes is 0.8 in t, so r_C falls by a factor of about 2.2. The amplitude grows by a factor 1.6 in that time. **There is no steady stretching or flattening** at the linear level.
- 2.5.2 ζ and LJ/4 have nearly equal size and opposite sign for most of the time (correlation −0.76 between ε and the shear part, l = 2). The cone moves against the shear.
- 2.5.3 **m ≠ 0:** the same rates. The sections are triaxial. This gives no net angular momentum at first order.
- 2.5.4 **Polar l = 1:** a displacement of the matter relative to the geodesic center. **Polar l = 3:** a pear shape, larger on one side. Both are asymmetries that would favor one of two centers. Neither is a splitting.
- 2.5.5 **Axial l ≥ 2:** counter-rotating bands (frame dragging) without net rotation. Net spin has l = 1 and appears at second order only (ROUTE_NEAR 5.3).
- 2.5.6 **Center.** A mode is O(r^l) at the center. So the core feels a tidal field, and no mode has two maxima by itself. "Two centers" needs a finite amplitude. That amplitude was not computed.

---

## 3. Mechanism and test of the threshold hypothesis

### 3.1 On the cone the angular term does not oppose the blueshift [PROVED]
Take the test field (c = 1) or the axial field (c = −3) in the variables of MODES.md (2.1):
 ∂_tF = (1−s)F′+p₀F+Φ, Φ′ = −(L+c m̂)qF/(4s²), p₀ = 1/(1−κ), here t = −log(−u).
Differentiate k times in s and put s = 1 (the cone):
 ∂_tF^{(k)} = (p₀−k)F^{(k)} + (terms with F, …, F^{(k−1)}).
The coefficient p₀−k does not contain L. The angular number enters only through lower derivatives. In units of −log r_C, F^{(k)}/r has the rate 1−k(1−κ). ∎

**Consequence.** In a class of perturbations with a jump in the k-th derivative at C, growth occurs if κ > 1−1/k, **for every l**. So blueshift against l(l+1)/r² at the cone gives no threshold in l. A mode that is smooth at C is decided by the whole interior.

### 3.2 Test on 11 solutions [NUMERICAL]
κ = mean blueshift on C. M̄ = mean over t of ∫₀¹(2m/r)dx, x = r/r_C: the mean mass ratio inside. The solutions with P = 3.940 to 9.227 have drift (STABLE_NAKED.md 4.3). `other.py`, 80 and 120 nodes, k = 2 and 3; self-similar solutions 32 and 44 nodes. Italic = the settings differ by more than 0.02.

**Echoing solutions, ordered by M̄:**

| solution | κ | M̄ | test l = 1 | l = 2 | l = 3 | axial 2 | axial 3 | polar 2 | polar 3 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.386 | 0.298 | −0.371 | −0.641 | −0.930 | −0.673 | −0.956 | −0.017 | −0.481 |
| P = 3.940 | 0.550 | 0.308 | −0.254 | *−0.53* | *−0.6* | −0.49 | −0.53 | *+0.06 to +0.13* | *< 0* |
| P = 4.580 | 0.682 | 0.316 | −0.059 | −0.173 | −0.262 | −0.135 | −0.243 | *+0.14 to +0.26* | *near −0.05* |
| P = 5.15 | **0.758** | 0.320 | +0.145 | +0.045 | **−0.045** | +0.081 | **−0.02** | *near +0.2* | *near +0.05* |
| P = 9.227 | 0.730 | 0.369 | +0.402 | +0.334 | *+0.26* | +0.320 | *+0.26* | *near +0.6* | *near +0.5* |
| 2 | **0.661** | 0.387 | +0.395 | +0.358 | **+0.305** | +0.315 | **+0.278** | +0.606 | +0.479 |
| 3 | 0.768 | 0.431 | +0.597 | +0.617 | +0.619 | +0.570 | +0.592 | +0.77 | *+0.8* |

**Self-similar solutions (κ = k²):**

| k² = κ | M̄ | test l = 1 | l = 2 | l = 3 | axial 2 | axial 3 | polar 2 | polar 3 | polar 4 |
|---|---|---|---|---|---|---|---|---|---|
| 1/3 | 0.041 | −2/3 | −4/3 | −2 | −2/3 | −4/3 | **0** | −2/3 | −4/3 |
| 0.576 | 0.078 | −0.188 | −0.605 | −1.04 | −0.346 | −0.838 | +0.1885 | −0.336 | −0.845 |
| 0.697 | 0.103 | −0.014 | −0.37 | −0.73 | −0.166 | −0.59 | +0.255 | −0.199 | *−0.63* |
| 0.766 | 0.121 | *+0.09* | *< 0* | *< 0* | *−0.02 to −0.05* | *< 0* | +0.296 | *−0.12* | *< 0* |

- 3.2.1 **REFUTED:** "modes of angular number l grow iff κ exceeds a threshold depending on l". For l = 3 (axial and test field) solution 2 with κ = 0.661 grows, and P = 5.15 with κ = 0.758 decays. For polar l = 3 solution 2 grows (+0.479), and the self-similar solution with κ = 0.697 decays (−0.199). Both pairs have rates far larger than their errors, except −0.02 for axial l = 3. The test-field value −0.045 has the same sign in all six settings with 120 nodes.
- 3.2.2 **What does order the echoing solutions:** M̄. In each column the rate rises with M̄. Exceptions: test l = 1 and axial l = 2 for P = 9.227 against solution 2 (differences 0.007 and 0.005). The mean of the largest 2m/r gives the same order. Changes of sign:

| mode | grows for M̄ above a value in |
|---|---|
| polar l = 2 | 0.298 to 0.308 |
| test l = 1, 2; axial l = 2 | 0.316 to 0.320 |
| test l = 3; axial l = 3 | 0.320 to 0.369 |

- 3.2.3 *Limits.* This is an ordering of 7 solutions, found after the computation. M̄ does **not** work across classes: the self-similar solutions have M̄ ≤ 0.14 and a growing polar l = 2 mode. So it is no general criterion. I have no derivation.
- 3.2.4 **CONJECTURE A.** For smooth echoing scalar solutions, the largest rate at fixed l and parity increases with M̄. A new echoing solution with M̄ outside this order would refute it.

### 3.3 The exact case K = 1/3 [PROVED]
Background: g = |η|(−dη²+dx²), φ = (√3/2)log|η|, η < 0. This is the smooth self-similar solution with k² = 1/3.
**Proposition.** *Let H_ij(x) be a transverse traceless tensor on ℝ³ with harmonic polynomial components, homogeneous of degree d. Then h_ij = |η| log|η| H_ij, δφ = 0, solves the linearized Einstein–scalar equations. Modulo gauge it is self-similar with rate −(2/3)d.*
*Proof.* A transverse traceless perturbation |η|H̃_ij obeys H̃″+H̃′/η = ∇²H̃, and log|η|·H solves this. The static field |η|H_ij is a gauge field: its linearized 3-curvature is zero, because in three dimensions the Ricci tensor −½∇²H = 0 determines it. The scaling η → μη, x → μx maps log|η|H to μ^d(log|η|+log μ)H, so to μ^d times itself plus gauge. Since r_C ∝ |η|^{3/2}, the rate is −(2/3)d. ∎
- Polar: H = ∇∇P_l with a solid harmonic P_l, d = l−2. Axial: d = l−1. `exact13.py` checks the linearized Ricci tensor for polar l = 2, 3, 4 and axial l = 2, 3 symbolically.
- The numerical largest rates are 0.0000, −0.6667, −1.3333 (polar l = 2, 3, 4) and −0.6667, −1.3333 (axial l = 2, 3). That no larger rate exists is NUMERICAL.
- **Reason for the marginal value:** for l = 2, H is constant, and the mode is the tangent to the scalar Kasner family. Anisotropic homogeneous collapse has the same scaling as the isotropic one.

### 3.4 Why solution 1 is stable and solutions 2 and 3 are not: what is supported
- 3.4.1 Polar l = 2 is marginal at K = 1/3, almost marginal at solution 1 (−0.017), and positive at the other ten solutions that I tested (k² = 0.809 included). So **a growing l = 2 mode is the normal case, and solution 1 is the exception.**
- 3.4.2 Cost of one unit of l (test field, l = 2 to 3): 0.67 at K = 1/3, 0.29 for solution 1, 0.09 for P = 4.580 and 5.15, 0.05 for solution 2, about 0 for solution 3. The barrier becomes weak when the interior mass ratio is large. A wave with larger l then does not leave the interior faster than a wave with small l (FORMAL reading of the numbers).
- 3.4.3 For a perfect fluid the polar l = 2 mode is known to grow for stiff equations of state (κ_fluid > 0.49, gr-qc/9906124, cited in STEP4.md 2.3.4). This fits 3.4.1.

---

## 4. Vacuum

### 4.1 What the analysis needs
1. **A background.** None is known in 3+1 dimensions that is smooth and naked. Kasner is smooth and hidden.
2. **No separation in l.** The background contains l ≥ 2. All l and both parities couple. One needs the spectrum of a period map on functions of (x,ϑ), or (x,ϑ,ϕ).
3. **Smoothness at C** in at least k > 1/(1−κ) derivatives, by 3.1. C then has a different mean blueshift on each generator.
4. **Division by symmetries:** time shift, translations, boosts, rotations, and variations inside a family of backgrounds.

### 4.2 Prediction of a cone criterion
- 4.2.1 For vacuum the blueshift on C is at least half of the shear flux (VACUUM_VERTEX (4.1), PROVED), and the shear is not zero in each period unless the solution is flat (Corollary 1 there). So a cone criterion would read "shear flux above a threshold ⇒ growing shape mode".
- 4.2.2 **Section 3 gives no support for this.** For the scalar field the quantity on C does not decide. Kasner confirms it from the other side: (−1,2,2)/3 has 1−m = 1/10 on almost all generators, which is small, and still has a growing mode with rate 2/3 (Proposition 4 there, PROVED). In the scalar model κ = 1/3 has none.
- 4.2.3 A criterion with the interior mass ratio has no direct vacuum version, because no local mass exists. The Hawking mass of the sections is a candidate. I did not test it.

### 4.3 "Strong enough to be non-round implies strong enough to have growing shape modes"
> **CONJECTURE B.** *Every smooth vacuum solution about a vertex O that is homothetic or discretely self-similar, not flat, with regular past cone and regular center, has a smooth growing mode that is not a symmetry.*

| evidence for | label |
|---|---|
| True for all nonflat vacuum Kasner vertices, rate 2\|p₁\| | PROVED (VACUUM_VERTEX 3.4) |
| A small deviation from flat space gives no vertex: VACUUM_VERTEX 7.1 item 2 requires a finite deviation | PROVED there, for the statement on slices |
| Polar l = 2 is marginal or growing at 11 of 12 smooth scalar solutions, and the shape of solution 1 is within 0.02 of marginal | NUMERICAL |
| Twist-free vacuum threshold solutions are unstable to the other polarization | CITED, called speculation by its author |

| evidence against, or limits | label |
|---|---|
| Solution 1 is strong (2m/r up to about 0.5), and all its shape modes decay | NUMERICAL; axial sector PROVED in MODES.md |
| K = 1/3 has no growing mode at all. So the scalar version of Conjecture B is false | PROVED for the listed modes, else NUMERICAL |
| The growing mode of Kasner is a twist, not a change of the shape of C, and Kasner is hidden | PROVED |

- 4.3.1 *A trivial part.* Vacuum has no spherical perturbations. So each growing vacuum mode that is not a symmetry changes the geometry of the sections or twists them. The question is only whether one exists, not whether it is a "shape" mode.
- 4.3.2 **Verdict on the picture.** The quantitative form (threshold in shear or blueshift on the cone) is not supported. The qualitative form is Conjecture B. It is stronger than statement (U) of VACUUM_VERTEX.md, because the regular future cone is not assumed. It stays **OPEN**.

---

## 5. What growing shape modes do to a vertex

### 5.1 The spherical mode wins in the scalar model [FORMAL]
Let a shape perturbation have size ε and rate λ. It produces a spherical part of size about c₂ε² at second order. This part grows with the rate λ₀ of the fastest spherical mode.

| solution | λ₀ | largest shape rate λ | 2λ |
|---|---|---|---|
| 1 | 2.674 | −0.017 | < 0 |
| 2 | 2.877 | 0.606 | 1.21 |
| 3 | 3.093 | about 0.77 | about 1.5 |

- 5.1.1 The shape reaches order 1 at t = |log ε|/λ. The spherical part reaches order 1 at t = 2|log ε|/λ₀. For solution 2 these are 1.65|log ε| and 0.70|log ε|. **So the solution leaves along the spherical mode first**, if c₂ ≠ 0.
- 5.1.2 The exit is then dispersal or a trapped surface, decided by the sign of c₂. This is the same for +ε and −ε. At that time the shape has size ε^{1−0.42} for solution 2, which is still small.
- 5.1.3 This works for solution 1 too, where the shape decays. So **a growing shape mode is not needed for a shape perturbation to remove the vertex.** The coefficient c₂ is enough. c₂ was not computed.
- 5.1.4 Splitting requires tuning of all faster growing spherical modes. For solution 2, 3 spherical parameters.

### 5.2 Splitting does not remove the singular set
In data tuned to the threshold, the collapse goes on at one or two new centers. Each is again a point that the smallest scales approach. If splitting repeats at every level, the limit is still a point or a small set of points, reached through a sequence without exact self-similarity: type (d) of VACUUM_VERTEX 7.1. **So "the vertex splits" replaces one vertex by others. It does not give trapping or dispersal** (FORMAL). Pure flattening or stretching without bound would change the type of the singular set. The linear modes in 2.5 do not do this. In vacuum it is reported as a trend before a split (2612.21206).

### 5.3 Comparison with the reductions

**Weak censorship, LOCAL_DENSITY.md 3.6:** a mode with λ > ς/2 and τ₊+τ₋ < 0 is sufficient. ς = 1 if there is no redshift along the outgoing cones.

| mode | rate | above ½? |
|---|---|---|
| solution 2, polar l = 2, first | 0.606 | yes |
| solution 2, all others with l ≥ 2 | at most 0.479 | no |
| solution 3, polar and axial l = 2, 3 | 0.57 and higher | yes |
| self-similar k² = 0.576 to 0.809, polar l = 2 | 0.19 to 0.33 | no |
| solution 1, all | < 0 | no |
| Kasner (−1,2,2)/3, twist | 2/3 | yes (hidden vertex) |

- 5.3.1 No shape rate exceeds 1. So the first-order criterion (3.2) of LOCAL_DENSITY.md is never met by a shape mode.
- 5.3.2 **Sign: a simplification [PROVED].** If an isometry of the sphere maps Y to −Y and leaves the background unchanged, the data +ε and −ε are isometric, so τ₊ = τ₋. On a spherical background this holds for polar modes with odd l (reflection through the center), for axial modes with m = 0 (reflection in a plane that contains the axis), and for each single m ≠ 0 (rotation by π/m). Then only the sign of one number τ is needed. It fails for polar even l with m = 0: prolate and oblate are different. In vacuum the background must have the symmetry.
- 5.3.3 The sign of τ was not computed. In the scalar model 5.1 answers the question in a different way: both signs leave the naked set.

**Strong censorship, SCC_BACKWARD.md, type (V):** each positive rate is enough, but the nonlinear evolution must end in dispersal or in trapped surfaces with ℐ = ∞. Splitting is neither. So growth of shape does not close this case. The outcome must be proved.

### 5.4 First unproved lines
1. *Existence:* Conjecture B, or (U) of VACUUM_VERTEX.md.
2. *Outcome:* a growing mode at a vacuum vertex leads to trapping or dispersal, and not to a new vertex. The numerical reports of repeated splitting are a warning against this step.

**Smallest useful next problem.** Compute c₂ for solution 1 and l = 2 (second-order perturbation, projection on the spherical growing mode), for prolate and oblate sign. This tells which side of the threshold a deformed vertex takes. The cubic coefficient of ROUTE_NEAR 6.2.2 would decide whether the reported splitting is a property of the vertex.

---

## 6. Not checked
1. No independent code for solutions 2 and 3: background data and polar equations are shared with ROUTE_NEAR.md. For solution 1 a second formulation agrees (MODES.md 3.4).
2. The drift solutions have backgrounds of 2 to 4 digits. Their polar rates are rough. No statement in 3.2.1 depends on them except the pair with P = 5.15, and the second pair (self-similar 0.697) does not use them.
3. Solution 2 for l ≥ 8, solution 3 for l ≥ 4, and polar l = 1 and 3 for solution 3.
4. Nonlinear evolution: nothing was evolved here.
5. Literature: Deppe et al., Mendoza–Baumgarte, and Reid–Choptuik only through the review and 2404.15839. No search for prior statements like 3.2.4 or 3.3 was made. **No claim of novelty.** The solution in 3.3 is elementary.

## 7. Files (`shape/`, run with `../pairing/.venv/bin/python`)
`rates.py` (2.2, 2.3; `sol2.log`, `rates.jsonl`; `run2.sh`), `shape.py` (2.4, 2.5; `shape.log`, `shape.jsonl`, `run3.sh`, `run4.sh`), `other.py` (3.2; `css.log`, `drift.log`, `other.jsonl`), `cssplain.py`, `predict.py` (κ, M̄; `predict.json`), `exact13.py` (3.3; run with `../.venv/bin/python`), `data/` (half-period maps with 260 nodes, mode records; the maps for l ≥ 8 were deleted to save space, `rates.py` recomputes them), `lit/` (text of the papers).
Note: the first version of `rates.py` wrote into `route_near/`. I moved those files here. It also saved some cached maps in `route_near/data/` again, with the same content; their dates changed.
