# 53.4 Exact locality in a constant diagonal region

**PROVED under cited inputs.** This file completes parts 2 and 3 of [53.1](ROUND5_LOCAL.md). The convention for $k$ is that of that file.

**CITED, opened.** [Fournodavlos–Luk](https://arxiv.org/pdf/2003.13591), Theorems 1.1 and 2.1, (1.6), (2.1)–(2.8). We use also the estimates extracted in Section 53.2.

## 53.4.1 Agreement to infinite order

Use the term *flat error* for a function bounded by $C_{m,L}t^L$ in ordinary spatial $C^m$ for each fixed $m,L$, allowing the starting interval to depend on these orders. Work on compact balls in the open constant diagonal region, slightly enlarged within it. Put $h^0_{ij}=d_i t^{2p_i}\delta_{ij}$ with constant $d_i>0$ and $(k^0)_i{}^j=-p_i\delta_i{}^j/t$.

All the FL approximants agree there with this pair. Indeed (2.1) gives the initial metric approximant. If the preceding metric is $h^0$, the spatial Ricci term in (2.2) vanishes. The trace $K$ of the new $k$ satisfies $K'=K^2$ and $tK\to-1$. Thus $(1/K)'=-1$ and $K=-1/t$. Equation (2.2) now gives $(tk)'=0$, so (2.3) fixes $k=k^0$. The solutions of (2.4) are $h_{ij}=C_{ij}t^{p_i+p_j}$. For $i\ne j$ the normalized coefficient is $C_{ij}t^{-|p_i-p_j|}$, forcing $C_{ij}=0$ by (2.5). The diagonal constants are $d_i$. This proves the induction locally. By 53.2 both $h-h^0$ and $k-k^0$ are flat errors. The evolution equations in 53.3 imply the same for each fixed number of time derivatives, by differentiating and using polynomial bounds for the inverse. Multiplication by any polynomially bounded function with similarly bounded derivatives to the orders in use preserves flat errors.

Put $e_0=\partial_t$. There is an orthonormal spatial frame $e_a$ parallel in time and differing in coordinate components from $\bar e_a=d_a^{-1/2}t^{-p_a}\partial_a$ by flat errors. Indeed the Gram matrix of $\bar e$ is $I$ plus a flat error. Gram–Schmidt gives orthonormal fields $\tilde e_a$ differing by flat errors, with the same property for time derivatives of the differences. The time connection matrix $g(\nabla_0\tilde e_a,\tilde e_b)$ is skew and is a flat error since the reference fields are time parallel in Kasner. Solve the compensating rotation ODE from the identity at $0$, extending the matrix coefficient by zero there. Integration of the equation and its spatially differentiated equations gives flat errors for the rotation minus identity, and skew symmetry preserves orthogonality. This gives $e_a$. All frame connection components and curvature components now differ from their reference values by flat errors because they use finitely many differentiations and polynomially bounded frame changes.

## 53.4.2 Comparison in the same spatial coordinates

Use $R(X,Y)=[\nabla_X,\nabla_Y]-\nabla_{[X,Y]}$ and define
\[
 \Gamma_{aB}{}^C e_C=\nabla_{e_a} e_B,\qquad
 R_{ABCD}=g(R(e_A,e_B)e_C,e_D)
\]
with spatial lower-case indices and spacetime capitals. Components $\Gamma_{0B}{}^C$ vanish. Take **all** spatial-derivative connection coefficients in the first display, including $B=0$. Since $[e_0,e_a]=-\Gamma_{a0}{}^b e_b$,
\[
 \partial_t \Gamma_{aB}{}^C=R_{0aB}{}^C-\Gamma_{a0}{}^b\Gamma_{bB}{}^C .
\]
For each fixed last pair $C,D$, set $E_i=R_{0iCD}$ and $H_i=\tfrac12\epsilon_{ijk} R_{jkCD}$. In vacuum the contracted Bianchi equation is $\nabla^A R_{AiCD}=0$, and the differential Bianchi equation is $\nabla_{[0}R_{ij]CD}=0$. Since $R_{ijCD}=\epsilon_{ijk}H_k$, expansion in components gives
\[
 \partial_t E_i=-\epsilon_{ijk}e_j H_k+O(\Gamma R),\qquad
 \partial_t H_i=\epsilon_{ijk}e_j E_k+O(\Gamma R).
\]
Here $O(\Gamma R)$ consists of the universal bilinear contractions obtained by inserting $-\Gamma_{aB}{}^F$ in each differentiated covariant slot $B$ and replacing that slot by $F$. The differential matrices are symmetric because the spatial curl coefficient matrices are skew and the two off-diagonal blocks have opposite signs.

Let $W=(t\Gamma,t^2 E,t^2 H)$ with all pairs included, and $W^0$ its counterpart in the Kasner frame. Thus
\[
 \partial_t W=\sum_a M^a e_a W+t^{-1}\mathcal P(W)
\]
for constant symmetric matrices $M^a$ and a fixed polynomial of degree at most two. The reference satisfies this equation with its own frame and is spatially constant. Thus the difference $V=W-W^0$ satisfies the identical principal part using $e_a$, with zero-order term $t^{-1}B V$ for a uniformly bounded matrix $B$, by integrating the polynomial differential on the line segment between the two bounded arrays. There is no derivative of a spatially varying comparison field to estimate.

On a Euclidean ball of initial radius $r_0$ contained with margin in the constant region take the energy $I(t)=\int_{|x-x_*|<r(t)} |V|^2 dx$, where
\[
 r(t)=r_0-\frac{K}{1-p_3}t^{1-p_3}.
\]
Here $K$ is sufficiently large and $t$ sufficiently small that $r(t)>r_0/2$. Both $e_a^i$ and their spatial derivatives are bounded by $Ct^{-p_3}$ by the frame asymptotics. With $A^i=\sum_a M^a e_a^i$ the boundary flux in the derivative of $I$ is $V^{\mathsf T}(\sum_i n_i A^i+r' I_{\rm mat})V$ for outward Euclidean normal $n$ and the identity matrix $I_{\rm mat}$. It is nonpositive for the chosen $K$. Integration by parts leaves the volume term from $-\partial_i A^i$ and the bounded $B$ term. Therefore $I'\le C I/t$, since $p_3<1$. For fixed small $t$ and $0<\eta<t$,
\[
 I(t)\le (t/\eta)^C I(\eta).
\]
Flatness of the differences lets $\eta$ tend to zero, hence $V=0$ on every such smaller ball. In particular $\Gamma_{a0}{}^b=p_a\delta_a{}^b/t$. The bracket identity gives $\partial_t e_a^i=-p_a e_a^i/t$ there. The flat error fixes its integration constants to the reference ones, so the metric equals $h^0$ exactly. Finitely many smaller balls cover any relatively compact subregion. This proves part 2.

# 53.5 An inserted region with no global infinitesimal symmetry

**PROVED under cited inputs.** Let each circle have period $2\pi$ after constant rescaling. Let $J$ be a proper open interval of the first circle. Use $F=f(x^1)(\cos x^2+\cos x^3)$ for a nonzero smooth real bump compactly supported in $J$. Set $c_{ii}=d_i>0$, $c_{23}=0$ and
\[
 c_{12}=\frac{d_2\partial_3 F}{p_1-p_2},\qquad
 c_{13}=-\frac{d_3\partial_2 F}{p_1-p_3}.
\]
Symmetrize $c$. In FL (1.6) all terms except the divergences of the triangular coefficients vanish. Those divergences vanish too, since $\partial_2\partial_3 F-\partial_3\partial_2 F=0$ and the other rows have constant entries. Thus Theorem 1.1 applies, with its smooth realization used in 53.1. The amplitude can be arbitrarily small and nonzero.

Consider a smooth Killing field $X=b\partial_t+Y^i\partial_i$ on $(0,\epsilon)\times J\times T^2$ in this solution. The time and mixed Killing equations give
\[
  \partial_t b=0,\qquad \partial_t Y^i=h^{ij}\partial_j b.
\]
All fixed spatial derivatives of $h^{ij}$ are $O(t^{-2p_3})$. Indeed the normalized spatial matrix with entries $t^{-p_i-p_j}h_{ij}$ has bounded spatial derivatives and a uniformly positive diagonal limit by 53.2 and FL (2.7). Differentiate its inverse. It follows by integration on compact spatial subregions that
$|Y|+|\partial_xY|\le C(1+|\log t|+t^{1-2p_3})$.
In the trace of the spatial equations
\[
 b\,\partial_t\log\det h+Y^i\partial_i\log\det h+2\partial_i Y^i=0
\]
the spatial derivatives of $\log\det h$ stay bounded by the same normalization, while $t\partial_t\log\det h=-2t\operatorname{tr}k\to2$. Multiply by $t$ and pass to zero to get $b=0$, since $p_3<1$. Thus $Y$ is independent of time.

In the equations $(\mathcal L_Y h)_{ij}=0$ for $j\ge i$, divide by $t^{2p_i}$ and let $t\to0$. In row one the diagonal equation gives $2d_1\partial_1Y^1=0$ and the other two give $d_1\partial_jY^1=0$. Inductively, in row $i$ all terms with derivatives $\partial_iY^\ell,\partial_jY^\ell$ for $\ell<i$ vanish by the preceding rows. The same limits give $\partial_jY^i=0$ for $j\ge i$ since $c_{ii}$ is constant. In the $(2,3)$ equation divide next by $t^{2p_3}$. Since $c_{23}=0$ the only remaining limit is $d_3\partial_2Y^3=0$. Here differentiation of leading coefficients is justified by the spatial version of 53.2 and FL (2.7), with constant exponents. Hence $Y^1$ is constant, and $Y^2,Y^3$ depend only on $x^1$.

Finally divide the $(1,j)$ equations by $t^{2p_j}$ for $j=2,3$. Using $c_{23}=0$ gives
\[
 Y(c_{1j})+d_j\partial_1Y^j=0.
\]
The average of the first term over the transverse torus vanishes because $Y$ depends only on $x^1$ and the two off-diagonal functions have mean zero there. Thus $Y$ has all components constant. In $Y(c_{12})=0$ the sine and cosine coefficients give $Y^1 f'=Y^3 f=0$. Neither $f'$ nor $f$ is identically zero. Similarly $Y(c_{13})=0$ forces $Y^2=0$. This proves part 3.

No connected smooth spacetime containing this open patch can have a nonzero globally defined Killing field. Indeed the local flow of such a field preserves the metric by the Killing equation. Acting on geodesics gives a geodesic variation, so the field is a Jacobi field on every geodesic. At a point in the patch it and its covariant derivative vanish. The set of such points is closed and is also open by uniqueness of the Jacobi ODE in a normal neighborhood. This conclusion concerns global Killing fields. The exact Kasner collars themselves have local symmetries.
