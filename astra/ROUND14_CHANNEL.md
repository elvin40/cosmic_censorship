# 145.0 Entire escaping generators with vanishing curvature

**PROVED.** Assume 135 and the small threshold in 136 for one fixed pair of bumps and $l=b^{-1/2}$. Suppose on the late cap the parameter metric continues smoothly through **all** missing points with $0<t<T$ in the original ray parameters, locally with nondegenerate metric. One-sided smooth jets are sufficient if local continuations exist. These are coordinates on the sheet and need not give an injective spacetime chart. Then for **each** interior angle $z_*$ there is a future null pregeodesic lying wholly on the missing frontier, parametrized by $\sigma=s+B t$ of 130.2, defined for every sufficiently large $\sigma$, such that
\[
            0<t\le T-1,\qquad d(z(\sigma),z_*)\le C/\sqrt\sigma,
                    \qquad \nabla^m R=0\quad\text{for every }m\ge0 .
\]
No affine completeness assertion is made. Continuation of class $C^{4r+9}$ suffices for vanishing through order $r$. In particular $C^9$ and the absence of even one such curvature-free channel toward a prescribed interior angle would exclude the short cap under the other inputs. The original coordinates meet the frame bounds of 141 by 116.1. The graph regularity is only that implied by the causal and metric hypotheses.

## 145.1 Transport by a compressed past geodesic

Consider one rough differentiability point obtained by 144 with jets zero through order $2r+2$, using $4r+9$ derivatives of the metric. In a local smooth continuation run the limiting past geodesic of 141.2 backwards. Along every compact segment of its continuation inside the region of the hypothesis, it remains on the graph and positive-weight components relative to its tangent vanish, through order $2r+3$. Here the weights always use the future opposite of its past tangent as $l$.

Indeed start the paired past geodesics as in 141.2. In frames with time axis $e_0$ their velocities are $-H_j^{-1}e_0/\gamma_j$ and $-e_0/\gamma_j$. On the second side all finite affine intervals persist for sufficiently large $j$ by the past property and small speed, and the curves converge to the starting missing point. On the first side the geodesics converge on any compact continuation segment by smooth ODE dependence and cannot hit the graph from the interior by the past property. The limit stays on the graph because every regular limit point would contradict compact escape on the second side. For overlapping continuation neighborhoods use finite subdivision, with agreement of jets from the regular side. Equivalently these arguments continue the curve one short segment at a time.

Parallel translate the null frames used in 142.1 on the first side. In the second sheet their corresponding parallel vectors have sizes $O(\gamma_j^{-1}),O(\gamma_j),O(1)$ for the two null and the screen slots respectively on every such affine interval. This follows from the bounds at the start and bounded parallel transport along the short second path. The first-side frames converge to the parallel frame of the limiting geodesic, whose first null vector equals the negative of its velocity. The two paths have identical images. Thus bounded curvature jets on the second side give the stated positive-weight vanishing on the first, including at possible nondifferentiable graph points.

In that parallel frame each component of $\nabla^m R$, $0\le m\le r$, has zero affine derivative of order $m+3$. In fact this adds $m+3$ generator slots to weight at least $-m-2$. The resulting total order is $2m+3\le2r+3$. All its derivatives at the start through order $m+2$ vanish by 144. The component is a polynomial with zero initial coefficients. It vanishes along the full segment. In the smooth case the same starting point and same curve work at every order.

## 145.2 Reaching fixed windows

On regular points the inequalities of 130.2 are
\[
 \sigma'\ge c(\alpha+s|z'|+|t'|),\qquad
 t'\ge c_1s^2|z'|^2/\alpha-C_1H\alpha
\]
for future causal velocities, with zero angular speed when $\alpha=0$. They hold at the frontier by continuity of the metric, approximating first by strictly timelike vectors. Therefore $\sigma$ is a time coordinate there, and with $\sigma'=1$ one has
\[
                  t'\ge c_2\sigma^2|z'|^2-C_2H(\sigma) .
\]
On any segment in the window the total angular displacement from either endpoint is at most $C/\sqrt{\sigma_{\min}}$, by integration using $0<t<T$ and Cauchy–Schwarz with $\sigma^{-2}$.

Take $b_j\to\infty$. By 136 and 144 choose starting graph points in the windows centered at $z_*$, with $\rho\in(b_j,2b_j)$ and angular distance at most $1/\sqrt{b_j}$, carrying the required vanishing jets. Follow their compressed past geodesics down to a common sufficiently large $\sigma=S$. Indeed as long as $\sigma\ge S$ the displacement estimate keeps them inside a compact subcap for large $j$. There all frontier points have $t\le T-1$ because all higher times are interior to the missing set. On every fixed compact radial interval the launch lifetimes have a positive lower bound by regularity at zero and compactness. Thus each finite window of frontier points visited is compactly contained in the continuation region. The normalized velocities are bounded. In a finite cover the geodesic equation has bounded coefficients, and affine speed cannot vanish or become infinite in finite $\sigma$ range: for an affine parameter $\lambda$ the derivative of $\log|d\sigma/d\lambda|$ in $\sigma$ equals the negative Christoffel contraction in the $\sigma$ equation with the two normalized velocities. This is bounded on that compact window. Hence the continuation argument of 145.1 reaches $S$.

At $S$ pass to a converging subsequence of points and future $\sigma$-normalized velocities. On every fixed $[S,S']$ the curves remain in the compact frontier region with bounded velocities and accelerations by the normalized equation. Subsequence convergence with velocities and passage to the equation, followed by a diagonal choice, give one future null pregeodesic on the entire half-line. The jet equations pass by continuity. The angular estimate follows by comparison with the starting points at $b_j$ and taking the limit. This proves the claim.

**HEURISTIC limit.** The conclusion is a statement on limiting jets of the sheet, not about a regular null ray reaching infinity in the development. It does not identify a point of the original data at which any jet vanishes.
