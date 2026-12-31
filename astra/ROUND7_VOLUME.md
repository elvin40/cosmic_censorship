# 73.0 A concentration law without echoes

**PROVED using 61 and 71.2.** Use the full smooth spherical massless data space of [58](ROUND5_PHOTONS.md). For any measurable rotation-invariant nonnegative part of the initial distribution transported on the same metric, dominated by the full distribution, write $g$ for its brightness as in [71](ROUND7_RECURRENCE.md). Call its initial reduced area finite if the set where its $B$ of 71.2 is positive has finite $dr\,dp$ measure. This holds for particles with $\ell\ge\ell_0>0$ by compact initial support.

For $R>0$ and $1/2<u<1$, $-1<x<1$, set
\[
                   D_R(t,u,x)=8\pi^2(Ru)^2g(t,Ru,x).
\]
Then uniformly over the **entire regular lifespan**, for a finite-area part,
\[
 \lim_{R\downarrow0}\sup_{t<T_*}
     |\{(u,x):D_R(t,u,x)>0\}|=0. \tag{73.1}
\]
The measure is ordinary Lebesgue area. No gap, pointwise stress bound, self-similarity or assumption on the number of times each particle turns is required.

In particular, if the full distribution has finite area and for each finite $T$ the functions $D_R(t)$ for $R<1$, $0\le t<\min(T,T_*)$ are uniformly integrable on this rectangle, the polar evolution is global and future null infinity is complete. Uniform integrability means their integrals over sets of small area tend uniformly to zero. A sufficient single estimate is
\[
 \sup_{0<R<1,\ t<\min(T,T_*)}\int D_R\log(2+D_R)\,du\,dx<\infty. \tag{73.2}
\]
The same conclusion holds without finite full area if these estimates hold on every fixed sector $\ell\ge\ell_0>0$ and
\[
 \lim_{\ell_0\downarrow0}\limsup_{R\downarrow0}
 \sup_{0\le t<\min(T,T_*)}
 \int D_R^{\ell<\ell_0}(t)\,du\,dx <3/112 \tag{73.3}
\]
for each finite $T$. Superscripts restrict the defining integral. The estimates are conditional and the limit in (73.3) is **not** known from smooth data.

## 73.1 Proof

Use the canonical variables of 71.2. The conversion at fixed time is
\[
 p=\frac{e^\lambda x}{r\sqrt{1-x^2}},\qquad
 dr\,dp=\frac{e^\lambda}{u(1-x^2)^{3/2}}du\,dx\ \ge\ du\,dx .
\]
Transport on every regular slab is injective and preserves this area and the value of $B$. This applies also to a measurable angular sector by conservation of $\ell$. A nonradial orbit cannot reach the center on a regular slab. Write $V(a)$ for initial area where $0<B\le a$. For finite occupied area $V(a)\to0$ as $a\downarrow0$ by continuity from above. Therefore the projected area on the rectangle with $0<B\le a$ is at most $V(a)$, even when momentum support grows.

On $B>a$ we have $D_R=8\pi^2B/[r^2(1-x^2)^2]\ge8\pi^2a/R^2$. But the integral of $D_R$ is at most $1/2$. Indeed by $m_r=4\pi r^2\rho$ and the azimuthal integral $2\pi$, the full integral is exactly $(m(t,R)-m(t,R/2))/R$ and $2m(t,R)<R$. Thus the total occupied area is at most $V(a)+R^2/(16\pi^2 a)$. Taking $a=R$ proves (73.1).

Uniform integrability now forces the whole shell integral to tend to zero uniformly for the indicated part. To see the logarithmic test, for a subset of area $s$ split at height $L$. Its integral is bounded by $Ls$ plus the bound in (73.2) divided by $\log(2+L)$. Take $L$ large then $s$ small. For a split into low and high angular momentum, first fix the cutoff making the upper limit in (73.3) strictly smaller than $3/112$. The high part has vanishing shell integral by (73.1). Thus in either case the total shell integral is bounded by some $b<3/112$ for all small radii and all times under consideration. Telescoping the shells gives $m(t,R)/R\le b\sum_{j\ge0}2^{-j}=2b$ by regularity at zero. Hence $2m/R<3/28$. Apply 61 and then 59.3. This proves the assertion.

## 73.2 What this says about reuse of the same particles

**PROVED.** For a finite-area gas, if $T_*<\infty$, arbitrarily small shells with integral at least $3/112$ must occur by the same telescoping argument and the terminal-cylinder assertion of 61. On these shells the integrals in (73.2) necessarily diverge along a sequence, even after removing any fixed upper bound on $D_R$ from consideration. More explicitly, if the occupied area is $s$ and the mass integral is $b>0$, convexity of $x\log(2+x)$ gives the lower bound $b\log(2+b/s)$ by averaging on the occupied set. Removing the part below a fixed height $L$ costs at most $sL\log(2+L)$. Thus persistent collapse in this regime requires increasing concentration in the joint radius and direction variables.

**HEURISTIC.** Conservation of reduced area controls how much of a shell can be occupied. It cannot bound the shell mass from above when density grows on sets of vanishing area. Liouville conservation alone does not give (73.2), because $D_R$ has an inverse-square factor relative to transported $B$. In particular the argument leaves open the possibility that successively smaller subsets carry the required mass.
