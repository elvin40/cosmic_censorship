# 99.0 A limiting cut with a common modulus on the open cap

**PROVED under stated inputs.** Work with any end of any smooth vacuum data of [77](ROUND8_SETUP.md) with the specified outgoing cone. Fix an integer $T>0$ and the launch bounds of [86](ROUND8_ALARM.md) for $s>S_0>e^2$ with uniform constants. Write $a_s(x)=\min(T,A(s,x))$ and let $d$ be round angular distance. Assume absence of both regular observations (86.1), (86.2) at this budget throughout the tail at one sufficiently small fixed threshold $\epsilon>0$. Equivalently the assumptions used are
\[
   w\le\epsilon,\qquad p\le\epsilon\sqrt H,\qquad q\le\epsilon H,
   \qquad \int_0^{\min(T,A)}|R|_{\rm frame}\le s,
   \qquad H(s)=1/(s\log^2s).
\]
The notation for $w,p,q$ and the parallel frames is that of [80.4](ROUND8_ACTION.md). Then $a_s$ tends uniformly to a continuous angular function $f_T$. Uniformly for sufficiently large $S$ and $0<d(x,y)\ll1$,
\[
 \sup_{2S\le b\le4S}\|a_b-a_S\|_\infty\le \frac C{\log^2 S},
 \qquad \|a_S-f_T\|_\infty\le\frac C{\log S},
 \qquad |f_T(x)-f_T(y)|\le\frac C{\log(1/d(x,y))}.
\]
Each constant and onset depends only on $T$, the launch constants and $S_0$. The $a_s$ themselves are assumed only lower semicontinuous. No injectivity of the incoming ray map is assumed.

## 99.1 Two inequalities from the light cones

All constants below are uniform under these hypotheses. For $b\in[2S,4S]$ and sufficiently large $S$, we prove that there are $0<L<U$ and $e(S)=C/\log^2 S$ with
\[
 \inf_z\{a_S(z)+LS d(z,x)^2\}-e(S)
 \ \le\ a_b(x)\ \le\
 \inf_z\{a_S(z)+US d(z,x)^2\}+e(S).                     \tag{99.1}
\]

Along an inward ray let $X$ denote its velocity. For the Jacobi variation $Y$ at fixed inward time, induced by a launch tangent $(s',\xi)$, put $D=s|\xi|$, $\alpha=s'-\zeta(\xi)=-g(Y,X)$. From 86.1 of that file, for some $c_0,C_0>0$,
\[
 c_0D^2-C_0 H\alpha^2\le g(Y,Y)\le C_0D^2+C_0 H\alpha^2.     \tag{99.2}
\]
Indeed in $Y=\alpha L_{\rm out}+\beta X+Z$ one has $|Z-Z_0|\le C_T[(w+1/s)D+p|\alpha|]$, $|\beta|\le C_T[(1/s+p)D+(q+p^2)|\alpha|]$. The initial screen vector has norm comparable to $D$. Take $\epsilon$ small and $S$ large, use $g(Y,Y)=|Z|^2-2\alpha\beta$, and absorb the mixed term by a small multiple of $D^2$ and a constant times $H\alpha^2$, using $1/s^2\le H$ for large $s$. These estimates pass to the terminal values at a contact by the full curvature bound and [84.1](ROUND8_CONTACT.md).

For the upper inequality take a shortest round angular path from $z$ to $x$ at constant speed $d(z,x)/(b-S)$ parametrized by $s\in[S,b]$. For $U\ge1$ only $S d(z,x)^2\le T$ matters. Then $D\le4\sqrt{T/S}$, and $1/2\le\alpha\le2$ by the launch tilt bound. By (99.2), $g(Y,Y)/(2\alpha)\le C_1(D^2+H)$. Hence
\[
 a_b(x)\le a_S(z)+ C_1\int_S^b (D^2+H)\,ds.
\]
For clarity, repeat 80.1 with $s$ as parameter. If the inequality fails, subtract from the truncated lifetime along this path the primitive from $S$ of $C_1(D^2+H)+\eta$ for a sufficiently small $\eta>0$. At its rightmost minimum before $b$ the lifetime is below $T$. Starting at that lifetime and then following the primitive increments gives times strictly below the lifetimes thereafter. Decrease the whole lifted curve by a small positive inward time, keeping times positive. This gives regular future timelike curves since $g(X,Y)=-\alpha<0$ and $X$ is null. The limiting final point is regular, while the starting points approach a missing ray endpoint. This contradicts the compact diamond and continuation argument of 80.1. Finally $\int D^2 ds\le16 S d(z,x)^2$ and $\int H ds\le(\log4)/\log^2 S$ on this interval. Increase $U$ as needed.

## 99.2 The lower inequality uses vacuum

Choose $\kappa>0$ sufficiently small, and put
\[
 K(s)=\frac{\kappa}{1/s-1/b+1/(2b)},\qquad S\le s\le 3b/2 .
\]
Thus $K(S)\ge\kappa S$, $K(s)\le 4\kappa s$, and $K'=K^2/(\kappa s^2)$. Let $h(S)=0$ and $h'=B H$ plus a nonnegative smooth bump supported inside $(b,3b/2)$ with integral $2T$ and supremum at most $C T/b$. Use a fixed smooth bump rescaled in that interval. Choose $B$ sufficiently large depending only on (99.2). Then $h(b)\le B(\log4)/\log^2 S$.

If the lower inequality fails with $L=\kappa$ and $e(S)\ge h(b)$, the lower semicontinuous function
\[
                 a_s(z)+K(s)d(z,x)^2+h(s)
\]
on the compact angular cylinder attains a value at $(b,x)$ strictly below its infimum on the initial sphere, hence below $T$. On the final sphere it exceeds $T$. A minimum $m$ therefore occurs in the interior with $a_s(z)=A(s,z)<T$ and $d(z,x)^2<T/K(s)$, well inside the smooth range of squared distance. The function $\phi=m-K d^2-h$ supports the lifetime from below, positive and below $T$ locally. At this contact put
\[
      r=2K d/s,\qquad j=K'd^2+h'=r^2/(4\kappa)+h'.
\]
Here $j\ge B H$ and $j=O(1/S)$ since $K d^2\le T$ and $K\le4\kappa s$. Differentiating and using $|\zeta(\xi)|\le C D$ gives $|d\phi+j\alpha|\le(r+Cj)D$. Consequently
\[
 g(Y+X d\phi,Y+X d\phi)
 \ge c_0D^2+(2j-C_0H)\alpha^2-2(r+Cj)D|\alpha|.
\]
Choose $B>C_0$ and $\kappa$ so small that $2\sqrt\kappa<\sqrt{c_0}/2$. Then $r+Cj\le(2\sqrt\kappa+C\sqrt j)\sqrt j<\sqrt{c_0j}$ for all sufficiently large $S$. This form is positive definite. The local full curvature integrals through the supporting graph are bounded by the nearby launch radii. This contradicts the vacuum contact theorem [84](ROUND8_CONTACT.md) with [85](ROUND8_SHEETS.md), proving the lower bound. Take the larger error constant for the two bounds.

## 99.3 Contraction on successive angular scales

Set $c=L/4$ and
\[
       P_S=\sup_{x,y}\{a_S(y)-a_S(x)-cS d(x,y)^2\}.
\]
Then $0\le P_S\le T$. For every $z$ the upper estimate at $b=2S$ gives
\[
 a_{2S}(y)\le a_S(z)+e(S)+USd(z,y)^2.
\]
Using the upper estimate instead with starting point $y$, and then the definition of $P_S$, gives the same inequality with the last term replaced by $P_S+cS d(z,y)^2$. Weight this second inequality by $\rho$ and the first by $1-\rho$. Choose $0<\rho<1$ close enough to one that $\beta=(1-\rho)U+\rho c\le 2cL/(2c+L)$, possible since $2c<L$. The triangle inequality and weighted Cauchy inequality give
\[
                  \beta d(z,y)^2\le Ld(z,x)^2+2c d(x,y)^2 .
\]
Taking the infimum in $z$ and using the lower estimate at $x$ yields
\[
                         P_{2S}\le\rho P_S+2e(S).
\]
Iterate backwards until $S/2^n$ lies in a fixed starting dyadic interval above the onset. For the first $n/2$ terms the errors are bounded by $C/\log^2 S$ times a summable geometric weight. The remaining bounded terms and starting value contribute $O(\rho^{\lfloor n/2\rfloor})$. Hence $P_S\le C'/\log^2 S$.

Since $L>c$, (99.1) gives $a_S(x)-P_S-e(S)\le a_b(x)\le a_S(x)+e(S)$. This proves the first assertion. Every $b\ge2S$ is reached by doubling $S$ repeatedly and using a final ratio in $[2,4]$. The sum of errors is at most $C\sum_{j\ge0}(\log S+j\log2)^{-2}\le C'/\log S$. This gives uniform Cauchy convergence and the second assertion. Finally $|a_S(x)-a_S(y)|\le P_S+cS d(x,y)^2$. Set $S=1/d(x,y)$ and compare both values to the limit to obtain the stated modulus.

## 99.4 What a counterexample would have to supply

Under the conditional open cap conclusion of [95](ROUND9_PATCH.md), use the time budget $T$ one unit larger than the cap bound. The common estimates of 95.2 can be imposed after shrinking the open and enlarging the cutoff, taking the threshold as small as required above. Every datum there must have a continuous limiting cut on the entire sphere, with common convergence rate and modulus, and with $f_T\le T-1$ on the cap. At a single datum satisfying the hypotheses for every integer budget, the cuts agree under truncation by uniform convergence. They thus specify one continuous extended lifetime function into $[0,\infty]$ in its order topology. A finite limit anywhere gives an angular open patch of bounded lifetimes at every sufficiently large launch, by continuity and uniform convergence for a larger budget.

**HEURISTIC.** This excludes a purely oscillatory or angularly discontinuous limiting mechanism under fixed small curvature observations. A constant finite lifetime is compatible with (99.1). It remains to use an input beyond the two comparison inequalities to exclude a finite cut or realize it stably in smooth vacuum.
