# Prior-work search 5: regularity border, null-dust limits, non-spherical critical collapse, completeness without symmetry (2026-12-30)

## 0. How to read this file

- [R] = I read the cited statement in the source. [A] = abstract, README, or record page only. [T] = title only. [C] = the claim comes from another paper that I read. [N] = our own notes had read it before; I did not open it again. [I] = my inference, no second reader.
- Ratings: **none found / partial / large / fully anticipated**. "Not found" always means "not found in the searches listed".
- I checked no proof. Sources marked AI are produced with extensive AI use and are not refereed.
- e = κ/(1−κ), with κ = k² for Christodoulou's family, 0 < k² < 1/3. So 0 < e < 1/2.

### 0.1 Summary

| topic | rating against the planned attack | most important items | still open? |
|---|---|---|---|
| 1. Regularity border | **large** | Li 2508.07655 with Zheng 2605.16235; the draft of 2026-10-30, Remark 1.4 | Yes, but only the parts in 1.4 |
| 2. Null-dust limits | **partial**; large for the compactness method when 1−2m/r is bounded below | An–Chen–He 2612.33501, Section 4; Huneau–Luk 2404.07659, Problem 8.13 | Yes |
| 3. Non-spherical critical collapse | **partial** | Martín-García–Gundlach gr-qc/9809059 with Baumgarte 1807.10342; Gonçalves, Zenodo 24845615 (AI) | Yes |
| 4. Completeness without symmetry | **partial** | Luk–Oh 2108.13379; An–He 2505.11399 | Yes, but one route needs a theorem that I did not find: black hole stability with a coupled scalar field |

### 0.2 Points that change our plans

1. **The border e is already named and claimed in public.** For each fixed member of the family, instability below e is a theorem for all 0 < k² < 1/3 (Li). Stability at and above e is claimed for small k (Zheng). Zheng, and Li–Li 2609.15107, call e the "threshold regularity".
2. **Our notes dispute the stability half** (SZ_CONFLICT.md). If our objection is correct, the claimed "false" side of the border has no valid proof for the interior. The exterior half is separate: Singh's thesis states it for all 0 < k² < 1/3.
3. **The class C^{0,e} ∩ BV without localization is stated as open by Zheng.** This is the most precise published open question next to our plan.
4. **The question "characterize the high-frequency limits of the Einstein–scalar field system" is a published open problem** (Huneau–Luk, Problem 8.13).
5. **There is no evidence for a linear growing l = 2 mode.** The growth seen in simulations starts only at a finite distance from spherical symmetry.
6. **An open-set completeness theorem without symmetry exists for large dispersive scalar-field solutions** (Luk–Oh). For black hole exteriors with a coupled scalar field I did not find one.

---

# 1. Regularity border for weak cosmic censorship (spherical, massless scalar field)

**Rating: large.** The answer "the border for the k-solution is e" is published as a claim. The border for whole data classes is not proved.

## 1.1 Table: data class against status

The datum is α = ∂_v(rφ)/∂_v r on an outgoing cone. "Class C^{0,β}" means α ∈ C^{0,β}, so φ ∈ C^{1,β}.

| class of α | generic statement | status and source |
|---|---|---|
| BV | Exceptional data have a two-parameter family of good perturbations | Christodoulou 1999, math/9901147 [N]. The draft of 2026-10-30 says that the BV result "has its own continuation input" and does "not claim to discharge it for arbitrary BV data" [R] |
| absolutely continuous (AC) | Exceptional set has codimension at least one, in the BV topology | **Proved, given the continuation theorem.** Continuation claimed by An–Chen–He 2612.33501 (2026-12-20) and by the draft of 2026-10-30 (AI-written, Lean-checked) [R] |
| AC, two codimensions | — | Not claimed. "Nor do we assert codimension two in AC, openness of the nonexceptional set, or genericity in a C¹ or smooth-data topology" (draft) [R] |
| localized C^{0,β}, fixed k-solution, β < e | That solution is unstable to black holes | **Proved for all 0 < k² < 1/3:** Li 2508.07655, Theorems 1.1 (interior) and 1.2 (exterior) [R]; exterior also in Singh's thesis, Theorem 9(b), for pure powers |
| localized C^{0,β}, β ≥ e, spherical exterior perturbations | That exterior is stable | **Claimed for all 0 < k² < 1/3:** Singh, thesis 2025, Theorem 9(a) [R]. Perturbations of φ of the form c·v^(1+β) plus a C² function; fixed incoming data |
| localized C^{0,e}, interior and exterior | An open set of naked data, so the generic statement is **claimed false** | Zheng 2605.16235, Theorem 3.1, only for small k ≠ 0. **Disputed by our notes** |
| C^{0,e} ∩ BV, not localized | — | **Open:** Zheng: "remains open at this time" [R] |
| C^{0,β} for all data, any β > 0 | — | Not found as a theorem, in either direction |
| C¹, C^k, smooth | — | **Open** (Cicortas 2605.19143 [N]; the draft) |
| analytic | — | Not discussed in any source that I opened |
| C^k, k ≥ 2, 2+1 dimensions with Λ < 0 | Open and dense set of good data | **Proved:** Cicortas 2605.19143 [N] |

## 1.2 Exact statements

**Zheng 2605.16235, Theorem 3.1** [R]. For k ≠ 0 sufficiently small, take data (r_k, φ_k + φ_p) with φ_p small in the localized Hölder space with exponent p_k = 1/(1−k²) = 1 + e and N ≥ 6 weighted derivatives. Then the development "is asymptotically flat, contains no trapped surface, and has incomplete future null infinity". It converges to the k-solution in the interior. (The text extraction lost the range of a second parameter δ.)
- Zheng states the threshold picture: "For generic perturbations strictly below the threshold … unstable to black hole formation. For perturbations at or strictly above the threshold … stable."
- Theorem 1.4: *large* smooth perturbations, small in BV, form trapped surfaces.
- Open problems listed there: all 0 < k² < 1/3; the scaling family λφ_k between dispersion and λ = 1; whether an instability toward dispersion exists in BV.

**Li 2508.07655, Theorem 1.1** [R]. For any k² ∈ (0, 1/3) and p ∈ (0, k²) there are data α_t, equal to α₀ in the exterior, with α_t → α₀ in C^{p/(1−p)}. For t ≠ 0 they have a closed trapped surface and complete future null infinity.
- The family of perturbations depends on t. It is not one direction, so it gives no codimension statement in a Hölder class [I].
- Theorem 1.3: interior BV instability of general singular solutions. The author says that one cannot expect smallness in a more regular norm for general solutions.

**Draft of 2026-10-30, Remark 1.4** [R] (Cicortas, Kehle, Shlapentokh-Rothman, Van de Moortel; file `general_extension_principle.pdf` on Cicortas's page). It quotes the unpublished draft "Vanishing mass ratio and globally naked singularities: A characteristic construction with absolutely continuous data" (2026-09-23), Theorem 1.1:
- α is AC with finite total variation and a regular center on every proper past triangle.
- 2m/r → 0 uniformly in the shrinking past, and the blueshift integral is +∞.
- There is no BV extension with a regular center.
- "**the initial scalar field in the construction is C¹, whereas α/λ has no positive Hölder exponent on any neighborhood of the distinguished initial sphere.**"
- Consequence for us [I]: this example is at the end e = 0 of the border. It is consistent with "a vanishing mean mass ratio needs regularity with no Hölder exponent". It does not settle data with a modulus of continuity between "none" and Hölder.
- I found no public copy: one web search, the author's page, his repository list, and the file tree of his page.

**Singh, "Regimes of (in-)stability for self-similar naked singularities", Princeton thesis 2025** (GitHub singh-jaydeep/dissertation-work) [R in part].
- Theorem 9: exterior stability for α ≥ p_k, instability for 1 < α < p_k (here α is the exponent of the scalar field perturbation).
- Theorems 5, 6, 12, 13: linear waves in the interior, small k, with a non-spherical version for α ≥ p_k + O(k²).
- Chapter 7, Theorem 15: extension if 2m/r ≤ 3/8 − δ with a uniform blueshift bound. This is joint work with An and Chen (now 2610.20468).
- Remark 34: the k² = 1/3 interior is C^∞ with 2m/r ≤ 1/4 and is not extendible in BV.

## 1.3 Other items

| item | content | relevance |
|---|---|---|
| Li–Liu 1710.02922 [N]; An–Tan 2402.16250 [N] | direct proof of BV instability; charged version in the AC class, codimension one | mechanism |
| Li–Li 2609.15107 (2026-09-14) [A] | non-spherical interior perturbations that are "large but finite at the threshold Hölder regularity" and go to 0 in every regularity below it. Also a localized family, and a Sobolev version | the threshold e outside symmetry |
| Shlapentokh-Rothman, survey, doi 10.5802/crmeca.284 (2025), Section 2.5 [R] | "the validity of the weak cosmic censorship conjecture may depend sensitively on the precise functional framework" | states our motivation |
| Zheng 2609.33168 [A] | charged globally naked examples, C^{1,α}, 0 < α ≪ 1 | charged version of the low end |
| **Cicortas–Rodnianski–Sandine 2611.07762** (2026-11-05) [A] | self-similar implosions for compressible Euler are unstable to shocks, with perturbations "small in a class determined by the regularity threshold of the background". States an "implosion censorship conjecture" | same type of threshold in a fluid. New to our notes |
| Tunguz, alphaXiv 2612.scalar-collapse-bondi-mass-threshold = doi 10.83249/cmmy-xs58 (2026-12-26), AI [A] | one smooth asymptotically flat Cauchy family that crosses the threshold: dispersion for p < 0, unbounded central curvature at p = 0, trapped sphere for p > 0. The nearby core profiles that stay close form a C¹ hypersurface | another claim of smooth singular data on a codimension-one set. No conflict with the generic smooth statement |

## 1.4 Is the attack still open?

**Partly.** Do not claim "e is the threshold of the k-solution" as new. Not found in the searches:
1. A theorem for a whole class C^{0,β}: "for β > β* the generic statement holds". No source proposes a value β*.
2. Stability or instability at β ≥ e when k² is not small.
3. A threshold for general first singularities, with the mean of the mass ratio in place of κ. Li's Theorem 1.3 gives only BV.
4. Classes between AC and Hölder (Dini or logarithmic moduli of continuity).
5. The non-localized class C^{0,e} ∩ BV.
6. The end e → 1/2. The family stops there. So the family gives no example with e ≥ 1/2 [I].

**Plain meaning.** For each known example, the literature already says where the change happens. For all data at once, nobody has a theorem above absolute continuity.

*Searches:* INSPIRE forward lists: 2605.16235 (7), 2605.16095 (6), 2508.07655 (11), 2402.16250 (12), and since mid-2025 math/9901147 (45), 1710.02922 (17), 2402.00062 (9), 2210.11325 (7). OpenAlex forward lists: 2. arXiv keywords: 4. Author listings: 9. Zenodo: 4. GitHub: 4. Physics Commons: 5. Hexagon: 4. Web: 3. One author page and one thesis.

---

# 2. Limits with singular energy

**Rating: partial.** The forward theory is mature in vacuum. For the scalar field in spherical symmetry near the center I found only one compactness theorem, and it excludes concentration only in a restricted regime.

## 2.1 The closest item

**An–Chen–He 2612.33501 (2026-12-20), Section 4** [R: statements].
- *Theorem 4.1 and Corollary 4.2.* Take solutions on triangles of size T_n → ∞, in units of the mass scale, with 1 − 2m/r ≥ g > 0 and mass at most M*. Then for each fixed L, the minimum of m_n(u, L) over |u| ≤ T_n tends to 0. No bound on the blueshift is needed.
- *Lemma 4.4.* Averaging in time selects windows where the initial outgoing flux and the boundary flux are small in L².
- *Proposition 4.7.* In these windows both scalar fluxes converge **strongly** in L²_loc, away from r = 0. So no null dust appears in the limit.
- *Proposition 4.9.* The limit does not depend on u, and its mass is 0.
- **Overlap [I]: large with the method, partial with the goal.** It excludes null dust in *selected* time windows and only with 2m/r bounded away from 1. Our plan needs every window, or all rescalings that are tied to the singular point. A singularity with a persistent mass ratio in all windows is not treated there.
- The earlier version, An–Chen–He 2610.20469, has two successive blow-up analyses under a uniform blueshift bound [C].

**Draft of 2026-10-30** [R in part]: a balance identity on time-like curves, and an observation estimate that shows that "persistent energy produces a definite amount of flux", exclude central concentration under a finite blueshift. The text warns: "bounded variation alone would allow derivative concentration at the center, and weak compactness alone would not give the desired AC solution."

## 2.2 High-frequency limits

| item | what it proves | symmetry, matter |
|---|---|---|
| Green–Wald 1011.4920 (2010) [A] | framework for the effective stress of small-scale inhomogeneities | general |
| Huneau–Luk 1706.09501 (2017) [T] | vacuum waves approximate null dusts | polarized U(1) |
| Huneau–Luk 1907.10743 (2019) [A] | forward Burnett conjecture: the limit solves Einstein–massless Vlasov, by microlocal defect measures | U(1), elliptic gauge |
| **Luk–Rodnianski 2009.08968 (2020)** [A, R in part] | In a double-null domain without symmetry: data with null derivatives bounded only in L². The limits are exactly Einstein–null dust with two families, possibly **measure-valued**. Local existence and uniqueness for measure-valued null dust, with interacting shells | vacuum; spheres of positive radius |
| Guerra–Teixeira da Costa 2107.00942 (2021) [A] | shorter proof of 1907.10743 without control of higher derivatives; general wave map systems | U(1) |
| Touati 2206.12318, 2206.13062 [T], 2402.17530 (Ann. PDE 2025) [A] | reverse conjecture for finitely many null dusts | no symmetry |
| Huneau–Luk 2403.03470 (2024) [A] | forward conjecture | generalized wave gauge |
| Huneau–Luk 2506.21779 (2025) [A] | reverse direction for massless Vlasov limits | U(1), small data |
| Le Floch–LeFloch 1912.12981; **2605.31585** (2026-05-29) [A] | torus symmetry, square-integrable connection, **scalar field allowed**: stability for well-prepared data, and measure corrections to the stress tensor for oscillating data | T² symmetry, no center |
| **"Vacuum transport without a prescribed wavelength"**, Alexandre, hexagon 2612.03419 = Zenodo 25485048 (December 2026) **AI** [A] | forward conjecture, no gauge, first derivatives in L^p, p > 3, smooth limit, dimension at least 4 | vacuum |
| **Ma–Tao–Zhang**, GitHub Oho1e/Burnett-Conjecture-Lean (manuscript 2026-12-20) **AI-assisted**, Lean [A] | forward conjecture, no gauge or symmetry, first derivatives bounded, smooth limit | vacuum |
| Wen, Zenodo 25726432 (2026-12-29) **AI** [A] | local reverse statement for smooth massless Vlasov limits | vacuum |
| Patenou 2612.35718 (2026-12-21) [A] | defect measures for Einstein–Vlasov | Bianchi class B |

**The published open problem.** Huneau–Luk 2404.07659, Section 8.10 [R]: the low-regularity theorem for angularly regular spacetimes "holds also more generally for … the Einstein–scalar field system with exactly the same proof. This should allow one to extract a limit and to analyze the limiting spacetime." Then: "**Problem 8.13. Characterize the high-frequency limits of solutions to the Einstein–Maxwell system or the Einstein–scalar field system.**"
- [I] So away from the center, "the limit is a scalar field plus two measure-valued null dusts" is expected by experts. The new content of our plan is at the center, at the singular point, and for smooth data.

## 2.3 Null dust in spherical symmetry

| item | content |
|---|---|
| Moschidis 1704.08681, 1704.08685, 1812.04268, 1812.04274 [T; 1704.08681 also C] | instability of anti-de Sitter space for Einstein–null dust with an inner mirror and for massless Vlasov. Well-posedness in a very weak topology that "is only expected to hold in spherical symmetry" (Huneau–Luk) [R] |
| Faraoni–Côté 1812.06457 [A] | a massless scalar field with null gradient *is* a null dust. A later paper, 2012.09125 [A], explains why such a field cannot source a Vaidya metric. So an exact solution and a weak limit behave differently |
| Bick 2602.15786 [A] | charged null dust with a bounce surface |
| Smith 2611.22970 [A] | thin shells form in spherical dust collapse; generic smooth data have a piecewise smooth development with finitely many shells |
| Kehle–Unger 2402.10190 [A] | smooth Einstein–Maxwell–Vlasov beams that interpolate between dispersion and collapse |
| Burnett gr-qc/9404049 [A] | closed universes with scalar field or null dust; not a limit theorem |

## 2.4 Is the attack still open?

**Yes.** Not found in the searches: a weak-limit theorem for the spherically symmetric Einstein–scalar field system that includes the center; an exclusion of null dust limits at a first singular point for smooth data; a concentration-compactness profile decomposition for this model; or any use of Burnett-type results near a naked singularity.
- **First step:** compare the plan with Proposition 4.7 of 2612.33501. State what a window without small flux adds.
- **Cite** Problem 8.13.

*Searches:* arXiv: 23 keyword queries. INSPIRE forward lists: 1907.10743 (15), 2009.08968 (21), 1706.09501 (25), 2403.03470 (9), 2404.07659 (5), 2402.17530 (6), 2506.21779 (3), and 1011.4920 since mid-2024 (38). OpenAlex: 2 forward lists, 1 text search. Zenodo: 4. GitHub: 2. Physics Commons: 4. Hexagon: 2. Web: 1. Author listings: 5.

---

# 3. Non-spherical perturbations of the critical solution

**Rating: partial.** The linear decay is known numerically. One sector has an AI proof under stated assumptions. A nonlinear theorem was not found.

## 3.1 Is there a growing l = 2 mode?

| source | method | finding |
|---|---|---|
| **Martín-García–Gundlach gr-qc/9809059** (1998; PRD 1999) [A] | linear perturbations | "all nonspherical perturbations decay" |
| **Choptuik–Hirschmann–Liebling–Pretorius gr-qc/0305003** (2003) [A] | axisymmetric evolution | "indications of a growing, non-spherical mode". The growth continues "until a bifurcation occurs" into two centers. The authors ask whether the mode is real or marginal and destabilized by numerical error |
| Healy–Laguna 1310.1955 (2013) [A] | 3-dimensional, Y₂₁ deformation | exponent about 0.37; not close enough to the threshold to confirm echoing |
| Deppe–Kidder–Scheel–Teukolsky 1802.08682 (2018) [A] | 3-dimensional | with 35 percent of the power in l = 2, the critical solution is the spherical one |
| **Baumgarte 1807.10342** (2018) [A] | axisymmetric, tuning about 10⁻¹² | small deformations are damped oscillations, at the rates of 1998. **Large** deformations grow and show some evidence of bifurcation. "perturbations that are stable in the linear regime can become unstable in the nonlinear regime" |
| Marouda and others 2402.06724 (2024) [C]; 2511.04649 (2025) [A] | complex field | same picture for twist-free data. With angular modes m = 1, 2: other critical solutions, no bifurcation in the families tested |
| **Gundlach–Baumgarte–Hilditch 2404.15839** (2024) [A] | null coordinates, tuning about 10⁻¹⁵ | for moderate non-sphericity the Choptuik solution persists. The non-spherical part is "almost-linear" until the end. Null generators fail to reconverge for larger deformations |
| Gundlach–Hilditch–Martín-García, review 2507.07636 (2025), Section V.1 [R] | review | "The apparent contradiction was resolved by further numerical time evolutions." Heuristic picture: the rate of the dominant non-spherical mode increases with the non-sphericity "eventually becoming positive" |

- The least damped mode is l = 2, polar, with a real part of about −0.02 [seen in a search summary of 2404.15839; confirm before use].
- I found no later study (up to December 2026) that reports a *linear* growing mode for the real scalar field.
- **Consequence [I].** A theorem for small non-round disturbances agrees with the numerics. A uniform theorem for moderate disturbances is contradicted by them. The damping is weak, so the allowed size can be very small.

## 3.2 Rigorous claims on the critical solution

- **Gonçalves, "No Unstable Polar Quadrupole Mode for Choptuik's Critical Spacetime", Zenodo 24845615 (2026-12-05), AI** [R: theorem, scope, outlook]. Under explicit assumptions on the background data and on the identification of computed operators, every polar l = 2 mode with non-negative growth rate is pure gauge, in a class with summable Fourier–Chebyshev coefficients.
  - Not treated: axial modes, polar l = 1, polar l ≥ 3, and a bound that is uniform in l.
  - It says that linear stability on an evolution space and nonlinear stability are not addressed.
- Spherical results (Gonçalves, Matuzas, Hernanz, Kuang, Sun, Tunguz) are in PRIOR_WORK_4.md G.2 and 1.3 here. All are spherical.
- **A nonlinear theorem for the interior past cone of an echoing solution under non-spherical perturbations: not found.**
- **The phrase or idea "mean blueshift rate stays positive on a perturbed past cone": not found.** The nearest works treat the exterior of cones that are given: An–Wu 2607.07134 and 2609.04723, Zhou (PRIOR_WORK_4.md A.3.1), and Li–Li 2609.15107.

## 3.3 Templates

| item | result | use |
|---|---|---|
| **Glogić–Hilditch–Wallauch 2512.16623** (2025-12-18) [A] | existence and nonlinear stability, with exact codimension, of **discretely** self-similar blowup for a wave-maps type equation. Radial for d ≥ 2 | the only nonlinear theorem that I found for echoing blowup of a geometric wave equation; no non-radial part |
| **Reiterer 1510.05310** (2015) [T; C] | finite-codimension stability for some time-periodic hyperbolic equations by compact resolvents | motivated by this exact problem, according to Gonçalves |
| **Weissenbacher–Koch–Donninger 2503.02632** (2025); **Donninger–Moscatelli 2601.19515, 2601.19516** (2026-01-27) [A] | wave maps without symmetry: mode stability in d = 3, then d ≥ 4, and nonlinear stability of the explicit self-similar blowup | best template for passing from symmetric to general perturbations |
| Chen–Donninger–Glogić–McNulty–Schörkhuber 2209.07905 (2022) [A] | codimension-one stability up to near the Cauchy horizon, quadratic wave equation, d = 7, radial | codimension one, region beyond the cone |
| Donninger 1003.0707 [A]; Donninger–Schörkhuber 1411.7905 [T]; Ostermann 2304.08187 [T] | the method in similarity coordinates | base method |
| Anonymous, Zenodo 25756595 (2026-12-29), AI [A] | the first excited self-similar wave map is a local threshold, corotational | analog of the threshold statement |
| Krieger 1705.03907; Burzio–Krieger 1709.06408; Krieger–Miao 1803.02706; Krieger–Miao–Schlag 2009.08843 [A] | stability of type II blowup, codimension three then one; wave maps without corotational symmetry | not self-similar |
| Kadar–Kehrberger 2602.03963 [A] | exterior stability up to the Cauchy horizon, model equations | exterior half |
| Guo–Hadzic–Jang–Schrecker 2509.12435 (2025) [A] | nonlinear stability of Larson–Penston collapse, **radial**, partly computer-assisted | matter model |
| Merle–Raphaël–Rodnianski–Szeftel 1912.11009 [A]; Li–Zhou 2501.07073 [T] | implosion; non-radial stability of self-similar Keller–Segel blowup | finite-codimension and non-radial methods |

## 3.4 Is the attack still open?

**Yes.** Two cautions.
1. AI groups work on the linear part now. The l = 2 sector has a claim. The sectors l ≥ 3 and axial are listed there as future work.
2. The plan needs less than full stability. Positive mean blueshift on one perturbed cone is a weaker conclusion than decay of all modes. I did not find anyone who uses this weaker goal.

*Searches:* arXiv: 18 keyword queries. INSPIRE forward lists: gr-qc/9809059 (66), gr-qc/0305003 (105, newest read), 1807.10342 (31), 2606.27431 (4), 2512.16623 (1), 2503.02632 (1). OpenAlex: 3 forward lists, 1 text search. Zenodo: 6. GitHub: 4 and one user listing. Physics Commons: 5. Hexagon: 4. Web: 2. Author listings: 3.

---

# 4. Completeness of future null infinity without symmetry

**Rating: partial.** Completeness is proved near Minkowski, near Kerr in vacuum, near some large dispersive scalar solutions, and in some constructed collapse solutions.

## 4.1 What is proved

| region | item | statement |
|---|---|---|
| near Minkowski | Christodoulou–Klainerman 1993; Klainerman–Nicolò 2003 [N/C] | global stability; exterior version with "a non-empty piece of future null infinity" for large data (Luk–Oh's description) |
| near Minkowski, recent | Shen 2611.36865 (2026-11-27) [A]; Luk–Oh–Warnick 2606.31090 [A]; Shen 2405.00735 [T] | borderline decay; other gauges; exterior |
| **large dispersive, Einstein–scalar** | **Luk–Oh 2108.13379 (2021)** [A, R in part] with **Kilgore 2108.13377** [A] | Any regular, future geodesically complete, asymptotically flat solution that approaches Minkowski fast enough is globally stable **without symmetry**. Applies to a class of large spherical scalar-field solutions |
| near Schwarzschild | Dafermos–Holzegel–Rodnianski–Taylor 2104.08222 [R: the relevant clause] | finite-codimension data: "possesses a complete future null infinity I⁺", and J⁻(I⁺) has a regular event horizon |
| near Kerr, small a | Klainerman–Szeftel 2104.11857, Giorgi–Klainerman–Szeftel 2205.14808 [N] | stability, vacuum |
| **near Kerr, all \|a\| < M** | Hintz 2606.28253 (2026-06-26) [N]; **Szeftel 2609.40068 (2026-09-30)** with Ma–Szeftel 2603.23437 [A] | two independent claims for the full subextremal range, vacuum. The second one is new to our notes |
| Kerr–Newman | Fang–Giorgi–Wan 2612.34877 [N] | only the asymptotic region |
| short retarded time, large data | Li–Zhu 1406.0048, 1502.06257 [A] | the solution exists in a uniform neighborhood of a complete null cone, so one can "define a segment of the future null infinity". They note that global existence in retarded time is weak censorship |

## 4.2 Trapped surface implies complete null infinity

- **Spherical symmetry:** Dafermos gr-qc/0403032 [N]; Kommemi 1107.0949 for charged fields [N]; used in An–Lim 2005.04090 [T] and An–Tan. Cicortas 2605.19143 is the 2+1 version [N].
- **Outside symmetry: open.** Li–Li–Zhu 2609.23357 (2026-09-20) [R]: "outside spherical symmetry, it is not known whether the existence of such a closed trapped surface would lead to a black hole (i.e., complete future null infinity)."
- **A conditional statement "trapped surface plus conditions gives complete null infinity" outside symmetry: not found.** Shen–Wan 2506.16117 (multiple collapse regions) *assume* weak censorship to conclude that black holes form [A].
- Ellithy 2605.18730 [A] goes in another direction. It assumes a "quasi final state" and proves a Penrose inequality.

## 4.3 Collapse solutions without symmetry

| item | content |
|---|---|
| **An–He 2505.11399 (2025-05-16); summary doi 10.5802/slsedp.189 (2026)** [A, R: Theorem 1.1] | vacuum short-pulse data that form a trapped surface and then settle to a slowly rotating Kerr black hole. The argument joins trapped-surface formation (An–Luk) to Kerr stability (Klainerman–Szeftel). For the data near Kerr the text states "a complete future null infinity" [R] |
| Li–Mei 2005.01249 (CMP 2020) [A] | vacuum collapse with a black hole region, by gluing; no symmetry |
| Kehle–Unger 2304.08455 [A] | vacuum collapse to exact slowly rotating Kerr in finite advanced time |
| Athanasiou–Lesourd 2009.03704 [T] | Cauchy data for dynamical horizons |
| Chen–Klainerman 2607.11236 [A] | trapped surfaces from space-like data |
| Iarochkin and others, Zenodo 25536083 (2026-12-22), AI [A] | complete vacuum data, equal outside a ball: one development is complete, others contain n trapped spheres, with the same infinite *early* half-line of null infinity. So a finite record at infinity does not decide completeness |

## 4.4 Around spherically symmetric collapse

- **Nonlinear stability of a dynamical collapse exterior (Oppenheimer–Snyder or scalar field) without symmetry: not found.**
- **Alford 1910.02752 (Ann. Henri Poincaré 2020) and Cambridge thesis** [A]: *linear* waves on Oppenheimer–Snyder. Energy is bounded forward and backward. The scattering map is bounded forward only. The method needs only that the star collapses, according to a search summary.
- Linear perturbations of the dust cloud: Mars–Mena–Vera 0805.4179 [T]; Ortiz–Sarbach 1706.05584 [T].
- Andréasson–Rein 2410.06701 [A]: Vlasov data near Oppenheimer–Snyder form a black hole, spherical.
- Decay in spherical scalar collapse: Dafermos–Rodnianski gr-qc/0309115 [T]. Black hole examples with prescribed masses: Luk–Oh–Yang 1702.05717 [A]. Moduli space near Reissner–Nordström: Angelopoulos–Kehle–Unger 2603.10378 [A]. Einstein–massless Dirac, spherical, with "a complete future null infinity": Tresoldi 2611.03708 [A].
- Quasilinear waves on Kerr: Dafermos–Holzegel–Rodnianski–Taylor 2212.14093 [A].
- **Schwarzschild or Kerr stability for the coupled Einstein–scalar field system without symmetry (Λ = 0): not found in 5 keyword queries, 1 web search, and the citation lists.** For Λ > 0, the paper 1612.04489 (Kerr–Newman–de Sitter) remarks that a massless scalar can be coupled (search summary only).

## 4.5 Bondi mass loss as a tool for completeness

Not found outside symmetry: 2 arXiv queries and 2 Physics Commons queries. In An–He the Bondi mass appears *after* completeness is known. In spherical symmetry the monotone Hawking mass has this role [N].

## 4.6 Is the attack still open?

**Yes, as a theorem. The strategy is partly known.** [I] A natural proof has three steps:
1. The spherical collapse exterior approaches Schwarzschild at late time (known decay in spherical symmetry).
2. A small non-spherical disturbance stays small up to a late slice (Cauchy stability, plus a region near null infinity as in Luk–Oh).
3. From that slice, use black hole stability without symmetry **for the Einstein–scalar field system**.

An–He used the same pattern in vacuum. The missing published input is step 3 with the scalar field. So the size of our task depends on whether the vacuum proofs extend to a coupled massless scalar field. Two easier variants:
- *Dispersive* backgrounds: already done by Luk–Oh. Do not repeat.
- *Vacuum outside a compact star:* the exterior is Schwarzschild, so vacuum Kerr stability covers the late exterior. The remaining part is the matter region up to a late slice.

*Searches:* arXiv: 32 keyword queries. INSPIRE forward lists: gr-qc/0403032 since 2023 (24), 1107.0949 since 2023 (33), 2104.08222 since mid-2025 (53), 2108.13379 (6), 1605.03893 (3), 2505.11399 (4), 2005.01249 (9), 2607.11236 (2), 2606.28253 (20). OpenAlex: 3 forward lists, 2 text searches. Zenodo: 6. GitHub: 4. Physics Commons: 7. Hexagon: 6. Web: 3. Author listings: 9.

---

# 5. Recommended actions

1. **Topic 1.** Reformulate the target as a class-wide statement, or as a border for general singularities. Read Zheng's Theorem 3.1 and Li's Theorem 1.3 as the two neighbors. Settle SZ_CONFLICT.md first, because it decides if the "false" side has any proof.
2. **Topic 2.** Read 2612.33501, Section 4, line by line before new work. Then attack windows where the flux does not become small.
3. **Topic 3.** Use the weak goal (one cone, positive mean blueshift). Do not plan a uniform result for moderate non-sphericity.
4. **Topic 4.** Check first whether the Kerr stability proofs state an extension to a massless scalar field. This decides the cost.
5. New citations for our files: 2108.13379, 2108.13377, 2505.11399, 2609.40068, 2009.08968, 2404.07659, 2611.07762, 1510.05310, 2601.19516.

# 6. Limits of this sweep

1. Query counts are approximate (about 10 percent). Some searches served two topics and are counted once or twice.
2. Semantic Scholar was not used. MathOverflow: 1 query, 4 titles, nothing relevant to a rating.
3. Two arXiv number guesses in the topic 3 lists pointed to unrelated papers. I discarded those results.
4. arXiv keyword queries search abstracts only. A lemma inside a long paper can be missed.
5. The draft "Vanishing mass ratio and globally naked singularities" was seen only as quoted. Its proof and its exact modulus of continuity are not public, as far as I found.
6. Szeftel 2609.40068 and Hintz 2606.28253 were not read beyond the abstract (a text search of Hintz for "scalar field" gave only a reference title).
7. INSPIRE does not index Zenodo, GitHub, Hexagon, alphaXiv, or Physics Commons. OpenAlex indexes Zenodo and alphaXiv records; this is how the item by Tunguz was linked.
8. PDFs were opened as temporary files for reading and then deleted.
