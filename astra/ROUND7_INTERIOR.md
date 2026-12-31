# 76.0 Failure of strong recovery even where inversion is unique

**PROVED using 71 and 74.** The two sequences of [74](ROUND7_COMB.md) can be chosen so that the failure of strong angular convergence occurs in an open spacetime region where the stress on the common slab determines the brightness uniquely for each individual solution. This includes the sequence with uniformly bounded distributions. Thus access to the entire central comparison region in [71.1](ROUND7_RECURRENCE.md) does not give continuity from smooth stress and metric convergence to strong brightness convergence.

## 76.1 Tilting the initial phase

Use the same massless problem and notation as 74. Fix $0\le t\le2$, and a small smooth even reference profile $F$ in two boxes with centers
\[
              a=r_0=1.5,\qquad y_0=\pm\operatorname{atanh}(0.9)
\]
and $1<E_0<2$. Choose it positive near both centers for some energies, with compact support in the boxes. On the negative branch take the label $\theta=y_0-2(a-1.5)$. On the positive branch take $\theta=y_0+2(a-1.5)$. Use $W_j(\theta)$ of 74, which is even, so the initial current is zero and $Y_0=y_0$. Both branches have support in fixed disjoint rectangles in $(a,\theta)$ with margins. Make them sufficiently small as specified below. Their full labels lie in $(-2,2)$.

In the free flow the radius is
\[
      r(t)=\sqrt{a^2+2at x_0+t^2},\qquad x_0=\tanh y_0 .
\]
Indeed at zero stress $I=J=0$ and $B=1$ in 74, so $\dot r=x$, $\dot x=(1-x^2)/r$ and $(rx)^{\cdot}=1$. In particular $r\ge a\sqrt{1-x_0^2}$. At fixed $\theta$,
\[
          r\,\partial_a r=a+t[x_0\pm 2a(1-x_0^2)]
\]
with plus on the negative branch. The two square brackets at the centers are $-0.33$ and $0.33$. Hence on sufficiently small closed rectangles $r>0.6$, $r<4$, and $r\,\partial_a r>0.75$ throughout the two time units. All rapidities stay bounded by angular momentum conservation and constant free energy. This is the reason for using a tilted label. Holding the initial rapidity fixed would make $\partial_a r$ vanish during the desired interval.

## 76.2 Perturbed flow and inverse formula

Use the flow in $(r,Y)$ with a smooth cutoff as in 74.2, equal to one on a compact neighborhood of these free trajectories, supported away from the axis and bounded in rapidity. Denote the flow from the two initial rectangles by $(R,Z)(t,a,\theta)$. Bootstrap uniform $C^1$ closeness on these rectangles to the free flow, the gap $1-2m/r>1/2$ and $|I|<1$. Choose the closeness tolerance small enough for trajectories to stay in the uncut region and for $R_a$ and the determinant $\partial(R,Z)/\partial(a,\theta)$ to be positively bounded below. The free determinant is positive by the variational equation and the initial change of coordinates of determinant one. No uniform small-time approximation by the identity is needed.

At fixed $t,r,\theta$ on each branch solve $R(t,a,\theta)=r$ for $a$ in its interval, if possible. This is unique. In the formula of 74.1 replace $r_0$ by this $a$, replace the initial rapidity in $g_F$ and $\cosh$ by $y_0(a,\theta)$, and take
\[
      Y=Z(t,a,\theta),\qquad
      \partial_\theta Y\big|_{t,r}
        = (R_a Z_\theta-R_\theta Z_a)/R_a .
\]
Integrate over each branch's fixed $\theta$ interval and add. Indeed these substitutions are the ordinary change of variables from current rapidity to initial label at fixed radius. The two inverse images of the flow cannot overlap. Extend integrands by zero when the equation has no solution. This is smooth even at moving endpoints, because $F$ vanishes on fixed margins in both initial labels, and the positive lower bound on $R_a$ preserves a uniform margin in $r$. For comparing two such inversions use the same margins, decreasing the initial tolerance so that a nonzero integrand for one implies existence of both inversions. The difference of the two values of $a$ is bounded by $\sup|R_1-R_2|/\inf R_a$.

The integrals bound all stress components by a fixed constant times the small amplitude of $F$, with no dependence on the derivatives or supremum of $W_j$. Thus they improve the gap and $I$ bounds and the cut off vector field differs in $C^1$ from the cut off free field by at most a constant times that amplitude, by the radial constraints of 74.1. Integrating the two ODEs gives a difference of this size in $C^1$ up to time two. For the derivative comparison evaluate the derivative of the smooth free field at the two flows and use its bounded second derivatives. This closes the bootstrap for sufficiently small amplitude. The energy formula of 74 and continuation in 58.3 apply on these boxes.

For precision the higher derivative argument of 74.2 carries over with the following bounds. Differentiate $R(t,a,\theta)=r$ successively. In order $m$ the new terms are $R_a$ times the top derivative of $a$ and a linear expression in order $m$ derivatives of $R$ with lower inverse derivatives as coefficients for $m\ge2$. Division by $R_a$ gives a linear bound at top order. Hence $m-1$ radial derivatives of stress use order $m$ flow derivatives at most linearly and $m-1$ derivatives of $I$, the latter controlled by order $m-2$ stress. The cut off field at order $m$ then has this same bound. Gronwall for the differentiated forward flow bounds each order uniformly in succession. The first-order comparison uses the bound for the difference of $a$ above, the uniform second derivatives, and absorption of the small explicit dependence on $I$ exactly as in 74.2. The reference integrands extended by zero are a compact continuous family in $\theta$. Thus weak convergence of $W_j\,d\theta$ gives a vanishing uniform error, and integration of the first variation equations gives $C^1$ convergence. Interpolation, then the time derivative induction of 74.2, give smooth convergence of stress and metric. In that induction all derivatives of the implicit label in time order $b$ involve at most time order $b$ of the flow, hence at most time order $b-1$ of stress. The only explicit current-time field in the integrand is again $I$.

## 76.3 The comparison region

At $t=1$ the incoming central free orbit has radius $\sqrt{0.55}$. Choose a small open time and radius rectangle there with $0.96<t<1.04$ and $0.68<r<0.81$. With sufficiently small amplitude, $e^{\lambda-\mu}<1.1$ everywhere by the constraints. Thus both inward radial null segments from this rectangle meet the center strictly within the slab, since $1.1\cdot0.81<0.96$. Every spacelike comparison curve of 71.1 lies between the two segments. That proof uses only the region between the segments for each terminal point, so it gives uniqueness of brightness there for any gas with the same metric and stress on the slab. A singular endpoint is unnecessary.

Shrink the rectangle so the reference incoming branch has a positive brightness integral there on each time section. This is possible by strict positivity on an initial open set, continuity and closeness to free flow. For the bump sequence the initial occupied area remains $O(j^{-1})$ since the initial label derivative in rapidity is one. The area argument of 74.3 on the shell $R=1$ now gives failure of strong convergence and divergent logarithmic integrals there, uniformly on a smaller closed time interval. For the cosine sequence integrate the absolute brightness discrepancy on the incoming branch in $(r,\theta)$ as in 74.3. One may take a closed product box with positive side lengths in $(t,r,\theta)$ about the free orbit inside the label image, with limiting brightness and Jacobian bounded below. On this box the unweighted prefactors converge uniformly, including the reference brightness evaluated at the sequence's current directions. The absolute cosine has strictly positive mean there in the limit. The discrepancy therefore stays bounded below even in spacetime $L^1$. This proves the assertion.

**HEURISTIC limit.** This still compares different data. It does not produce the fine angular structure by collapse of one fixed smooth gas.
