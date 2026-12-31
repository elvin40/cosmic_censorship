# 130.0 Infinite pasts on a putative weak failure cap must be sparse

**PROVED under stated inputs.** Use the unrestricted asymptotically flat vacuum class of 77 with an early cone, the launch bounds and the small regular observation hypotheses of [99](ROUND10_LIMIT.md) through budget $T>1$. Assume on a fixed open cap $U$ that $A(s,z)\le T-1$ for all large launch radii. Assume these late launches are in the future of the Cauchy slice $\Sigma$ (one may equally use a Cauchy slice to whose future the compact launching sphere lies). Put
\[
 \lambda(s,z)=\lim_{t\uparrow A(s,z)}d(\Sigma,F(s,z,t)),
 \qquad E=\{(s,z):\lambda(s,z)=\infty\},
\]
where $F$ follows the inward affine generator. This limit exists by monotonicity. For every relatively compact subcap $U'\Subset U$ there is a constant $C$ such that for all large $b$,
\[
       \int_b^{2b}\!\!\int_{U'} {\bf1}_{E}\,d\Omega\,ds
                         \le C/b .                              \tag{130.1}
\]
Thus the relative fraction in this launch window is $O(b^{-2})$. For almost every direction in $U$ the total radial length of infinite-separation launches on the tail is finite. No global or near-terminal injectivity of the incoming sheets or inextendibility at any regularity is assumed. The proof also gives a finite, truncated version below.

Infinite separation implies infinite four-volume of the union of chronological pasts above $\Sigma$, by (98.2) and the fixed positive-area initial patch argument in 98.2. No converse for null approaches is used.

## 130.1 Differential and volume bounds

All calculations take place on the regular parameter domain $0<t<A(s,z)$, with the pullback metric. In the notation of (99.2), a tangent $V=(s',\xi,t')$ has $\alpha=s'-\zeta(\xi)$, $D=s|\xi|$ and satisfies
\[
 c D^2-C H\alpha^2\le g(V,V)+2\alpha t'\le C D^2+C H\alpha^2 ,
                   \quad H=1/(s\log^2s).
\]
Also $g(V,\partial_t)=-\alpha$ and $|\zeta(\xi)|\le C D$. Volume measure is comparable with $s^2 ds\,d\Omega\,dt$ since in the basis $\partial_s,\partial_t$ and angular directions adjusted by adding $\zeta(\xi)\partial_s$, the last two vectors span a uniformly comparable screen of size $s$, and $\partial_t$ is null and pairs to $-1$ with $\partial_s$. This also gives local invertibility of $F$.

For future causal $V$, $\alpha\ge0$ and
\[
     t'\ge c_1 D^2/\alpha-C_1 H\alpha,\qquad
     d\sigma(V)\ge c_2(\alpha+D+|t'|),\qquad \sigma=s+B t      \tag{130.2}
\]
for fixed sufficiently large $B$ and large $s$. Indeed $s'\ge\alpha-C D$, and half the $B t'$ term absorbs $C D$ and leaves a positive multiple of $D$ by completing a square and taking $H$ small. Use $t'\ge-C_1 H\alpha$ for the remaining part. At $\alpha=0$ the vector is proportional to $\partial_t$ with nonnegative coefficient, giving the second estimate directly.

Write $u=d(\Sigma,\cdot)\circ F$ and let $N$ be the lift of the future maximizing unit normal at differentiability points. By 128.1, $du=-g(N,\cdot)$ almost everywhere. Hence $\alpha(N)=\partial_t u$. In addition $W=\partial_s+\partial_t$ is uniformly timelike in these scaled components for large $s$, future by the pairing with $\partial_t$. Thus
\[
               d\sigma(N)\le C\,du(W).
\]
To check uniformity take $\alpha+D+|t'|=1$ for a causal vector. The allowed matrices in scaled components lie in a compact set after closure by the quadratic estimates, polarization and determinant bound. The future timelike $W$ has strictly negative pairing with every such normalized future vector, with a uniform gap by compactness.

The regular domain has an initial interval on every line of $W$ in the range of parameters used. Indeed a past lift along such a line from a regular point cannot encounter a missing point before reaching $t=0$ or the label cutoff. At any proposed stop the launches lie in a fixed compact regular set, all ray segments to the lifted path are in a compact diamond bounded in the future by the starting image, and the parallel velocity bound there gives continuation as in 116.1. This proves the interval assertion. Since $u$ is locally Lipschitz and increasing on these lines, for every fixed finite radial window $I$ and cutoff $M>0$,
\[
             \int_{s\in I,\ z\in U} {\bf1}_{u<M}\, d\sigma(N)\,d\mu
                          \le C_I M .                           \tag{130.3}
\]
Use $s-t,z$ to label the lines, integrate the derivative of $\min(u,M)$ on each interval, and use the volume comparison. Here and below all sheet integrals are over regular parameters only.

## 130.2 The flux inequality on a sheet

For nonnegative smooth $\varphi$ supported within a compact range of the tail labels inside $U$, vanishing near $t=0$ but allowed up to missing points,
\[
        \int {\bf1}_{u<M}\,d\varphi(N)\,d\mu
          \ \ge\ -3\int {\bf1}_{u<M}\,\varphi/u\,d\mu .           \tag{130.4}
\]
Assume bounded $\varphi$ and first derivatives for the fixed window. In the regular interior this is (128.3) for linear $b$, localized through the local isometry by a partition of unity. To extend to the frontier one may push tests directly to the spacetime as a sum over sheets with multiplicities. Here is the detailed argument. On the indicated compact parameter range any sequence leaving the regular domain through a missing point escapes compact sets under $F$, by the same compact-diamond argument as above. Therefore over a compact interior spacetime set the test support is contained in a compact regular parameter set. Each image point has only finitely many supported preimages by local inversion. Locally one may sum over finitely many inverse branches since no new supported preimages can approach it from outside these neighborhoods. Thus the sum is smooth and nonnegative. Integrals of the summed test and the absolute first derivative terms are finite in the necessary weighted sense by (130.2)–(130.3), with $u$ bounded away from zero on the support by compactness of the launches and monotonicity. Change of variables with multiplicity follows by a countable partition into injective pieces. Apply the normal-coordinate proof of 128.1 to this possibly noncompact test. It vanishes near the initial surface in the sense of a positive lower time-separation cutoff, and the dropped final term on every normal is nonnegative, so the same integrability suffices. This proves (130.4).

## 130.3 A cutoff that pays for angular drift only once

Choose a smooth $0\le d(z)\le1$ equal to zero near $\overline{U'}$ and one off a compact subset of $U$. Use $S$ large and $\beta>0$ small. There exists an increasing $h$ with $h(S)=0$ and
\[
             h'=C_3(\beta H+\beta^{-1}s^{-2}),
       \qquad d(d(z)+h(s)+\beta t)(V)\ge0
\]
for all future causal $V$ on $s\ge S$. Indeed the derivative is bounded below by
$(h'-\beta C_1 H)\alpha+\beta c_1 D^2/\alpha-(C h'+C/s)D$.
Take $C_3$ sufficiently large to absorb the $1/s$ term by the positive terms using the square inequality, then $S$ large to absorb $C h'$ since $h'/\beta$ becomes small. The case $\alpha=0$ follows directly. Take $\beta T<1/8$ and then $S$ so large that $h(\infty)<1/8$. Let $\chi$ be a smooth nonincreasing cutoff one below $1/4$, zero above $1/2$, between zero and one. Then $\chi(d+h+\beta t)$ is one throughout the desired angular region and has nonpositive derivative along $N$.

Multiply this cutoff by a smooth left cutoff increasing from zero to one on $[S,S+1]$, by a smooth nonincreasing right cutoff $\eta(\sigma/b)$ equal to one below $1/2$, zero above 4, with $\eta'\le-c_4<0$ throughout $[1,3]$, and by a smooth bottom cutoff rising from zero to one on $[\epsilon,2\epsilon]$. Use their product in (130.4). For each fixed large $b$ choose $\epsilon$ small enough that $t\le 2\epsilon$ is regular on the compact label support. This costs a finite constant depending on $b$ in (130.4), independent of $M$, by local regularity. The right side is bounded in absolute value by another such constant by the volume comparison. The left cutoff derivative costs at most $C_S M$ by (130.2)–(130.3), independent of $b$. The angular cutoff contributes no positive term. For $s\in[b,2b]$, $\sigma/b\in[1,3]$ for large $b$. Thus
\[
 \frac{c}{b}\int_b^{2b}\!\int_{U'}s^2
    [\min(M,\lambda(s,z))-\min(M,u(s,z,2\epsilon))]\,d\Omega\,ds
                      \le C_S M+C_b .
\]
Here we used $d\sigma(N)\ge c_2\partial_t u$ and integrated in $t$. Divide by $M$, take $M\to\infty$ at fixed $b$, and use dominated convergence. Since $s^2\ge b^2$ the result is (130.1). Sum it over dyadic $b$ and use Fubini on an exhaustion of the cap.

**HEURISTIC limit.** Divergence along one incoming generator is stronger than divergence along regular parameters approaching some missing point, as in 116. Even a dense countable family of exceptional directions would leave (130.1) intact. It also permits large finite terminal times growing without bound at infinity.

## 130.4 Arbitrarily short tilted windows and timelike traces

**PROVED under the same inputs.** The following strengthening measures even missing points above a jump. On the same tail, let $a(\rho,z)$ be the first missing time along $(s,z,t)=(\rho+t,z,t)$ from zero. It is positive by regularity and at most $T-1$ by the cap assumption. Let $E_W$ denote infinite terminal separation there. On a sufficiently late interval of the real line the two pushforwards restricted to labels in $U'$ obey
\[
 (s+B A)_*(s^2{\bf1}_{E}\,ds\,d\Omega)\le C_S\,d\sigma,\quad
 (\rho+(B+1)a)_*(\rho^2{\bf1}_{E_W}\,d\rho\,d\Omega)\le C_S\,d\sigma .
\]
Use the left and angular cutoffs of 130.3 and the bottom cutoff there on the new fixed compact range of labels. For the right cutoff take $\int_\sigma^\infty \psi(v)\,dv$ for any nonnegative smooth compactly supported late test. In (130.4) the left-cutoff cost is at most $C_S M\int\psi$, and the terms bounded independently of $M$ disappear after division by $M$. The remaining integral bounds the integral of $\psi(\sigma)d\sigma(N){\bf1}_{u<M}/M$ over the inner cap away from the bottom. On each vertical, the measures $ {\bf1}_{u<M}\partial_t u\,dt/M$ converge weakly up to the terminal parameter to $ {\bf1}_E\delta_A$. Indeed the total mass converges by monotonicity and the mass on any shorter interval tends to zero. Use $d\sigma(N)\ge c\,\partial_t u$ and Fatou's lemma. For the other inequality use $d\sigma(N)\ge c\,du(W)$ since $du(W)\le C(\alpha+D+|t'|)$ by the bounded scaled metric coefficients and (130.2) controls that sum. Integrate along the timelike lines, where $s^2\ge\rho^2$ and $ds\,dt=d\rho\,dt$. The same argument works since each such line stays regular until its first missing point, with the auxiliary cutoffs equal to one at the tested late endpoints in the inner cap. The estimates for all nonnegative tests prove the measure assertions by approximation.
