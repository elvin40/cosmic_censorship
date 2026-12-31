# Cosmic censorship: literature map and candidate list (2026-12-27)

## 0. How to read this file

- [R] = I opened the source and read the cited statement.
- [A] = I read only the abstract, a README, or a repository listing.
- [C] = the claim comes from another paper that I read, not from the original.
- [M] = my own derivation. No other agent has checked it.
- [unverified] = memory or a search snippet.
- "AI preprint" = a public manuscript written mainly by an AI system. I found no human referee report for any of them.
- "Closed" in this file means "a public claim exists", which includes AI-only claims. It does not mean "checked".

## 1. Summary

1. The tracker lists cosmic censorship (rank 4) as open. That is correct for the full conjecture, but the tracker omits a large local claim. OpenAI family 264 claims the Christodoulou (C^0 with W^{1,2}_loc) form of strong censorship, Baire-generic, without symmetry, near every fixed rotating subextremal Kerr bridge.
2. The spacetime Penrose inequality proof is an elliptic, initial-data-only proof. It gives no information about evolution, horizons, or naked singularities. The planned point of attack does not work.
3. Hintz (arXiv:2606.28253) claims nonlinear exterior stability of Kerr in the full subextremal range. With Dafermos-Luk, this gives C^0 stability of the Kerr Cauchy horizon, so the C^0 form of strong censorship is false (subject to review of that preprint).
4. Weak censorship depends on the function space, even for the spherical scalar field. It holds for absolutely continuous data. It is false in the threshold Hoelder class (Zheng 2026). It is open for smooth data.
5. The field moves quickly. In the last six weeks, AI-assisted authors posted claims on Choptuik threshold universality, the Evans-Coleman solution, Sobolev thresholds in spherical symmetry, linear Kerr-de Sitter censorship, and failure of censorship for Lambda > 0. I removed the candidates that these claims close.
6. Top candidate: extend family 264 from W^{1,2} to W^{1,s} for every s > 1. I traced the proof. The exponent 2 enters at one place only, and the packet amplitude is a free parameter (Section 7.1).

## 2. The 2026 AI preprints

### 2.1 Spacetime Penrose inequality (family 260, openai/math)

Source [R]: https://github.com/openai/math/blob/main/preprints/The-spacetime-Penrose-inequality-and-enclosing-area-September-27-2026/paper.pdf

#### 2.1.1 Exact theorem

- Definition 1.1. (Omega^n, g, K), n >= 3, is smooth, connected, orientable, and complete, with one Euclidean end and nonempty compact smooth boundary S. Constraints: 2 mu = R + (tr K)^2 - |K|^2, J_i = grad^j K_ij - d_i tr K, with mu and |J| integrable.
- Energy condition: dominant energy condition mu >= |J|.
- Horizon notion: S is weakly future trapped, theta_+ = H_S + tr_S K <= 0. S is NOT assumed outermost or outer minimizing. No condition is imposed on the other null expansion.
- Area notion (Definition 1.2): A_min,g(S) = infimum of area over full enclosing cuts, that is, boundaries of connected domains that contain the end. It is not the apparent-horizon area. Ben-Dov and Carrasco-Mars counterexamples exclude the apparent-horizon versions.
- Theorem 1.3. If g - delta = O_6(r^-q), K = O_5(r^(-1-q)), (n-2)/2 < q < n-2, E > |P|, and A_min > 0, then m = (E^2-|P|^2)^(1/2) >= (1/2)(A_min/omega_{n-1})^((n-2)/(n-1)). Corollary 1.4: E > |P| is automatic.
- Theorem 1.5. For n = 3, 4 the decay O_2, O_1 with q > (n-2)/2 is sufficient, and A_min > 0 and E > |P| are conclusions.
- Rigidity is not in this paper. The companion "Equality and rigidity in the spacetime Penrose inequality" [A] gives a Schwarzschild-Tangherlini slice under a connected, outermost, outer-minimizing future horizon hypothesis.

#### 2.1.2 Method

1. The proof uses only the initial data. It does not solve the Einstein evolution equations.
2. It first replaces the end by a boosted vacuum Schwarzschild end with matching charges.
3. It bends that end to a rest slice, so P = 0 and K has compact support.
4. A conformal change e^{2s} g, e^s K repairs the constraint error and makes the energy condition and the trapping strict.
5. A proper comparison map controls every enclosing cut during these changes (Proposition 3.1).
6. It fills the inner boundary smoothly, so no inner boundary flux exists.
7. On the filling it solves a coupled system for a graph height and a conformal factor. This is a modified generalized Jang system in the line of Schoen-Yau and Bray-Khuri.
8. The trace equation contains a penalty with a large parameter N, and the divergence term has a prescribed nonzero source. The zero-divergence coupling is known to fail (Jaracz).
9. A scalar-curvature identity separates mu - |J|, coercive squares, and a divergence.
10. A barrier gives a lower bound for the conformal factor. This bound protects the area of every cut up to e^{-(n-1) epsilon}.
11. A Michael-Simon Sobolev inequality on the graph gives a polynomial-in-N upper bound before uniform ellipticity is known.
12. Continuation, a degree argument, and exhaustion then give a smooth solution for each fixed N.
13. The energy increases by at most P_N (e^{-N eps} + e^{-N eps/2}).
14. A second conformal change, large inside the filling, forces a perimeter-minimizing frontier out of the filled region.
15. The exterior of that frontier has R >= 0 and a locally perimeter-minimizing, outer-minimizing frontier. Its singular set has dimension <= n-8.
16. The Riemannian Penrose inequality (Bray-Lee for n <= 7, a companion conformal-flow paper for all n) is applied for each N.
17. Then N tends to infinity, epsilon tends to 0, and the end preparation is removed.
18. No spinor, spacetime harmonic function, or inverse mean curvature flow is used.

#### 2.1.3 Trapped surfaces and evolution

- The word "censorship" occurs once, in the motivation paragraph. The paper has no "future work" or "open questions" section (I searched the full text for these terms).
- No estimate in the paper concerns MOTS stability, MOTS existence, or existence of an event horizon. The trapped boundary enters only as a sign, theta_+ <= 0. The paper states that outermostness is not required.
- (i) Trapped surface implies horizon or complete null infinity: no information.
- (ii) No naked singularities in a class: no information. A true Penrose inequality is a necessary condition for censorship. It is not sufficient.
- The bibliography discussion mentions Ellithy, who proves an area bound under a "quasi-final-state" condition on the future development [C]. That is the only evolution-type hypothesis near this circle.

**Judgment.** The campaign premise "its proof must control collapse geometry without assuming censorship" is false. The proof is elliptic and static. It is not a point of attack for weak censorship. Its reusable parts are the coupled Jang solver and the constraint-preserving end replacement.

### 2.2 Local strong cosmic censorship near Kerr (family 264, openai/math) -- the decisive find

The tracker lists cosmic censorship as open, but family 264 already claims a large local case of the strong form. All three papers are dated 2026-09-23. They have no Lean formalization (no entry in lean/formalization.yaml), and history.md shows no correction or withdrawal up to 2026-12-25.

1. [R, introduction and Section 2] "Generic Future Inextendibility with Square-Integrable Connection Near a Fixed Kerr Spacetime" (59 pp.). **Theorem 1.2.** For every M > 0 and 0 < |a| < M there is eps(M,a) > 0 such that the set of smooth two-ended vacuum data in U_eps = {p_10(d - d_Kerr) < eps}, whose full MGHD admits a future C^0 with W^{1,2}_loc extension, is meagre in U_eps. The extension need not be vacuum. No symmetry is assumed. This is the Christodoulou formulation, local and Baire-generic.
2. [R, introduction] "Generic C1 Future Inextendibility Near Rotating Subextremal Kerr Spacetimes" (68 pp.).
3. [R, introduction] "Quantitative Near-Kerr Evolution and Generic C2 Future Inextendibility" (151 pp.). Theorem 1.2: the C^2 version. It also builds its own near-Kerr exterior evolution for arbitrary O(r^-1) symbol tails, on finite slabs. It states "a global nonlinear stability statement for this data class is not assumed".

Stated limits (verbatim from paper 1): "No nonrotating or extremal case, estimate uniform as |a| tends to 0 or M, or genericity outside these neighborhoods is asserted. Nor is inextendibility asserted to be open." From paper 3: "It is not a global assertion for all vacuum initial data".

Method. A hypothetical extension gives an open (or positive-measure) family of timelike geodesics with bounded curvature, holonomy, or averaged holonomy. This gives countably many closed tests. Each test is violated by an exact vacuum perturbation: a late, high-frequency Gaussian-beam wave packet, amplified by the blueshift along one Cauchy-horizon branch, with an exact constraint correction. The Baire theorem then gives the result. The proof avoids every Price-law lower bound. That is the new idea compared with Luk-Oh, Gurriaran, and Luk-Sbierski, who need lower bounds on radiation tails.

Status of the claim. Sung-Jin Oh (Berkeley) started a reading group (essay dated 2026-10-10 to 10-16) [A: first pages]. He states no verdict on correctness [C, postcutoff.com]. The community repository mathcommunity/oai-math-revised lists no error [R, AGENT_NOTES.md, 2026-10-21]. The 151-page foundation paper uses the unrefereed linear stability preprint of Haefner-Hintz-Vasy (arXiv:2506.21183) for its stationary estimates.

**The transferable tool: "finite packet plus Baire category" replaces sharp tail asymptotics.** This tool is not specific to Kerr.

### 2.3 Euler and Navier-Stokes blowup

- Euler [R, Sections 1-2]: smooth, compactly supported data, no force, finite-time blowup. The method is NOT self-similar and NOT computer-assisted. It is an infinite iteration. A localized high-frequency packet grows on a parent flow by the Lifschitz-Hameiri / Friedlander-Vishik geometric-optics system. It becomes the shear of the next stage. The initial increments are summable in every H^m. The limit datum is one point; no stability or genericity is claimed.
- Navier-Stokes [R, Sections 1-3]: zero data and a smooth, compactly supported FORCE; it proves alternatives (C) and (D) of the Fefferman statement. The method is an anisotropic self-similar axisymmetric core (l_r ~ tau^{1/2}, l_z ~ tau^{1/2-h}) plus oscillatory pulses whose mean Reynolds stress cancels the singular residual. The residual that remains is a smooth force.
- Stable NLS blowup (family 371) [R, introduction]: type-I self-similar blowup for the defocusing equation on T^12 with an OPEN set of data. The method is a rational or integer certified spectral count on Re lambda >= -1/32, followed by a graph and a degree argument. This is the closest 2026 template for validated self-similar profiles with a full unstable-mode count.

#### 2.3.1 Transfer to naked singularities

- The forced Navier-Stokes method does not transfer to vacuum. A "force" is a stress-energy tensor, which must be conserved and must satisfy an energy condition. The residual of an approximate metric is automatically divergence-free, but its energy condition is not controlled.
- The Euler iteration transfers in principle to the blueshift: an exponential geometric-optics gain exists near a naked singularity or an inner horizon. Family 264 uses exactly one step of such a packet. An infinite iteration would produce singular solutions, not generic censorship.
- For censorship the useful direction is the reverse one: use a packet or shell to DESTROY a naked singularity (Christodoulou's method).
- The NLS paper transfers as a technique: validated profile, validated mode count, and matched stable manifold. See candidates in Section 7.

### 2.4 Other adjacent families in openai/math

I searched all titles and abstracts in CONTENTS.md (764 manuscripts, 382 families) for relativity, wave, blowup, and geometric-analysis terms.

| Family | Content | Use here |
|---|---|---|
| 260 | Penrose inequalities: neutral, charged, Kerr-Newman axisymmetric, anti-de Sitter, Bondi mass | Initial data only |
| 264 | Local strong censorship near Kerr (3 papers) | Main tool |
| 079 | Local smoothing for the Euclidean wave equation | None direct |
| 335, 336 | Scalar curvature, simplicial volume, Urysohn width | None direct |
| 348 | Einstein four-manifolds, Riemannian | None |
| 351 | Ricci flow: scalar-curvature extension; high-dimensional counterexample | None direct |
| 352 | Finite-time singularity of Calabi flow | None direct |
| 355 | Unique tangent flows at the first singularity, mean curvature flow | None direct |
| 362 | Global smoothness of 3D relativistic Vlasov-Maxwell | Matter model input for Einstein-Vlasov-Maxwell; no gravity |
| 371 | Stable self-similar blowup for defocusing NLS on T^12 | Method template for validated mode counts |
| 376 | Computation in forced Navier-Stokes flows | None |
| 375 | De Giorgi conjecture in dimension 8 | None |

There is no paper on wave equations on black holes except the Kerr evolution inside family 264.

### 2.5 anthropics/formal-math and the tracker

- formal-math contains zeta23, 3sum-apsp, eth, vp-vnp, lattices, and isp-hilbert-spaces [R, README]. None is adjacent to relativity or hyperbolic PDE.
- Tracker data.js [R]: rank 4 cosmic censorship has no "kind", "status", or "date" field, so it is open. Ranks 42 (soliton resolution), 65 (Yau conjectures), and 86 (Nirenberg problem) are open. Rank 99 (De Giorgi) is "proof claimed", level "written", not Lean-checked. Rank 21 (Penrose inequality) is "Lean-checked proof". No other entry is about general relativity.

## 3. Weak cosmic censorship: exact frontier

### 3.1 Spherical Einstein-scalar field, 3+1

1. Christodoulou 1999, as restated by Cicortas (Theorem 1.4 of arXiv:2605.19143) [C]: the exceptional set E of data with a locally naked singularity has positive codimension in the space AC of absolutely continuous data of finite total variation.
2. Gap in the literature [R, Cicortas Section 1.4.1]: "there is no published account" of the step that every naked singularity has infinite blueshift. An-Chen-He (arXiv:2610.20469 and 2612.33501) [A] and Cicortas with collaborators (in preparation) now claim this step.
3. An-Tan v2 (arXiv:2402.16250) [A; theorem location only]: weak censorship for the spherical Einstein-Maxwell-charged scalar field system, in the AC class, with codimension-one genericity. The extension principle above is its Appendix B.
4. Naked singularity examples: Christodoulou's k-self-similar family, 0 < k^2 < 1/3, data in C^{1, k^2/(1-k^2)} [R, Zheng Theorem 1.1].
5. **Zheng, arXiv:2605.16235, Theorem 1.3 (precise form Theorem 3.1), with Singh-Zheng arXiv:2605.16095** [R]: for 0 < k^2 << 1 these singularities are nonlinearly STABLE for spherical perturbations in the localized threshold Hoelder space. So weak censorship is false in that class.
   - Correction (2026-12-29): our results contradict this. The proof of Singh–Zheng Proposition 5.38 fails at Lemma 5.36 (σ = −1); Lean checks that the printed statements are inconsistent (`lean/SinghZheng/REPORT.md`), and a growing mode exists for every 0 < k² < 1/3 (`k_selfsimilar/SECOND_READ.md`, `feedback/SZ_CONFLICT.md`). Do not use the stability claim as an input.
6. Li, arXiv:2508.07655 [A]: interior perturbations below the threshold regularity produce black holes.
7. **Smooth data: open.** Cicortas [R]: "the question of weak cosmic censorship in a smoother topology remains open even in this setting."
8. 2+1 dimensions with Lambda < 0: Cicortas Theorem 1.1 [R] proves weak censorship in C^k for every k >= 2, with an open and dense generic set. The mass gap (Theorem 1.2) gives infinite blueshift. Cicortas-Rodnianski, arXiv:2612.15843 [A], give locally naked singularities at the threshold from regular data.

### 3.2 Critical collapse

1. Reiterer-Trubowitz (arXiv:1203.3766): computer-assisted existence of the Choptuik solution in a neighborhood that extends slightly beyond the past light cone [C, review arXiv:2507.07636].
2. AI-assisted claims since October 2026 [A]: exactly one unstable spherical mode (Goncalves, Zenodo 23270506); singular exterior with incomplete null infinity from smooth characteristic data (Zenodo 24226610); threshold hypersurface, scaling law, and naked singularities on the threshold for an open set of C^k asymptotically flat data (Kuang, physics-commons issue 8444, 2026-12-26: "no human has read it"; mode count added 2026-12-29 from papers/ZENODO_THRESHOLD.md: exactly 4 multipliers of the linearized half-echo map with modulus above 1/2, namely -lambda_1, -e^H, -1, and 1, with lambda_1 = 100.15346... and H the half echo); large-D existence (github.com/nmoinvaz/choptuik-large-d).
3. Consequence: the local spherical Choptuik problem is closed by claims. A small neighborhood of Choptuik data is consistent with smooth weak censorship. The global smooth statement stays open.
4. Perfect fluid, p = rho/3: existence and exactly one growing spherical mode are claimed (Zenodo 24327088, 2026-11-18) [A].
5. Added 2026-12-29, from papers/ZENODO_THRESHOLD.md. Mode results for the threshold solution, all computer-assisted, produced mainly by AI systems, and unrefereed:
   - Goncalves, Zenodo 25547669 (version 3 of 23270506): exactly one growing physical mode modulo gauge, simple, rate in [2.674040, 2.674115]. Linear modes only. Our reader found no failing step.
   - Hernanz (github.com/marcoshernanz/critical-collapse), Matuzas (Zenodo 25566023 and 25605047), and Kuang (item 2): they enclose the background and the linear evolution, bound all other multipliers of the half-echo map, and claim that the nonlinear threshold set is a hypersurface. We did not audit these proofs.
   - Consequence: we dropped our planned computer-assisted proof of the growing mode.

### 3.3 Outside spherical symmetry

1. Vacuum naked singularities: Rodnianski-Shlapentokh-Rothman (arXiv:1912.08478, exterior) and Shlapentokh-Rothman (arXiv:2204.09891, interior) [A]. The data have low regularity [C, Cicortas]. The regularity of the inner Cauchy horizon "remains open" [R, An-Wu 2609.04723].
2. Instability of a class of these vacuum solutions: claimed by Zhou (Zenodo 24355964, 2026-11-18; AI-generated text) [A]. It gives trapped surfaces and a dense G_delta statement with fixed incoming data, under conditions on the parameters. An's remark that the scalar-field method may apply to vacuum is quoted in the review [C].
3. Einstein-scalar field without symmetry: An (arXiv:2401.02003): anisotropic apparent horizon covers the Christodoulou singularity [A]. An-Wu (arXiv:2607.07134): non-spherical naked singularities; (arXiv:2609.04723): their instability to trapped surfaces [A and introduction R]. Li-Li (arXiv:2609.15107): interior gravitational perturbations [A].
4. **Limit of all these results** [R, Li-Li-Zhu 2609.23357]: "outside spherical symmetry, it is not known whether the existence of such a closed trapped surface would lead to a black hole (i.e., complete future null infinity)." So trapped-surface formation is not weak censorship.
5. Trapped surface formation: Chen-Klainerman from spacelike data (arXiv:2607.11236), An-Yu for Einstein-Euler (arXiv:2610.21124), Athanasiou-Mondal-Yau for massless Einstein-Vlasov (arXiv:2510.12429), Shen-Wan for charged scalar field (arXiv:2504.19976), and Li for colliding waves (arXiv:2610.26320) [A].
6. Our own notes (2026-12-29): step4/STEP4.md studies the removal of spherical symmetry. step4_check/NONSPHERICAL_CHECK.md checks the non-spherical growth on the rough k-family: an independent code reproduces the rates at late times (T = 12 to 16), but the test with the time window fixed in advance was inconclusive. The perturbation has infinite energy at the past cone, so this is not an instability theorem.

### 3.4 Other matter models

1. Einstein-Euler, p = eps rho: Guo-Hadzic-Jang (arXiv:2112.10826), Theorems 1.1 and 1.2 [R]: for sufficiently small eps, relativistic Larson-Penston solutions exist, and asymptotically flat naked singularities exist. The profile is smooth across the sound cone and the light cone [R, Li-Li-Zhu Remark 1.2].
2. Li-Li-Zhu, Theorem 1.1 [R]: these solutions are C^{1,alpha} unstable to trapped surfaces under non-spherical gravitational perturbations. "The instability of naked singularities of such Einstein-Euler system is not known even in spherical symmetry" (wording adapted). C^2 perturbations are open (Remark 1.4).
3. Einstein-dust: weak censorship is false (Christodoulou 1984) [C, Cicortas].
4. Einstein-Vlasov, spherical: Dafermos-Rendall (gr-qc/0411075) extension principle, and Andreasson-Kunze-Rein (arXiv:0812.1645) black hole formation [title and listing only]. I did not find a proof of weak censorship for large spherical Vlasov data. Current status [unverified].
5. Extremal formation: Kehle-Unger (arXiv:2211.15742): third-law counterexample for the charged scalar field. Kehle-Unger (arXiv:2402.10190): extremal Reissner-Nordstroem on the collapse threshold for Einstein-Maxwell-Vlasov; "No naked singularities occur as the extremal threshold is crossed". Czimek (arXiv:2610.35836): vacuum third-law counterexample with an exactly extremal Kerr horizon. Tapia del Moral (arXiv:2611.34542): Lambda > 0 [A]. Implication: a weak-censorship statement must allow extremal black holes on the threshold; the "third law" cannot be used as a protective mechanism.
6. Overcharging and overspinning: Sorce-Wald (arXiv:1707.05862) exclude it for Kerr-Newman at second order [title: "Kerr-Newman Black Holes Cannot be Over-Charged or Over-Spun"]. Furugori-Yoshida-Yoshimura (arXiv:2606.13592) replace this by a local trapped-surface criterion [A].

## 4. Strong cosmic censorship: exact frontier

### 4.1 Vacuum, asymptotically flat

1. Dafermos-Luk, Annals of Math. 202 (2025) 309-630 [C, bibliography data]: C^0 stability of the Kerr Cauchy horizon, for data inside the black hole that approach Kerr.
2. Exterior stability: slowly rotating Kerr by Klainerman-Szeftel (arXiv:2104.11857), Giorgi-Klainerman-Szeftel (arXiv:2205.14808), and Shen. Full range |a| < M: **Hintz, arXiv:2606.28253v2, Theorem 13.1** [A and scope text R], 339 pages, unrefereed. The class has O(r^{-1-eps0}) decay with a finite power-log expansion plus an O(r^{-3-eps0}) remainder. Dafermos-Holzegel-Rodnianski-Taylor (arXiv:2410.03639) treat quasilinear waves in the full range [C]. Kerr-Newman: open; Fang-Giorgi-Wan (arXiv:2612.34877) treat the asymptotic region only [A].
3. Lipschitz inextendibility near i^+: Gurriaran (arXiv:2603.17911), conditional on a nonlinear Price-law estimate. Luk-Sbierski (arXiv:2604.04877), conditional on upper and lower bounds at the event horizon [A].
4. W^{1,2}, generic, no radiation hypothesis: family 264 (Section 2.2), AI preprint.
5. Characteristic weak null singularities (Luk's class): Li Yangcheng, Zenodo 25110872 [R, introduction]: no C^0 with W^{1,p} future extension under L^p divergence of the initial shear, 1 < p <= 2; a C^0 with W^{1,1} extension always exists in that class. It states: "not generic regular Cauchy data or the general Kerr interior". It also reports that Luk's ICM 2022 survey expects weak null singularities to be inextendible in W^{1,p} for every p > 1 [C].

### 4.2 Spherical symmetry with matter

1. Luk-Oh, Theorem 3.14 (arXiv:1702.05715) [R]: C^2 future-inextendibility for an open and dense set of two-ended Einstein-Maxwell-real scalar data.
2. Sbierski (Duke 2022, Theorem 4.31): Lipschitz version for small perturbations of Reissner-Nordstroem [C].
3. Cameron-Sbierski, arXiv:2609.05167, Theorem 1.1 [R]: C^0 with W^{1,s}, s > 1, among strongly spherically symmetric extensions.
4. Li Yangcheng, Zenodo 25084916, Theorem 1.1 [R]: under the Luk-Oh radiation bounds, the future Sobolev spectrum is exactly {1}, with no symmetry on the extension. This closes my first idea for a spherical candidate.
5. Charged scalar field: Van de Moortel (arXiv:2001.11156), conditional C^2 result and a mass-inflation dichotomy; (arXiv:2510.07431) one-ended examples with coexisting null and spacelike singularities. Kehle-Van de Moortel (arXiv:2105.04604): amplitude blow-up depends on an oscillation condition [A].

### 4.3 Positive cosmological constant

1. Cardoso et al. (arXiv:1711.10502): near-extremal Reissner-Nordstroem-de Sitter violates the Christodoulou form at the linear level. Dias-Eperon-Reall-Santos (arXiv:1801.09694): Kerr-de Sitter respects it. Dafermos-Shlapentokh-Rothman (arXiv:1805.08764): rough data restore it [A].
2. New AI-assisted claims [A]: Neko2333OWO (Zenodo 24285821) and Perreault (Zenodo 25613655, 25620982, 25620916, 25641804), interval-arithmetic linear results; Canli and two physics-commons issues (6290, 6310), all subextremal Kerr-de Sitter, linear scalar waves.
3. D'Ambrosio (Zenodo 25663791, 2026-12-26) [A]: claims an open set of smooth Einstein-Maxwell data with Lambda > 0 whose developments extend as C^k solutions. If correct, strong censorship is false for Lambda > 0 with charge.

### 4.4 Cosmological settings

1. T^3 Gowdy: Ringstroem, C^2 [C]. S^3 Gowdy: Cacciatori-Ursino, arXiv:2612.31023, Theorem 1.1 [R], residual C^2 result. The same source states that extension "to spherical and other compact Gowdy topologies is explicitly posed" in its reference [2]. I found no S^2 x S^1 or lens-space result.
2. T^2 symmetry, vacuum, nonzero twist: Li Yangcheng, Zenodo 25266569 (C^2) and 25267147 (W^{1,4}) [R for the second]. The W^{1,2} case is stated open.
3. T^2 with collisionless matter: Dafermos-Rendall (gr-qc/0610075) and Smulevici (arXiv:0710.1351) [A].
4. Big Bang: Fournodavlos-Rodnianski-Speck (arXiv:2012.05888), full subcritical regime. Franco-Grisales (arXiv:2604.02104), localized formation without a background. Petersen (arXiv:2609.20809), linear instability modes of Kasner. Dong (arXiv:2601.06957), polarized U(1) [A]. Oscillatory BKL dynamics without symmetry stays open [A, consistent with Petersen].

## 5. Counterexample directions

1. Higher dimensions: Lehner-Pretorius (arXiv:1006.5960, 1106.5184), Figueras et al. (arXiv:1512.04532, 1702.01755, 2210.13501), and Andrade-Figueras-Sperhake (arXiv:2011.03049) [listing]. All are numerical. I found no rigorous pinch-off proof.
2. AdS4: Crisford-Santos (arXiv:1702.05490) and Horowitz-Santos (arXiv:1901.11096) [listing]. Numerical. I found no rigorous version.
3. Rigorous failures inside a symmetry class: dust (Christodoulou 1984), the scalar field in the threshold Hoelder class (Zheng 2026), and possibly isothermal fluid (candidate 7.2).

## 6. Claims of a proof, 2026

| Claim | Source | Status |
|---|---|---|
| Local strong censorship near Kerr, W^{1,2} | openai/math family 264 | AI preprint; reading group active; no verdict |
| Weak censorship, charged scalar field, spherical, AC class | An-Tan v2 | Human preprint, long |
| Weak censorship, 2+1, C^k | Cicortas 2605.19143 | Human preprint |
| Failure for Lambda > 0 Einstein-Maxwell | Zenodo 25663791 | AI-assisted, one day old |
| "Generic vacuum" weak and strong censorship | Zenodo 21706736, 21706748 (Alneel, 2026-07-30) | Only the title was read; the claim is not checked here |
| "Quantum weak cosmic censorship" | arXiv:2603.13957 | Semiclassical statement, not this problem |

I found no claim of the full 3+1 vacuum weak conjecture that has expert support.

## 7. Ranked candidates

Order: precision, evidence that it is open, availability of a concrete new tool, and feasibility.

### 7.1 Sharp Sobolev form of strong censorship near Kerr (all s > 1)

**Statement.** Fix M > 0 and 0 < |a| < M. Let U_eps be the neighborhood of family 264, Theorem 1.2 (same eps, independent of s). The set of data in U_eps whose full MGHD admits a future C^0 extension with metric in W^{1,s}_loc for some s > 1 is meagre in U_eps.

**Known.** s = 2 is family 264, Theorem 1.2. In spherical symmetry with matter, all s > 1 is claimed (Zenodo 25084916). For characteristic vacuum data, see Zenodo 25110872, which excludes the Kerr Cauchy problem from its scope. Luk's ICM survey expects the p > 1 form [C].

**Evidence that it is open.** Searches of arXiv, Zenodo, GitHub, and CONTENTS.md found no result with s < 2 for generic Kerr data.

**Idea [M].** I traced the exponent 2 through the H^1 paper.

1. Section 3 (positive family of geodesics from a weak exit) uses only local integrability of the connection. Lemma 3.3 says: "L2 integrability implies L1 integrability". So Section 3 holds for every s >= 1.
2. Proposition 7.3 uses L^2 in (7.17), (7.18), and (7.21). Put r = e^{-kappa T}. The volume factor (7.15) gives the integral of I^s <= C/r. Markov with cutoff R = r^{-1/s} e^{delta kappa T} gives an exceptional set of measure O(e^{-s delta kappa T}).
3. With loop size l = e^{-delta' kappa T} and N interpolation nodes, the extracted curvature coefficient is O(r^{1 - 1/s - delta - delta'}) + e^{o(T)} l^{N-2}.
4. The contradiction needs this to be o(A_T) with A_T = e^{-alpha T}. So the condition is alpha/kappa < 1 - 1/s - delta - delta'. For s = 2 the paper uses alpha/kappa = 1/4 < 13/32, which agrees with this formula (delta = 1/32, delta' = 1/16).
5. The present amplitude alpha = kappa/4 already covers every s > 4/3, with no change of the packet.
6. For s near 1, choose alpha = (kappa/2)(1 - 1/s), delta = delta' = (1 - 1/s)/8, and N >= 7. Corollary 4.8 and Corollary 5.3 of the C^1 companion state the linear and exterior steps for "any alpha > 0". In Theorem 5.1 of the H^1 paper I found alpha used only through alpha > 0: bootstrap e^{-alpha T/2}, error A_T^2 e^{eta T}, and the condition 2 alpha (1 - theta) > (1 + c_1) alpha. Fixed inverse-lapse losses fall on the linear residual only ("This separation is essential").
7. Take s_n = 1 + 1/n and a countable union of meagre sets.

**Main obstacles.** (a) The result depends on 278 pages of unrefereed AI preprints, and through them on Haefner-Hintz-Vasy. State it as a theorem with explicit imported interfaces. (b) A hidden use of alpha = kappa/4 may exist. The value is set only in (4.2), at the start of Section 5, and in (7.1). I read Sections 5.3, 5.4, 6.1, 6.2, and 7.3 and found no dependence beyond alpha > 0. I only searched Sections 4.1 to 4.3 and most of 5.2. (c) Related work: the two Zenodo papers treat this type of threshold.

**First verifiable step.** Write Proposition 7.3 for general s as a self-contained lemma: a smooth spacetime with an observation box, frame, volume, and finite-jet bounds (7.6)-(7.7), and an extension chart with connection in L^s, implies |D| <= C r^{1 - 1/s - delta - delta'} outside a small set. This lemma is independent of Kerr and of all AI preprints. Then audit every occurrence of alpha in Sections 4 and 5.2.

**Extensions.** Sharpness at s = 1 (existence of a C^0 with W^{1,1} extension near Kerr). The same lemma applies to other weak null singularities. Lean target: the general-s lemma, stated with coordinates and matrices; it does not need the Einstein equations.

### 7.2 Radial nonlinear stability of the relativistic Larson-Penston collapse

**Statement.** There is eps_0 > 0 such that for 0 < eps < eps_0 the Guo-Hadzic-Jang relativistic Larson-Penston solution of Einstein-Euler with p = eps rho is nonlinearly stable under small, smooth, spherically symmetric perturbations, modulo time translation. Corollary: an open set of smooth spherically symmetric asymptotically flat data produces naked singularities, so weak censorship is false for this matter model in spherical symmetry, in a smooth class.

**Known.** Existence: arXiv:2112.10826. Newtonian limit eps = 0: nonlinear radial stability, arXiv:2509.12435 [A], with a computer-assisted part of the mode count. Hunter-type (not Larson-Penston) small-eps mode counts: Maeda, Zenodo 24445536 [A]. Numerics that suggest attraction: Harada-Maeda, gr-qc/0101064 [title only].

**Evidence that it is open.** Li-Li-Zhu (September 2026) state that stability or instability in spherical symmetry "is a delicate issue" and is not known [R]. Searches of arXiv and Zenodo found nothing later.

**Idea.** Treat eps as a regular perturbation of the Newtonian linearized operator on a backward sound cone. Mode stability is an open condition once high frequencies are excluded uniformly in eps. The gauge eigenvalue is explicit, (1 - eps)/(1 + eps) [A, Maeda]. A computer-assisted version at one fixed eps is possible: Taylor models from the center and from the sonic point, and an argument-principle count, as in family 371.

**Main obstacles.** The metric couples globally in radius. The quasilinear energy estimate must close up to the light cone. The result is a counterexample for a matter model that forms singularities without gravity, so critics can call it unphysical [C, Cicortas makes this remark]. Outside spherical symmetry the solution is unstable (Li-Li-Zhu).

**First verifiable step.** Compute the profile and the radial spectrum numerically for eps in (0, 0.05). Check that the gauge eigenvalue is recovered and that no other eigenvalue has Re lambda >= 0. This is an ODE problem on one CPU.

### 7.3 Stability of k-self-similar naked singularities beyond k^2 << 1

**Statement.** For every k^2 in an explicit interval [k_1^2, k_2^2] inside (0, 1/3), and if possible for all of (0, 1/3), the Christodoulou solution (M_k, g_k, phi_k) is nonlinearly stable under spherical perturbations in the localized Hoelder class C^{1, k^2/(1-k^2)}. Alternative outcome: a certified growing mode at some k, which gives an instability threshold.

**Known.** Zheng, Theorem 1.3, and Singh-Zheng, Theorem 1.2, for k small [R].

**Evidence that it is open.** Zheng [R]: "Assuming the validity of the linearized result in [68], the nonlinear stability will hold for a larger range of k. ... It would be an interesting open problem to generalize the current nonlinear stability results to all 0 < k^2 < 1/3."

**Idea.** The nonlinear part imports the linear part as a black box. So the new work is a certified count of scattering resonances of an explicit linear ODE system in one variable. The background is a 2 x 2 autonomous ODE system. This fits one machine with interval arithmetic (ARB or Taylor models). The GPU is not necessary.

**Main obstacles.** Smallness of k also appears in the energy estimates (Section 4 of Singh-Zheng) that exclude high frequencies. The light cone is a singular endpoint with exponent k^2/(1-k^2), so standard analytic Taylor models need a change of variable.

**First verifiable step.** Reproduce the resonance function of Singh-Zheng Section 5 numerically and scan k^2 in (0, 1/3) for zeros with nonnegative growth. One scan decides whether the positive or the negative theorem is the target.

### 7.4 Vacuum gravitational collapse: an open set with weak censorship and local strong censorship

**Statement.** There is a nonempty open set V of one-ended, asymptotically flat, vacuum data on R^3 (weighted smooth topology) such that every development in V has complete future null infinity and a black hole region, and, for a residual subset of V, no future C^0 with W^{1,2}_loc extension exits through the Cauchy-horizon portion attached to i^+.

**Known.** Family 264 treats two-ended data only. Kehle-Unger (arXiv:2304.08455) [A] glue Minkowski space to very slowly rotating Kerr, and construct vacuum collapse. Regularity there is C^2. Czimek (arXiv:2610.35836) gives one-ended data with an extremal Kerr horizon [A]. Exterior stability: Hintz, Theorem 13.1, or the finite-slab evolution of the C^2 companion.

**Evidence that it is open.** Family 264 restricts itself to the two-ended bridge. "AI Proved What" lists one-ended collapse among the statements not claimed [C]. I found no paper that combines the steps.

**Idea.** Choose one collapse solution that is exactly rotating Kerr outside a compact set and near the late event horizon. Cauchy stability brings nearby data to a late spacelike slice that crosses the horizon and is near Kerr. The packet of family 264 enters from the single asymptotic end, so only one branch is necessary.

**Main obstacles.** The restriction to one boundary portion is essential, because the deep interior is not controlled. The center datum needs enough derivatives for the p_10 norm; the C^2 gluing is not sufficient. The packet and comparison theorems must be re-proved on a slice with a spacelike inner boundary in place of the full bridge.

**First verifiable step.** Find or prove a smooth (at least C^11) one-ended vacuum collapse datum with exact rotating Kerr outside a compact set. Read arXiv:2304.08455 and the Li-Mei collapse construction [unverified] for the available regularity.

**Value.** This is the closest candidate to the campaign aim: 3+1, vacuum, asymptotically flat, no symmetry, both conjectures in one open set.

### 7.5 Square-integrable connection and T^2-symmetric vacuum spacetimes

**Statement.** Let (M, g) be the MGHD of smooth, periodic, T^2-symmetric vacuum data on T^3 with nonzero twist, not flat Kasner. Then no proper extension has a continuous metric in W^{1,2}_loc. A weaker target is W^{1,s} for some s < 4.

**Known.** W^{1,4}: Zenodo 25267147, Theorem 1.1 [R].

**Evidence that it is open.** The abstract states that its argument "leaves the general square-integrable case open". The author states that 4 is not claimed to be sharp.

**Idea.** Use the averaged holonomy lemma of candidate 7.1 in place of pointwise control of Killing fields. Averages over positions remove the need for traces.

**Main obstacles.** The boundary is a zero-area spacelike or null set, not a blueshift horizon. There is no small parameter r with a volume gain. A genericity assumption may be necessary.

**First verifiable step.** Test the lemma on explicit homogeneous solutions with twist. Compute the L^s norm of the connection in optimal coordinates and find the real threshold exponent.

### 7.6 Lower-ranked candidates

1. **Gowdy on S^2 x S^1 and lens spaces, C^2, residual.** Precise and open as far as I found. The S^3 proof (arXiv:2612.31023) is a direct template. The value is low because the symmetry class is small. Caution: the S^3 paper is nine days old and unrefereed.
2. **Intermediate class for the spherical scalar field.** Decide stability or instability of the k-self-similar solutions for data with derivative in C^{0,k^2/(1-k^2)} with BV. Zheng [R]: "remains open at this time". First step: test the trapped-surface criterion on exterior perturbations at exactly threshold size.
3. **Weak censorship for smooth spherical scalar-field data in 3+1.** Open [R, Cicortas]. No mechanism is known: exterior smooth perturbations do not activate the blueshift. This is the most important open statement in this list, and it is not realistic as a first target.
4. **Non-spherical stability of the Choptuik solution.** Computer-assisted partial results exist (l = 2, Zenodo 24845615 [C]). Several competitors work on it now.
5. **Near Schwarzschild, or near extremal Kerr, generic strong censorship.** Family 264 excludes both. The spacelike singularity (a = 0) or the vanishing surface gravity (|a| = M) removes the main tool.

### 7.7 Candidates that I removed

| Idea | Reason |
|---|---|
| Penrose inequality method for weak censorship | Elliptic proof, no evolution content |
| W^{1,s} threshold, spherical Einstein-Maxwell-scalar field | Claimed, Zenodo 25084916 |
| Validated Evans-Coleman solution and mode count | Claimed, Zenodo 24327088 |
| Choptuik mode count, scaling law, threshold | Claimed, several sources, Section 3.2 |
| Linear Kerr-de Sitter or Reissner-Nordstroem-de Sitter censorship | Claimed, Section 4.3 |
| Nonlinear failure for Lambda > 0 with charge | Claimed, Zenodo 25663791 |
| Instability of vacuum naked singularities | Claimed for a class, Zenodo 24355964 |
| Finite-packet method for Kerr-de Sitter | [M] With Lambda > 0 no wave arrives late from infinity. A late packet must stay near the photon sphere, which costs an exponential factor in every C^k norm |

## 8. Lean infrastructure

1. Ghuffy1/spacetime-penrose-lean [R for Proof/Penrose.lean, README, docs/InitialData.md; docs/Rigidity.md in part]. Theorem `JSPPenrose.spacetime_penrose` (line 25): a connected smooth 3-manifold with boundary, SmoothInitialData, HasOneEnd, completeness, decay O_2(r^-q) and O_1(r^{-1-q}) with q > 1/2, integrable constraints, dominant energy condition, marginal boundary (sign free on each component), and outermost boundary. Conclusions: ADM charges exist, |P| <= E, sqrt(A_min/16 pi) <= m, and equality gives a Schwarzschild (or Minkowski) realization. Axioms: propext, Classical.choice, Quot.sound (stated by the README; I did not build it). It is a different proof and statement from the OpenAI paper: dimension 3 only, with rigidity and mixed signs.
2. What that repository contains: Levi-Civita connection, Riemann and scalar curvature on a Riemannian 3-manifold, constraint densities, ADM flux limits, enclosing areas, a Kruskal metric in coordinates, and an elliptic PDE library (Sobolev, Rellich, Morrey, Brouwer, Hoelder estimates). It has no Lorentzian manifold theory, no Einstein evolution, no causality theory, and no MGHD.
3. openai/math, Lean for family 260: only the Bondi end replacement and Schwarzschild equality examples are formalized. "The paper's general Bondi-Penrose inequality ... remains unformalized" [R]. Family 264 has no Lean files. Families 362 (Vlasov-Maxwell) and 371 (NLS) have Lean files; their use as a hyperbolic PDE library was not checked.
4. Mathlib master, Mathlib/Geometry/Manifold [R, directory listing]: Riemannian folder, vector bundles, integral curves, and diffeomorphisms. There is no Lorentzian folder.
5. Physlib: an audit of 2026-12-02 reports zero files on censorship, apparent horizons, Cauchy developments, or Kerr [C, richardsondx/lean-cosmic-censorship]. That project states the conjectures only as schemas with undefined parameters and proves Kerr horizon algebra.
6. google-deepmind/formal-conjectures issue 11475 (2026-12-23, open) proposes a statement of C^2 strong censorship for compact vacuum data. No proof.
7. Consequence: a Lean proof of any evolution theorem here needs large new infrastructure. Realistic Lean targets are the general-s averaged holonomy lemma (7.1), the ODE certificates (7.2, 7.3), and the Baire category argument.

## 9. Recommendation

Start with 7.1. Prove the general-s averaged holonomy lemma first. It has value even if family 264 fails review, because it applies to any weak null singularity with frame, volume, and jet bounds. Run the numerical scans of 7.2 and 7.3 in parallel. They are cheap and they decide the sign of two theorems. Keep 7.4 as the second-stage target because it is closest to the aim.

## 10. Not verified

1. The correctness of any AI preprint, including family 264 and the Penrose papers. I read statements and selected proofs.
2. Family 264: Sections 4.1 to 4.3, most of 5.2, and 6.3 of the H^1 paper were searched, not read in full. The C^1 and C^2 companions were read in the introduction and selected results only.
3. The derivation in 7.1 [M] has no second reader.
4. Hintz's nonlinear stability theorem: abstract and scope text only.
5. An-Tan, the An-Chen-He extension principle, Gurriaran, Luk-Sbierski, Czimek, and the Newtonian Larson-Penston theorem: abstracts only.
6. Christodoulou 1994 and 1999, Dafermos-Luk, Ringstroem, Reiterer-Trubowitz, and Sbierski 2022: cited through later papers. I did not open the originals.
7. Zenodo and GitHub claims: abstracts, except the three Li Yangcheng papers (one read by introduction, two in part). Zenodo full-text search failed for two general queries, so other claims may exist.
8. The status of spherical Einstein-Vlasov weak censorship, and the regularity of the Li-Mei collapse data.
9. "Open" for every candidate means: no result found in arXiv, Zenodo, GitHub, and openai/math on 2026-12-27, plus the quoted author statement where one is given.
