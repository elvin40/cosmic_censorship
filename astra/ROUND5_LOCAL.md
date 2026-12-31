# 53.0 Exact Kasner regions in a symmetry-free vacuum construction

**PROVED under cited inputs.** Use signature $(-+++)$ and smooth four-dimensional vacuum with zero cosmological constant. A normal chart at scale $s$ means an exponential coordinate ball in an orthonormal basis for $s^{-2}g$.

## 53.1 Statement

Take the smooth solutions constructed by [Fournodavlos and Luk](https://arxiv.org/pdf/2003.13591), abbreviated FL, on $(0,t_0)\times T^3$, with constant exponents $p_1<p_2<p_3<1$, $\sum p_i=\sum p_i^2=1$. Assume their Theorem 1.1 conditions on the smooth asymptotic coefficient functions $c_{ij}$. The following conclusions hold.

1. About every sequence of points with $t=T\downarrow0$, after taking a subsequence, $T^{-2}g$ in normal charts of fixed size converges in $C^5$ to vacuum Kasner at unit time.
2. Wherever the asymptotic coefficients equal a constant positive diagonal matrix on a spatial open set, the solution equals that diagonal Kasner metric **exactly** on each relatively compact subregion for all sufficiently small times.
3. With constant positive $c_{ii}=d_i$ take $\kappa_1{}^2=\partial_3 F,\ \kappa_1{}^3=-\partial_2 F,\ \kappa_2{}^3=0$ in FL notation, where $F$ is smooth and supported in a proper slab of the $x^1$ circle. The resulting metrics include examples for which the region containing that slab and two adjacent Kasner collars admits no nonzero Killing field. This will allow insertion into a different vacuum spacetime.

**CITED, opened.** FL Theorems 1.1, 1.7, 1.10, 2.1 and 4.4, equations (2.1)–(2.8), (4.11), Lemma 6.1 and the proof of Theorem 1.10 at (6.12)–(6.14). We use the smooth solution selected there. The estimates below use the approximants in that proof, not just the $C^0$ assertion about $a_{ij}$ in the statement. [Hexagon 2612.08052v1](https://hexagonmath.org/pdf/2612.08052v1), Theorem 1.6(3), opened, already treats continuous inextendibility for FL collars. We do not claim priority for that conclusion.

## 53.2 Obtaining spatial estimates

Use $g=-dt^2+h$ and $k_i{}^j=-h^{j\ell}\partial_t h_{i\ell}/2$. Given any finite spatial order $m$ and power $L$, the differences $h-h^{[n]}$ and $k-k^{[n]}$ from suitable FL approximants are $O(t^L)$ in coordinate $C^m_x$ on a sufficiently short interval. Here is the extraction from FL. Fix $s>m+5$ and take $N_0$ arbitrarily large, then $n$ sufficiently large in (4.11). The solution there agrees with the fixed smooth one near zero. Indeed the comparison (6.12)–(6.14) with the fixed low order solution applies also when increasing $N_0$, since (6.13) holds for all sufficiently large $N_0$ and the uniqueness conditions of Theorem 1.7 hold by Lemma 6.1.

For precision, (4.11) gives arbitrarily high powers in the geometric $L^2$ norms of all covariant spatial derivatives through $m+3$ of the two differences. Any fixed powers lost from its weights can be absorbed by increasing $N_0$. The eigenvalues of $h$ and their inverses and both volume density ratios with a fixed flat metric are bounded by fixed powers of $t^{-1}$ by (1.4)–(1.5), since the matrix normalized on both sides by $\operatorname{diag}(t^{-p_i})$ tends to a positive diagonal matrix. These powers are independent of $N_0$. To pass to supremum norms use flat $W^{1,2}\subset L^6$ then $W^{1,6}\subset L^\infty$ on the norms of the differentiated tensors. Each scalar derivative of a tensor norm is bounded by $C t^{-C}$ times the next geometric norm by compatibility and Cauchy, regularizing the norm by adding a positive constant under its square root and then taking its limit. Thus all geometric supremum norms through order $m+1$ are arbitrarily small powers as well, including after converting tensor slots to coordinates.

To convert derivatives, the connection difference $\Gamma(h)-\Gamma(h^{[n]})$ is a sum of contractions of $(h^{[n]})^{-1}$ with $\nabla^h(h-h^{[n]})$, by the formula for the difference of Levi-Civita connections. All ordinary derivatives of the approximant and inverse to fixed order have polynomial bounds independent in exponent of $n$ by (2.7) and the inverse formula. This first bounds $\Gamma(h)$ polynomially. Inductively if its derivatives through order $j-1$ are bounded polynomially, ordinary derivatives of order $j$ of $\nabla^h(h-h^{[n]})$ are arbitrarily small powers by expanding via covariant derivatives and these connection bounds. Differentiating the difference formula bounds order $j$ of the connection polynomially. This finite induction proves the assertion for both tensors. All losses at fixed order are fixed before choosing $N_0$.

## 53.3 The rescaled charts

At $(T,x_*)$ put $t=Tz$, $x^i=x_*^i+T^{1-p_i}y^i$ in a lift. For $1/2<z<2$ and bounded $y$, the rescaled spatial coefficients are
\[
 T^{|p_i-p_j|} z^{2\max(p_i,p_j)} a_{ij}(Tz,x).
\]
By 53.2 and (2.7) these converge with any fixed number of spatial derivatives to $\delta_{ij} z^{2p_i}c_{ii}(x_\infty)$ along $x_*\to x_\infty$. The rescaled mixed second form is $T^{1+p_j-p_i}k_i{}^j$. Estimate (2.8) gives error $O(T^{\varepsilon+|p_i-p_j|})$ relative to $T^{p_j-p_i}\kappa_i{}^j/z$, also after spatial derivatives. The strictly lower triangle of $\kappa$ vanishes. The limit is therefore $-p_i\delta_i{}^j/z$. The Gaussian evolution equations
\[
 h'_{ij}=-2 h_{j\ell}k_i{}^\ell,\qquad
 (k_i{}^j)'=\mathrm{Ric}(h)_i{}^j+(\mathrm{tr}\,k)k_i{}^j
\]
also hold for the rescaled pair with prime denoting $z$ derivative. Differentiating recursively gives convergence of all mixed derivatives of any fixed finite order, losing at most two spatial derivatives per step. The limit solves the same equations. Normal charts follow by the geodesic ODE. Choose convergent orthonormal bases at the centers, then the endpoint maps and their first six derivatives converge on a small fixed velocity ball by differentiating the smooth ODE six times and using Gronwall successively. The endpoint differentials stay close to their invertible central values there. Integrating along segments gives injectivity. Pullback gives the claimed convergence. Constant spatial changes remove the positive diagonal factors.
