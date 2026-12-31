# 1.0 Fifth round. Continuous strong censorship and smooth weak censorship

30 December 2026

**PROVED under the cited inputs.** The main result is [Theorem 54](ROUND5_GOWDY.md). For an open dense set of smooth constrained vacuum $T^3$ Gowdy data in $3+1$ dimensions the maximal globally hyperbolic development admits no continuous Lorentzian extension in either direction. The argument includes nondegenerate true spikes. There are two independent results without a symmetry assumption on the conclusion, in §§2.2 and 4.0 below. For smooth weak censorship the main advances are an open large-data class and a necessary and sufficient scalar test for the stronger conclusion of global polar existence. Neither general conjecture is solved.

The labels cover the paragraphs, statements and proofs they introduce. PROVED means a written argument and adversarial review here, subject to the inputs indicated. CITED denotes external results. The linked files give theorem numbers or the relevant numbered formulas, opening status and assumptions. No independent proof of every external theorem is intended. The estimates of probability below are personal judgments. No priority claim.

## 2.0 The four-dimensional vacuum attack

**PROVED.** We use smooth isometric embeddings onto proper open subsets of connected manifolds of the same dimension with continuous nondegenerate Lorentzian metrics. Nothing is imposed on the added region by Einstein's equations. By [48](ROUND4_RIGIDITY.md) and [49](ROUND4_TIDAL.md) an exiting timelike arc with even one sequence of uniformly controlled rescaled normal charts converging to distinct-exponent vacuum Kasner is impossible. The problem was to produce such charts from evolution. In particular, postulating a single continuous field of asymptotic velocities in a whole coordinate neighborhood would miss a true spike.

### 2.1 Generic vacuum within a symmetry class

**CITED, opened.** [Ringström, Annals 2009](https://annals.math.princeton.edu/wp-content/uploads/annals-v170-n3-p04-p.pdf), Theorem 2, Propositions 2 and 3, Definitions 1–4, Corollary 1 and accompanying discussion, supplies the generic class, local asymptotics, transformations and future completeness. [Galloway, Ling and Sbierski, Theorem 3.6](https://arxiv.org/pdf/1704.00353) supplies future exclusion. [Hexagon manuscript 2612.08052v1, Theorem 1.6](https://hexagonmath.org/pdf/2612.08052v1) treats continuous Kasner collars, including a polarized example and the Fournodavlos–Luk setting.

**PROVED.** [54](ROUND5_GOWDY.md) uses the full constrained smooth unpolarized Gowdy space in the stated gauge. On Ringström's $\mathcal G_c$ times the free constant line, every candidate past exit has $|\theta-\theta_*|\le t$. After the transformations the dangerous quantity at a true spike is $e^A B$ for a low velocity pair with $B$ tending to zero at the limiting label. On each rescaled rectangle it is $O(t^{1-a}+t^a)$ at velocity $0<a<1$. This yields smooth local convergence to Kasner even at the spike, with effective velocity $1+a$. The two orbit coordinate scales shrink since $v\ne1$. This gives actual embedded normal charts, so 49 applies. The continuous conclusion concerns arbitrary extensions. The genericity concerns Gowdy data alone.

**NUMERICAL.** [54.5](ROUND5_SPIKE_NUM.md) samples the transformed velocity at six scales. At $t=10^{-8}$ the values at $\theta=t,\sqrt t,0.05$ are about $1.5,1,0.500004$. Sampling away from the shrinking strip would give a misleading test of what an exiting observer encounters.

### 2.2 A vacuum family with no global Killing field

**PROVED under cited inputs.** [53.1–3](ROUND5_LOCAL.md) extracts uniform rescaled normal neighborhoods from the high-order estimates in [Fournodavlos and Luk](https://arxiv.org/pdf/2003.13591), Theorems 2.1 and 4.4 and the proof of Theorem 1.10, opened. [53.4–5](ROUND5_LOCALITY.md) proves exact equality in smaller constant diagonal patches. The error first vanishes to every power. A shrinking-ball energy for the Bianchi equations in a time-parallel frame then forces equality. A freely variable bump eliminates all global Killing fields.

**PROVED under cited inputs.** [56](ROUND5_PATCH.md) uses [Rendall, Theorem 4.1](https://arxiv.org/pdf/gr-qc/0004044), opened, to construct a true spike with two matching exact Kasner regions. Its offsets agree by parity. The common exponents are $(-3,4,12)/13$. Joining on the overlaps gives an infinite-dimensional family of smooth vacuum Cauchy data on $T^3$ with no global Killing vector in the development and no continuous extension through the collapse end. This endpoint can be made the future by time reversal. Parts of the spacetime retain local symmetries. This result gives neither two-sided exclusion for this family nor openness in the general vacuum constraint space.

**HEURISTIC.** For unrestricted vacuum perturbations one must replace exact matching and the integrable speed bound by estimates valid along every putative exit. A succession of Kasner epochs could suffice if at least one subsequence has nondegenerate tidal geometry on an entire rescaled ball. No such estimate has been obtained here for general vacuum data.

## 3.0 Smooth asymptotically flat weak censorship

**PROVED under cited inputs.** Work in spherical Einstein–Vlasov with one regular center, one asymptotically flat end, no cosmological constant and initially $2m<r$ in polar areal gauge. Completeness is the ingoing affine-length condition of [57.1](ROUND5_WEAK.md) using an escaping outgoing ray and parallel normalization, as in [Dafermos, §5.4](https://arxiv.org/pdf/gr-qc/0403032), opened. Section 57.5 proves it by controlling variation of affine radial speed through the mass along each ray.

**PROVED.** For massive particles [57A](ROUND5_WEAK.md) allows both streams in explicit support windows, with maximum initial compactness approaching $2/3$. Its support restriction is substantial. In 57B a positive angular momentum floor and $2m/r\le1/2-\eta$ throughout evolution suffice. The basic observation is that at first lower contact of radial rapidity minus $\lambda$ with a barrier, the other particles at that point all contribute with the favorable sign.

**PROVED.** For massless particles [58](ROUND5_PHOTONS.md) gives a genuinely open set of complete data. Use smooth nonnegative rotation-invariant distributions in Cartesian labels and orthonormal momenta, compactly supported away from zero momentum. Openness is tested in every fixed compact support space. Across the union the examples allow maximum initial $2m/r$ arbitrarily close to one and both streams. Perturbations may introduce arbitrarily directed light particles, including through the center. For openness we prove that every test photon in any fixed compact initial phase window eventually escapes on the reference solution. This supplies a common finite time for strict inequalities. Controlling just the original matter fails to cover perturbations adding new directions. This is an open scattering result. It gives no density in the full space.

**NUMERICAL.** [57.6](ROUND5_VLASOV_NUM.md) tests the massive barrier on a grid with six parameter choices. The two intentionally invalid choices give negative margins. Both numerical files report formula evaluations, with scripts and saved data under code/. They do not establish evolution or genericity.

### 3.1 The single missing inequality

**PROVED.** [59](ROUND5_INTEGRAL.md) gives the following reduction on each full fixed compact phase window for the massless problem. Write $T_*$ for the maximal regular polar lifespan. For fixed $d>0$ define
\[
 A_{d,n}(f)=4\pi\int_0^{\min(n,T_*)}\int_0^d e^{\mu+3\lambda}\rho\,dr\,dt .
\]
Then $A_{d,n}<\infty$ exactly when $T_*>n$. The radial connection can be integrated in space. Its curl is controlled by this integral and the exterior cost $n/d$. A weighted sum of the two transformed null momenta makes angular turning harmless even through repeated turns. At a radial center crossing the weighted sum can only jump down. The converse follows from regularity. At finite breakdown divergence must remain inside every tube $r<(T_*-t)^\alpha$ for $0<\alpha<1$, and the time integral of $\sqrt{\sup_r e^{\mu+3\lambda}\rho}$ must diverge.

**CONJECTURE.** For every nonempty relatively open set $U$ of such data and every positive integer $n$,
\[
                       \inf_{f\in U} A_{d,n}(f)<\infty .
\]

**PROVED.** This is equivalent to residual global polar existence by Baire and finite-time openness. It implies residual complete future null infinity by estimates restricted to $r>4M+1$. Necessity for censorship is not claimed. Finite polar breakdown could in principle occur in a region irrelevant to infinity. The known scattering class verifies the inequality for sets meeting that class.

**HEURISTIC.** The hard step is to exclude persistent central concentration throughout an open ball of smooth data. An ADM bound controls the wrong radial weight. An angular support cutoff cannot approximate arbitrary smooth data in the smooth norm. The new estimate removes the independent tasks of controlling the gap, the frame and individual momentum turns, but leaves that concentration problem open.

## 4.0 Independent attack on strong censorship on arbitrary closed spaces

**PROVED under cited inputs.** [55](ROUND5_THIRD.md) supplies one fixed smooth nonnegative scalar potential for which **every closed connected smooth three-manifold** carries an open set in the full smooth Einstein–scalar constraint space with two-sided continuous inextendibility and future causal geodesic completeness. There is no symmetry requirement on the data. Given any smooth Riemannian metric $\gamma$, use $h=R^2\gamma$ with $R$ sufficiently large and explicit second form and scalar data from 55.1. Perturbations need not preserve the constant scalar slice. Time reversal also gives a future singular version.

**CITED, opened.** The evolution inputs are [Ringström, Theorems 1 and 2](https://people.kth.se/~hansr/invgnls.pdf) for the expanding end and [Beyer and Oliynyk, Theorem 11.1](https://arxiv.org/pdf/2112.07730) for the singular end. Section 55.2 records the local Cauchy theory and normalizations. The past exclusion uses [46](ROUND4_DIAMOND.md).

**PROVED.** The potential is exactly zero on a negative half-line and has a positive local minimum. A flat expanding orbit crosses between the two regimes in a finite regular slab up to entry into the future stability neighborhood. Enlargement of the spatial metric makes the comparison valid on every required finite ball. Integrable coordinate speeds allow the local singular solutions to agree on overlaps down to scalar time zero. A local lapse normalization provides the curvature and exponential-map estimates for the continuous obstruction.

**HEURISTIC.** Density, a vacuum analogue on arbitrary topology and persistence for potentials with a nonzero tail remain open here.

## 5.0 Confidence, review and next step

**HEURISTIC.** Subjective probabilities for progress in one more comparable round are 10% for proving (59.2) on all windows, 5% for a stable vacuum collapse result in an unrestricted $3+1$ neighborhood around the examples, and below 1% for either general conjecture. These estimates concern completing the missing arguments. In particular they are not probabilities of truth or formal verification.

**HEURISTIC. Single next step.** Assume an open ball of data with $T_*\le n$. Use the central tube of 59.3 and perturb the inward particles that reach it at the last regular scales. The target is one perturbation in the original smooth ball with finite integrated central density through $n$. To work, the construction must control the cost of differentiating a shrinking phase cutoff and the new incoming particles generated by the change of flow. A perturbation that only gives a later finite breakdown is insufficient. This targets the sole inequality in 3.1.

**Review record.** Independent attacks were run in parallel. Sections 53 and 54 were cross-checked, including the spatial derivative losses and the inversion signs. A separate reviewer checked 56. The main review of 55 checked the conformal normalization, patch margins and the scalar graph. Section 57 was checked for first-contact signs, exterior affine length and the Cauchy domain. Two reviewers checked 58. An early incomplete argument for inward energies was discarded. Section 59 was checked independently for the curl, jump signs, Baire equivalence and exterior implication. This is a mathematical review within the session. There has been no external peer review.

**Search record.** 108 keyword searches counting individual queries, excluding direct opens and in-document finds. The [main investigation](ROUND5_SEARCH.md) used 45. The parallel vacuum investigation used 24 including 21 reported at §54.4 and three follow-ups. The kinetic investigation used 25 and the topology investigation 14. The searches included arXiv, GitHub, Zenodo, Hexagon, Physics Commons and alphaXiv. Search coverage does not establish priority. File output was well below 100 MB.
