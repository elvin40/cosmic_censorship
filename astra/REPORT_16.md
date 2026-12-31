# 16.0 Strong censorship, 30 December 2026

**CONJECTURE.** Use precisely the unrestricted closed and asymptotically flat vacuum spaces, topology, orientations, flux, mixed marks and packet tests of [15.0–1](REPORT_15.md). Target C-A3 on the common residual space $Y$ of 147. It implies C and L by 146–147. A Lipschitz packet also satisfies C after increasing the integer bound. Below $h=2^{-j}$, indices include a box, lifetime interval, rapidity bound, $k,J$. We keep all three strategies as written before investigating them.

## 16.1 Three prospective proofs

**Strategy 1. Loss of mass.**

1. **ASSUMED.** On a residual set in $Y$, for every box and lifetime interval the unmarked mass with full allowed flux satisfies $\liminf M_j=0$.
2. **PROVED implication.** Pair domination bounds every restricted mass by the full one. No packet survives. Every relatively open part of $Y$ meets that residual set by Baire. This proves A3.

**Strategy 2. Geometric rigidity.**

1. **ASSUMED.** In every development, positive $\liminf M_j$ and finite $\sum_{j\ge J} E_j/h$ for one admissible measure imply a nonempty spacetime open set on which $\det(114.2)=0$ everywhere.
2. **PROVED implication under earlier inputs.** The generic dense full rank of 121 and 123 excludes this throughout a residual subset of $Y$. Thus A3 follows.

**Strategy 3. Finite certificates of incompatibility.**

1. **ASSUMED.** For fixed data and index, failure by a finite horizon $n$ is equivalent to a strict positive lower bound certified by finitely many algebraic inequalities using only integrated, unmarked geodesic transports. Unknowns live in bounded finite dimensional sets. The test must allow thrown-away launches and the same choice at all scales.
2. **ASSUMED.** In every nonempty relatively open part of $Y$, for each index there exist one datum, one horizon and one such strict certificate. No uniform strength, prescribed horizon or sign for every full-rank datum is required.
3. **PROVED conditional implication.** A universal packet in a relative open would contradict the certificate at the selected datum. This gives A3. Conversely by 147, A3 gives a finite failure somewhere in each relative open, so step 1 would imply step 2 from A3.

**HEURISTIC choice.** I choose 3. Subject to step 1 its hard assertion is logically weakest, implied by either alternative. It may be equally hard as censorship or stronger. No strict separation in vacuum is assumed. I will look for a geometric inequality that forces a certificate, test it on exact metrics and pursue the reverse construction of compatible assignments through every horizon. No strategy is claimed complete at this stage.

## 16.2 Change of direction in the reverse test

**PROVED under cited inputs.** [156](ROUND16_RAY.md) targets the hardest reverse implication. A late Cauchy surface with an arbitrarily narrow connected region available for constraint changes can still control curvature at a much earlier event provided there is a null hit and no joint Killing initial datum there. **HEURISTIC.** I will test whether this permits a packet at dense full rank by preserving only a positive-measure set of terminal labels.

## 16.3 Reverse construction

**PROVED under the stated inputs.** [157](ROUND16_FOOTPRINT.md) gives a counterexample to strategy 2. The test inequality is
\[
 \liminf_j M_j \le C_d \limsup_j 2^j E_j
\]
for all admissible measures on each dense full-rank development, with some finite constant allowed even to depend on the measure. The example refutes the strictest useful zero-right-side implication, even for arbitrarily fast prescribed decay. This does not test openness on its own.

## 16.4 Finite test and model checks

**PROVED.** [158](ROUND16_CERT.md) uses two collisions to replace the unknown measure and parallel frames by a finite polynomial test with explicit error. [159](ROUND16_TESTS.md) tests the inequalities on the exact metrics.

## 16.5 What is settled about A3

**PROVED under the referenced inputs.** The principal result is a negative answer to the structural version on an unrestricted closed vacuum data space. There is no nonzero Killing field on any connected spacetime open of the example in 157. Nevertheless for every prescribed positive sequence $\eta_j$ one can construct such an example carrying a packet with
\[
             M_j\ge c>0,\qquad E_j\le\min(\eta_j,2^{-2j})
\]
for all sufficiently late windows. The example depends on the sequence. It does not give zero discrepancy at finite windows.

**PROVED mechanism.** Approximate by developments with exact terminal regions over smaller and smaller finite unions of squares. At each step the next prescribing surface descends very close to the end there. Delete the square obstructing one selected null ray. An arbitrarily small change on the connected complement controls all 34 independent curvature and first derivative components at an event reached by that ray. A countable repetition gives dense rank. The surviving labels have positive measure and empty horizontal interior. The real issue in passing to the limit is preserving the true lifetimes and the pair measurements. Section 157.4 separately reserves lifetime margins. Section 157.3 controls each affected finite window uniformly for any later deletion of labels. Finer windows are still exact at that step.

**PROVED.** Strategy 3 step 1 is discharged by 158. A single collision can give a singular measure in the two launch labels. Two successive collisions give integrable kernels even in the presence of conjugate points. This supplies the error $b_n$ in the finite inequality. The remaining **ASSUMED** assertion is the existence of $D_n>b_n$ at some datum in each relative open of $Y$ for each fixed packet index. No effective precision for determining the underlying lifetime integrals is proved.

**PROVED.** [160](ROUND16_TRANSPORT.md) gives an alternative exact inequality that eliminates the unknown frame choices altogether. For any measurable retained set $S$ in one launch box, take vector fields of finite weighted mean squared transport difference on the collision pairs in $S$. Let $B_S$ be the labels where the attainable vectors fail to span four dimensions, defined measurably by a decreasing family of inverse operators. Then absence of C packets on the box is equivalent to
\[
                         \liminf_j M_j(S)\le V\mu(B_S)
                        \qquad\text{for every }S .
\]
Here $V$ bounds the velocity volume of a partner ball. The bound is sharp in the sense of the supremum identity of 160. In particular, one cannot establish it by qualitative curvature rank. In 157 the transport fields span four dimensions on a set retaining positive collision mass after thresholding. Dense rank of the curvature jet coexists with this.

**PROVED tests.** Every nonflat compact Kasner metric loses mass by (159.2), with upper rate $O(h^{1/5})$ for the round six triple. The flat collapsing quotient, the horizon construction of 60 with nonzero parameter, the Taub block and rotating subextremal Kerr block all have a surviving packet by smooth extension. Thus they all violate (160.2) on some set. They all have rank deficiency on an open patch. Only the limiting construction in 157 defeats the dense-rank hypothesis as well.

## 16.6 Reverse direction and failures

**PROVED necessary conditions.** A stable family of C extensions would require actual charts with the integrated velocity-increment bound of 153 at every datum in some nonempty open. By 146, 147 and 160, after restriction to a relative open of $Y$, a common packet index must survive all finite certificates and (160.2) must fail on some retained set at each datum. On a residual subset of that open dense full curvature rank is required by 121 and 123. For L the corresponding stronger packet rate and the common observer obstruction of 94 are also necessary after shrinking as in 15.8.

**HEURISTIC.** The reverse attack realizes the difficult coexistence of dense rank and synchronized positive flux with arbitrarily fast decay. It does so while spending an arbitrarily small but uncontrolled perturbation radius at each step. The construction needs exact agreements on successively smaller regions at intermediate stages. It gives no control for a whole open set and does not establish even one limiting extension. It does not refute A3. Membership of the limiting datum in the particular residual $Y$ is not asserted.

**HEURISTIC.** [Failure log](ROUND16_FAILURES.md). The main unresolved question is now genuinely about variation in the full data space. Can an entire relative open preserve the four independent finite-energy transport fields on some positive-collision set for each datum, allowing that set to change with the datum? Showing a strict certificate somewhere for each fixed index would suffice. Neither generic Lipschitz nor generic Christodoulou-class inextendibility follows yet. My subjective estimate is under one chance in ten that compactness or qualitative rigidity alone, without a new vacuum evolution estimate, will settle the remaining inequality. This is a judgment about methods.

## 16.7 Checks

**NUMERICAL.** The [beam script](code/round16_beam.js) and [saved rows](code/round16_beam.csv) test the 34-component span with 48 null directions in narrowing caps and both transverse polarizations. The script uses V8 with an asynchronous save callback appending each row. At slope radius $1/16$ the last pivot is about $2.88\cdot10^{-10}$. At $1/32$ it is $4.52\cdot10^{-12}$ and a $10^{-11}$ threshold sees only 32 directions. This illustrates the conditioning problem behind 156. It gives no evidence of exact rank loss. No Einstein evolution was simulated.

**HEURISTIC.** [81 search strings](ROUND16_SEARCH.md), counting site variants. Independent parallel investigations contributed the shrinking footprint and linear transport approaches. Each numbered argument received adversarial review. The proofs rely on the specified earlier inputs and have not received external verification. No priority claim.
