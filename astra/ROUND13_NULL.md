# 126.0 A null signal with its own access paths

**PROVED under stated inputs.** Use the full smooth vacuum spaces of [77](ROUND8_SETUP.md) and the finite path test of [87](ROUND8_LINEAR.md). Use $K,L$ with $KL<10^{-10}$. Suppose there is no violation (87.2). From the anchor take **any** regular prefix of frame length below $L/2$. From its endpoint go along a spacelike geodesic $c(x)$ for $0\le x\le h$, $0<h<L/10$, with initial direction axis one in the arriving frame. From each $c(x)$ launch the null geodesic $F(x,v)$ with initial direction $\ell=e_0+e_3$ in the frame continued by parallel transport along $c$. Assume existence through $v=2h$. Initial orthogonal changes of spatial axes are allowed. Put
\[
        J=F_x,\qquad q(x,v)=\sqrt{g(J,J)},\quad \delta=200Kh^2 .
\]
Then
\[
 \int_0^h\sup_{|v-t|\le\delta} q(x,v)\,dx\ \ge\ h-1000Kh^2,
                     \qquad h/2\le t\le 3h/2 .                \tag{126.1}
\]
Moreover for any $[a,b]$ in that time range,
\[
 \int_0^h\int_{a-\delta}^{b+\delta} q(x,v)\,dv\,dx
                   \ \ge\ (b-a)(h-1200Kh^2).                 \tag{126.2}
\]
There is no condition on the rest of a wavefront, transverse derivatives of curvature, incoming second form, or boost of the arriving frame. Even conjugacy inside the strip is allowed. The signed measurement is loss of projected separation, tested against the initial axis one. Both ends and the middle of the signal are reached by the same short prescriptions. This estimate for any development does not assert that an arbitrary perturbation of null data can be returned to the original open.

## 126.1 Synchronization without transverse connection control

By 87.2–3 under the no-violation hypothesis there are simultaneous position coordinates $z$ and frame rows, with $z$ continuously differentiable locally on the accessible set and $dz$ applied to the terminal transported frame equal to its matrix of rows. In brief the meeting conditions identify that differential, and the quadratic position estimate on appended short exponential segments gives differentiability. The first-order frame bound on such segments gives continuity in any smooth interior frame. No injectivity is needed. Normalize these coordinates to zero and differential identity in the arriving frame at $c(0)$. Before normalization the matrix there differs from identity in operator norm by at most $4K L/2$, so its inverse costs at most two. Orthogonal changes preserve the norm estimates.

Take the paths by the prefix, the base, then the generator. They fit since the additional frame length is $x+\sqrt2 v<4h$. Denote the transported frame along such a path by $P(x,v)$. For the normalized position $Z$, subtraction of the prefix matrix and the frame rows of 87 give
\[
       \|dZ\,P(x,v)-I\|\le32 Kh=:\epsilon,\qquad
       |Z(F(x,v))-xe_1-v\ell|\le4h\epsilon .
\]
The latter follows by integration along these paths. In particular the derivative of $Z^0$ in $v$ differs from one by at most $\sqrt2\epsilon$. For every stated $t$ the level $Z^0=t$ therefore determines a unique $C^1$ graph $v=v(x,t)$ in the strip with $|v-t|\le\delta$.

Write $Y=J+v_x F_v$ along this graph. Because $F_v$ is null affine and the mixed covariant derivatives agree,
$\partial_v g(J,F_v)=\tfrac12\partial_x g(F_v,F_v)=0$.
The initial pairing vanishes. Thus $Y$ has transported components $u+\lambda\ell$ with $u$ in the 12 plane and $|u|=q$. Since $dZ^0Y=0$, $|\lambda|\le\epsilon(q+\sqrt2|\lambda|)$, hence $|\lambda|\le2\epsilon q$. It follows that
\[
                |dZ^1Y|\le (1+2\epsilon)q.
\]
The two endpoints of this graph have signed coordinate-one separation at least $h-8h\epsilon$. Integrating yields $\int_0^h q(x,v(x,t))\,dx\ge h-10h\epsilon$, which implies (126.1). Integrating also in $t$ and using $dt/dv\le1+\sqrt2\epsilon$ gives (126.2). No bound on the length of the constant-affine-time connector was assumed.

## 126.2 A signed radiation test

On a smooth null hypersurface containing these rays and nonsingular along them, take screen labels with first vector $J$, and choose an orthonormal initial screen basis with this first vector. Write the transported-label two-metric as $G=r^2 H$, $\det H=1$, $r(0)=1$. The other label can be chosen locally along the base by taking its initial direction in the orthogonal screen and extending by the generator flow. With initial expansion $\theta_0$ the exact equation reads
\[
 r''=-\tfrac18\operatorname{tr}((H^{-1}H')^2)r,\qquad
 r'(0)=\theta_0/2,\qquad q=r\sqrt{H_{11}}.                 \tag{126.3}
\]
Indeed write the two Jacobi columns on the parallel screen as a matrix $D$, so $G=D^tD$. Hypersurface orthogonality gives symmetry of $D'D^{-1}$ by taking the exterior derivative of the metric dual of the normal on tangents. The Jacobi equation gives $(D'D^{-1})'=D''D^{-1}-(D'D^{-1})^2$ with the first term traceless by vacuum. The matrix $G^{-1}G'/2$ is similar to $D'D^{-1}$, with trace $2r'/r$ and traceless part $H^{-1}H'/2$. Taking the trace gives (126.3). The coefficient is nonnegative by conjugation to a real symmetric matrix.

For example suppose $\theta_0=0$ and in the tested directions
\[
              H=\operatorname{diag}(e^{-2f},e^{2f}),\qquad
              f=a h\,\psi(v/h),\quad 0\le a\le A ,
\]
where $\psi$ is smooth, zero near zero and one on $[3/4,5/4]$. Then $r''=-a^2(\psi')^2r$, where $\psi'$ is evaluated at $v/h$. For $Ah$ small enough depending only on the profile the positive solution stays between $1-2a^2 h^2\|\psi'\|_\infty^2$ and one through $2h$, by integrating twice up to any first zero. At $t=h$ the left side of (126.1) is at most $h e^{-ah}$. Thus $A>2000K$ and sufficiently small $h$ force a **finite violation** at the final amplitude in any such realization. The deficit in that left side increases by at least $(a-a')h^2/2$ between any $0\le a'\le a\le A$. On the tested band $r_a\le r_{a'}$ since $(r_a' r_{a'}-r_a r_{a'}')'=-(a^2-a'^2)(\psi')^2r_a r_{a'}\le0$ with zero initial Wronskian. Compare the two suprema using the common exponential factor and the lower bound for $r_{a'}$ tending uniformly to one. This gives the bound by the mean value theorem, shrinking $h$.

One exact local check uses $-2\,du\,dv+G_{AB}(v)dx^A dx^B$ with this $G$. The only nonzero Christoffels up to symmetry are $\Gamma^A_{vB}=(G^{-1}G')^A_B/2$ and $\Gamma^u_{AB}=G'_{AB}/2$. In the Ricci formula only the $vv$ component survives, equal to minus the derivative of the trace of $G^{-1}G'/2$ minus the trace of its square, zero by (126.3). The base along $x^1$ at $v=0$ is geodesic with constant launch frame there and one may choose $\ell=\partial_v$. This is only a consistency check. The inequalities and all their necessary implications are unrestricted.
