# Prior-work search 6: large-data convergence with Λ > 0, scalar-field black hole stability, open sets without symmetry, mass-ratio lower bounds, near-threshold collapse (2026-12-30)

## 0. How to read this file

- [R] = I read the cited statement in the source. [A] = abstract or record page only. [T] = title only. [C] = the claim comes from another paper that I read. [I] = my inference, no second reader.
- Judgments: **SAME RESULT / STRONGER / PARTIAL OVERLAP / RELATED ONLY**. STRONGER = the source proves more than the target in this respect.
- "Not found" means "not found in the searches listed". I checked no proof. "AI" = produced mainly by AI systems and not refereed.

## 0.1 Summary

| topic | found a proof | most important items |
|---|---|---|
| 1. Λ > 0, large data, between the horizons | **no** | Costa 1309.6982 §5.0.2 (stated as future work); Costa–Natário–Oliveira 1801.06549 (other region) |
| 2. Scalar field coupled to Kerr or Kerr–de Sitter | **partial** | Hintz 1612.04489, Remark 1.2 (statement only); Hintz 2608.25868 (scalar mode stability, full range) |
| 3. Open sets without symmetry, with matter | **partial** | An–He 2505.11399 (vacuum); Luk–Oh 2108.13379 (scalar, dispersive) |
| 4. Mass-ratio lower bound; meager DSS sets | **partial** | Christodoulou criterion; Cicortas et al. draft, Remark 1.4 (counterexample along the cone, AC data); An–Chen–He 2612.33501, Theorem 4.9 |
| 5. Near threshold to black hole stability | **partial** (yes in spherical symmetry, AI claims) | **Physics Commons 8444**; Matuzas, Zenodo 25566023 |

## 0.2 Points that change our plans

1. **Topic 5 is largely claimed already.** Physics Commons submission 8444 (AI, accepted there on review, not refereed by a journal) claims: near the Choptuik data, one side disperses, the other side forms a black hole with complete future null infinity, and the Bondi mass obeys the γ scaling law. Do not plan this as new.
2. **Topic 4: a positive lower bound on the past light cone alone is false for AC data**, if the unpublished construction quoted by Cicortas et al. is correct.
3. **Topic 4: "eternal limit is static and trivial" is already a theorem** in An–Chen–He 2612.33501 (under 1 − µ ≥ g and bounded mass).

---

# 1. Spherical Einstein–scalar field with Λ > 0: large-data convergence to Schwarzschild–de Sitter

Target: a solution with a trapped sphere converges, without smallness, to Schwarzschild–de Sitter between the event and cosmological horizons.

| source | date | exact statement | judgment |
|---|---|---|---|
| Costa, 1309.6982, §5.0.2 [R] | 2013-09 | For large data "it is expected that gravitational collapse will lead to the formation of (cosmological) black holes", and the no-hair conjecture "should be strengthened by substituting de Sitter by Schwarzschild-de Sitter". Listed as future work | RELATED ONLY (states the problem) |
| Costa–Natário–Oliveira, 1801.06549 [A] | 2018-01 | EMSF with Λ > 0, cosmological region. Data on a dynamic cosmological horizon that approach subextremal RNdS, "without imposing any rate of decay". r blows up, and metric and curvature approach de Sitter | PARTIAL OVERLAP: the region beyond the cosmological horizon. It assumes the convergence that we want to prove |
| Costa–Girão–Natário–Silva, 1707.08975 [A] | 2017-07 | Black hole interior, **assuming** an exponential Price law on the event horizon | RELATED ONLY |
| Rossetti, 2309.14420 and 2506.08075 [A] | 2023, 2025 | Interior, charged, Λ > 0, Price-law bounds assumed on the horizon; 2506.08075 calls them "expected" | RELATED ONLY |
| Costa–Alho–Natário, 1206.4153; Costa–Mena, 2004.07396; Costa–Duarte–Mena, 2212.12518 [A, R in part] | 2012–2022 | Small data: global existence and exponential convergence to de Sitter. No black hole | RELATED ONLY |
| Costa, 2005.03434 [A] | 2020-05 | Criterion for trapped-surface formation with Λ > 0 | RELATED ONLY (gives the hypothesis) |
| Tapia del Moral, 2611.34542 [A] | 2026-11 | Constructs data on S³ that form exactly extremal SdS in finite time (gluing) | RELATED ONLY |
| Dafermos–Rodnianski, gr-qc/0309115 [A, R in part] | 2003-09 | Price law for large data with compactly supported scalar field, **Λ = 0** | RELATED ONLY: the Λ = 0 model result |

- [I] No item closes the step "trapped sphere ⇒ decay of φ on the event and cosmological horizons".
- **Found a proof: no.**

*Searches:* INSPIRE forward lists: 1309.6982 (5), 1707.08975 (44), 1801.06549 (11), 2611.34542 (1), 1206.4153 (10), 2005.03434 (7), 2004.07396 (8), 2212.12518 (3). Semantic Scholar: the first four (5, 47, 13, 0). arXiv keywords: 6 (one refused by rate limit). Zenodo: 4. MathOverflow: 2 (no hits). Web: 3. GitHub: 1.

---

# 2. Nonlinear stability with a coupled massless scalar field, without symmetry

| source | date | exact statement | judgment |
|---|---|---|---|
| Hintz, 1612.04489, **Remark 1.2** [R] | 2016-12 | "one can couple a massless neutral scalar field into the Einstein–Maxwell system and prove the global non-linear stability of the slowly rotating KNdS family with constant scalar field." A nonzero scalar mass is also allowed with vanishing field, with a warning for rotating holes | PARTIAL OVERLAP: states the result for Λ > 0, slow rotation. No separate proof is written |
| Hintz, 2608.25868 [A] | 2026-08 | Mode stability of Klein–Gordon on all subextremal Kerr–de Sitter, m² ∈ [0, Λ√2]. With Petersen–Vasy: scalar waves decay exponentially to constants | PARTIAL OVERLAP: the scalar linear input, full range |
| Hintz–Petersen–Vasy, 2508.06620 [A] | 2025-08 | Vacuum Kerr–de Sitter stability, full subextremal range, **conditional** on mode stability | RELATED ONLY |
| Padhi, Zenodo 24146364, AI [A] | 2026-11 | Claims that vacuum mode stability, so unconditional vacuum Kerr–de Sitter stability | RELATED ONLY |
| Hintz 2606.28253, Hintz 2606.28008, Szeftel 2609.40068 [R: abstracts, keyword search of the text] | 2026 | Vacuum (2606.28008 also has model quasilinear waves). I found no scalar-field extension in them | RELATED ONLY |
| Luk–Oh 2108.13379 (see PRIOR_WORK_5) | 2021 | Einstein–scalar stability of dispersive backgrounds | RELATED ONLY |

- **No written extension found** of Klainerman–Szeftel, of Dafermos–Holzegel–Rodnianski–Taylor, or of Hintz 2026 to Einstein–scalar.
- [I] For Kerr–de Sitter, full range, the parts for the coupled theorem now exist: 2508.06620, 2608.25868, and vacuum mode stability (Padhi, unchecked). Nobody writes the combination, as far as I found.
- **Errors in 2606.28253:** no reported error or gap in the theorem found. Version 2 (2026-08-03) says "fixed typos". Szeftel §1.3.4 compares it as a result for well-prepared data and reports no error. Physics Commons (AI) has three related items, all accepted there: 7322 (two t⁻³ coefficients vanish), 11954 (gauge-mode decay rate is set by memory), and 2543 [R: claim] (refutes a form of the **conjectured** polyhomogeneity, Conjecture 13.7, not Theorem 13.1).
- **Found a proof: partial** (remark for slowly rotating KNdS only).

*Searches:* INSPIRE forward lists: 2606.28253 (20), 1612.04489 since 2022 (28); 2606.28008 has no INSPIRE record. Semantic Scholar: 2606.28253 (8), 1612.04489 (82), 2606.28008 (0). Zenodo: 5. arXiv keywords: 2. Web: 3. Physics Commons: 6. GitHub: 2.

---

# 3. Open sets without symmetry, with matter, black hole with complete null infinity or settled exterior

| source | date | exact statement | judgment |
|---|---|---|---|
| An–He, 2505.11399 [R in part] | 2025-05 | Open-set conditions on characteristic data; trapped surface; settles to slowly rotating Kerr; uses Klainerman–Szeftel | PARTIAL OVERLAP: the target **in vacuum** |
| Kehle–Unger, 2304.08455 [R: the clause] | 2023-04 | Cauchy stability gives "trapped surface formation starting from an open set of Cauchy data" (vacuum) | PARTIAL OVERLAP: no claim on the later exterior |
| Luk–Oh, 2108.13379 [A] | 2021-08 | Einstein–scalar, large dispersive data, stable without symmetry | PARTIAL OVERLAP: matter and open set, no black hole |
| Hintz, 1612.04489 [A] | 2016-12 | Einstein–Maxwell, open set near slowly rotating KNdS settles | PARTIAL OVERLAP: matter and settled exterior, no formation from a regular center |
| Li–Mei, 2005.01249 [R in part] | 2020-05 | Vacuum collapse without symmetry, by gluing | RELATED ONLY |
| Li–Yu 1207.3164; An–Luk 1409.6270; Klainerman–Luk–Rodnianski 1302.5951; Chen–Klainerman 2607.11236 [T/A] | 2012–2026 | Trapped-surface formation, vacuum | RELATED ONLY |
| Athanasiou–Mondal–Yau, 2302.06915, 2510.12429, 2608.09746; An–Yu 2610.21124; Shen–Wan 2504.19976 [A/T] | 2023–2026 | Trapped-surface formation with Yang–Mills, Vlasov, Euler, or charged scalar matter (2608.09746 is spherical). The abstracts that I read state no result on complete null infinity | RELATED ONLY |
| Shen–Wan, 2506.16117 [C] | 2025-06 | Multiple black holes, **assuming** weak censorship | RELATED ONLY |

- **With matter, a black hole, and complete null infinity or a settled exterior, without symmetry: not found.**
- [I] Kehle–Unger gluing to exact Kerr plus full Kerr stability should give open vacuum examples for more parameters. I did not find it written.
- **Found a proof: partial** (vacuum yes; matter only trapped surfaces, or no black hole).

*Searches:* INSPIRE forward lists: 2211.15742 (62), 2304.08455 (17), and since 2025: 1409.6270 (21), 1207.3164 (0), 1302.5951 (14), 2302.06915 (3), 2510.12429 (4), 2505.11399 (3). arXiv keyword and author queries: 9. Zenodo: 3. MathOverflow: 1. Web: 2.

---

# 4. Mass concentration at a first singularity; discretely self-similar limits

## 4.1 Lower bound for limsup 2m/r

| source | date | exact statement | judgment |
|---|---|---|---|
| Christodoulou, BV theory (1993); quoted as Theorem 1.1 and §1.2 of An–Chen–Singh 2610.20468 [C] | 1993 | There is a universal ε′ > 0: if limsup of µ = 2m/r over the past **domains** of the central point is below ε′, the C¹ solution extends | PARTIAL OVERLAP: a universal lower bound over past regions, not along the past cone |
| An–Chen–Singh, 2610.20468, Theorem 1.3 [R] | 2026-10 | With bounded Doppler exponent, sup µ < 3/8 − δ gives C¹ extension | PARTIAL OVERLAP: explicit constant, extra hypothesis |
| **Cicortas–Kehle–Shlapentokh-Rothman–Van de Moortel**, draft `general_extension_principle.pdf`, Theorem 1.1 and **Remark 1.4** [R] | 2026-10-30 | Finite Doppler integral on the terminal cone alone gives extension (AC). And: µ(u,0) → 0 "does not suffice". A construction has µ → 0 **uniformly** in the shrinking past, divergent blueshift integral, AC data with C¹ scalar field, and no BV extension | STRONGER than a negative answer: **no universal lower bound at AC regularity**. The construction is an unpublished draft (2026-09-23) that I did not see |
| An–Chen–He, 2612.33501, Theorem 1.1 and §3 [R] | 2026-12-20 | Same extension criterion. Universal 1 − µ ≥ g* near the center. Finite terminal Doppler gives µ → 0 on the terminal cone | PARTIAL OVERLAP: so a naked singularity has a divergent integral of µ on its past cone. That is not a positive limsup [I] |

- [I] For C¹ data, uniform vanishing of µ in the past contradicts Christodoulou's criterion. So the open case is: C¹ or smoother data, bound on the terminal cone only. **Not found.**

## 4.2 Eternal core limits

| source | exact statement | judgment |
|---|---|---|
| An–Chen–He, 2612.33501, Theorem 4.9 [R: statement by overview and proof] | A limit that is eternal, has bounded mass, and has 1 − µ ≥ g is independent of u, and its mass is zero | SAME RESULT for "eternal core limit is static and trivial", under these hypotheses |
| same, Theorems 4.1 and 4.2 [R] | With 1 − µ ≥ g and bounded mass on long triangles, the mass in a fixed multiple of the mass scale becomes small on some cone | PARTIAL OVERLAP |
| An–Chen–He, 2610.20469 [A] | Two blow-ups, stationary comparison, and rigidity under a uniform Doppler bound | PARTIAL OVERLAP |

## 4.3 Meager set of data that converge to an echoing solution with a growing mode

| source | exact statement | judgment |
|---|---|---|
| Physics Commons 8444, Theorems 3 and 6(c), AI [R: statements] | For Choptuik: the data that converge to it form a C¹ hypersurface in C^k, locally | SAME RESULT for the Choptuik solution (a hypersurface is nowhere dense) [I] |
| Hernanz, alphaXiv / GitHub `marcoshernanz/critical-collapse`, Theorem 2, AI [R] | The same, as an analytic hypersurface of analytic cone data | SAME RESULT, analytic topology |
| Matuzas, Zenodo 25566023, Theorem 8, AI [C] | The same hypersurface for real-analytic data | SAME RESULT |
| Christodoulou 1999; Li 2508.07655 [N from PRIOR_WORK_5] | Exceptional data have positive codimension in BV; interior instability | RELATED ONLY |
| Reiterer 1510.05310; Glogić–Hilditch–Wallauch 2512.16623 [A/T] | Finite-codimension stability of time-periodic or echoing solutions in other equations | RELATED ONLY (methods) |

- A general theorem "any DSS solution with a growing mode attracts only a meager set" for Einstein–scalar: **not found**.
- **Found a proof: partial.**

*Searches:* INSPIRE forward lists since mid-2025: Christodoulou 1991 (36), 1994 (42), 1999 (38), 2610.20469 (2), 2612.33501 (0), 2610.20468 (1), 1203.3766 (9), 2412.09540 (10), 2402.00062 (8), 1710.02922 (16), 2402.16250 (9), 2508.07655 (9). The 1993 BV paper did not resolve on INSPIRE; An–Zhang did not resolve by my query. arXiv: 4. Zenodo: 2. Web: 2. MathOverflow: 1 (no hits). Physics Commons: 1. One author page.

---

# 5. Near-threshold collapse joined to black hole stability

## 5.1 Solutions that leave the Choptuik solution form a black hole

| source | date | exact statement | judgment |
|---|---|---|---|
| **Physics Commons 8444** (repository `nikkilkuang/physics-commons-solutions`, `PC-981/proof.md`), Theorems 5, 6, 9, Corollaries 7, 8, AI [R: statements] | 2026-12-24 to 26 | Data in an open, **unquantified** C^k neighborhood of Choptuik, weak field outside (r\|h_r\| < 0.18). d(h) > 0: disperses. d(h) < 0: trapped spheres, **complete future null infinity**, event horizon, final Bondi mass ≍ \|d\|^γ with log-periodic law. d(h) = 0: naked singularity. Corollary 8 gives Cauchy data, conditional on standard local well-posedness. Computer-assisted | SAME RESULT in spherical symmetry, Λ = 0, except that I found no statement of late-time decay of the exterior |
| **Matuzas**, Zenodo 25566023, Theorem 1 and Corollary 4, AI [R] | 2026-12-23 | Real-analytic data near Choptuik: one side has a first marginal sphere with M = λ₀ s^γ F₋(log s)(1+o(1)); the other side is regular to the center on the ray. Black hole and M_f ≥ M **only if** an asymptotically flat extension exists | SAME RESULT for the local scaling law; PARTIAL OVERLAP for the global part |
| Matuzas, Zenodo 25605047, AI [A, R in part] | 2026-12-24 | The law for a Gaussian and three other explicit pulses far from Choptuik | STRONGER than a local result, on a fixed ray |
| Hernanz, Theorems 2 and 3, AI [R] | 2026-12-22 | Threshold hypersurface and scaling of the departure length. "Whether the universal solutions then form a black hole or disperse … we leave open" | PARTIAL OVERLAP |
| Physics Commons 11890, AI [R in part] | 2026-12-28 | Accretion law M_f = M₀ + 4 I M₀² for a tiny seed hit by a strong dispersing wave. A reviewer asked for repair of one corollary | RELATED ONLY |
| Neko2333OWO, Zenodo 24226610; Gonçalves, Zenodo 25547669, AI [A] | 2026-11, 12 | Exterior of Choptuik with no trapped sphere; exactly one unstable linear mode | RELATED ONLY |
| Angelopoulos–Kehle–Unger, 2603.10378 [A] | 2026-03 | Full near-threshold theorem near Reissner–Nordström: black holes decay to RN, scaling exponent 1/2 | RELATED ONLY: threshold is extremal, not Choptuik. Refereed-style template for "threshold plus stability" |
| Kehle–Unger, 2402.10190 [A]; Cicortas–Rodnianski, 2612.15843 [A] | 2024, 2026-12 | Extremal critical collapse (Vlasov); naked singularity on the threshold in 2+1 with Λ < 0 | RELATED ONLY |

- [I] "Settles to Schwarzschild" for compactly supported data should follow from 8444 plus Dafermos–Rodnianski Price law. Check its hypotheses (data on a spacelike surface). I did not find the combination written.
- **With Λ ≠ 0, or without symmetry: not found.**
- One-sided scaling also has a conditional derivation: Koike–Hara–Adachi (cited by Matuzas, their Theorems 1–2) from assumptions on the linearized flow [C].

## 5.2 Initial value problem on a slab that reaches null infinity, for Hintz's Kerr framework

| source | exact statement | judgment |
|---|---|---|
| Hintz, 2606.28008, §1.1 and Proposition 8.3 [R] | Initial value problems for waves on Kerr are posed at t* = 1, a hyperboloidal slice. Prop. 8.3: forward solution and estimate on slabs T₀ ≤ t* ≤ T₁ that reach null infinity, in edge Sobolev spaces, with forcing and vanishing data | PARTIAL OVERLAP: the linear finite-time tool exists |
| Hintz, 2606.28253, Theorem 13.1 and Proposition 5.25 [R] | Data on a Cauchy surface Σ that goes to spatial infinity, with expansions in r | RELATED ONLY: not hyperboloidal data |
| Hintz–Vasy, "Microlocal analysis near null infinity", Anal. PDE 19 (2026) [T, C] | Source of the edge-b method | RELATED ONLY |
| Peterson–Gautam–Vañó-Viñuales–Hilditch, 2409.02994; Peterson–Hilditch, 2506.03078 [A] | Generalized harmonic gauge on compactified hyperboloidal slices, spherical, numerical | RELATED ONLY |
| Duarte, 2503.19541; Duarte–Gasperín–Feng–Hilditch, 2206.13661 [A/T] | Energy estimates for a model system; gauge regularization at null infinity | RELATED ONLY |

- **A nonlinear Einstein initial value theorem with hyperboloidal data in this framework: not found.**
- **Found a proof: partial** (5.1 yes in spherical symmetry, by AI claims; 5.2 only the linear tool).

*Searches:* arXiv: 5 keyword queries. INSPIRE forward lists: 1203.3766, 2603.10378 (15), 2508.07655. Zenodo: 7. Physics Commons: 4. GitHub: 1 repository search (40 results), 2 repositories opened. Web: 3. Texts read: Hernanz paper, both Matuzas papers in part, Hintz 2606.28008 and 2606.28253 in part.

---

# 6. Recommended actions

1. **Topic 5.** Read Physics Commons 8444 `proof.md`, Theorems 6 and 9, before any work. Our open additions are: late-time decay, Λ > 0, no symmetry, explicit neighborhood, and independent check.
2. **Topic 1.** This is the cleanest open target. The missing step is decay on the two horizons for large data. Start from the Dafermos–Rodnianski method and 1801.06549.
3. **Topic 4.** State the target for C¹ data along the terminal cone. Do not state it for AC data. Ask what 2612.33501 Theorem 4.9 already gives.
4. **Topic 2.** Do not claim a scalar-coupled Kerr–de Sitter theorem as new without citing Remark 1.2 and 2608.25868.
5. New citations for our files: 2608.25868, 2508.06620, gr-qc/0309115, 2505.11399, 2612.33501, Zenodo 25566023 and 25605047, Physics Commons 8444.

# 7. Limits of this sweep

1. Google Scholar was not used. Semantic Scholar refused some calls by rate limit.
2. I saw no conference talks. I found no relevant thesis by these queries, but I did not search thesis databases directly.
3. I opened only one author page (Cicortas). Christodoulou's papers were not opened; their statements come from quotations.
4. arXiv keyword queries search abstracts only. A lemma inside a long paper can be missed.
5. The construction "Vanishing mass ratio and globally naked singularities" was seen only as quoted.
6. The AI items in topics 4 and 5 are days old. "Accepted" on Physics Commons is not journal review.
7. INSPIRE does not index Zenodo, GitHub, alphaXiv, or Physics Commons.
8. Hexagon was not searched directly in this sweep. No YouTube.
9. PDFs and code were opened as temporary files and then deleted.
