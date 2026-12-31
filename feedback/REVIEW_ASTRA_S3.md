# Referee report: two-ended C^0 inextendibility near the recollapsing scalar-field solution on S^3

30 December 2026. Source read: REPORT_4.md section 2.0, ROUND4_VOLUME.md (45.1 to 45.5), ROUND4_DIAMOND.md (46.1 to 46.6), ROUND4_SCALE.md (45.8).

## 1. Verdict

I found no failing line. The new argument (46.1 to 46.4 and 45.8) holds as written, by hand check and by independent computation of its key constants. One external input, the text of Ringström's book, was not retrievable, so its three citations are not checked verbatim. That input is standard, and other published theorems support it (row 5 below).

Verdict: good. Implication: the theorem should be treated as a correct proof conditional on published or preprint stability theorems. It has not had expert peer review or proof-assistant verification.

I found no earlier proof of the same statement. Very close methods and partial results were posted in the last week of December 2026 (section 4). They must be cited, and any novelty claim must be narrow.

**Exact statement that the proof supports.** Let Ric(g) = dphi x dphi, Box phi = 0, Lambda = 0. There is a neighborhood, in the C^infinity topology and in fact in some finite C^m norm, of the datum (gamma, 0, 0, sqrt 6) in the set of all smooth solutions of the constraints on S^3. Here gamma has sectional curvature one. For each datum in it, the maximal globally hyperbolic development has no isometric smooth embedding onto a proper open subset of a connected (Hausdorff) smooth 4-manifold with a continuous Lorentzian metric.

## 2. Step-by-step

| # | Step | Status |
|---|---|---|
| 1 | Background is a solution with the stated data | Holds as written |
| 2 | Sub-critical condition and comparison bounds at both ends | Holds as written |
| 3 | Oude Groeniger–Petersen–Ringström, Prop. 70, Def. 73, 82, 87, Thm. 90, Rem. 91–93 | Cited statements match v3. Holds as written |
| 4 | Closeness on the late slice | Holds as written |
| 5 | Cauchy stability on the compact slab (Ringström's book, Thm. 15.10, Prop. 9.17, Thm. 16.6) | Not checked verbatim. Mathematical content standard |
| 6 | Neighborhood contains all nearby smooth data, not only constant mean curvature data | Holds, given row 5 |
| 7 | End development exhausts the end of the maximal development | Holds. A shorter argument is given below |
| 8 | Volume bound through observer acceleration (45.1) | Holds as written. Not needed for the C^0 claim |
| 9 | Uniform normal coordinate charts (45.8) | Holds as written |
| 10 | Metric error controlled by a squared bivector norm (46.2) | Holds as written |
| 11 | Volume from below (46.3) | Holds as written. Coefficients recomputed |
| 12 | Radial homotopy and volume from above (46.4) | Holds as written |
| 13 | Exit curve and definition of extension | Holds. Matches Sbierski |

### 2.1 Background (row 1)

Constraints: R(gamma) = 6 = phi_1^2, and the momentum constraint is trivial. With a'' = -2a^{-5}, a(0)=1, a'(0)=0:
(a')^2 = a^{-4} - 1, Ric_tautau = 6a^{-6} = (phi')^2, and aa'' + 2(a')^2 + 2 = 0. The solution is even in time and ends at finite proper time on both sides. It is, up to a constant scaling, the background in Speck, arXiv:1709.06477.

### 2.2 Hypotheses at the ends (rows 2 to 4)

At both ends all three exponents are 1/3. So p_I + p_J - p_K = 1/3 < 1 - sigma_p with sigma_p = 1/4. The scalar coefficient satisfies (sqrt 6/3)^2 = 2/3, so the generalized Kasner relation 1/3 + 2/3 = 1 holds.

The main theorem of the cited paper (Theorem 12) requires distinct exponents. It therefore does **not** apply here. Theorem 90 does not have that hypothesis: Definition 73 separates (73)–(74) from the non-degeneracy condition (75), and Theorem 90 assumes only the former. The report uses Theorem 90, which is correct. The paper's own Theorem 33 (stability of homogeneous model solutions, repeated exponents allowed) confirms this use.

Further checks against the text of v3:
- The report's lower bound on k_1 is stronger than (12b).
- The bounds (45.2) and (45.4) follow from (102a), (102c), (102d), and (108).
- The quantity D(t_0) in (104) contains only differences from the comparison data, so it is small for close data at fixed t_0.
- The order of choices is consistent. First fix t_0 small, depending on the uniform comparison bounds. Then fix the data neighborhood.

Independent support: Speck, arXiv:1709.06477, Theorems 1.1 and 19.1, proves nonlinear stability of this same solution at both ends for constant mean curvature data, with curvature blow-up. This removes reliance on one preprint for the qualitative picture. The estimates in 45.8 would have to be re-derived in Speck's norms if one wanted to replace the preprint completely.

### 2.3 From all nearby data to late slices (rows 5 to 7)

- The linearized mean curvature of graphs is Delta + theta'(b), with theta' = 3(a''/a - (a'/a)^2) < 0. This is an isomorphism, so the implicit function theorem gives a slice of exact constant mean curvature in every nearby development. No gauge or mean curvature condition is imposed on the initial data. The example (h, 0, 0, sqrt(R(h))) is valid.
- The book is behind a paywall; I could retrieve only its table of contents, which places "Cauchy stability" at pages 164–175. **Not checked verbatim.** The report itself says that the statement of Theorem 15.10 is not sufficient as stated and that it uses the proof. A journal version should state and prove the C^r-closeness on the slab as a lemma, or cite a statement that gives it directly.
- Independent support: Rodnianski–Speck, arXiv:1407.6298, Prop. 14.4 and Cor. 14.5, prove the existence of the constant mean curvature slice for arbitrary near-background data on T^3. Speck, Remark 1.3, says that the S^3 extension is straightforward and that the restriction to constant mean curvature is "not a true restriction".
- Exhaustion of the end (45.4, last paragraph) is derived from 45.1 and an external boundary-chart result. A shorter argument avoids both. If a causal curve left the end development inside the smooth maximal development, a compact piece of the development would contain points with t -> 0. But |Scal| >= c t^{-2} there by (45.4). This is a contradiction. Recommended simplification, not a repair of an error.

### 2.4 Observer acceleration (row 8)

The differential inequality for E = -g(N,T), the density identity dvol_h = sqrt|g| dx/(L E), and the use of Fubini are correct. This gives inextendibility only when the interior connection is locally integrable. The C^0 claim does not use it except for the exhaustion remark above. REPORT_4.md presents the two proofs correctly as separate.

### 2.5 Uniform charts (row 9)

The powers are correct: positive-order derivatives of the coframe are bounded by T^{-2 delta + j(2/3 - delta)} with positive exponent for j >= 1 and delta = 1/30. The time derivatives of curvature are obtained from the Bianchi identity, the wave equation, and the contracted curvature, so no time derivative of the lapse is required. This was the most likely place for a hidden loss, and I found none. Theorem 46 needs only bounded curvature and first derivative.

The curvature condition holds with a uniform constant: 6 Ric(U,U) - Scal >= c (U^0)^2, because Scal < 0 and |dphi(V)| >= c|V^0| on causal vectors. The scalar field's spatial derivatives are smaller by C t_0^sigma t^{2 sigma}.

### 2.6 The boost estimate (row 10)

This is the key step, and it is correct.
- By the Gauss lemma, the error form h_y - eta + R(.,y,.,y)/3 annihilates y. It therefore depends only on the component of W that is Euclidean-orthogonal to y. This converts an error O(|y|^3 |W|^2) into O(|y| |y wedge W|^2).
- The singular values of a boost B are e^chi, 1, 1, e^{-chi}. The largest one on bivectors is e^chi <= 2U^0. A naive estimate would lose (U^0)^2 per bivector.
- With l U^0 = delta, the curvature term is O(delta^2) and the error is O(delta^3), uniformly in the boost. The signal is at least c delta^2, by (46.1).

### 2.7 Volume from below (row 11)

I recomputed all coefficients with exact integration: the flat volume is pi/24, the means of t^2 and x_i^2 are 4/15 and 1/30, and the total is 1 + (6P_00 - S)/180. The second chord lies in the past of q because R(W,z,W,z) = r^2 E(n) along the whole chord, by antisymmetry. I checked this identity numerically for boosts with chi up to 9.

**Independent test.** For the flat stiff-fluid metric a = tau^{1/3}, the volume of the diamond between two points is exactly computable. I compared V/(V_0 L^4) - 1 with (6 Ric(U,U) - Scal)L^2/180 at fixed delta = L U^0.

| U^0 | delta = 0.1: exact/predicted | delta = 0.01: exact/predicted |
|---|---|---|
| 1 | 0.908 | 0.990 |
| 10 | 0.881 | 0.987 |
| 10^3 | 0.881 | 0.987 |
| 10^5 | 0.881 | 0.987 |

A ratio that tends to 1 as delta -> 0 is good. The excess also stays positive, about 0.02 delta^2, for arbitrarily large boosts. Implication: the claimed uniformity near null directions is confirmed on an exact solution of the same type.

### 2.8 Homotopy and volume from above (row 12)

- A path alpha from p to q deforms to the radial geodesic by following the radial segment from p to alpha(u), then the rest of alpha. Each such path is timelike, because the displacement of a timelike curve from p stays timelike in normal coordinates (first-null argument).
- The original exiting curve deforms to the same radial geodesic. So every broken path is connected to the exiting curve through timelike paths in M with fixed endpoints.
- In the extension chart, a path that stays in the closed box has monotone chart time, hence displacement O(d). It cannot be the first path to touch the boundary of the box. So all paths, and the whole region (46.4), lie in the chart.
- This correctly removes the need for strong causality, time orientability, or future one-connectedness of the extension.
- The inequality (1 + o(1)) d <= s l uses only that the exiting segment itself is a timelike curve from p to q. This is correct.

The upper bound (1 + o(1)) V_0 (s l)^4 then contradicts the lower bound (1 + c delta^2/360) V_0 (s l)^4 with delta fixed.

### 2.9 Definition of extension (row 13)

Sbierski, arXiv:1507.00601, Definition 2.15, and arXiv:2312.07443, Definition 1.2: a smooth isometric embedding into a Lorentzian manifold of the same dimension, whose metric is C^0, with non-empty boundary of the image. Manifolds are connected and smooth. The report's definition is the same. The exiting curve is smooth and timelike up to and including the endpoint, as in Sbierski's definition of the future boundary. The Hausdorff property is used and should be stated.

## 3. Requested changes (none changes the result)

1. State the normalization Ric = dphi x dphi in the theorem; sqrt 6 has no meaning without it.
2. Say explicitly that Theorem 12 of the cited paper does not apply and that Theorem 90 does.
3. Replace the citation of the *proof* of Theorem 15.10 by a self-contained lemma.
4. Cite Speck, arXiv:1709.06477, in section 2.0. It is the same background at both ends and is absent from section 2.0 and from 45 and 46.
5. Cite Gunara, arXiv:2609.11979v2, section 5 (see below). Section 46.6 cites only Le.
6. Use the scalar curvature argument for exhaustion of the end.
7. Label the result "proved, given the cited theorems"; REPORT_4.md section 2.0 uses "PROVED" alone for the main paragraph, although its summary table has the qualifier.

## 4. Prior work

**Answer to the question.** I found no earlier proof of C^0 inextendibility for an open set of data without symmetry near a scalar-field big bang or recollapsing solution. The stability papers in 4.1 state only C^2 inextendibility or curvature blow-up. This is a search result, not proof of priority.

### 4.1 Stability results, C^2 conclusions only

| Work | Conclusion about extensions |
|---|---|
| Rodnianski–Speck, arXiv:1407.6298 | Curvature blow-up near flat background, T^3 |
| Speck, arXiv:1709.06477 | Same S^3 background, both ends, curvature blow-up. Mentions C^0 inextendibility only for Christodoulou's spherical results |
| Fournodavlos–Rodnianski–Speck, arXiv:2012.05888 | "past-inextendible as a C^2 Lorentzian manifold" |
| Oude Groeniger–Petersen–Ringström, arXiv:2309.11370 | "C^2 past inextendible" (Theorem 12) |
| Complete asymptotics and local versions, arXiv:2602.02373 and arXiv:2604.02104 | C^2 only, in the text searched |
| Fajman–Urban, arXiv:2211.08052 and arXiv:2402.08544; Urban, arXiv:2412.03396 | C^2 or curvature blow-up (read from abstracts or search extracts only) |
| Cacciatori–Ursino, arXiv:2612.31023 (18 December 2026) | S^3 Gowdy vacuum, C^2, symmetric class |

### 4.2 C^0 or low-regularity results for exact or restricted geometries

| Work | What is known | Why it is not the claim |
|---|---|---|
| Christodoulou, spherical Einstein-scalar | Generic C^0 inextendibility | Spherical symmetry, asymptotically flat |
| Sbierski, arXiv:2312.07443, Thm. 1.5 | Spherical FLRW, C^0 | Requires no particle horizons. Here a ~ tau^{1/3}, so particle horizons exist |
| Sbierski, arXiv:2007.12049 | Cosmological warped products, locally Lipschitz class | Not C^0, exact warped products |
| Ling, arXiv:2404.08257 | Some flat FLRW, C^0 | No particle horizons |
| Miethke, arXiv:2408.05257 | Kasner with a negative exponent, C^0 | Exact solution; exponents here are positive |
| Graf–van den Beld-Serrano, arXiv:2409.13799 | FLRW | Restricted symmetric extensions |
| Le, arXiv:2507.23097, Thm. 1.7; arXiv:2508.03263, Thm. 1.16 | Volume-to-distance criterion; spherical FLRW with exponent in (0,1) | For that range only C^{0,1} strongly causal extensions |
| **Gunara, arXiv:2609.11979v2 (28 December 2026), Prop. 5.1, Cor. 5.5** | C^0 inextendibility of the flat FLRW stiff-scalar solution, by causal-diamond volume, uniform for upper vertices near null directions, with a timelike homotopy and no causality condition on the extension. Allows an inhomogeneous conformal factor | Conformally flat metrics, not an open set of data. **Closest in method.** A text search of v1 did not show this section |
| Hexagon 2612.08052 (26 December 2026) and GitHub tomato414941/truth-mines pull request 1417 | Inhomogeneous asymptotically Kasner metrics, C^0, reported Lean proof | Requires a negative exponent |
| **GitHub tomato414941/truth-mines pull request 1727 (26 December 2026)** | Inhomogeneous contracting metrics with particle horizons, exponents in (0,1), C^0 with W^{1,1}, no symmetry, reported Lean proof | Needs one weak derivative; no Cauchy data or stability statement. Close to the weaker theorem 45.1/45.5. Says that the C^0 case remains open |

I did not check the proofs in the two GitHub pull requests, the Hexagon preprint, or Gunara's paper.

Implication: the geometric method is no longer isolated. The new content of the claim is (a) the local criterion with only bounded rescaled curvature and the lower bound (46.1) on Ricci curvature, (b) its uniform verification for nonlinear perturbations without symmetry, and (c) both ends for one open set of data.

### 4.3 Search coverage

- Forward citations in INSPIRE of nine papers (1709.06477, 2012.05888, 2309.11370, 1407.6298, 1507.00601, 2507.23097, 2312.07443, 2408.05257, 2404.08257): 196 distinct works. I filtered titles and abstracts for "extendib" or "censorship" and read all titles since June 2025.
- arXiv interface: three queries, including all records that contain "inextendibility", sorted by date (up to 60 records, latest 18 December 2026).
- GitHub (six queries), Zenodo (three), Hexagon (seven), OpenAlex (two), and ten general web queries.
- Limits: Semantic Scholar refused most requests. Sbierski's author page returned no usable text. Full-text search inside arXiv papers was only through the web index and the papers that I downloaded. An unindexed preprint from the last days of December could be missed.

## 5. What kind of strong cosmic censorship statement this is

**It is:**
- the C^0 form of the conclusion of strong cosmic censorship, for every datum in one open set of the full constraint space, with no symmetry, and in both time directions;
- stronger in regularity than the C^2 inextendibility already implied by Speck's theorem for this solution, because curvature blow-up does not exclude continuous extensions;
- also stronger than the version with locally square-integrable connection, since any continuous metric is excluded.

**It is not:**
- a proof of the strong cosmic censorship conjecture, or of genericity. The set is open but not shown to be dense. It is a stability result near one homogeneous solution;
- a vacuum result. The scalar field supplies the sub-critical condition and the Ricci term in (46.1). In vacuum 6 Ric - Scal = 0 and this argument gives nothing;
- a result about black holes or asymptotically flat data. Space is a closed S^3, and the singularity is spacelike with no Cauchy horizon to exclude. For black hole interiors, continuous extensions across the Cauchy horizon are known for Reissner–Nordström-type scalar data (Dafermos) and for Kerr-type vacuum data (Dafermos–Luk, arXiv:1710.01722, given exterior stability). So the C^0 form is not expected to transfer;
- a result on weak cosmic censorship.

The hard dynamical part, that nearby solutions remain Kasner-like up to the singularity, is entirely in the cited theorems. The new part is the geometric exclusion of continuous extensions.
