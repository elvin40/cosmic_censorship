# 136.0 Positive expansion at the angular scale of the returns

**PROVED under stated inputs.** Take any datum satisfying [135](ROUND13_SHEET.md). Use the launch and curvature bounds of 99 with threshold sufficiently small depending on launch constants and budget. On a smaller cap use $\rho=s-t$, original angles $z$, and first missing time $t=a(\rho,z)$ at fixed $(\rho,z)$ as in 130.4. Express the future null area current $J=(J^\rho,J^z)$ against $d\rho\,d\Omega$. Write $D(z)>0$ for the limiting outgoing area density divided by $s^2$ relative to round area in 77, $w_b$ for the supremum of $w$ of 99 for $b\le s\le 3b$ through the budget.

For smooth nonnegative nonzero bumps $\eta$ supported in $(1,2)$ and $\psi$ supported in the unit disk put in orthonormal round normal coordinates
\[
 \psi_l(z)=\psi(\exp^{-1}_{z_0}(z)/l),\qquad \phi=\eta(\rho/b)\psi_l.
\]
Uniformly for centers in a compact subcap and $0<l\le l_0$ small enough,
\[
 \frac{\langle\operatorname{div}J,\phi\rangle}
      {\int 2\rho D(z)\phi\,d\rho\,d\Omega}
 =1+O\left(w_b+o(1)+\frac{1}{l\sqrt b\log b}\right).           \tag{136.1}
\]
Thus expansion tested this way is positive eventually at width $c/\sqrt b$ for each fixed $c>0$ and sufficiently small threshold depending also on the fixed bumps. The ratio tends to one if $w_b=o(1)$ as in 95.1. This concerns the actual missing sheet including jumps.

## 136.1 Tangential columns

The timelike field $W=\partial_s+\partial_t$ gives the graph as in 130.4. For large $\rho$, $0<a\le T-1$. The regular portion is below it by the past property of 116.1. Slopes in $d\rho,\rho\,dz$ are uniformly bounded. Indeed small fixed perturbations of $W$ in these scaled components are future timelike by (99.2) and $g(X,W)=-1$. If the graph rose faster, a segment from a missing point would reach a regular point below the higher end, impossible by the past property.

In the transported null basis $(L,E_1,E_2,X)$ with $g(L,X)=-1$ and orthonormal screen write $D_0=s|\xi|$, $u=da(d\rho,\xi)$. At the graph the tangential coframe values satisfy
\[
 B(d\rho,\xi)=\alpha L+ Z_0(\xi)+e+(u+\beta)X,\qquad
                  \alpha=d\rho+u-\zeta(\xi)
\]
with initial screen map $Z_0$ and
\[
 |e|\le C[(w_b+1/b)D_0+\sqrt H|\alpha|],\quad
 |\beta|\le C[(1/b+\sqrt H)D_0+H|\alpha|],\qquad H=1/(b\log^2 b).
\]
Indeed 99.1 applies on regular translates $t=a-\delta$, $s=\rho+t$. Use corrected coordinates of 116.1, bi-Lipschitz through the graph. Their tangential derivatives on translates converge distributionally and weakly against integrable tests on compact subsets by uniform convergence and uniform Lipschitz bounds. The coframe in corrected coordinates extends continuously. Multiplication gives the tangential coframe in the limit. Linear equalities and convex norm bounds pass by testing on fixed rational tangents and dual directions against nonnegative functions. Launch coefficients are smooth on the fixed window. The image plane of $B$ is null by 135.1, since graph parametrizations are locally bi-Lipschitz.

The radial column has nonnegative square, so for $v=a_\rho\ge0$,
$2(1+v)v\le C H(1+v)^2$, giving $v\le C'H$. The oscillation of $a$ at fixed angle on $[b,2b]$ is $O(1/\log^2 b)$. Indeed 99.3 bounds oscillation of original lifetimes on $[b,3b]$ by comparison with $b/2$ for radii through $2b$, then with $b$. At the first missing point $A(\rho+a,z)\le a$ and earlier $A(\rho+t,z)>t$, so the same bounds bracket $a$. Integration of both parts gives for almost every $z$
\[
                  \int_b^{2b}|v|\,d\rho\le C/\log^2 b.          \tag{136.2}
\]

## 136.2 Area and drift

In scaled input axes $(\partial_\rho,s^{-1}\partial_{\rm angle})$ with orthonormal round angular axes, $B$ is uniformly bounded and bounded below in Euclidean norms. Indeed from its $L$ component recover $\alpha$, then the screen estimate bounds $D_0$ by $C|B|$ by absorption, then the $X$ component bounds $u$, then recover $d\rho$. Put $m=B^t g B$ in these axes. Its adjugate equals $j j^t$, where $j$ represents the future null current with density in these axes. To see this choose tangent coordinates with first vector future null and the others spacelike orthogonal to it. Then the cofactor is the screen determinant in slot one and zero elsewhere. The definition by raised graph conormal times volume in 128 gives the same square as in 128.3 by direct inversion. Both transform as the square of a vector density under tangent basis changes. This algebra at differentiability points also defines the current under bi-Lipschitz changes of graph coordinates.

All entries are bounded, and $m_{11}=O(|v|+H)$ for radial index one. Positivity gives mixed entries $O(\sqrt{|v|+H})$. Thus the angular components of $j$ are $O(\sqrt{|v|+H})$ by cofactors. For small $|v|$, pairing the radial column with each scaled angular column shows $|da(0,\xi)|\le C\sqrt{|v|+H}$ for $s|\xi|=1$, since $1+v$ is bounded below and all other errors in this pairing are $O(|v|+\sqrt H)$. The angular block is therefore the scaled launch metric up to $O(w_b+1/b+\sqrt{|v|+H})$. The radial component of $j$ is positive in this range for sufficiently small errors, since the radial column is close to $L$, the angular components of $j$ are small and its radial magnitude is the square root of the angular determinant bounded away from zero. Enlarging constants for the remaining bounded range gives, after restoring the axes,
\[
 J^\rho=\rho^2[D(z)+O(w_b+o(1)+\sqrt{|v|+H})],
 \qquad |J^z|\le C b\sqrt{|v|+H}.
\]
Here $s=\rho+O(1)$ and the outgoing area limit is uniform. By (136.2) the integral of the square root over the radial interval is $O(\sqrt b/\log b)$ uniformly almost everywhere. Integrate $-J\cdot d\phi$ and integrate the leading radial term by parts. The leading answer is comparable to $b^2l^2$. The radial derivative costs $C/b$ on volume $O(bl^2)$ and the angular derivative $C/l$ there, giving (136.1).

**HEURISTIC limit.** One cannot pass from a family of tests on dyadic windows to a positive lower bound for all tests in any open set by shrinking the angular support only.
