# Higher-dimensional vacuum naked singularities: regularity, growing modes, and what they imply (2026-12-30)

One author (AI), one session, no second reader. Scripts and logs: `higher_dim/`.
Labels: **PROVED** (argument here, not refereed); **OUTLINED**; **SYMBOLIC** (exact algebra); **NUMERICAL** (double precision, no error bounds); **CITED** (statement read, not checked); **CONJECTURE**; **OPEN**.
[AZ] = An–Zhang, arXiv:1509.07956 (LaTeX source read, Sections 1 to 9 and the first appendix). [TC] = TARGET_CURVATURE.md, [NM] = NAKED_MODE.md, [P] = PARITY.md.
C = past cone of the singular point O. N = number of growing modes without the time shift. Rates λ are per unit of −log(−u), u = proper time at the center in the **4-dimensional** metric; the time shift has rate 1. In 6-dimensional proper time T̂ ~ (−u)^{1/2}, all rates of physical modes double.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | An–Zhang's reduced system is gravity with a scalar field and the potential V = −exp(2φ/κ), with κ² = n/(n+2) **fixed** by the internal sphere Sⁿ. For S²: κ² = 1/2. It is exactly self-similar. It is **not** a member or a deformation of Christodoulou's family at fixed k. For each n there is a free central parameter c_T < κ²/3; c_T = κ²/3 is Christodoulou's interior with k² = κ² | CITED, checked |
| 1.2 | **The published 5+1 solutions are in general not smooth at C.** φ contains p² log p (p = distance to C). A curvature component diverges like log p on C, before O. The Kretschmann scalar does not see this | PROVED (3.2) |
| 1.3 | A solution of the family is smooth at C **if and only if** both spheres have the same radius on C (y\* = 4/3) | PROVED (3.2) |
| 1.4 | This condition holds for a discrete list of central parameters, c_T = −0.21764, −12.789, −336.04, −8628.4, −2.2134·10⁵, −5.678·10⁶, … (six computed; infinitely many are expected) | NUMERICAL |
| 1.5 | **Members 0 and 1 are trapped. Members 2 to 5 are smooth at the center and at C, and naked.** So smooth, exactly self-similar, naked 5+1 vacuum solutions exist with an isolated singular point | NUMERICAL (3.4) |
| 1.6 | **They are unstable.** N = 1, 2, 3, 4 for members 0, 1, 2, 3, already with S²×S² symmetry. The naked ones have N = 3 and N = 4 | NUMERICAL, two methods for members 0 and 1 |
| 1.7 | The generic (not smooth) An–Zhang solutions also have growing modes in their own regularity class: N ≥ 1 at all ten sampled c_T, usually 2 or 3 | NUMERICAL (4.2) |
| 1.8 | Perturbations of axial type that break the symmetry of either sphere or of both decay, in all computed cases | NUMERICAL (4.3) |
| 1.9 | Lifted lines (4+1 lift of Choptuik, 5+1 lift of axion–dilaton): the growing mode with **every** wavenumber q along the line grows with the full rate of the mode q = 0. The unstable space is infinite-dimensional | OUTLINED (Section 5; two inputs named) |
| 1.10 | No stable smooth naked **self-similar or echoing** vacuum solution was found in any dimension. | OPEN |
| 1.11 | But **generic** visible singularities in vacuum are reported in dimension ≥ 5, by the pinch-off of black-hole horizons, also for asymptotically flat data and an open set of data | CITED, numerical (6.2) |

1.12 **Plain meaning.** An–Zhang's examples of visible singularities in empty six-dimensional space have a small hidden defect: tidal forces already become infinite, slowly, on the light cone that leads to the singularity. We found special members of their family without the defect, and some of them are visible. They are like a pencil on its tip: at least three independent small disturbances grow. So they do not form from ordinary data. A different route to visible singularities in higher dimensions is known from simulations: a thin black hole breaks into pieces. That route needs no fine tuning.

 **Implication:** the open place named in [TC] 2.4 is now tested, and it gives no stable example. But "vacuum gravity never has a stable visible singularity" is contradicted by simulations in dimension ≥ 5. So a proof in 3+1 must use dimension 4, or it must assume that no black hole is present at the start. **Verdict: good for 3+1 censorship at a regular center, bad for any dimension-independent argument.**

## 2. What An–Zhang state

2.1 *Ansatz* (their (2.2)): "dŝ² = exp(2√(n/(n+2)) φ) ds² + exp(−4φ/√(n(n+2))) ds_n²". For n = 2 (their metric6):
 dŝ₆² = e^{√2φ}(−g g̃ du² − 2g du dr + r²dΩ²) + ½e^{−√2φ} dΩ̄². The symmetry is SO(3)×SO(3).
2.2 *Reduced system:* R_μν = 2(∂_μφ∂_νφ + V g_μν), □φ = V′(φ), V = V₀exp(2φ/κ); V₀ = −1 for spheres. "The choice of exponential forms is crucial because of their compatibility with continuous self-similarity". So the curvature of the sphere does **not** break scale invariance: the sphere radius scales with the solution, and it tends to 0 at O. φ = h̄(x) − κ log(−u), x = −r/u.
2.3 *Main statement:* "In 5+1 dimensional spacetimes with the spatial symmetry of S²×S² orthogonal to a radial direction, and governed by the vacuum Einstein equations, there exist nonsingular asymptotically locally flat initial data sets, free of trapped surfaces, which lead to naked singularity formation."
2.4 *What supports it:*
- Existence of global solutions: "a combined analytic and numerical approach". The local analysis at critical points is linearization; the connection from the center to the future cone is numerical integration (0 < κ² < 1, V₀ = −1). **It is not a complete proof.**
- "Nonsingular" is tested by the Kretschmann scalar K̂ only. No regularity class (C^k, Hölder, BV) of the solutions is stated.
- *Asymptotics:* "asymptotically locally flat with non-trivial topology S²×S² at spatial infinity", that is, asymptotic to a cone over S²×S². An asymptotically flat or Kaluza–Klein end is left as an open question there.
- Trapped surfaces of ĝ and of the 4-metric agree (their Theorem 1).
- 4+1: "a similar attempt of lifting Christodoulou's naked singularity solutions of massless scalar fields fails", because K̂ diverges on C.
- *No stability statement.* The forward citations (15 in INSPIRE, list read by title) contain no stability analysis of these solutions.

## 3. Classification and regularity

3.1 **Place in the project framework.** Local exponents at C: κ² and 1−κ², as in Christodoulou's family with k = κ. So the rough term is p^{κ²/(1−κ²)} = p^{n/2} in x φ′. For S² the exponent is 1, an integer, so the rough term is p log p. In terms of φ: p² log p.

3.2 **Theorem 1 [PROVED; coefficients SYMBOLIC, `sym_cone.py`].** *Let n = 2, and let a center-regular solution reach C at y\* = 1−2m/r > 0. Then γ = xφ′ has the form γ\* + a p + b p log p + O(p² log² p), with b = c·(3y\*−4)/y\*, c ≠ 0. So φ is C² at C iff y\* = 4/3, and then it is smooth there. This is equivalent to equal radii of the two spheres on C.*
*Proof.*
- In the regular time variable t of the field (ds = (1−2ζ)dt) the linearization at C has the eigenvalues −1/4, −1/4, 0. The double eigenvalue has a Jordan block with coefficient ∝ (3y\*−4)/y\*. The amplitude of ζ−½ is not zero, since the solution crosses ζ = ½.
- If the block vanishes, the linear part is diagonal with exponents (1,1) in p. There is no resonance with higher monomials, so the solutions are analytic in p.
- *Radii.* On C the constraint gives 1+2w = 3y\*/2, w = r²e^{2√2φ}. Equal radii, r²e^{√2φ} = ½e^{−√2φ}, mean w = ½, that is y\* = 4/3. ∎
- The matrix printed in [AZ] gives the same condition.
- *Curvature.* For y\* ≠ 4/3, R(∂_x,e_ā,∂_x,e_ā) = −(∇_x∇_xS)/S contains φ″ ~ log p, where S is the radius of the internal sphere. K̂ stays finite, because this component is multiplied by the component along the generators, which vanishes for a homothety tangent to C.
- *Geometric reason (consistent, not used).* In dimension 6 the first obstruction to a smooth homothetic cone is the Bach tensor of its 4-dimensional sections. For S²×S² with positive radii it vanishes only for equal radii.
- *Consequence.* The generic An–Zhang data have φ in C^{1,α} for all α < 1 and not in C². The defect is mild (curvature is in L^p for each finite p), and much weaker than in the failed 4+1 lift. But the solutions are **not** examples in the smooth class.

3.3 **Smooth members** (`az_shoot.py`, `smooth_members.py`, `extra.py`) [NUMERICAL]. y\*(c_T) oscillates about 4/3 as c_T → −∞.

| member | c_T | exterior | y at the future cone | N (S²×S² symmetric) | growing rates besides 1 |
|---|---|---|---|---|---|
| 0 | −0.217635 | trapped | – | 1 | 1.5 |
| 1 | −12.78853 | trapped | – | 2 | 4.7483, 1.5 |
| **2** | −336.042 | **naked** | 1.0781 | **3** | 20.271, 4.5651, 1.5 |
| **3** | −8628.40 | **naked** | 1.3620 | **4** | 98.664, 19.282, 4.5582, 1.5 |
| 4 | −2.21344·10⁵ | naked | 1.331 | not computed | |
| 5 | −5.67794·10⁶ | naked | 1.334 | not computed | |

- *Check.* Near the static Ricci-flat cone over S²×S², perturbations behave like ρ^s with s²+3s+6 = 0. This predicts the limit ratio exp(4π/√15) = 25.6520 of successive c_T. Measured: 25.677, 25.653, 25.6521.
- The flat solution (c_T = 1/4, hyperbolic internal space) is reproduced: y\* → 0.
- *Picture.* It is the same as for the sigma model with weak gravity (Bizoń–Wasserman): a countable family, equal radii on C replace F = π/2, and the static cone replaces the equator map.

3.4 **Nakedness.** The smooth continuation through C is unique in the analytic class. Members 2 and 3: two grids and two matching points (x = 1.15 x_C and 1.3 x_C) agree in y at the future cone to 10⁻⁶ (`exterior2.log`). Outside C, y = 1−2m/r stays above 1.07, so there is no trapped sphere S²×S² in the self-similar region. "Naked" has the project meaning: the future cone is regular away from O. The end is a cone over S²×S², not asymptotically flat.

3.5 **Comparison with Christodoulou's family.** There, no smooth member is naked ([NM] 1.2). Here smooth and naked members exist. So "smooth self-similar implies hidden" is a property of the massless scalar field, and not of 3+1 scalar models with a scale-invariant potential, or of 5+1 vacuum.

## 4. Stability

4.1 **Smooth members, S²×S² symmetry** (`modes.py`, `modes.log`): spectral Newton solution and exact linearization on [0, 1.01 x_C] and [0, 1.1 x_C], two grids per member (30/45, 45/64, 64/90, 64/90 nodes). Growing rates agree to 10⁻⁴ or better for members 0 to 2, and to 4·10⁻⁴ (relative) for member 3. The time shift gives 1.0000. The unused constraint holds for the modes to 10⁻¹¹ (`check32.py`, member 0). Slowest decay: −0.147, −0.187, −0.188, −0.188.
- *Independent method* (`evans.py`): the coefficient of the rough branch p^{2−2λ} vanishes at 1.5 (member 0) and at 1.5 and 4.7483 (member 1).
- *The rate 3/2* occurs in each of the four smooth members (to 10⁻¹¹ for member 0, to 10⁻⁵ for members 1 to 3 on the finer grid). I have no proof of this. It is not a coordinate change: in this gauge only the time shift remains. Continued to other n it varies (1.44 at n = 2.1, 1.57 at n = 1.9; `cont_n.py`).

4.2 **Generic members, in their own class** (`scan2.py`, `extra.py`). A mode is a center-regular perturbation without the branch p^{2−2λ}. That branch is rougher than the background for λ > 0.

| c_T | 0.16 | 0.12 | 0.05 | −0.1 | −0.4 | −1 | −3 | −6 | −25 |
|---|---|---|---|---|---|---|---|---|---|
| rates > 0.3 | 0.963 | 1.054 | 1.180, 0.344 | 1.379, 0.442 | 1.655, 0.573 | 2.029, 0.729 | 2.801, 0.994 | 3.559, 1.208, (0.308) | 6.248, 1.831, 0.660 |

 (The tenth value of 1.7, c_T = 0.166, gives 0.947.) A winding number on 0.3 < Re λ, abs(Im λ) < 4 confirms the count for the nine tabulated values; the value in parentheses is at the edge of the contour and is not confirmed. For c_T = −0.4 and −6 the contour had one large phase step, so the count there is less certain. Rates below 0.3 are not resolved. So these values are lower bounds for N.
- *Rough perturbations [PROVED for the local exponent].* The branch p^{2−2λ} supported outside C is allowed in C^{1,α} if λ < (1−α)/2. So in C^{1,α} with α < 1 there is a continuum of growing rates 0 < λ < (1−α)/2. This is the expected blueshift instability. It is weak, and it vanishes as α → 1. **The instability of these solutions does not depend on it.**

4.3 **Perturbations that break the symmetry** (`sectors.py`, `sectors.log`). l = harmonic on the base sphere, j = harmonic on the internal sphere, R, S = radii.
- *l, j ≥ 1, axial on both spheres* (gauge invariant): h_{aā} = S²a V_aV̄_ā, D(S⁴Da) = [S⁴l(l+1)/R² + S²(j(j+1)−2)]a.
- *Axial on one sphere, trivial on the other:* D(DP/(R²S²)) = (j(j+1)−2)P/(R²S⁴), and the same with R ↔ S, j → l. The harmonics l = 1 and j = 1 are rotations and are not dynamical.
- So the masses scale like 1/S², in the same way as the solution. In self-similar units they are constant functions of x. **No long-wave limit exists, and the spectrum stays discrete.** This is the difference from Section 5.

| sector (l,j) | member 0 | member 1 | member 2 | member 3 |
|---|---|---|---|---|
| (1,1) | −0.614 | −0.685 | −0.686 | −0.686 |
| (1,2) | −1.004 ± 2.13i | −1.644 | −1.491 | −1.501 |
| (2,1) | −1.177 ± 0.98i | −1.416 | −1.509 | −1.499 |
| (0,2) | −0.924 | −1.532 | −1.377 | −1.387 |
| (2,0) | −0.997 ± 0.91i | −1.300 | −1.39 | about −1.1, not converged |

 (Largest real part, two grids.) *Check:* the equation with R and S exchanged is a different operator that is equivalent only on an exact background. Both give the same rates for members 0 and 1. For members 2 and 3 the first form loses precision for l ≥ 1, and the table uses the second form; there is no second form for (2,0). Also (2,2), (3,1), (1,3), (0,3), (3,0), and (4,0) were computed: no resolved growing rate.
- **Not computed:** the polar sectors (density-like deformations of either sphere). They can only add to N. So N ≥ 1, 2, 3, 4 stays valid for all perturbations.

4.4 **Summary for An–Zhang.** No member, smooth or not, is a stable candidate. The symmetric growing mode is the reason, not the Kaluza–Klein modes and not the blueshift.
- *Parity.* Member 3 is smooth, naked, and has N = 4, an even number. So "naked implies N odd" is false for this 3+1 system also (first shown for the sigma model in [P]). N ≥ 1 holds.

## 5. Lifted lines

5.1 **Setting.** ĝ = e^{2φ/√3}g₄ + e^{−4φ/√3}dy² with g₄, φ the echoing solution (4+1), or the T²-lift of the axion–dilaton solution (5+1). Perturbations ~ e^{iqy}. Let E be the growing mode at q = 0, rate ν (about 2.67 for Choptuik; 3.786 for axion–dilaton).

5.2 **Proposition [OUTLINED].** *For every real q there is a perturbation with w_q(T) = e^{νT}(E + O(q e^{−T})), T = −log(−t).*
*Argument.*
1. In a first-order hyperbolic form of the linearized equations and in self-similar variables, ∂_y becomes i q e^{−T}. So ∂_T w = L(T)w + i q e^{−T}𝒜(T)w, with L the operator for q = 0 and 𝒜 a bounded multiplication operator.
2. Assume (H1): the evolution of L has an exponential splitting that isolates the rate ν, on functions of finite regularity at C.
3. The extra term is integrable in T. The Lyapunov–Perron contraction on [T₀,∞) gives the solution w_q.
4. (H2): w_q can be chosen to satisfy the linearized constraints. The violation has relative size q e^{−T₀}, and it must be corrected on the initial slice. I did not carry this out.
- *Independent argument without (H2) for all q:* take data equal to the q = 0 growing data for abs(y−y₀) < δ. By finite speed of propagation the solution near (O,y₀) is exactly the q = 0 solution, if abs(t₀) is small compared with δ. Different points y₀ are independent. The transition between intervals still needs a gluing of the constraints.

5.3 **Dispersion relation.** The effective wavenumber is Q = q e^{−T}. It decreases to 0. So each mode ends with the rate ν(Q→0) = ν, whatever ν(Q) is at Q ~ 1. A large q only delays growth to T ≈ log q. This differs from the Gregory–Laflamme instability of a static string, where q is constant and short waves are stable. I did not compute ν(Q) at Q ~ 1; it does not affect the conclusion.

5.4 **Count.** For initial data with profile f(y), the growing part is e^{νT}f(y)E + e^{(ν−2)T}f″(y)E₂ + …. So f must vanish identically for the whole line to form: **infinitely many conditions.** At one point y₀ the Taylor coefficients of f have rates ν−j:

| solution | ν | growing coefficients at one point | on the whole line |
|---|---|---|---|
| Choptuik in 4+1 | 2.67 | 3 (j = 0, 1, 2) | infinite |
| axion–dilaton in 5+1, two directions y | 3.786 | 10 (j = 0 to 3) | infinite |

- This confirms "at least 3" and "at least 10" of [TC] 2.3 as counts per point. A circle instead of a line does not help: all Fourier modes grow.
- If f has a simple zero maximum at y₀, the rate ν−2 = 0.67 remains. So the solution leaves the line-symmetric state near y₀. A threshold solution without line symmetry should then appear, and it is unknown.
- *Additional modes* (twist fields, other components of the target) can only add to N.

## 6. Evidence and conclusion

6.1 **Regular center, self-similar or echoing.**

| solution | vacuum dim. | regularity at C | exterior | N | source |
|---|---|---|---|---|---|
| Rodnianski–Shlapentokh-Rothman | 3+1 | finite | naked | not known | CITED (1912.08478, 2204.09891) |
| Choptuik × line | 4+1 | smooth | naked (singular line) | infinite (≥ 3 per point) | Section 5; [TC] |
| Christodoulou × line, k² < 1/3 | 4+1 | curvature diverges on C | – | not a candidate | [AZ] |
| Cicortas: cones from Hawking–Page metrics, SO(3)×U(1) | 4+1 | interior regular; limited in the exterior | locally naked, asymptotically flat | instability **proved** (blueshift) | CITED (2209.06134, abstract) |
| Bizoń–Chmaj–Schmidt, first and second echoing solution | 4+1 | smooth | first: at the black-hole threshold; nakedness not shown rigorously | 1 and 2 | CITED through [P] |
| axion–dilaton × T² | 5+1 | smooth; future cone C¹ | naked (singular plane) | infinite (≥ 10 per point); 1 in the reduced theory | Section 5; [TC] |
| An–Zhang, generic | 5+1 | p² log p | naked for a suitable exterior | ≥ 1, usually 2 or 3 | here |
| **An–Zhang family, members 0, 1** | 5+1 | smooth | trapped | 1, 2 | here |
| **An–Zhang family, members 2, 3** | 5+1 | **smooth** | **naked** | **≥ 3, ≥ 4** | here |

6.2 **With a black hole at the start (vacuum, numerical, CITED).** These are not self-similar solutions with a regular center. But they answer the question "is the mechanism a general property of vacuum?".

| system | claim in the abstract | source |
|---|---|---|
| black string, 4+1 | naked singularity after a cascade; "Since no fine-tuning is required to excite the instability, this constitutes a generic violation of cosmic censorship" | 1006.5960 |
| thin black ring, 4+1, asymptotically flat | "first concrete evidence" of violation in asymptotically flat 4+1 | 1512.04532 |
| ultraspinning Myers–Perry, 5+1 | naked singularity in finite asymptotic time | 1702.01755 |
| collision of two stable black holes, D = 6, 7 | "there exists an open set of initial conditions"; "genuinely generic evidence" | 2011.03049 |

 These are extrapolations of simulations that stop before the pinch. No theorem exists, and the local form of the solution at the pinch is not known. The mechanism (Gregory–Laflamme) needs extended thin horizons. It is not available in 3+1.

6.3 **Answer.** *Is there a candidate for a stable smooth naked vacuum solution?*
- *Self-similar or echoing, with a regular center:* **none known.** Each example that is smooth and naked and has a computed N has N ≥ 1. The An–Zhang class contains smooth naked members, but the naked ones have at least 3.
- *In the wider sense* (open set of smooth vacuum data with a visible singularity): **yes in dimension ≥ 5**, at the level of numerical evidence.
- *Possible place that is still untested [CONJECTURE].* Reductions on S^p×S^q in higher dimension. The cone roots s²+(D−3)s+2(D−3) = 0 (D = p+q+2) are complex for D ≤ 10 and real for D ≥ 11. For D ≥ 11 the infinite oscillating family should stop, and concentration onto the static cone, not self-similar, could replace it. In related supercritical equations this change produces new blowup of another type [memory]. Its stability is not known to me for gravity.

6.4 **What the pattern suggests for 3+1 vacuum.**
- *For censorship:* in all vacuum examples with a regular center and a computed N, visibility and stability exclude each other. In the An–Zhang class the member with the smallest N is trapped, and the naked members have larger N (four members only). In the sigma model the ground state had N = 0; here the ground state already has N = 1. A reason: generic S²×S² collapse has a competing, simpler end state (the internal sphere collapses first, with a spacelike singularity) [heuristic].
- *Against a simple proof:* smooth naked vertices exist in 5+1 vacuum with a spherical-type cone (S²×S² sections, isolated point). So neither "Ric = 0", nor smoothness, nor "isolated vertex" excludes them. In 3+1 the sections of the cone are 2-dimensional. That is the property left to use.
- **No theorem on 3+1 follows from this table.**

## 7. Prior work
*Channels (30 December 2026):* INSPIRE forward citations of [AZ] (15, titles); 6 web searches; arXiv API (3 queries; two gave no result); GitHub (1, none); Zenodo (1, unrelated). Hexagon and Physics Commons were not queried. The search is short.

| source | relation |
|---|---|
| An–Zhang 1509.07956 | Section 2 |
| Cicortas 2209.06134 | 4+1 analog with symmetry SO(3)×U(1); instability proved |
| Kol hep-th/0502033; Asnin–Kol–Smolkin hep-th/0607129 | static double cone over S²×S^{D−3} as the merger solution of black strings; oscillation for D < 10. It is the limit of the smooth members here |
| Akbar–Self 2502.11428 | doubly warped vacuum metrics with Killing fields; abstract only |
| Böhm's Ricci-flat metrics on ℝ³×S² | static analog of the shrinking core [memory] |

 Not found: the logarithm at C in the An–Zhang solutions, the smooth members, their exteriors, or any growth rate. **No claim of novelty.**

## 8. Not checked
8.1 First unproved line for the smooth members: existence. A proof by shooting needs the oscillation of y\* about 4/3 as c_T → −∞.
8.2 Theorem 1: remainder terms at C after the linearization need a second reader.
8.3 Polar sectors with l ≥ 2 or j ≥ 1 for the smooth members. Members 4 and 5: no modes, exterior with one accuracy setting.
8.4 Section 5: (H1) and (H2).
8.5 The regularity of the future cone of members 2 and 3 was not computed beyond the limit of y.
8.6 The sources in 6.2 and the entry for Cicortas were read as abstracts only.

## 9. Files (`higher_dim/`, run inside with `../.venv/bin/python`)
`az_shoot.py` (interior), `sym_cone.py` (3.2), `smooth_members.py`, `extra.py` (3.3), `exterior2.py` (3.4), `modes.py`, `check32.py` (4.1; only its n = 2 block converged), `cont_n.py`, `evans.py`, `scan.py` (its own winding count is not reliable), `scan2.py` (4.2), `sectors.py` (4.3). Logs have the same names. `lit/`: [AZ] source, text of two papers by Kol and coauthors.
