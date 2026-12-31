# 87.0 Strong censorship as a finite linear inequality

**PROVED under cited inputs.** For the Lipschitz extension target S in 77 there is an exact reduction to perturbing finitely many regular paths. It uses no coordinates across a boundary and no unknown extension metric. The finite test uses linear inequalities with coefficients obtained by parallel transport and integration of velocity components. In particular it allows simultaneous cancellations between many paths. A large holonomy on an individual loop is only one way to violate it.

## 87.1 The test

Use the anchors $(p,P)$, $b$-length and $U$ of 78. Choose positive integers $K$ and rational $0<L<10^{-10}/K$. Paths $\gamma$ from $p$ of $b$-length below $L$ have endpoint $x$ and terminal frame $P_\gamma$. Include the constant path $o$. Identify concatenation with this empty path with the original path. Use the following **formal scalar variables** for one row at a time. Assign $z_x$ to each endpoint, and a row $w_\gamma\in\mathbb R^{1\times4}$ to each path. Use the same $z_x$ for equal endpoints. For an extension of a path by another piece $\sigma$ still within the budget let $h$ be the additional $b$-length, and
\[
       u=\int P_{\gamma,\sigma}^{-1}\dot\sigma
\]
the integrated velocity in the continuing parallel frame along that piece. Write $y$ for its endpoint. Impose the rows
\[
\begin{array}{rl}
 z_p=0,\quad w_o=e_i^{\mathsf T} & (i\text{ fixed, one of }0,1,2,3),\\
 w_\eta=w_\gamma(P_\gamma^{-1}P_\eta)&(\gamma,\eta\text{ end together}),\\
 |(w_{\gamma\sigma}-w_\gamma)_k|\le K h & (0\le k\le3),\\
 |z_y-z_x-w_\gamma u|\le K h^2.&
\end{array}                                                     \tag{87.1}
\]
Only concatenated paths of total length strictly below $L$ occur. All rows have form $|\ell_\lambda-c_\lambda|\le b_\lambda$, with zero tolerance for equalities. The $\ell_\lambda$ are finite formal linear combinations of the variables.

**CONJECTURE S2.** In each nonempty open subset of the anchor domain, for every fixed anchor and $K,L$, there is a datum with either proper survival of the anchor geodesic past $L/100$, or one index $i$ and finitely many rows and real multipliers $a_\lambda$ satisfying
\[
 \boxed{\quad\sum a_\lambda\ell_\lambda=0,\qquad
       \left|\sum a_\lambda c_\lambda\right|>
                         \sum |a_\lambda| b_\lambda.\quad}       \tag{87.2}
\]
Cancellation means coefficient by coefficient. All geometric input in this inequality is measured inside the smooth development.

**Theorem.** S2 is equivalent to S. At the individual spacetime level a Lipschitz extension exists exactly when some anchor and $K,L$ have short lifetime and **no** violation (87.2) for any row index. The proof also explains why the finite choice of paths need not include an injectivity test.

## 87.2 Necessity and linear duality

An extension gives a short geodesic as in 78.3. Normalize coordinates further by a translation and a linear transformation so $dF_pP=I$. This can be done with bounded coordinate changes since the anchor frames are selected arbitrarily close to a chosen extension frame. Fix uniform local Lipschitz and connection bounds first, then take $K$ large compared with these bounds, $L$ sufficiently small for 78.2 and the present budget, and finally put the anchor sufficiently near the missing point. In the original near-Minkowski coordinates the broken-path proof of 78.3 gives the lifetime bound. In the normalized coordinates the component derivative of the transported frame along every path is bounded in norm by $K$ times its $b$-speed by 78.2. Take $z$ from one coordinate of $F$ and $w$ from the corresponding row of $dF P_\gamma$. The first three rows follow. Integrating the change of the frame times the velocity gives the last row since the frame changes by at most $K h$ in operator norm over the piece. Thus (87.2) is impossible by summation.

Conversely, absence of (87.2) gives a simultaneous solution for every row index. For detail take the free real vector space on the row indices $\lambda$ for a fixed $i$ with seminorm $\sum|a_\lambda| b_\lambda$ on finite sums. On the subspace $\sum a_\lambda\ell_\lambda=0$ the functional $\sum a_\lambda c_\lambda$ is dominated by the seminorm. Extend it with that bound by Hahn–Banach (or first divide by the zero seminorm subspace). Subtract the extension from the functional with coefficients $c_\lambda$. The result factors through the span of the formal $\ell_\lambda$ and differs on each row from $c_\lambda$ by at most $b_\lambda$. Extend it linearly to the full space of finite formal expressions by completing a basis. Its values on individual variables solve (87.1).

## 87.3 Reconstruction on regular paths

Combine the four solutions into a map $F(x)$ and matrices $W_\gamma$. The equal-endpoint equations define a unique linear map $A_x=W_\gamma P_\gamma^{-1}$. We have $\|W_\gamma-I\|\le4 K L$ by using the constant initial path in the third row. Hence $A_x$ is invertible. In a small relatively compact coordinate ball about a fixed endpoint choose its reaching path and append straight coordinate segments to neighboring points. The frame and inverse stay bounded, and the strict budget has a margin for one further short segment between any two nearby points. For a segment from $x$ to $y$ the original parallel frame changes in coordinates by $O(|x-y|)$ by smoothness and the uniform frame bound. Consequently $h=O(|x-y|)$ and $u=P_\gamma^{-1}(y-x)+O(|y-x|^2)$ in these coordinates. The last two rows yield
\[
       A_y-A_x=O(|y-x|),\qquad
       F(y)-F(x)=A_x(y-x)+O(|y-x|^2)
\]
uniformly on a smaller ball. Thus $F$ is a $C^{1,1}_{loc}$ local diffeomorphism with $dF=A$. The metric in the image at any **specified lift** has matrix $W_\gamma^{-\mathsf T}\eta W_\gamma^{-1}$, within $40 K L$ of $\eta$. No agreement on different sheets is assumed.

## 87.4 A single sheet selected by causality

Let $D=L/20$ and use target coordinates $(t,x)$, here $x\in\mathbb R^3$. Parametrize by increasing target time. Consider paths from zero with $0<t<D$ after the start and spatial slope strictly less than $1/2$ in time, piecewise $C^1$ with strict one-sided bounds. Any lift starting at $p$ is timelike in $M$. Every such lift has $b$-length at most $4D$ since $\|W^{-1}\|\le2$ up to the first possible budget crossing and Euclidean length is below $2D$. Lifts are unique where defined by local inversion.

If one path to $y$ lifts, then every path of this kind to $y$ lifts with the **same endpoint**. Interpolate linearly in the spatial variable at fixed time. The set of homotopy parameters with a lift to that same endpoint is open by finite local inversions along a compact path and discreteness of the fiber. It is closed as follows. All successful lifts lie in a single compact causal diamond with fixed endpoints. Their auxiliary lengths and parallel frame sizes are bounded by 78.3. Consequently their auxiliary speeds in target time are bounded by the frame estimate. Pass to a uniform limit. All its points belong to $U$ by appending short connectors from the approximating paths to the limiting points, using $4D<L$ and bounded frame inverses. Thus the limit lifts the limiting path and has the given endpoint. This proves the assertion.

Let $V$ be the endpoints reached by lifted paths in this broad cone. It is open by following final segments under local inversion. There is a single inverse sheet $s:V\to U$ by the preceding result, locally the inverse of $F$. Its image is open. Each prefix is on the same sheet, and all strict broken paths to points of $V$ stay there after leaving zero. Thus the metric $G=s^*g$ is defined on $V$. Along any such lifted path its change in matrix norm on a subsegment is bounded by $C K$ times Euclidean length of that subsegment. Indeed the frame changes by at most $4K h$ by the third row and $h$ is at most twice target length. Inverse matrices are uniformly bounded, and the metric formula of 87.3 applies on all prefixes.

Restrict now to $T=\{0<t<D,\ |x|<t/8\}$. On $V\cap T$ this gives a uniform Euclidean Lipschitz bound. To see this, for two distinct target points $(t,x),(t',x')$ there put $d$ equal to their Euclidean distance and suppose $t\le t'$. For $d\ge t/10$ compare both by straight paths from zero, of combined length at most $2(t+t')\le42d$. Otherwise use the common predecessor $(t-4d,x)$ in the broad cone since $t-4d>0.6t$. The two segments from there have slopes at most $1/4$ and total length at most $11d$. Both broken paths from zero lift by the interpolation result. This proves the uniform estimate without any lower bound on distance to the missing boundary.

Extend the metric entries from $V\cap T$ to $T$ by taking the infimum over prescribed points of the entry plus its common Lipschitz constant times distance. This preserves the values by the two-sided inequality and is Lipschitz by the triangle inequality. Enforce symmetry and clip each entry to within $40KL$ of the Minkowski value. The resulting Lipschitz metric is Lorentzian since $160KL<1/2$.

## 87.5 Gluing and the countable conclusion

Glue $T$ along this sheet. Its identification graph is closed in $M\times T$. Indeed if endpoints converge in $M$ and target points converge inside $T$, take the lifts of straight paths from zero. They are in a common compact causal diamond by using a slightly later point than the limit endpoint. The closedness proof of 87.4 applies verbatim with times rescaled to the unit interval and gives a lift of the limiting straight path ending at the limiting point. This proves Hausdorffness as in 78.3.

Suppose now the anchor lifetime is at most $L/100$. Its curve maps by $F$ to a path of slope below $1/8$, with time speed close to one, by $\|W-I\|\le4KL$. It stays in the budget since proper length equals $b$-length for this geodesic. Its target endpoint exists strictly inside $T$ by the speed bounds. If the endpoint belonged to $V$, the lifted curve would converge in $M$ by continuity of the single sheet, with bounded velocities by local inversion, impossible for this geodesic. Thus gluing gives a proper Lipschitz extension of class 77. This proves the individual characterization.

Finally an obstruction to S2 on an open set gives extendibility on that whole set by the characterization. Conversely if S fails, 78 gives a nonempty open set carrying a single short-lifetime chart test. To see that one linear test works on an open set as well, take the countable tests in 78 with the smaller budget $L<10^{-18}d/K$. Their proof is unchanged since necessity allows arbitrarily small $L$. On such a chart the coordinates normalized linearly at the anchor have transported-frame derivative at most $10^6 K$ times $b$-speed by 78.2. With integer $K'=10^6K$ and unchanged $L$ the linear test fits its budget and fails to have a violation for every datum in the open set. Hence S2 fails. This proves equivalence.

**HEURISTIC.** The remaining issue is changing the developed velocities and parallel transports in a constrained perturbation enough to violate a finite cancellation inequality before the geodesic terminates. The algebraic reduction does not by itself show that this can be done.

## 87.6 Stability of a strict violation

**PROVED under cited inputs.** Even though exact cancellations can be destroyed by changes of coefficients, the event that **some** finite violation occurs is open within the anchor domain.

To prove this choose a finite witness. Include the constant path and add, for every path used, the two inequality rows starting at the constant path and appending that path. Include normalization. All scalar variables of this finite system are then bounded in absolute value by two in any feasible solution, since $h<L$, $|u|\le h$ and $K L<10^{-10}$. The finite system is infeasible by summation. Under nearby changes of data transport the same finite paths and their pieces as curves by the common compact regular identifications of 77, aligning the anchor. This preserves concatenations and all meetings. The strict length budgets persist, and the coefficients and tolerances converge by the parallel ODE. Thus the systems remain infeasible, since otherwise a limit in the fixed bounded box would solve the original one.

For each perturbed finite system write $D$ for the linear map of variables to the list of left sides and $B$ for the closed box of permitted values $[c_\lambda-b_\lambda,c_\lambda+b_\lambda]$. Infeasibility means $B$ misses the image subspace. Project the compact box orthogonally to the perpendicular space of that image. Its point $a$ nearest zero is nonzero and has $a\cdot y\ge |a|^2$ for each projected point $y$ by minimization along the connecting segment. Thus $a$ annihilates $D$ while $\sum a_\lambda c_\lambda-\sum |a_\lambda|b_\lambda>0$ by minimizing on the original box. This gives the perturbed violation.

Consequently for each anchor and budget the two successful alternatives of S2 form an open union on the anchor domain. If S2 holds, each complementary failure set is relatively closed with empty relative interior there. The individual characterization and countability imply S directly. Failure of S2 yields an open set of extendible data. This second proof of the generic equivalence uses no compactness of a putative extension atlas.
