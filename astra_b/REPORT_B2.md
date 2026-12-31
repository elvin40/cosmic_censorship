# B2 · Two conditional proofs of W and the reverse problem

**CONJECTURE.** W asks for the full incoming affine lifetime to diverge as s→∞ along each fixed generator on every selected end for a comeagre set of data. W is open. Neither proof below is unconditional. This first section fixes both proofs before the attacks. Labels on proofs apply to their displayed formulas too.

## Common setting

**CITED.** Use [77](ROUND8_SETUP.md) and [B1](REPORT_B1.md), including the cited exterior theorem. For each connected smooth three-manifold with compact core and finitely many marked Euclidean ends and fixed ½<q<1 take all smooth complete vacuum constraints, Λ=0, with little-oh orders q,1+q and one further inverse radius per derivative in the weighted smooth topology. Generic means comeagre. No interior restriction. Fix a patch and end with a single selected early cone, L=∂ₛC, parallel transverse future null X with g(L,X)=−1. In the maximal development let F(y,t) be the incoming geodesic, y=(s,z), X=Fₜ, 0≤t<A(y), including after conjugacy. Every forward premise below is required on every patch and end. A fixed direction along a bad sequence may depend on the datum. A label block B(b,U)=[b,2b]×U uses normalized ds dΩ, U an open round disk of positive area from a countable basis. Write ⟨·⟩ for its probability average.

**PROVED 0.** A is jointly lower semicontinuous by finite Cauchy stability. For a fixed compact label set the launch points form a compact set. Any one segment approaching a finite lifetime escapes every compact spacetime set. Otherwise compact diamonds bound auxiliary length, parallel transport bounds velocity, and the geodesic ODE continues it. In particular, compact spacetime tests vanish eventually on any such ray. These assertions use no injectivity.

## Architecture A · A variational inequality for spacetime tests

**ASSUMED A1 · continuation or quantitative breakdown.** For each integer T≥1, on a comeagre subset of the patch, either A>T throughout some tail, or there are S and a continuous nonnegative function h integrable on [S,∞) such that, on the regular part t<min(A,T+1), for every s≥S and every angular velocity ξ,
\[
 g(F_s+F_z ξ,F_s+F_z ξ)≤K s^2|ξ|^2+h(s)
\]
for some finite K. This is a precise version of the inward estimate missing in B1. Equivalently for this assumption, on that residual set failure of continuation plus failure of this estimate is forbidden. It is one-sided, even across caustics. Quantitative breakdown means the positive excess over K times the angular cost, maximized over the regular rays, times and velocities, has no integrable continuous majorant on any tail for any K. No bounded full curvature integral is assumed.

**PROVED A2.** Given A1, nonmeagre failure of W forces a common cap. Fix T with arbitrarily late A≤T along one direction on a nonmeagre set and intersect with A1. The second clause applies. On any smooth angular path parametrized by s with C s|z'|≤1/2, the pairing −g(X,F_s+F_z z') is ≥1/2 by the launch bounds of B1 (C bounds tilt divided by s). The increase of min(A,T+1) is bounded by the integral of K s²|z'|²+h. Indeed subtract its primitive plus an arbitrarily small strictly increasing linear function. If the final value exceeds the initial one, a rightmost minimum occurs earlier at an actual short lifetime. Follow that primitive from the minimum, translated down by a small constant in t. The lifted curve is future timelike and ends near a regular point, contradicting compact escape at the start as the translation vanishes. Piecewise smooth paths suffice. From a large short launch R change direction by d/√R on [R,2R] with constant speed then stay fixed. The kinetic cost is ≤4Kd² and the remaining cost tends to zero. Thus A≤T+1 throughout a disk at every s≥2R. Choose smaller basis disks and integer cutoffs. Each all-label upper bound is closed in data by 0. Countability gives a nonempty data open O, fixed U,S and integer H with A≤H everywhere on O×(S,∞)×U.

**PROVED A3.** Define the longitudinal Dirichlet cost
\[
 D_d(b,U)=\inf_f\left\langle\int_0^{A(y)} |Xf(F(y,t))|^2dt\right\rangle .
\]
Use smooth compactly supported spacetime scalars equal to 1 near the closed block of launch events. The integral can be infinite. On a common cap, for all b>S and d∈O, D≥1/H. Indeed on each ray the scalar drops from 1 to 0, so Cauchy–Schwarz gives cost ≥1/A. This averages with multiplicity.

**ASSUMED A4 · one inequality.** For every nonempty patch open O and every basis disk U,
\[
 \liminf_{b→∞}\inf_{d∈O} D_d(b,U)=0. \tag{I}
\]
The stronger structural version asks for liminf zero for every individual datum and disk. No perturbation construction enters that version.

**PROVED A5 · theorem conditional on A1 and A4.** A2 and A3 contradict (I). Thus failures are meagre on each patch and end. Countable union, including the exceptional set for E if needed, proves W. This architecture works unchanged if the structural version holds outside a meagre set.

## Architecture B · Data parameters and a dimension estimate

**PROVED B1.** For positive integers T,n let E(T,n) be the open set where all labels in [n,n+1]×S² survive past T. This is open by compactness. If for every T and nonempty patch open O there is a nonempty subopen O'⊂O contained in E(T,n) for all sufficiently large n, the union of such O' is open dense. Countable intersection gives even uniform angular divergence generically.

**ASSUMED B2 · parameter transversality.** For each such T,O there is a continuous family of actual constraint data d(p)∈O on a closed Euclidean unit ball of some finite dimension m≥1, a positive c, a sequence εⱼ↓0, and integers N≥1 and Nⱼ→∞ with Nⱼ≥N. For each j there is a finite collection of open label boxes Vⱼₖ covering [N,Nⱼ+1]×S². There are relatively open measurable exceptional sets Pⱼₖ in the parameter ball with sum of normalized volumes ≤1−c. For every p outside Pⱼₖ, every label of Vⱼₖ in that compact range, and every datum in the patch within εⱼ of d(p), A>T. In addition the radii can be taken bounded below by a common ε>0 **in place of** εⱼ. The latter uniformity is essential to this version.

**PROVED B3.** Choose pⱼ outside the union at level j. A convergent subsequence has limit p*. By continuity, every patch datum within ε/2 of d(p*) lies within ε of d(pⱼ) eventually. Hence that open ball intersected with O survives all the windows after N. This proves B1's premise.

**PROVED B4 · theorem conditional on B2.** Apply B1 and pass from patches and ends as in A5. This finite-volume route uses neither a Jacobi bound nor spacetime test functions. The uniform-radius clause is audited below.

## Reverse architecture · Definitions before construction

**PROVED R1.** A stable counterexample means a nonempty relatively open subset of a patch on which every datum fails the selected W limit, allowing the witness end, direction and budget to depend on the datum. Equivalently there is such an open O and for every datum therein some end, integer H, one direction z and sᵢ≥i with A(sᵢ,z)≤H for every i. All developments must be maximal and arise from the specified smooth constraints. A residual failure open already refutes generic W but need not be stable in this sense.

**PROVED R2.** Under A1, existence of a stable counterexample, nonmeagre failure and existence of a common cap on some open are equivalent by A2 and direct implication. Without A1 the complete alternative for nonmeagre failure is [79](ROUND8_BRANCH.md). The additional requirement for stability is coverage of every datum in an open by actual witnesses as in R1, including any exceptional meagre remainder.

**HEURISTIC budget.** One construction and a falsification pass on (I), one construction and a falsification pass on stable failure. Each has at most 18 fresh search strings, one short numerical diagnostic if decisive and a separate adversarial review. Stop at an equivalent assertion or a previously logged obstruction.

## Minimization before attacks

**PROVED — correction to B.** Lower semicontinuity does not make a lower bound A≥T+1 closed. The exact equivalence of the original B2 is to the open-tail premise of B1, by taking a constant family inside such a ball and no exceptions. This implies generic uniform divergence. No converse from generic uniform divergence is used. Stop the uniform-radius proposal.

**ASSUMED B2a · finite parameter estimate.** In every O and for each T there is a continuous family as in B2 with normalized parameter measure μ and for each n≥N a finite cover of [n,n+1]×S² by label boxes. For each box the parameters with any short label (A≤T) there belong to a measurable set. The sum over all boxes and n≥N of these majorant measures is <1. No parameter neighborhood is required. The minimum union form is that μ of parameters with any short label in the entire tail is <1. If the family may be chosen constant this minimum means exactly density of eventual uniform success at T. A quantitative route to the box estimate would use ≤Cδₙ⁻³ boxes of diameter O(δₙ) and cost ≤cₙδₙ³ per box with ∑Ccₙ<1. The exponent counts two angles and one time.

**ASSUMED B2b · regularity of the data projection.** For each T the set of data with a label A≤T at arbitrarily large s is contained in a countable union of relatively closed subsets of itself. Equivalently it is Fσ. The projected bad set here allows changing angles.

**PROVED B3' and B4'.** B2a supplies a datum in every open avoiding the bad set at T. Each closed piece in B2b thus has empty interior. Their union is meagre. Intersect the complements over integers and use 0 and A5's patch argument. This is the retained second conditional proof. Its soft step uses no quantitative stability up to an endpoint.

**PROVED — minimal logical content.** For A1 one needs only that nonmeagre fixed-angle failure implies nonmeagre occurrence of a bounded tail on some disk with datum-dependent bound and start. Call this C. By countable selection C is equivalent to “nonmeagre failure implies existence of a common cap”. For A4 one needs only exclusion of a common cap, equivalently for every O,U,H,S there exist d∈O, s>S and z∈U with A>H. Call this N. A3 uses just one block with cost <1/H on such a subopen beyond each S. The infimum form (I) expresses precisely these arbitrarily small costs. A1 is sufficient for C. On the residual set where the observations of 86 vanish, the estimates of 99 give A1 by bounding α² by 2+O(s²|ξ|²), and 95 gives C under absence of dense alarms. The record supplies no unconditional N.

**PROVED.** In B2a the minimal density assertion sufficient with B2b is empty interior of the bad set. For B2b it suffices that on any open on which failure is residual there be a smaller open of failure. Equivalently here, nonmeagreness in any open implies interior there, since the bad set is a countable intersection of countable unions of closed finite-window projections and has the Baire property. A countable basis localizes a nonmeagre set with the Baire property to a residual set on an open. The same proof works using just the fixed-angle bad set throughout if B2a supplies density of its complement and B2b is replaced by that interior implication, by 79. The record supplies neither implication for actual unrestricted data unconditionally.

**PROVED — separation tests in abstract lifetime spaces.** No separating smooth vacuum example is known here. With the fixed-angle versions each minimized premise follows from W, vacuously for implications with nonmeagre antecedent. Each alone is strictly weaker in lower semicontinuous models. Constant A=1 everywhere (take the regular metric −2 ds dt+s²dΩ² up to t=1) satisfies A1, C and B2b and violates W. In [79.2](ROUND8_BRANCH.md), short launches occur only at isolated integers and on a residual set infinitely often. There N and B2a hold while W fails. Even (I) holds in the abstract disjoint-ray model with these lifetimes, by ignoring the null set of integer labels in the average and tapering outside arbitrarily small neighborhoods of the finitely many integer launches on a block. The model uses a disjoint regular subgraph with smooth compact tests. It need not obey vacuum or compact-diamond propagation. Original A1 with moving-angle antecedent, full B2a, Fσ and (I) are not claimed necessary for W. A moving spike model with A=1 only at integer i in direction zᵢ, zᵢ all distinct, satisfies W but fails eventual uniform success. Neither model validates a vacuum implication.

**HEURISTIC — rank.** The two minimal pairs are {C,N} and {fixed-angle density, interior implication}. Each pair is equivalent to W given the setup. Neither member of a pair can be omitted. A single equivalent premise would simply rename W. N carries the exclusion of a common cap, which is equivalent to excluding stable failure only in the presence of C, and the stronger density assertion in B implies N. Thus the first target is (I) as a proposed quantitative route to N. C carries the entire step from sparse or moving occurrences to stability, and none of the exclusion step. B2b replaces C when using density. The estimates for the early cone and the positive first interval settle none of these tail premises.

## Large attempt · resistance measured by Cauchy slices

**CONJECTURE (refuted below).** A candidate inequality implying (I) is
\[
 \limsup_{b\to\infty} R_τ(b,U)=∞\qquad\text{for every smooth Cauchy clock }τ. \tag{J}
\]
This is a *proposal*, disproved below. For a fixed datum, τ increases to infinity on future inextendible causal curves and has spacelike levels. Denote the maximum launch level on the closed block by a₀. If e(a,y)=Xτ at the crossing of level a>a₀, put
\[
 R_τ=\int_{a₀}^∞\frac{da}{\langle e(a,\cdot)\rangle}.
\]
It is invariant under common increasing smooth reparametrizations with positive derivative. All crossing observations at finite levels are regular, even at caustics. Dependence on labels is smooth by the implicit function theorem. No global angular coordinates on a wave front are used.

**PROVED.** D≤1/R. For a taper f=ψ(τ) constant one through the last launch and zero past a finite level, change variables to obtain ∫|ψ'|²⟨e⟩ da. The relevant segments form a compact set by smooth finite crossing on the closed block. Multiply by a spacetime cutoff equal to one near this compact set. Later the test is identically zero. Cauchy–Schwarz and smooth approximation with derivatives supported strictly above a₀ of the optimal derivative proportional to −1/⟨e⟩ give the assertion, including infinite R. Thus (J) for even one such clock per datum would suffice for the structural version of (I). Conversely a common cap implies R≤H for every clock. This method moves all measurements to the regular crossings of **one** foliation. It does not propagate any optical regularity from the early cone.

**PROVED — falsification.** [Clock test and exact solutions](B2_CLOCK.md). The proposed universal clock inequality (J) fails even in flat vacuum. A single smooth foliation equal to inertial time outside compact sets on each slice, with spatial slopes tending uniformly to zero, has R=O(1/b) instead of infinity. Its lapse becomes small in alternating sky sectors. Inertial Minkowski has D=0, Schwarzschild has D of order 1/b and subextreme Kerr has D=O(1/b). The published truncated singular exterior gives a strictly positive lower bound for the specified exiting congruence. The universal clock requirement is stronger than the spacetime infimum in (I). Its refutation leaves (I) open.

## Reverse attempt · affine occupation of a beam

**PROVED.** For any clock define v(a,y)=1/e at each crossing after its own launch, zero before launch. Then
\[
 \int_{\mathbb R}\langle v(a,\cdot)\rangle\,da=\langle A\rangle . \tag{K}
\]
This is change of variables on each inextendible ray followed by Tonelli, valid through arbitrary overlaps and with infinite values. If the left side stays bounded on a sequence of blocks b→∞ in a fixed disk, W fails for that datum. Otherwise divergence at every fixed angle gives divergence of the radial averages at every angle and Fatou gives divergence over the disk. Thus a uniform bound on such a sequence for every datum of one open would construct a stable failure. Under C, existence of stable failure implies such a bound on some open by A2's minimized implication. Under A1 the open can be taken inside the original failure open. Without C it is only sufficient.

**HEURISTIC — hardest property.** Construct an open with finite *actual* affine occupation, by compressing the reciprocal frequencies on almost all of the observed beam and trying to remove concentration in the labels by the vacuum equations. Invariant under reparametrizing a common time, the weak L¹ cost measures the worst single height times its occupied label measure. Does integrability of that cost, even with every slightly stronger Lorentz bound below L¹, suffice? The following attack tests the endpoint on the unrestricted class.

**PROVED — unrestricted negative result.** [Occupation construction](B2_OCCUPATION.md). In every development under consideration a single smooth Cauchy clock can make the time integral of the weak L¹ quasi-norm of reciprocal frequencies finite over **all** launch labels, even simultaneously in every Lorentz L¹,q with q>1. Its slices can be arbitrarily close to a given foliation in any fixed finite spatial norms on each slab. No lapse derivative control is imposed. The full first moment is unchanged. The construction is possible through caustics because the fixed-time radial variation pairs to −1 with X, making the crossing measures nonatomic. As a consequence every datum admits a clock with R=O(1/b) on each disk. This defeats (J) and the proposed recovery of a stable counterexample from subcritical occupation bounds on the full space.

**NUMERICAL.** [Periodic profile check](code/b2_occupation.py) with [saved rows](code/b2_occupation.csv). At 32 offsets per grid the largest sampled weak L¹ size decreased from 0.53421 at 16 cells to 0.18053 at 65,536 cells. The discretely normalized arithmetic mean across all offsets together stayed one by construction. This checks the phase mechanism only.

## Exact reverse checklist without A1

**PROVED R3 · regular measurements only.** The following conjunction is necessary and sufficient. This gives a more operational form of R1; use it as a stop criterion, not an assumed construction.

1. **CITED scope.** Use the entire relative open O of smooth constraints, maximal developments and selected cones as above, including every smooth datum in O.
2. **PROVED quantifiers.** For each d∈O select an end, an integer H>0 and a strictly increasing sequence of nonnegative integers kᵢ. These choices precede every finite experiment. Let $I_i=[2^{k_i},2^{k_i+1}]$. Use any fixed smooth Cauchy clock for this datum. For a label y write lₙ(y) for the affine length up to clock level n, zero if launch is later. The observation is always regular and continuous in y, also across a launch on that level.
3. **PROVED test.** For each n≥1 there must exist probability measures μᵢ,ₙ on Iᵢ×S², i≤n, with one common angular marginal at that n, and
\[
             \int l_n\,dμ_{i,n}≤H \quad (1≤i≤n).
\]
There is no restriction on how these measures vary with n or d. A uniform version restricted to a common disk and all sufficiently late windows is sufficient, and its realization by normalized block measure follows from a common cap.

**PROVED equivalence.** R1 gives point masses on a subsequence in distinct dyadic windows. Conversely fix d and pass to a diagonal weak limit of the measures for each i by compactness of probability measures on compact metric spaces. The limits have one common angular marginal ν. For any fixed m, continuity and lₘ≤lₙ for n≥m pass the bound to lₘ for every i. Then monotone convergence gives ∫A dμᵢ≤H. For each i the compact projection onto the sky of {A≤2H} in Iᵢ has ν-measure ≥1/2 by Markov. The limsup of these projections has measure ≥1/2 by continuity from above on the tail unions. Each direction in it witnesses failure. This checks coherence without assuming a chosen continuous direction. Thus a construction satisfying 1–3 would already settle the reverse problem. The weak occupation construction gives no strong bound in item 3.

**PROVED role of earlier restrictions.** Any successful R3 construction implies the tree in 79 and hence one of the alternatives of 86 under the B1 launch inputs. In the absence of dense late alarms on every subopen, 95 forces a common cap on a subopen, hence the full first-moment bound there. The restrictions of 130 apply only with their additional hypotheses. Neither a positive measure of infinite terminal time separation nor a choice of smoothly continuing sheet is an extra necessary item in this checklist.

## Verdict

**CONJECTURE.** Neither W nor a stable counterexample is established. The unrestricted result in this round is a negative one about all Cauchy clocks as a class. It eliminates a proposed shortcut in each direction. The infimum over general spacetime tests in (I) remains open. Even a proof of (I) needs C or another route past exceptional directions to give generic W. No claim is made that a bound based on a distinguished geometric foliation would suffer the same defect.

**CITED — audit.** [23 search strings](B2_SEARCH.md) across the six requested venues, 8 forward and 15 reverse. [Failure log](B_FAILURES.md). Separate adversarial checks covered both implications, the exact-solution tests, the concentration construction and the reverse checklist. These are internal checks. No numerical evolution or priority claim.
