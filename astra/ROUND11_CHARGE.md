# 109.0 A compulsory nonlinear cost for the same loop

**PROVED under stated inputs.** Use the supported norm and scaled coordinates of [105](ROUND11_LOOPS.md). Let $d_0=(I,0)$ in these coordinates, $\epsilon=\|d-d_0\|_{H^{s+2}\times H^{s+1}(B_4)}$, and write $\mathcal H$ for loop transport in the normal and Gram–Schmidt frame **on the slice**, before prefix conjugation. Use any fixed finite list of regular piecewise smooth loops inside $B_3$, including those of 105. Uniformity is for this fixed list and $s$. No KID assumption is needed here.

1. Fix $b>0$. Every twice differentiable supported vacuum arc based at $d$ with unit initial velocity and with $|(\mathcal H_{01})'|\ge b$ on some loop satisfies, for all sufficiently small $\epsilon$,
\[
                       \epsilon\|d''\|\ge c_b>0.                \tag{109.1}
\]
In particular there is no such arc at $\epsilon=0$. This applies to the unit direction constructed in 105.2–3, since the prefix variation was killed before smooth approximation and the intrinsic derivative stays large.
2. If $d+w$ is another exact vacuum datum with $w$ supported in $\overline B_3$, $t=\|w\|>0$ small, and
\[
        |\mathcal H_{01}(d+w)-\mathcal H_{01}(d)|\ge b t ,
\]
then $t\le C_b\epsilon$ for sufficiently small $t,\epsilon$. The same is true with any matrix component. This is independent of parameter choices and applies to changes which are not on any given arc.
3. A refinement replaces $\epsilon$ on the right of the finite-change bound by
\[
 \nu(d)=\left\|a\longmapsto\int_{B_3}(D\Phi_d a)_{\rm Ham}\,dX
                    \right\|_{E_V^*}\le C\epsilon ,
\]
and replaces $\epsilon$ by $\nu(d)$ on the left in (109.1). Here $E_V$ is the supported space of 96 and $\Phi_{\rm Ham}=R_h+(\mathrm{tr}_h k)^2-|k|_h^2$. In particular the cost is governed by how close the constant lapse is to a local adjoint solution.

## 109.1 The flat quadratic form

For a supported flat linearized solution $(h,q)$ extend by zero to all of $\mathbb R^3$. Put
\[
 {\mathcal T}(h,q)=\int D^2\Phi_{d_0,\rm Ham}[(h,q),(h,q)]\,dX.
\]
It is nonpositive. If zero, the first variation of every closed loop transport in the slice frame vanishes. Here are details.

The metric contribution is
\[
                 -\int\langle D\mathrm{Ric}_I[h],h\rangle .
\]
Indeed the scalar variation at a metric $g$ is $-\langle\mathrm{Ric},h\rangle+\nabla^i\nabla^j h_{ij}-\Delta\mathrm{tr}\,h$, by differentiating the inverse and the connection formula of 88.2 and contracting. Integrate with the metric density, dropping the divergence. Density variation gives $R\,\mathrm{tr}\,h/2$. Differentiate at flatness using $DR_I[h]=0$. This also eliminates the terms from differentiating the density in the second variation of the original functional. The second-form contribution is $2\int((\mathrm{tr}\,q)^2-|q|^2)$. The computations hold by the Sobolev regularity and compact support.

At each nonzero Fourier frequency use an orthonormal frame with first direction $\xi/|\xi|$ and transverse indices $A,B=2,3$. Then $\widehat h_{22}+\widehat h_{33}=0$. The symbol of twice the linear Ricci tensor is
\[
 |\xi|^2\widehat h_{ij}+\xi_i\xi_j\mathrm{tr}\widehat h-
 \xi_i\xi_k\widehat h_{kj}-\xi_j\xi_k\widehat h_{ki}.
\]
Only the transverse block survives. The momentum equation gives $\widehat q_{1A}=0$ and $\widehat q_{22}+\widehat q_{33}=0$. Therefore in unitary Fourier convention
\[
 {\mathcal T}=-\int \left(\tfrac12|\xi|^2\sum_{AB}|\widehat h_{AB}|^2+
                        2\sum_{AB}|\widehat q_{AB}|^2\right)\,d\xi.
\]
Equality makes the metric symbol a symmetrized product of $\xi$ with a vector, and the second-form symbol proportional to $\xi\otimes\xi$. Substitution into the linearized connection $\tfrac12(\partial_i h_{jk}+\partial_j h_{ik}-\partial_k h_{ij})$ shows that its curl in the path index $i$ vanishes (the symbol has a factor $\xi_i$). The curl of each column of $q$ vanishes too. Thus every component of the first connection variation along the slice is a closed one-form, since changing the spatial frame adds only an exact matrix differential at flatness. They integrate to zero on closed loops by radial integration on the ball. Differentiating parallel transport at zero connection proves the assertion.


## 109.2 Quantitative consequences

For a unit supported pair $v$ write $T_d(v)=\int D^2\Phi_{d,\rm Ham}[v,v]$. There exist $\epsilon_b,\delta_b,c_b>0$ such that for $\epsilon\le\epsilon_b$, $\|P_dv\|_{H^s}\le\delta_b$ and any $|D\mathcal H_d[v]_{ij}|\ge b/2$, one has $T_d(v)\le-c_b$. Otherwise take sequences with the first two bounds tending to zero, $T_d(v)>-1/j$, and fix the loop and component by subselection. Unit supported pairs admit a subsequence converging in $C^2$ on the ball in both components since $s$ is large (bounded third derivatives by Sobolev embedding, then compactness by equicontinuity). The limit is supported, solves the flat linearization, and preserves the derivative bound by the linear transport equation and convergence of coefficients. Its quadratic integral is nonnegative by convergence. This contradicts 109.1's flat computation. The constants here are existential uniform constants. They are not numerical estimates.

The functional defining $\nu$ vanishes at flatness by integrating the double divergence. Operator norm continuity with Lipschitz bound follows from Sobolev multiplication. On an exact arc with $v=d'(0)$, twice differentiating constraints gives $|T_d(v)|\le\nu(d)\|d''\|$. For a finite change take $v=w/t$. Uniform Taylor estimates on a small ball about flatness give $\|P_d v\|_{H^s}\le C t$, and the component derivative has magnitude at least $b-Ct$. The constraint map has bounded third derivative on this ball by the products and inverse series of 96.2, and the finite loop has bounded second derivative by 105.3. Integrating the scalar Taylor expansion gives
\[
                  c_b t^2/2\le t\nu(d)+Ct^3 .
\]
Absorb the last term for small enough $t$. This proves all assertions.

## 109.3 A limitation on backward insertion

**PROVED under the same inputs.** For the chart of 105 the selected velocity has an intrinsic boost derivative bounded below independently of the inverse constants. Thus $M^2\ge c/\nu(d)$, and the radius certified by that second derivative bound cannot exceed $C\nu(d)$. On a fixed smooth slice in spatial normal coordinates one has $\epsilon=O(r)$ and even $O(r^2)$ if the second form vanishes at the center. Indeed the metric has no linear spatial term there, and the scaled second form gains one factor $r$, with each scaled derivative gaining one more. Taylor's theorem through the chosen Sobolev orders gives these bounds. In the latter case the certified interval is $O(r^2)$ against a loop tolerance of order $K r$ for the fixed loops of 105 (their scaled lengths are bounded below). More generally on any sequence with $\nu=o(Kr)$ no supported finite perturbation with intrinsic signal at least $b$ times its small norm can generate an intrinsic change of order $Kr$. This follows by the uniform upper derivative bound and part 2.

**HEURISTIC limit.** This rules out a specific high-efficiency insertion mechanism. It leaves open low-efficiency larger changes, changes supported outside the shrinking ball, and actual changes of the transported prefix. At moving points of an incomplete spacetime there is no uniform Taylor scale. The proof also explains why evolving a compact pulse backwards cannot by itself undo a charge obstruction already present on the late slice.

## 109.4 A third-order upper bound on every fixed smooth slice

**PROVED.** On any fixed smooth slice in spatial normal coordinates, the acceleration bound strengthens to $\|d''\|\ge c_b r^{-3}$ and the finite change bound to $t\le C_b r^3$, with constants now allowed to depend on the local smooth data. In scaled coordinates write
\[
 g=I+r^2 h_2+O(r^3),\qquad k=rK+r^2K_1+O(r^3)
\]
where $h_2$ is homogeneous quadratic, $K$ constant and $K_1$ homogeneous linear, by Taylor through the needed finite orders. Pair the two constraints, in the convention of 77 with no factor two on momentum, with lapse $1+r^2 l$ and shift $rY+r^2 Z$ against coordinate measure. We show that the linear functional of supported variations has norm $O(r^3)$.

On second-form variations the Hamiltonian adjoint coefficient through order two is
$2r[(\mathrm{tr}K)I-K]+2r^2[(\mathrm{tr}K_1)I-K_1]$. The momentum adjoint on that slot is the flat expression $-\mathrm{sym}\,\partial X+I\,\mathrm{div}X$ for shift $X$ through this order, since metric corrections start at order two. Take $Y=-2K X_{\rm coord}$ and $\mathrm{sym}\,\partial Z=-2K_1$. For any linear symmetric $F_{ij}=F_{ij,a}X^a$ take
$Z_i=(F_{ij,a}+F_{ia,j}-F_{ja,i})X^jX^a/2$ and differentiate to obtain $\mathrm{sym}\,\partial Z=F$. This cancels both orders.

On metric variations before adding $l$, the order zero term integrates away and there is no order one term. The coefficient at order two after integration by parts is a constant symmetric matrix $C$. Indeed in scalar curvature the order two corrections have coefficients linear in $h_2$ on second derivatives of the variation, in $\partial h_2$ on first derivatives, and in $\partial^2h_2$ on undifferentiated variations, by the coordinate Ricci formula. Each becomes constant. The algebraic terms have two factors of $K$. The momentum contributions at this order use one factor of $K$ and one of $Y$ on a first derivative of the variation, giving a constant after integration by parts. Terms containing $\partial k$ here are of higher order. Choose the quadratic lapse correction with Hessian $-C+(\mathrm{tr} C)I/2$. Its flat adjoint $\mathrm{Hess}\,l-I\Delta l$ cancels $C$. The remaining bound follows by Taylor with derivatives on the fixed ball. The change to the integrated second variation is only $O(r)$ on unit vectors, so the negative gap in 109.2 persists. Apply that argument with this pairing to obtain both bounds.

**HEURISTIC scope.** These rates concern support inside the scaled ball and the same efficiency threshold. They do not give a uniform bound along a family of slices approaching a missing point.
