# 143.0 All polynomial curvature invariants at the rough set

**PROVED.** In the smooth parameter continuation case of 142, at every differentiability point of the missing graph without a $C^2$ graph neighborhood, **every** $\nabla^m R$ has only strictly negative weight components in an adapted null frame, for all $m\ge0$. In particular all complete scalar contractions of positive-degree products of arbitrary curvature jets vanish there. Every positive window in 136 must contain a positive base measure set of simultaneous zeros of all these scalars. There is no fixed bound on derivative order in this assertion. No field equation on the other side of the continued graph is used.

## 143.1 A common infinitesimal stabilizer

Use weights counting $l$ slots minus $n$ slots as in 142. Suppose $m$ is the first order at the point having a nonzero component of weight zero. Let $T$ be the tensor retaining just the weight-zero components of $\nabla^m R$. Equivalently boost the arguments by $l\mapsto t l$, $n\mapsto t^{-1} n$, leave the spatial screen fixed, and take $t\to\infty$. This limit exists by 142.1. At all lower orders the same limits are zero. In particular $T$ has the vacuum curvature symmetries and vanishing Ricci traces in the last four slots. If $m\ge1$ it satisfies the differentiated differential and contracted Bianchi identities involving the innermost derivative slot and the first curvature pair. These are linear tensor identities, hence preserved by the limit. Its derivative slots are fully symmetric. Indeed interchanging adjacent derivatives costs covariant derivatives of a curvature action on a lower derivative of curvature by the commutator formula. By the product rule the errors are contractions of products of jets of orders summing to $m-2$. In the boosted frames all such products tend to zero.

Consider the finite list of all positive-weight components of $\nabla^m R$ as smooth functions of position and direction using 142.3. They vanish at the differentiable generators. The differential in the two direction variables has rank at most one at the point by 142.2, since otherwise some two components give smooth equations determining the direction. Choose a unit vector in its kernel as $e_1$. Write $y=e_2$. The infinitesimal change of frame in this direction is
\[
             P l=e_1,\quad P e_1=n,\quad P n=P y=0.
\]
In a covariant tensor let $\mathcal P$ mean the sum of evaluations with $P$ applied in each slot in turn. Replacing one argument this way lowers the input weight by one in every nonzero term. Thus $\mathcal P T$ can have nonzero entries only on input lists of weight one. On these it is exactly the derivative of the corresponding component just tested. Consequently $\mathcal P T=0$.

Give the component array the Euclidean inner product making the null basis an orthonormal list for this auxiliary purpose. Let $Q=P^t$, so $Qn=e_1$, $Qe_1=l$. Then $\mathcal Q=\mathcal P^t$. The commutator $[\mathcal P,\mathcal Q]$ acts diagonally by the weight up to sign, as follows by checking $[P,Q]$ on the four vectors and canceling different-slot terms. Hence
\[
             |\mathcal Q T|^2=\langle T,\mathcal P\mathcal Q T\rangle=0 .
\]
It follows that $T$ is invariant under rotations of $(e_1,(l-n)/\sqrt2)$, boosts of $((l+n)/\sqrt2,e_1)$ and the original $l,n$ boosts. Indeed $P-Q$ and $P+Q$ generate the first two up to constant factors and zero weight gives the last. Slotwise differentiation along the exponential proves invariance. They fix $y$ and act transitively on the future unit hyperboloid of the three-dimensional Lorentz space $V=y^\perp$ by rotations and boosts.

## 143.2 Vacuum excludes that symmetry in the first surviving order

For $x\in V$ form two homogeneous polynomial tensors on $V$,
\[
 E_{ab}(x)=T(x,\ldots,x\,;\,a,y,b,y),\qquad
 B_{ab}(x)=\tfrac12\epsilon_a{}^{cd}T(x,\ldots,x\,;\,c,d,b,y),
\]
where $\epsilon$ is the Lorentzian volume form on $V$ and indices are raised with its metric $g_V$. Both are symmetric and trace free. For $E$ this is pair symmetry and the $yy$ Ricci trace. For $B$ the trace is the cyclic identity and contraction with $\epsilon^{abe}$ gives, up to sign and constant, the mixed Ricci trace by contracting the two volume tensors. Explicitly the contraction on one index gives the antisymmetrized two-index identity up to sign, checked in an orthonormal basis. The antisymmetric part is thus zero. Both polynomial tensors are divergence free in the variable $x$. For $E$ differentiate, use derivative symmetry to place the new slot innermost, and contract with the first curvature slot. The missing normal contribution is zero by antisymmetry of the first pair, so contracted Bianchi applies. For $B$ differentiation contracts the innermost slot and the first curvature pair with the volume form, zero by differential Bianchi. For $m=0$ both are constant and this is automatic.

On future timelike $x$ either tensor must have the form
\[
         c(-g_V(x,x))^{(m-2)/2}
          \big(x_a x_b-g_V(x,x)(g_V)_{ab}/3\big).
\]
Indeed at a unit time vector rotation invariance kills the mixed components and forces the spatial matrix to be scalar. The trace fixes that scalar relative to the time component. Transitivity and homogeneity give the formula. Its divergence in $x$ is
\[
          c\,(2m+6)/3\;(-g_V(x,x))^{(m-2)/2} x_b .
\]
The bracket contributes $(4-2/3)x_b$ and the power another $2(m-2)x_b/3$ after taking out the common factor. Thus $c=0$ for either tensor. Polynomial vanishing on an open cone and polarization give vanishing for all derivative lists in $V$.

For these derivative lists the curvature slots vanish completely. Two normal slots are covered by $E$, one by $B$ since the three-dimensional volume form identifies two-forms with covectors. The remaining all-tangential tensor has zero Ricci contraction on $V$ by $E=0$ and vacuum. In a three-dimensional orthonormal basis its three off-diagonal pair-matrix entries vanish by the mixed traces, each containing a single term up to sign. The three diagonal pair entries multiplied by the two corresponding metric signs have pairwise sums zero by the diagonal traces, hence vanish.

Finally induct on the number of $y$ entries among derivative slots. Put one $y$ derivative innermost. If the first curvature pair lies in $V$, the cyclic differential identity expresses the component by two terms with this derivative in $V$. If the pair contains $y$ once, contracted Bianchi expresses the component by the three tangential contractions. If twice it vanishes by antisymmetry. Thus induction gives $T=0$, a contradiction. This proves the claim by weight balance in complete contractions.

**HEURISTIC limit.** This is a boundary jet condition, not a neighborhood classification. Even vanishing of every scalar contraction does not imply that every tensor vanishes. The argument uses smoothness up to the graph in parameter space for the boundedness of all jets.
