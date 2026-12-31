# Referee report: continuous inextendibility for generic vacuum T^3 Gowdy data (Theorem 54)

30 December 2026. Source files read (read-only): `REPORT_5.md` section 2.1, `ROUND5_GOWDY.md`, `ROUND4_RIGIDITY.md` (48), `ROUND4_TIDAL.md` (49), `ROUND4_DIAMOND.md` (46), `ROUND5_SPIKE_NUM.md`, `ROUND5_SEARCH.md`.
Independent checks: `review_astra_gowdy/check.py`, output in `review_astra_gowdy/check.log`.

## 1. Verdict

1. I found no failing line. The proof holds as written, up to four small points of exposition (section 4).
2. The statement is conditional on the cited theorems of Ringström and of Galloway–Ling–Sbierski. I compared the statements used with the source texts. I did not re-prove them.
3. I found no paper, preprint, or repository that states this theorem. The search has limits, listed in section 5.
4. The source files omit two important prior works. The method overlaps strongly with one of them (Li, hexagon:2612.05769v1, Theorem 10.3). The novelty is the Gowdy conclusion, above all at true spikes. It is not the exclusion mechanism.
5. This review is one referee reading and a set of computer checks. It is not a formal proof and not peer review.

## 2. Step-by-step check

### 2.1 Definitions and the set of data

| Step | Result | Reason |
|---|---|---|
| Definition of extension | Holds as written | Smooth isometric embedding onto a proper open subset of a connected smooth manifold of the same dimension with a continuous nondegenerate Lorentzian metric. It agrees with GLS section 3, except that GLS also assume the extension is time-orientable. That difference is handled in 2.5. Hausdorff is used and must be understood as part of "manifold". |
| The set is Ringström's G_c | Holds as written | Definition 4 of the Annals paper: finitely many nondegenerate true and false spikes, 0 < v < 1 away from the true spikes, and P_tau tends to v away from the false spikes. |
| Openness | Holds as written | Proposition 3: G_{l,m,c} is open in S_{p,c} in the C^2 x C^1 topology on initial data. The relative smooth topology is finer, so the set is open there too. |
| Density | Holds as written | Theorem 2: "G and G_c are dense in S_p and S_{p,c} respectively with respect to the C^infinity-topology on initial data." |
| Difference from Corollary 1 | Holds as written | Corollary 1 uses a larger set G_{i,c}, open in C^1 x C^0. Theorem 54 uses G_c and says so. The two sets must not be interchanged. |
| Free constant in lambda | Holds as written | The equations contain only derivatives of lambda. The product with a line keeps openness and density. |

Remark, my own. The argument never uses nondegeneracy of a spike. It uses only q(theta_*) = 0 and low-velocity expansions for the transformed pair. It therefore applies to every solution whose velocity lies in (0,1) or (1,2) at every angle. By Proposition 4, that contains Ringström's larger set G_{i,c}. The theorem can be stated on G_{i,c}, with openness in C^1 x C^0. If P_tau tends to -v, apply the inversion first.

### 2.2 The rigidity criterion, section 48 (with 46.2 and 46.4)

| Step | Result | Reason |
|---|---|---|
| The arc reaches normal time delta inside the ball | Holds | Otherwise its tail stays in a compact subset of the image, which contradicts the missing endpoint. |
| (48.2): boosted metric within C delta^2 of Minkowski in C^3 | Holds | I re-derived the integral identity from the radial (Gauss) condition. Applied twice, it writes h - eta as a bilinear form in y∧W and y∧Z. Two factors l^2 ‖∧²B‖ and division by l^2 leave at most 4 delta^2. Each derivative costs at most 2 delta. Two derivatives are lost, so C^5 bounds give C^3. The constant does not depend on the boost. |
| Direct geodesic maximizes length in the small ball | Holds | Radial identity and first-null argument in the normal coordinates of the first endpoint. |
| d/(s l) tends to 1 | Holds | One inequality compares the arc with the radial geodesic in the normal chart. The other deforms the radial geodesic into the extension chart. The deformation stays there by an open-and-closed argument. |
| The rescaled flat diamond lifts into the development | Holds | Piecewise straight timelike chains deform from the axis. The parameter set is open, and it is closed because the lifts stay in radius 3 inside radius 4. The text does not assume in advance that the diamond lies in the development. |
| (48.3): equality of lengths | Holds | Lower bound: the lifted straight segment. Upper bound: deform it to the direct geodesic within the extension chart, then use concavity of the length integrand. |
| F(ta) = tF(a) | Holds | Equality in the reverse triangle inequality forces a single radial path. |
| Recovery of a linear Lorentz map | Holds | Homogeneity plus the limit t to 0 gives the Minkowski norm of F(b)-F(a). Polarization gives all pairings of ordered pairs. D independent rational anchor points, timelike before a small ball and mutually ordered, have an invertible Gram matrix. Pairings with them determine F on the ball. The local maps agree on overlaps because rational points are dense, and the diamond is connected. |
| G_* is flat on the diamond and its closure | Holds | The first-order expansion of the distance gives the metric on an open cone of vectors at a dense set of points. A quadratic form is fixed by its values there. |

### 2.3 The null case, section 49

The pointwise test does fail in special null directions. The proof avoids this failure correctly.

1. **Bounded boosts (b < 1).** Holds. Curvature zero at the vertex forces zero curvature of the limit at the center. Kasner with distinct exponents is not flat.
2. **Unbounded boosts (b = 1).** Holds. The map A fixes e_0, so the open central segment lies in the flat region. The central geodesic corresponds to the unboosted geodesic with initial velocity delta(e_0 + b_j n_j). The curvature contraction scales by exactly delta^2 with no loss from the boost. The limit gives R(L,E,L,E) = 0 along a null segment of fixed length.
3. **Kasner excludes this.** Holds. The electric matrix is diag(p_i(1-p_i))/T^2, and its eigenvalue differences are (p_i-p_j)p_k/T^2. For vacuum, vanishing on the null screen requires that D restricted to n-perp is a multiple of the identity. This leaves only isolated directions n. Each has exactly two nonzero components, on the lowest and highest axes. Along a null geodesic n is proportional to c_i T^{-p_i}, so the ratio of the two components changes with T.
4. A numerical minimization for v = 0.5 and v = 1.5 finds only the predicted directions.
5. The argument is local. It needs no causality, no time orientation of the whole extension, and no field equation there. It works after time reversal.

### 2.4 Construction of the charts from Ringström's asymptotics

| Step | Result | Reason |
|---|---|---|
| A past exit has t to 0 and \|theta - theta_*\| <= t | Holds | Closed slabs t in [eps, T] are compact. The base metric gives \|d theta/dt\| <= 1. |
| First-order system for X, Y, Z, W | Holds | Verified symbolically from (2) and (3). |
| Low-velocity points | Holds | Proposition 2, (9)–(12), gives all spatial C^k bounds with rate polynomial times e^{-alpha tau}. Rescaled derivatives gain powers of t_j. Time derivatives follow from the system. |
| False spikes | Holds | The inversion interchanges the two torus coordinates. The mixed coefficient and lambda do not change. |
| True spikes: U = e^A B = O(t^{1-a} + t^a) | Holds | q(theta_*) = 0 by Proposition 1 and the text before Definition 3. Hence q = O(t_j) on the rescaled rectangle, and e^A is of size t^{-a}. The correction term is of size e^{-A}. |
| Transformation formulas, velocity 1 + a | Holds | The identity for e^{P_1} dQ_1 is verified symbolically. Equation (15) interchanges the two weighted derivatives of Q, up to sign. |
| Convergence of lambda, P, and Q after rescaling | Holds | The o(L_j) error in lambda_j affects only s_j, b_j, and c_j, not the rescaled metric. |
| b_j and c_j tend to 0 | Holds | The logarithms are -(v-1)^2 L/4 and -(v+1)^2 L/4 up to o(L). This is where v = 1 must be excluded. |
| Embedded box despite periodicity and shear | Holds | First eta, then xi is recovered, for any size of Q_j b_j. |
| Uniform normal charts | Holds | Smooth convergence on a fixed box with nondegenerate center gives exponential maps that converge on a fixed ball. |
| Distinct exponents | Holds | Coincidences occur only at v = 0, 1, 3 or at negative v. On G_c the velocities lie in (0,1) or (1,2). |
| Velocities 1, 0, and at least 2 | Not applicable | They do not occur in G_c. The theorem says nothing about such solutions. "Exceptional" here means outside an open dense set, not of measure zero. |

**Independent curvature check at a true spike.** I used the exact local vacuum solution A = tau - log(2cosh(tau/2)), B = theta, with a = 1/2 and spike velocity 3/2. The Ricci tensor vanishes to about 60 digits. The scale-invariant Kretschmann values are:

| t | theta = 0 | theta = t | theta = sqrt(t) | theta = 0.05 |
|---|---|---|---|---|
| 10^-4 | 2.0521503 | 2.0492620 | -0.8792299 | 0.4490164 |
| 10^-8 | 2.0507814 | 2.0507811 | -0.8789063 | 0.4570305 |
| 10^-16 | 2.0507813 | 2.0507813 | -0.8789063 | 0.4570313 |

Kasner with v = 3/2 gives 2.0507813, and Kasner with v = 1/2 gives 0.4570313. The sequences that a causal curve can follow into the spike have the claimed limit. The sequence theta = sqrt(t) does not converge to either of these Kasner metrics, but no causal curve ending at the spike follows it.

### 2.5 Global conclusion

| Step | Result | Reason |
|---|---|---|
| Future direction | Holds | GLS Theorem 3.6: "Let (M, g) be a smooth (at least C^2) globally hyperbolic spacetime. Suppose (M_ext, g_ext) is a C^0-extension of (M, g). If (M, g) is future timelike geodesically complete, then ∂^+M = ∅." Ringström's remark after Corollary 1 states that every causal geodesic is future complete. |
| Extension not time-orientable | Holds | The time orientation of M lifts the embedding to the orientation double cover. The lifted exit point is still outside the lifted image. |
| Every proper extension has an exit | Holds | Standard chain of timelike segments; also GLS Lemma 3.2. |
| Global hyperbolicity of the areal region | Holds | Coordinate speeds are bounded on compact time slabs. |
| Maximality | Holds | The maximal development would be a smooth proper extension of the areal region, which has just been excluded. |

### 2.6 Cited inputs

1. Ringström, Annals 170 (2009): opened. Theorem 2, Propositions 1–4, Definitions 1–5, Corollary 1 and its remark, and equations (1)–(16) agree with their use.
2. GLS, arXiv:1704.00353v4: opened. Theorem 3.6 agrees.
3. hexagon:2612.08052v1, Theorem 1.6: opened. The description is correct. The proof of Theorem 54 does not depend on it.
4. **Not checked:** the original proofs behind Ringström's statements, namely global existence (Moncrief), future completeness (his reference [18]), and the asymptotics (his [17] and [21]). I checked only how the 2009 paper states them.

## 3. What the theorem is, and what it is not

**It is:** strong cosmic censorship in the C^0 sense, within a symmetry class. For an open dense set of smooth vacuum data of the unpolarized T^3 Gowdy form (1), the maximal globally hyperbolic development has no extension with a continuous metric, in either time direction. The extension may break the symmetry and need not solve any equation. Continuous inextendibility is stronger than Ringström's C^2 result on the same data.

**It is not:**
1. It is not a result for generic vacuum data. Ringström himself writes that symmetric data are "a nongeneric class in the full set of initial data".
2. It does not cover nonzero twist, other spatial topologies, matter, a cosmological constant, or asymptotically flat data.
3. It is not evidence for the C^0 form of the conjecture for black holes. That form is false near Kerr, conditional on exterior stability (Dafermos–Luk, arXiv:1710.01722).
4. It does not concern weak cosmic censorship.
5. It does not say that all Gowdy solutions are inextendible. Flat Kasner, v = 1, is a Gowdy solution and is extendible for suitable periods.
6. The genericity is topological, in the variables (P, Q, P_tau, Q_tau) at tau = 0, plus the constant. It is not a statement about the full space of physical data (metric, second fundamental form), nor about measure. Ringström sets some constants in the general T^3 Gowdy metric to zero and argues informally that nothing essential is lost.

## 4. Points to repair in the text

None affects validity.

1. State that the extension manifold is Hausdorff.
2. State that GLS assume a time-orientable extension, so the double-cover argument is necessary and not an alternative.
3. Cite future completeness to the remark after Corollary 1 and its source, not only to the list of theorems.
4. In the numerical table, add that theta = sqrt(t) does not give the Kasner limit used in the proof.
5. Add the citations in 5.1 and 5.2. This is the one substantive correction.

## 5. Prior work

### 5.1 Closest work, not cited in the files I read

**Yi-kun Li, "Prescribed BKL oscillations in vacuum spacetimes without local symmetries", hexagon:2612.05769v1, Theorem 10.3.** Opened.
- Statement: under any C^1 isometric embedding into a spacetime with continuous Lorentzian metric, no past inextendible causal curve of his Theorem A has an accumulation point at its singular end.
- The proof first isolates local hypotheses: an integrable coordinate speed bound, and one sequence of centers with smooth rescaled convergence to Kasner with distinct exponents.
- It compares time separations with flat ones in small diamonds. It obtains a vanishing tidal form along a possibly null geodesic, then uses the same interlacing argument and the same conserved-momentum argument as section 49.
- Differences: he uses four events and a second variation. Section 48 recovers a full Lorentz map and shows flatness of the limit on the whole diamond, with no speed hypothesis.
- He does not treat Gowdy data or genericity.
- The Hexagon manuscript that the source files do cite describes this theorem on its page 2, as reference [8].

**Chruściel–Klinger, "The annoying null boundaries", arXiv:1801.06037.** Opened.
- Theorem 1.2: under a globally expanding singularity, the boundary in every continuous past extension is null at all its differentiability points. Proposition 1.4 excludes compact boundaries.
- Section 6.2 applies this explicitly to generic T^3 Gowdy, using Ringström 2009.
- The authors write that they "suspect that null extensions cannot occur" but "have not been able to establish this in general".
- This is the best earlier C^0 result I found for Gowdy. Theorem 54 closes the remaining null case for G_c. It should be presented this way.

### 5.2 A shorter route away from true spikes (my observation)

hexagon:2612.08052v1, Theorem 1.6(1), appears to cover every label that is not a true spike.
- Use local coordinates (theta, x + q(theta) y, y), after the interchange of x and y at a false spike.
- The exponents are q = alpha_theta = (v^2-1)/4 < 0, (1-v)/2, and (1+v)/2. The rescaled off-diagonal coefficients then tend to zero.
- The condition alpha_i - q < 1 reduces to (v ± 1)^2 > 0.
- The authors do not state this application, and I checked it only at the level of leading terms.
- If it holds in full, the essentially new part of Theorem 54 is the finite set of true spikes and the global assembly.

### 5.3 Other works and what each proves

| Work | Result | Overlap |
|---|---|---|
| Ringström, Annals 170 (2009) | C^2 inextendibility on an open dense set | Same data, weaker conclusion |
| Cacciatori–Ursino, arXiv:2308.00080v4 | C^2 inextendibility of T^3 Gowdy if v differs from 1 on a dense set | Larger data class, weaker conclusion |
| Cacciatori–Ursino, arXiv:2612.31023 | C^2 inextendibility for a dense G_delta of S^3 Gowdy data | Different topology, C^2 |
| Yang-Cheng Li, Zenodo 10.5281/zenodo.25267147 (hexagon:2612.02729) | No continuous extension with W^{1,4}_loc coefficients, T^2 symmetry with nonzero twist | Excludes the Gowdy case |
| Yang-Cheng Li, Zenodo 10.5281/zenodo.25266569 (hexagon:2612.02703) | C^2 inextendibility, nonzero twist | Excludes the Gowdy case |
| Zhao, hexagon:2612.04802; Zhao, arXiv:2612.34109 | Infinite Bianchi II transitions with twist; finite bounce counts in Gowdy | No C^0 inextendibility statement found |
| Miethke, arXiv:2408.05257 | C^0 inextendibility of exact Kasner with a negative exponent | Homogeneous only |
| hexagon:2612.08052v1 | C^0 obstruction for inhomogeneous Kasner-like collars; one polarized Gowdy example | No spikes, no generic statement |
| Gunara, arXiv:2607.14741v2 | C^0 obstruction for warped and some diagonal metrics | No Gowdy statement |
| Le, arXiv:2507.23097 | Volume–distance criterion under causality conditions on the extension | No Gowdy statement |
| GLS, arXiv:1704.00353; Minguzzi–Suhr, arXiv:1903.00842 | Timelike completeness implies C^0 inextendibility | Future direction only (Minguzzi–Suhr read only through a search extract) |

### 5.4 Channels and limits

- Searched: arXiv listings by keyword; Semantic Scholar citations of Ringström 2009, Sbierski 1507.00601, and GLS; Zenodo; GitHub repositories and code; Hexagon catalog; Physics Commons (three field pages and its discoveries page); Crossref; general web search.
- The Hexagon catalog returns one work for "Gowdy" and five for "inextendibility". None states the theorem.
- Physics Commons lists strong censorship with square-integrable connection for generic isolated vacuum spacetimes as open. That is a different question.
- Limits: the Physics Commons problem search needs its interactive site, and I did not use it. MathSciNet and zbMATH were not searched. The OpenAlex query returned nothing usable.
- Conclusion: no statement of the theorem was found. This is not proof of priority.
