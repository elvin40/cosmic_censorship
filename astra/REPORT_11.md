# 11.0 Unrestricted vacuum censorship, 30 December 2026

**CONJECTURE.** I did not settle either conjecture or construct a stable counterexample. I obtained a quantitative first-order lower bound in the same norm as its admissible radius. I also found a nonlinear constraint obstruction that limits this approach even at a regular point, and a construction that escapes it only in a weaker topology.

**Scope.** The settings of [77](ROUND8_SETUP.md) are unchanged. Use all smooth $3+1$ vacuum data with zero cosmological constant on a fixed connected manifold with compact core and finitely many specified Euclidean ends. Use $h-\delta=o(r^{-q})$, $k=o(r^{-1-q})$, $1/2<q<1$, in the all-orders weighted smooth topology. Strong censorship also allows closed slices. Generic means comeagre. The strong target is inextendibility with locally Lipschitz metric and locally $C^{1,1}$ atlas and embedding. The weak target is divergence of the transverse affine lifetimes in every direction of the selected early cones. Existence of these cones in the specified topology remains a separate input E.

## 11.1 A loop with a positive signed response

**PROVED under stated inputs.** Failure of strong censorship is equivalent by [87](ROUND8_LINEAR.md) and [94](ROUND9_DILATION.md) to a data open carrying one short-lived observer with strict margins in lifetime and connection tolerance. Denote its length budget by $L$ and tolerance by $K$. Each extension of a path by frame length $h$ must admit frame errors at most $Kh$ per component, with simultaneous position and meeting requirements.

In [105](ROUND11_LOOPS.md), place a small ball on a smooth Cauchy slice through a point reached by a regular prefix. Use spatial scale $r$, scaled data $(g(rX),r k(rX))$, and the supported $H^{s+2}\times H^{s+1}$ norm there. Assume the stated near-flat regularity, no local Killing initial data on the full correction ball, and the transfer bounds of 105.1. These bounds include returning to the original data open, keeping the prefix regular and controlling its frame. The scale and slice can depend on the experiment.

One of finitely many spatial loops has a fixed signed row comparison $F$ and a smooth unit constrained direction $v$ for which
\[
 -CKr\le F(0)\le0,\qquad F(tv)-F(t'v)\ge c(t-t')
 \quad(0\le t'\le t\le\min(R,c/M^2)).
\]
Here $R$ is the admissible seed radius and $M,M^2$ bound first and second derivatives in that same norm. Positive $F$ violates the observer test. Thus on a failure open
\[
                    \min(R,M^{-2})\le CKr .
\]
The linear constant survives near-degeneracy of the local constraint inverse. I used several independent boost signals, kept the flat adjoint errors as finitely many equations, and imposed those equations together with stationarity of the prefix frame and length. This proves a projected response lower bound. It does not give a uniform original-data radius up to a singularity.

## 11.2 Why the radius can be too small

**PROVED under stated inputs.** [109](ROUND11_CHARGE.md) tests the same intrinsic loop signals against the integrated vacuum constraint. At a fixed smooth point in normal coordinates any unit supported velocity with an intrinsic boost derivative bounded away from zero forces acceleration of norm at least $c r^{-3}$. Even a finite small supported vacuum change with signal at least a fixed positive multiple of its scaled norm has norm at most $C r^3$.

The mechanism is a negative quadratic constraint charge. In the flat limit equality forces the metric and second-form variations to give zero linear closed-loop transport. A polynomial lapse and shift approximate an adjoint solution up to an error of order $r^3$. Pairing with them detects the necessary nonlinear correction. Thus the interval certified in 105 can be only of cubic order or smaller at a fixed smooth point, against a tolerance of linear order. Constants here depend on local smooth geometry. This does not rule out a better balance along moving slices.

## 11.3 Which perturbations remain?

**PROVED under stated inputs.**

* **Quadratic gain.** [106](ROUND11_QUADRATIC.md) gives the exact optimal quadratic coefficient when first-order gain vanishes. One velocity in the critical cone must work against every stationary mixture of active signs. On a regular ball of radius $a$ with slack $\delta$ and cubic error at most $Ma^3/6$, noncrossing forces one common fractional sign with at most $p$ positive Hessian modes above $2\delta/a^2+Ma/3$, where $p$ counts possible sign switches. A positive second derivative in isolation is insufficient.
* **Backward insertion.** The loop estimate of 105 requires an interval long enough to exceed the actual slack. Section 109 shows that even the constraints on the late slice impose a loss before backward evolution begins.
* **Larger correction support.** [110](ROUND11_NONLOCAL.md) puts a pulse on scale $r$ while correcting the vacuum constraints in a larger fixed ball with zero local adjoint kernel. For any fixed amplitude $A$, the holonomy is $I+Ar B+o_A(r)$ for a unit boost generator $B$. The entire deformation costs $O_A(\sqrt r)$ in $H^2\times H^1$. It defeats any fixed tolerance at the slice anchor. For a transferred observer one needs access with bounded prefix length and boost. The second form changes pointwise by order one, so smooth smallness fails on the prescribing slice.
* **Changes at infinity.** [111](ROUND11_REMOTE.md) shows that either some common test on a data subopen survives arbitrary exterior vacuum replacement off one compact set, or on residual data **every** first Lipschitz exit has residual vertical approaches seeing arbitrarily remote initial radii. Such approaches have infinite past volume above the slice and infinite maximizing time separation in finite chart duration. Remote visibility gives no lower bound on signed radiative gain.

## 11.4 The opposite outcome

**PROVED under stated inputs.** [108](ROUND11_FRONTS.md) describes maximizing normals at any first Lipschitz exit. Their normalized directions align with the generator at interior points of a two-sided graph generator with constant terminal time separation, even when that constant is finite. The fronts have upper supports with error $C|d|^{3/2}$. The boosts are measured relative to maximizers. They are not measurements of an incoming gravitational wave.

**PROVED under stated inputs.** [107](ROUND11_SHEET.md) narrows the possible weak failure. Under the common-cap estimates of [95](ROUND9_PATCH.md), a short ray with locally bounded relative boosts between overlapping sheets yields a continuous metric extension in $W^{1,p}_{loc}$ for each chosen finite $p>4$. No extra curvature bound on short backward timelike shots is needed. The proof uses uniform iteration of limiting identifications, then a multiplicative correction of an orthonormal coframe. For each such regularity one gets an open of extendible data or dense unbounded overlap tests in every finite interior launch window. This is a weaker metric extension than Lipschitz. The dense late curvature alternative of [86](ROUND8_ALARM.md) also remains open.

**CONJECTURE.** The [full consistency analysis](ROUND11_CONSISTENCY.md) records how the necessary conditions of rounds eight through eleven fit together. I found no contradiction among the estimates and no proof of their joint realization in a vacuum open. The exact lists include S2 and W1 failure themselves. Establishing their consistency in the specified data space would already supply a counterexample. Pointwise examples and nonmaximal developments do not do so.

## 11.5 Next step

**HEURISTIC.** The most promising experiment is to use the two different support scales of 110 on moving slices. Seek a quantitative estimate of the original smooth data cost and of the observer frame distortion for that *particular* pulse, exploiting an actual amplification mechanism. It must return inside the original open while its signed loop signal still exceeds the transferred length penalty. A general high-order stability bound that grows toward the exit will not suffice.

**HEURISTIC.** For a further comparable round I estimate 5% for a useful transfer estimate in an unrestricted branch, 3% for eliminating a full weak alternative, below 1% for a stable smooth vacuum counterexample and below 1% for settling either conjecture. These are subjective estimates.

**NUMERICAL.** The [sign-switch diagnostic](code/round11_switch.csv) tests a finite-dimensional shortcut only. No numerical evolution is claimed.

**HEURISTIC.** [129 searches](ROUND11_SEARCH.md) counted by query string. Sections 105–111 received adversarial review. The [failure log](ROUND11_FAILURES.md) records discarded approaches. All proofs are subject to their stated inputs and remain appropriate for independent expert review.

