# 18.0 A direct global reduction in the real AC problem

**PROVED.** We give a proof of the reduction needed in Section 20 using a local extension theorem at the center. We do not need to invoke a separate global completeness theorem in AC regularity.

## 18.1 Statement and conventions

Use the data $X$, coordinates and real uncharged equations of [Section 20](ROUND2_AC.md). Write $a=-\nu$, $\kappa=\lambda/F$ and $\Omega^2=4a\kappa$ in the regular exterior. Use the largest past-closed characteristic development determined from the cone with regular center. Work from the initial cone up to the end of the connected escaping exterior. More precisely let $U$ be the supremum of $b>0$ for which
\[
                     0\le u\le b,\quad u\le v<\infty
\]
is regular characteristic AC on compacts, with strict signs $a,\lambda,F>0$, and $r(u,v)\to\infty$ on every such outgoing ray. Regularity on the axis uses the continuous limiting quantities. Local uniqueness identifies these strips. We prove below that $U>0$. This exterior is determined irrespective of how one describes an interior trapped region.

**CITED convention.** [Singh, arXiv:2210.11325](https://arxiv.org/pdf/2210.11325), opened, Definitions 2.3–2.4 and (2.22). Use the transverse affine length criterion from Definition 2.4 on the escaping component. Normalize the incoming tangent by parallel translation along a fixed earlier escaping generator. Completeness means the lengths to the future end of the exterior tend to infinity as $v\to\infty$. In the finite case below even the full determined incoming rays have uniformly bounded length at large $v$. For general $X$ we use finite initial mass and an asymptotic scalar constant, without requiring a radiation limit. Section 18.5 gives an option imposing the radiation limit in Definition 2.3 as well.

**Theorem 18.** Define $a_\infty(u)=\lim_{v\to\infty}a(u,v)$ on $[0,U)$. These limits are positive and locally bounded. Completeness is equivalent to
\[
                    \int_0^U a_\infty(u)\,du=\infty .              \tag{18.1}
\]
In the incomplete case $U<\infty$, every triangle strictly before $U$ is regular, and no regular AC triangle with the given data extends beyond $U$. On $v=U$ one has $r\to0$ and $\gamma=\log((1/2)/\lambda)\to\infty$ as $u\uparrow U$. Thus all the geometric properties used in 20.2 hold.

**CITED inputs.** [An, Chen and He, arXiv:2612.33501](https://arxiv.org/pdf/2612.33501), opened, Theorem 1.1, Definitions 2.1 and 2.3, Appendix A as in 20.2. We use the local regular triangle theory, including uniqueness, and extension through the first candidate center point if the terminal Doppler exponent is bounded. The rectangle argument below uses only 20.3. There is no appeal to 20.4–20.7.

## 18.2 Large radius and finite rectangles

Let $M=\|f\|_2^2$ and $D_0=4M+1$. On the regular strips $0\le m\le M$ by integration from the axis in $v$ and from the top in $u$. The top $F$ is bounded below by a positive constant by 20.3, continuity and its limit one at infinity. Also
\[
 \partial_u\log\kappa=-\zeta^2/(ra),\quad
 \partial_u\log\lambda=-2ma/(r^2F),\quad
 \partial_v\log a=2m\lambda/(r^2 F).
\]
Thus $\kappa\le C$, $\lambda\le1/2$ and $a$ increases weakly in $v$. For $r\ge D_0$, integrating in $u$ and changing variable to radius gives
\[
            \lambda\ge\tfrac12\exp(-4M/r).
\]
On any ray once $r\ge D_0$ the increase of $\log a$ to any later point is at most $4M/D_0$ by the same calculation in $v$. This proves existence, positivity and local boundedness of $a_\infty$ on escaping strips. For uniformity take a single far cut beyond radius $D_0$ on the last ray of each compact strip. In particular $a(0,v)\kappa(0,v)$ is bounded above and away from zero for large $v$.

Here is a continuation observation. Given a compact regular region $0\le u\le b,\ u\le v\le d$ with $d>b$ and $r(b,d)>D_0$, the entire strip through $b$ exists and escapes. To see this solve (20.3) forward from $v=d$ and $u=0$. On any finite interval of strict existence, the mass bounds persist. In particular $r>D_0$, $F>1/2$, $\lambda\ge c>0$ and $a$ stays in a compact positive range by the preceding estimates. On each bounded rectangle the two equations for $\zeta,\theta$ have bounded linear coefficients. Their joint weighted supremum with weight $\exp(-N(u+v-d))$ is bounded by the edge supremum plus $C/N$ times that same joint supremum. Take $N>2C$. This gives uniform finite bounds up to any proposed finite endpoint. Integrating $\phi_v$ bounds $\phi$. The compact cutoff construction of 20.3 now extends the solution. Indeed solve the cutoff equations on a slightly larger rectangle with the prescribed edges, cutting off outside a larger compact range with a margin in all signs. Uniqueness identifies the known part and continuity keeps the cutoff inactive just beyond its endpoint. Thus no finite endpoint is possible, and $\lambda\ge c$ gives escape. Outgoing affine length diverges as well since $\Omega^2\ge 4a\lambda$ and $a$ has a positive lower bound on the late part of the ray.

To start, take a small closed regular center triangle ending at $d_1>0$ by the local theory. On $[0,b]\times[d_1,d]$ for $d$ fixed and $b<d_1$ sufficiently small one has regular existence from the top and the triangle. In detail use 20.3 with the regular ranges of the compact top edge and a cutoff with margin. As $b\to0$ the $u$ integrals are uniformly $O(b)$ and the left data converge uniformly to their corner values. The $v$ integral difference from the top is therefore $o(1)$ by the exponential integral bound on a fixed interval. Thus signs persist. Choose $d/2>D_0+1$ and $b$ small to get $r(b,d)>D_0$. The observation gives $U>0$.

## 18.3 Length and the last escaping label

At fixed $v$ an affine parameter satisfies $\Omega^2 du/ds=\text{constant}$ by the incoming geodesic equation. This formula also defines the parameter by quadrature for AC coefficients and solves the equation almost everywhere. Since the mixed base Christoffels vanish, $\partial_u$ is parallel along each outgoing generator. Hence the affine length from the top through any $b<U$ with $v>b$ is
\[
             \int_0^b \frac{a(u,v)\kappa(u,v)}{a(0,v)\kappa(0,v)}\,du .
\]
The lower bound on $\lambda$ at large radius and $\kappa\ge\lambda$ give a lower limit at least $c\int_0^b a_\infty$ with $c$ independent of $b$. This follows by Fatou since each fixed ray escapes. Thus (18.1) suffices for completeness. Any other fixed earlier ray works identically since its normalization stays bounded above and below at late $v$ and the omitted integral is finite.

Now suppose the integral is finite, equal to $A$. On $u<U$,
\[
 u/2\le v/2-r(u,v)=\int_0^u a(w,v)\,dw\le A .
\]
The left inequality follows by integrating $\lambda\le1/2$ from the axis. Thus $U\le2A$ and every sufficiently late cut $v=D$ has $r(u,D)>D_0+1$ uniformly. The lengths up to $U$ are uniformly bounded by $CA$ since $\kappa\le C$.

## 18.4 Why a regular center beyond this label is impossible

Suppose a regular triangle extends to some $d>U$. Fix $D>d$ as just above. On $[0,U)\times[d,D]$ one has $r\ge r(U,d)=:\rho>0$ by the triangle and the signs. Although $r$ need not be large here, the mass equation gives
\[
          F_v=-\theta^2/(\kappa r)+(1-F)\lambda/r\le CF/\rho .
\]
Integration backwards from $D$ yields $F\ge \tfrac12 e^{-C(D-d)/\rho}$. Integrating the $\log\lambda$ equation from the top using $\int_0^u a\,dw\le A$ gives a positive lower bound on $\lambda$. The $\log a$ equation and the regular left edge bound $a$ above and below. All other fields are bounded by the same weighted estimates as in 18.2. Hence the rectangle extends past $U$ by the cutoff argument, now increasing $u$ with left data supplied by the supposed triangle up to $d$. On $v=D$ the radius remains greater than $D_0$ through $U+\delta<d$ for some $\delta>0$. The continuation observation contradicts the definition of $U$.

Every compact segment ending on $v=U$ before $u=U$ is regular at positive radius by the definition of $U$. On this ray $r\le(U-u)/2$. If the nondecreasing $\gamma$ were bounded, the cited Theorem 1.1 would give exactly the forbidden larger triangle. Thus $\gamma\to\infty$. Even a regular closed triangle through $U$ would contradict this divergence by positivity of its limiting $\lambda$ at the center. In the characteristic domain with regular center no later outgoing label can be determined from the given cone. Its past would have to include this center point. Thus the length bound above is for the full determined portion and proves incompleteness.

## 18.5 Radiation limits

One may impose on $X$ that $T f(v)=-v\int_v^\infty f(w)\,dw/w$ have a finite limit at infinity, adding $\|T f\|_\infty$ to the norm. This space is complete by uniform convergence and pointwise identification from the $X$ norm. Subtract the asymptotic scalar constant. Then $T f=r\phi$ on the initial cone. For every compact escaping strip $\phi$ stays bounded at late $v$. Indeed $\int\theta^2\,dv\le2\sup\kappa\,M$ and $\int r^{-2}dv$ is uniformly bounded past a common large cut by the lower bound for $\lambda$. Integrate $\phi_v=\theta/r$ by Cauchy–Schwarz. On this strip $r\ge c v$ eventually and $a$ is bounded, so
\[
              (r\phi)_{uv}=r_{uv}\phi=-2ma\kappa\phi/r^2=O(v^{-2}).
\]
Integrating in $u$ shows that $r\phi$ minus its initial-cone value has a finite limit on each escaping ray. The mass has a finite limit by monotonicity. Thus all three limits of Singh's Definition 2.3 hold in the shifted scalar convention. The perturbation (20.1) has $T$ norm $O(|\tau|h)$ because the integral vanishes off its support and $v/V$ is bounded there. Hence Theorem 20 also holds in this finer topology with the same optional fractional norms and endpoint constraint.
