# 28.0 Uniform ordering of multiscale amplitudes

**PROVED.** This file uses the real massless spherical equations and [Theorem 7](LEMMA_7_VERTEX.md) of round one. There is no genericity assumption or cosmological constant.

## 28.1 Statement

Use physical initial radius $v=r(0,v)$, with vertex $u=v=0$ and center $u=v$. Specify $\alpha=\partial_v(r\phi)/r_v$ initially by $\alpha(0,v)=s h(v)$ for $s>0$, $h$ smooth on $[0,V]$ and constant near zero. This is also a line of data in $r\phi_v$ by subtraction of the radial mean. A fixed additive scalar constant is immaterial. Write $\lambda=r_v$, $K=-\log\lambda$ as in the question. This $K$ is different from the transfer lapse in Section 27.

**Theorem 28.** There exist absolute constants $c>0,C$ such that if $e=s\sup_{0<v\le V} v|h'(v)|\le c$, then at every $0\le U\le V$
\[
                     s\partial_s K(U,V)\ \ge\ (2-Ce^2) K(U,V).
\]
In particular $K$ is nondecreasing on this amplitude range and strictly increasing if $U>0$ and $h$ is nonconstant on $[0,V]$. The same applies simultaneously at smaller endpoints. There is no smallness assumption on the total variation or the number of scales. A bound below by a power close to two does not give the sharper inequality asked for.

## 28.2 Equations and linearization

In the proof write $x=u,t=v$. For functions on a slice let $P$ denote the running mean on $[x,t]$ with weight $\lambda\,dt$. Thus $r=\int_x^t\lambda$, $\phi=P\alpha$, $q=\alpha-P\alpha$, $F=1-2m/r$. Put $D=-r_x/F$ and $M=-(\log\lambda)_x$. Then
\[
 D(x,t)=\lambda(x,x)\exp\int_x^t\lambda q^2/r,\quad
 M(x,t)=r^{-2}\int_x^t\lambda D q^2,\qquad
 \lambda_x=-\lambda M,\quad\alpha_x=Mq .
\]
Indeed $(\log D)_t=\lambda q^2/r$ and $(2mD)_t=\lambda D q^2$ by the constraints. The mixed equation gives $M=2mD/r^2$. Here and below integration along a cut uses the running argument unless the endpoint is specified. Theorem 7 gives $1/2\le\lambda\le1$, $|\alpha_t|\le2e/t$ and $|q|\le C e d$, $d=(t-x)/t$, by radial averaging of the derivative bound.

Let a dot denote $s\partial_s$. On compact triangles the parameter derivative exists in the slice $C^1$ norm. Indeed the integral equations in 7.3 consist of bounded multilinear operations there, including the removable quotient described there, and smooth compositions with denominators bounded away from zero after averaging. Differentiating gives bounded continuous linear operators along each local solution. Difference quotients of the integral equations converge by the integral majorant inequality since the coefficients averaged along segments between the two solutions converge uniformly to the derivative. Use finitely many local steps for the compact triangle and leave a margin in Theorem 7. The flat initial subtriangle is common to all amplitudes.

Define
\[
 W=\dot{\log\lambda},\quad Z=\dot\alpha-\alpha,\quad
 R=\dot q-q=Z-PZ-P[W(\alpha-P\alpha(t))],\quad T=\dot{\log D}.
\]
In the bracket $P\alpha(t)$ is constant at its endpoint value. Direct differentiation gives
\[
 \begin{aligned}
 W_x&=-\dot M,\qquad Z_x=MR+\dot M q,\\
 T(x,t)&=W(x,x)+\int_x^t\frac{\lambda}{r}
               [(2+W-PW)q^2+2qR],\\
 \dot M(x,t)&=r^{-2}\int_x^t\lambda D
           [(2+W+T-2PW(x,t))q^2+2qR].
 \end{aligned}                                                     \tag{28.1}
\]
In the last line $PW(x,t)$ is the endpoint value, since $\dot r/r=PW$.

## 28.3 Pointwise bounds

The case $e=0$ is flat. Bootstrap for positive $e$ the bounds
\[
 |W|\le(x/t)^{1/2},\quad |Z|\le e(x/t)^{1/2},\quad |Z_t|\le e/t .
\]
They start strictly for small $x>0$ by smooth dependence, zero initial values and the common flat corner. Then $|R|\le C e\min(d,\sqrt{x/t})$. For $t\le2x$ use the two derivative bounds to estimate oscillation. For $t>2x$ integrate the bounds on $W,Z$ against $|\alpha(w)-P\alpha(t)|\le C e(1+\log(t/w))$ for the $W$ term, and against one for $Z$. The rescaled integral of $z^{-1/2}(1+|\log z|)$ on $(0,1)$ is finite. Thus
\[
 D\le C(t/x)^{Ce^2},\qquad |T|\le1+C e^2(1+\log(t/x)).
\]
These follow by integration using $r\ge(t-x)/2$, with the factor $d$ near $x$. With $\kappa=1/4$ and small enough $e$,
\[
 |M|+|\dot M|\le C e^2(t/x)^\kappa d/t,\qquad
 |M_t|+|\dot M_t|\le C e^2(t/x)^\kappa/t^2 .
\]
Indeed in the integrals use $d(w)\le d(t)$, and absorb the logarithm and the small power into $(t/x)^\kappa$. Differentiate the endpoint, the factor $r^{-2}$ and the endpoint $PW$, whose derivative is $\lambda(W-PW)/r$. Each differentiation loses at most a factor $C/(t-x)$. Also $q_t=\alpha_t-\lambda q/r$ and $R_t=Z_t-\lambda(R+(W-PW)q)/r$ are $O(e/t)$. Integrating (28.1) and the differentiated $Z_x$ equation from zero improves each bootstrap bound by a factor $Ce^2$, since $\int_0^x(t/y)^\kappa dy\le C t\sqrt{x/t}$. Continuation closes the estimates. In particular
\[
                 W\ge-C e^2,\quad |W|\le C e^2,\quad T\ge-C e^2 .
\]
For the last inequality retain the nonnegative square term in (28.1). The error integrates absolutely since $|q R|/r\le C e^2\sqrt{x/t}/t$.

We need the comparison $D(x,t)\le C D(y,t)$ for $0<y\le x\le t$. Integrating the original equations as just above gives $\lambda(x,w)=1+O(e^2\sqrt{x/w})$, $\alpha(x,w)=s h(w)+O(e^3\sqrt{x/w})$. For $w\ge2x$,
\[
 q(x,w)=s h(w)-w^{-1}\int_0^w s h(z)dz+O(e\sqrt{x/w}).
\]
Indeed subtract $s h(w)$ before averaging. The missing interval contributes at most $Ce(x/w)(1+\log(w/x))$ by the derivative bound, the change of weights is estimated with the same rescaled logarithmic integral, and $r/w=1+O(\sqrt{x/w})$. Thus the two $\log D$ integrands above $2x$ differ by at most $Ce^2\sqrt{x/w}/w$. Below $2x$ the integral for the $x$ slice is at most $Ce^2$ and the earlier integral can be discarded for this upper comparison. The axis factors are uniformly comparable. This proves the claim.


## 28.4 Relative control even where the leading energy is tiny

Write $\|f\|_x$ for the norm on $[x,V]$ with measure $\lambda D\,dt$ in $L^2$, and $Q_x=\|q\|_x$, $L_x=\|R\|_x$. We prove
\[
 \int_0^U\frac{L_x^2}{(V-x)^2}dx
          \le C e^4\int_0^U\frac{Q_x^2}{(V-x)^2}dx .              \tag{28.2}
\]
All integrals are finite even at $U=V$ by the bounds on $q,R,D$. The running average $P$ is bounded in this norm uniformly. In fact $D(x,t)/D(x,w)\le((t-x)/(w-x))^{Ce^2}$ for $t\ge w>x$ by integration. Write $w=x+l(t-x)$ in the mean. The triangle inequality for integrals and change of variable in the norm cost at most $C\int_0^1 l^{-1/2-Ce^2}dl$. Furthermore
\[
 |\alpha(w)-P\alpha(t)|\le |q(w)|+\int_w^t \lambda |q|/r .
\]
Averaging the integral over $w$ gives $P|q|(t)$ by order reversal. Consequently
\[
 L_x\le C\inf_c\|Z-c\|_x+Ce^2 Q_x .                              \tag{28.3}
\]

For $x\le V/2$, integrate $Z_x$ from zero. The $D$ comparison and $\lambda$ bounds permit estimating earlier functions on $[x,V]$ by their norm on $[y,V]$ at cost $C$. At $t\ge x$ the multiplier bound at $y$ is at most $Ce^2(x/y)^\kappa/x$. Thus
\[
             \|Z\|_x\le C e^2\int_0^x(x/y)^\kappa(Q_y+L_y)dy/x .
\]
The integral operator is bounded in $L^2(dx)$ up to any upper limit by substitution $y=l x$, with cost $\int_0^1 l^{-1/2-\kappa}dl$. Since $V-x$ is comparable to $V$ here, this and (28.3) give (28.2) on this half after absorption.

Fix now $V/2\le x<V$. Let $O f(y)$ denote the ordinary $L^2(dt)$ distance of $f(y,\cdot)$ from constants on the **fixed** interval $[x,V]$ for $0\le y\le x$. For either multiplier $B=M,\dot M$, and either pair $(j,f)=(q,\alpha),(R,Z)$, one has
\[
 O(B j)(y)\le C e^2(V/y)^\kappa
        \left(O f(y)/V+(V-x)(Q_y+L_y)/V^2\right).
\]
To see this freeze $B$ at $t=x$. The remainder follows from $B_t$ and $\lambda D\ge1/4$. Write $j=f-g$. The formulas for $q_t,R_t$ give $|g_t|\le C(|q|+|R|)/(t-y)$. Thus $O g\le C(V-x)(Q_y+L_y)/(x-y)$ for $y<x$ by integration and Cauchy–Schwarz. The frozen multiplier has the compensating factor $(x-y)/V$ by its $d$ bound. This proves the estimate at all needed $y$.

Integrate $\alpha_y=Mq$ backwards from $x$ and $Z_y=MR+\dot M q$ forward from zero. At $x$ the variance identity (23.3) with mean $\phi(x,V)$ gives $O\alpha(x)\le C Q_x$. At zero $Z$ vanishes. Taking the supremum of the two oscillation norms over $0\le y\le x$ therefore bounds their sum by
\[
 C Q_x+C e^2\sup_{y\le x}(O\alpha(y)+O Z(y))+
 C e^2(V-x)V^{-2}\int_0^x(V/y)^\kappa(Q_y+L_y)dy .
\]
Absorb and apply the $Z$ estimate once more. Since $\lambda D$ is bounded above on the $x$ slice, (28.3) gives
\[
 L_x\le Ce^2\left[Q_x+(V-x)V^{-2}
                    \int_0^x(V/y)^\kappa(Q_y+L_y)dy\right].
\]
Divide by $V-x$. The integral is at most $C V^{3/2}\|(Q+L)/(V-y)\|_{L^2(0,U)}$ for $x\le U$ by Cauchy–Schwarz and $2\kappa<1$. Take $L^2$ in $x$ up to $U$, combine both halves and absorb the $Ce^2$ norm of $L/(V-x)$. This proves (28.2).

## 28.5 Conclusion

Integrate $\dot M$ at $t=V$ in $x$. The multiplier of $q^2$ in (28.1) is at least $2-C e^2$. By (28.2), Cauchy–Schwarz and $r\asymp V-x$, the integrated cross term is bounded in magnitude by $Ce^2\int_0^U M(x,V)dx$. This gives the theorem since $K=\int_0^U M(x,V)dx$. If $h$ is nonconstant and $s>0$, the initial variance is positive. Thus $M(0,V)>0$ and $K(U,V)>0$ whenever $U>0$.

**PROVED limitation of equivalences.** Write $z=s^2$ and $f=1-\lambda$ at a fixed endpoint. The proposed sharp inequality is exactly $z f'(z)\ge f(z)$, that is monotonicity of $f(z)/z$. Nonnegative Maclaurin coefficients with convergence to the function suffice, but this functional implication cannot be reversed in general. For example $f(z)=z+z^2-z^3$ on $0<z<1/2$ satisfies the differential inequality and has a negative cubic coefficient. A usual Laplace transform of a positive finite measure on $[0,\infty)$ is nonincreasing. A representation by $\int(e^{zt}-1)d\rho(t)$ with $\rho\ge0$ would instead imply the inequality. None of these logical distinctions by itself decides the Einstein problem.

