# A universal concentration construction for the reverse attempt

**PROVED.** For every datum and selected cone of B1, fix any smooth Cauchy temporal splitting with time t. For each integer slab one can prescribe an arbitrarily small positive tolerance for the graph height and any finite number of its **spatial** derivatives relative to that splitting. There exists another smooth Cauchy clock a satisfying all those tolerances, unchanged off a compact spatial set per slab, such that
\[
 \int_{\mathbb R}\|v(a,\cdot)\|_{1,q}\,da<∞\qquad(1<q≤∞). \tag{1}
\]
Here the measure is **unnormalized** ds dΩ on the entire cone s≥1. The function v is the rate of incoming affine time per unit a, extended by zero before each launch. For a nonnegative function f with distribution m(h)=measure{f>h}, use
\[
 \|f\|_{1,q}^q=\int_0^∞ (h m(h))^q\,dh/h,\qquad
 \|f\|_{1,∞}=\sup_{h>0} h m(h).
\]
In contrast the same integral for q=1 is infinite by the positive initial window from B1. For a common short cap one needs a bounded L¹ integral *after averaging each block*. The weaker tests (1) hold even on the full unnormalized tail of complete Minkowski. The construction will also disprove (J) simultaneously for all disks on each datum. No perturbation, restriction on curvature, symmetry or assumption on the answer to W is used.

**CITED.** Use the smooth Cauchy temporal splitting of [Bernal–Sánchez](https://arxiv.org/abs/gr-qc/0401112). Write a spacetime point as (t,x) with x on the reference slice. A clock means increasing to the future with everywhere timelike gradient and Cauchy levels.

## 1. Why the ray measures can be divided

**PROVED.** Launch times tend to +∞ uniformly in angle. Indeed each outgoing generator from the compact sphere crosses each later t level, with crossing parameters continuous on the compact sphere by transversality. Their maximum is finite. Every incoming ray likewise crosses each higher t level since a future inextendible geodesic is future inextendible as a causal curve (a regular limit point would imply continuation by the compact length argument). Thus in a slab [n,n+1] the relevant labels lie in a finite compact cylinder. On its closed active region the map x(t,y) to the crossing position and the positive rate dλ/dt, λ incoming affine time, are smooth up to launch by finite ODE persistence. In particular the rates have a finite upper bound Cₙ there and spatial speeds are bounded in any fixed auxiliary metric. At a fixed t the pushforward μₜ of active label measure under the spatial map has no atoms.

**PROVED.** In fact fix the angular coordinate and vary s at fixed t. The spacetime derivative is J=Fₛ+X∂ₛλ. Its pairing with X is −1 by null geodesic variation from the normalized launch. It cannot vanish. A single point therefore has discrete preimages along each s line in the active set, also at launch by local continuation. Fubini proves the assertion, including caustics. This one-dimensional argument does not require the front to be embedded.

## 2. A finite compression on a slab

**PROVED.** On each [n,n+1] we can make the integral of the weak L¹ size over a smaller than any prescribed ε. Empty slabs require no change. Write M≥1 for a bound for the total relevant label measure and C≥1 for the bounds on rates and spatial speeds on this slab. Cutoffs and frequencies below may depend on the slab.

**PROVED.** For a large integer N set m=2ᴺ. There is a smooth, positive, periodic speed p on the phase circle with mean one, minimum ≥1/N, maximum ≤C₀m/N, and, uniformly for every phase θ,
\[
 \#\{0≤j<m:p(θ+j/m)>h\}≤C₀m/(Nh)\qquad(h>0). \tag{2}
\]
Here and below C₀ denotes absolute constants. Take (for N≥2) the constant 1/N plus a multiple of
\((m^{-2}+\sin^2 πθ)^{-1/2}\).
Its unscaled integral is comparable to log m by comparison to 1/(m⁻¹+dist(θ,ℤ)), so the multiplier is comparable to 1/N. The count follows by interval length times m plus two, absorbing the extra two up to the stated maximum. Write Hⱼ for periodic primitives of p(θ+j/m)−1, bounded by 2 by integration over a period.

**PROVED.** We explain precisely how to freeze the spatial partition on short subintervals. At a given old time t₀ divide μₜ₀ into m Borel pieces of equal mass and retain disjoint compact cores losing in total <M/(10m). The division exists even for singular measures: partition a compact support into sets of arbitrarily small mass using finite covers by small balls and absence of atoms, and successively add pieces below the desired remainder to approach the prescribed mass. Inner regularity gives the cores. Choose disjoint open neighborhoods with smooth compact cutoffs χⱼ, equal to one on a neighborhood of each core. Then each plateau has mass ≤2M/m and all labels not on plateaus together have mass <M/(10m) at t₀.

**PROVED.** Locally the same conclusion with bounds 3M/m and M/m holds for the crossing measures on **any** sufficiently close graph with small slope and height near t₀. Indeed for labels launched strictly before t₀ the crossed positions tend uniformly on compact active subsets to x(t₀,y) as graph heights approach t₀. A label with position in a core stays on its assigned plateau. The labels launched at precisely t₀ have measure zero: t(C(s,z)) has strictly positive s derivative. Labels newly active in a shrinking interval about t₀ have measure tending to zero. Dominated convergence or the compact core margins now prove the bounds. At slab endpoints the same argument is one-sided. A finite subcover and a sufficiently fine finite partition of the time interval assign one fixed family of cutoffs on each piece, valid even after sufficiently small graph displacements within that piece.

**PROVED.** On each such interval choose a smooth 0≤η≤1 vanishing near the endpoints and one off small end strips. With k sufficiently large set
\[
 t=T(a,x)=a+k^{-1}η(a)\sum_{j=0}^{m-1}χ_j(x)H_j(ka).
\]
This is the identity near all joints. The height and any prescribed finite spatial derivatives of the difference from the identity tend uniformly to zero with 1/k. The time derivative is
\[
 T_a=1+η\sum_j χ_j(p(ka+j/m)-1)+O(\|η'\|_∞/k).
\]
The supports are disjoint, hence Tₐ≥1/(2N) and Tₐ≤C₀m/N for large k. The graphs are spacelike, using compactness on the support, and strictly ordered. Since the graph heights differ from a by a uniformly bounded amount (take <1), inverting gives a smooth Cauchy clock globally. Along a ray
\[
 v=(dλ/dt)\,T_a/(1-d_x T\cdot dx/dt) .
\]
Take the spatial slopes small enough to keep the denominator ≥1/2. This also applies to incoming rays launched inside the slab.

**PROVED.** Where η=1 the plateau contribution to the weak L¹ size is ≤C₀CM/N by (2) and the measure bound per plateau. The remaining active labels have measure ≤M/m and speeds ≤C₀Cm/N, paying the same bound. On the end strips the crude cost is ≤C₀CMm/N. Choose N large first, then the total end strip length below 1/m, then k sufficiently large on each piece. This makes the integrated weak L¹ size <ε. High time derivatives of the lapse are unrestricted, an essential feature of this example.

## 3. The endpoint and the opposite proposal

**PROVED.** The integral of the strong L¹ size on this slab is a finite number Bₙ independent of the new clock since the endpoint slices are fixed. It is just the total affine time spent there. The pointwise inequality
\[
 \|v\|_{1,q}≤\|v\|_{1,∞}^{1-1/q}\|v\|_{1,1}^{1/q}
\]
follows from the distribution formula. Hölder gives the same interpolation of the slab integrals. Choose the target εₙ≤exp(−(|n|+1)²)(1+Bₙ)^{−(|n|+1)}. Summation proves (1) for every q>1 with **one** clock. Only finitely many negative slabs meet launches or their futures. At q=1, Tonelli gives the integral of A over the entire label set, infinite by B1 §7. On any fixed positive-area block the strong normalized cost is exactly (K), even when infinite. Thus the passage from all these subcritical bounds to the endpoint fails even with vacuum and control of arbitrarily many spatial derivatives of the slices. No claim about a clock satisfying an additional evolution equation is implied.

**PROVED.** After all launches of a block of measure m_B=b|U|, at least half its labels have v≤2‖v‖₁,∞/m_B by the distribution bound (or use a limit from above). Therefore
\[
 R_τ(b,U)≤\frac{4}{m_B}\int\|v\|_{1,∞}\,da .
\]
Here τ denotes the new clock. This proves the failure of the universal lower bound (J) in **every** development in the question. It includes Schwarzschild and Kerr when taken as globally hyperbolic developments with the stipulated ends. For a given datum it does not bound the supremum over clocks, much less the full scalar capacity.

**HEURISTIC stop.** The construction really does compress almost all reciprocal frequencies in the measured sense, for the entire data space. To obtain a stable failure from it one would have to keep the L¹ occupation bounded on arbitrarily late blocks on an open. That uncompressed quantity is exactly the mean affine lifetime. Once concentration has been allowed at all smaller norms, estimating this remaining term by assuming that average bound would assume a sufficient counterexample itself. No stable failure follows.
