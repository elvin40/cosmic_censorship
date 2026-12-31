# 46.0 A continuous extension obstruction from small timelike diamonds

**PROVED.** Use signature $(-+++)$ and $R(X,Y,X,Y)=g(\mathrm{Riem}(X,Y)Y,X)$, positive on round spheres.

## 46.1 Theorem 46

Let $(M,g)$ be a smooth time oriented spacetime of dimension four. Consider any smooth segment timelike also at its endpoint in a continuous Lorentzian extension with smooth isometric open embedding, future directed in the image until a first missing endpoint. Suppose along each such candidate there is a sequence of points $p$ tending to its endpoint, scales $s>0$ and future orthonormal frames for $h=s^{-2}g$ at $p$ with these uniform properties.

* The exponential map in these frames gives normal coordinates on a fixed Euclidean ball about zero. Curvature and its first covariant derivative for $h$ have bounded components in the frames transported parallel along the radial geodesics.
* At the origin for all future $h$-unit timelike vectors $U$ and fixed $c>0$ independent of point and vector,
\[
   6\operatorname{Ric}_h(U,U)-\operatorname{Scal}_h\ge c(U^0)^2. \tag{46.1}
\]

Then no such future exit exists. The time reverse holds. It suffices to verify the assumptions on future inextendible timelike curves. A sufficient condition for the first bullet is a uniform size coordinate box with $h(0)=\eta$ in the indicated basis and uniform $C^3$ bounds. Indeed shrink for uniform inverse bounds. For small initial velocity $y$, the geodesic ODE gives speed $O(|y|)$ up to time one and the differentiated equation gives endpoint derivative $I+O(|y|)$ by integration using the bounded Christoffels and first derivatives. Integrating this derivative along segments gives injectivity on a uniform ball. The parallel transport equation has bounded coefficients and the curvature bounds follow by differentiation of the metric.

## 46.2 Boosts

In normal coordinates for $h$, using Euclidean component norms,
\[
 h_y(W,W)=\eta(W,W)-R_p(W,y,W,y)/3+O(|y|\,|y\wedge W|^2). \tag{46.2}
\]
Vary the initial velocity by $W$. In parallel coordinates the Jacobi field satisfies $J''=-\mathrm{Riem}(J,y)y$ by commuting the two variation derivatives of the geodesic equation. It starts at $0$ with derivative $W$. Curvature differs from the initial value by $O(|y|)$ by the assumed derivative bound. Twice integrating gives first $J(t)=tW+O(|y|^2|W|)$ by absorbing a constant times $|y|^2\sup|J|$, then $J(1)=W-\mathrm{Riem}_p(W,y)y/6+O(|y|^3|W|)$. Squaring gives an error $O(|y|^3|W|^2)$. The pairing of $J$ with $y$ has second derivative zero, so $h_y(y,W)=\eta(y,W)$. Thus both the metric difference and curvature term annihilate $y$ in a free slot. Projecting $W$ Euclidean orthogonally off $y$ in the error proves (46.2).


Fix a small $\delta>0$ independent of the sequence. Follow the curve from $p$ to normal time $y^0=\delta$, calling that point $q$. Cone speeds are at most 2 on a uniform small ball by (46.2), so the curve must reach that time inside the ball. Otherwise it would approach the missing endpoint confined to a compact subset of the image. Every displacement from $p$ along it is future timelike for $\eta$. This holds initially by smooth timelikeness. At a first nonzero null displacement the derivative of $\eta(y,y)$ would be $2h_y(y,\dot y)<0$ by the radial identity. Write $y(q)=lU$ with $l>0$ and $U^0=\delta/l$. The $h$ length from $p$ to $q$ is at most $l$ since the derivative of $\sqrt{-\eta(y,y)}$ is $-h_y(y/\sqrt{-\eta(y,y)},\dot y)$, at least the proper speed by reverse Cauchy.

Take a boost $B$ carrying $e_0$ to $U$. Put $y=l B x$ and divide the pulled back metric by $l^2$ to obtain $G$. Thus $p=0,q=e_0$. On $|x|\le3$,
\[
 G_x(W,W)=\eta(W,W)-{\cal R}(W,x,W,x)/3+O(\delta^3|W|^2),
 \qquad {\cal R}=l^2 B^*R_p .                                    \tag{46.3}
\]
Indeed $\|B\|,\|\wedge^2 B\|\le 2U^0$ since its singular values are $e^\chi,1,1,e^{-\chi}$ with $\cosh\chi=U^0$. Use these bounds in (46.2). Antisymmetry on both curvature pairs gives $|{\cal R}|\le C\delta^2$ by the same bivector estimate. The ball lies in the normal chart for small $\delta$ and constants are independent of $l/\delta$.

## 46.3 Volume from below

Write $x=(t,r n)$ for a unit spatial direction $n$. Put $E(n)={\cal R}(e_0,n,e_0,n)$. Consider
\[
 0<t<1,\quad 0\le r<\min\{t,(1-t)(1+E(n)/6-C_0\delta^3)\}.       \tag{46.4}
\]
Each point lies on a broken timelike path from $p$ to $q$. Use straight chords. The first is radial. On the second, with velocity $W=e_0-x$, at every point $z$ we have $ {\cal R}(W,z,W,z)=r^2 E(n)$ by antisymmetry. Its norm squared is thus
$-(1-t)^2+r^2(1-E(n)/3)+O(\delta^3(1-t)^2)$,
negative for large fixed $C_0$ and small $\delta$. Orientation follows by closeness to Minkowski and the future central radial geodesic.


Let $P,S$ be the Ricci and scalar contractions of $ {\cal R}$ with $\eta$. The volume density is $1-P(x,x)/6+O(\delta^3)$ by expansion of the determinant. The flat diamond has volume $V_0=\pi/24$ by integrating balls of radius $\min(t,1-t)$. The change in volume from the altered boundary relative to $V_0$ is
\[
       \tfrac12\cdot3\,\operatorname{avg}_n E(n)/6+O(\delta^3)
                   =P_{00}/12+O(\delta^3).
\]
Indeed only the upper half contributes at first order. The switch time moves by $O(\delta^2)$ over which the radius difference is $O(\delta^2)$, giving $O(\delta^4)$ error. On the flat diamond the averages of $t^2$ and each spatial coordinate square are $4/15$ and $1/30$. For the first divide $\int_0^{1/2}(t^2+(1-t)^2)t^3dt$ by $2\int_0^{1/2}t^3dt$. For the second use the spatial ball mean $t^2/5$ on the lower half by radial integration and reflect. Mixed averages vanish. The quadratic density correction may be evaluated there with error $O(\delta^4)$ since $P=O(\delta^2)$. Hence the physical volume of (46.4) divided by $V_0(sl)^4$ is
\[
 1+P_{00}/12-\tfrac16(4P_{00}/15+(S+P_{00})/30)+O(\delta^3)
 =1+(6P_{00}-S)/180+O(\delta^3).
\]
Now $6P_{00}-S\ge c l^2(U^0)^2=c\delta^2$ by (46.1). Fix $\delta$ so this ratio is at least $1+c\delta^2/360$.

## 46.4 Volume from above

Straighten the smooth exiting curve to a time axis in a smooth chart with metric Minkowski at the endpoint, using complementary orthonormal vectors there and the inverse function theorem. Both $p,q$ tend there. Their chart time separation $d$ satisfies $(1+o(1))d\le sl$ by the physical length of the axis segment and 46.2.

All broken paths above lie inside this chart for sufficiently late $p$. Indeed deform any path to the central radial geodesic by using a radial line from $p$ to a moving point of the path followed by the rest of the path. The first-null argument in 46.2 applies to every path, including at a corner using the derivative from the left. Thus all interpolating paths are piecewise future timelike allowing zero-length pieces. Apply the same deformation to the original segment. This gives a continuous homotopy in $M$ with fixed endpoints.

Take a closed coordinate box about the exit, inside the chart with cone speeds at most 2. Starting at the axis segment there cannot be a first homotopy parameter reaching the boundary of this box. A path still in the closed box has monotone time and spatial displacement at most $2d$ from the axis. Its orientation is fixed at $p$ and consistent along it by continuity of the future cones. Thus all paths stay in a shrinking box where the speed bound improves to $1+o(1)$ and the volume density to $1+o(1)$ uniformly. The image of (46.4) is inside that widened flat diamond. Its volume is at most $(1+o(1))V_0d^4\le (1+o(1))V_0(sl)^4$, contradicting the fixed excess. This proves the assertion.

## 46.5 Two-sided application without symmetry

**PROVED under the cited stability inputs in 45.** In the full smooth $S^3$ Einstein–massless real scalar constraint space with $\mathrm{Ric}=d\phi\otimes d\phi$ and $\Lambda=0$, an open neighborhood of $(\gamma,0,0,\sqrt6)$, $\gamma$ the unit round metric, has continuously inextendible maximal globally hyperbolic developments. Both time directions and all connected smooth extension manifolds with continuous nondegenerate metric and smooth isometric embedding are included.

Indeed [45.2–45.5](ROUND4_VOLUME.md) give the two product ends and show that any timelike exit tends to $t=0$ on the appropriate end. Compactness of each intervening closed slab excludes a missing endpoint there, and the end cuts are Cauchy. At each sufficiently late point [45.8](ROUND4_SCALE.md) with $s=t(p)$ supplies the required charts and (46.1), since its scalar curvature is negative and its timelike Ricci bound holds even up to the null directions. Choosing the future or reversed future frame as needed proves the exclusion by 46.1–46.4. Every proper extension has an exit of one orientation by the broken timelike path argument in 45.1, with nonzero timelike tangent also at the hit. This proves the claim. The two-sided cosmological result imposes no integrability hypothesis on a putative extension. No spherical symmetry or fixed mean curvature is imposed on the perturbed data.


## 46.6 Prior work

**CITED, opened.** [Pengyu Le, Volume-Distance-Ratio Asymptote and Spacetime Inextendibility](https://arxiv.org/pdf/2507.23097), Theorem 1.7 (Theorem 6.1), gives a volume-to-distance test in the locally null-non-accumulating strongly causal extension setting. The comparison of these two quantities has precedent. Sections 46.2–46.4 use two interior endpoints and a radial deformation to control the entire region used in the estimate. They impose neither of those causality restrictions on the extension. [48](ROUND4_RIGIDITY.md) instead tests the distances of many subpairs.

