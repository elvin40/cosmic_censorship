# Routes to the full cosmic censorship statements: dependency map (2026-12-27)

## 0. How to read this file

### 0.1 Labels
- [RV] = read-verbatim. I opened the source and read the cited statement. The location is given.
- [FA] = from-abstract. I read only the abstract, or a paper that restates the result.
- [DM] = derived-by-me. No second reader has checked it.
- [UV] = unverified.
- "Available" = proved or publicly claimed. AI preprints count as trusted inputs, by the working principle of this campaign.
- Status of an open leaf: K = open with a known strategy. N = open with no known strategy.

### 0.2 Short names
| Name | Source |
|---|---|
| C99 | Christodoulou, CQG 16 (1999) A23. NOT read. Its formulations are quoted here only through papers that restate them. |
| C09 | Christodoulou, monograph, arXiv:0805.3880, prologue |
| DL | Dafermos-Luk, arXiv:1710.01722 |
| LukICM | Luk, ICM 2022, doi 10.4171/ICM2022/9 |
| VdM | Van de Moortel survey, arXiv:2501.13180 |
| YSR | Shlapentokh-Rothman survey, doi 10.5802/crmeca.284 |
| DafExt | Dafermos, "The stability problem for extremal black holes" (GRG, open access) |
| H1, C1, C2 | the three papers of openai/math family 264 (W^{1,2}, C^1, C^2) |
| Hintz | arXiv:2606.28253 |

### 0.3 Main conclusions
1. Neither conjecture reduces today to a finite list of technical estimates. Four groups of leaves have no known strategy, and a fifth if the final state is not used (Section 3.4).
2. Family 264 is not a theorem about late times. Its smallness norm bounds the ADM mass difference, so it cannot be applied as a black box to a development that radiates a non-small mass (Section 2.3.3) [DM]. A localized version is necessary. It is the best first lemma.
3. The exceptional sets need no manifold structure. For the trapped surface conjecture, Baire genericity follows from a density statement about one datum at a time (Section 2.5.1) [DM].
4. The strong form needs more than the final state conjecture. It also needs a statement about the deep interior boundary, for which no method exists in vacuum.

## 1. Target statements

### 1.1 Data class and topology

#### 1.1.1 What the sources fix
1. YSR Definition 4 [RV]: strongly asymptotically flat with n ends: h_ab = (1 + 2M/r) delta_ab + o_4(r^{-3/2}), k_ab = o_3(r^{-5/2}).
2. YSR [RV, end of Section 1.3]: "The most apparent of these is the presence of the word 'generic;' a successful resolution of Conjecture 5 will have to make this precise. A more subtle ambiguity is the fact that the maximal development of an initial data set depends on the functional framework used".
3. VdM [RV, after Conjecture 1]: "The precise definitions of 'generic,' 'regular,' and 'solutions' are left intentionally vague to allow flexibility in solving the conjecture."
4. So no source fixes one topology. A solution must choose one and defend it.

#### 1.1.2 Choice used in this file [DM]
1. Sigma = R^3 (one end, the collapse case), or a complete Sigma with finitely many ends. Data are smooth, complete, vacuum, and asymptotically flat.
2. Topology: the weighted smooth seminorms p_m of C2 (1.1), with rho^{1+j} on the metric and rho^{2+j} on K, relative to a reference metric.
3. This space is completely metrizable, so it is Baire. C2 Lemma 2.1 [RV] proves this for the two-ended class. The proof uses no property of Kerr.
4. "Generic" = contains a residual set (a countable intersection of open dense sets).
5. Christodoulou's older notion is positive codimension along lines of data. C09 prologue [RV]: "the line L = {alpha_0 + cf} ... is contained in G, except for alpha_0 itself". His space is absolutely continuous data in spherical symmetry.

### 1.2 Weak cosmic censorship

1. Statement (YSR Conjecture 5) [RV]: "Generic strongly asymptotically flat initial data sets possess a complete future null infinity."
2. LukICM Conjecture 1.4 [RV]: "Maximal Cauchy developments of generic asymptotically flat initial data sets possess a complete null infinity."
3. DL introduction [RV]: "for solutions of (1) arising from generic asymptotically flat initial data, null infinity I^+ is complete". DL states that the formulation "is given a definitive form in" C99.
4. Definition of completeness (YSR Definition 1.2) [RV, condensed]: take an outgoing null hypersurface C with complete generators that approaches a Minkowski cone. Take a null vector Lbar, transversal to C and parallel along the generators. A(p) is the maximal affine length of the null geodesic from p with tangent Lbar. Null infinity is complete if A(p(s)) tends to infinity along every generator of C. YSR says the definition is "in the spirit of the definition given in" C99. No conformal boundary is assumed.
5. DL footnote [RV]: the formulation "must be applied to the maximal Cauchy development, not some non-globally hyperbolic extension thereof".
6. The statement does not require that the singularity is hidden, that a black hole exists, or that the exterior tends to Kerr.

### 1.3 Strong cosmic censorship

#### 1.3.1 The formulations
| Form | Statement | Status |
|---|---|---|
| C^0 | DL Conjecture [RV]: "For generic compact or asymptotically flat vacuum initial data, the maximal Cauchy development is inextendible as a Lorentzian manifold with C^0 (continuous) metric." | False. DL plus exterior stability. Hintz [RV] states the "unconditional C^0-stability of the Cauchy horizon of rotating Kerr black holes". |
| C^0 with L^2 connection | DL Conjecture (Christodoulou) [RV]: "For generic asymptotically flat vacuum initial data, the maximal Cauchy development is inextendible as a Lorentzian manifold with continuous metric and Christoffel symbols locally square integrable." | Open. This is the conjecture. |
| C^2 | VdM Statement III | Open, weaker |
| Lipschitz | Gurriaran, Luk-Sbierski, conditional and local | Open, intermediate |
| C^0 with W^{1,p}, all p > 1 | Expected for weak null singularities. LukICM Section 2.2 [RV]: "(at least conjecturally) they cannot be extended in W^{1,p} for any p > 1" | Open, stronger |

#### 1.3.2 Which form the field uses
1. C09 prologue [RV]: "the formulation given in [Chr10] according to which C^0 extensions through the boundary of the maximal development are generically excluded, turned out to be incorrect. Only if the condition is added that there be no extension as a solution, even in a weak sense, to include any part of the boundary, is the counterexample avoided." [Chr10] is C99.
2. DL introduction [RV]: the evidence shows that the Christodoulou form "is the proper formulation of strong cosmic censorship".
3. VdM Statement II [RV]: "Inextendibility at the H^1 regularity precludes any extension of the MGHD even as a weak solution".
4. My reading: the target is the Christodoulou form, for smooth asymptotically flat data, for the full development, and for every future exit.

### 1.4 Logical relation
1. The two statements are independent. VdM quotes C99 [RV of the quotation]: "'strong' and 'weak' in reference to the two cosmic censorship conjectures is not a happy one, for it seems to suggest that the 'strong' conjecture implies the 'weak' one, which is not the case."
2. LukICM [RV]: strong = "global uniqueness conjecture"; weak = "a conjecture on global existence in the large".

### 1.5 What closes the tracker entry [DM, judgment]
1. Full closure: proofs of both statements for vacuum in 3+1 dimensions, without symmetry, for a complete data class and a topology that includes smooth data.
2. A proof of one statement closes one half. The entry has one name for two independent conjectures, so an honest update is "strong form proved" or "weak form proved".
3. A counterexample closes a half only if the failure set is not meagre, for example it contains an open set of smooth data. One naked singularity is not a counterexample. The solutions of Rodnianski and Shlapentokh-Rothman already exist.
4. A counterexample in a rough class, or with matter, does not close the entry. The review literature treats the function class as part of the question.
5. I did not find a formal closing rule in the tracker. LIT.md records only that rank 4 has no status field [UV].

## 2. Reduction theorems that exist

### 2.1 Overview
| No. | Source | Statement "X implies Y" | Class and hypotheses | Label |
|---|---|---|---|---|
| 1 | DL, first main theorem and its precise form | Decay to Kerr on a spacelike interior slice implies a nonempty Cauchy horizon with C^0 extension | Sigma_0 = [1,inf) x S^2 inside the black hole. tau^{1/2+delta}-weighted closeness to Kerr(M,a), 0<\|a\|<M, 5 derivatives in L^2, 3 in L^inf, size eps. Conclusion only for u < u_f, near i^+ | [RV] |
| 2 | DL Corollary | Exterior stability of Kerr implies that the C^0 form is false | Data near two-ended Kerr | [RV] |
| 3 | DL, second and third announced theorems | From the event horizon; and the full bifurcate horizon | "to appear" in 2017. Luk-Sbierski cite part II as [DafLuk26]. I did not find part III as a public paper | [RV] / [UV] |
| 4 | DL introduction | Final state picture implies that generic non-dispersing solutions are C^0-extendible across a nonempty null piece | Conditional on the final state conjecture | [RV] |
| 5 | Galloway-Ling-Sbierski, arXiv:1704.00353 | Globally hyperbolic and timelike complete implies C^0-inextendible | Any spacetime | [FA] |
| 6 | Dafermos, gr-qc/0403032 | One trapped or marginally trapped surface implies complete null infinity | Spherical symmetry; extension principle: a first singularity from the regular region is at the center | [RV] |
| 7 | Kommemi, arXiv:1107.0949 | Spherical trapped surface conjecture implies weak censorship; then strong censorship reduces to CH_{i^+} | Spherical Einstein-Maxwell-Klein-Gordon, one end | [RV, conjecture sections] |
| 8 | Christodoulou 1999 (Annals), restated in C09 | Weak and strong censorship | Spherical scalar field, absolutely continuous data | [RV of restatement] |
| 9 | Gurriaran, arXiv:2603.17911 | Nonlinear Price law with nonzero nonaxisymmetric coefficient implies Lipschitz-inextendibility | Interior slice near i^+, u < u_f, N_0 >= 70 derivatives | [RV] |
| 10 | Luk-Sbierski, arXiv:2604.04877 | Upper bounds and an L^2-averaged lower bound on the l=2 part of psi_0 on H^+ imply Lipschitz-inextendibility | Characteristic data, eps-close to Kerr, u < u_f | [RV] |
| 11 | Family 264 | Section 2.3 | | [RV] |
| 12 | Hintz, Theorem 13.1 | Section 2.4 | | [RV] |
| 13 | Ellithy, arXiv:2605.18730 | Quasi final state hypothesis implies the spacetime Penrose inequality | Not censorship | [FA] |

### 2.2 The final state conjecture
1. LukICM [RV]: "generic solutions settle down to finitely many Kerr exterior solutions moving away from each other. Moreover, one expects the asymptotically Schwarzschild (or asymptotically extremal ...) solutions to occur only for nongeneric data".
2. It gives weak censorship directly, because convergence to finitely many Kerr exteriors and dispersion include completeness of null infinity [DM].
3. It gives a Cauchy horizon near each i^+ (row 4). It gives no information about the deep interior boundary.
4. VdM Summary [RV]: strong censorship "is tied to the comprehension of every generic endstate of gravitational collapse, and therefore the final state conjecture needs to be resolved first".

### 2.3 Family 264: what the theorems need, and what is local

#### 2.3.1 Exact statement
H1 Theorem 1.2 [RV]. For M > 0 and 0 < |a| < M there is eps(M,a) > 0 such that the smooth two-ended vacuum data with p_10(d - d_Kerr) < eps, whose full development has a future C^0 with W^{1,2}_loc extension, form a meagre set. H1 [RV]: "No nonrotating or extremal case, estimate uniform as |a| tends to 0 or M, or genericity outside these neighborhoods is asserted."

#### 2.3.2 Which parts are general [RV of the parts, DM of the classification]
| Part | Needs near-Kerr data on the full bridge? |
|---|---|
| H1 Section 3: weak exit implies a positive-measure family of timelike geodesics with chart bounds | No. "a smooth, time-oriented, globally hyperbolic four-dimensional spacetime" |
| H1 Definition 3.5: tests E(O,B) with witnesses "for the given datum" that "are not required to work in a neighborhood of that datum" | No |
| H1 Prop. 7.3, or the L^s lemma in VERIFY.md 3.2: averaged holonomy bound | No. Only frame, volume, and jet bounds at the observation |
| H1 Theorem 7.4: nowhere density | No, if a packet exists at the datum |
| H1 Section 4.2: exact constraint correction outside a ball of radius about T | No. It uses only the asymptotic form of the data at \|x\| ~ T |
| H1 (4.12): the perturbation reaches bounded radii only at times t_e >= (1 - small) T | Uses the exterior time function, bounded drift, and far coefficients that tend to flat |
| H1 Prop. 2.2: double-null wedge with summable low norms and e^{o(T)} high norms | Needs convergence to one rotating subextremal Kerr. It is a late-time property |
| H1 Prop. 2.3 = C2 Cor. 8.6: every finite-lifetime geodesic crosses S and exits through a branch or a corner | YES. It is global. It fails for large data, because other boundary parts can exist |
| C2 Prop. 6.4: exterior closure on every finite slab | YES. The threshold depends on the p_10 input at the initial bridge |

So the perturbation mechanism is local to a late region near i^+. The classification of exits is global.

#### 2.3.3 Family 264 cannot be used as a black box on a late slab [DM]
1. Claim. If a development has a Cauchy slice whose data lie in U_eps(M,a), then |M_ADM - M| <= C eps.
2. Proof. The ADM mass is the limit of flux integrals of first derivatives of the metric. The bound r^2 |D(h - h_*)| <= C p_1 gives |M_ADM(d) - M| <= C p_1(d - d_*). With h - h_* = O(r^{-1}), Dh = O(r^{-2}), and K = O(r^{-2}), the scalar curvature is O(r^{-4}), so the mass exists.
3. The mass is the same on all asymptotically flat Cauchy slices of one development. The final black hole has a mass M_f smaller by the radiated energy. Closeness in the compact part needs M close to M_f. Closeness at infinity needs M close to M_ADM.
4. So a development that radiates more than C eps(M_f,a_f) has no slice in U_eps(M_f,a_f). The same obstruction applies to Hintz's class, because his decay r^{-1-eps_0} fixes the mass at infinity.
5. Consequence. "Every generic development enters a near-Kerr slab, then apply family 264" is not a proof. The hypothesis must be placed on a hyperboloidal or null late slab, or on a neighborhood of i^+. The exterior estimates must be restated there.
6. The non-uniformity of eps(M,a) is harmless in a localized version. Closeness tends to zero as time tends to infinity, so each fixed (M_f,a_f) is sufficient.

#### 2.3.4 The exponent
VERIFY.md 3.6 extends the exclusion to C^0 with W^{1,s}, every s > 1, with the same U_eps, conditional on family 264 [read in this campaign's file]. The extension uses only the averaging lemma and a different packet amplitude, so it transfers to a localized version. The Christodoulou form needs only s = 2.

### 2.4 Hintz: exact data class [RV, Theorem 13.1]
1. The data live on a slice of {r >= m_0} that starts inside the black hole. So one end only, and no assumption on the deep interior.
2. gamma - gamma_{b_0} = finite sum of r^{-z}(log r)^k, Re z > 1 + eps_0, plus O(r^{-3-eps_0}). k has one more power. Smallness of d derivatives.
3. Conclusion: convergence to a nearby subextremal Kerr at rate t_*^{-2-eps}, with a region up to null infinity.
4. Hintz [RV, Remark on data]: removal of the expansion hypothesis "cannot be done using only the ideas introduced in the present paper".
5. C2 [RV]: that class "does not directly include the arbitrary order-r^{-1} symbol tails permitted here".

### 2.5 The trapped surface route to weak censorship

#### 2.5.1 The conjecture and a Baire reduction
1. Trapped surface conjecture (LukICM Conjecture 4.8) [RV]: "For generic asymptotically flat vacuum data on Sigma, the maximal globally hyperbolic development has the following property: Given a terminal indecomposable past set P, if P cap Sigma has compact closure, then for every Sigma supset U supset P cap Sigma, the domain of dependence of U contains a closed trapped surface." Li-Liu (arXiv:1710.02422) quote it with U open and containing the closure K [RV].
2. LukICM [RV]: "At present, Conjecture 4.8 is far out of reach."
3. **Reduction lemma [DM].** Let B_1, B_2, ... be the finite unions of balls from a countable basis of Sigma. Let G_i = data for which D(B_i) contains a closed trapped surface. Let R_i = data with no TIP whose trace has closure in B_i. Suppose that every datum outside R_i is a limit of data in G_i or in int(R_i). Then the trapped surface conjecture holds on a residual set.
4. Proof. G_i is open by Cauchy stability, because a strictly trapped compact surface persists. If the property fails at d, there are P, K, and U. Choose i with K in B_i in U. Then d is in N_i = complement of (G_i union R_i). The set W_i = G_i union int(R_i) is open, N_i is in its closure, and N_i does not meet it. So N_i lies in the boundary of an open set, which is nowhere dense. The union over i is meagre. QED.
5. Consequence. No codimension count and no parametrization of singular data is needed. One approximation statement for one datum and one TIP is sufficient.

#### 2.5.2 From trapped surfaces to complete null infinity
1. Spherical symmetry: one trapped surface is sufficient (row 6).
2. Without symmetry, Li-Li-Zhu (arXiv:2609.23357) [RV]: "it is not known whether the existence of such a closed trapped surface would lead to a black hole (i.e., complete future null infinity)."
3. Dafermos-Rodnianski lectures (arXiv:0811.0354, footnote) [RV]: "For vacuum collapse, Christodoulou has formulated a statement on trapped surface formation that would imply weak cosmic censorship."
4. These two statements are compatible: item 2 concerns one trapped surface, item 3 concerns trapped surfaces near every TIP with compact trace. I did not read the argument of C99 for item 3, so I list the implication as a leaf (Section 3.2, W2).
5. Decomposition of the implication [DM, sketch]. Suppose null infinity ends at retarded time u_* < infinity. Let H be the limit of the outgoing cones as u tends to u_*.
   - Case A: a point of the closure of H is a TIP with compact trace. The conjecture gives trapped surfaces near it. The Raychaudhuri argument puts them outside the past of null infinity. So this TIP is not visible.
   - Case B: H is a complete outgoing cone in M from a compact region. Then null infinity must be continued past u_*. This is W2.1 below.
   - Case C: H is a horizon inside M whose generators go to infinite advanced time while the Bondi time u_* is finite. In spherical symmetry the area bound excludes this case. Without symmetry I know no argument. This is W2.2 below.

### 2.6 Collapse and trapped surface formation: what they give
| Result | What it gives | What it does not give |
|---|---|---|
| Christodoulou 2009; Klainerman-Rodnianski; Klainerman-Luk-Rodnianski; An-Luk [RV in LukICM Section 4.1] | Open sets of data that form trapped surfaces; An-Luk is scale-critical | Any statement for given data near a singularity |
| Chen-Klainerman, arXiv:2607.11236 [RV Theorem] | Short-pulse criterion on spacelike data on R^3 with trivial (or perturbed) data in the unit ball | Null infinity, final state |
| An-He, arXiv:2505.11399 [RV, first main theorem] | Vacuum collapse to slowly rotating Kerr, with open conditions on characteristic data and a complete apparent horizon | Genericity; large rotation. It is the available open set of collapse data with a known final state |
| Kehle-Unger, arXiv:2304.08455 [RV Cor. 1] | One-ended data, H^{7/2-}, that are exactly Kerr outside at late times, \|a\| <= a_0 M. Kehle-Unger 2402.10190 [RV remark]: with Mao-Oh-Tao gluing, H^s "for any s" is possible | Large a; openness |
| Czimek, arXiv:2610.35836 [FA] | One-ended vacuum data with an exactly extremal Kerr horizon | Stability |
| An, arXiv:2401.02003; An-Wu, 2609.04723; Zhou, Zenodo 24355964 [FA] | Instability of given naked singularities to trapped surfaces: spherical scalar background, nonspherical scalar background, a class of vacuum backgrounds | General singular data; smooth topology; null infinity |

### 2.7 A claim that does not hold as written
Zenodo 21706736 and 21706748 claim both conjectures. The same 3-page PDF is in both records. I read it [RV]. Its Lemma 2.2 states R_AH >= 2 M_ADM and cites the Riemannian Penrose inequality. That inequality gives the opposite bound, R <= 2 M_ADM. The strong part claims C^0-inextendibility, which contradicts DL with Hintz. So the argument does not establish the claim.

## 3. The dependency graph

### 3.1 Vocabulary [DM]
- TIP: the past of a future-inextendible causal curve in the development. Its trace is its intersection with Sigma.
- Compact-trace TIP: the closure of the trace is compact. Examples: a first singularity at a center, and points of a Cauchy horizon that starts there.
- Noncompact-trace TIP: the trace reaches an asymptotic end. Examples: points of the Cauchy horizon that starts at i^+.
- Exit: the endpoint of a timelike curve that leaves the development into a hypothetical extension.

### 3.2 Weak form

```
W: generic data have complete null infinity
|-- branch 1 (through the final state)
|   `-- S1 final state for generic data ............................. OPEN, N
`-- branch 2 (through trapped surfaces)
    |-- W1 trapped surface conjecture (residual)
    |   |-- Baire assembly (Section 2.5.1) .......................... available [DM]
    |   `-- W1.0 density lemma for one datum and one TIP
    |       |-- W1.1 extension principle in vacuum .................. OPEN, N
    |       `-- W1.2 instability at every singular TIP .............. OPEN, N (smooth data)
    `-- W2 "W1 implies completeness"
        |-- W2.1 continuation of null infinity at finite time ....... OPEN, K
        `-- W2.2 no horizon with finite Bondi time .................. OPEN, N (follows from S1)
```

#### 3.2.1 Precise statements
1. **W1.0.** Let d be smooth asymptotically flat vacuum data. Let P be a TIP with trace closure K compact, and let U be open with K in U. Then there are d_n tending to d in the weighted smooth topology such that either D(U) contains a closed trapped surface for d_n, or an open neighborhood of d_n has no TIP with trace closure in U.
2. **W1.1.** Let P be a compact-trace TIP that contains no closed trapped surface near its tip. Suppose that all geometric quantities on the boundary N of P are bounded in scale-invariant norms, and that the accumulated blueshift along the generators of N is finite. Then P is the past of a point of the development.
3. **W1.2.** Let P be a compact-trace TIP that is not the past of a point of the development. Then the conclusion of W1.0 holds at P.
4. **W2.1.** Suppose the outgoing cones C_u, u < u_*, reach null infinity, and their limit C_{u_*} contains a complete outgoing cone in M that starts at a compact sphere in M. Then null infinity extends to retarded times u_* + eta, eta > 0.
5. **W2.2.** In a development of asymptotically flat vacuum data, the boundary of the past of null infinity cannot contain a null hypersurface H in M such that the generators of H have noncompact-trace pasts and the outgoing cones that converge to H have bounded Bondi time.

#### 3.2.2 Status and evidence
1. W1.1. Available only in symmetry: An-Chen-He, arXiv:2610.20469 and 2612.33501 [FA], and An-Chen-Singh, 2610.20468 [FA]. Cicortas [RV]: "there is no published account" of the infinite-blueshift step even for the spherical scalar field before these claims. In vacuum the known criteria are not scale-invariant smallness statements on a cone. Klainerman-Rodnianski, 0801.1709 [FA], needs uniform bounds on k and grad log n. Wang, 1004.2938 [FA], needs an integral in time of the sup norms.
2. A warning for W1.1. LukICM Theorem 4.6 (Luk-Moschidis, "in progress") [RV]: for s in [2-delta, 2), H^s-small data can have H^s norm of size 1/eps at time O(1), "in any coordinate system". So an isotropic Sobolev norm at scaling cannot be expected to control the solution. The correct norm in W1.1 is itself unknown.
3. W1.2. The only known mechanism uses exterior perturbations that are rough at N. YSR Section 2.5 [RV]: "If the initial data ... lies in a more regular Hoelder space than the regularity of the background scalar field, then Singh showed that the blue-shift instability is not present". Zheng, arXiv:2605.16235 [RV in LIT.md], proves nonlinear stability in the threshold class for small k. Cicortas [RV]: "the question of weak cosmic censorship in a smoother topology remains open even in this setting."
4. A second mechanism exists for smooth data: a growing mode of a critical solution (Choptuik type). In vacuum there is no candidate for a universal critical solution. The review 2507.07636 [RV] on axisymmetric vacuum numerics: "This suggests that there is no universal threshold axisymmetric vacuum solution."
5. W2.1. Li-Zhu, arXiv:1406.0048 [FA]: local extension of null infinity for large data on a complete cone. The gap is a uniform estimate in the corner u to u_*, r to infinity.
6. Branch 1 avoids W1 and W2, but S1 contains the exclusion of naked singularities as a part. It is not easier.

#### 3.2.3 Does a route exist that avoids a classification of singular boundaries?
1. Branch 2 avoids it partly. It needs W1.0 at every compact-trace TIP, but not a description of the boundary.
2. A dichotomy theorem (Route 3) avoids it in form: "data that disperse or form a trapped surface are dense". Its known proofs in symmetry pass through W1.1 and W1.2. No other mechanism is known.

### 3.3 Strong form

```
S: generic data have no future C^0 cap W^{1,2}_loc extension
|-- S0 complete developments: Galloway-Ling-Sbierski ................ available [FA]
|-- exits with noncompact trace, attached to an i^+
|   |-- S1 final state for generic data ............................. OPEN, N
|   |   |-- S1.1 no concentration outside finitely many black holes . OPEN, N
|   |   |-- S1.2 zero-flux exteriors are Kerr ....................... OPEN, K in part
|   |   |-- S1.3 stability from a late hyperboloidal slab ........... OPEN, K
|   |   `-- S1.4 several black holes that separate .................. OPEN, N
|   |-- S2 final a = 0 and |a| = M are meagre
|   |   |-- S2.1 a = 0 .............................................. OPEN, K
|   |   `-- S2.2 |a| = M ............................................ OPEN, N
|   |-- S3 localized family 264 near i^+ ............................ OPEN, K
|   `-- S4 continuation along the regular part of CH^+ .............. OPEN, K
`-- S5 every other exit is generically impossible
    |-- S5.1 Cauchy horizons of naked singularities are absent ...... OPEN, N (W1 is the closest input)
    `-- S5.2 the remaining boundary is C^0 cap W^{1,2}-terminal ...... OPEN, N
```

#### 3.3.1 Precise statements
1. **S1.** For a residual set of data the development has complete null infinity, and one of two cases holds. (a) It is timelike complete and disperses. (b) There are finitely many black holes. Near each one the metric converges to Kerr(M_i,a_i), with low-order norms summable over unit time cells and with every fixed higher-order norm of size e^{o(t)}. The far region has the bounds of S3 (iii).
2. **S1.2.** Let (M,g) be a smooth vacuum exterior, defined for all retarded and advanced times, with bounded geometry, with zero news on null infinity, and with zero shear and zero expansion on a nondegenerate horizon. Then it is stationary, so it is Kerr. Without a horizon it is Minkowski.
3. **S1.3.** Hintz's theorem holds for data on a hyperboloidal late slice that ends at null infinity, with smallness only on that slice, and without the r^{-1-eps_0} condition relative to the final mass.
4. **S2.** The set of data that have a black hole with a_i = 0 or |a_i| = M_i in S1 is meagre.
5. **S3.** Fix one end. Let Late(d) mean: (i) near i^+ the development contains a wedge {u <= U, u + v >= 0} x S^2 with the bounds of H1 Proposition 2.2 for some rotating subextremal Kerr; (ii) the wedge is joined to the exterior as in H1 Section 6.1; (iii) in the exterior, first and second derivatives of the metric are bounded, tend to zero as r tends to infinity uniformly in time, have small integrated rate over the interval [(1-delta)T, T], and all fixed higher derivatives are e^{o(T)}; (iv) the rays launched by dv return to Sigma at |x| = (1 + o(1)) t_T. Then the following set is meagre: data with Late(d) and an extension with an exit through the wedge boundary {v = infinity, u < U}.
6. **S4.** Let u_1 be the supremum of values u for which CH^+ is a C^0 null boundary with nondegenerate spheres and e^{o(v)} bounds. Then the conclusion of S3 holds for all exits with u < u_1.
7. **S5.** For a residual set, each future exit of a C^0 cap W^{1,2}_loc extension is one of the exits in S3 and S4. So there is no exit through a compact-trace TIP, and none through the part of the boundary beyond u_1.

#### 3.3.2 Status and evidence
1. S1. Known only in symmetry, for trapped data (VdM Theorem on Einstein-Maxwell-scalar data) [RV]. No large-data vacuum result exists. VdM [RV]: "Understanding spacetimes with multiple black-hole is thus a necessary preliminary step prior to a full proof of Strong Cosmic Censorship."
2. S1.2. Inputs: Alexakis-Schlue, 1504.04592 [FA] (time-periodic implies stationary near infinity); Alexakis, 2612.32747 [FA] (uniqueness of stationary black holes with rotating nondegenerate horizons, without analyticity, claimed this month). Gap: the step from zero flux to stationarity.
3. S2.1. DHRT, 2104.08222 [FA; restated in VdM]: a codimension-three set near Schwarzschild. With S1.3 at a = 0 this gives density of rotating final states, if a small perturbation can change the final a from zero. I expect a finite-dimensional submersion argument [DM].
4. S2.2. DafExt Conjectures 6.1 and 6.2 are open. DafExt Section 6.4 [RV] allows the case that extremal or naked data fill "a chaotic region" with "a (possibly disconnected) set M_naked of open interior". So S2.2 is not only technical.
5. S3. Section 2.3.2 lists what is general. Not proved anywhere. Conditional results by a different method: Gurriaran, and Luk-Sbierski (Lipschitz only, radiation lower bounds needed).
6. S4. Luk, arXiv:1311.4970 [RV of the theorem and the following remark]: existence up to a weak null boundary with one small characteristic length. The remark says that only one length must be small, and omits the proof. DL is limited to u < u_f. Family 264 treats all u, but only for small data.
7. S5.1. VdM Section 5.2 [RV]: "there is no such mechanism for Cauchy horizons CH_Gamma emanating of Gamma and therefore, no hope for CH_Gamma to be singular. That is why, should Strong Cosmic Censorship be true, it must be that CH_Gamma = empty for generic solutions."
8. S5.2. LukICM Section 2.1 [RV]: oscillatory spacelike singularities: "its relevance in the spatially nonhomogeneous setting remains unclear". DL [RV]: "it would be interesting simply to exhibit a single open set in the moduli space of initial data for the vacuum equations whose maximal Cauchy development is bounded at least in part by a piece of 'singularity' which can indeed naturally be thought of as spacelike." The only vacuum C^0-inextendibility proofs for a spacelike singularity that I know concern exact Schwarzschild (Sbierski, 1711.11380 [FA]).

#### 3.3.3 The hardest points for "beyond near Kerr"
1. **Late-time statement.** Family 264 plus a late slice is not sufficient, because of the mass obstruction in Section 2.3.3. S3 is the correct form.
2. **Nonrotating and extremal limits.** They are excluded from the theorems and must be shown to be nongeneric (S2). VdM [RV]: it is "reasonable to conjecture" that such data are non-generic.
3. **One end or two ends.** The packet of H1 enters from one selected end, and "The unselected end uses the unchanged exterior" [RV, Section 6.1]. So the near-i^+ part transfers to one end [DM]. The global part does not. With one end, VdM's Theorem on breakdown [RV] in spherical symmetry shows that a weakly singular CH^+ cannot be the whole boundary. So S5.2 is unavoidable for collapse. In the two-ended class of family 264 it is absent.
4. **Spacelike parts.** VdM [RV]: a resolution without spherical symmetry "requires a comprehensive quantitative understanding of the coexistence of weak and strong singularities". A Baire test could avoid the description if there were an instability at such exits. No instability is known there.
5. **Genericity.** The tests E(O,B) are countable and defined for every datum. So Baire genericity extends to all data at no cost. The missing input is a packet, not the category argument [DM].

### 3.4 Minimal set of open leaves

| Leaf | Needed for | Status |
|---|---|---|
| W1.1 vacuum extension principle | weak, branch 2 | N |
| W1.2 instability at every singular TIP, smooth topology | weak, branch 2; closest input to S5.1 | N |
| W2.2 no horizon with finite Bondi time | weak, branch 2 | N |
| W2.1 continuation of null infinity | weak, branch 2 | K |
| S1 final state (S1.1 and S1.4 are the hard parts) | strong; also sufficient for weak | N |
| S2.2 extremal final states are meagre | strong | N |
| S5 remaining boundary, S5.1 and S5.2 | strong | N |
| S2.1, S3, S4, S1.3 | strong | K |
| S1.2 zero-flux rigidity | strong, weak | K in part |

1. Smallest set for both forms: S1, S2, S3, S4, S5. The weak form then follows from S1.
2. Smallest set for the weak form only: W1.1, W1.2, W2.1, W2.2; or S1 alone.
3. Four groups have no known strategy anywhere in the sources that I read: smooth-topology instability with its extension principle (W1), large-data final state (S1.1, S1.4), extremal exclusion (S2.2), and the deep interior boundary (S5). W2.2 is a fifth if S1 is not used.

## 4. Routes

Bottleneck codes: T = a long technical proof of the 2026 type can be sufficient. I = a new idea is necessary.

### 4.1 Route 1 (strong form): final state, localized family 264, exponent, remaining boundary

| Step | Lemma | Closest theorem | Gap | Tools | Code |
|---|---|---|---|---|---|
| 1 | S3, localized family 264 | H1 Theorem 1.2; C2 Props. 6.4, 9.6; H1 Section 6 | Replace p_10 smallness by late-time bounds; add a strong early radiation zone; one end; local exit classification | H1 Sections 3, 7 unchanged; Hintz's decay classes; DL | T |
| 2 | Exponent s > 1 | VERIFY.md 3.6 | None beyond step 1 | L^s averaging lemma | T, done conditionally |
| 3 | S4, continuation along CH^+ | Luk 1311.4970 and its remark; DL | Data for the local theorem taken from a singular CH^+ with only e^{o(v)} high norms; large u-length | Renormalized double-null estimates | T |
| 4 | S1.3, stability from a hyperboloidal slab | Hintz Theorem 13.1; C2 Prop. 6.4 | Data without a fixed ADM mass at infinity | Hyperboloidal foliation; the b-calculus of Hintz | T |
| 5 | S2.1, a = 0 is meagre | DHRT; step 4 | The derivative of the map from data to final spin is onto | Linearized final-parameter functional, gluing | T |
| 6 | S1.2, zero-flux rigidity | Alexakis 2612.32747; Alexakis-Schlue | From zero flux to stationarity | Carleman estimates, Killing extension from a horizon | T and I |
| 7 | S1.1 and S1.4 | None | Bounded geometry of the exterior for generic large data; many-body dynamics | None known | I |
| 8 | S2.2, extremal is meagre | Angelopoulos-Kehle-Unger type results in symmetry [UV]; DafExt Conjecture 6.1 | Codimension-one stability of extremal Kerr with azimuthal instabilities | None sufficient | I |
| 9 | S5 | Christodoulou in symmetry; VdM in symmetry | No instability at compact-trace exits; no vacuum theory of generic spacelike singularities | None known | I |

#### 4.1.1 First lemma that is open and attackable now: S3
1. Statement: Section 3.3.1, item 5.
2. Why it is attackable. The packet meets the strong early region only in the far zone. The data correction vanishes inside |x - x_*| < (1-2 beta) t_T, and the perturbation reaches bounded radii only at times near T. So the early strong-field region is not perturbed [DM, from H1 (4.7) and (4.12)].
3. First test case. Take the one-ended Kehle-Unger collapse data, exactly Kerr outside for v >= v_0, with the higher regularity noted in arXiv:2402.10190. The wedge and the late exterior are then exact Kerr with 0 < |a| <= a_0 M. Conditions (i) to (iii) are explicit.
4. First step. Write the list of all exterior facts that H1 Propositions 4.1, 5.1, 6.1, 6.2, and 6.3 import from C1 and C2. Mark each fact as late-time or global. Section 2.3.2 is the first version of this list.
5. Second step. Prove the local exit statement: a timelike curve that exits at {v = infinity, u < U} has a positive-measure family of geodesics that stay in the wedge from its entry to v = infinity.
6. Known risk. The rate estimate in H1 (4.11)-(4.12) uses that far metric derivatives tend to zero. In a strong radiation zone the first derivatives are O(1/r) at r ~ T, so the integrated rate over a time T is O(1), not o(T). That is sufficient, but the higher-order hierarchy must be checked [DM].
7. Value. It gives the first theorem of the form "every black hole that settles to a rotating subextremal Kerr has, generically, no Christodoulou extension near i^+". It has no smallness of data and no radiation lower bound. It reduces the noncompact-trace part of the strong form to S1, S2, and S4.

### 4.2 Route 2 (weak form): generic instability of naked singularities

| Step | Lemma | Closest theorem | Gap | Tools | Code |
|---|---|---|---|---|---|
| 1 | Baire assembly | Section 2.5.1 | None [DM; needs a second reader] | Cauchy stability | done |
| 2 | W1.1a: rigidity of self-similar vacuum interiors with finite blueshift | An-Chen-He (symmetry); YSR Section 4 | No vacuum statement found | Elliptic theory on the quotient by the homothety | T and I |
| 3 | W1.1 in full | same | Compactness: blow-up limits exist and are self-similar. No monotone quantity in vacuum is known | None sufficient | I |
| 4 | W1.2 in a rough class | An 2401.02003; Li-Liu 1710.02422; Zhou 24355964 | General singular cone, not a given self-similar background | Short pulse, anisotropic MOTS | T |
| 5 | W1.2 for smooth data | None | The blueshift is not active for smooth perturbations | None known | I |
| 6 | W2.1 | Li-Zhu 1406.0048 | Uniformity as u tends to u_* | Weighted energy near null infinity | T |
| 7 | W2.2 | Dafermos gr-qc/0403032 | No substitute for the area-radius monotonicity | None known | I |

#### 4.2.1 First lemma that is open and attackable now: W1.1a
1. Statement. Let (M,g) be the interior I^-(e) of a point-like singular boundary point e, with g vacuum and smooth, including at the axis. Let K be a homothetic field, L_K g = 2g. Let N, the past cone of e, be a smooth null hypersurface with spherical sections across which g is smooth, and let K be tangent to the null generators of N. Then g is flat.
2. Meaning. K tangent to the generators is the untwisted case, kappa = 0. The vacuum naked singularities of Rodnianski and Shlapentokh-Rothman have a homothety that is not tangent to the generators [RV in the review 2507.07636]. So the lemma says that a finite-blueshift, self-similar, regular interior is trivial.
3. Novelty: I found no such statement. My search was short [UV].
4. Test on the linear problem [DM]. Self-similar linearized Weyl fields are homogeneous of degree -2. A solution that is smooth at the center and across N, for a hyperbolic equation in Minkowski space, is expected to be polynomial, so its degree is nonnegative. So no nonzero field of degree -2 is expected.
5. First computation. Solve the radial ODE for homogeneous linearized vacuum fields for each l >= 2. Record the exponents at N and the regularity class in which a nonzero solution first appears. This gives the exact regularity hypothesis for the nonlinear lemma.
6. First proof step. Write the vacuum equations on the quotient by K, which is a 3-ball. The equations are elliptic where K is timelike and degenerate at N. Look for a divergence identity with a sign.
7. Limit. The lemma removes one class of blow-up limits. It does not give W1.1, because limits need not be self-similar.

#### 4.2.2 Statement about the function class
In a rough class, steps 4, 6, and 7 are the content. In the smooth class, step 5 has no candidate mechanism. A theorem in a rough class would be a formulation of the weak conjecture that parts of the field accept in symmetry, but Zheng's and Singh's results show that the answer can change with the class.

### 4.3 Route 3 (both forms): large-data dichotomy and the final state

#### 4.3.1 Statement and what is known
1. Dichotomy. Let D be the data that disperse and T the data whose development contains a trapped surface. Claim: D union T is dense. T is open by Cauchy stability. D is open among developments that approach Minkowski sufficiently fast: Luk-Oh, arXiv:2108.13379 [FA].
2. The dichotomy does not give the weak form. It also needs "a trapped surface implies complete null infinity" for generic data in T, and it does not exclude a second, naked, singularity in T.
3. Known toward it in vacuum: small data disperse; open sets of trapped data exist; large dispersive open sets exist (for the scalar field system by item 1). I found no result about arbitrary data.
4. Threshold data must be allowed: extremal Kerr is conjectured to be a threshold solution (Kehle-Unger Conjecture on extremal critical collapse in vacuum [RV]).

#### 4.3.2 Steps
| Step | Lemma | Closest theorem | Gap | Tools | Code |
|---|---|---|---|---|---|
| 1 | S1.2 without a horizon: zero news for all retarded times implies Minkowski | Alexakis-Schlue | Uses periodicity in place of zero flux on one null infinity only | Carleman estimates from infinity; radiation-field uniqueness | T |
| 2 | S1.2 with a horizon: zero flux on H^+ and I^+ implies Kerr | Alexakis 2612.32747 | Stationarity | Killing extension from a shear-free horizon | T and I |
| 3 | Bounded exterior geometry implies that late-time limits have zero flux | Bondi mass loss; area monotonicity | Compactness modulo translations and boosts | Cheeger-Gromov type limits | T |
| 4 | Steps 2 and 3 plus S1.3 imply convergence to one Kerr | Hintz | S1.3 | | T |
| 5 | Bounded exterior geometry for generic data | None | This is a global regularity statement for a supercritical equation | None known | I |
| 6 | Several black holes | None | Many-body dynamics for all time | None known | I |

#### 4.3.3 First lemma that is open and attackable now: step 1
1. Statement. Let (M,g) be a smooth, geodesically complete vacuum spacetime, asymptotically flat at null infinity for all retarded times, with uniformly bounded geometry and with zero news on future null infinity. Suppose the Bondi mass is constant and the curvature has the peeling rates of Christodoulou-Klainerman. Then (M,g) is Minkowski.
2. First step. Prove the linear version on Minkowski in exactly this function class, with no assumption at past null infinity. Decide if bounded geometry excludes incoming radiation that never leaves. Then use the Carleman estimate of Alexakis-Schlue-Shao near infinity.
3. Value. Steps 1 to 4 give the conditional theorem "a single black hole with bounded exterior geometry converges to Kerr". This replaces S1 for one black hole by a boundedness statement. That is a real shortening of the graph.

### 4.4 Route 4: a counterexample

#### 4.4.1 Weak form
| Mechanism | Evidence | Plausibility for an open set of smooth vacuum data (my judgment) |
|---|---|---|
| Stable smooth naked singularity | The known vacuum examples are C^{1,s} at the cone [RV, 2204.09891]. YSR open question 2: smooth or even C^2 data are not known to give naked singularities | Below 5 percent |
| Naked singularities near extremal Kerr | DafExt Section 6.4 [RV], scenario (ii): "it would in particular falsify weak cosmic censorship" | Below 5 percent. It is the only smooth 3+1 vacuum scenario that an expert describes in print |
| Stability in a threshold Hoelder class | Zheng and Singh-Zheng for the scalar field; the vacuum analogue is open | 30 to 60 percent for a true theorem, but it does not close the entry |
| Higher dimensions, or Lambda not zero | Numerics; claims in LIT.md Section 5 | Not relevant for this entry |

#### 4.4.2 Strong form
1. Near rotating subextremal Kerr, family 264 excludes a counterexample.
2. A counterexample needs an open set with exits through a compact-trace TIP or through the deep boundary. That requires stable naked singularities or a stable regular Cauchy horizon away from i^+. I estimate below 3 percent.

#### 4.4.3 First lemma that is open and attackable now
1. Statement. For small kappa, the linearized vacuum equations on the interior of a Rodnianski-Shlapentokh-Rothman solution have no mode that grows faster than the self-similar rate in the threshold Hoelder class, except gauge modes and parameter modes.
2. This is YSR open question 1 [RV]. First step: write the linearized self-similar system in the gauge of 2204.09891 and count the modes numerically for one explicit seed.
3. A positive answer suggests failure of the weak form in that class. A growing mode gives new input for W1.2.

### 4.5 Route 5 (strong form): exits with noncompact trace without the final state

#### 4.5.1 Idea [DM]
1. H1 uses Kerr only to obtain rays with a blueshift B_n that tends to infinity and geometry constants of size B_n^{o(1)}.
2. Let c(1) be an exit with noncompact trace, and let p_n tend to c(1) from inside. Past null geodesics from p_n then reach Sigma at points x_n that leave every compact set.
3. If the null generator that ends at c(1) has finite affine length to the past in the extension, the ratio of frequencies between x_n and p_n is expected to tend to infinity. In exact Kerr the ratio is exponential in time. For an extremal horizon it is polynomial.
4. So S1 can be replaced, for this part of the boundary only, by a weaker statement.

#### 4.5.2 Lemmas
| Step | Lemma | Status | Code |
|---|---|---|---|
| 1 | **Tame exit lemma.** Suppose a datum d has a C^2 extension with an open family of geodesic exits. Suppose there are rays from points p_n near these exits to Sigma with blueshift B_n to infinity, with \|x_n\| = B_n^{o(1)}, and with all fixed derivative norms of the geometry in a normalized frame along a tube around the ray bounded by B_n^{o(1)}. Then d is not an interior point of the closure of any curvature test set of C2, Section 2 | OPEN, attackable | T |
| 2 | The same for W^{1,s}, with the double-null comparison replaced by a comparison on the ray tube | OPEN | T and I |
| 3 | Every extendible datum is a limit of data with a tame exit, or of inextendible data | OPEN, no strategy | I |
| 4 | S5 | OPEN, no strategy | I |

#### 4.5.3 First step and warning
1. First step: prove step 1 for the linearized vacuum equation, with one Gaussian beam of frequency B_n^zeta. The curvature signal is A B_n^2 lambda^2, and each seminorm p_m costs A times a power of lambda and |x_n|. The choice A = B_n^{-2+c} satisfies both conditions if zeta is small.
2. Warning: extremal exits are not tame, because |x_n| is a power of B_n. Exits that are not tame are not covered. Step 3 can be as hard as the final state conjecture. I have not tested this route against a known example other than Kerr.

## 5. Ranking

### 5.1 Order by expected progress toward the full statements per unit of work [judgment]
| Rank | Route | First lemma | Reason |
|---|---|---|---|
| 1 | Route 1 | S3, localized family 264 | Highest probability of success. Most parts exist. It converts a small-data theorem into a statement about all black holes that settle to rotating Kerr. It is also the campaign candidate in LIT.md 7.4, with a precise target |
| 2 | Route 3 | Zero-flux rigidity without a horizon | Serves both conjectures. Steps 1 to 4 replace convergence by boundedness |
| 3 | Route 5 | Tame exit lemma, C^2, linear step first | Cheap test. If step 1 holds, S1 is no longer the only entry to noncompact exits. Step 3 is uncertain |
| 4 | Route 2 | W1.1a, self-similar rigidity | Only route that attacks the weak form directly. Two later steps have no mechanism in the smooth class |
| 5 | Route 4 | Mode count on vacuum self-similar backgrounds | Low probability of closing the entry; useful data for Route 2 |

### 5.2 Leaves with no known strategy in the literature that I read
1. Instability of singular compact-trace TIPs for smooth data (W1.2), and the vacuum extension principle (W1.1).
2. Large-data control of the vacuum exterior, and many-black-hole dynamics (S1.1, S1.4).
3. Extremal final states are meagre (S2.2).
4. Generic structure or generic terminality of the deep interior boundary (S5).
5. Exclusion of a horizon with finite Bondi time without the final state (W2.2).

### 5.3 Plain assessment
1. No route closes either conjecture with known methods. Each route contains at least two steps with code I.
2. Technical proofs of the 2026 type can remove S3, S4, S1.3, S2.1, W2.1, and possibly S1.2. After that work, the leaves in Section 5.2 remain.
3. The most useful single theorem is S3. The most useful single idea would be a mechanism that destroys a compact-trace singularity by smooth perturbations, because it enters both conjectures.
4. Work that does not shorten a route: sharper exponents near Kerr, more matter models in symmetry, and Lipschitz forms conditional on tails.

## 6. Open-problem passages

Long passages are paraphrased. Text in quotation marks or block quotes is from the source, with citations, labels, figures, and TeX markup removed. Text from PDF files can have small extraction errors.

### 6.1 Van de Moortel, arXiv:2501.13180

#### 6.1.1 Stated problems

> Problem 1. In the context of generic gravitational collapse, is the terminal boundary of a black hole interior singular and, if so, how strong is the singularity?
>
> Problem 2. Show that for generic and smooth small perturbations of the Reissner-Nordstroem/Kerr initial data, the MGHD solving the Einstein equations is inextendible as a suitably regular Lorentzian manifold.

#### 6.1.2 Final part of "Summary and future directions"

Paraphrase: BKL dynamics for vacuum remains open. Strong censorship likely needs weak censorship (non-genericity of naked singularities) and the final state conjecture. Named future directions are multiple black holes, realistic fluids, and the massive scalar field.

The review states: "the final state conjecture needs to be resolved first."

#### 6.1.3 Extremal and Schwarzschildean final states

Paraphrase: Asymptotically extremal and asymptotically Schwarzschildean black holes are conjecturally non-generic. Spherical results give extendibility in the extremal case. In the vacuum Schwarzschildean case curvature blows up, but the causal nature of the singularity is open.

On the vacuum analog of the extremal extendibility result: "An analogous statement for asymptotically extremal solutions of the Einstein vacuum equations (without any symmetry assumptions) remains open."

#### 6.1.4 Final state and tails

Paraphrase: A proof must understand generic endstates, possibly with several black holes (final state conjecture). Luk and Oh conjectured a v^{-6} decay rate on dynamical horizons near sub-extremal Kerr, against v^{-7} on exact Kerr.

The review states: "Proving such asymptotic tails on a dynamical black hole will be a crucial step".

### 6.2 Luk, ICM 2022


#### 6.2.1 Conjecture 3.4 and one-ended collapse

> Conjecture 3.4. Generic small perturbations of two-ended Kerr data lead to a maximal Cauchy development where the global bifurcate Cauchy horizon is a weak null singularity.

Paraphrase of the discussion: the key is expected to be exterior convergence rates. In one-ended collapse, Theorem 3.3 applies near timelike infinity, but other interior regions are far from Kerr and are not perturbative.

#### 6.2.2 Extremal black holes

> Notice that this phenomenon, by itself, does not pose a threat to strong cosmic censorship, since asymptotically extremal black holes are only expected to arise from a nongeneric set of data!

#### 6.2.3 Problem 4.7 and Section 4.4

> Problem 4.7. Is it possible to dynamically form a trapped surface with localized initial data that are small in H^s for some s in [3/2, 2)?

Paraphrase of Section 4.4: Christodoulou's program links weak censorship to trapped surface formation, as in his spherical scalar-field proof. His vacuum trapped surface conjecture (Conjecture 4.8) asks for trapped surfaces near every compactly generated terminal past set, for generic data.

The source states: "At present, Conjecture 4.8 is far out of reach."

### 6.3 Shlapentokh-Rothman, Section 4.5

Paraphrase: Open questions are stability and instability of the Theorem 9 solutions, naked singularities from smooth or C^2 data, and existence and genericity of asymptotically flat naked singularities in higher dimensions.

The source asks: "Can one construct naked singularities arising from smooth, or even C 2 initial data?"

### 6.4 Dafermos, extremal black holes

#### 6.4.1 Conjectures 6.1 and 6.2

Paraphrase: Conjecture 6.1 states that vacuum data on a codimension-1 set near extremal Kerr evolve to extremal Kerr, with horizon hair generically. Conjecture 6.2 states that this hypersurface separates subextremal black hole formation from non-collapse.

#### 6.4.2 Section 6.4, "What if Conjectures 6.1 and 6.2 are not true?"

Paraphrase: The conjectures assume weak linear instabilities and a good nonlinear model. If they fail, naked singularities could form, either non-generically (weak censorship survives) or on an open set of data (weak censorship is false), possibly with chaotic structure in moduli space.

The source states that "we should already also entertain the possibility that Conjectures 6.1 and 6.2 may turn out to be false."

### 6.5 Kehle-Unger, arXiv:2402.10190, vacuum case

Paraphrase: Extremal critical collapse occurs in vacuum, shown by characteristic gluing for small a/M. Whether extremal Kerr can form is open. The limited data regularity can likely be removed with newer gluing results. Stability near extremal Kerr may be very complex.

The source states: "whether extremal Kerr black holes can form in gravitational collapse remains open."

### 6.6 Dafermos-Luk, spacelike singularities and one-ended data

Paraphrase: In one-ended collapse one can hope that part of the boundary is generically spacelike. This is open. Even one open set of vacuum data with a partly spacelike singular boundary is not known; Rodnianski-Speck give such a set with a scalar field.

The source states: "This remains an open problem!"

### 6.7 Kommemi, arXiv:1107.0949, conjectures that imply censorship in spherical symmetry
> Spherical Trapped Surface Conjecture. Among all the data admissible from Theorem [main], there exists a generic sub-class for which the maximal future development has either b_Gamma = i^+ or A nonempty and A has a limit point on b_Gamma (whence a fortiori CH_Gamma = empty).
>
> CH_{i^+} Curvature Blow-up Conjecture. Among all the data admissible from Theorem [main], there exists a generic sub-class for which if the maximal future development has Q^+ minus J^-(I^+) nonempty, then the curvature blows up along CH_{i^+}.

Kommemi also states: Sub-extremality, Non-vanishing Charge, Price's Law, Outermost Apparent Horizon, Continuous Extendibility, and Spacelike r=0 Singularity conjectures.

### 6.8 Not extracted
1. Christodoulou 1999 (C99). Not opened directly. Its statements are quoted through LukICM, Li-Liu, DL, VdM, and Dafermos-Rodnianski.
2. The Dafermos ICM 2014 survey and the Dafermos-Luk survey: not opened.

## 7. Not verified
1. The correctness of any cited proof. For family 264 I read introductions, H1 Sections 2, 4.2, 6.1, and 7.4, and C2 Sections 1, 6.5, and parts of 7 to 9.
2. The definition of complete null infinity in C99. I quote YSR, who says that his definition is "in the spirit of" it.
3. C99's argument that the trapped surface conjecture implies the weak form. The decomposition W2.1 and W2.2 is my sketch.
4. All [DM] items: Sections 1.1.2, 2.3.2, 2.3.3, 2.5.1, 2.5.2 item 5, 3.3.3, and 4.5, and the formulations of the leaves W1.0 to W2.2 and S1 to S5. The lemma in 2.5.1 and the mass argument in 2.3.3 have short proofs. The others are formulations or heuristics.
5. Novelty of the first lemmas. The search was short: arXiv API queries on titles and abstracts, and a few web searches. Several arXiv queries returned nothing because the author format was wrong, so relevant papers can be missing.
6. Statements marked [FA]: An-Chen-He, An-Chen-Singh, Zhou, Czimek, Alexakis, Alexakis-Schlue, Li-Zhu, Luk-Oh, Klainerman-Rodnianski, Wang, Galloway-Ling-Sbierski, and DHRT.
7. Public status of Dafermos-Luk parts II and III, and of the stability result for extremal Reissner-Nordstroem in symmetry.
8. Plausibility numbers in Section 4.4 and the ranking in Section 5 are judgments.
9. The tracker has no closing rule that I could find. Section 1.5 is my reading.
