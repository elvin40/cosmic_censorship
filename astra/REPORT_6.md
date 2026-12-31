# 1.0 Sixth round. Vacuum exteriors, central concentration and two tests of strong censorship

30 December 2026

**PROVED under the cited inputs.** The largest result is [65](ROUND6_TOPOLOGY.md). It gives complete future null infinity at **every end**, trapped surfaces and future null incompleteness for a relatively open class of nonsymmetric vacuum data. It works on $\mathbb R^3$ and on any closed connected orientable three-manifold admitting positive scalar curvature with any positive finite number of punctures. The data are exactly Schwarzschild sufficiently far out on each end. This restriction matters.

**PROVED.** For smooth massless Einstein–Vlasov, [61](ROUND6_CONCENTRATION.md) identifies an exact obstruction to (59.2) in terms of compactness alone. [60](ROUND6_VACUUM.md) gives a counterexample to unrestricted stability of inextendibility at a vacuum Kasner background. [63](ROUND6_FOURTH.md) proves an open two-sided continuous inextendibility result for charged cosmologies with spherical symmetry. Neither general conjecture is settled.

Labels cover subsequent statements and proofs in their blocks. PROVED means a written proof that passed an adversarial check in this session, retaining the external inputs as stated. CITED indicates external material. Each linked proof records the relevant numbered statements or equations, and whether they were opened. I have not independently proved the external stability theorems. No peer review or priority claim is implied.

## 2.0 Smooth weak censorship and the missing inequality

**PROVED.** Work in $3+1$ spherical massless Einstein–Vlasov, $\Lambda=0$, with one regular center, one asymptotically flat end and $2m<r$ initially. Use smooth nonnegative rotation-invariant distributions in a fixed compact Cartesian phase window away from zero momentum, with the relative smooth topology of [58](ROUND5_PHOTONS.md). All directions and particles through the center are allowed. Let $T_*$ be the maximal regular polar lifespan in time normalized at infinity.

Failure of [(59.2)](ROUND5_INTEGRAL.md) is equivalent to the following precise scenario. There is one nonempty relatively open set and one finite integer deadline $n$ such that **for every datum in the set and every $R>0$** there is a regular point before $\min(n,T_*)$ with
\[
                     0<r<R,\qquad 2m(t,r)/r>3/28.
\]
The times and radii may depend on the datum. In particular a finite polar breakdown requires $\limsup_{t\uparrow T_*,r\downarrow0}2m/r\ge3/28$. A single compact shell on a fixed scale does not meet the obstruction. Neither does a divergent integral assembled solely from uniformly low compactness scales. The numerical value is sufficient, with no sharpness claim.

**PROVED.** The main estimate controls the signed radial connection curl by a positive integral of enclosed mass. An exterior cutoff bounds the connection primitive away from the center even without a uniform exterior compactness gap. Subtracting this primitive from particle rapidity and adding a linear function of time gives a strictly increasing quantity in the small-compactness regime. Its intermediate values are crossed only once. In both tails the particle moves radially at a definite fraction of the local speed of light. Splitting at radius proportional to $P^{-2}$, for the running maximum momentum $P$, gives $\log P\le C+0.986754\log P$ for $P$ above the initial bound. Approximation in Cartesian phase space covers exactly radial trajectories. The proof is in [61.1–2](ROUND6_CONCENTRATION.md).

**CONJECTURE.** The scenario above cannot hold on an open set. Excluding it would prove (59.2), hence residual global polar existence and complete future null infinity by 59.3. I have not excluded it. Conversely, failure of this stronger polar program would not itself refute weak censorship.

**HEURISTIC.** I first looked for a rigidity argument at a self-similar past light cone. The metric only sees momentum moments. Failure of exact scaling for the particle distribution need not exclude a scaling limit of these moments. I could not justify that step. The compactness argument bypasses any assumption about limiting profiles.

## 3.0 Vacuum strong censorship in four dimensions

**PROVED under cited inputs.** On $T^3$ take Kasner exponents $(2,-1,2)/3$. Every unrestricted smooth vacuum constraint neighborhood of the indicated initial slice contains data with no global spacetime Killing field whose maximal globally hyperbolic development admits a **smooth vacuum extension** through the contracting end. A curvature invariant diverges elsewhere at that same end. There are also backgrounds without a global Killing field around which the obstruction persists. Reverse time for the future version.

**PROVED.** [60](ROUND6_VACUUM.md) solves the constraints algebraically with disjoint localized twists. In one patch the evolution has a factor proportional to $t^4+b$ instead of $t^4$. For every positive $b$ the new regime near zero produces a local analytic null horizon with closed generators. An unbounded winding number rules out any competing limit inside the globally hyperbolic development, permitting a Hausdorff extension of the entire development. Two other twists with distinct fibre directions kill all global infinitesimal symmetries. Local symmetries remain essential here.

**HEURISTIC.** A proof of stability for every member of a neighborhood at this resonance is impossible. Generic inextendibility is still possible there. The argument does not provide nearby extendible examples for every distinct Kasner triple. Six follow-up searches explored further transitions without a completed construction.

## 4.0 Asymptotically flat weak censorship with gravitational degrees of freedom

**CITED, opened.** The main input is [Klainerman and Szeftel, Main Theorem version 2, §3.4.3](https://arxiv.org/pdf/2104.11857), at zero background angular momentum, with Definitions 3.4.2, 3.4.4 and 3.4.5. We use their exterior initial-layer statement and notion of completeness. The remaining inputs include [Anderson, Corvino and Pasqualotto, Theorem 1.1 and Proposition 2.1](https://arxiv.org/pdf/2301.08238) and the outer trapped incompleteness result identified in 62.1.

**PROVED under these inputs.** [62.1–2](ROUND6_EXTERIOR.md) gives a criterion on spacelike data. In each designated chart require a collar close to the time-symmetric Schwarzschild bridge and an exact Schwarzschild end of nearby mass for isotropic radius at least 32. Use the relative smooth compact-open topology subject to this end condition. The initial layer has an exact outgoing region and a compact ingoing region close by finite-time Cauchy stability. The proof checks the past dependence margin in Kruskal coordinates, the two null frames, and their transition. It uses the stability theorem for the exterior generated by an open end of the slice. The domain identification in 62.1 puts the complete exteriors in one maximal development. The inner cutoff of the stability theorem is spacelike. Strict trapped cuts persist. An outer trapped sphere separating off a noncompact end already on the initial slice implies future null geodesic incompleteness.

**PROVED.** Three constructions realize the criterion.

1. [62.3–4](ROUND6_EXTERIOR.md) starts with a regular polygon of poles on the round three-sphere. For all sufficiently large numbers of poles the rescaled end collars are disjoint and simultaneously close to the bridge. Displacing the poles breaks spatial symmetry.
2. [64](ROUND6_LENS.md) uses a cyclic orbit to get one end on punctured lens spaces of large group order. The evolution theorem applies downstairs. There is no quotient symmetry requirement on nearby data.
3. [65](ROUND6_TOPOLOGY.md) removes the large-number restriction and reaches arbitrary positive scalar curvature topology as specified above. Keep flat balls about all punctures and move a conformal Laplacian to its first zero. The Green weights are reciprocal ground-state values. One overall scale then normalizes all ends at once. On each exterior insert a nonspherical scalar-flat annulus, matching the inner mass by dilation. The annulus admits no spatial Killing field and has simple electric curvature spectrum at a point. A gravitational perturbation on the finite exterior need not preserve any matching region. No smallness is imposed on the intervening compact core beyond the constraints and the specified collars.

**HEURISTIC.** The greatest external dependence is the interpretation of the Kerr stability result for its exterior data layer, as detailed in 62.2. The theorem here gives a relative open set with exact far tails. It leaves arbitrary asymptotic falloff and black-hole formation from initially untrapped data open. A trapped surface and future null incompleteness do not classify the singular boundary.

## 5.0 Independent global attack

**PROVED under cited inputs.** [63](ROUND6_FOURTH.md) treats $S^1\times S^2$ Einstein–Maxwell with neutral massless scalar, $\Lambda=0$. Every homogeneous Kantowski–Sachs datum with nonzero normal scalar derivative has a neighborhood in the **full smooth spherical constraint space** on which the maximal development admits no continuous Lorentzian extension in either time direction. Both fluxes can vary, including across zero charge. The extension need not respect the symmetry. We use smooth isometric open embeddings into connected manifolds of equal dimension with continuous nondegenerate Lorentzian metric.

**CITED, opened.** [Li, Theorem 3.1, Lemma 5.5 and §7.1](https://arxiv.org/pdf/2408.12434) supply the singular evolution estimates. **PROVED.** The exact homogeneous orbit enters the strict stability tests separately at both ends. A conformal cylinder evolution transports these conditions to nearby spacelike data through the middle, even when the area radius turns around. Rescaled boxes and the scalar kinetic lower bound give the continuous extension obstruction of [46](ROUND4_DIAMOND.md). This avoids any demand that the final Kasner velocities be continuous in the charge. There is no uniform neighborhood as scalar velocity tends to zero asserted here.

## 6.0 Checks and next attack

**NUMERICAL.** [66](ROUND6_NUM.md) records the checks and links the script and saved results. For 131072 poles the relative axial error in the conformal factor at isotropic radius 0.65 was about 0.000256. These formula tests do not provide a numerical stability radius.

**Review record.** Independent attacks proceeded in parallel. Section 60 was checked for the constraints, domain size, horizon and global Killing argument. An independent reviewer checked 61 including the log coefficient and radial limits. Two readings checked 62, leading to explicit distinctions between the null boundaries and foliation buffers. Section 63 was checked against the homogeneous equations, charge terms and Li's estimates. A separate reviewer checked 64. Two reviewers checked 65 including elliptic coercivity, simultaneous normalization and both gluing scales.

**Search record.** [79 keyword queries](ROUND6_SEARCH.md) excluding opens and in-document finds. The counts were 28 in the main effort, 17 on vacuum stability, 20 on exteriors and 14 on charged cosmology. Searches included arXiv, GitHub, Zenodo, Hexagon, Physics Commons and alphaXiv. No inference of novelty from absence of search hits. The new files are well below 100 MB.

**HEURISTIC. Single next step.** Attack the persistence in 61 by tracking the initial phase volume of particles that feed successive spheres with $2m/r>3/28$. To exclude an open ball one must show that a single smooth perturbation prevents arbitrarily small such spheres through the whole deadline, or obtain an incompatible lower bound on the required phase volume. An estimate for one isolated shell would not suffice. The main difficulty is reuse of the same trajectories across many scales.

**HEURISTIC probabilities.** Subjective chances of completion in one comparable round are 10% for excluding the open-ball obstruction, 5% for unrestricted vacuum inextendibility on a neighborhood at a different Kasner background, 35% for removing exact stationarity at infinity in the exterior construction by verified weighted estimates, and below 1% for either general conjecture. These are estimates of research progress, not probabilities of truth.
