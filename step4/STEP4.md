# Step 4: removal of spherical symmetry (2026-12-29)

Model: Einstein equations with a massless scalar field φ, Ric = 2 dφ dφ, 3+1 dimensions. One author, no second reader.
Mathematical labels: PROVED (short argument here or a cited theorem), HEURISTIC, UNKNOWN. "Computed" means floating point, no error bounds.
Source labels: [read] = I opened the text and read the cited passage. [abstract]. [memory] = not load-bearing. [campaign] = from the notes in this folder.

## 0. Result

1. Step 4 has two parts of very different difficulty. Part A: data without symmetry near a spherical naked solution. Part B: naked singularities far from every spherical solution.
2. A weak form of part A follows from steps 1–3 and one stability theorem for black holes (Section 1.4). It says that a spherical naked datum is a limit of open sets of censored data without symmetry.
3. The full form of part A (exceptional set of codimension ≥ 1) needs a nonlinear theorem that nobody has. The linear input is good on all smooth examples that I tested: the spherical growing rate is much larger than every nonspherical rate with ℓ ≥ 2 (Section 2.3).
4. The linear input fails for Christodoulou's family, which is not smooth at the past cone. There I computed a nonspherical growing mode with rate about 1 − k² for each tested ℓ from 2 to 16. For small k it is much faster than the spherical rate 2k². This is new to me and needs an independent check (Section 2.4).
5. Part B has no route. Steps 1–3 give no information about it.
6. The rank-one mass response does not survive as one rank-one operator. It becomes one rank-one operator per angle (Section 3).
7. Local smoothing does not supply the missing estimate (Section 4). There is one exact match of exponents in 3 space dimensions, but the resulting bound permits the event that must be excluded.
8. My probability that a proof of full step 4 (parts A and B, smooth data) comes from any route below: about 1 %.

## 1. What step 4 must prove

### 1.1 Assumed input (strongest reasonable form of steps 1–3)

Let X_s be the space of smooth, asymptotically flat, spherically symmetric data, and X the space without symmetry, both with a weighted C^m topology, m large. A datum is *censored* if its maximal development has complete future null infinity. It is *naked* if it is not censored.
- 1.1.1 For each naked d₀ in X_s, the linearized flow inside the past cone of the singularity has a growing direction that is not a symmetry. Growth is measured in T = −log(u* − u), where u is proper time at the center and u* the singular time.
- 1.1.2 Near d₀ the naked set in X_s is contained in a Lipschitz graph of codimension ≥ 1. On one side of the graph the solution forms a trapped surface.
- 1.1.3 The rate and the cone of growing data are bounded below uniformly over all naked data in X_s, after rescaling.

### 1.2 Part A

For each naked d₀ in X_s there is a neighborhood U in X such that the naked data in U have codimension ≥ 1 (or at least are nowhere dense) in U.
New unknowns: angular modes ℓ ≥ 1 of φ and gravitational-wave modes ℓ ≥ 2, of both parities. At linear order the background couples φ to the even-parity gravitational modes. The odd-parity modes decouple.

### 1.3 Part B

The same statement at naked data in X that have no spherical naked datum nearby. This needs a description of an arbitrary first singularity without symmetry. Examples of nonspherical naked solutions exist: Rodnianski–Shlapentokh-Rothman in vacuum (arXiv:1912.08478 [abstract], 2204.09891 [campaign]) and An–Wu with a scalar field, near the spherical family (2607.07134 [campaign]).

### 1.4 What follows at once from 1.1

- 1.4.1 **Statement.** Assume 1.1.2. Assume (S): every spherical solution on the trapped side settles to Schwarzschild, and its censorship is stable under small perturbations in X. Then each naked d₀ in X_s is in the closure of the interior of the censored set of X. PROVED, given (S).
- 1.4.2 Proof. Choose spherical censored d_j → d₀ from 1.1.2. By (S) each d_j has an open neighborhood V_j in X of censored data. So d₀ is in the closure of the open set ∪V_j. ∎
- 1.4.3 (S) is nonlinear stability of the Schwarzschild exterior inside the Kerr family with a scalar field, plus finite-time Cauchy stability. The vacuum version is published for slowly rotating Kerr (Klainerman–Szeftel and co-authors) and claimed in the full range by Hintz [campaign]. I did not find or search for the scalar-field version. I expect a technical extension, not a new idea.
- 1.4.4 Consequence: no open set of X around d₀ consists of naked data only. This does not show that naked data near d₀ are nowhere dense. The radius of V_j can go to zero, and the statement concerns only spherical d₀.

## 2. Part A: evidence

### 2.1 Literature

| Source | Class | Content relevant here |
|---|---|---|
| Martín-García–Gundlach gr-qc/9809059 [read] | Threshold solution, all ℓ ≥ 1, numerical | All nonspherical modes decay. Slowest: even ℓ = 2, rate ≃ −0.02 per unit T, against +2.67 for the spherical mode. They checked the lowest ℓ and argue that higher ℓ decays faster |
| Choptuik–Hirschmann–Liebling–Pretorius gr-qc/0305003 [read in part] | Axisymmetric, nonlinear numerical | Evidence for a second, slow growing mode and two centers of collapse, at large asphericity. They allow that a marginal mode is made unstable by the numerical error |
| Baumgarte 1807.10342 [read in part] | same | Small deformations: damped, as in linear theory. Large deformations: growth and evidence for two centers |
| Gundlach–Baumgarte–Hilditch 2404.15839 [read in part] | same, null coordinates | ℓ = 2 part is almost linear and decays up to asphericity 0.75 in their family. More aspherical data could not be evolved |
| Gonçalves, Zenodo 24845615 [abstract] | Even ℓ = 2, computer-assisted, conditional, unrefereed | No mode with nonnegative rate |
| Gundlach gr-qc/9906124 [read in part] | Self-similar fluid p = κρ | Growing even ℓ = 2 mode for κ > 0.49. Modes with ℓ > 2 decay |
| Li–Liu 1710.02422 [read: introduction, theorems] | Spherical singular cone, nonspherical shear on the outgoing cone | Data without a sequence of trapped surfaces are of first category, in a class with continuous shear |
| An 2401.02003 [read: introduction] | Christodoulou's solutions, exterior | Shear or ∂φ perturbation near one direction gives an apparent horizon that covers the singularity. An–Wu quote it as instability of codimension 2N for every N |
| An–Wu 2609.04723 [read: introduction] | Nonspherical self-similar scalar solutions, exterior | Trapped surface formation from data small in a scale-critical norm |
| Li–Li 2609.15107 [read: introduction] | Christodoulou's solutions, interior shear | Trapped surfaces from perturbations that tend to zero below the threshold regularity C^{k²/(1−k²)} |
| Li–Li–Zhu 2609.23357 [read in part] | Self-similar fluid | C^{1,α} instability from gravitational waves |
| Klainerman–Luk–Rodnianski 1302.5951 [read: introduction] | Vacuum | A pulse near one short null segment is sufficient for a trapped surface |

- 2.1.1 So the trapped-surface mechanism survives without symmetry. In these papers the unstable data are rough at the past cone, or lie in the exterior.
- 2.1.2 No theorem in this list treats smooth interior perturbations.
- 2.1.3 A trapped surface is not yet censorship: "it is not known" whether it implies complete null infinity outside symmetry (2609.23357 and the first footnote of 1710.02422) [read]. Near spherical solutions, (S) of 1.4 replaces this implication.

### 2.2 Why rough data have infinitely many unstable directions

- 2.2.1 On a self-similar background the cone has Ω² ~ (−u)^{k²}. A wave with singular part |v|^p at the cone (v = 0) has rate λ = 1 − (1 − k²)p, for every ℓ. The term ℓ(ℓ+1)/r² does not change the leading singular part. For the odd-parity equation (2.5) this is an exact exponent of the ODE: PROVED. For the coupled even-parity system: HEURISTIC.
- 2.2.2 λ > 0 is equivalent to p < 1/(1−k²), that is a derivative rougher than C^{k²/(1−k²)}. This is the known threshold. So below the threshold all angular modes grow at the same rate. This agrees with 2N directions for every N.
- 2.2.3 In a rough class part A is easier, because instability has infinitely many directions. In a smooth class this mechanism is absent and only discrete modes remain.

### 2.3 Computation: nonspherical rates on smooth interiors

- 2.3.1 Method. Linear perturbations with ℓ ≥ 2 in Bondi gauge at the regular center. No gauge freedom remains for ℓ ≥ 2. The five equations are in 6.2. `check_eqs.py` verifies them against the linearized Ricci tensor, symbolically, for ℓ = 2 and 3.
- 2.3.2 Rates λ (perturbation ~ e^{λT}) on the smooth self-similar interiors of COUNTING.md. Spherical rates are from that file. The translation rate 1 is omitted.

| n | k² | spherical growing rate | largest even ℓ = 2 | largest even ℓ = 3 | largest odd ℓ = 2 |
|---|---|---|---|---|---|
| 0 | 1/3 | none | 0.000 | −0.667 | −0.667 |
| 1 | 0.57613 | 1.064 | **0.189 ± 0.580i** | −0.336 | −0.346 |
| 2 | 0.69688 | 1.242 | **0.255 ± 0.783i**, 0.201 | −0.200 | −0.166 |
| 3 | 0.76559 | 1.339 | **0.296 ± 0.882i**, 0.219 ± 0.212i | −0.12 | −0.06 |
| 4 | 0.80935 | 1.399 | **0.324 ± 0.940i**, 0.25 ± 0.32i, 0.21 | −0.07 | about 0.02, not converged |

- 2.3.3 Even ℓ = 2 values agree to 0.001 between 40 and 56 nodes, except the smaller rates at n = 4. All tested modes with ℓ = 3 and 4 decay.
- 2.3.4 Checks. Flat space gives −ℓ, −ℓ−1, … The value 0 at n = 0 is the homogeneous anisotropic perturbation of homogeneous collapse. Gundlach's fluid result (even ℓ = 2 unstable for κ > 0.49, odd ℓ = 2 stable near κ = 1) agrees with n = 1, which is the κ = 1 case.
- 2.3.5 Threshold solution (`threshold.py`, 96 nodes, two phases, spectral filter):

| mode | rate here | Martín-García–Gundlach |
|---|---|---|
| even ℓ = 2 | −0.016 | −0.02 |
| even ℓ = 3 | −0.48 | −0.48 |
| odd ℓ = 2 | −0.675 | −0.67 |
| odd ℓ = 3 | −0.95 | −0.95 |

  The oscillation frequency of even ℓ = 2 also agrees (0.30 per echo). Without the filter the code has spurious growing modes that are rough at the cone and depend on the resolution. For ℓ ≥ 4 they are not removed at 96 nodes, so I give no values there.
- 2.3.6 Conclusion (computed). On these smooth interiors with n ≥ 1 the spherical direction is dominant: rates 1.06 to 2.67 against at most 0.32. Nonspherical growing modes exist for n ≥ 1, but they only raise the codimension.

### 2.4 Computation: Christodoulou's family (0 < k² < 1/3)

- 2.4.1 The background has a term |r − r_c|^{1+κ}, κ = k²/(1−k²), in rφ at the past cone r = r_c. A nonspherical perturbation moves this rough surface by an amount η(u) r_c Y_ℓ. For ℓ ≥ 2 no coordinate freedom and no translation removes η.
- 2.4.2 The null geodesic equation gives, in units of e^{λT}, λη = (1 − k²)η − (metric response)/2. So the displacement relative to r_c grows at a rate near 1 − k². PROVED for the geodesic part. The coupled mode is computed (`pinned.py`, `locus.py`, `hiN.py`).

| k² | 1 − k² | rate, ℓ = 2 | ℓ = 3 | ℓ = 4 | spherical rate, about 2k² |
|---|---|---|---|---|---|
| 0.05 | 0.95 | 0.9612 | 0.9559 | 0.9536 | 0.10 |
| 0.10 | 0.90 | 0.9195 | 0.9097 | 0.9057 | 0.21 |
| 0.20 | 0.80 | 0.8249 | 0.8105 | 0.8055 | 0.42 |
| 0.30 | 0.70 | 0.7103 | 0.7033 | 0.7015 | 0.61 |
| 1/3 (control) | 0.667 | field perturbation zero | zero | zero | |

- 2.4.3 The values agree to 4 digits for 32 to 128 nodes. At k² = 0.2 the rate is 0.8002 for ℓ = 16. The scalar perturbation and the shear of the mode are not zero for k² < 1/3. They vanish at k² = 1/3, where the background is smooth. Random smooth perturbations excite the mode.
- 2.4.4 Interpretation (HEURISTIC). After a generic smooth perturbation with ℓ ≥ 2, the ingoing cone that carries the rough term does not converge to a point. So the rough term and the past cone of the new singularity separate.
- 2.4.5 Zheng's stability theorem (2605.16235 [campaign]) is for spherical perturbations. There a shift of u* keeps the rough term on the past cone. So there is no contradiction.
- 2.4.6 Consequences. (a) For this family the spherical direction is not dominant without symmetry. (b) A result for all families cannot use one cone around the spherical amplitude direction. (c) The final state after this growth is UNKNOWN.
- 2.4.7 The next ℓ = 2 rate is not converged. It is below 0.06 at all resolutions that I ran.

### 2.5 Two short statements

- 2.5.1 **Odd parity.** Write Ψ = (−u)^{1−λ}F(x), x = r/(−u), g = e^{2β}, ḡ/g = 1 − 2m/r. On a self-similar interior
 ((ḡ − 2x)F′)′ + 2(1 − λ)F′ = gWF/x², W = ℓ(ℓ+1) − 6m/r.
 **Statement.** For ℓ ≥ 2 no real λ in [k², 1) has a solution that is regular at the center and C¹ at the past cone with (ḡ − 2x)F″ → 0. PROVED.
- 2.5.2 Proof. No trapped surface gives 2m/r < 1, so W > 0. F ~ x^{ℓ+1} > 0 at the center. At a first zero of F′, (ḡ − 2x)F″ = gWF/x² > 0, which is impossible. So F, F′ > 0 up to the cone. At the cone ḡ = 2x and ḡ′ = 2k², so 2(k² − λ)F′ = gWF/x² > 0. So λ < k². ∎
- 2.5.3 So real odd modes grow more slowly than k², and the spherical rate 2k² is larger. Complex λ and even parity are not covered.
- 2.5.4 **Combined cone.** Let P be the linear map over one period on a spherical background. It preserves each ℓ. Let q₀ be a quadratic form on the ℓ = 0 part with q₀(Pf₀) ≥ t q₀(f₀) + mN₀(f₀), m > 0, and let N₁ be a norm squared on ℓ ≥ 1 with N₁(Pf₁) ≤ ρ²N₁(f₁). If ρ² < t, then q = q₀ − M N₁ satisfies q(Pf) ≥ t q(f) + mN₀(f₀) + M(t − ρ²)N₁(f₁) for every M > 0. So the spherical cone extends to a cone without symmetry. PROVED (one line).
- 2.5.5 On the threshold solution √t is about 44 per half echo (STRUCTURAL_CONE.md) and the ℓ ≥ 2 spectral radius is about 0.97, if the values for higher ℓ in 2.1 hold. The ℓ = 1 translation mode has multiplier 5.6. So a suitable norm for one background exists, given a bound that is uniform in ℓ. An explicit norm is not computed.

## 3. The mass response without symmetry

- 3.1 **Raychaudhuri equation** on an outgoing cone, affine parameter s, generator L, expansion trχ, shear χ̂:
 d(trχ)/ds = −½(trχ)² − |χ̂|² − 2(Lφ)².
 Both sources have one sign. This is the only positivity that survives completely.
- 3.2 **First variation at a spherical background** (χ̂ = 0), at each angle ω:
 r² δtrχ(s, ω) = r² δtrχ(s₀, ω) − 4∫ r² (Lφ)(Lδφ)(s′, ω) ds′. PROVED.
- 3.3 So the response at one angle is one linear functional of δφ(·, ω). On all angles it is (rank one in s) ⊗ (identity in ω). Its rank is infinite. PROVED. So "rank one along the amplitude direction" fails as a statement about one operator.
- 3.4 Expand in ℓ. Each (ℓ, m) component has the same functional. Only ℓ = 0 returns to the amplitude direction. For ℓ ≥ 1 the feedback competes with the angular term ℓ(ℓ+1)/r². The computation in 2.3 says that it loses for ℓ ≥ 3 and can win weakly for ℓ = 2.
- 3.5 **Shear** enters 3.2 only at second order: −∫r²|δχ̂|² ds ≤ 0. So a small shear perturbation of either sign helps focusing. It gives no linear growing direction. The rough-data theorems use this term multiplied by the blueshift factor.
- 3.6 **Hawking mass** m_H is one number per sphere. Its first variation at a spherical background is rotation invariant, so it vanishes on ℓ ≥ 1. PROVED. So the rank-one statement holds for m_H at first order, but m_H sees no nonspherical mode and its equation does not close.
- 3.7 Monotonicity of m_H along a cone needs a special foliation or a sign of terms with torsion and Gauss curvature [memory]. A pointwise mass aspect has no sign in general. A local mass that is monotone and controls the solution at critical scaling is UNKNOWN. **This is the first failing step of the direct analog.**
- 3.8 Near a spherical background the correct replacement is 2.5.4: rank one for ℓ = 0, plus smaller growth for ℓ ≥ 1. Far from spherical symmetry I found no analog.

## 4. Local smoothing, restriction, Kakeya

### 4.1 Where concentration of waves matters

A regularity criterion at a first singularity needs a statement of this type: if a scale-invariant quantity is small near a point e, then e is regular. In a small ball B_r one must bound the energy E(B_r) of waves from all directions by a small multiple of r. This is the place where a bound on many directions could enter.

### 4.2 An exact match of exponents, and why it is not sufficient

Let ψ stand for a component of ∂φ, for free waves in ℝ³, frequency about N = 1/r. L^p norms are in space.
- 4.2.1 E(B_r)/r ≤ C‖ψ(t)‖²_{L³(B_r)}. PROVED (Hölder). The scale-invariant exponent is p = 3. The local smoothing exponent p_c = 2n/(n−1) is also 3 for n = 3. For other n the two numbers n and 2n/(n−1) differ.
- 4.2.2 The theorem (OpenAI, "Local smoothing for the Euclidean wave equation", Theorem 1.2; abstract, Theorem 1.1, and part of the introduction [read], the rest through the campaign note) gives ∫₁²‖ψ(t)‖³_{L³} dt ≤ C log²(N)‖ψ(0)‖³_{L³}.
- 4.2.3 So the set of times t in [1, 2] at which some ball has E(B_r) ≥ ηr has measure ≤ Cη^{−3/2} log²(1/r)‖ψ(0)‖³_{L³}. PROVED, given 4.2.2 and frequency localization.
- 4.2.4 This is sharp up to the logarithm. Take a spherical shell of thickness r and amplitude 1 at distance 1. Then ‖ψ(0)‖³_{L³} ~ r. At the focus E(B_r)/r ~ 1 for a time of about r. PROVED (scaling).
- 4.2.5 So data that are arbitrarily small in L³ can focus enough to make a trapped surface. An average in time does not see an event of duration r. A first singularity is such an event at every scale. **So local smoothing cannot exclude it.**
- 4.2.6 For data in the L²-based critical norm the bound at every time is simple: sup_t E(B_r)/r ≤ C‖ψ(0)‖²_{Ḣ^{1/2}}, by the Sobolev embedding Ḣ^{1/2} ⊂ L³ and conservation. PROVED. No information on directions is necessary.
- 4.2.7 This agrees with Luk–Moschidis (2204.09855 [read: Theorem 1.1]): initial data close to Minkowski data in the Besov norm B^{3/2}_{2,1} contain no trapped surface. The controlling norms are L²-based.

### 4.3 The estimate that is needed

- 4.3.1 Bilinear L² estimates for ∂φ·∂φ type products on a background with curvature only in L² at critical or near-critical scaling. The bounded L² curvature theorem (1204.1767; overview 1204.1772 [read: introduction]) proves these at H² data. Scaling is H^{3/2}, half a derivative lower. The authors say that L² curvature is necessary for the injectivity radius of null cones.
- 4.3.2 The same text says that for these equations "the only norms which can propagate the regularity properties of the data are necessarily L² based". Local smoothing is an L^p estimate with p > 2 for data. So it cannot be iterated in the Einstein equations.

### 4.4 Transfer to curved backgrounds

- 4.4.1 For smooth variable coefficients in 3 dimensions the full gain is true for p ≥ 10/3 (Gan–He–Li–Wu 2502.05973, as quoted in the OpenAI paper [read]). Some metrics require p ≥ 10/3 (Minicozzi–Sogge, same source). So the statement at p = 3 is false for general metrics.
- 4.4.2 Euclidean-type bounds for the related tube maximal function are unstable: arbitrarily small metric perturbations destroy them in the range in Minicozzi–Sogge Theorem 2, as quoted in 1705.02183 [read]. Positive results exist for constant curvature (2503.11574, 2612.07316 [abstract]). In a stability problem without symmetry the metric is a general perturbation. This is the unfavorable case.
- 4.4.3 The conserved current of the proof needs constant coefficients: an exact complex translation and exact zero divergence. A curvature term gives an error. Near a singularity of scale r the curvature is about r^{−2}, so the error has the same size as the main term. HEURISTIC.
- 4.4.4 The proof also needs a positive determinant structure built from the complete tensor. I see no analog for the coupled system. UNKNOWN.

### 4.5 Rating

- Direct use of the flat theorem in step 4: 1 %.
- Use of the method (current plus Monge–Ampère equation) on a self-similar background: 1 to 2 %.
- A role in a side result, for example the size of the set of concentration times for semilinear waves without gravity: 20 %.

## 5. Candidate routes

Probability = my estimate that the full list of lemmas can be proved as stated. It assumes 1.1.

### 5.1 Route 1: dominant spherical direction near smooth spherical naked solutions (part A only)

1. Weak form 1.4 with (S). Nearest theorem: nonlinear stability of slowly rotating Kerr in vacuum. Probability 80 %.
2. For one background: a bound for the ℓ ≥ 1 linear flow, uniform in ℓ, with ρ² < t in 2.5.4. Nearest: gr-qc/9809059 (numerical), Zenodo 24845615 (conditional). A computer-assisted proof is realistic for the threshold solution.
3. **First lemma that nobody knows how to prove.** Let d₀ be any smooth spherical naked datum. Then the linear flow on ℓ ≥ 1 inside the past cone, modulo translations, grows strictly slower than the spherical growing direction, uniformly in ℓ and in T. Step 1 gives no information on ℓ ≥ 1, and the background need not be self-similar or periodic.
4. Nonlinear cone: if d₁ − d₂ is in the combined cone, the two solutions separate until one leaves the neighborhood of the spherical background. Obstacle: the equations are quasilinear, the cone norm has no spare derivative, and the past cones of d₁ and d₂ differ (compare 2.4).
5. Exit: the solution that leaves on the trapped side is censored, by (S) uniformly after rescaling.
- Probability for all smooth spherical naked data: 15 %. For the threshold solution alone: 45 %.
- Nearest published theorems: Li–Liu 1710.02422 and Li–Li 2609.15107 (rough data).
- Cheap test that could refute lemma 3: an ℓ ≥ 1 rate above the spherical rate on a smooth interior. Done here for five interiors, ℓ = 2 to 4, and for ℓ = 2, 3 on the threshold solution. Not refuted. Refuted for the rough family (2.4).

### 5.2 Route 2: rough exterior perturbations at a general singular cone (parts A and B in a rough class)

1. **First lemma that nobody knows how to prove.** Extension principle without symmetry: if the past cone of a first singular point has bounded scale-invariant geometry and finite total blueshift, then the point is regular. Known only in spherical symmetry (An–Chen–He 2610.20469 and 2612.33501 [campaign]).
2. With infinite blueshift, existence for rough outgoing data up to the region where trapping occurs. Nearest: An–Wu 2609.04723 (one self-similar class).
3. Trapped surface from a pulse near one angle. Nearest: 1302.5951, 2401.02003.
4. Trapped surfaces near every singular point imply complete null infinity. UNKNOWN; ROUTES.md 2.5.2.
- Probability: 5 % for a C^{1,α}-type class. Below 1 % for smooth data, because the blueshift does not act on smooth perturbations at the cone.
- Cheap test for lemma 1: linear homogeneous vacuum fields of the critical degree, for ℓ = 2 to 10. A nonzero solution that is smooth at the center and at the cone would refute the self-similar case. ROUTES.md 4.2.1 expects none. I did not run it.

### 5.3 Route 3: blow-up limits and critical regularity (part B, smooth data)

1. **First lemma that nobody knows how to prove.** A regularity theorem at critical scaling: a scale-invariant quantity Q exists such that small Q on the past of a point implies regularity there. Q itself is unknown.
2. Rescaled solutions at a first singularity converge to a nontrivial limit. Needs compactness and a monotone quantity.
3. Every limit has a growing direction. This is steps 1–3 without symmetry.
4. Growth in the limit implies nonlinear instability of the original solution.
- Probability: below 1 %.
- Nearest theorem: bounded L² curvature, half a derivative above scaling. Counter-indication: Luk–Moschidis announce norm inflation close to scaling (ROUTES.md 3.2.2 [campaign]).
- Cheap test: 4.2.4 already refutes the choice Q = L³ norm of ∂φ. For any other proposed Q, evaluate it on the same focusing shell. This takes minutes by hand.

### 5.4 Ranking

| Rank | Route | Covers | Probability |
|---|---|---|---|
| 1 | Route 1 | Part A, smooth | 15 % (45 % for the threshold solution, 80 % for the weak form) |
| 2 | Route 2 | Parts A and B, rough class | 5 % |
| 3 | Route 3 | Part B, smooth | < 1 % |

A possible warning for part B: the even ℓ = 2 rate of the threshold solution is only −0.016. If the cubic self-interaction of this mode has the destabilizing sign, a nonspherical threshold solution exists at finite amplitude. Baumgarte's results are compatible with this. 2404.15839 sees no nonlinear effect up to 0.75. HEURISTIC. Such a solution would have more growing directions, so it would not refute censorship. It would show that part B is not empty at the threshold.

## 6. The most informative cheap test

### 6.1 Question

Is the nonspherical growing mode of Section 2.4 real? It decides if Christodoulou's family, the main rigorous family of spherical naked solutions, has a dominant spherical direction. If it is real, step 3 cannot be extended without symmetry for that family, and lemma 5.1.3 must be restricted to solutions that are smooth at the past cone. It also gives a new statement: linear instability of Christodoulou's solutions under smooth nonspherical perturbations.

### 6.2 Equations

Metric: −(V/r)e^{2β}du² − 2e^{2β}du dr + r²h_AB(dx^A − U^A du)(dx^B − U^B du). Let q_AB be the round metric, Y = Y_ℓ0, L = ℓ(ℓ+1), g = e^{2β}, Y_AB = D_A D_B Y + ½L q_AB Y. Perturbations: δφ = pY, δβ = bY, δV = vY, U^A = U D^A Y, δh_AB = J Y_AB.
- (a) b_r = r φ_r p_r
- (b) (r⁴U_r/g)_r = 2r⁴(b/r²)_r − r²(1 − L/2)J_r + 4r²φ_r p
- (c) v_r = 2bg + ½g[½L(L−2)J + 2Lb] − (L/(2r²))(r⁴U)_r
- (d) r(rJ)_{ur} = ½(rV J_r)_r + 2gb − (r²U)_r
- (e) 2r(rp)_{ur} = (rV p_r)_r + (r v φ_r)_r + L r²U φ_r − L g p

Center conditions: p, J ~ r^ℓ; b, v ~ r^{ℓ+1}; U ~ r^{ℓ−1}; no free constants for ℓ ≥ 2.
Background: x = r/(−u), φ = χ(x) − k log(−u), θ = xχ′, V/r = ḡ, and
g′ = gθ²/x, ḡ′ = (g − ḡ)/x, (x − ḡ/2)(θ′ + θ/x) = (g − ḡ)θ/(2x) − k, g(0) = ḡ(0) = 1, θ ~ kx. The cone is ḡ(x_c) = 2x_c.

### 6.3 Procedure

1. Write new code. Do not use `pinned.py`. Use finite differences or finite elements on ingoing null rays, in the time domain. Follow about 2000 rays. Place one ray exactly on the rough surface.
2. Solve for the total p. Do not subtract η. Differentiate p across the rough ray one-sidedly only.
3. Compute the background without the assumption of smoothness at the cone. Use the variable |x − x_c|^{1/(1−k²)} or a grid graded toward the cone.
4. Data at T = 0: p = r²(1 − r/r_c)² for ℓ = 2, J = 0. Second data: p = 0, J = r².
5. Evolve to T = 8. Record log|p| and log|J| at r/r_c = 0.3 and 0.5, and log of the displacement η of the ray that starts at r_c.
6. Fit the slopes on 4 ≤ T ≤ 8 for k² = 0.05, 0.1, 0.2, 0.3, ℓ = 2 and 3, with three resolutions.
7. Control 1: k² = 1/3. Here p and J must not grow, although η grows at rate 2/3. Control 2: k² = 0.57613 on the smooth interior must give 0.189 with frequency 0.580.

### 6.4 Decision

- Confirmed if the slopes of p and J are 0.961, 0.919, 0.825, 0.710 for ℓ = 2 within 0.02, and both controls pass.
- Refuted if the slopes of p and J are below 2k² + 0.05 at k² = 0.05 and 0.1. Then 2.4 is an error of my reduction and Route 1 has no known linear counterexample.
- Time: minutes on a desktop computer. No paid compute.

## 7. Not checked

1. All computations are floating point, by one author. The even-parity equations are verified symbolically for ℓ = 2, 3 only. The odd-parity equation is my derivation; it is tested by flat space and by the comparison in 2.3.5.
2. Polar ℓ = 1 modes. ℓ ≥ 4 on the threshold solution.
3. In 2.4: the linear mode has a term more singular than the background at the cone, because the rough surface moves. The function class in which "small perturbation" is meant must be fixed before any claim. A literature search for this mode was not made.
4. The scalar-field version of (S).
5. Texts not opened: 1912.08478 beyond the abstract, 2607.07134, Christodoulou's 2008 monograph, An–Luk, Minicozzi–Sogge, Hintz.
6. All probabilities are judgment.

## 8. Files (`step4/`, own `.venv`)

check_eqs.py (symbolic check, log), modes.py and run.py (2.3.2, run.log; its even-parity lines for k² < 1/3 are not valid because the rough surface is not treated), pinned.py, hiN.py, locus.py (2.4, logs), threshold.py (2.3.5, run with ../feedback/.venv/bin/python, arguments: 200_0.35_3.0 96 3 1000 8; threshold_filter.log holds all filter settings).
