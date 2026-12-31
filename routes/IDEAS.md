# Ideas for the leaves with no known strategy (2026-12-27)

## 0. How to read this file

### 0.1 Labels
- [RV] = read-verbatim by me in this session. The source location is given.
- [RC] = read in a campaign file (ROUTES.md or LIT.md), which marks it as read-verbatim. I did not open the source again.
- [DM] = derived-by-me. No second reader has checked it.
- [UV] = unverified (memory, abstract, or heuristic).

### 0.2 Status of this file
1. No idea in this file is a result. No statement here is Lean-checked or refereed.
2. Two ideas survive my refutation attempts and are developed in Section 4. Both are reductions. Each one replaces a leaf by a weaker and more precise lemma. Neither one closes a leaf.
3. I did not find a mechanism that destroys a compact-trace singularity by smooth perturbations. The best candidate (Section 3.6) is refuted for self-similar singularities. The refutation gives a formula that agrees with the known regularity threshold.

### 0.3 Main conclusions
1. **Weak form.** The Bondi lifetime of null infinity is a lower semicontinuous function of the datum, if one far-zone stability lemma (L) holds. Then the weak form is equivalent to one statement: no datum has a finite lifetime that is continuous under perturbation. The final state (S1), the horizon statement (W2.2), and every statement at infinite time leave the weak route. One leaf remains: the jump lemma (J) of Section 4.1.
2. **Extremal final states.** S2.2 follows from a one-sided density lemma (P): each asymptotically extremal datum is a limit of asymptotically subextremal data. The codimension-one manifold of Dafermos, its regularity, and the behavior on its other side are not necessary. Angelopoulos-Kehle-Unger (arXiv:2603.10378) prove the full local picture in a symmetric model and state the manifold picture as a conjecture, so the idea is partly anticipated.
3. **Smooth topology.** A blueshift exponent gamma on the past cone of the singularity gives the threshold regularity 1/(1 - gamma) for the blueshift instability [DM]. For the Christodoulou solutions this formula gives exactly the known threshold C^{1, k^2/(1-k^2)}. A naked self-similar singularity has gamma < 1, so the threshold is finite. Smooth perturbations therefore do not start the blueshift instability at such singularities. This refutes idea 3.6 in that class.
4. **Pattern.** Each leaf with no strategy becomes a density statement ("each datum has one small perturbation with an open or G_delta property"). The category argument is free. The missing input is the same in each case: control of one perturbed large-data solution for a finite time.

## 1. The leaves and why known approaches stop

### 1.1 W1: extension principle and instability of compact-trace singularities
1. Statements: ROUTES.md 3.2.1, items 2 and 3 (W1.1 and W1.2).
2. Obstruction for W1.2 in the smooth topology.
   - Cicortas, arXiv:2605.19143, introduction [RV]: "the instability mechanism in [16] required working in a topology defined by a low-regularity class of solutions. Thus, the question of weak cosmic censorship in a smoother topology remains open even in this setting."
   - Zheng, arXiv:2605.16235, introduction [RV]: "under exterior spherical perturbations with localized Hölder regularity C^alpha_loc for alpha >= k^2/(1-k^2), the k-self-similar naked singularities are in fact stable, showing that the blue-shift instability mechanism exploited in the previous instability results is sensitive to the regularity of the initial perturbations". Zheng names this the "high-regularity stabilizing effect".
   - Singh, arXiv:2402.00062, introduction [RV]: "a similar threshold regularity exists for interior perturbations, at and above which self-similar bounds always hold."
   - Li-Li-Zhu, arXiv:2609.23357, Remark 1.4 [RV]: "one may be interested in finding C^infinity or at least C^2 perturbations leading to instability. This is still open even in the Einstein-scalar field system".
3. Obstruction for W1.1: no monotone quantity in vacuum, and the correct scale-invariant norm is not known (ROUTES.md 3.2.2, items 1 and 2) [RC].
4. Why the approaches stop: the only general mechanism (blueshift on the past cone) needs a perturbation that is rougher than the background. The second mechanism (a growing mode of a critical solution) needs a classification of blow-up profiles.

### 1.2 S1: final state for large data
1. Statement: ROUTES.md 3.3.1, item 1.
2. Obstruction. Van de Moortel, arXiv:2501.13180, summary [RV]: strong censorship "is tied to the comprehension of every generic endstate of gravitational collapse, and therefore the final state conjecture needs to be resolved first".
3. Angelopoulos-Kehle-Unger, arXiv:2603.10378, Section 1.2.4.3 [RV]: outside symmetry the problem "is much more ambitious already because of the fundamental lack of monotonicities, explosion of number of degrees of freedom, and general difficulty of proving black hole stability statements outside of symmetry."
4. Why the approaches stop: no coercive quantity controls the exterior geometry for large data. The equation is supercritical with respect to mass. Many-body dynamics has no method.

### 1.3 S2.2: extremal final states are meagre
1. Statement: ROUTES.md 3.3.1, item 4.
2. Obstruction. Dafermos, Section 6.4 [RC, ROUTES.md 6.4.2]: a "chaotic region" with a set M_naked "of open interior" is not excluded. Kehle-Unger, arXiv:2402.10190 [RV]: "In light of the newly discovered azimuthal instabilities of extremal Kerr by Gajic, in which growth of scalar perturbations already occurs at first order of differentiability, the full (in)stability picture of extremal Kerr may be one of spectacular complexity!"
3. Why the approaches stop: the known plan needs codimension-one stability of extremal Kerr (Dafermos Conjecture 6.1) and the hypersurface structure (Conjecture 6.2). The linear theory already has growth on the horizon.

### 1.4 S5: the deep interior boundary
1. Statement: ROUTES.md 3.3.1, item 7.
2. Obstruction for S5.1. Van de Moortel, arXiv:2501.13180, Section 5.2 [RV]: "contrary to the Cauchy horizon CH^+ emanating of i^+ discussed in Section 4 that is subjected to a blue-shift instability, there is no such mechanism for Cauchy horizons CH_Gamma emanating of Gamma and therefore, no hope for CH_Gamma to be singular. That is why, should Strong Cosmic Censorship be true, it must be that CH_Gamma = empty for generic solutions."
3. Obstruction for S5.2: no vacuum theory of generic spacelike singularities (ROUTES.md 3.3.2, item 8) [RC].
4. A further obstruction, new in this file. Angelopoulos-Kehle-Unger, Section 1.2.5 [RV]: for data conditioned to lie on the black hole threshold, "The instability mechanism for locally naked singularities in [Chr99a] involves trapped surface formation, which is however clearly inappropriate ... One would need a mechanism related to 'local dispersion' as in the numerical work [Cho93]. This is an extremely interesting open problem."

### 1.5 W2.2: no horizon with finite Bondi time
1. Statement: ROUTES.md 3.2.1, item 5.
2. Obstruction. Dafermos, gr-qc/0403032, abstract [RV]: in spherical symmetry one trapped surface "implies the completeness of future null infinity and the formation of an event horizon whose area radius is bounded by twice the final Bondi mass." The proof uses the area radius. Li-Li-Zhu [RV]: "outside spherical symmetry, it is not known whether the existence of such a closed trapped surface would lead to a black hole (i.e., complete future null infinity)."
3. Why the approaches stop: no substitute for the monotone area radius is known.

## 2. Transferable principles

I read CONTENTS.md of openai/math in full by family title (387 family numbers on 2026-12-27). I read the abstracts of families 260, 264, 351, 355, 362, and 371, and the first 8 pages of the papers named below.

| No. | Source | Transferable principle (one sentence) | Label |
|---|---|---|---|
| 1 | Family 264 (H1, C1, C2) | A genericity statement needs only one perturbation that violates each of countably many closed conditions, so sharp asymptotics are not necessary. | [RC] |
| 2 | Family 264, topology | A neighborhood in the weighted smooth topology controls only finitely many seminorms, so a perturbation can be large in all higher seminorms. | [RV, abstract: "The neighborhood requires smallness of only the tenth weighted seminorm, while the topology tests every finite order"] |
| 3 | Euler blowup | An infinite iteration of geometric-optics packets, each packet the background of the next, gives one singular datum with summable increments in every norm. | [RC, LIT.md 2.3]. Not in CONTENTS.md today. |
| 4 | Navier-Stokes | Oscillatory pulses cancel a singular residual and leave a smooth force; this needs a free source term, which vacuum does not have. | [RC, LIT.md 2.3]. Not in CONTENTS.md today. |
| 5 | Family 260, spacetime Penrose | A constraint-preserving replacement of the asymptotic end and a coupled Jang system reduce a spacetime inequality to a Riemannian one, with control of every enclosing surface. | [RC, LIT.md 2.1] |
| 6 | Family 260, Bondi-Penrose (CKS class) | A hyperboloidal end can be replaced by an asymptotically flat end with fixed interior and almost no loss of enclosing area, so an ADM theorem gives a Bondi-mass theorem: m_Bondi >= sqrt(A_min/16 pi). | [RV, abstract and Section 1] |
| 7 | Family 260, charged and Kerr-Newman | With a conserved charge (Q, or J in axisymmetry) the sharp inequality has a rigidity case that is the stationary family. | [RV, abstracts] |
| 8 | Family 371, stable NLS blowup | A certified count of unstable modes of a smooth self-similar profile, in a space of high regularity, gives an open set of smooth blow-up data. | [RC, LIT.md 2.3] |
| 9 | Family 362, Vlasov-Maxwell | Bound the signed integral of the force along a characteristic before taking absolute values; a cancellation identity then closes the continuation criterion for large data. | [RV, Section 1.2: "We take the norm after integration."] |
| 10 | Family 351, Ricci flow in dimension 4 | A blow-up is excluded by a static inequality on every possible limit tree, after the divergence constraint removes the one critical radial mode. | [RV, Sections 1.1 and 1.2: "The divergence constraint on Ricci removes the critical radial harmonic mode on a nearly flat annulus."] |
| 11 | Family 355, tangent flows | Uniqueness of a blow-up limit follows from a localized gradient inequality for a monotone functional; the method needs the monotone functional. | [RV, abstract and contents] |
| 12 | Angelopoulos-Kehle-Unger 2603.10378 (human, 2026) | Near an extremal threshold, uniform estimates up to extremality give a foliation of the black hole set by the final charge-to-mass ratio, and the extremal leaf is the boundary. | [RV, abstract and Theorem I] |

Results that I looked for and did not find in CONTENTS.md: soliton resolution, concentration compactness or profile decomposition for wave equations, rigidity for geometric wave equations, and any wave equation on a black hole outside family 264. Family 079 (local smoothing) and family 365 (boundary determination) have no direct use here [DM, judgment from abstracts].

## 3. Candidate ideas

Each item has: leaf, mechanism, key lemma, why it avoids the obstruction, refutation attempt, prior use, and verdict.

### 3.1 Semicontinuity of the Bondi lifetime (weak form)
1. Leaf: the weak form directly. It replaces S1 and W2.2 on the weak route.
2. Mechanism: the lifetime l(d) of null infinity can only increase in the limit under small perturbations. The data with l = infinity are then a G_delta set. A G_delta set is residual if and only if it is dense.
3. Key lemma (L): for each B, the set {l > B} is open in the weighted smooth topology.
4. Why it avoids the obstruction: it uses no final state, no event horizon, and no statement at infinite time. It needs each perturbed solution only for a finite Bondi time.
5. Refutation attempt: Section 4.1.6. It is consistent with the scalar-field results in both directions, with dust, with critical collapse, and with extremal critical collapse.
6. Prior use: none found (Section 6).
7. Verdict: SURVIVES as a reduction. Developed in Section 4.1.

### 3.2 Regularity ladder (weak form, smooth topology)
1. Leaf: W1.2, function-class question (ROUTES.md 4.2.2).
2. Mechanism [DM]: let X_m be the vacuum data of class C^m with the seminorm p_m, and let l be lower semicontinuous on each X_m. Suppose an open set V of smooth data has l <= B. V contains a p_m-ball {d' smooth : p_m(d' - d_0) < eps} for some m. Smooth data are dense in the p_m-ball of X_m. Lower semicontinuity gives l <= B on that whole ball of X_m.
3. Key lemma: if, for all large m, the set {l <= B} has empty interior in X_m for every B, then the weak form holds in the smooth topology.
4. Consequence: an instability result transfers to the smooth topology only if it holds in C^m for arbitrarily large m. Results in C^{1,alpha} (An, Li-Liu, Li-Li-Zhu) do not transfer. This is consistent with Zheng (naked singularities are stable in C^{1,beta} classes).
5. Assumptions not checked: density of smooth vacuum data in X_m (constraint-preserving smoothing), and (L) at finite regularity [UV].
6. Verdict: SURVIVES as a corollary of 3.1. It gives no mechanism.

### 3.3 Incomplete null infinity implies a far-zone singular TIP (W2.2)
1. Leaf: W2.2.
2. Claim [DM, sketch]: if null infinity is incomplete, then some ingoing null geodesics from far points of the reference cone leave the development after a bounded affine length. Each such geodesic stays at large radius. Its past is a TIP with compact trace, and it is not the past of a point of the development.
3. Proof sketch: the first sentence is the definition of incompleteness (ROUTES.md 1.2, item 4). The geodesic has bounded affine length, so it stays within a bounded distance of its start point in asymptotically flat coordinates. Its causal past meets Sigma in a bounded set, because the light cones are near the Minkowski cones in the radiation zone for retarded times before the end of null infinity.
4. Consequence: Case C of ROUTES.md 2.5.2 cannot be the only source of incompleteness. A singular compact-trace TIP exists in every incomplete development. The trapped surface conjecture still gives no contradiction for these far-zone TIPs [DM]: the trapped surface lies in D(U) but need not lie in the TIP.
5. Under idea 3.1 the case analysis of ROUTES.md 2.5.2 is not necessary.
6. Verdict: SURVIVES as a remark. The sketch needs a careful proof of the bounded-trace step [UV].

### 3.4 Extremal final states lie on the boundary of an open set (S2.2)
1. Leaf: S2.2, and S2.1 by the same scheme.
2. Mechanism: the data with a subextremal Kerr final state form an open set Sub, by stability from a late slab (S1.3). If each asymptotically extremal datum is a limit of data in Sub, the extremal set is contained in the boundary of an open set, which is nowhere dense.
3. Key lemma (P): Section 4.2.2.
4. Why it avoids the obstruction: it needs no stability of extremal Kerr on a codimension-one manifold, no regularity of that manifold, and no description of the other side.
5. Refutation attempt: Section 4.2.5.
6. Prior use: PARTIAL. Angelopoulos-Kehle-Unger state the two-sided picture as Conjecture 1.18 and prove it in a symmetric model.
7. Verdict: SURVIVES as a reduction. Developed in Section 4.2.

### 3.5 Final state as a density statement (S1)
1. Leaf: S1.
2. Mechanism [DM]: let N(u; d) be a norm of the news on [u, u+1]. For each u it is continuous in d, if (L)-type stability holds. The set {sup_{u >= U} N <= c} is closed. "The news tends to zero" is an F_sigma-delta condition. It is residual if and only if, for each c, the union over U of the interiors of these closed sets is dense.
3. Meaning: S1 holds generically if and only if the data that settle, with a stable settled state, are dense. Stability of one Kerr exterior is available (Hintz; Szeftel, arXiv:2609.40068 [RV, abstract]). Stability of several separating black holes is not.
4. Refutation attempt: the statement is correct but gives no mechanism for density. For an arbitrary large datum no perturbation with a known outcome is available.
5. Verdict: NOT REFUTED, NO GAIN. It shows that S1.4 enters only through an openness statement for multi-black-hole final states.

### 3.6 Pulled-back pulse and the blueshift exponent (W1.2, smooth topology)
1. Leaf: W1.2.
2. Mechanism: place a pulse of scale-invariant size 1 at scale delta next to the past cone N of the singular point, and trace it back to Sigma along N. The blueshift lowers its frequency on Sigma. If the blueshift is stronger than the scaling, the pulse on Sigma is small in every seminorm p_m.
3. Definition [DM]: gamma is the exponent with r ~ |s|^{1/(1+gamma)} along the generators of N, where s is the affine parameter and r is the area radius. In spherical symmetry, d log(d_v r)/d log r = mu/(1 - mu) on N, so gamma = mu_0/(1 - mu_0), with mu_0 the limit of 2m/r on N.
4. Scaling computation [DM]: a profile v^q on the initial cone has scale-invariant size delta^{q(1-gamma) - 1} at scale delta. It grows if and only if q < 1/(1 - gamma). So the threshold regularity is m* = 1/(1 - gamma), and it is infinite for gamma >= 1.
5. Check against the literature: Zheng, Remark 1.12 [RV]: "on the singular horizon, the condition mu_0 = k^2/(1+k^2) holds." So gamma = k^2 and m* = 1/(1 - k^2) = 1 + k^2/(1 - k^2). The known threshold is C^{1, k^2/(1-k^2)} (Zheng (1.7) and introduction [RV]). The formula agrees exactly.
6. Key lemma (if gamma >= 1 could occur): at a singular compact-trace TIP with gamma >= 1, each smooth exterior perturbation forms a closed trapped surface.
7. Refutation [DM]: for a self-similar solution the exterior depends on v/|u|^{1-gamma}. If gamma >= 1, each ingoing cone v > 0 tends to the past cone as u tends to 0, so no Cauchy horizon with positive radius exists and the singularity is not naked. So each naked self-similar singularity has gamma < 1 and a finite threshold m*. Smooth perturbations decay in similarity time. In the Christodoulou family, gamma = k^2 < 1/3.
8. What remains: singularities that are not asymptotically self-similar, with gamma(tau) tending to 1. No example is known [UV].
9. By-product: an exactly self-similar solution that is smooth across N needs 1/(1 - gamma) to be an integer or the non-smooth branch to vanish [DM, heuristic]. In the Christodoulou family the first integer case is k^2 = 1/2, which is outside the naked range.
10. Prior use: the threshold phenomenon is in Singh and Zheng for small k. I did not find the formula 1/(1 - gamma) with gamma = mu_0/(1 - mu_0) for general mu_0 [UV].
11. Verdict: REFUTED as a smooth-topology mechanism at self-similar naked singularities. The formula is a testable prediction: the threshold Hoelder exponent is mu_0/(1 - 2 mu_0).

### 3.7 Minimal naked datum by concentration compactness (W1, S1)
1. Mechanism: take the infimum of a conserved quantity over naked data, extract a critical element, and exclude it by rigidity (zero news, or self-similar rigidity W1.1a).
2. Refutation: the ADM mass scales like a length. The set of naked data is invariant under scaling, so the infimum of the mass is zero and gives no critical element. No scale-invariant conserved quantity is known. Luk-Moschidis norm inflation (ROUTES.md 3.2.2, item 2) [RC] shows that an isotropic norm at scaling does not control the solution.
3. Verdict: REFUTED.

### 3.8 Penrose deficit as a Lyapunov functional (S1, W2.2)
1. Mechanism: D(u) = m_Bondi(u) - sqrt(A_min(u)/16 pi) is nonnegative by the Bondi-Penrose theorem (principle 6). The Bondi mass decreases. If the enclosing area of the outermost trapped boundary increases along the foliation [UV], then D decreases. In axisymmetry J is conserved, and the Kerr deficit m^2 - A/16 pi - 4 pi J^2/A also decreases, with Kerr as the equality case (principle 7).
2. Key lemma: a decreasing bounded deficit forces convergence to the equality case.
3. Refutation: monotonicity gives only integrable fluxes (the news is square-integrable, and the total area growth is finite). It gives no compactness, so no limit can be extracted. Without axisymmetry J is radiated with no sign, and the Schwarzschild deficit does not tend to zero for a rotating final state. The theorem needs a hyperboloidal slice with a trapped boundary up to null infinity, which is part of what the weak form asserts. On a finite Bondi interval the deficit gives no constraint, so it cannot exclude W2.2.
4. Verdict: REFUTED as a route to S1 or W2.2. It is a possible tool for the axisymmetric model, which is a meagre set of data.

### 3.9 Cheap delay of the first visible singularity (jump lemma J)
1. Mechanism: lengthen the Bondi lifetime by a fixed amount with a simple perturbation: a far shell (Shapiro delay), a large black hole that contains the region, or exact Kerr data outside a large ball (Corvino-Schoen gluing).
2. Refutation [DM]: a weighted seminorm p_1 bounds the mass change (ROUTES.md 2.3.3). A far perturbation at radius R that is small in p_m has energy at most of order eps^2/R. A delay of order 1 between two outgoing cones needs a mass-to-radius ratio of order 1. A black hole that contains a ball of radius R needs mass R/2. Gluing to Kerr outside a ball changes only the region before the cone of that ball.
3. Verdict: REFUTED.

### 3.10 Weak form from the strong-form packets (reduction e)
1. Mechanism: a naked singularity has a Cauchy horizon that reaches the far zone. Show with packets that such a horizon is generically singular, as family 264 does near i^+.
2. Refutation: a singular Cauchy horizon in the far zone still ends null infinity at a finite Bondi time. Inextendibility does not give completeness. In addition, rays to a far-zone exit have a polynomial blueshift only (Section 3.6), so the packet is not small in all seminorms.
3. Verdict: REFUTED.

### 3.11 Geodesic lifetimes and self-violating tests (S5)
1. Mechanism for S5.1 [DM]: the proper-time lifetime of a timelike geodesic with fixed initial condition is lower semicontinuous in the datum, by Cauchy stability. So a residual set of data are continuity points of countably many geodesic lifetimes. An exit through CH_Gamma that every perturbation keeps at the same proper time is then the only obstruction.
2. Mechanism for S5.2: at an exit where the averaged holonomy is unbounded on every positive-measure family of geodesics, the datum violates the tests of family 264 without a perturbation.
3. Refutation attempt: item 1 needs a perturbation that changes a lifetime by a fixed amount, which is the jump lemma again, now inside the black hole. Angelopoulos-Kehle-Unger [RV] state that for threshold data trapped surface formation is "clearly inappropriate" and "local dispersion" is necessary. Item 2 needs generic curvature blow-up at the spacelike part, which is the open problem itself.
4. Verdict: NOT REFUTED, NO GAIN beyond 3.1. S5.2 stays without a mechanism.

### 3.12 Counterexample by a certified smooth profile (weak form, negative direction)
1. Mechanism: principles 3 and 8. Find a smooth self-similar vacuum profile and count its unstable modes in a space of high regularity. If only symmetry modes are unstable, an open set of smooth naked data exists.
2. Refutation attempt: the infinite iteration (principle 3) gives one datum, which does not close the entry (ROUTES.md 1.5, item 3). The certified count needs a smooth profile. None is known in vacuum. Section 3.6, item 9 gives a necessary condition on gamma.
3. Verdict: NOT REFUTED, NOT DEVELOPED. It is Route 4 of ROUTES.md with one added condition.

### 3.13 Signed blueshift integral for the extension principle (W1.1)
1. Mechanism: principle 9. Prove that the integrated blueshift along the generators of the past cone is finite by a signed integral with a cancellation identity, in place of bounds on absolute norms.
2. Refutation attempt: W1.1 also needs bounded scale-invariant norms on the cone, and no identity is known that gives them. The Christodoulou solutions have small mass ratio and infinite blueshift, so smallness of the mass ratio cannot replace the hypothesis.
3. Verdict: NO MECHANISM FOUND. Not developed.

### 3.14 Static inequality on blow-up limits (W1.1)
1. Mechanism: principle 10. Exclude a vacuum blow-up by an inequality on each possible blow-up limit, after the constraints remove the non-radiating modes.
2. Refutation attempt: the method needs a compactness theory for blow-up limits (bubble trees). In vacuum this needs bounded scale-invariant norms, which is the hypothesis of W1.1 and not a conclusion.
3. Verdict: NO MECHANISM FOUND. Not developed.

## 4. The two developed survivors

### 4.1 Survivor 1: semicontinuity of the Bondi lifetime

#### 4.1.1 Definitions [DM]
1. X = smooth, complete, asymptotically flat vacuum data with the weighted smooth topology (ROUTES.md 1.1.2). X is completely metrizable, so it is a Baire space.
2. For d in X fix a large sphere in Sigma. C is the outgoing null hypersurface from it. Lbar is the conjugate null normal, parallel along the generators. A_d(s, omega) is the maximal affine length of the ingoing null geodesic with tangent Lbar from the point with parameter s on the generator omega (ROUTES.md 1.2, item 4).
3. Bondi lifetime: l(d) = liminf as s tends to infinity of the minimum over omega of A_d(s, omega). It takes values in [0, infinity].
4. If l(d) = infinity, null infinity is complete in the sense of ROUTES.md 1.2. The converse (uniform in omega) is not checked [UV]. So "l = infinity on a residual set" implies the weak form.

#### 4.1.2 Lemma (L), the hypothesis
For each d_0 in X and each B < l(d_0) there is a neighborhood of d_0 on which l > B. The choice of the sphere is fixed on that neighborhood.

#### 4.1.3 Conditional theorem
Assume (L). Then the following statements are equivalent.
1. The set {l = infinity} is residual in X.
2. The set {l = infinity} is dense in X.
3. For each B, the set {l > B} is dense in X.
4. No datum d has l(d) < infinity with l continuous at d.
5. Jump lemma (J): for each d with l(d) < infinity there are c > 0 and data d_n that tend to d with l(d_n) >= l(d) + c.

#### 4.1.4 Proof [DM]
1. By (L), each set {l > B} is open, so l is lower semicontinuous. {l = infinity} is the intersection of the sets {l > B} over integers B, so it is a G_delta set.
2. (1) implies (2): a residual set in a Baire space is dense.
3. (2) implies (3): {l = infinity} is contained in {l > B}.
4. (3) implies (1): each {l > B} is open and dense, and the intersection is residual.
5. (1) implies (4): suppose l is continuous at d with l(d) < infinity. Then l < l(d) + 1 on a neighborhood of d. This open set does not meet {l = infinity}, which contradicts density.
6. (4) implies (1): suppose (1) fails. Then {l < infinity} is not meagre. It is the union over integers B of the closed sets {l <= B}. So one of them has nonempty interior V. For each rational q the boundary of the closed set {l <= q} is nowhere dense. At a point of V outside all these boundaries, l is upper semicontinuous: if l(x) < q, then x is in the interior of {l <= q}. Such points exist because V is a Baire space. At such a point l is finite and continuous, which contradicts (4).
7. (4) and (5) are equivalent: l is lower semicontinuous, so l is discontinuous at d exactly when l is not upper semicontinuous at d, which is the statement of (5).

#### 4.1.5 What the theorem changes in the dependency graph
1. Weak form, old minimal sets (ROUTES.md 3.4): {W1.1, W1.2, W2.1, W2.2}, or S1.
2. Weak form, new minimal set: {(L), (J)}.
3. (L) is a far-zone statement for a finite Bondi time. The far zone is a small-data region in scale-invariant terms: outgoing radiation of energy E at radius r has scale-invariant size (E/r)^{1/2} [DM]. It is of the same type as W2.1 (Li-Zhu, arXiv:1406.0048 [RC, from abstract]). Status: open with a known strategy.
4. (J) has no known strategy. It splits into two parts [DM]:
   - (J1) there are perturbations d_n that hide or remove the first visible singularity. Trapped surface formation (W1.2) or local dispersion both qualify.
   - (J2) the exterior of d_n persists for a Bondi time c that does not depend on n.
5. (J2) is new as a separate statement. It is not automatic: the exterior data near a trapped surface of size delta_n have existence time of order delta_n [DM].
6. What leaves the weak route: the final state, the completeness of the event horizon, W2.2, and all asymptotics as u tends to infinity. A perturbed solution needs control only up to Bondi time l(d) + c.
7. (J) is weaker than hiding the singularity for all time. It is also satisfied if the perturbed solution has a later naked singularity.

#### 4.1.6 Refutation attempts
1. Spherical scalar field, BV class: at each naked datum the Christodoulou perturbations have complete null infinity, so the jump is infinite. Consistent.
2. Spherical scalar field, threshold Hoelder class: Zheng's stability gives an open set with finite lifetime. The theorem then gives failure of the weak form in that class. Consistent with LIT.md 3.1, item 5.
3. Dust and the Einstein-Euler examples: stable naked singularities, finite continuous lifetime. Consistent.
4. Critical collapse: the threshold datum has finite lifetime, and data on both sides have infinite lifetime. This is a discontinuity. Consistent.
5. Extremal critical collapse (Kehle-Unger): all data in the family have complete null infinity. No conflict.
6. Possible failure of (L): a sequence d_n that tends to d with l(d_n) <= B < l(d). The region of d near null infinity up to Bondi time B is regular. A failure needs a far-zone instability at finite Bondi time for perturbations that are small in the weighted seminorms. I found no mechanism for this. A perturbation at radius R reaches the region {u <= B} only at radius of order R, where it is weak.
7. A limit of the idea: (J) for smooth data contains W1.2 for smooth data. Section 3.6 shows that the blueshift does not give it.

#### 4.1.7 First concrete test
1. Test 1 (for (L)): prove (L) for perturbations without symmetry of one spherically symmetric collapse solution of the Einstein-scalar field system, on a fixed Bondi interval. Tools: Cauchy stability on a compact region, and a characteristic stability estimate in the region {v >= V_0, u <= B}.
2. Corollary if Test 1 succeeds: each spherically symmetric naked datum of Christodoulou is, for each B, a limit of open sets of data without symmetry with lifetime greater than B (in a class that contains the BV perturbations). This is a statement about null infinity outside symmetry, where Li-Li-Zhu state that nothing is known.
3. Test 2 (linear version of (L)): for linearized gravity on Schwarzschild, bound the radiation field on {u <= B} by the weighted seminorms of a perturbation supported at radius greater than R, uniformly in R.
4. Outcome that refutes the idea: in Test 2, a radiation field on {u <= B} that does not tend to zero as the seminorm tends to zero, uniformly in R. Then l is not lower semicontinuous and the equivalence fails.
5. Lean target: Sections 4.1.3 and 4.1.4 are statements about a lower semicontinuous function on a Baire space. They need no relativity.

### 4.2 Survivor 2: extremal final states on the boundary of the subextremal set

#### 4.2.1 Definitions [DM]
1. Sub = data d for which there are a time T and parameters 0 < |a| < M such that a late slab of the development satisfies the hypothesis of S1.3 for Kerr(M, a). For several black holes the condition is imposed near one selected black hole.
2. E = data with a black hole that converges to an extremal Kerr exterior in the sense of S1, item (b), with |a| = M.

#### 4.2.2 Hypotheses
1. (O) Stability from a late slab (S1.3) holds, and the hypothesis of S1.3 is an open condition on the datum. Status: open with a known strategy (ROUTES.md 3.4).
2. (P) One-sided density: each d in E is a limit of data in Sub, for the same black hole.

#### 4.2.3 Conditional theorem
Assume (O) and (P). Then E is nowhere dense in X. So S2.2 holds. The same argument with "rotating" in place of "subextremal" gives S2.1 from the statement "each datum with a Schwarzschild final state is a limit of data with a rotating final state".

#### 4.2.4 Proof [DM]
1. Sub is open by (O).
2. Sub and E are disjoint: by (O) each datum in Sub converges to a subextremal Kerr exterior at the selected black hole, and the limit parameters are unique.
3. By (P), E is contained in the closure of Sub. So E is contained in the boundary of the open set Sub.
4. The boundary of an open set is closed with empty interior. So E is nowhere dense.

#### 4.2.5 Refutation attempts and prior use
1. Symmetric model. Angelopoulos-Kehle-Unger, abstract [RV]: "The mutual boundary between the set of black hole solutions and noncollapsing solutions, i.e., the black hole threshold, is the extremal leaf of the foliation. Black holes which are not on the threshold are asymptotically subextremal." With the foliation "up to and including extremality", (P) holds in their neighborhood of the Reissner-Nordstroem family. Consistent.
2. Third-law examples (Kehle-Unger, Czimek). Angelopoulos-Kehle-Unger [RV]: Conjecture 1.18 implies a hypersurface through such a datum, and "On one side ... every data set forms an asymptotically subextremal black hole. On the other side ..., black holes may or may not form." (P) needs only the first side. Consistent.
3. Scenario that refutes (P): the "chaotic region" of Dafermos, Section 6.4 [RC]. If an extremal datum has a neighborhood without subextremal data, then (P) fails. If naked data fill an open set there, the weak form fails also.
4. Why (P) is not automatic [DM]: without (P), a neighborhood of an extremal datum can consist of extremal and dispersing data only. Then E has interior.
5. Prior use: PARTIAL. The picture "extremal = boundary of subextremal" is the content of Conjecture 1.18 and of Dafermos Conjecture 6.2. The new point is that Baire genericity needs only one side and no manifold structure.

#### 4.2.6 Mechanism for (P) and its cost [DM]
1. Perturbation: an axisymmetric (m = 0) packet that the black hole absorbs. For m = 0 the energy flux through the horizon is nonnegative and the angular momentum flux is zero, at first order. So J/M^2 decreases by 2 J dM / M^3.
2. Energy limit: a late packet from radius T that is small in the seminorms has energy at most of order eps^2/T (Section 3.9). So the change of the parameter is eta of order eps^2/T at most.
3. Required input: the perturbed late slab must lie in the stability basin of Kerr with a/M = 1 - eta. The basin radius eps(eta) is at most of order eta, because extremal Kerr is at distance of order eta and is not in the basin. So the background must be closer to extremal Kerr than eps(eta) at time T. This needs a decay rate faster than T^{-q} for a basin of size eta^q.
4. If the decay is too slow, a packet from bounded radius is necessary. Then (P) needs a stability theorem that is uniform as eta tends to 0, on the time scale 1/kappa. This is the hard part. In the symmetric model it is Theorem I of Angelopoulos-Kehle-Unger ("Refined dichotomy and uniform stability") [RV, title and first items].
5. So (P) is not a technical step. It is smaller than Conjectures 6.1 and 6.2 because it needs no solution on the threshold.

#### 4.2.7 First concrete test
1. Test 1 (symmetric model, global): for the Einstein-Maxwell-neutral scalar field model, decide if each asymptotically extremal solution enters the neighborhood of Angelopoulos-Kehle-Unger on a late bifurcate null hypersurface. If yes, E is nowhere dense in the full moduli space of that model.
2. Test 2 (linear, Kerr): for the Teukolsky equation on Kerr with a/M = 1 - eta, measure the largest transient growth G(eta) of a horizon-regular energy norm with two transversal derivatives, for m = 0 and for m near the superradiant bound, over times up to eta^{-1/2}.
3. Outcome that refutes the packet form of (P): G(eta) grows faster than each power of 1/eta. Then the basin is smaller than each power of eta, and items 2 and 3 of Section 4.2.6 cannot both hold. A power law is consistent with (P). I recall a power-law transient in the numerical literature [UV].
4. Outcome that refutes (P) itself: an open set of data near an extremal solution without subextremal final states.

## 5. Not verified
1. Lemma (L). It is a hypothesis. The far-zone argument in 4.1.5, item 3 is a heuristic.
2. The equivalence of l = infinity with completeness of null infinity in the sense of Christodoulou. Only one direction is used.
3. Section 3.3: the bounded-trace step.
4. Section 3.2: density of smooth vacuum data in the C^m class, and (L) at finite regularity.
5. Section 3.6: the formula m* = 1/(1 - gamma) is a scaling computation. It agrees with one family (Christodoulou, small k). The statement "naked and self-similar implies gamma < 1" is derived for spherical symmetry only, and the vacuum definition of gamma is not tested. The quantization remark (item 9) is a heuristic.
6. Section 3.8: monotonicity of the enclosing area of the outermost trapped boundary along a foliation, and a Bondi version of the Kerr-Newman inequality.
7. Section 4.2: (O) and (P). The first-order flux signs for an m = 0 packet are standard; the second-order statement is not checked. The estimate "basin radius at most of order eta" is a heuristic.
8. Angelopoulos-Kehle-Unger: I read the abstract, the statement of Theorem I (first items), and Sections 1.2.4 and 1.2.5 in the arXiv HTML. I did not read the proofs.
9. Obstruction quotes marked [RC] (Dafermos Section 6.4, Luk ICM, Luk-Moschidis) were not opened again.
10. The Euler and Navier-Stokes blow-up preprints are not in CONTENTS.md on 2026-12-27. Their principles come from LIT.md 2.3.
11. Novelty of 3.1, 3.2, 3.3, and 3.6: the search in Section 6 was short. "None found" is not "new".
12. No statement in this file has a Lean proof or a second reader.

## 6. Prior-use search log (2026-12-27)

| Channel | Queries | Result |
|---|---|---|
| arXiv API | "null infinity" with semicontinu*; "cosmic censorship" with Baire; "cosmic censorship" with G_delta; "complete null infinity" with dense; "weak cosmic censorship" with "lower semicontinu*"; lifetime with "null infinity"; extremal "black hole" "nowhere dense" | No hit for 3.1 or 3.4. One unrelated hit (Kerr-AdS, arXiv:2007.12614). |
| Web search | Three queries on semicontinuity, G_delta, and Bondi lifetime for the weak form; one on extremal final states as a boundary | No hit for 3.1. Hit for 3.4: arXiv:2603.10378 (partial prior use). Also found: Szeftel, arXiv:2609.40068. |
| Zenodo API | Six queries (semicontinuous, Baire, dense G_delta, nowhere dense, lifetime) | No relevant title in the first six records of each. The full-text matching is loose, so this check is weak. |
| Hexagon Math search page | Three queries | 0 works each. |
| GitHub | Repository search "cosmic censorship" (15 repositories); code and issue search for semicontinuity and Baire | No repository on the weak form with these methods. Code and issue searches returned nothing. |
| openai/math CONTENTS.md | All family titles; abstracts of 260, 264, 351, 355, 362, 371 | No use of a lifetime functional. Family 264 uses Baire category for the strong form only. |
