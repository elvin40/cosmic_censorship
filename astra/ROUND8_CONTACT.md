# 84.0 Vacuum forbids a regular spacelike first contact of the affine lifetime

**PROVED under cited inputs.** This test is intrinsic to every smooth vacuum MGHD. It does not assume an extension, lack of cut points, or even injectivity of the family of rays. It applies to finite experiments on **any** regular null launch surface, including the far launches of 77.

Let $F(y,t)$ be a smooth three-parameter family of future null geodesics, with smooth initial points and nonzero initial velocities, affinely parametrized for $0\le t<A(y)$ up to their maximal lifetime. Take $A(y_*)=b<\infty$. Suppose a $C^1$ function $\phi$ touches $A$ from below there. Use a smooth choice of initial orthonormal frames parallel transported along the rays. Suppose locally uniformly for $y$ near $y_*$,
\[
             \int_0^{\phi(y)} |R|_{\rm frame}(F(y,t))\,dt\le B.       \tag{84.1}
\]
For any variation $\xi$ in label space let $J_\xi=F_y\xi$ and $X=F_t$. Their components have limits at the terminal point of the central ray. Then
\[
       \xi\mapsto |J_\xi+X\,d\phi(\xi)|_g^2\big|_{(y_*,b^-)}
                       \quad\text{cannot be positive definite}.       \tag{84.2}
\]
Here the square is Lorentzian. Thus **at every attempted spacelike first contact** curvature integrals must lose local uniform boundedness or the limiting Jacobi map must lose strict spacelikeness. One may test (84.1) only on the regular open subgraph. No curvature derivative bounds are imposed.

## 84.1 A bounded connection in a moving frame

On the open subgraph and near the contact time the components of $X$ are constant along each ray. The Jacobi equation for $J$ is a linear ODE with coefficient norm bounded in $L^1$ by a fixed multiple of $B$ plus the bounded time length (include $J'$ in the system). Gronwall gives uniform bounds on $J,J'$. Thus $J$ has a continuous limit up to the upper graph in components. Indeed compare to $J(y,\phi(y)-\epsilon)$ by the uniform derivative bound and take the uniform limit of continuous functions. Nothing here asserts continuity of $J'$ at that graph.

Assume for contradiction that the form in (84.2) is positive definite. The terminal $X$ is nonzero null and transverse to this spacelike plane. The matrix of $dF$ in the parallel frames is therefore invertible with bounded inverse near contact in the subgraph, extending continuously to the top there. Pull back the metric, using $F$ as a local isometry on this region even if several sheets overlap. The parallel frames give a continuous orthonormal frame up to the graph. The connection matrices $\omega_\mu$ of the frame in parameter directions are uniformly bounded. Indeed $\omega_t=0$ and commuting covariant derivatives gives $\partial_t\omega_i=R(X,J_i)$ in the frame. Its integral is bounded by (84.1) and the Jacobi estimates, starting with smooth initial values. This calculation is along the map and is valid even at earlier caustics.

Every sequence from this region tending to a point of the graph **where $A=\phi$** escapes all compact sets of the MGHD under $F$. Otherwise the corresponding geodesic segments start and end in fixed compact sets. They lie in a common compact causal region by globally hyperbolic diamonds and finite chronological covers of both endpoint sets. The auxiliary lengths and affine velocities are bounded as in 78.3. Their initial data converge and the geodesic ODE stays in a compact subset of the tangent bundle, so its limit exists beyond the indicated parameter. This contradicts the lifetime at the limiting label. In particular this escape holds at the contact itself.

## 84.2 Interior curvature on a cone

By an affine coordinate change in parameter space center the contact at zero and make its tangent plane horizontal and metric Minkowskian there. The subgraph is the past side since $X$ is future transverse. Write the new coordinates as $(z,x)$ with $r=-z$. Then $0<r\le r_0$, $|x|\le3r$ is regular if $r_0$ is small. The metric is continuous to the tip and the frame and its inverse stay bounded. The coordinate Christoffels need not be bounded. We give the modifications to 82–83 needed to handle this.

Use the energies of 82.2 with the following change. Use the transported orthonormal frame throughout, with future unit time vector $e_0$ (choose time orientation at launch). For each differentiated two-form take the future causal current of 82.2 in this frame, and sum. Use its positive flux through the horizontal ball as the squared energy. It is uniformly comparable to the integral of the squared frame norm since the frame and slice normal are uniformly timelike with bounded relative boost. All frame derivatives in the divergence calculation are covariant and use only $\omega_\mu$ and the frame components. Thus the same differential energy inequalities hold without any derivatives of the slice normal. The boundary sign is unchanged by the speed bound. The scaled Sobolev estimate uses coordinate derivatives of **frame components** controlled by the connection matrices and the next covariant derivative. It needs no derivatives of the coframe.

One further detail matters for (83.1). Changing the first curvature pair from coordinate to orthonormal slots now has only continuous coefficients up to the tip. Do not differentiate this change. Instead write $U$ for the full curvature array in the transported frame and $V_{ij}$ for the endomorphism components of $R(\partial_i,\partial_j)$ in this frame, $i,j$ spatial. Then $V=D(z,x)U$ for a continuous matrix $D$. The map $D(0,0)$ is injective on the fixed finite dimensional vector space of algebraic vacuum curvature arrays by the spatial determination argument of 83.1 in the limiting spacelike plane. Choose a **constant** left inverse $H$ on its range, extended linearly. Then
\[
       U\cdot HV\ge\tfrac12 |U|^2
\]
on a sufficiently small cone by continuity. Since $V_{ij}=\partial_i\omega_j-\partial_j\omega_i+[\omega_i,\omega_j]$, pair $HV$ with $|U|^2 U$ and integrate by parts exactly as in 83.1. The constant $H$ costs no derivative. The boundary term is bounded by $C\int_{\partial B}|U|^3$, and the interior terms by $C\int_B(|U|^3+|U|^2|\partial_x U|)$. The same ball divergence estimate proves (83.1). Consequently the induction of 83.1 gives
\[
                 |\nabla^aR|_{\rm frame}\le C_a r^{-a-3/2}
\]
for every fixed nonnegative integer $a$ on the cone.

## 84.3 Acausality despite possible overlaps

Construct a timelike geodesic approaching the tip in the cone. As in 83.2, start on the vertical at $(-\eta,0)$ and integrate backwards with vertical unit terminal velocity. Here evolve frame velocity $v$ by
\[
              \dot x^\mu=e^\mu_a v^a,\qquad
              \dot v=-\omega_\mu \dot x^\mu v
\]
where $x^\mu$ includes $z$. The second equation bounds change of $v$ by $C u$ on a short parameter interval of length $u$ for initially bounded velocities. By continuity of the frame at the tip the coordinate velocity stays arbitrarily close to vertical on a sufficiently small fixed interval, uniformly for small $\eta$. Thus the curves stay strictly in the cone with $-z$ comparable to $\eta+u$. Take a sequence $\eta\downarrow0$ and use continuous dependence on compact interior subintervals and compactness of the velocities in the frame to obtain a geodesic $\gamma$ with limiting unit vertical tangent. In detail, initial frame velocities converge to the representation of the vertical, and the uniform derivative bound controls them all the way to zero. Positions are equi-Lipschitz. The equations pass to the limit on any compact negative interval. In particular $\gamma(-\epsilon)/\epsilon\to(-1,0)$.

Use the same scaled spacelike exponential disks of radius two with margin as in 82.3. Along bounded scaled segments the transported frame components of parallel fields change by $O(\epsilon)$ because the connection matrices are bounded in the original coordinates. Coordinate components differ from constants by $o(1)$ by continuity of the frame. The velocity estimates keep the disks and a small thickness inside the regular cone, with the margins in 82.3. The Jacobi coefficients in parallel frames are $O(\sqrt\epsilon)$ by 84.2. Hence in the scaled parameter chart the exponential and its first differential converge to translation of the identity by the integral equation for $J$ and the frame comparison. All higher **intrinsic** metric derivatives converge in normal coordinates by the differentiated Jacobi and frame equations of 82.3.

It remains to prove that the disks mapped into $M$ are embedded and acausal. Suppose two different disk points have the same image or have images connected by a future causal arc. Lift the arc backwards from the terminal point inside the parameter cone by local inversion, including a constant arc in the equality case. Stop on $z=-d$ with $d>0$ small and fixed. The speed bound $1.1$ and the initial disk margins ensure the lift cannot first reach the lateral boundary $|x|=-3z$. For each fixed disk the lift continues until its initial endpoint or the bottom by compactness of the intervening parameter region and local inversion. For example parametrize by the original arc on a compact interval. At a putative stopping parameter the monotone time and bounded spatial speed give a unique limit in that region. If the bottom is reached, the initial disk point maps into the causal past of a fixed compact image of that bottom and future of a fixed earlier point on the vertical. The latter follows by timelike straight lines in the cone. This contradicts escape at the tip along any such sequence of disks.

One must also exclude finishing at a different preimage of the initial disk point. Apply [85](ROUND8_SHEETS.md), which uses only escape, the frame bounds of 84.1 and the curvature bound of 84.2. Choose $d$ so small that this entire truncated cone is injective. Now the lift must reach the specified initial disk point. The nearly horizontal disk and the speed estimate rule out such a causal connection, as the time difference of distinct disk points is $o(1)$ times their spatial distance. The closed disks are embedded and acausal in $M$ for all sufficiently small scales. By the Cauchy slice enlargement and open disk argument in 82.3 the timelike geodesic $F\circ\gamma$ continues in the MGHD past its putative endpoint. This contradicts escape. Thus (84.2) holds.

**HEURISTIC limit.** This is a necessary condition at every finite lower contact. It gives no a priori curvature bound on the actual family of incoming rays.
