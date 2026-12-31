# S3: the localized form of family 264 (2026-12-27)

## 0. How to read this file

### 0.1 Labels
- [RV] = read-verbatim. I opened the source and read the cited statement at the cited place.
- [DM] = derived-by-me. No second reader has checked it.
- [UV] = unverified. It includes standard facts that I cite from memory.
- "Imported" = a public result that I use without a new derivation. Public AI-written results are trusted inputs, by the working principle of this campaign.

### 0.2 Short names
| Name | Source |
|---|---|
| H1 | openai/math family 264, "Generic Future Inextendibility with Square-Integrable Connection Near a Fixed Kerr Spacetime" (59 pp.) |
| C1 | family 264, "Generic C1 Future Inextendibility Near Rotating Subextremal Kerr Spacetimes" |
| C2 | family 264, "Quantitative Near-Kerr Evolution and Generic C2 Future Inextendibility" |
| NFA | tomato414941/truth-mines pull request 1762 (merged 2026-12-26), Lean theorem `Claim.null_face_in_spacetime` |
| KU | Kehle-Unger, arXiv:2304.08455 |
| VERIFY | ../kerr_w1s/VERIFY.md |

### 0.3 What I read
1. H1: all sections except the estimate details of Section 5.2 and 5.3. I read Sections 1 to 4, 5.1, 5.4, 6, and 7 in full.
2. C2: the statements of Lemmas 2.1, 2.2, 3.1, 6.2, 8.1, 8.3, 8.7, Propositions 6.4, 7.3 to 7.7, 8.2, 8.5, 9.6 to 9.10, D.1, D.2, Corollaries 8.6 and B.3, and the proofs of Lemma 8.1, Propositions 7.7 and 8.2. I did not read the proofs in Sections 4 to 6.
3. C1: the statements of Propositions 4.2, 4.4, 4.6, 7.1, Corollaries 4.8 and 5.3, and Remark 7.2.
4. NFA: the three Lean statement files and the description. I did not run the Lean build.
5. KU: Corollary 1 and its proof (Section 4).

### 0.4 Main conclusions
1. The perturbing packet of H1 is already exact vacuum initial data on the original Cauchy surface. Its support is in the far zone of one end and leaves every compact set. No pull-back from future null infinity or from a late hypersurface is necessary (Section 4.2) [RV of H1, DM of the consequence].
2. The global inputs of H1 are three: the first-runout classification (H1 Proposition 2.3), the whole-bridge attachment (H1 Proposition 6.1, first part), and the two-ended form of the exterior and interior background theorems. I replace the first two with proofs (Sections 4.4 to 4.8). The third is a transfer statement that I did not re-derive (open lemma 7.1).
3. The category argument needs no neighborhood. The tests are nowhere dense in the full data space, because the second datum in H1 Theorem 7.4 is used only through its extension witness (Section 4.9) [DM].
4. Theorem A (Section 5.1) is the localized theorem for the class of data with a late asymptotically flat Kerr slice. This class has |M_ADM - M_f| <= C eps. The class of developments that radiate a larger mass is not covered. Open lemma 7.3 states what is missing.
5. No published one-ended collapse datum is known to be in the class. KU gives exact Kerr only in the domain of outer communication and on the horizon, with H^{7/2-} regularity. The corollary for one-ended collapse is conditional on open lemma 7.4.

## 1. Statement of the result in one paragraph

Let D be the space of smooth, complete, asymptotically flat vacuum data on a 3-manifold with a distinguished end, with the weighted smooth topology of H1 (1.1). Let Late(d) mean: the development of d contains a spacelike hypersurface that is equal to the initial surface near infinity, crosses the event horizon, ends at a sphere inside the black hole, and carries data that are eps-close to a Kerr computing slice in the tenth weighted seminorm (Definition 3.3). Then the set of d in D with Late(d), whose development has a future C^0 with W^{1,2}_loc extension with a smooth timelike exit through the Cauchy-horizon piece attached to i^+ of the distinguished end, is meagre in D. This is Theorem A for the class T of data for which the per-end forms T1 to T3 of the family-264 estimates hold; open lemma 7.1 states that T is all of Late. The proof of Theorem A is complete modulo the numbered imports of Section 6. The same holds for W^{1,s}_loc, every s > 1.

## 2. Input table of the W^{1,2} theorem

### 2.1 Classes
- (a) local: uses only the geometry to the future of one late hypersurface on one end. Sub-class (a-slice): the hypersurface reaches spatial infinity of that end. Sub-class (a-wedge): only past diamonds in the interior wedge.
- (b) global: uses the full bridge, both ends, or a classification of all geodesics.
- (c) data-space.
- (g) general: holds in every globally hyperbolic spacetime, or needs no spacetime.

The classification is [DM]. Each deciding sentence is [RV].

### 2.2 Exterior inputs
| No. | Input | Used in H1 | Class | Deciding sentence |
|---|---|---|---|---|
| 1 | C2 Prop. 6.4, Cor. B.3, Prop. 5.6: exterior closure and subexponential high bounds | Sec. 2.2, Prop. 2.2 | (a-slice), stated two-ended | C2 Sec. 4: "Fix one of the horizon-crossing computing cylinders ... All constructions are made separately on each end." C2 Lemma 6.2: "The initial input requires only the base metric H^10 and second-form H^9 bounds and their order -1, -2 end-symbol bounds." Statement of Prop. 6.4: "a base smallness threshold depending only on the finite p10 input" |
| 2 | C2 Lemma 8.1: finite bridge evolution; delivers the data on the two slices t_e = 0 | Sec. 2.2, Prop. 6.1 | (b) | "a finite vacuum Cauchy development of every sufficiently p10-small datum on the complete bridge which contains the two delayed slices" |
| 3 | C1 Prop. 4.4, C2 Prop. 9.6: entry timing, backward escape, flow jets | Lemma 2.4, Sec. 4.1 | (a-slice) | C1 Prop. 4.4: "On either prepared end use regular exterior time t_e ... The relevant slice t_e = 0 agrees with the original bridge sufficiently far out." "The null covectors dv ... escape towards the past to the same original end." |
| 4 | C1 Prop. 4.6, Cor. 4.8; C2 Prop. 9.7, (9.5): constrained beam | Sec. 4.1 | (a-slice) | H1 Sec. 4.1: "whose hypotheses are the background coefficient estimates and a branch tube". C2 Prop. 9.7: "On the original initial slice its support lies in (E1)" |
| 5 | C2 Prop. 9.8, Prop. D.1, Lemma D.2: exact constraint correction outside a protected ball | Sec. 4.2 | (c), far end only, no Kerr | C2 Prop. D.1: "Let dB = (delta + aB, bB) be smooth metric and second fundamental form data on R^3 ... supp vc in {\|y\| >= 1}". H1: "Extending the unperturbed rescaled datum smoothly inside the unit ball, without imposing a constraint there" |
| 6 | C1 Cor. 5.3 and Sec. 5.4, C2 Prop. 9.9; H1 (4.9) to (4.13): exterior nonlinear propagation, first arrival | Sec. 4.2 | (a-slice) | H1: "uses finite shrinking computing slices r_co < R_out(t_e)". C2 Prop. 9.9: "It is exactly g on the earlier needed compact-in-radius region up to t_T - alpha' T" |
| 7 | C1 Prop. 7.1, Remark 7.2; C2 Prop. 8.2, 9.10; H1 Prop. 6.1, first part: whole-bridge attachment | Prop. 6.1 | (b) | H1: "The finite lower-block construction in [23, Lemma 8.1] applies to dT ... It contains every spatial radius of the new bridge, a past collar, the two bent exterior initial slices" and "Thus the complete Sigma is Cauchy in the assembled vacuum region." |
| 8 | H1 Prop. 6.1, second part: cuts in the new double-null coordinates | Prop. 6.1 | (a-wedge) | "Above the join all cuts are made in the new double-null coordinates." |
| 9 | Haefner-Hintz-Vasy, Dyatlov, Hintz: stationary linear estimates | inside row 1 | (a-slice) | H1 Sec. 2.2: "the companion uses the Kerr stationary linear estimates and zero-mode classification in [14 ...]" |

### 2.3 Interior inputs
| No. | Input | Used in H1 | Class | Deciding sentence |
|---|---|---|---|---|
| 10 | C2 Prop. 7.3: cylinder data | Prop. 2.2 | (a-slice) on the two late ends, (b) in the middle | C2 Sec. 7: "The exterior estimates supply data on the two late ends of a fixed, deep spacelike cylinder. Its bounded middle is supplied by finite-time evolution of the bridge." |
| 11 | C2 Prop. 7.4, 7.5, 7.6(1): low and high characteristic estimates | Prop. 2.2 | (a-wedge) | Prop. 7.4: "On every smooth finite past diamond satisfying the entry assumptions ... The constants are independent of the location and size of the diamond." |
| 12 | C2 Prop. 7.6(2), 7.7, Lemma 7.8; C1 Prop. 4.2: full wedge, e^{o(T)} bounds, exchange of labels | Prop. 2.2 | (a-wedge) in content, stated for the full wedge | Prop. 7.6: "If the solution and its uniformly summed low estimates are defined on the full wedge". Prop. 7.7: "For a target compact subdiamond work on a slightly larger region" |
| 13 | C2 Lemma 9.3, C1 Lemma 4.5: normalized connection | (2.9) | (a-wedge) | H1: "It is a consequence of Proposition 2.2 and the vacuum identities" |
| 14 | H1 Prop. 2.3 = C2 Cor. 8.6 (with Prop. 8.5, Lemmas 8.3, 8.4): every finite-lifetime geodesic crosses S | Prop. 3.6 | (b) | H1: "Every seed whose future geodesic has finite maximal proper lifetime in Md crosses S." C2 Prop. 8.5, proof: "Such a geodesic must eventually proceed in one end with t_e to infinity." |
| 15 | C1 Prop. 3.10, C2 Lemma 8.7: corner seeds are null | Prop. 2.3 | (a-wedge), needed only because of row 14 | H1: "Its hypotheses are the low interior bounds of Proposition 2.2 and a future unit timelike wedge track" |
| 16 | H1 Lemma 2.4: observation tube and launch feet | Def. 3.5, Sec. 4 | (a-wedge) plus row 3 | "These are consequences of the background estimates and hold independently of the extension chart witnesses." |
| 17 | H1 Lemma 4.2, Sec. 4.4, Theorem 5.1, Lemma 5.2, Prop. 5.3: template and nonlinear comparison on Omega_T | Sec. 5 | (a-wedge) | "Neither the constants below nor the orders chosen below require a further reduction of the fixed neighborhood U_eps." The domain (5.1) has u <= u2. |
| 18 | H1 Prop. 6.2: curvature signal | Thm 7.4 | (a-wedge) | "No bound on D(g), or on background parallel-frame curvature, is assumed." |
| 19 | H1 Prop. 6.3: matched seeds, finite persistence | Thm 7.4 | (a-wedge) plus (c) | "Below any fixed late v the remaining flow tubes to S and then Sigma are compact and transverse." |

### 2.4 General and data-space inputs
| No. | Input | Used in H1 | Class | Deciding sentence |
|---|---|---|---|---|
| 20 | H1 Lemmas 3.1 to 3.3, Prop. 3.4: positive family from a weak exit | Prop. 3.6 | (g) | "We first work in a smooth, time-oriented, globally hyperbolic four-dimensional spacetime (M, g)" |
| 21 | H1 Def. 3.5, Prop. 3.6: tests and countable cover | Thm 1.2 | (g) plus row 14 | "They are not additional countable indices and are not required to work in a neighborhood of that datum." |
| 22 | H1 Lemmas 7.1, 7.2, Prop. 7.3; VERIFY Lemma 3.2: averaged holonomy | Thm 7.4 | (g) | H1 Sec. 1.3: "can be formulated for general smooth interior geometries satisfying the stated frame, volume, and finite-jet bounds" |
| 23 | C2 Lemma 2.1: the data space is completely metrizable | Thm 1.2 | (c), no Kerr | proof: "Any positive metric in the affine space is uniformly comparable to h*: this follows from the decaying difference on the ends and compactness on their complement." |
| 24 | H1 Sec. 2.5, C2 Lemma 2.2: compact Cauchy stability | Prop. 6.3 | (c), (g) | C2 Sec. 2: "The facts in this section are independent of the Kerr parameters." |
| 25 | H1 Prop. 4.1(1): the packet as exact data on the whole bridge | Thm 7.4 | (c), far end only | "They agree with d on the other end, the connecting region, and an expanding protected ball on the selected end." |
| 26 | H1 Sec. 2.1: normalization to M = 1, a > 0 | Thm 1.2 | (c), one end at a time | "Constant spacetime scaling" and "the fixed axial reflection" |
| 27 | H1 Thm 7.4: nowhere density | Thm 1.2 | (c) | "Let S in O and S^_T in O be the good seed families in the two existential extension witnesses." |
| 28 | The norm p10 on the whole bridge, U_eps | everywhere | (b); forces \|M_ADM - M\| <= C eps on both ends | H1 (1.3). ROUTES.md 2.3.3 |

### 2.5 Result of the table
1. Rows 2, 7, 14, 28 are global. Row 15 exists only to repair row 14.
2. Rows 1, 3, 4, 6, 10 to 13, 16 to 19 are local in content, but their published statements have the hypothesis "d in U_eps" (two-ended). I call the one-end statements "per-end forms". They are open lemma 7.1.
3. Row 5 is verbatim usable. Its hypothesis is a datum on R^3 minus a ball.
4. Rows 20 to 24 and 27 are general.

## 3. Definitions

### 3.1 The Kerr reference package [RV, from C2 Sections 3, 7.1, 8 and H1 Section 2.2]
Fix M > 0 and 0 < |a| < M. C2 fixes, in this order, the following objects for the center (M, a).
1. A rate kappa > 0 and a depth q0 > 0. The entry cylinder S* = {Q = q0} "is a graph strictly above r-" and lies strictly between the horizons.
2. A computing radius r_b with r- < r_b < r+. "The inner face is placed strictly deeper than that entry cylinder."
3. A bent time t_e = T_e + r* - G(r) (C2 Lemma 3.1 and (8.1)). Its levels are spacelike. It is regular at the future event horizon. It is the Boyer-Lindquist time near infinity. The face r = r_b "is strictly future outflow".
4. The computing slice Sigma_c = {t_e = 0, r >= r_b}. It is a manifold with boundary, diffeomorphic to [r_b, infinity) x S^2. d_K = (h_K, K_K) is the Kerr data on it. The delay G - r* at fixed depth "can be made arbitrarily large by moving the exterior bend outward".
5. The input functional e_c of C2 Lemma 6.2: the H^10 norm of the metric difference and the H^9 norm of the second-form difference on a fixed compact part of Sigma_c, plus the symbol seminorms of orders -1 and -2 through ten derivatives on the end. The seminorm p10 of H1 (1.1), restricted to Sigma_c, controls e_c.
6. In the interior, optical coordinates (u, v, theta) with t = (u+v)/2 >= 0, x = (v-u)/2, and the metric form of H1 (2.2): g = -2a du dv + gamma(dtheta - b du, dtheta - b du), a = q0 A e^{-kappa(u+v)}. The direction d_v is shift-free. Both orderings of the labels are available (C2 Lemma 7.8).

I write eps_c = eps_c(M, a) > 0 for the threshold of open lemma 7.1.

### 3.2 The data space [DM, after H1 Section 1.1 and C2 Lemma 2.1]
1. Sigma is a connected smooth 3-manifold. Outside a compact set it is a finite union of ends. Each end has a chart z onto R^3 minus a closed ball. One end is distinguished. The case Sigma = R^3 is the one-ended collapse case. The case Sigma = R x S^2 is the two-ended case.
2. h^ is a fixed smooth complete Riemannian metric on Sigma that is Euclidean in the end charts. rho >= 1 is a smooth weight equal to |z| on the ends.
3. p_m(u, w) = sum over j <= m of sup rho^{1+j} |D^j u| + sup rho^{2+j} |D^j w|, with D and |.| from h^. This is H1 (1.1) with h^ in place of the Kerr metric.
4. D = D(Sigma) is the set of smooth pairs d = (h, K), with h positive definite, all p_m(h - h^, K) finite, and the vacuum constraints. D has the topology of all p_m on differences.
5. For Sigma = R x S^2 and data near the Kerr bridge, D is the space of H1 with an equivalent family of seminorms. C2 Section 8 [RV]: "at every fixed order, its covariant weighted seminorms are equivalent to the ordinary component symbol seminorms."
6. M_d is the smooth maximal globally hyperbolic vacuum development. mu_d is the canonical section measure on T Sigma (H1 Section 2.3).

### 3.3 The late Kerr slice [DM]
**Definition 3.3.** Let d be in D. A late Kerr slice for d is a triple (M_f, a_f, j) with 0 < |a_f| < M_f and a smooth embedding j of Sigma_c(M_f, a_f) into M_d with the following properties.
- (L1) j(Sigma_c) is spacelike, is acausal in M_d, and lies in J^+(Sigma).
- (L2) There is R_1 such that j maps {r >= R_1} onto the region {|z| >= R_1} of the distinguished end of Sigma, and j is the chart identification there.
- (L3) e_c(j* d_j - d_K) < eps_c(M_f, a_f). Here d_j is the data that g_d induces on j(Sigma_c) with the future normal.

Late(d) means that d has a late Kerr slice.

Remarks.
1. (L2) and (L3) force |M_ADM(d) - M_f| <= C eps_c at the distinguished end. This is the mass obstruction of ROUTES.md 2.3.3. The class Late does not contain developments that radiate more mass. See open lemma 7.3.
2. (L1) to (L3) use no property of Sigma away from the distinguished end. They use no property of M_d outside the domain of dependence of j(Sigma_c), except (L1).
3. The slice lies in the future of Sigma near the horizon and is equal to Sigma near infinity. So "late" refers to advanced time: on Sigma_c the advanced time is at least r_b + (delay) + O(1).

### 3.4 Per-end transfer statements
These are the statements of the imported theorems for one end. Their hypothesis is a late Kerr slice. They are not in the papers in this form. Their status is open lemma 7.1.

- **T1 (exterior).** There is a smooth vacuum spacetime N, diffeomorphic to [0, infinity) x Sigma_c, with time function t_e, such that {t_e = 0} carries the data j* d_j, the levels of t_e are spacelike, the face r = r_b is strictly future outflow, and the interior of N is globally hyperbolic with Cauchy surface the interior of Sigma_c. On N the bounds of C2 Corollary B.3 and Proposition 5.6 hold, and the assertions of C1 Proposition 4.4 hold (regular time levels; first and second lab derivatives bounded and small at large co-radius, uniformly in time; e^{o(T)} jets; backward escape (4.11) of the rays of dv to the distinguished end, for a launch patch about every point of the sphere).
- **T2 (cylinder and half wedge).** There are U_0 in R, a spacelike half cylinder S_+ in N, diffeomorphic to [-U_0, infinity)_x x S^2, and a smooth vacuum spacetime W = {(u, v, theta): u <= U_0, u + v >= 0} of the form 3.1 item 6, with S_+ = {u + v = 0} and with the entry data induced from N. H1 Proposition 2.2 (i) to (iii) hold on W. H1 (2.9) holds. Every past-inextendible causal curve of W reaches S_+ (C2 Proposition 7.7, last paragraph of the proof). W embeds isometrically in the maximal development of the data on the interior of Sigma_c, and the embedding extends the inclusion of S_+ in N (per-end form of C2 Proposition 8.2).
- **T3 (tube and packet).** H1 Lemma 2.4 holds for every future unit timelike geodesic of W with u -> u* < U_0 and v -> infinity. H1 Proposition 4.1 items 2 and 3, Lemma 4.2, Theorem 5.1, and Proposition 6.2 hold for every such tube with u2 < U_0. The exact exterior solution of H1 Proposition 4.1 item 2 is a vacuum metric on the region X_ext = {0 <= t_e <= t_T + C2, r > r_b, r_co < R_out(t_e)} of N. Its data on {t_e = 0} are j* d_j on the protected region and the packet data of 4.2 below on the rest.

**Lemma 3.5 (the late region is in M_d) [DM].** Assume (L1) and T1, T2. Then N and W embed isometrically in M_d. The embeddings extend j and are compatible on S_+.

Proof. Let H_k be an increasing sequence of compact sub-manifolds with boundary of Sigma_c whose interiors exhaust the interior of Sigma_c. Each j(H_k) is compact, spacelike, and acausal by (L1). By SF3 (Section 6.3) it lies in a smooth spacelike Cauchy hypersurface of M_d. By SF1 and SF2, every globally hyperbolic development of the data on the interior of H_k embeds in M_d and the embedding extends j. For p in N, the set J^-(p) meets Sigma_c in a compact subset of the interior, because the interior of N is globally hyperbolic. So p is in the domain of dependence of the interior of some H_k inside N. Two isometric embeddings of a connected spacetime that agree on a hypersurface, with the same future normal, are equal. So the embeddings for different k agree, and their union is an isometric embedding of N. The same argument applies to the maximal development of the data on the interior of Sigma_c, which contains W by T2. QED.

From here on N, S_+, and W are subsets of M_d. I write CH_{U_0}(d) for the ideal boundary piece {v = infinity, u < U_0} of W.

**The class T.** T is the set of d in D(Sigma) that have a late Kerr slice for which T1, T2, and T3 hold. Open lemma 7.1 states that T is the set of all d with Late(d).

### 3.5 Exits through the Cauchy-horizon piece [DM]
**Definition 3.6.** Let d have a late Kerr slice and let W be as in T2. A future C^0 with W^{1,s}_loc extension (M~, g~, iota) of M_d, in the sense of H1 Definition 1.1, has a smooth exit through CH_{U_0}(d) if there is a smooth curve c from [0, 1] to M~ (smooth up to both endpoints), future-directed timelike for g~ at every point, with c([0, 1)) in iota(W), with sup u < U_0 along c, and with c(1) not in iota(M_d).

Remarks.
1. Along c the functions u and v are nondecreasing. If v were bounded, c would converge in the compact set {u in [u(c(0)), U_0], v <= const, t >= 0} of M_d, and c(1) would be in iota(M_d). So v tends to infinity, and u tends to a limit u_b < U_0. Lemma 4.6 shows that theta also has a limit.
2. H1 Definition 1.1 has a C^1 curve and no condition on where the curve is. Definition 3.6 is stronger in two ways: the curve is smooth in the ambient smooth structure, and its tail is in W. The first restriction comes from the hypotheses of the import NFA. Open lemma 7.2 is its removal.
3. truth-mines pull request 1365 [RV, description] uses a different definition: an ambient open neighborhood of the endpoint whose whole pull-back lies in the collar. Lemma 4.7 below proves a property of this kind for connected sets. I do not need the stronger form.

### 3.6 Check of the three requirements of the task
1. **(i) Perturbations of Kerr.** Let d be two-ended with p10(d - d*) small. C2 Lemma 8.1 [RV]: "On the delayed slices the induced data are small at metric order H^10 and second-form order H^9 on compact sets, and retain the prescribed symbol bounds at the ends." So each of the two slices t_e = 0 gives (L2) and (L3). (L1) holds because t_e is temporal on the finite development and that development is causally convex relative to Sigma [DM, short argument, not written]. So Late(d) holds for each end. Hintz's Theorem 13.1 is not needed for the definition. It gives an independent proof of the decay part of T1 for his smaller data class.
2. **(ii) One-ended collapse.** KU Corollary 1 [RV]: "For sufficiently late advanced times v >= v0, the domain of outer communication, including the event horizon H+, is isometric to that of a Kerr solution". The statement does not include the black hole interior. The regularity is H^{7/2-} x H^{5/2-}. Sigma_c reaches the depth r_b, which is near r-. So (L3) does not follow from KU. See 5.4 and open lemma 7.4.
3. **(iii) Local steps unchanged.** All rows of Section 2 with class (a) or (g) are used with the same statement, on N and W. This is T1 to T3.

## 4. Replacements for the global and data-space inputs

All statements in this section are [DM]. Each proof names the imports that it uses.

### 4.1 The Baire space (replaces row 23)
**Lemma 4.1.** D(Sigma) is completely metrizable. Every neighborhood of d contains a set {p_m(d' - d) < eta}.

Proof. This is the proof of C2 Lemma 2.1 with h^ in place of h*. (1) The space of smooth pairs with all p_m finite is a Frechet space: a sequence that is Cauchy in every p_m converges smoothly on compact sets, and the weighted bounds pass to the limit. (2) If h^ + u is positive definite and rho|u| is bounded, then h^ + u >= c h^ with c > 0, by decay on the ends and compactness on the rest. So positivity is open in p_0 and the metric is complete. (3) The constraints are closed under smooth convergence on compact sets. So D is a closed subset of an open subset of a Frechet space. The seminorms increase with m. QED.

### 4.2 The packet as exact data on the original Cauchy surface (replaces row 25)
**Lemma 4.2.** Let d be in D with a late Kerr slice, and assume T1 to T3. Fix a branch tube as in T3 and a finite m >= 10. Then, for arbitrarily large T, there are d_T in D(Sigma) with
1. d_T = d on the complement of the region {|z - z*| >= rho_T} of the distinguished end, where rho_T = (1 - 2 beta) t_T tends to infinity and |z*| <= s* t_T with s* < 1 - 2 beta;
2. p_m(d_T - d) -> 0;
3. the data of d_T on that region are the beam seed plus the exact constraint correction of H1 Section 4.2.

Proof. I follow H1 Section 4.2 from "In the selected exterior" to "remain part of dT" and check the domain of each object.
- The beam seed is the trace on {t_e = 0} of the exterior tensor h_B of T3. Its support is in the annulus (E1), (1 - beta) t_T < |z - z*| < (1 + beta) t_T. For large T this annulus is in {r >= R_1}, where the computing slice is Sigma by (L2).
- The rescaling y = (z - z*)/rho_T and the correction use C2 Proposition D.1 [imported, verbatim]. Its hypothesis is a smooth datum on R^3 with symbol bounds and a defect supported in {|y| >= 1}. H1 [RV]: "Extending the unperturbed rescaled datum smoothly inside the unit ball, without imposing a constraint there, gives a perturbation of flat data of size O_s(T^-1)". Only d on {|z - z*| >= rho_T} enters. For large T this set is in the end chart.
- The defect bound H1 (4.8) linearizes the constraint map at d on the same region.
- The correction vanishes with all jets at |y| = 1. So d_T is smooth on Sigma and equals d inside.
- The seminorms p_m with h^ and with the Kerr metric are equivalent on the end (3.2 item 5). So H1's bound "at most poly(T) A_T lambda^{m+5/2} e^{o(T)}" gives item 2.
QED.

**Consequence.** The task expected a pull-back of the packet from future null infinity or from a late hypersurface, with backward well-posedness and a scattering or gluing argument. This is not necessary. H1 constructs the packet forward: it puts a beam in the far zone of the initial slice, at radius about t_T, and the beam arrives at the horizon at advanced time about T. The far zone of the initial slice is the same in the localized setting. What remains is control of the corridor: the region between the far zone and the late interior, along the incoming cones v near T, must be controlled. In the class Late this is T1. In a radiating development it is open lemma 7.3.

### 4.3 Cauchy stability (replaces row 24)
**Fact 4.3 [imported, C2 Lemma 2.2 and H1 Section 2.5].** Let d be in D, K a compact subset of M_d, and k an integer. For every d' in a sufficiently small neighborhood of d in D there is a diffeomorphism of a neighborhood of K onto an open subset of M_{d'}, which is the identity on Sigma, such that the pulled-back metric is close to g_d in C^k on K. The size of the neighborhood depends on K and k.

The proof in C2 uses that "its causal shadow J^-(K) cap Sigma is compact". It uses no property of Kerr. The topology of D controls every C^k norm on compact subsets of Sigma.

### 4.4 Attachment (replaces rows 2 and 7)
**Lemma 4.4.** Let d, the tube, and d_T be as in Lemma 4.2. For all sufficiently large T in the sequence:
1. Every compact subset K of M_d has an open neighborhood with an isometric embedding psi_T in M_{d_T} that is the identity on its part of Sigma.
2. The exact exterior solution on X_ext (T3) and the deep solution g_T on Omega_T (H1 Theorem 5.1), restricted inside their margins, form a smooth vacuum spacetime X_T that embeds isometrically in M_{d_T}.
3. On the part of X_T where the solution equals the background, the embedding of item 2 is equal to psi_T composed with the inclusion in M_d.

Proof.
Step 1. Let K be compact. Z = (J^-(K) union J^+(K)) cap Sigma is compact, because M_d is globally hyperbolic. Let Z' be a compact neighborhood of Z in Sigma, and Z'' its interior. Then K is in the domain of dependence D_d(Z'') in M_d. For large T, Z' does not meet {|z - z*| >= rho_T}, because rho_T - |z*| >= (1 - 2 beta - s*) t_T - O(1) tends to infinity. So d_T = d on Z'. By SF2, applied in M_d and in M_{d_T}, the domains of dependence D_d(Z'') and D_{d_T}(Z'') are both the maximal development of the same data. So there is an isometry psi_T between them that is the identity on Z''. This gives item 1.

Step 2. Apply Step 1 to the compact set K_2 = J^-(K_1) cap J^+(Sigma), where K_1 = j({r <= R_1 + 1}). Put Sigma_c^T = psi_T(K_1) united with the region {|z| >= R_1} of Sigma. The two pieces agree on the overlap, because j is the chart identification there and psi_T is the identity on Sigma. So Sigma_c^T is a smooth spacelike hypersurface with boundary in M_{d_T}. Its data are j* d_j on {r <= R_1} and d_T on {|z| >= R_1}. These are the data of T3.

Step 3. Sigma_c^T is acausal in M_{d_T}. Let a future causal curve go from x to y, both on Sigma_c^T. Both points are in J^+(Sigma). If y is on Sigma, then x is in J^-(Sigma) cap J^+(Sigma) = Sigma, and two points of the Cauchy surface Sigma are causally related only if they are equal. Let y be in psi_T(K_1). Every point p of J^-(y) cap J^+(Sigma) is in D^+_{d_T}(Z''): a past-inextendible causal curve from p meets Sigma once, at a point of J^-(y) cap Sigma, and this set is in Z'' because y is in D^+_{d_T}(Z''). So the curve from x to y is in the image of psi_T. Its preimage is a causal curve of M_d between two points of j(Sigma_c), because psi_T is the identity on Sigma. This contradicts (L1).

Step 4. Let H_T be the compact part {r_co <= R_out(0)} of Sigma_c^T. By Step 3 and SF3, H_T lies in a smooth spacelike Cauchy hypersurface of M_{d_T}. By SF1, M_{d_T} is the maximal development of the data on that hypersurface.

Step 5. X_T is a globally hyperbolic development of the data on the interior of H_T. For the exterior part: the side r_co = R_out(t_e) is strictly outgoing (H1 (4.10): V_out > sup |d r_co / d t_e|), the face r = r_b is strictly future outflow (T1), t_e is temporal, and speeds are bounded. So a past-inextendible causal curve stays in X_ext and reaches {t_e = 0}. For the deep part I use H1 Proposition 6.1, second part [RV]: by H1 (6.2), "a past-inextendible causal curve from its strict interior reaches t = 0 strictly inside the attached interval". The collar identification at S_+ is the one in H1 ("Local geometric vacuum uniqueness identifies this collar with the initial collar of the exact solution from Theorem 5.1"). These arguments use only X_ext and Omega_T.

Step 6. By SF2, X_T embeds isometrically in M_{d_T}, and the embedding is the identity on the interior of H_T. This is item 2.

Step 7. On the region of X_T where the solution is the background, the inclusion in M_d followed by psi_T is a second isometric embedding in M_{d_T}. It agrees with the first one on the protected part of H_T, with the same future normal. Two such embeddings agree on the connected domain of dependence of that part. This is item 3. QED.

Item 3 gives what H1 Proposition 6.3 needs: "protected agreement makes their metrics exactly the background metrics for sufficiently large T" on the compact flow tubes from Sigma to a fixed late section, and the observation box is in M_{d_T} with an interior margin.

### 4.5 The wedge is closed at v = infinity
**Lemma 4.5.** Assume T1 and T2. Let p_k be points of W with u(p_k) <= U_0 and v(p_k) -> infinity. Then p_k has no limit point in M_d.

Proof. Suppose p_k -> m in M_d. Take m+ in I^+(m). Then p_k is in I^-(m+) for large k. The integral curve of L_0 = d_u + b through p_k is a null geodesic with v constant (H1 Section 4.1: k_v = g^{-1} dv = -a^{-1} L_0). Followed to the past it stays in W, because u decreases, and it reaches S_+ at the point with x = v(p_k) (T2). Below S_+ the same geodesic is the ray launched by dv at that point. By the escape assertion of T1 (C1 (4.11)), applied to finitely many launch patches that cover the sphere, it reaches Sigma in the distinguished end at a point z_k with |z_k| >= (1 - beta - s*) t_k - O(1), where t_k is the exterior time of the launch point. t_k tends to infinity with v(p_k). So z_k leaves every compact set. But z_k is in J^-(m+) cap Sigma, which is compact. Contradiction. QED.

### 4.6 Regular coordinates near a point of CH_{U_0}
**Lemma 4.6.** Assume T2. Let c be a future timelike curve in W with u <= u_c < U_0 and v -> infinity. Then theta has a limit theta_b along c. Fix u_b = lim u and theta_b. There are delta > 0, v_1, and smooth coordinates (V, x, u) on the set P = {|u - u_b| < delta, v > v_1, |x| < delta}, with V = -e^{-kappa v} in (-e^{-kappa v_1}, 0), such that:
1. g = -2 a^ du dV + gamma^(dx - beta^ dV, dx - beta^ dV), with x constant along L_0 at fixed v;
2. C^{-1} <= a^ <= C, |beta^| <= C, and C^{-1} |w|^2 <= gamma^(w, w) <= C |w|^2 on P;
3. the derivatives in u at fixed (V, x) of a^, beta^, and gamma^ are bounded on P;
4. the coordinates of c(tau) tend to (0, 0, u_b).

Proof.
(a) Limit of theta. Parametrize c by proper time. Put Xi = theta' - b u'. Then 2 a u' v' = 1 + |Xi|^2, so |Xi| <= (2 a u' v')^{1/2}. By Cauchy-Schwarz the integral of |Xi| is at most (integral of u')^{1/2} (integral of 2 a v')^{1/2}. The first factor is finite because u is bounded. The second is finite because a <= C e^{-kappa v} on the range of u along c (A is bounded by T2, and u is bounded below along c). Also |theta'| <= |Xi| + |b| u' and b is bounded. So theta has finite length and a limit. This is the computation in the proof of H1 Lemma 2.4. It uses no geodesic equation.
(b) Coordinates. Work in a chart of the sphere about theta_b. For fixed v let Theta(u; v, x) solve d Theta / du = b(u, v, Theta), Theta(u_b; v, x) = x. By T2, b and its angular derivative are bounded (H^5 on the sphere). So for small delta the solution exists for |u - u_b| <= delta, |x| <= delta, stays in the chart, and J = d Theta / dx satisfies |J|, |J^{-1}| <= e^{C delta}. Put Y = d Theta / dv. Then dY/du = (d_theta b) Y + d_v b and Y = 0 at u = u_b. By H1 Proposition 2.2 (i), a^{-1} d_v b is bounded. So |d_v b| <= C e^{-kappa v} and |Y| <= C e^{-kappa v}. The map (u, v, x) -> (u, v, Theta) is a diffeomorphism onto its image, because J is invertible.
(c) Metric. Since d Theta / du = b, d theta - b du = J dx + Y dv. So g = -2a du dv + gamma^(dx - beta dv, dx - beta dv) with gamma^ = J^t gamma J and beta = -J^{-1} Y. With dV = kappa e^{-kappa v} dv: a^ = a e^{kappa v}/kappa = q0 A e^{-kappa u}/kappa and beta^ = beta e^{kappa v}/kappa. Item 2 follows from the bounds on A, gamma, J, and Y.
(d) Derivatives. At fixed (V, x) the derivative in u is the derivative along L_0. gamma^ is the pull-back of gamma by the flow of L_0, so its u-derivative is 2 J^t chi_0 J. This is bounded, because chi_0 is bounded by H1 (2.5) and the envelope g_0 is bounded. d_u log a^ = L_0 log a = l_0, bounded by (2.5). From the two equations for J and Y, d_u (J^{-1} Y) = J^{-1} d_v b. So d_u beta^ = -J^{-1} (d_v b) e^{kappa v}/kappa, which is bounded.
(e) Item 4. u -> u_b, V -> 0. x(tau) is the solution of Theta(u(tau); v(tau), x) = theta(tau). As v -> infinity, Theta(u; v, .) converges uniformly with its inverse, because |Y| is integrable in v. So x(tau) converges. Shift x so that the limit is 0. QED.

**Check of the hypotheses of NFA [DM].** NFA has an "optical patch" with coordinates (v, x, u) in the box (-1, 0) x {|x| < 1} x (-1, 1), the missing face at v = 0, and the metric "-4a du dv + gamma(dx - b dv, dx - b dv)" [RV, Lean docstring of `Optical`]. After an affine rescaling of (V, x, u - u_b), the coordinates of Lemma 4.6 have this form with a_NFA = a^/2 times a constant.
- `OpticalBounds` (lapse, shift, angular, symm) is item 2.
- `longitudinal` asks for functions H, h with H -> -infinity at 0+, H' = h > 0, and -(1 + |w|^2) <= h(u - s) (cost(v, x, u, w) - cost(v, x, s, w)) for s < u, where cost = gamma(w - b, w - b)/(4a). By items 2 and 3, |cost(u) - cost(s)| <= L (1 + |w|^2)(u - s). Take h(r) = 1/(L r) and H(r) = (log r)/L. The Lean docstring [RV]: "A Lipschitz bound works with a logarithmic primitive."
- `Reaches` asks for a smooth curve with timelike velocity at the endpoint, the endpoint outside the image, and the tail in the patch with coordinates that tend to 0. This is Definition 3.6 and item 4.
- The extension must be a proper continuous Lorentzian extension on a connected Hausdorff manifold. H1 Definition 1.1 gives this. I did not read the Lean definition `IsProperC0Extension4` [UV].

### 4.7 Confinement of connected sets
**Lemma 4.7.** Assume T1 and T2. Let (M~, g~, iota) have a smooth exit c through CH_{U_0}(d), with endpoint b. Let P and the coordinates be as in Lemma 4.6. Then there are r > 0 and an open neighborhood N_b of b in M~ such that the set O_r = iota({(V, x, u) in P: |(V, x, u - u_b)| < r, V < 0}) is open and closed in iota(M_d) cap N_b. So every connected subset of iota(M_d) cap N_b that meets O_r is contained in O_r. The tail of c is in O_r.

Proof. By the first clause of NFA [imported, RV: "(exists C, 1 <= C and OpticalBounds g C) -> longitudinal g -> joins Phi iota (gamma 1)"], there are r > 0 and a map F from the closed half ball B = {|(V, x, u - u_b)| <= 2r, V <= 0} to M~, continuous and injective, with F = iota on {V < 0} and F(0) = b. B is compact and M~ is Hausdorff, so F is a homeomorphism onto the compact set F(B).
Claim: F({V = 0}) does not meet iota(M_d). Suppose F(p) = iota(m) with V(p) = 0. Take p_k -> p with V(p_k) < 0. Then iota(p_k) = F(p_k) -> iota(m). iota is a homeomorphism onto an open set, so p_k -> m in M_d. But v(p_k) -> infinity. This contradicts Lemma 4.5.
Put N_b = M~ minus F({p in B: |p| >= r}). It is open, because the removed set is compact. It contains b, because F is injective and F(0) = b. By the claim, iota(M_d) cap N_b cap F(B) = F({|p| < r, V < 0}) = O_r. O_r is open in M~, because iota is an open map. Its complement in iota(M_d) cap N_b is iota(M_d) cap N_b minus F(B), which is open because F(B) is compact. So O_r is open and closed in iota(M_d) cap N_b. The tail of c is in O_r by Lemma 4.6 item 4. QED.

### 4.8 A positive family with branch runout in the wedge (replaces rows 14 and 15)
**Proposition 4.8.** Assume T1 and T2. Let M_d have a future C^0 with W^{1,s}_loc extension, s >= 1, with a smooth exit through CH_{U_0}(d). Then there is a measurable set S* in T Sigma with mu_d(S*) > 0 and finitely many ambient charts with the properties of H1 Proposition 3.4 (with L^s in place of L^2), such that the geodesic of every seed in S* is in W from some time on, with v -> infinity and u -> u* <= u_b + r < U_0.

Proof. Take r and N_b from Lemma 4.7, with r so small that u_b + r < U_0. Run the constructions of H1 Lemma 3.2, Lemma 3.3, and Proposition 3.4 with every chart inside N_b. This is possible, because each construction starts with "a small chart about the given boundary point" and only shrinks it. I check that every set that occurs is connected, is in iota(M_d) cap N_b, and meets O_r.
- H1 Lemma 3.2 takes late points x_n = c(tau_n) -> b and straight segments from x_n to a point q in the chart, and uses the first exit b' of one segment. The half-open segment from x_n to b' is connected, is in iota(M_d), and contains x_n, which is in O_r. So it is in O_r.
- The region R_- = {(s, z): z in D, -d0 <= s < f(z)} of H1 Lemma 3.2 (iii) is in iota(M_d). It is connected, because D is a ball and f > -delta > -d0. It contains the central segment [-d0, 0) x {0}, which is "the final part of the selected straight segment". So R_- is in O_r.
- In H1 Proposition 3.4 each geodesic starts at a point (s0, z) with s0 < f(z), which is in R_-. It is followed inside one box Q_l(z_c), which is in the chart. Its arc from the start to its endpoint is connected and is in iota(M_d). So it is in O_r.
H1 proves that each such geodesic has finite full lifetime and an ambient endpoint on the boundary. Its final arc is in O_r, so it is in W with |u - u_b| < r. Along it u and v are nondecreasing. If v were bounded, the arc would converge in M_d. So v -> infinity. The rest of the proof of H1 Proposition 3.4 (return to Sigma, measure, chart witnesses) is general. The exponent s enters H1 Section 3 only through "L2 integrability implies L1 integrability" (VERIFY, Section 2, item 2.1). QED.

No statement about other geodesics is needed. No corner removal is needed, because u is bounded on O_r.

### 4.9 Tests, cover, and nowhere density (replaces rows 21 and 27)
**Definition 4.9.** Fix a countable basis B of coordinate balls of T Sigma as in H1 Section 3.3. For O in B and an integer B >= 1, E_s(O, B) is the set of d in D such that:
- (i) H1 Definition 3.5 (i) holds, with L^s in place of L^2: there are an extension, a set S in O with mu_d(S) > .99 mu_d(O), and at most B charts with bounds B along the full geodesic of every seed in S.
- (ii) d is in T, and H1 Definition 3.5 (ii) holds inside W: there is an observation neighborhood N containing O that satisfies H1 Lemma 2.4 with u2 < U_0.
All witnesses are existential for the given datum.

**Proposition 4.10 (cover).** If d is in T and M_d has a future C^0 with W^{1,s}_loc extension with a smooth exit through CH_{U_0}(d), then d is in E_s(O, B) for some O and B.

Proof. T1 to T3 hold at d. Proposition 4.8 gives S*. Take a density point w of S* in S*. Its geodesic has branch runout in W with u* < U_0. T3 gives the neighborhood N. Choose O and B as in the proof of H1 Proposition 3.6. QED.

**Proposition 4.11 (nowhere density).** Each E_s(O, B), 1 < s <= 2, is nowhere dense in D(Sigma).

Proof for s = 2. Suppose E(O, B) is dense in a nonempty open set V. Choose d in E(O, B) cap V, and m, eta with {p_m(d' - d) < eta} in V (Lemma 4.1). Fix the late Kerr slice, the tube, and the extension witness of d. T1 to T3 hold at d, because d is in T. Lemma 4.2 gives d_T in V for large T. Lemma 4.4 places the experiment in M_{d_T}. H1 Theorem 5.1 and Propositions 6.2, 6.3 (T3) give the signal |D(g_T) - D(g_d)| > 2 A_T on the observation box, the matched backward maps, and the frame bounds. Fact 4.3 gives the persistence part of H1 Proposition 6.3 for data near d_T. Choose d^_T in E(O, B) cap V so close to d_T that these observations persist, with p_0(d^_T - d_T) -> 0.
From here the proof is the proof of H1 Theorem 7.4, from (7.24) to the end. I check what it uses of d^_T: the good seed family S^_T in O and its chart witnesses along full geodesics (Definition 4.9 (i)), the persisted observations (Fact 4.3), and the ratio (7.25) of section measures. It does not use a late Kerr slice or a tube of d^_T. H1 Proposition 7.3 is applied to g_d and to g^_T on the same coordinate box. Both curvature blocks are o(A_T) on a common set of positive measure, and their difference exceeds A_T. Contradiction.
For 1 < s < 2: replace H1 Proposition 7.3 by VERIFY Corollary 3.3 and the amplitude by alpha = kappa (1 - 1/s)/4, as in VERIFY 3.6. That assembly uses the packet, T3 with this alpha, and the averaged holonomy lemma. None of these changes here. QED.

Remark. The proposition gives nowhere density in all of D, not in a neighborhood. Condition (ii) is used only at the first datum.

## 5. The localized theorem

### 5.1 Theorem A
Let Sigma and D = D(Sigma) be as in 3.2. Let T be the class of 3.4: the d in D that have a late Kerr slice (Definition 3.3) for which T1, T2, and T3 hold. For s > 1 let X_s be the set of d in T such that M_d has a future C^0 with W^{1,s}_loc extension (H1 Definition 1.1 with exponent s) with a smooth exit through CH_{U_0}(d) (Definition 3.6), for some late Kerr slice and some U_0 as in T2.

**Theorem A [DM].** The union of X_s over all s > 1 is meagre in D(Sigma). So there is a residual set R in D(Sigma) such that, for every d in R that belongs to T, no future C^0 with W^{1,s}_loc extension of M_d, s > 1, has a smooth exit through the Cauchy-horizon piece CH_{U_0}(d).

The proof uses the imports I1 to I5 and the standard facts SF1 to SF3 of Section 6. It uses no open lemma. The open lemmas concern the size of T.

### 5.2 Proof
1. D is a Baire space (Lemma 4.1).
2. Fix s in (1, 2]. By Proposition 4.10, X_s is in the union of the sets E_s(O, B) of Definition 4.9.
3. By Proposition 4.11, each E_s(O, B) is nowhere dense in D. The family is countable. So X_s is meagre.
4. For s > 2, X_s is in X_2, because W^{1,s}_loc is in W^{1,2}_loc. For 1 < s < 2 take s_n = 1 + 1/n. X_s is in X_{s_n} for s_n <= s. The union over n is countable. QED.

### 5.3 Corollaries and the size of T
**Corollary A1 (transplant class) [DM].** Let d be in D(Sigma) with a late Kerr slice (M_f, a_f, j). Suppose there is a two-ended datum d' in the neighborhood U_eps(M_f, a_f) of H1 Theorem 1.2 such that j* d_j is equal to the data that M_{d'} induces on the slice {t_e = 0, r >= r_b} of one end. Then d is in T.

Proof. For d', T1 to T3 are restrictions of the published statements to the selected end: C2 Proposition 6.4 and Corollary B.3, C1 Proposition 4.4, C2 Propositions 7.3 to 7.7 and 8.2, H1 Proposition 2.2, Lemma 2.4, Proposition 4.1, Lemma 4.2, Theorem 5.1, Proposition 6.2. Each of them is a statement about the development of the slice data, about the wedge over the late part of the cylinder, and about the far data on {r >= R_1}. These objects are the same for d and d', by geometric uniqueness and Lemma 3.5. QED.

Consequences.
1. Two-ended data in U_eps(M, a) are in T, for each end. For them Theorem A is weaker than H1 Theorem 1.2 in the class of exits, and stronger in one point: the exceptional set is meagre in the whole space D(R x S^2), not only in U_eps.
2. Data on any Sigma whose development contains an exact Kerr computing slice are in T (take d' = Kerr). This includes one-ended data, if such data exist (open lemma 7.4).
3. Open lemma 7.1 states that T contains all data with a late Kerr slice.

**Lemma 5.3 (the class Late is open) [DM].** Let d_0 in D have a late Kerr slice. Then there are m and eta > 0 such that every d in D with p_m(d - d_0) < eta has a late Kerr slice with the same (M_f, a_f).

Proof. Let K_1 = j({r <= R_1 + 1}). By SF3, j(Sigma_c) cap K_1 lies in a smooth spacelike Cauchy hypersurface, which is a level of a smooth Cauchy temporal function tau of M_{d_0} (Bernal-Sanchez). Apply Fact 4.3 to a compact neighborhood K_2 of J^-(K_1) cap J^+(Sigma) with k = 11. For d near d_0 there is a diffeomorphism psi of a neighborhood of K_2 into M_d, the identity on Sigma, with psi* g_d close to g_{d_0} in C^11. Define j_d = psi after j on {r <= R_1 + 1} and j_d = j on {r >= R_1}. The two definitions agree on the overlap. (L2) holds. The hypersurface is spacelike, and tau after psi^{-1} is temporal on psi(K_2) for small eta. A causal curve of M_d between two points of j_d(Sigma_c) is in psi(K_2) or is between two points of Sigma, as in Step 3 of Lemma 4.4. So (L1) holds. The functional e_c has ten derivatives of the metric and nine of the second form on the compact part. These are controlled by the C^11 closeness. On the end, e_c is controlled by p_10(d - d_0). The inequality (L3) is strict at d_0. So it holds for d. QED.

### 5.4 Corollary for one-ended collapse
**Corollary A2 [DM], conditional on open lemmas 7.1 and 7.4.** Let Sigma = R^3. Let d_0 in D(R^3) be a datum with a late Kerr slice (this is open lemma 7.4). Let m and eta be as in Lemma 5.3 and V = {d in D(R^3): p_m(d - d_0) < eta}. Then:
1. V is a nonempty open set of smooth, complete, one-ended, asymptotically flat vacuum data.
2. For every d in V the development contains the region N of T1 and the wedge W of T2. N contains a Kerr-like trapped region r_b < r < r+ - c and an exterior that converges to a Kerr exterior.
3. There is a residual subset of V such that, for d in it, no future C^0 with W^{1,s}_loc extension of M_d, s > 1, has a smooth exit through CH_{U_0}(d).

Proof. Item 1 is Lemma 4.1. Item 2 is Lemma 5.3 with open lemma 7.1 and Lemma 3.5. Item 3 is Theorem A, because V is in T by open lemma 7.1, and a set that is meagre in D has meagre intersection with the open set V. QED.

What the corollary does not state. It does not state that null infinity is complete for d in V. C2 does not state this for its class and I did not derive it [UV]. It does not exclude exits through other parts of the boundary. With one end, other parts exist (ROUTES.md 3.3.3 item 3).

### 5.5 Regularity that the collapse datum needs, and what the constructions supply
1. Needed: a smooth datum d_0 on R^3 whose development has a spacelike hypersurface from the far end through the event horizon down to the radius r_b, with e_c-closeness to Kerr. e_c has ten derivatives. r_b is fixed by the Kerr package and is near r-.
2. A datum of finite regularity is sufficient as a center, if (a) its development has the slice with e_c < eps_c/2, (b) Cauchy stability holds in its regularity class with at least H^10 x H^9 control on the slice, and (c) smooth vacuum data are dense near it in that class. Then the smooth data near it have a late Kerr slice by the proof of Lemma 5.3. I did not check (c) [UV].
3. KU Corollary 1 [RV] supplies: H^{7/2-}_loc x H^{5/2-}_loc data; exact Kerr in the domain of outer communication and on the horizon for v >= v0; 0 <= |a| <= a0 M; "the spacetime metric g is in fact C^2 everywhere away from the region labeled Cauchy stability". It does not supply: ten derivatives; any statement on the interior for v >= v0. The interior near the horizon is built by "local existence" from the horizon data and is not Kerr in general.
4. Kehle-Unger, arXiv:2402.10190 (quoted in ROUTES.md 6.5): with the gluing of Mao-Oh-Tao "it is possible to construct suitable Cauchy data in H^s_loc x H^{s-1}_loc for any s". This is a remark without a written proof. It removes the regularity limit, not the interior gap.
5. truth-mines pull request 1822 (merged 2026-12-27) [RV, description]: a C^k characteristic bridge, k >= 4, from an exterior Boyer-Lindquist sphere to a subextremal Kerr horizon "at each fixed spin ratio", for large final mass. It states: "external later evolution not claimed". If the evolution is added, this removes the restriction |a| <= a0 M. It does not give the interior.
6. Conclusion: no existing construction supplies d_0. The missing statement is the interior collar lemma in 7.4.

## 6. Imported results

### 6.1 Used in the proof of Theorem A, with the published statement
| No. | Result | Where used | Label |
|---|---|---|---|
| I1 | H1 Lemmas 3.1, 3.2, 3.3 and Proposition 3.4 (positive family from a weak exit; any globally hyperbolic spacetime) | Prop. 4.8 | [RV, statements and proofs] |
| I2 | H1 Lemmas 7.1, 7.2, Proposition 7.3, and the argument of Theorem 7.4 from (7.24) to (7.27); for s < 2: VERIFY Lemma 3.2, Corollary 3.3, Section 3.6 | Prop. 4.11 | [RV]; VERIFY is this campaign's file |
| I3 | C2 Lemma 2.1 (proof) and Lemma 2.2; H1 Section 2.5 (compact Cauchy stability) | Lemma 4.1, Fact 4.3 | [RV] |
| I4 | C2 Proposition D.1, Lemma D.2, Proposition 9.8 (exact constraint correction outside a protected ball) | Lemma 4.2 | [RV, statements] |
| I5 | NFA: truth-mines pull request 1762, `Claim.null_face_in_spacetime`, first clause (bounds and the longitudinal condition imply `joins`) | Lemma 4.7 | [RV, Lean statement]; build not run by me; `IsProperC0Extension4` not read |

### 6.2 Contained in the hypotheses T1 to T3 (per-end forms)
| No. | Result | In |
|---|---|---|
| I6 | C2 Proposition 6.4, Corollary B.3, Proposition 5.6, Lemma 6.2; C1 Proposition 4.4 | T1 |
| I7 | C2 Propositions 7.3 to 7.7, Lemma 7.8, Proposition 8.2 (attachment of the wedge), Lemma 9.3; C1 Proposition 4.2, Lemma 4.5; H1 Proposition 2.2 | T2 |
| I8 | C1 Proposition 4.6, Corollaries 4.8 and 5.3; C2 Propositions 9.6, 9.7, 9.9; H1 Lemma 2.4, Proposition 4.1 items 2 and 3, Lemma 4.2, Theorem 5.1, Lemma 5.2, Proposition 5.3, Proposition 6.1 (second part), Propositions 6.2, 6.3 | T3 |

### 6.3 Standard facts, cited from memory [UV]
- SF1. If Sigma' is a smooth spacelike Cauchy hypersurface of the maximal development M of (Sigma, d), then M is the maximal development of the data induced on Sigma'.
- SF2. Let S be an open subset of a smooth spacelike Cauchy hypersurface of a maximal vacuum development M. Then every smooth globally hyperbolic vacuum development of the data on S embeds isometrically in M, and the embedding is the identity on S. Equivalently, the domain of dependence of S in M is the maximal development of the data on S. (Choquet-Bruhat and Geroch 1969; Sbierski's proof without Zorn's lemma, cited as [49] in C2.)
- SF3. Bernal-Sanchez, Lett. Math. Phys. 77 (2006): a compact, spacelike, acausal sub-manifold with boundary of a globally hyperbolic spacetime lies in a smooth spacelike Cauchy hypersurface. Every such hypersurface is a level of a Cauchy temporal function.

### 6.4 Results of family 264 that are not used
H1 Proposition 2.3; C2 Lemma 8.1, Lemmas 8.3, 8.4, Proposition 8.5, Corollary 8.6, Lemma 8.7, Proposition 9.10; C1 Proposition 3.10, Proposition 7.1, Remark 7.2. These are the global inputs and the corner removal.

## 7. Open lemmas

### 7.1 Per-end transfer (status: open; a reading task, not a new idea)
**Statement.** For every M > 0 and 0 < |a| < M there is eps_c > 0 with the following property. Let d_c be smooth vacuum data on Sigma_c(M, a), smooth up to the boundary, with e_c(d_c - d_K) < eps_c and with finite symbol seminorms of every order on the end. Then T1, T2, and T3 of Section 3.4 hold.

**Evidence [RV of the sentences].** C2 Section 4: "All constructions are made separately on each end." C2 Lemma 6.2: "The initial input requires only the base metric H^10 and second-form H^9 bounds and their order -1, -2 end-symbol bounds." C2 Proposition 6.4, proof: "All small initial norms used here are supplied by p10 for the fixed cylinder-slice construction." C2 Proposition 7.4: estimates "On every smooth finite past diamond", with constants "independent of the location and size of the diamond". H1 Section 4.1: the beam construction has as hypotheses "the background coefficient estimates and a branch tube".

**What must be checked.** (1) No step in C2 Sections 4 to 6 uses the other end or the bridge. (2) C2 Propositions 7.3, 7.5, 7.6(2), 7.7 hold on the half wedge {u <= U_0} with cell sums over x >= -U_0 only. (3) The profile (7.9) for u <= U_0 uses only the parameters of the selected end. (4) C2 Proposition 8.2 for one end: the half wedge and N form a development in which the interior of Sigma_c is a Cauchy surface.

**Alternative: two-ended extension lemma.** For every (M, a) there are eps_c > 0 and r_b' in (r_b, r(S*)) such that every d_c as above agrees on {r >= r_b'} with the data induced on {t_e = 0, r >= r_b'} by the development of some two-ended d' in U_eps(M, a). With this lemma and Corollary A1, open lemma 7.1 holds with the published statements, after the Kerr package is built with r_b' in place of r_b. A proof needs: backward evolution from the slice to a part of the bridge that covers the selected end and the throat, and a localized constraint gluing to Kerr data in an annulus of the other end. The annulus has a two-dimensional space of Killing initial data, so the Kerr parameters of the other end must be free. I did not attempt it.

### 7.2 General exits (status: open, with a known partial result)
**Statement.** Assume T1 and T2. Let (M~, g~, iota) be a future C^0 extension of M_d. Let c be a C^1 curve as in H1 Definition 1.1, with c([tau_0, 1)) in W and sup u < U_0. Then the conclusion of Lemma 4.7 holds at c(1).

**Why it is open.** NFA needs a curve that is smooth in the smooth structure of M~ ("A single smooth timelike crossing"). A C^1 curve cannot be straightened by a smooth chart. A smooth approximation with the same endpoint is close to c only to first order at the endpoint. The neighborhood of c inside W on which u and theta are controlled can be thinner than that.
**Related.** Zenodo 25620798, Theorem 3.1 and Lemmas 3.6, 3.7 (cited in the NFA description as a homeomorphism result for "more general endpoints in a rotating black hole region") [UV, not read].
**Not part of 7.2.** Exits whose approach curve is not in W for late times are exits through another part of the boundary. They belong to S4 and S5 of ROUTES.md.

### 7.3 Developments that radiate a non-small mass (status: open, known strategy)
The class Late needs a slice to spatial infinity that is close to Kerr(M_f, a_f). So it has |M_ADM - M_f| <= C eps_c. The target S3 of ROUTES.md has no such restriction. The following statement is sufficient for Theorem A in the general case.

**Statement (corridor lemma).** Let d be in D. Suppose that M_d contains a wedge W with the properties of T2 (H1 Proposition 2.2 on u <= U_0, attached at a spacelike half cylinder S_+). For T in an unbounded set let K_T = J^+(Sigma cap {|z - z*(T)| >= rho_T}) cap J^-(S_+ cap {x <= T + C}). Suppose:
- (R1) there are a time function t_e with spacelike levels and lab coordinates on the union of the K_T, such that the first and second lab derivatives of the metric are bounded, tend to zero as the co-radius tends to infinity, uniformly in t_e, and every fixed jet is e^{o(T)} on K_T;
- (R2) the rays of dv from S_+ at x near T reach Sigma transversally, in the annulus (1 - beta) t_T < |z - z*| < (1 + beta) t_T, with e^{o(T)} flow jets and bounded parallel transport (the assertions of C1 Proposition 4.4);
- (R3) S_+ has a noncharacteristic collar with bounded low jets and e^{o(T)} high jets.
Then H1 Proposition 4.1 holds for every branch tube in W with u2 < U_0.

**What is missing.** (a) The proofs of C1 Proposition 4.6 and C2 Proposition 9.7 under (R1) to (R3) only. (b) The energy estimate H1 (4.11) on slices of K_T, with the outflow sign on a moving outer cutoff and with the first-arrival estimate (4.12). In a radiation zone the first derivatives are O(1/r) at r about T, so the integrated rate over a time T is O(1). This is sufficient (ROUTES.md 4.1.1 item 6). (c) The attachment is simpler than Lemma 4.4: the new metric on the compact set J^-(observation box and tubes) cap J^+(Sigma) is a development of data on a compact part of Sigma, and SF2 applies. (d) The hypotheses themselves, for a given radiating development, are S1.3 of ROUTES.md (stability from a late hyperboloidal slab). Lemma 4.5 to Proposition 4.11 need no change, because they use only T2 and the escape assertion in (R2).

### 7.4 A one-ended datum with a late Kerr slice (status: open, known strategy)
**Statement.** There is a smooth d_0 in D(R^3) with a late Kerr slice.

**Sufficient: interior collar lemma.** Let (M, g) be a vacuum spacetime of class C^k, k >= 12, that contains an isometric copy of the domain of outer communication and of the event horizon of Kerr(M, a), 0 < |a| < M, for advanced times v >= v0, and let g be C^k across the horizon. Then for every r_b in (r-, r+) and every eta > 0 there is v1 such that M contains a region with coordinates of {v >= v1, r_b <= r <= r+} in which g is eta-close to the Kerr metric in C^11, uniformly in v.
**Mechanism.** The difference to Kerr vanishes on the horizon for v >= v0 with its transversal derivatives. The redshift at a horizon with positive surface gravity makes it decay exponentially in v on r1 <= r <= r+. Cauchy stability in the stationary region r_b <= r <= r1 carries the closeness to r_b. For large data on the incoming cone v = v0 this is not a small-data statement at v0, but it is one on short incoming segments near the horizon.
**Then.** Choose a slice t_e = 0 with a large delay (3.1 item 4), so that it is in {v >= v1} near the horizon. Its data are close to Kerr on r_b <= r <= r+ by the lemma and equal to Kerr outside. With a collapse spacetime of class C^12 (5.5 items 4 and 5) and a Cauchy surface that is the Kerr slice t = 0 near infinity, this gives d_0 after a smooth approximation.

### 7.5 Not part of S3
The range of u in Theorem A is u < U_0, and U_0 is limited by T2: the late part S_+ of the cylinder must be in N. The continuation to larger u is S4 of ROUTES.md.

## 8. Literature check

### 8.1 Searches (first pass before the derivations, second pass at the end)
| Where | Query or object | Result |
|---|---|---|
| arXiv API | abstracts with "Cauchy horizon" and "one-ended"; "strong cosmic censorship" with vacuum and generic; inextendibility with Kerr; "timelike infinity" with "Cauchy horizon"; "Cauchy horizon" with Kerr (40 newest); "horizon gluing" | No localized or one-ended version of family 264. Newest related: 2612.08523, 2610.35012 (C^0-inextendibility of Kerr-type spacetimes, titles only), 2603.17911 (Gurriaran), 2510.07431 (Van de Moortel, spherical symmetry). The second pass added four queries (censorship with Kerr and generic; "Cauchy horizon" with localized or late-time; "square-integrable" with Kerr) and found nothing new |
| Zenodo API | titles with Kerr and inextendibility or censorship; "weak null" with rotating; "cosmic censorship" with "gravitational collapse", Kerr, vacuum | 25620798 and 25630230 (below). No localized version |
| hexagonmath.org | all works with "Kerr" in the abstract (23) or title (7) | 2612.01346 (Li, bifurcate characteristic data) is the only related one. No localized version |
| openai/math | issues and pull requests (11 in total, none on Kerr or family 264); commits to the H1 folder (one: "Initial commit", 2026-10-06); CONTENTS.md of 2026-12-27, text search for censorship, Cauchy horizon, inextendibility | Entry 264 is the only one: "Proves local strong cosmic censorship near each fixed rotating subextremal Kerr bridge." No later paper |
| The three papers | text search for one-ended, collapse, late-time use | C2: "It is not a global assertion for all vacuum initial data". No statement on late slabs or one end |
| tomato414941/truth-mines | issues and pull requests with Kerr, censorship, one-ended, localized, "264" | Pull requests 1762, 1365, 1822 (below). No localized family 264 |
| mathcommunity/oai-math-revised | issues with Kerr or censorship | None |

### 8.2 Hits with quotes
1. truth-mines pull request 1762 (merged 2026-12-26). "starts with a proper continuous Lorentzian extension on a Hausdorff four-manifold and one curve whose incoming tail in the patch tends to the label. The identification extends continuously and injectively on a compact half-box about that label". "This does not establish generic production of such patches, reduction of all exits to this case, uniqueness for arbitrary causal anchors, a differentiable attachment, or the full censorship conjecture." I use it as import I5. It is the answer to the one-branch question of the task.
2. truth-mines pull request 1365 (merged). Its future-boundary set consists of points "admitting an open ambient neighborhood ... whose entire pullback ... lies in" the collar "within a compact longitudinal-angular sub-strip". It is conditional on a curvature tail: "this PR does not formalize external global nonlinear Kerr exterior/interior evolution PDEs". It describes family 264 as "Baire-generic C^0 cap W^{1,2}_loc inextendibility in a tenth-seminorm smooth neighborhood of a fixed two-ended subextremal Kerr bridge". Not a localized version.
3. truth-mines pull request 1822 (merged 2026-12-27). "the subextremal event-horizon characteristic-data subcase of Kehle-Unger ... Conjecture 1 ... not arbitrary non-horizon targets, generic weak cosmic censorship, or a formal construction of off-hypersurface Einstein evolution." Relevant to 5.5.
4. Zenodo 25620798 (Iarochkin, Mamleev, Solganik, Yurov, 2026-12-25) [abstract]: "The results are conditional: they assume the conditions of that preprint on the event horizon and on a transversal hypersurface". Different method (tails). Not a localized family 264.
5. Zenodo 25630230 (same authors, 2026-12-25) [abstract]: a set of data "whose maximal development extends smoothly through a Taub-type Cauchy horizon"; "On a noncompact manifold T is dense near such data for smooth convergence on compact sets." This is a warning for every genericity statement: the result depends on the topology. It does not contradict Theorem A. The topology is coarser than the one of D, and the exits are not through CH_{U_0}.
6. KU, Section 1 [RV]: "by appealing to Cauchy stability once again, Corollary 1 has the further corollary of trapped surface formation starting from an open set of Cauchy data." No statement on the Cauchy horizon.

### 8.3 Result
I found no localized version, no one-ended version, and no statement that family 264 applies to late-time slabs. The combination "packet on the far initial slice, confinement by NFA, nowhere density in the full data space" is not in the sources that I searched. The search was by keywords. Private work and the reading group of Sung-Jin Oh are not covered.

## 9. Self-attack: the three weakest steps

### 9.1 The per-end transfer (T1 to T3, open lemma 7.1)
**Why weak.** Theorem A is a theorem about the class T. Without 7.1, I can only show that T contains the two-ended data of H1 and the data with an exact or two-ended-extendable Kerr slice (Corollary A1). So without 7.1 and 7.4 the theorem has no new one-ended example.
**Attempt to refute it.** I searched for a step that couples the two ends.
1. C2 Lemma 7.2: the factor "is nonzero and has opposite signs on the two ends". This is a sign convention for each end. No coupling.
2. C2 (7.9): the profile is defined "On each end" and then joined "through a bounded interval". On u <= U_0 only one end enters, if U_0 is below the joining interval. This limits U_0. It does not refute T2.
3. C2 Proposition 7.3: sums of cell suprema over the whole cylinder. A half cylinder has a smaller sum.
4. H1 Lemma 5.2: the potential (5.12) integrates the envelopes from minus infinity. On the half wedge define the envelopes as zero outside their domain.
5. H1 Section 4.1: weights "prescribed at u_f and transported backwards", with u_f > u2. This needs u_f < U_0. It limits u2.
6. Not checked: the proofs of C2 Sections 4 to 6 (about 60 pages). A coupling there, for example through a global gauge condition, would refute T1.
**Verdict.** Not refuted. Not verified.

### 9.2 The confinement lemma (Lemma 4.5 to Proposition 4.8)
**Why weak.** It depends on a Lean result that I did not build, on my check of its hypotheses in new coordinates, and on the restriction to smooth exit curves.
**Attempts to refute it.**
1. The shift. In the gauge of H1 the shift is on du. NFA needs the shift on the transversal coordinate dv. In the exchanged gauge of C2 Lemma 7.8 the shift is on the transversal coordinate, but it is only bounded by q + g_0, and in the regular coordinate V it is multiplied by e^{kappa v}. So the exchanged gauge fails the bound `shift`. Lemma 4.6 uses different angular coordinates: x is constant along L_0. Then the shift is beta^ = -J^{-1} (d Theta/dv) e^{kappa v}/kappa, and d Theta/dv = O(e^{-kappa v}) because d_v b = a (a^{-1} d_v b) with a^{-1} d_v b bounded (H1 Proposition 2.2 (i)). The bound holds. This is the point where the proof depends on the torsion bound of H1.
2. The longitudinal condition. It needs the u-derivative of gamma^, beta^, a^ bounded up to V = 0. I used chi_0, l_0, d_theta b, a^{-1} d_v b bounded. All are in H1 Proposition 2.2 (i). The envelope g_0 is a function of u only, so it is bounded on |u - u_b| < delta. Holds.
3. Other parts of M_d near b: can points of M_d outside the patch be near b? Yes, Lemma 4.7 does not exclude this. It proves only that the patch is open and closed in iota(M_d) cap N_b. Proposition 4.8 needs only connected sets that start on c. I checked each set in H1 Section 3: the segment, R_-, the geodesic arcs. The arcs are followed "as long as it is in this chart", so they are in N_b.
4. Lemma 4.5 uses escape for every foot on the sphere. C1 Proposition 4.4 states it for "a sufficiently small fixed patch". The patch center is not restricted, and finitely many patches cover the sphere. If the proposition holds only for patches near special directions, Lemma 4.5 fails. C2 Proposition 9.6, proof [RV]: the covectors dv "approach the frozen covectors lambda_- d(r* + F + T_K)", for all angles. So I expect no restriction.
5. The smooth curve. If only C^1 curves exist for some extension, Theorem A says nothing about that extension. This is a real gap in the class of extensions (open lemma 7.2).
**Verdict.** Not refuted inside its stated scope. The scope is smaller than H1 Definition 1.1.

### 9.3 The attachment lemma and the standard facts (Lemma 3.5, Lemma 4.4)
**Why weak.** SF1 to SF3 are from memory. H1 does not use them. It constructs the development directly.
**Attempts to refute it.**
1. SF2 for a hypersurface with boundary. I apply SF2 only to interiors of compact pieces H that lie in a Cauchy hypersurface (SF3). SF3 needs acausality, not only achronality or spacelikeness. I proved acausality of Sigma_c^T in Step 3. The proof uses that psi_T is the identity on Sigma and that J^-(y) cap J^+(Sigma) is in the domain of dependence of Z''. Holds.
2. Is X_T a development of the data on the interior of H_T? The outer side moves inward with speed V_out > sup |d r_co/d t_e|. The inner face is spacelike outflow. The deep part is closed by H1 (6.2). The corner between X_ext and Omega_T is treated in H1 ("One first joins the lower bands and then the deep collar"). In my version the lower block is absent, and X_ext is used from t_e = 0. H1 states the exterior estimate on [0, t_T + C2] ("integral from 0 to t_T + C2"). Holds, if T3 is read with X_ext from t_e = 0.
3. Acausality (L1) in the examples. For two-ended near-Kerr data I gave no written proof (3.6 item 1). If t_e = 0 is not acausal in M_d, the examples fail. In exact Kerr, t_e is a time function on the union of the exterior and the black hole region above r_b, and this region is causally convex relative to the bridge. So it holds for Kerr, and by the temporal-function argument of Lemma 5.3 for small perturbations.
**Verdict.** Not refuted. SF1 to SF3 need a reference check.

### 9.4 A fourth point: the content of the theorem
Theorem A does not reach the target S3 of ROUTES.md. It has the mass restriction (7.3), the restriction to smooth exits (7.2), and no proven one-ended example (7.4). What it adds to H1 is: (1) the proof that the two global inputs of H1 can be removed, (2) nowhere density in the whole data space, (3) the reduction of the one-ended case to two precise lemmas, 7.1 and 7.4.

## 10. Not verified
1. The correctness of H1, C1, C2, and of their inputs (Haefner-Hintz-Vasy). Trusted by the working principle.
2. The per-end forms T1 to T3 (open lemma 7.1). I read statements and the quoted sentences, not the proofs of C2 Sections 4 to 6 and 7.4 to 7.6, nor H1 Sections 5.2 and 5.3.
3. NFA: I read the Lean statement files `Statement.lean`, `Statement/Geometry.lean`, `Statement/Spacetime.lean`, and the `Optical` structure. I did not build it. I did not read `IsProperC0Extension4`. The match of conventions (quadratic form -4a du dv, box normalization) is my reading.
4. SF1, SF2, SF3: cited from memory.
5. Lemma 4.6 (coordinates), Lemma 4.7, Proposition 4.8, Lemma 4.4, Lemma 5.3: [DM], no second reader.
6. In 3.6 item 1, acausality of the slice t_e = 0 for two-ended data: argument not written.
7. Completeness of null infinity and the existence of an event horizon for data with a late Kerr slice.
8. 5.5 item 2 (c): density of smooth vacuum data near a datum of finite regularity.
9. Zenodo 25620798 Theorem 3.1; KU beyond Corollary 1 and its proof; arXiv:2402.10190 (quoted through ROUTES.md); Hintz Theorem 13.1 (quoted through ROUTES.md).
10. The literature search: keywords only; hexagonmath.org through its abstract and title filters only.

