# 80.0 From one short ray to positive solid angle

**PROVED.** Work on **any** smooth globally hyperbolic development with one cone of [77](ROUND8_SETUP.md). No symmetry or background estimates are used. Write $X=X_-$ here, $F(s,\omega,t)=\exp_{C(s,\omega)}tX$, $X=F_t$ along the ray. Set $\zeta=g(X,C_\omega)$ on the launch cone and assume
\[
                |\zeta|\le Cs,\qquad |\partial_s\zeta|\le C
\]
in unit sphere norm for large $s$. For a path of launches parametrized by $u$, choose
\[
      s'=1+\zeta(\omega'),\qquad Y=F_s s'+F_\omega\omega'.
\]
This choice permits arbitrarily fast angular motion and even temporary decrease of $s$. We have $g(X,Y)=-1$ at all times by null geodesic variation.

For every positive integer $T$ suppose a nonnegative Borel function $v$ and constant $K\ge1$ depending on the solution and $T$ satisfy, for every such tangent and $0\le t<\min(A,T)$,
\[
 g(Y,Y)\le K s^2|\omega'|^2+v(s,\omega),\qquad
 \int_{s\gg1}\!\!\int_{S^2}(s v)^2\log^m(2+s v)\,d\omega\,ds<\infty
                     \quad\text{for some }m>2 .                 \tag{80.1}
\]
Allow infinite values on a null set. Below we give a curvature test for this condition. Then the following three statements are equivalent.

1. $A\to\infty$ uniformly in angle.
2. $A\to\infty$ at each fixed angle.
3. For each positive integer $T$, $\liminf_{b\to\infty}|\{\omega:A(b,\omega)\le T\}|=0$.

In fact a single $A(S,\omega_0)\le T-\delta$ at sufficiently large $S$ forces a fixed measurable set of directions of area at least $c(T,\delta)/S$ to have $A(b,\omega)\le T$ for **every** $b\ge3S$. Constants and onset may depend on the datum. We take $0<\delta<T$.

## 80.1 A comparison that crosses caustics

For an absolutely continuous launch path on a finite interval $[0,b_*]$ with the stated normalization let $w=K s^2|\omega'|^2+v(s,\omega)$ be integrable and $a=\min(A,T)$ along it. Then
\[
                   a(b_*)-a(0)\le\int_0^{b_*}w\,du .
\]
If false, subtract the primitive of $w+\epsilon$ from $a$ for small positive $\epsilon$. The difference is lower semicontinuous by regular ODE persistence. Its rightmost minimum occurs at $u_*<b_*$ with $a(u_*)<T$. For every later $u$ we have
\[
 t(u)=a(u_*)+\int_{u_*}^u(w+\epsilon)\,du<a(u).
\]
Replace $t$ by $t-\eta$ for small positive $\eta$. The lifted path is now entirely regular including at $u_*$. Its tangent $Y+(w+\epsilon)X$ is timelike future a.e. by (80.1) and the normalization. These are causal curves after reparametrization by auxiliary arclength, since the image for each fixed $\eta$ lies on a compact regular parameter set. Their final points converge to a regular point. Thus all points of the starting ruling sufficiently near its missing end lie in a fixed compact causal diamond, by using an earlier point and one strictly to the future of the limiting final point. In a compact diamond auxiliary lengths of causal paths are bounded by the causally convex cover argument of 78.3. Parallel transport along this finite length then bounds affine velocity, so the null ODE continues. This contradicts $a(u_*)=A(u_*)$. No nondegeneracy of the Jacobi map was used.

## 80.2 Random angular paths

Fix $1/2<\alpha<(m-1)/2$. Put
\[
 h(t)=\sqrt t\,\big[B/(B+\log(1/t))\big]^\alpha\quad(0<t\le1),
 \quad h(0)=0,\quad h(t)=1\quad(t>1).
\]
Take $B$ large. On $(0,1)$ the logarithmic slope $t h'/h=1/2+\alpha/(B+\log(1/t))$ has logarithmic derivative with respect to $t$ in the sense $t(t h'/h)'=\alpha/(B+\log(1/t))^2$. Thus $h''<0$ by differentiation. The square of $h'$ is integrable since $2\alpha>1$.

Draw $z$ uniformly in the tangent disk of radius $d/\sqrt S$ at $\omega_0$, and set $\omega(u)=\exp_{\omega_0}^{S^2}(h(u/S)z)$ for $u\ge0$. Solve the normalized scalar ODE starting at $S$. The angular length is at most $d/\sqrt S$. The integral equation and Gronwall give $|s-(S+u)|\le C' d\sqrt S$ for $u\le S$, with the offset constant afterwards. The ODE is well posed since the coefficient Lipschitz bound is integrable. In particular $s\asymp S+u$, and the kinetic integral is bounded by $9 K d^2\int_0^1 h'^2$ for large $S$. Fix $d>0$ small enough for this to be below $\delta/4$.

The pushforward of $du$ times the probability measure to $(s,\omega)$ has density bounded at the image of $(u,z)$ by
\[
                    C S d^{-2} h(u/S)^{-2}.                     \tag{80.2}
\]
To see this first fix $u>0$ and change variables to the final normal coordinate $p=h(u/S)z$. At fixed $p$ the admissible $u$ form a terminal interval. For $u<S$ use angular path $\exp(rp)$, $0\le r\le1$, at intermediate parameter $u_r=S h^{-1}(r h(u/S))$. The equation is $ds/dr=\partial_r u_r+\zeta(\partial_r\omega)$ with fixed initial value. The function $\partial_u u_r=r h'(u/S)/h'(u_r/S)$ increases from zero to one by concavity. Differentiation with respect to $u$ therefore gives a linear equation with nonnegative forcing of integral one and coefficient bounded by $C|p|$. The final derivative lies between $\exp(\pm C|p|)$. These differentiations follow also by difference quotients, since the forcing quotients are nonnegative of integral one and converge in $L^1$ by pointwise convergence and equality of integrals. For $u>S$ the derivative at fixed $p$ is one. Continuity at $S$ follows by continuous dependence. This proves injectivity and the bound by one-dimensional substitution, including the bounded sphere area Jacobian.

Write $f=sv$. The expected total potential integral tends to zero. On $0<t=u/S<\epsilon_0$ and $f\le t^{-1/2}$ the cost is at most $4\sqrt{\epsilon_0}$ since $s\ge S/2$. Elsewhere use Cauchy–Schwarz in $(s,\omega)$ with first factor the square root of the tail integral in (80.1) over $s>S/2$. Writing $\rho$ for (80.2)'s actual density, the squared second factor integrates $\rho^2/[s^2\log^m(2+f)]$. Change one factor $\rho\,ds\,d\omega$ back to $du$ times probability. On the small-time high part the resulting bound is
\[
 C d^{-2}\int_0^{\epsilon_0}\frac{dt}{h(t)^2(1+\log(1/t))^m}<\infty
\]
because $m-2\alpha>1$. On $[\epsilon_0,1]$ it is finite for fixed $\epsilon_0$, and beyond $S$ in $u$ use $\int_S^\infty S u^{-2}du=1$. First take $S$ large, then $\epsilon_0$ small. This proves the assertion.

At least half the endpoints therefore have total potential cost below $\delta/4$ for large $S$. Apply 80.1's comparison on every finite prefix. After $u=S$ these directions are constant and $s$ runs through all $b\ge3S$. Their area is bounded below by a positive constant times $d^2/S$ since the sphere exponential is uniformly regular on this disk. This proves the claimed propagation. Statement 3 now implies 1 by taking a larger integer threshold than a hypothetical bounded sequence. Statement 1 implies 2, and 2 implies 3 by bounded convergence.

## 80.3 The genericity gain

**PROVED.** Assuming E, it suffices that (80.1) and the launch bounds hold on a residual set and that for each integer $T,n>0$ it is dense to have **one** launch radius $b>n$ with bad area below $1/n$ at threshold $T$. This latter condition is also necessary for W. Indeed the event is open since at a fixed $b$ the open good set persists on compact subsets by 77 and its area is the supremum of areas of such subsets. Intersect these countably many dense opens and apply 80.2. Necessity follows from statement 2 and the Baire property. Conversely if the estimates hold generically and W fails, some nonempty data open has a uniform positive lower bound on bad area for every sufficiently large $b$ at the same threshold, by failure of one density test. This is stronger than a moving branch in 79.

## 80.4 Testing with curvature

**PROVED.** Use a parallel null frame $L,X,E_1,E_2$ along each inward ray, with $L=C_s$ initially and $E$ orthonormal perpendicular to both nulls. Suppose on the launch surface in these component norms $|C_\omega|+|\nabla_\omega X|\le Cs$ and $|g(L,\nabla_\omega X)|\le C$. These imply the two launch bounds since $\partial_s\zeta=-g(L,\nabla_\omega X)$.

On each inward ray take $W,P,Q$ the screen-screen, screen-$L$ and $L,L$ blocks of the symmetric form $R(\cdot,X,X,\cdot)$, respectively. Use component norms and put
\[
 w=\int |W|dt,\quad p=\sup_t\left|\int_0^tP\,d\tau\right|,
 \qquad q=\sup_t\left|\int_0^tQ\,d\tau\right|
\]
on $[0,\min(T,A))$. If $w$ is uniformly bounded, one may take
\[
                        v=C_T(s^{-2}+p^2+q).
\]
Indeed write $Y=L+\beta X+Z$ with $Z$ in the screen. Initially $\beta=0$, $|Z|+|\dot Z|\le Cs|\omega'|$ and $|\dot\beta|\le C|\omega'|$. These follow by $g(L,C_\omega)=0$ and $\nabla_s X=0$. By differentiating the geodesic equation in the launch parameter, $\ddot Z$ is up to sign $WZ+P$ and $\ddot\beta$ is up to sign $Q+P\cdot Z$. Integrating once and applying Gronwall to the screen position and velocity gives
\[
             \sup(|Z|+|\dot Z|)\le C_T(s|\omega'|+p).
\]
Integration by parts of $P\cdot Z$ against the primitive of $P$ bounds its primitive by $C_Tp(s|\omega'|+p)$. Thus $|\beta|\le C_T(|\omega'|+q+p(s|\omega'|+p))$. Now $g(Y,Y)=|Z|^2-2\beta$ gives the bound by completing squares. Infinite suprema may be treated as infinite costs. All these suprema are measurable by using rational regular times.

**HEURISTIC limitation.** This test permits cancellation in the mixed and longitudinal curvatures. It does not obtain (80.1) from the field equations. Near a finite missing endpoint even one primitive could diverge. Conversely on a cone with $p=O(s^{-1})$, $q=O(s^{-2})$ and bounded $w$ the integral converges by direct substitution. Assuming a full regular asymptotic expansion through every retarded time would risk assuming the desired continuation.
