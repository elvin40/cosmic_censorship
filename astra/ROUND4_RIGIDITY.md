# 48.0 A curvature test for continuous inextendibility, including vacuum

**PROVED.** Dimension $D\ge3$. Use the exit convention, scales $s$, orthonormal frames, normal coordinates $y$ and curvature convention of Section 46. Assume the rescaled metrics $h=s^{-2}g$ have uniform $C^5$ bounds on a normal ball of fixed radius along a sequence tending to a proposed exit.

## 48.1 Theorem

For the exit to exist, after passage to a subsequence there must be a spatial unit vector $n$ and $0\le b\le1$ such that
\[
    \sup_{\substack{|E|=1,\ E\perp n\\ E\ {\rm spatial}}}
       |R_h(e_0+b n,E,e_0+b n,E)|\longrightarrow 0               \tag{48.1}
\]
at the centers, identifying frames by components. In fact this holds for the limit direction and speed of the endpoint displacements at each sufficiently small fixed normal time $\delta$ of Section 46.2. A uniform positive lower bound in this test for **all** $n,b$ rules out the exit. No field equations are needed.

## 48.2 A bounded boosted chart

Use $p,q,l,U,B$ of 46.2. Write $U=U^0(e_0+b_j n_j)$ with $0\le b_j<1$ and choose any direction for zero speed. Use a pure boost in this direction. In $x$ coordinates, $y=lBx$, $G=l^{-2}(lB)^*h$, $p=0,q=e_0$. On the Euclidean ball of radius 100,
\[
                       \|G-\eta\|_{C^3}\le C\delta^2 .            \tag{48.2}
\]
The ball maps into the normal chart for small $\delta$. For $H_y=h_y-\eta$ the radial identity gives $H_y(y,\cdot)=0$. If a smooth covector field $A$ satisfies $A_y(y)=0$, then
\[
 A_y(W)=\int_0^1 t\big((D_y A)_{ty}(W)-(D_W A)_{ty}(y)\big)dt
\]
by differentiating $t A_{ty}(W)$ and using the derivative of the radial identity. Apply this to the first slot of $H$. The resulting coefficient, antisymmetric on the first pair, annihilates $y$ in the remaining slot, since
$(D_a H)_{ty}(b,y)=-H_{ty}(b,a)/t$
is symmetric in $a,b$. Apply the same formula to that remaining slot. Consequently $H_y(W,Z)$ is a bilinear form on $y\wedge W,y\wedge Z$ with coefficients uniformly bounded through three derivatives. The two factors of $l^2\|\wedge^2 B\|$ and division by $l^2$ cost at most $4\delta^2$. Further differentiation of the coefficients costs at most $\|lB\|\le2\delta$ per derivative. This proves (48.2). Extract a subsequence converging in $C^2$ on the closed ball of radius 90 to $G_*$ by equicontinuity. Take also $b_j\to b,n_j\to n$.

For any center in the ball of radius 6 the endpoint map of $G,G_*$ on initial velocities of Euclidean norm at most 40 is within $C\delta^2$ in $C^1$ of translation by the center. Indeed (48.2) bounds Christoffels and first derivatives by $C\delta^2$. Integrating the geodesic equation with a speed bootstrap of 41 up to time one gives this position estimate and keeps the solution inside radius 50. Differentiating gives the same bound on the differential error by Gronwall. The map is injective by integrating its differential on segments. Its image contains the ball of radius 15 about the origin, since solving for the velocity by subtracting the endpoint error is a contraction of the closed velocity ball into itself. The inverse and connecting geodesics depend continuously on endpoints and on the metrics under $C^2$ convergence by the same estimates.

Write $d_G(a,b)$ for the proper length of this direct geodesic when future timelike. It dominates the length of every future timelike path between the points inside radius 6. This follows by the radial identity and first-null argument of 46.2 in the normal coordinates of $a$. The path deforms to this geodesic by the radial homotopy inside radius 50. These arguments work for $C^2$ metrics by the first variation and $C^1$ dependence on initial velocity. Equality for a broken timelike geodesic requires the same radial path. Indeed equality in reverse Cauchy forces each tangent parallel to the radial tangent, so the direction in normal coordinates is constant and continuity at any noninitial break fixes the same direction.


## 48.3 Two comparisons of length

Use the extension chart of 46.4, with $p,q$ on the time axis, time separation $d$. The axis segment has physical length $(1+o(1))d\le sl$. Conversely the radial geodesic from $p$ to $q$ has length $sl$ and is confined to the chart by the homotopy of 46.4 in the original normal ball. Thus $sl\le (1+o(1))d$, since on the shrinking region any timelike path has length at most $1+o(1)$ times its coordinate duration. Here and below this bound follows from speed at most 2 and the quadratic form estimate by continuity. Therefore $d/(sl)\to1$. Translate extension coordinates to $p$ and divide coordinates by $d$. The corresponding metric divided by $d^2$ tends to Minkowski uniformly on fixed boxes. Denote these new coordinates by $z$. Both coordinate systems place $p,q$ at $0,e_0$.

The entire axis segment lies within $|x|< 4$. Indeed use its radial deformation in the unboosted chart starting from the radial geodesic. At any first contact with $|x|=4$ an interpolating path would still have $x^0$ monotone from zero to one and spatial speed at most 2 by (48.2), impossible.

Let $\mathcal D$ be the open flat diamond between $0,e_0$ in $z$. Take any finite chain of strictly timelike ordered points there and join them and the endpoints by straight segments. For all large $j$ this path lifts to the $x$ ball of radius 4. To see this, deform the axis segment to it by linear interpolation in the spatial variables at fixed $z^0$. All these paths are timelike for the extension metric for large $j$, since the finitely many slopes have a fixed margin. The parameters for which the whole path lies in the open image of the radius 4 ball form an open set by compactness. They also form a closed set. For each such parameter the lift has endpoints $0,e_0$ by injectivity and stays inside radius 3 by the same speed bound. The image of that closed smaller ball is compact for each fixed $j$. Pass to limits of parameters there. This argument does not assume a priori that the chart diamond is in the development.

Choose the countable dense set of rational points in $\mathcal D$ and include $0,e_0$. For each fixed point its lift is defined eventually. Extract a diagonal subsequence on which all those lifts converge to points $F(z)$ inside radius 3. For every strictly timelike ordered pair $a,b$ in this set,
\[
                d_{G_*}(F(a),F(b))=\sqrt{-\eta(b-a,b-a)} .        \tag{48.3}
\]
In fact the lifted straight segment has $G$ length approaching the right side, since the length ratio of the scale factors tends to one. The direct geodesic dominates it. For the other direction deform that lifted segment to the direct geodesic inside radius 50 by the normal-neighborhood argument of Section 48.2. Throughout this deformation the images stay in the extension chart within $|z|<10$, by the same first-contact argument as 46.4 with endpoints $a,b$. In those coordinates bounded speeds and uniform convergence give an upper bound on length of $(1+o(1))$ times the flat separation, plus $o(1)$. Explicitly parameterize by time. The length integrand is bounded above by $\sqrt{1+\epsilon_j-|v|^2}$ for spatial slope $v$ and $\epsilon_j\to0$. Concavity bounds the integral by the duration times this function at the mean slope. This proves (48.3) by continuous dependence of direct geodesics. The positive limiting length and time orientation ensure timelikeness in the limit.

## 48.4 Flatness at the center

The limiting chart is still normal at zero because radial lines remain affinely parameterized geodesics by $C^2$ convergence. For rational $a\in\mathcal D$ and rational $0<t<1$ the three distances of $0,ta,a$ give equality in the reverse triangle inequality in the limit. The direct geodesics joining their lifts stay inside radius 6 by the endpoint estimates of 48.2, since the lifts are inside radius 3. The equality statement thus gives $F(ta)=tF(a)$.

Apply (48.3) to $ta,tb$ for a strictly timelike ordered pair and send rational $t$ to zero. The direct initial velocity is $t(F(b)-F(a))+O(t^2)$ by the geodesic equation and local inverse estimate. Dividing the squared separation by $t^2$ shows that $F$ preserves the Minkowski norm squared of the difference. It preserves individual norms by radial normality. Polarization gives preservation of all pairings for ordered pairs. In any sufficiently small ball about a point of $\mathcal D$, choose $D$ linearly independent rational anchor points in $\mathcal D$ strictly timelike before the entire ball and strictly ordered among themselves. Such a chain exists on a short timelike line below its center and the inequalities are open, so perturb successively off the spans of earlier choices and take rational points. Their images have the same invertible Gram matrix. The linear Lorentz map defined by these bases agrees with $F$ on rational points of the ball by pairing with the anchors. On overlapping balls the maps coincide by density and linearity. The diamond is connected, so one Lorentz map $A$ works throughout.

Finally (48.3) says that $G_*$ agrees with $\eta$ on the open image $A\mathcal D$. Indeed at any rational $a$ and rational future timelike $W$, use $b=a+tW$ for small rational $t>0$. The same first-order initial velocity computation at $Aa$ gives $G_{*,Aa}(AW,AW)=\eta(W,W)$. Density, polynomial identity on an open cone and continuity prove the assertion. Thus $R_{G_*}(0)=0$ by continuity up to the vertex. For a spatial unit $E\perp n_j$ the boost fixes $E$, giving
\[
 R_G(e_0,E,e_0,E)=\delta^2 R_h(e_0+b_j n_j,E,e_0+b_j n_j,E)
\]
at zero. The left side tends uniformly to zero by $C^2$ convergence. As $\delta$ is fixed and $R_h$ bounded, projecting transverse vectors onto $n_j^\perp$ and normalizing gives (48.1). This completes the proof.
