# 11.0 Failure log

**HEURISTIC.** The entries distinguish attacks on the universal conjectures from tests of the proposed estimates. The proof files contain the statements used here.

## 11.1 Perturbations

**HEURISTIC. Remove first-order cancellation by choosing the loop.** This works under the slice hypotheses in [105](ROUND11_LOOPS.md). Trying to solve for each packet separately by an inverse on its transition balls originally introduced an uncontrolled factor near flatness. Keeping the flat adjoint errors as finitely many equations and using more pulse directions than equations removes the loss at first order. The nonlinear chart still has a poor inverse. Positivity of one derivative is not the missing uniform gain.

**HEURISTIC. Evolve a pulse backwards from a shrinking ball.** To force a contradiction by 105 it would suffice to have $\min(R,M^{-2})$ large compared with $Kr$. The constraint equations already obstruct the estimate before evolution. Constant lapse pairing detects the nonlinear acceleration. An approximate lapse and shift improve the obstruction to cubic order on a fixed smooth slice by [109](ROUND11_CHARGE.md). Rescaling a smooth patch to near flatness also brings back the flat adjoint kernel. Shrinking support alone therefore fails.

**HEURISTIC. Remove the loss by reparametrization.** Changing the parameter changes a second derivative. The finite change statement in 109 avoids that loophole. If the holonomy signal stays comparable to the norm of the supported change, then the change itself is bounded by the defect of an approximate adjoint solution. This argument leaves changes with a vanishing signal-to-norm ratio open.

**HEURISTIC. Use positive second variations one sign at a time.** At a tie, different signs can have incompatible positive directions. The critical cone and stationary mixtures in [106](ROUND11_QUADRATIC.md) select the directions that really work. For a finite radius the positive modes must also clear the initial slack and the Taylor error. A quadratic coefficient at one datum cannot certify crossing a fixed threshold.

**NUMERICAL.** I tested a stronger shortcut for 106 on the algebraic objective $0.8(x^2+y^2)-|x^2-y^2|-|2xy|$. The [script](code/round11_switch.js) sampled unit directions and fractional signs. At 1,001 angles the best common value was about $-0.200063$, while the smallest best eigenvalue on the sampled sign square was $0.8$. See the [table](code/round11_switch.csv). This rejects the sampled shortcut of looking for just one positive mode for each sign. It is a finite-dimensional diagnostic only. I did not identify these particular jets with a vacuum experiment.

**HEURISTIC. Correct the pulse over a larger region.** [110](ROUND11_NONLOCAL.md) realizes a fixed boost amplitude times $r$ at arbitrarily small $H^2\times H^1$ cost. A fixed positive amplitude changes the second form pointwise by order one. Consequently one cannot insert this pulse in an arbitrarily small smooth open on the prescribing slice by taking $r$ small. The viable version would use a sequence of moving late slices and show that a specified physical amplification makes this change cheap on the original slice, keeping the prefix accessible.

**HEURISTIC. Start at infinity.** One needs a signed response sufficient for the slack and at least the integrated connection variation in [111.3](ROUND11_REMOTE.md). An open compact-shadow obstruction makes all distant replacements ineffective, even if new paths are sought. In the remote branch the necessary boosts concern maximizing normals. Their magnitude is no estimate of the signed action of a particular vacuum wave.

## 11.2 Searching for stable failure

**HEURISTIC. Contradict a local extension by divergent time separation.** The vertical curve has bounded proper duration, but it need not maximize. Its past can have infinite volume outside the extension chart. The bounds in [108](ROUND11_FRONTS.md) force nearly null incidence and alignment for maximizing normals. Their limiting directions can lie on the graph. There is no inconsistency between these large factors and bounded chart Christoffels.

**HEURISTIC. Hide the whole obstruction behind a compact causal past.** A localized horizon would avoid the remote perturbation. The remaining perturbations can act inside that same region. The compact global nondegenerate mechanism is excluded by 93. The quotient in 101 has a local exit with strict margins and fails under a nonlinear change. It has no global Killing field, yet its local symmetries keep it outside the local kernel hypothesis in 105. Neither example supplies the required open.

**HEURISTIC. Continue across a weak cut by frame control.** A bound on a spin connection controls the exterior derivative of a coframe. The additive coordinate correction loses derivatives on changing coordinates. The multiplicative correction in [107](ROUND11_SHEET.md) solves this for every fixed finite $p>4$. Its Newtonian estimate gives no endpoint $p=\infty$ estimate. This still falls short of the Lipschitz target.

**HEURISTIC. Rule out every overlap by iterating a limiting identification.** The proof in 107 needs uniform bounds on the relative boosts. With unbounded boosts a fixed timelike direction can be driven to the null cone after normalization. The lifted auxiliary path may run along the missing boundary. No uniform compact regular endpoint or common timelike scale then follows.

**HEURISTIC. Realize a stable finite cut from the angular inequalities.** The estimates of 99 allow a finite constant cut, but the excision of 103 fails maximality at the vertex. The remaining alternatives require either dense curvature observations plus a persistent tree of finite failures, or a genuine cut with the extension or overlap behavior of 107. I could not construct a maximal development with those stable properties.

**HEURISTIC. Combine all necessary conditions.** The [consistency analysis](ROUND11_CONSISTENCY.md) distinguishes patchwise alternatives, individual data and residual statements. It would be invalid to require the unbounded-time branch and the bounded-shadow branch simultaneously, or to identify the earliest singular observer with a marked exit. The quantitative tests so far give no joint contradiction. This is weaker than proving consistency for vacuum data.

