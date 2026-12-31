# The resistance inequality and its falsification

**PROVED.** Use (I),(J) of [the report](REPORT_B2.md). Throughout, a Cauchy clock is smooth, has past timelike gradient, and its levels are Cauchy with range ℝ. The assertion (J) with the universal clock quantifier is false even if the slices equal standard time planes outside compact sets and their spatial slopes tend uniformly to zero.

## Flat vacuum

**PROVED.** Use inertial time t. Set C=(s,s z), L=(1,z), X=(1,−z)/2. Shifting the initial section or time origin by constants is immaterial. At time t≥s the ray is at x=(2s−t)z. For τ=t, e=1/2, R=∞ and D=0. This includes passage through the focal point.

**PROVED.** Fix a small angular disk U. Choose three disjoint closed smaller disks Uᵢ with positive measure. Choose smooth disjointly supported 0≤χᵢ≤1 on ℝ³, identically one on the radial ranges 1/20≤|w|≤3/2 over both ±Uᵢ, supported in 1/40<|w|<2. Take smooth one-periodic functions hᵢ of mean zero whose derivatives are ≥−1 and equal −1 on three respective closed phase arcs covering the period. For instance translate a nonnegative smooth bump of integral one supported in a third-period open interval, subtract one, and integrate periodically with mean removed. The three disjoint bump supports leave at least two inactive bumps at every phase.

**PROVED.** For all large level parameters a prescribe the slice
\[
 t=T(a,x)=a+(1-a^{-2})\sum_i χ_i(x/a)h_i(a).
\]
One subtlety is essential. Differentiation of the moving spatial cutoff costs O(1/a), larger than the desired minimum speed a⁻². Retain χᵢ(x/a) and use the following plateau estimate. For the displayed formula itself, bound |∇χᵢ|≤C√(1−χᵢ) from the bounded second derivatives and 1−χᵢ≥0. Replace 1−a⁻² by 1−K/a² for fixed sufficiently large K. Then on the support of any one cutoff, writing χ=χᵢ,
\[
 T_a≥(1-χ)+Kχ/a^2-C\sqrt{1-χ}/a-CK/a^3>0
\]
for large a by Young. Here the constant C is independent of K. Also |∇ₓT|≤C/a. Start the deformation at a large A by multiplying 1−K/a² by a smooth step θ(a/A) from zero to one on [1,2], with |θ'|≤C√(1−θ). The new leading gap is 1−θχ+Kθχ/a². The extra derivative is bounded by C√(1−θχ)/a and the same proof works on increasing K first, then A. Set T=a earlier. The bounded height difference, spacelike slopes and positive speed give a smooth foliation by Cauchy graphs since each inextendible causal curve has t unbounded in both directions. Invert to obtain τ.

**PROVED.** The last launch a₀ is 2b+O(1). For any a≥a₀ and large b a uniform fraction of s∈[b,2b] has
\[
 1/10≤|2s-a|/a≤ 7/5.
\]
Indeed for a≤5b the exclusion |2s−a|<a/10 removes at most a/10≤b/2, and for a>5b the lower bound holds throughout. The upper bound follows from a≥2b−O(1). The actual crossing has t=a+O(1). Thus a fixed fraction of the block lies in the plateaus for any chosen phase index i, by restricting z to Uᵢ. Choose an inactive bump. On this part Tₐ=K/a²+O(K/a³), ∇ₓT=0, and
\[
 e=(X^t-\nabla_x T\cdot X^x)/T_a ≥ c a^2/K .
\]
Consequently R≤C K/b→0 for this single clock, while the inertial value is infinite and all actual lifetimes are infinite. The mechanism survives normalization of the clock at spatial infinity. The lapse becomes small on different angular sectors in turn. This refutes the proposed universal (J), **not** (I) or the existence of a good clock.

## Stationary exact tests

**PROVED.** For Schwarzschild mass m>0 use the right exterior with standard t and r, r*=r+2m log(r/(2m)−1), f=1−2m/r. On t−r*=constant take L=f⁻¹∂ₜ+∂ᵣ, r=s+constant. The other radial null tangent at launch is X=(∂ₜ−f∂ᵣ)/2, with the correct pairing and parallel along L by the two null normal identities in the radial plane. On the incoming geodesic dr/dλ=−f(r_launch)/2 by Killing energy. Hence A=2r_launch/f(r_launch) in the black hole development ending at r=0. The exterior segment alone suffices for a cost O(1/b). For example taper as a function of advanced time minus twice r*, i.e. retarded time, over an interval of length b/4 after launch. On this segment r≥b/2 for large b, and the derivative of retarded time along X is f(r_launch)/f(r), uniformly bounded above and below. A compact cutoff can be chosen around the entire taper, with no cost on later rays by monotonicity of retarded time in the exterior and absence of return from the black hole. The ray-wise lower bound gives D of order 1/b.

**PROVED.** On any subextreme Kerr exterior take the outgoing cone from sufficiently large asymptotically Euclidean spheres and the parallel launch convention. We give the estimates needed to test D directly, avoiding any use of the principal null congruence as an outgoing hypersurface. In stationary asymptotically Cartesian coordinates at large r the metric perturbation is O(1/r) and Christoffels are O(1/r²). These follow by expanding the Boyer–Lindquist metric, with Δ=r²−2mr+a² and Σ=r²+a²cos²θ (here a denotes spin), or the Cartesian Kerr–Schild expression. The latter has perturbation 2mr³/(r⁴+a²z²) times a null form squared whose spatial part is ((rx+ay)/(r²+a²),(ry−ax)/(r²+a²),z/r). Here (x²+y²)/(r²+a²)+z²/r²=1. Differentiating gives the stated rates uniformly including the axes. On outward launches the initial spatial velocity is near the radial unit vector. Integrating the geodesic equation with r comparable to the initial radius plus affine distance improves this comparison by the small integrated Christoffels. The transported X remains bounded by the same integration. Thus at large s, r is comparable to s and t/s tends uniformly to a positive smooth-direction speed within an arbitrarily small fixed tolerance of one for sufficiently large initial radius and standard normalization. Only comparability and a uniform bound on X are needed below.

**PROVED.** For a small fixed c>0, each incoming ray exists with bounded speed for at least cb, uniformly for launches in the block, by the same ODE at r≳b. We detail a compact spacetime cutoff with no later recrossing cost. On the cone the launch times at fixed s need not agree. Write E(z)>0 for the conserved outgoing Killing energy, uniformly close to one. Then t=E(z)s+O(log s) uniformly by stationarity and the velocity bound. The incoming stationary energy is bounded above and below by positive constants. Hence dt/dλ is uniformly comparable to one in the exterior slab. A single time plane just beyond the latest launch need not work for the earliest launches. Instead take
\[
 u=t-|x| .
\]
On outgoing generators u=O(log s). Indeed the spatial velocity has a limit with Euclidean length E(z) by nullness and the energy, with error O(1/s) by the geodesic equation. On the incoming rays du/dλ is bounded below by a positive constant initially by the pairing with L and the O(log s/s) radial direction error, and stays so for cb by the ODE and small c. Use a smooth ramp from one to zero between u=c'b and 2c'b with c' sufficiently small. Localize to a compact exterior box containing these ray segments with margins.

**PROVED.** To prevent later recrossing replace u in the ramp by t−|x|+C log |x| for a sufficiently large fixed C. It is temporal at large radius by the inverse metric expansion. This replacement preserves the estimates just used. Any later return from r below a fixed large radius into the support box at time O(b) after the ramp would have to increase this temporal function again from the inner boundary. On that boundary t is increasing between exits and reentries provided the exterior time is a time function throughout the intervening region. For precision use Boyer–Lindquist t and Euclidean polar radius r there, for which g^{tt}<0 everywhere outside the outer horizon. The changes from the Cartesian exterior coordinates above are O(log r) in time with radial derivative O(1/r), and O(1/r) in radius. The outward crossing of the fixed inner cylinder therefore has larger t−r+C log r than the preceding inward crossing. A ray crossing the future event horizon cannot return to this exterior. Thus no recrossing contributes. The whole test costs O(1/b). This verifies (I)'s individual zero limit in Kerr. This construction tests an exterior time ramp, not every Cauchy slicing in the interior.

## Published vacuum singular exteriors

**CITED.** [Rodnianski–Shlapentokh-Rothman, §10, Lemmas 10.1–10.2](https://arxiv.org/pdf/1912.08478#page=107) use the initial outgoing surface u=−v²₀ in the notation here (the paper uses a fixed barred parameter), truncate at u=0, and describe transverse geodesics for every sufficiently large outgoing label leaving after the same finite affine interval. On the tail the chosen outgoing tangent is ∂ᵥ. Their pairing is −2. [Shlapentokh-Rothman, Theorem 1.3 and Remark 1.2](https://arxiv.org/pdf/2204.09891#page=6) emphasize the nonsmooth characteristic origin of the glued example.

**PROVED for the indicated exiting congruence.** Use the cited affine bound H in the paper's normalization as input, without deducing affine parametrization from the coordinate range alone. Halving its tangent makes the length 2H. Every compact cutoff on the truncated side equal to one at launch must then pay ≥1/(2H) by A3. If launch is an initial boundary use compact support relative to that boundary, with tests vanishing toward the missing side. The same calculation bounds any resistance defined by later common crossing levels by 2H. This is the opposite sign to the structural inequality for this congruence. The statement concerns the normals in Lemma 10.2. Neither equality with a B1 parallel choice on an arbitrary cut nor a lower bound for a whole block from a mere sequence of short rays is inferred. The example supplies no smooth unrestricted counterexample.
