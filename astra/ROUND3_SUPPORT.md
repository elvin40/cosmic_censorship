# 29.0 A finite-ray test for residual smooth censorship

**PROVED.** This argument is topological. In particular, it does not assume monotonicity of the evolution with amplitude.

## 29.1 Setup

Use [Sections 18](ROUND2_ESCAPE.md) and [20](ROUND2_AC.md) for the real massless scalar cone with no charge or cosmological constant. Let $Y$ be $X$ with the additional smooth compact-open topology on the closed half-line, or the corresponding $C^k$ topology for $k\ge1$. Use the complete spaces of 14.1 with vertex scalar fixed. Scaling the free profile by $s>0$ is a continuous path in each space. When using the normalization $r(0,v)=v$ in place of $v/2$, rescale both labels by one half and transform $f$ accordingly. Let $U(f)$ denote the supremum of escaping regular prefixes from 18.1, and
\[
           A(f)=\int_0^{U(f)}\lim_{v\to\infty}(-r_u)(u,v)\,du .
\]

**Theorem 29.** Both $A,U$ are lower semicontinuous in $X$. In particular incompleteness is an $F_\sigma$ condition. If complete data do not form a residual set in $Y$, then some nonzero $f\in Y$ is incomplete and has the following property for finite $L>0$ and $h_0>0$. Write $V=U(f)$. For all $|h|<h_0$,
\[
                U((1+h)f)\ge V-L|h|.                              \tag{29.1}
\]
Moreover these amplitudes are all incomplete, with a common bound on $A$.

**Proof.** For any $b<U(f)$ use a larger compact escaping prefix and a distant cut where the last radius exceeds four times a common mass bound plus one. By 20.4 and 20.3 all nearby data are regular through $b$ to the cut with strict signs and uniform convergence of the fields. More explicitly, take a regular triangle ending strictly between $b$ and the larger prefix, then a positive-radius rectangle from that endpoint to the cut with upper $u$ label $b$. By 18.2 the entire perturbed prefix escapes. This proves lower semicontinuity of $U$. For $A$, on this prefix the integral of $-r_u$ to $b$ at any sufficiently distant fixed cut is continuous and a lower bound for $A$ by outgoing monotonicity. Such bounds approximate $A(f)$ from below by increasing the cut and then $b$, by monotone convergence. Thus $A$ is lower semicontinuous. By Theorem 18 the bad set is the union of the closed sets $A\le n$.

If their union is nonmeagre some such closed set contains an open ball. Take a nonzero $f_0$ in it and a closed interval of positive amplitudes about one staying in it. There $U$ is finite by 18.3. Minimize $U(s f_0)$ plus a nonnegative smooth function diverging at both ends of the interval, for example the reciprocal of the product of the distances to the endpoints. A minimum occurs in the interior by compactness and lower semicontinuity. The bounded local derivative of the penalty gives (29.1) after absorbing the minimizing amplitude into $f$. This proves the theorem.

The same implication holds on each fixed nonzero amplitude line with its usual topology. In particular the argument works even when the incomplete set has no prior differentiability or monotonicity along the line. It gives a category conclusion, not a measure conclusion.

## 29.2 One test on regular solutions

At fixed finite labels $u,v$, write $\ell(s)=r_v(s f;u,v)>0$ while the full regular escaping prefix through $u$ exists. Set $V=U(f)$ for the base incomplete datum. Given $u<V$ and $v\ge u$, define $R_f(u,v)$ as follows. On the connected component of $\{s>0:U(s f)>u\}$ containing one, use only the part $s\ge1$. Put
\[
 R_f(u,v)=
      \frac{-\ell'(1)}{\ell(1)}
        \left(1-\sup_{\ell'(s)<0}\frac{\ell(s)\ell''(s)}{\ell'(s)^2}\right)_+.
                                                                    \tag{29.2}
\]
Use zero if $\ell'(1)\ge0$, if twice continuous parameter differentiability fails, or if the supremum is infinite. The domain can instead be restricted to $1\le s\le1+\sqrt{V-u}$, still on the component. This restriction suffices below. No comparison after a loss of regularity is involved.

**Corollary 29.** A sufficient hypothesis for residual completeness in $Y$ is the following one inequality at each incomplete datum:
\[
             \limsup_{u\uparrow V}(V-u)\sup_{v\ge u}R_f(u,v)=+\infty . \tag{29.3}
\]
The sign of the amplitude direction can be reversed in the test. More generally one may use a fixed smooth line direction in place of amplitude, provided the direction used to take the minimum in 29.1 is the same on the whole open set. One may fix the scalar endpoint by using a nonzero direction with zero weighted scalar integral.

Indeed while $\ell'<0$, the positive function $w=\ell/(-\ell')$ has derivative $-1+\ell\ell''/\ell'^2$. If the positive factor in parentheses in (29.2) is $\eta>0$, then $w'\le-\eta$. The slope cannot become zero inside this component by continuity, since $w$ would diverge there. Thus the length of the regular interval on the right, truncated as above, is at most $w(1)/\eta=1/R_f(u,v)$. But (29.1) ensures a length at least $(V-u)/(2L)$ for every sufficiently late $u$, independent of $v$. This contradicts (29.3). The proof needs no differentiability in $s$ for the minimum argument. Parameter differentiability in (29.2) is part of this sufficient test only.

## 29.3 A weaker requirement on the parameter range

For an even more local version, fix $0<\eta<1$. At each trial ray with $\ell'(1)<0$ put $D=-\ell'(1)/\ell(1)$. It suffices that $(V-u)D$ be unbounded along a sequence on which the curvature ratio is at most $1-\eta$ as long as the regular component persists, only up to parameter distance $2/(\eta D)$. The identical proof applies. This compares two parameter derivatives on finite regular regions. For a direct finite-difference alternative, (29.1) requires a regular prefix of length $u$ throughout the parameter interval. Thus a sequence of actual trapped spheres at outgoing labels $u_i<V$ for shifts $h_i=o(V-u_i)$ also suffices to contradict support. Such spheres are incompatible with an escaping untrapped prefix.

**HEURISTIC limitation.** Neither a pointwise large first derivative nor a plot of a curvature ratio at one amplitude controls the supremum. The threshold in (29.3) compares the parameter scale of the lapse drop to the remaining center label length. Even the proposed sharp differential inequality alone only implies $D\ge 2(1/\ell(1)-1)$ at amplitude one in physical gauge. This does not force (29.3) when the lapse tends to zero slowly.


## 29.4 Quadratic support and a test without a rate

**PROVED.** Fix any plane of smooth directions in $Y$, with basis $e_1,e_2$. Write $Ez=z_1e_1+z_2 e_2$. If incompleteness is nonmeagre there is an incomplete $f$ with $U(f)=V$, a unit vector $e$ in the parameter plane, and constants $C,\rho>0$ with
\[
               U(f+hEe)\ge V-Ch^2\quad (|h|<\rho).                \tag{29.4}
\]
All these data are incomplete with bounded $A$. There is also a possibly different such contact with a nonconstant circular arc or line segment $z(h)$, parametrized by arc length, $z(0)=0$, on which
\[
               U(f+Ez(h))\ge V \quad (|h|<\rho).                   \tag{29.5}
\]

Indeed work inside the open set $A\le n$ found in 29.1. Minimize $U(f_0+Ez)+P(z)$ on a disk about zero whose closure stays inside, with $P=(R^2-|z|^2)^{-1}$ for disk radius $R$. Since $U\ge0$ the minimum occurs at an interior point $z_*$. Put $f=f_0+Ez_*$. Choose $e$ perpendicular to $\nabla P(z_*)$, arbitrary if this gradient vanishes. Taylor's formula on a smaller disk gives (29.4). For $z_*\ne0$ follow the circle of radius $|z_*|$ about zero and subtract $z_*$. Then the penalty is unchanged. If $z_*=0$ and $U$ has a local minimum there, any small line works. Otherwise choose a smaller disk of the same center and a point $z_1$ in it with strictly smaller $U$. Repeat the minimization with the penalty for that smaller disk multiplied by a sufficiently small positive number so $z_1$ beats zero. The new minimizer is nonzero. This proves (29.5).

Consequently in (29.3) one may replace $V-u$ by $\sqrt{V-u}$ if the test is made in every unit direction of one fixed plane, with the same direction along the sequence used for each test. Use $\ell(h)$ at $f+hEe$, shift the origin of (29.2) to zero and truncate at $(V-u)^{1/3}$. Either sign suffices in each direction. The length guaranteed by (29.4) is at least $\sqrt{(V-u)/(2C)}$. This proves the assertion by 29.2. If one tests instead along every arc or segment of (29.5), even unbounded $R$ alone suffices, with the supremum in (29.2) taken along each curve up to any fixed small positive length in its domain. At a contact the regular interval then has a fixed length independent of $u$. Equivalently for the trapped-sphere test in 29.3 the shifts along these arcs need only tend to zero. This is a sufficient condition, with no assertion that the required trapping is true.

The quadratic order in the straight-line lower support cannot be improved from lower semicontinuity alone. On the unit disk the positive function $2-|z|^2$ decreases by at least $h^2$ for one of the two shifts of distance $h$ along each line, at every point.

