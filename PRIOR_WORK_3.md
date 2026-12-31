# Prior-work search 3: amplitude monotonicity, convexity, trapping criteria, second echoing solution, and K₂ (2026-12-29)

## 0. How to read this file

- [R] = I opened the source and read the cited passage. [T] = I searched the full text and read the hits. [A] = abstract, record page, or README only. [S] = search summary only. [I] = my own inference; no second reader checked it.
- UNVERIFIED = I could not open the source.
- Verdicts for us: **ANTICIPATES** = the source states our claim. **PARTIAL OVERLAP** = it states a part, or a close analog. **RELATED TOOL** = usable, but not our claim. **NO OVERLAP**.
- No verdict says that a proof or a computation in a source is correct.
- "Found nothing" means: not found by the searches in Section 8. It does not mean new.
- "The model" = spherically symmetric Einstein–massless real scalar field in 3+1 dimensions.

## 1. Summary

| Question | Answer | Closest source |
|---|---|---|
| 1. Monotone in the amplitude; one threshold per family | Not proved, not refuted, and not found as a precise conjecture in the model. It is a published expectation. Re-entrant windows exist in other models. | Gundlach–Hilditch–Martín-García 2507.07636; Widdicombe–Helfer–Lim 1910.01950 |
| 2. Convex or star-shaped dispersing set | Found nothing in the model. The analog is **true** for positive heat-equation data and **false** for sign-changing data. Numerics for the cubic Klein–Gordon equation contradict it. | Cazenave–Dickstein–Weissler; Donninger–Schlag 1011.2015 |
| 3. Trapping criteria | All are sufficient conditions on an annulus. None gives "just beyond the dispersal boundary" for general smooth data. Near the known threshold solution, such statements are claimed. | Matuzas; Kuang; Tunguz |
| 4. Second echoing solution | **ANTICIPATED.** A public repository has it, with the same period, since 2026-12-25. It also has the third one. | Moinvaziri, GitHub nmoinvaz/choptuik-large-d |
| 5. Formula for K₂ | The exact formula was not found. A close bound with the same type of double integral is published. | Shen–Wan 2611.34283 |

1.1 **The most important result is in Section 5.** Our second echoing solution is not new. The same repository also anticipates two older results of this project: the infinite sequence of smooth self-similar interiors, and their mode counts.

1.2 **The convexity statement (C1) of PAIRING.md 7.1 has no competitor that I found.** The analogs show that it cannot follow from a general principle. A proof must use something specific to gravity.

## 2. Question 1: monotonicity in the amplitude, and one threshold per family

### 2.1 In the model

| Source | What is stated | Status | Verdict |
|---|---|---|---|
| Gundlach, Hilditch, Martín-García, "Critical Phenomena in Gravitational Collapse", arXiv:2507.07636 (2025) [T], the part on the scalar field before equation (34) | Typical families "cross the threshold only once". The authors take this as an indication that the threshold is a smooth submanifold. The 2007 review 0711.4620 has the same sentence. | Empirical | PARTIAL OVERLAP: the expectation is known. It is not a theorem |
| Matuzas, "Choptuik's mass law for a Gaussian pulse", Zenodo 25605047 (2026-12-24) [R: Theorem 1, the entry theorem, and the scope text] | Exactly one critical amplitude in each of four given small intervals, for four explicit analytic pulses on a cone. Larger amplitude gives a marginal sphere. Smaller amplitude gives a regular solution. The scope text says that the theorem "does not exclude critical amplitudes elsewhere". | Computer-assisted, AI-produced, not refereed | PARTIAL OVERLAP: the only one-crossing theorem found for explicit pulses, and it is local in the amplitude |
| Tunguz, "A spherical threshold for scalar collapse and the final Bondi mass", alphaXiv 2612, doi 10.83249/cmmy-xs58 (2026-12-26) [A] | One smooth asymptotically flat Cauchy family. In a parameter window of width about 6·10⁻⁹⁰, the value 0 is the unique threshold. Negative side: dispersal. Positive side: trapped sphere. | Under hypotheses H1–H4; not refereed | PARTIAL OVERLAP: local only |
| Kuang, physics-commons issue 8444 (2026-12-26) [T: issue text] | Dispersal on one side and black holes on the other side of a C¹ hypersurface, for C^k data (k ≥ 3) near the known threshold solution | Computer-assisted; "no human has read it" | PARTIAL OVERLAP: local only |
| Hernanz, "Critical collapse of a scalar field: the Choptuik solution, its unstable mode and the threshold hypersurface", GitHub marcoshernanz/critical-collapse [R: introduction] | Threshold hypersurface near the known solution. He leaves open which side collapses. | Computer-assisted, not refereed | PARTIAL OVERLAP: local only |
| Redondo-Yuste, Aurrekoetxea, arXiv:2607.27343 (2026) [A] | Perturbation theory around flat space, up to next-to-next-to-leading order, as the amplitude grows | Numerical | RELATED TOOL |
| Bambague, Bezares, Clough, Tobias, arXiv:2610.01964 (2026) [A] | A **line** of critical solutions in a two-parameter plane, found by automatic differentiation | Numerical | RELATED TOOL for tests of convexity |

I found no statement about monotonicity of ∂_v r, of the blueshift integral, or of the mass in the amplitude.

### 2.2 Reports of several thresholds, windows, or non-monotone outcome in other models

| Source | Model | Report | Verdict |
|---|---|---|---|
| **Widdicombe, Helfer, Lim, arXiv:1910.01950 (2019)** [R: abstract, Figure 1 caption, discussion] | Two boosted oscillatons of a massive real scalar field, head-on, no spherical symmetry | A true re-entrant window. Along the boost parameter: black hole at zero boost, then no black hole, then black hole at large boost. The authors call it a "stability band". The critical point is near compactness 0.07. | PARTIAL OVERLAP: refutes one threshold per family in a close matter model. The parameter is a velocity and not a pure amplitude |
| Bizoń, Rostworowski, arXiv:1104.3702; Santos-Oliván, Sopuerta, arXiv:1511.04344 and 1603.03613 [A] | Massless field with Λ < 0 | An infinite-looking series of critical amplitudes along one family. Each is the limit of data that bounce n times before collapse. Mass gap between branches. All sides collapse in the end. | PARTIAL OVERLAP: the horizon mass is not monotone. Dispersal does not re-enter, because the boundary reflects |
| Cai, Yang, arXiv:1602.00112; Cai, Ji, Yang, arXiv:1609.02804 [A] | Charged or neutral massless field with a reflecting wall | The same series of critical points, gapped and gapless | PARTIAL OVERLAP, same limit |
| Okawa, Cardoso, Pani, arXiv:1311.1235 (2013) [T] | Massive real field, asymptotically flat, spherical | For a wide pulse, as the amplitude falls: prompt collapse, delayed collapse, oscillating star, dispersal. So there are several transitions on one ray, in a fixed order. No re-entry is reported. | PARTIAL OVERLAP |
| Brady, Chambers, Gonçalves, gr-qc/9709014 [A] | Massive real field, spherical | Two types of threshold. The type depends on the pulse width. | RELATED TOOL |
| Kelson-Packer, Belz, arXiv:2108.06355 [A; read in part for SCAN.md 4.2] | Massless plus massive field, spherical | Two-parameter plane. SCAN.md 4.2: dispersal where both amplitudes exceed their separate critical values. | PARTIAL OVERLAP: evidence against convexity or monotonicity with two fields |
| Kain, arXiv:1905.04355 [A] | Magnetic monopoles, spherical | Two critical solutions, each with its own exponents | RELATED TOOL |
| Choptuik, Hirschmann, Marsa, gr-qc/9903081; Rinne, arXiv:1409.6173; Maliborski, Rinne, arXiv:1712.04458 [A] | Einstein–Yang–Mills, spherical | Extra critical transitions **inside** the black-hole regime. They disappear in the general ansatz. | RELATED TOOL |
| Noble, Choptuik, arXiv:1512.02999 [T] | Fluid stars, spherical | Large scan of two parameters. The phase regions are almost homogeneous. Three runs of a different type lie near the threshold; the authors suspect numerical artifacts. | RELATED TOOL |
| Cownden, Deppe, Frey, arXiv:1711.00454 [T] | Massive and massless fields with Λ < 0, 4+1 | "non-monotonic" and possibly chaotic horizon formation times as a function of the amplitude, also for a massless field | PARTIAL OVERLAP: refutes monotone arrival times with a reflecting boundary |
| Uehara and others, arXiv:2401.06329 [A] | Radiation fluid, cosmological | Above threshold, the black-hole mass can decrease with the amplitude | RELATED TOOL |
| Szybka, Chmaj, arXiv:0711.4612; Bizoń, Chmaj, Schmidt, gr-qc/0608102 [R] | Vacuum, 4+1, two functions | Fractal boundaries **within** the critical surface, between copies of the critical solution. The surface between dispersal and black holes is a curve in their two-parameter plane. | NO OVERLAP with re-entry. Do not cite it as a fractal black-hole threshold |
| Honda, arXiv:1006.2421; Campos and others, arXiv:2611.37463 [A] | Scalar field with a double well, flat space | Fractal boundaries or infinitely many "resonance windows" along one family | PARTIAL OVERLAP: re-entry in a semilinear model |
| Günther and others, arXiv:2009.08163; Andréasson, Rein, gr-qc/0601112; Olabarrieta, Choptuik, gr-qc/0107076 [A] | Einstein–Vlasov, spherical | One threshold per family, with a static intermediate state. Perturbed steady states collapse, oscillate, or disperse. | RELATED TOOL |
| Angelopoulos, Kehle, Unger, arXiv:2603.10378 [T] | Charged, neutral scalar field, near Reissner–Nordström | The local threshold is a C¹ leaf. Scaling laws need a **transversal** crossing. For general families they define p\* as a supremum, so several crossings are allowed. | RELATED TOOL |
| Cicortas, Rodnianski, arXiv:2612.15843, Theorem 1.1 [R] | 2+1, Λ < 0 | Explicit families: λ < 0 regular, λ = 0 locally naked, λ > 0 trapped, for small λ. Section 1.3 draws the moduli space with one codimension-one threshold and calls it a conjecture. | PARTIAL OVERLAP: the only rigorous crossing with C³ data, in another dimension |

### 2.3 Bottom line for question 1

- Found nothing for the model itself that states (M1), (M2), (M3), (E), or an equivalent.
- "One crossing per family" is an old empirical statement. We must cite the review for it.
- One-crossing statements in small amplitude windows were claimed in December 2026.
- In other matter models re-entrant windows are real. So a proof of (M3) must use the massless field and the spherical symmetry.

## 3. Question 2: convexity or star shape

### 3.1 In the model

Found nothing. Queries for "convex", "concave", "star-shaped", or "convexity" with trapped surfaces, collapse, dispersal, area radius, or the Raychaudhuri equation gave no relevant paper. The review 2507.07636 uses "convex" only for the solutions of a Hamilton–Jacobi type equation.

Openness of the dispersing set is known in some classes. Kilgore, arXiv:2108.13377, Corollary 1.2 [R: statement], and Luk–Oh, arXiv:2108.13379 [A], give an open set of large dispersing data without symmetry. Verdict: RELATED TOOL.

### 3.2 Analogs

| Source | Equation and data | What is known | Verdict |
|---|---|---|---|
| P.-L. Lions, "Asymptotic behavior of some nonlinear heat equations", MRC Report 2134 (1980) [S; UNVERIFIED: the file could not be opened] | Heat equation with convex nonlinearity | The set of data with bounded global solutions is an unbounded convex set that contains 0 | **PARTIAL OVERLAP: the exact analog of our 7.2.1** |
| Marino, Pacella, Sciunzi, arXiv:1306.1417, Introduction [R] | u_t = Δu + abs(u)^{p−1}u, bounded domain, Dirichlet | For nonnegative data the global set is star-shaped, and "indeed it is a convex set". The maximum principle gives one threshold on each ray. | PARTIAL OVERLAP |
| Cazenave, Dickstein, Weissler, Math. Ann. 344 (2008) 431; J. Math. Anal. Appl. 360 (2009) 537 [the first through 1306.1417; the second S]. Also "Structural properties of the set of global solutions of the nonlinear heat equation" (2010) [title only] | Same, ball, **sign-changing** data | Let w be a radial sign-changing stationary solution. Then λw blows up for λ slightly above 1 **and** slightly below 1. So the global set is not star-shaped. | **PARTIAL OVERLAP: refutes the analog for data with both signs** |
| Dickstein–Pacella–Sciunzi arXiv:1304.2571; De Marchis–Ianni arXiv:1403.0115; Ianni–Musso–Pistoia arXiv:1405.2166 [A]; Marino–Pacella–Sciunzi, Theorem in 1306.1417 [R: introduction] | Dimension two, non-radial, critical exponent, and general domains | The same failure | PARTIAL OVERLAP |
| Quittner, Souplet, arXiv:2504.11813 [T]; Souplet, arXiv:1604.01667 [T] | Superlinear heat equations | Behavior on and below the threshold, by comparison and convexity of the nonlinearity | RELATED TOOL |
| **Donninger, Schlag, arXiv:1011.2015 (2010), Sections 1 and 3** [R] | Cubic focusing Klein–Gordon equation, 3 dimensions, radial | Lemma 1.2: the scattering set is open and path-connected and contains a ball about 0. Section 3 (numerical): planar sections have thin "spikes", "bubbles", filaments, and pairs of disjoint pieces. | **PARTIAL OVERLAP: numerics against convexity.** Some sections with disjoint pieces are planes through 0. A star-shaped set has only connected sections of this kind. So the numerics also contradict star shape [I] |
| Krieger, Nakanishi, Schlag, arXiv:1209.0347 [T] | Quintic wave equation | A Lipschitz hypersurface near the ground state separates scattering and blow-up. No convexity. | RELATED TOOL |
| Payne–Sattinger and Kenig–Merle sets [A, S, and I] | Energy below the ground state | The stable set is star-shaped about 0. This is elementary: along a ray the energy increases up to the first zero of the sign functional [I]. I found no source that states convexity or its failure. | RELATED TOOL |
| Bizoń, Chmaj, Tabor, math-ph/9912009; Bizoń, math-ph/9910026 [A]; Anonymous, Zenodo 25704856 (2026-12-28) [A] | Wave maps into the three-sphere | The threshold is the stable manifold of the first excited solution, now claimed as a local theorem. No shape statement. | RELATED TOOL |

### 3.3 Bottom line for question 2

- Found nothing in the model after about 30 queries on this subject, including the analogs.
- 3.3.1 **Warning.** In both semilinear models with data of both signs, convexity fails. The reason in the heat equation is a stationary solution that changes sign. The model has no nontrivial regular static asymptotically flat solution, so this mechanism is absent [I]. The echoing solutions change sign in time. They are the natural place to test (C1).
- 3.3.2 The spikes of Donninger–Schlag come from two threshold states, +Q and −Q. The model has φ → −φ and time shifts of the echo, and also a second echoing solution. A search for a violation of (C1) should use planes spanned by data near the first and the second echoing solution [I].
- 3.3.3 If (C1) is proved, cite Lions and Cazenave–Dickstein–Weissler for the idea of a convex global set.

## 4. Question 3: trapped-surface criteria, and regularity of the perturbations

### 4.1 Exact criteria

Notation: S₁ and S₂ are two spheres on one outgoing cone, with radii r₁ < r₂ and masses m₁, m₂.

| Source | Exact criterion | Data class | "Just beyond dispersal" for smooth data? |
|---|---|---|---|
| Christodoulou, Comm. Pure Appl. Math. 44 (1991) 339 [as restated in Christodoulou 1999, Theorem\*, read] | δ₀ = r₂/r₁ − 1, η₀ = 2(m₂−m₁)/r₂. If δ₀ ≤ c₀ ≤ 1/e and η₀ > c₁δ₀ log(1/δ₀), then S₂'s ingoing cone meets an apparent horizon before S₁'s ingoing cone reaches the center. | Strong or bounded-variation solutions; no smallness of the rest | No |
| Christodoulou 1991, explicit form, restated in An–Lim, arXiv:2005.04090, Theorem 1.1 [R] | η₀ > E(δ₀), E(x) = x(1+x)⁻²[ln(1/(2x)) + 5 − x]. **Their restatement defines η₀ = (m₂−m₁)/r₂ and divides δ₀ by r₂.** Check the 1991 paper before use; the two restatements differ. | Same | No |
| An–Lim, Theorem 1.2 [R] | Minkowski data on the inner ingoing cone: η₀ > (9/2)δ₀ is enough. No logarithm. | Characteristic | No |
| An–Tan, arXiv:2402.16250v2, Theorem A.1 [R] | η₀ > 2δ₀/(1+δ₀) + δ₀/(1+δ₀)·log(1/δ₀), δ₀ in (0,1). Short new proof. Theorem 4.1 is the charged version, with the reduced mass ratio. | BV and absolutely continuous | No. "Sharp" means the order in δ₀ |
| Costa, arXiv:2005.03434, Theorem 1 [R] | Λ > 0, renormalized mass: η₀ > c₁δ₀ log(1/δ₀), δ₀ < δ₁, r₂ < Λ^{−1/2} | Smooth | No |
| Cicortas, arXiv:2605.19143, Theorem 1.3 [R] | 2+1, Λ < 0: η₀ > δ₀ for small δ₀, with mass at least 1 on the inner cone | C^k, k ≥ 2 | No |
| Li, arXiv:2508.07655, Theorems 3.1 and 3.2 [R: statements in part] | Trapping from an L² lower bound on r∂_vφ − φ-type data against a power of abs(u₁), when Ω₀² ≤ abs(u₁)^p on the inner cone | Rough outgoing data; C¹ after a cutoff | No |
| An–Luk, arXiv:1409.6270 [A] | Vacuum, no symmetry, scale-critical lower bound on the shear | Short pulse | No |
| An–Zhang; Kommemi | Not opened in this search. Kommemi's work is on extension and global structure [memory]. | — | UNVERIFIED |
| Shiromizu, Izumi, Yoshida, arXiv:2611.02569 (2026) [A] | Flux criterion for short pulses, general matter | Assumes a hierarchy in the pulse width | No |
| Athanasiou–Mondal–Yau, arXiv:2608.09746 [A] | Einstein–Yang–Mills, spherical, nontrivial incoming data | Characteristic | No |
| Yu, arXiv:2611.14315 [A] | Smooth Cauchy data for the massive field that are untrapped, with 2m/r arbitrarily small at first, and that form trapped surfaces | Construction, not a criterion | No |

Verdict for all of 4.1: RELATED TOOL. An–Tan Theorem A.1 is the cleanest explicit form in the model.

### 4.2 Conditions for dispersal, and extension

| Source | Exact condition | Verdict |
|---|---|---|
| Luk–Oh–Yang, arXiv:1605.03893, Theorem 1.1 [R] | 2∂_v(rφ) = Φ on the cone with ∂_v r = 1/2. If ∫_u^v abs(Φ) ≤ ε(v−u)^{1−γ} and abs(Φ) + abs(Φ′) ≤ ε, the solution is complete, with ∂_v r > 1/3 | RELATED TOOL |
| Luk–Oh, arXiv:1402.2984, Theorems 3.1 and 3.2 [T] | Conditional: decay rates if the solution scatters locally in BV | NO OVERLAP |
| **Shen–Wan, arXiv:2611.34283 (2026-11-25), Theorems A, B, C** [R] | B: smallness of the scale-invariant half-derivative seminorm of Φ implies completeness. C: below this regularity or decay, arbitrarily small smooth untrapped data collapse. | PARTIAL OVERLAP with question 5; RELATED TOOL here |
| An–Chen–He, arXiv:2610.20469, Theorem B [R: statement] | C¹ data, μ < 1, and a uniform bound on the blueshift integral over the triangle: the solution extends | RELATED TOOL. It is the input of PAIRING.md 7.2 |
| An–Chen–He, arXiv:2612.33501 [A] | Absolutely continuous data; the blueshift must be finite only on the last cone | RELATED TOOL; stronger input |
| An–Chen–Singh, arXiv:2610.20468 [A] | C¹ data, μ < 3/8, uniform blueshift bound | RELATED TOOL |

### 4.3 Which work reaches the dispersal boundary from the collapse side

- 4.3.1 Matuzas (one ray, analytic data), Kuang Theorem 6 (C^k, k ≥ 3, weak exterior), and Tunguz (one family, under hypotheses) claim it near the known threshold solution. All are local, not refereed, and mainly produced by AI systems.
- 4.3.2 Cicortas–Rodnianski prove it for explicit C³ families in 2+1 dimensions.
- 4.3.3 **For general smooth data in the model I found no such statement.** This is the gap that PAIRING.md 7.3 also leaves open.

### 4.4 Christodoulou 1999: regularity of the perturbation

Source: Ann. of Math. 149, 183; arXiv math/9901147. [R: Theorem\*, Theorems 2.1, 3.1, 4.1, and Section 4 in the local copy.]

- The data variable is θ = r∂_rφ on the cone, as a function of s, the logarithmic radius relative to the past cone of the singular point (s = 0).
- The perturbation is λ₁f₁ + λ₂f₂. It is zero for s < 0.
- f₁ is absolutely continuous on [0,∞) with limit **1** at s = 0+. So ∂_r(rφ) has a **jump** at the past cone.
- f₂ is absolutely continuous and zero at s = 0. The mean of f₂² over (0,s) is of size g(s), where g = exp(−γ/4) at s = exp(−t − 5γ). So f₂ grows from zero at a rate set by the blueshift. For power-law blueshift this is a Hölder function and not a Lipschitz function [I].
- Theorem 4.1: each exceptional datum has a two-dimensional linear space of data that meets the exceptional set only at that datum. Two such spaces do not meet. The space of data is bounded variation with θ integrable.
- So the theorem gives no smooth destabilizing perturbation.

Later work on regularity:

| Source | Regularity of the perturbation | Verdict |
|---|---|---|
| Liu–Li, arXiv:1710.02922 [A; introduction read in PRIOR_WORK_2.md] | Bounded variation, direct proof | RELATED TOOL |
| Li, arXiv:2508.07655, Theorems 1.1 to 1.3 [R] | C^{p/(1−p)} for p < k² (self-similar case); absolutely continuous and small in BV (general case). Baire genericity in the absolutely continuous class. | RELATED TOOL |
| Li–Zhu, arXiv:2505.20766, Theorems 1.1 and 1.2 [R] | Fluid background. The scalar field starts at zero on the past cone. C^{1,α} perturbations, α small and dependent on the background. | RELATED TOOL |
| Cicortas, arXiv:2605.19143, Theorem 1.1 [R] | 2+1: C^k for every k ≥ 2, open and dense. This works because the mass gap forces a strong blueshift. | PARTIAL OVERLAP in aim; other dimension |
| Zheng 2605.16235 with Singh–Zheng 2605.16095 | Claimed stability at the threshold Hölder class for small k. Our files dispute the linear part (LIT.md 3.1.5). | See LIT.md |
| Cicortas–Kehle, arXiv:2412.09540 [R: abstract; T] and its 11 citing papers [titles] | Smooth exteriors with small mass ratio, periodic field. No instability theorem for smooth data. | RELATED TOOL |
| Kuang, issue 8444 [T] | Notes that his smooth naked data do not contradict the 1999 theorem, because that theorem uses non-smooth perturbations | RELATED TOOL |

Bottom line for question 3: found no smooth or C^k version of the 1999 theorem in 3+1 dimensions. Near the known threshold solution, genericity in C^k is claimed (a hypersurface).

## 5. Question 4: a second echoing solution

### 5.1 Verdict: ANTICIPATED

Source: Nathan Moinvaziri, GitHub repository `nmoinvaz/choptuik-large-d`. The commit list names "claude" as a contributor, and some notes say that they were written by an AI system. Not on arXiv, not refereed. [R: README, the tables, the relevant parts of two paper drafts, and the commit dates. I did not run the code.]

1. The README says: "There are more echoing solutions." It lists eleven solutions of the Einstein–massless scalar field equations in D dimensions. Solution 1 is the known one.
2. **Solution 2** is solved from D = 3.00009 to infinity. The rows nearest to D = 4 are D = 3.93125 with period 7.84093227831 and D = 4.13125 with period 7.42431744288. There is no solve at exactly D = 4.
3. I interpolated their rows to D = 4 [I]. With 11 and 13 points in the variable log(D−3) or 1/(D−2) the result is between 7.6963085 and 7.6963090. **Our value is 7.69630852** (`feedback/SECOND.md`). Their figure `solver/newmath/even_steps.svg` prints "D 4, solution 2: 7.69634", from a five-point interpolation.
4. **Solution 3** is solved at exactly D = 4, with period **11.324972345442**. Our unfinished runs in `feedback/third/` print 11.324972349. It is the same solution.
5. Mode count. They find 3 growing modes for solution 2 at D = 8, 55, 65, and at infinity. At D = 8 the rates are 2.883, 1.920, and 1.213. Our rates at D = 4 are 2.877, 1.761, and 1.113. They state the pattern "2n − 1 growing modes" for solution n at infinite D. They have no count at D = 4 for solution 2.
6. For solutions 2 and up at D = 4 they claim numerical evidence only. A computer-assisted existence proof of solution 2 is claimed for D ≥ 10,002 and D = ∞.
7. They also continue solutions 1 to 11 from the past light cone to the future light cone, for 3.075 ≤ D ≤ 150 (`notes/CAUCHY_HORIZON.md`) [R: result section]. So "naked" for the second solution is anticipated in nearby dimensions. I did not find a printed value at D = 4.

### 5.2 Dates (UTC, from the commit history)

| Date | Commit |
|---|---|
| 2026-10-19 | Repository created |
| 2026-12-23 | Notes and tables on the second solution at large D; walk down in D starts |
| 2026-12-25 04:17 | `0b6cc90c`: rows for solution 2 at D = 3.93125 and 4.13125 |
| 2026-12-26 12:22 | `9a3099da`: solution 3 at D = 4 with the value in 5.1.4 |
| 2026-12-28 22:20 | `b0c270f2`: the figure with "D 4, solution 2" |
| 2026-12-29 | Our `LEAD.md` and `SECOND.md` (file dates) |

Commit dates can be set by the author. I did not check the push dates.

### 5.3 What remains ours

- The direct solution at exactly D = 4 with 9 to 10 digits and its refinement tests.
- The mode count and the three rates at D = 4.
- The discovery by evolution with three tuned parameters (LEAD.md).
- These are additions to a known object. Do not write that the solution is new.

### 5.4 Two older results of this project are also anticipated

Source: draft "Infinitely many smooth self-similar solutions of the Einstein–scalar equations in every dimension D ≥ 4", same repository, first commit 2026-12-25 [R: abstract, theorems 1 to 3, Table II, remarks on growing modes; proofs not checked].

1. Theorem 3 covers D = 4: a smooth self-similar interior in **each** interval ℓ < N < ℓ+1 for every integer ℓ ≥ 2, N = 1/(1−k²). The author says the proof is by hand below D = 6. This anticipates `feedback/COUNTING.md` 1.7, which has the same statement (one interior for each integer interval). It also closes PRIOR_WORK_2.md item 5.
2. Table II at D = 4 lists k² = 0.333333, 0.576132, 0.696879, 0.765590, 0.809351, 0.839511. PRIOR_WORK_2.md 6.4 has the same values 0.6969, 0.7656, and 0.8094.
3. The draft states, as a numerical result, that member j has exactly j growing spherical modes, all real, besides the time shift.
4. It also reports, numerically, an apparent horizon beyond the past light cone for every member tried at D = 4. This is the numerical form of `feedback/SS_EXTERIOR.md` 1.6.

Correct PRIOR_WORK_2.md 6.4 and any novelty statement on these items. The file date of COUNTING.md is 2026-12-28, three days after the first commit of the draft.

### 5.5 Other sources on several critical solutions

| Source | Content | Verdict |
|---|---|---|
| Gundlach, gr-qc/9604019, Sections on the boundary value problem and V.2 [R] | Expects "at most a discrete set of solutions", constructs one, and says it is locally unique | PARTIAL OVERLAP: leaves room for a second one |
| Ecker, Ecker, Grumiller, Jechtl, arXiv:2602.10185 [R: the passage] | "In practice, only a single such solution exists" | Contradicted by 5.1 and by our result |
| Ecker, Ecker, Grumiller, arXiv:2611.07007 [T] | One solution up to large D | NO OVERLAP |
| Liebling, gr-qc/9805043 [T] | Sigma-model field. A special family reaches a critical solution with more than one unstable mode. | RELATED TOOL |
| Bizoń, Chmaj, Schmidt, gr-qc/0608102 [R] | Vacuum, 4+1: an echoing solution with two unstable modes | RELATED TOOL: the analog |
| Marouda and others, arXiv:2511.04649 [A] | Complex field without spherical symmetry: periods 0.42 and 0.09 | NO OVERLAP |

### 5.6 The December 2026 computer-assisted preprints

| Record | Second solution? | Shape of the dispersing set? |
|---|---|---|
| Gonçalves, Zenodo 25547669 [T; report in papers/ZENODO_THRESHOLD.md] | No statement | No |
| Matuzas, Zenodo 25566023 and 25605047 [T] | No statement | No. Only one crossing in given windows (2.1) |
| Hernanz, GitHub [T]. The alphaXiv page that our earlier report could not open is **the same text**. | No statement; local uniqueness only | No |
| Kuang, issue 8444 [T] | No statement | No |
| Newer: Tunguz (2.1); Gonçalves, five-dimensional existence, Zenodo 25582424 (2026-12-23); Gonçalves, vacuum fluctuations of the threshold, Zenodo 25701790 (2026-12-27); Gable, Zenodo 25462370 (2026-12-20) [all A] | No statement in the text that I read | No |

Bottom line for question 4: anticipated.

## 6. Question 5: the formula for K₂

### 6.1 Verdict: exact formula NOT FOUND; PARTIAL OVERLAP with Shen–Wan

Source: Dawei Shen, Jingbo Wan, "Sharp decay and regularity thresholds for Minkowski stability in spherical symmetry", arXiv:2611.34283 (2026-11-25) [R: Sections 1, 2, 4].

1. Their data function is Φ = 2∂_v(rφ) with ∂_v r = 1/2 on the cone. This is our h.
2. Equation (1.7): the squared norm is ½∬ (Φ(v)−Φ(v′))²/(v−v′)² dv dv′. This is a double integral of squared differences, as in our K₂.
3. Proposition 4.3 bounds −log(2∂_v r), our K, by a constant times B_V. B_V is an integral of (Φ(v)−Φ at the center)²/(v−u)² over the triangle. Equation (4.13) bounds E_V + B_V by the initial squared seminorm.
4. In the linear theory their identity E_V′ + 2B_V′ = 0 is exact. Its derivation uses the same boundary terms as our proof of (6.1) [I].
5. So they have an **upper bound** of the same type for the full solution, for small data. They do not have the second-order term itself, the kernel (V−min)⁻² − V⁻², or any sign, monotonicity, or convexity statement.
6. Our kernel satisfies (V−min(w,w′))⁻² − V⁻² ≤ abs(w−w′)⁻². So **K₂(V) ≤ ½‖h‖²** in their norm [I]. This one-line remark connects the two results.
7. Their Theorem B gives a ball about 0 in this seminorm that lies in the dispersing set. Under (C1) the dispersing component is then a convex set that contains this ball [I].

### 6.2 Other sources

| Source | Content | Verdict |
|---|---|---|
| Bizoń, Chmaj, Rostworowski, arXiv:0812.4333 [T] | Perturbation series to third order. The second-order mass and metric function are explicit single and iterated integrals of the free data. | RELATED TOOL: an equivalent second-order quantity in polar coordinates, but not our form |
| Redondo-Yuste, Aurrekoetxea, arXiv:2607.27343 [A] | Orders two and three around flat space | RELATED TOOL |
| Christodoulou, Comm. Math. Phys. 105 (1986) 337, and later papers of 1987 and 1993 | Bondi formulation and small data | UNVERIFIED: not opened (paywall) |
| "A general variational principle for spherically symmetric perturbations", gr-qc/0612121 | Downloaded but not read | UNVERIFIED |

Bottom line for question 5: cite Shen–Wan. Claim only the exact kernel, its sign, and its use.

## 7. What to do with this

1. Add a notice to SECOND.md and LEAD.md: the second and third echoing solutions were public before our files. Cite the repository with the commit identifiers in 5.2.
2. Correct PRIOR_WORK_2.md item 5 and its Section 6.4 (see 5.4).
3. Stop any search for solution 3 as a new object. Its period is known to 12 digits.
4. (M3), (E), (L), and (C1) to (C3) stay without a prior source. They are now the part of the campaign with the best chance of being new.
5. Before more work on (C1), test it in planes that contain data near the first and second echoing solution (3.3.2).
6. For PAIRING.md 7.2, the absolutely continuous extension theorem 2612.33501 can allow a larger data class.
7. Repeat the GitHub check before any announcement. The repository above had commits on 2026-12-29.

I changed no other file.

## 8. Search log

| Channel | Queries |
|---|---|
| arXiv API | About 120 distinct abstract or author queries. Subjects: amplitude, monotonicity, families, thresholds, windows, mass gap, islands of stability; convex, concave, star-shaped, basin, potential well, scattering region; trapped surface, criterion, genericity, blueshift, naked singularity; echoing, discretely self-similar, unstable modes, excited; Bondi, second and third order, half-derivative seminorm; Einstein–Vlasov, Yang–Mills, Klein–Gordon, dust, wave maps, heat equation. Recent windows: 2025–2026 for critical collapse, Choptuik, and thresholds; 2026 for trapped surfaces; since 2026-09 for naked singularities |
| INSPIRE | Cited-by lists: Christodoulou 1991 since 2020 (117 papers; the newest 100 titles read), 1999 since 2025 (65; 60 read), 1986 since 2023 (60; 40 read), 2412.09540 (11), 2508.07655 (11), 2605.19143 (6), 2610.20469 (3), 2610.20468 (2), 2611.34283 (1), 2505.20766 (5), 2005.03434 (7), 2005.04090 (9), 2612.15843 (0), gr-qc/9604019 since 2025 (26). About 8 title queries |
| INSPIRE, failed | 15 cited-by queries in a wrong syntax returned the whole database. I repeated 11 of them with record numbers. Not repeated: 1605.03893, 1402.2984, 2603.10378, 1203.3766 |
| Web search | 20 queries, at least two per question |
| Zenodo | 7 query strings in two sort orders, then 3 more. One request in the first group and one in the last group failed. Two record sets had only irrelevant hits |
| GitHub | 5 repository searches, 3 issue searches, issue search inside physics-commons, and code search inside nmoinvaz/choptuik-large-d |
| OpenAlex, Crossref | 5 queries |
| zbMATH Open | 3 queries: one failed, one gave nothing, one gave three known papers |
| MathOverflow, Physics StackExchange | 3 queries each through the site interface: no relevant hit. One web search: no hit |

Rough number of queries per question: 1: 50. 2: 30. 3: 35. 4: 30. 5: 10. Some queries served two questions.

## 9. Limits

1. The originals of Christodoulou 1986, 1987, 1991, and 1993 were not opened. A monotonicity remark in them would be missed. The 1991 criterion is quoted from two later papers that differ in normalization.
2. Lions 1980 was seen only through a search summary, and the two heat-equation papers of 2009 and 2010 only through summaries or titles. The introduction of 1306.1417 supports the main facts.
3. arXiv queries search abstracts. A convexity lemma inside a long paper can be missed.
4. Semantic Scholar and Google Scholar were not used.
5. The repository in Section 5 is very large and changes daily. I read a small part. Its claims are not refereed.
6. The interpolation in 5.1.3 and the inferences marked [I] have no second reader.
7. For papers marked [A], a statement about shape or several thresholds inside the text can be missed.
