# 8.0 Unrestricted cosmic censorship

30 December 2026

**CONJECTURE. Neither genericity problem is solved.** The results concern the entire smooth vacuum constraint space or every development satisfying intrinsic tests. There is no chosen background and no imposed symmetry. I found no stable counterexample.

**PROVED under the inputs specified in the proofs.** The principal conclusions are an exact finite linear obstruction for strong censorship, null generation of the first-exit graph even at Lipschitz regularity, and an obstruction to spacelike first contact of a null affine lifetime function. The last theorem requires neither a target extension nor geodesic injectivity.

## 8.1 Scope and shortest implication lists

**PROVED and CITED as detailed in [77](ROUND8_SETUP.md).** Use $3+1$ vacuum, zero cosmological constant, arbitrary fixed smooth connected spatial manifold with compact core and finitely many specified Euclidean ends. Use all smooth constraint data with $h-\delta=o(r^{-q})$, $k=o(r^{-1-q})$, $1/2<q<1$, in the corresponding all-orders weighted topology. For strong censorship closed spatial manifolds are allowed as well. Generic means comeagre. The proofs use smooth local Cauchy stability on compact regular experiments and the maximal Cauchy embedding theorem. The exact inputs and opening status are given in 77 and [62.1](ROUND6_EXTERIOR.md).

### 8.1.1 Strong censorship

**CONJECTURE S2.** In each nonempty data open where a specified observer and frame are defined, find **one** datum for which either the observer lives past the test time or finitely many regular paths violate the cancellation inequality of [87.1](ROUND8_LINEAR.md). Quantify over the countable observer and budget choices there. This is the whole list for the locally Lipschitz Lorentzian extension target with $C^{1,1}_{loc}$ atlas and embedding. This target implies the conventional smooth-embedding $C^2$ obstruction. It leaves the weaker square-integrable-connection formulation open.

**PROVED.** S2 is necessary and sufficient. Sections 87.2–87.6 give the complete proof. The observer choices are dense by finite rational geodesic chains and frame changes. Any extension supplies an observer with very short remaining lifetime and an admissible family of position and frame assignments. Conversely absence of a finite violation gives simultaneous assignments by linear duality. They reconstruct a local diffeomorphism. Lifting paths in a narrow timelike cone, compact causal diamonds and interpolation select one sheet. The metric on it is Lipschitz and extends to a missing point. Each successful finite test persists under perturbation by 87.6. Countable intersection gives the generic statement. Section [78](ROUND8_CERTIFICATE.md) independently proves that extendible data form a countable union of closed sets for both Lipschitz and $C^{1,1}_{loc}$ metric extensions with the respective embedding conventions of 77. Thus density suffices in each case.

### 8.1.2 Weak censorship

**CITED formulation.** Use [Shlapentokh-Rothman, Definition 1.2](https://comptes-rendus.academie-sciences.fr/mecanique/item/10.5802/crmeca.284.pdf#page=6), opened. Measure the whole future affine lifetime $A(s,\omega)$ of a transverse incoming null geodesic launched from a complete early outgoing cone, with transverse tangent transported along its generators. The desired limit is infinity for every fixed direction. We do not assert equivalence with other notions of infinity.

1. **CONJECTURE E.** Supply the early exterior cones continuously on countably many open patches covering a dense open set, as specified in 77.2. I keep this as an explicit input at these weights.
2. **CONJECTURE W1.** Exclude the tree of open data sets in [79](ROUND8_BRANCH.md). Each level records finitely many bounded lifetimes along a common direction. The allowed angles and launch times are localized more and more precisely down a branch.

**PROVED.** Given E, W1 is necessary and sufficient. A tree gives continuous choices of bad directions and unbounded launch sequences on a residual subset of a nonempty open set. Conversely nonmeagre failure gives such a tree by repeatedly subdividing compact label boxes and passing to opens on which their projections remain nonmeagre in every subopen. Closedness of the finite tests follows from regular evolution stability. Section 79 writes out both directions, including the angular quantifier. Section 77.2 passes from local patches to all ends. Density of successful data alone cannot justify this step from lower semicontinuity, as the abstract example in 79.2 demonstrates.

## 8.2 Strong censorship attacks

**HEURISTIC obstacle.** S2 is the missing instability theorem. Failure forces a full data open with the same bounded chart test around the same short-lived observer. The issue is how an arbitrarily small constraint-preserving perturbation could destroy a fixed regularity bound before that observer ends.

**PROVED, first approach.** In [78](ROUND8_CERTIFICATE.md) and [87](ROUND8_LINEAR.md) count path length using velocity in a parallel frame. For each segment of length $h$ a bounded connection permits frame error at most $Kh$ and position error after linear transport at most $Kh^2$. Equal endpoints impose exact linear matching. Write the rows as $|\ell_\lambda-c_\lambda|\le b_\lambda$. Extension for this observer is obstructed if a finite linear combination has
\[
       \sum a_\lambda\ell_\lambda=0,\qquad
       |\sum a_\lambda c_\lambda|>\sum |a_\lambda| b_\lambda .
\]
All coefficients come from regular paths. This makes it possible to test signed combinations of many transports without first guessing a limiting horizon.

**PROVED, second approach.** [82](ROUND8_NULL.md) and [83](ROUND8_LIPSCHITZ.md) attack the geometry of any surviving boundary. At every timelike first exit the future boundary graph is generated locally by past-directed null curves. In Lipschitz regularity these are achronal causal curves with null tangent almost everywhere. No geodesic uniqueness is claimed there. A spacelike lower support would give a whole shrinking regular cone. The main estimate on its balls is
\[
       \|R\|_4^2\le C\big(\|\nabla R\|_2+r^{-1}\|R\|_2\big).
\]
Vacuum expresses the electric components through spatial curvature entries. Integration by parts then uses only bounded connection coefficients. Weighted Bianchi energies give curvature derivative bounds adequate for a regular Cauchy disk across the proposed exit, contradicting maximality. This uses [Bernal–Sánchez, Theorem 1.1](https://arxiv.org/pdf/gr-qc/0512095), opened, and the open-subset development argument of 62.1. The extension itself need not satisfy a field equation.

**HEURISTIC remaining idea.** A successful perturbation argument could use transport around a family of increasingly thin paths following the null generators, with signed cancellations removing dependence on the observer frame. It would need a lower bound on their transport discrepancy relative to the total allowed error, uniform enough to beat the fixed $K$ in any purported open obstruction. Neither null generation nor unbounded pointwise curvature alone proves that bound.

## 8.3 Weak censorship attacks

**HEURISTIC obstacle.** W1 is the central obstacle. A short-lived incoming ray can move out to larger and larger launch radius and vary its direction with the data. A perturbation must eliminate a whole family of possible witnesses. Pointwise instability of one ray is insufficient.

**PROVED, first approach.** [80](ROUND8_ACTION.md) uses the Lorentz norm of the Jacobi field that changes a launch, with an angular velocity chosen by the observer. A path comparison follows from compact causal diamonds even through caustics. The launch radius is allowed to backtrack to absorb transverse tilt. A randomized family of paths then shows that a single sufficiently late affine deficit forces a positive area of directions to remain bad at **all** sufficiently late radii. This uses the explicit averaged hypothesis
\[
           \int (s v)^2\log^m(2+s v)\,ds\,d\omega<\infty,\qquad m>2 ,
\]
and the Jacobi bound in 80.0. Section 80.4 tests the hypothesis using curvature primitives. Under these hypotheses, it suffices to be dense to have a single arbitrarily late launch sphere with arbitrarily small area of short directions, for each fixed time threshold. [81](ROUND8_SHARPNESS.md) constructs smooth nonnegative costs defeating the underlying small-cost path estimate at $m=2$. They are abstract costs. They are not known to arise from vacuum.

**PROVED, second approach.** [84](ROUND8_CONTACT.md) is a vacuum first-contact theorem. For any smooth three-parameter family of null geodesics consider a finite lifetime $A$ touched from below by a $C^1$ function $\phi$. Suppose the absolute curvature integral in parallel frames is uniformly bounded locally up to $\phi$. Then the limiting Jacobi form on the contact graph cannot be positive definite. Equivalently a spacelike contact forces loss of local uniform curvature integrability. This needs no assumed regular boundary. In the moving frame, a constant left inverse of the limiting spatial curvature map avoids differentiation of a merely continuous coframe.

**PROVED.** [85](ROUND8_SHEETS.md) addresses the potential failure of the disk argument when the geodesic map overlaps itself. Escape of images at the missing tip bounds the Lorentz boosts between overlapping sheets. Curvature of order at most $r^{-3/2}$ on a regular cone forces uniqueness of geodesic germs with prescribed limiting timelike tangent. Iteration bounds all powers of a limiting sheet identification. It therefore fixes a timelike vector. Shooting in that direction rules out the overlap. This argument uses the regular cone obtained under the spacelike-contact contradiction hypothesis.

**PROVED under E and the stated launch bounds.** [86](ROUND8_ALARM.md) applies the contact theorem to minima of $A+\int^s (u\log^2 u)^{-1}du$. If W fails on a nonmeagre set, some nonempty open data region must exhibit at least one of the following.

1. At every sufficiently large launch radius at least one direction is short, with a common lifetime budget across the region.
2. For each cutoff it is dense in the region to exceed one of the finite curvature thresholds (86.1)–(86.2) beyond the cutoff, before the common time budget.

The argument controls dips between two all-good launches. A continuous loss of lifetime extending all the way to infinity need never have an interior dip. This is why the first alternative remains. In the second alternative curvature can grow without contradicting completeness. Excluding both would suffice even for uniform angular completeness.

**HEURISTIC remaining idea.** One needs an estimate coupling a persistent loss of affine time over a whole far region to a perturbable quantity in the initial data. The particular candidate here is to control the signed mixed and longitudinal tidal primitives on the incoming rays that minimize the lifetime, using the null constraints integrated over their neighboring directions. A bound on radiation averaged over the whole sky would need a mechanism preventing concentration on just the minimizing directions. The exponent-two example in 81 limits what an argument based solely on averaged action can deliver.

## 8.4 Assessment

**HEURISTIC.** My single highest priority next is S2. The question is whether data supporting one common short-lived observer and one connection bound on an open set permit a perturbation whose finite path measurements violate (87.2). I would start by differentiating a family of these measurements along constraint-preserving perturbations and testing whether their change exceeds the error allowed by the chart, with estimates on the nonlinear remainder up to the same finite path endpoints. A derivative that merely grows along a sequence would not suffice.

**HEURISTIC probabilities.** For one further comparable round I assign about 10% to obtaining a useful perturbative lower bound for this finite test, 5% to excluding one alternative of 86 in the unrestricted space, 0.7% to proving generic Lipschitz inextendibility and 0.3% to proving unrestricted weak censorship in the chosen formulation. These are subjective. The reductions identify where genericity is needed, and I see insufficient evidence to raise either final probability materially yet.

**HEURISTIC review and priority.** [Search log](ROUND8_SEARCH.md) records **110 keyword queries**, including all six requested venues. I did not find a basis for claiming that these ideas are absent from all literature. The proposed mechanisms and remaining needs above are my candidates. Each proof received a separate adversarial pass. PROVED means a written proof subject to its named inputs and this internal review. Independent expert checking is especially important for 83–85 and the compact regular stability input. The two sharpness and topology questions admitted analytic counterexamples. No numerical run could decide the remaining generic PDE estimates, and no numerical evidence is claimed. [Notes](NOTES.md) record failed attempts and repairs.
