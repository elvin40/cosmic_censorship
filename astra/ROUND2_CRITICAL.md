# 17.0 The sparse naked data belong to the critical fractional spaces

**PROVED.**

## 17.1 Statement

In [Theorem 16](ROUND2_SPARSE.md), the initial profile belongs to $W^{1/p,p}(0,\infty)$ for **every** $1<p<\infty$, for arbitrary gaps as in that theorem. This means the additional topologies of Theorem 20 can contain the very slow naked examples. The result is not an embedding assertion for AC data in general.

## 17.2 Matching across the seam

Use the same finite approximants and constants as in 16.2–16.5. We prove a uniform seminorm bound. For $0<z<1/4$ compare $j(x,z)$ and $j(x,-z)$ at $2z\le x\le1$. At $x=2z$ both are bounded by $C A(z)$ by (16.2) and the estimates for $\phi$ in 16.3. For the reversed side specifically, $|h-h(x,0)|\le C A(x)^3$ follows by integrating $h_y=-b B p$ using 16.3 and $\int b\,dy\le x$; subtract $p$ to bound $\phi$.

On $|w|\le z$ use $|q(x,w)|\le C A(z)(x/z)^\eta(z/|w|)^{2\eta}$ and $b(x,w)\le C(x/|w|)^\delta$. By integrating $(C_*)_y$ in (16.3) and $\phi_y=bq/r$, with $\delta+4\eta<1$, we have
\[
 {\rm osc}_{|w|\le z} C_*\le C A(z)^2 z x^{-2}(x/z)^{\delta+2\eta},
\qquad {\rm osc}_{|w|\le z}\phi\le C A(z)z x^{-1}(x/z)^{\delta+\eta}.
\]
Subtract $j_x=-C_*(j-\phi)$ at the two signs. Writing $\Delta$ for plus minus minus, the equation for $\Delta j$ has coefficient $C_*(x,z)$ on the left and source $-\Delta C_*\,q(x,-z)+C_*(x,z)\Delta\phi$. Multiply by $b(x,z)$. The absolute source after multiplication is bounded by $C A(z)^3 z x^{-2}(x/z)^{2\delta+3\eta}$ by (16.2). Its integral is at most $C A(z)^3$. Since $b(2z,z)\le C$,
\[
                 |\Delta j(1)|\le C A(z)/b(1,z).
\]
For $\phi$ the simpler logarithmic estimate in 16.5 bounds the change across both signs by $C z^{1-\delta}(1+|\log z|)$.

## 17.3 The fractional integral

Let $Q_\pm(l)=q(1,\pm e^{-l})$, $l\ge\log4$. From (16.4), (16.5), the last paragraph of 16.4 and the matching estimate, both $|Q_\pm'|$ and $|Q_+-Q_-|$ are bounded by
\[
 C\sum_{i\ge1}\epsilon e^{-c\epsilon^2 i} e^{-\eta|l-T_i|/2}
          +C e^{-(1-\delta)l}(1+l).
\]
This common function belongs to $L^1\cap L^\infty$ and hence to every $L^p$ in question.

We must change variables back to the physical top label. Integrating the oscillation bound on $C_*$ from $2z$ to 1 shows, for $0<|w|\le z$,
\[
 c\le b(1,w)/b(1,z)\le C(z/|w|)^\delta .
\]
Indeed the logarithm of this ratio changes by at most $C A(z)^2$ from $x=2z$, and at $2z$ use (16.1). Since $V_N'=2b(1,\cdot)$, for pairs of labels of absolute sizes $z\ge z'>0$ the distance of their images is at least $c b(1,z)$ times the original distance. Thus for $z=e^{-l},z'=e^{-l-h}$, $h\ge0$, the physical fractional kernel including the two measures is bounded above by
\[
 C\frac{e^{-(1-\delta)h}}{(1\mp e^{-h})^2}\,dl\,dh
\]
with minus for the same sign and plus for opposite signs. In the same-sign case the integral in $l$ of the $p$th power difference is at most $h^p\|Q_\pm'\|_p^p$ by Hölder on the interval and order reversal. In the opposite case add the same-label cross difference, using $|A+B|^p\le2^{p-1}(|A|^p+|B|^p)$. The kernel is bounded at zero for opposite signs, and $h^{p-2}$ is integrable for equal signs. Exponential decay handles large $h$. This proves the uniform local fractional bound.

## 17.4 Away from the seam

To include $p$ near one, sharpen the top tail estimate in 16.5. For $0<x\le1$ and $y\ge Y>4M+2$, the affine length estimate of Section 16.8 with $V_N$ for the finite approximants gives $a(x,y)\le C a(x,Y)\le C_Y x^{-\delta}$. Here $M$ can be chosen uniformly in the approximants by 16.5. Hence integrating $q_x+C_*q=-ap/r$ from $x=0$ with $|p|\le C\epsilon(1+\log(y/x))$ gives $|q(1,y)|\le C_Y(1+\log y)/y$. Its derivative is bounded by the estimate for $j_y$ in 16.5 plus $|bq/r|$. Thus the normalized profiles and their first derivatives have uniformly bounded $L^p$ norms off every fixed neighborhood of the seam, by (16.1), 16.4–16.5 and $V_N'\ge c$. Indeed on bounded intervals away from the seam one has $|y|$ bounded below by uniform absolute continuity of $V_N$.

The region $|y|\le1/4$ contains in its image a common neighborhood of 2. For distances less than a sufficiently small fixed constant, either both points are in this neighborhood or the whole segment stays outside a smaller one. In the latter case the same first derivative difference estimate as above integrates against the distance to power $-2$. Larger distances cost at most a constant times the global $L^p$ norm to power $p$ by translation and the integrable kernel there. The global $L^p$ bound follows from the tail estimate and boundedness on compact sets. Passing to the limit by Fatou proves the assertion.
