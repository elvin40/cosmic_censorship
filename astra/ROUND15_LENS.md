# 155.0 Exact ambiguity of terminal geodesic data

**PROVED, logical test outside vacuum.** Even adding to the packet construction the full proper lifetimes, terminal positions and velocities, and limiting parallel maps of **all** unit timelike launches from the original slice in both directions does not detect the missing connection energy in general. The ambiguity persists if one knows all algebraic orders of approach of the geodesic positions, velocities and parallel frame components as functions of remaining proper time (estimates on values, without differentiating the errors). The following examples can use an arbitrary smooth spatial metric on the torus. They are a test of what the kinetic information can possibly prove without a vacuum argument. Neither is presented as a vacuum development.

## 155.1 Equimeasurable histories

Use the two-ended time interval and slice of [150](ROUND15_OPPOSITE.md) with any fixed smooth $h(x)$ independent of time. In each end with distance $r$ from the end, take intervals $(2^{-j-1},2^{-j})$ for $j\ge3$, of width $d_j=2^{-j-1}$. Let $\beta$ be a smooth nonnegative nonzero bump supported strictly in $(0,1)$ with maximum one. On interval $j$ add to the constant scale one a single rescaled copy of height $A_j=2^{-j^2}$ and width $d_j$ in model I. In model II divide the interval into $N_j=2^{j^2}$ equal pieces and add one rescaled copy of the **same** height on each piece. Elsewhere the scales are one. Both are smooth in the open interval, identical near the launch slice and approach one faster than every power of $r$ in value. In I every derivative of fixed positive order $k$ is bounded on interval $j$ by $C_k A_j d_j^{-k}\to0$, so continuing by one gives a smooth extension. In II the squared derivative integral on that interval equals
\[
             A_j^2 N_j^2 d_j^{-1}\int_0^1|\beta'(u)|^2du .
\]
Thus it diverges on summing at either end. The proof of 150.2 uses only positive bounded scales bounded away from zero and this divergence. Hence II has no extension even in C. For every continuous function of the scale the time integral agrees on each interval by substitution, hence also on either entire half.

## 155.2 What every launch records

Orient toward either end. For a geodesic let $p=a^2 h(dx/ds,\cdot)$ be spatial covariant momentum, with $s$ proper time. Its spatial covariant derivative for $h$ along the path is zero: differentiating components gives $\partial_i h_{jk}a^2\dot x^j\dot x^k/2$ by the geodesic equation, exactly canceled by the spatial Christoffels. Thus $P=|p|_h$ is constant. With $t$ increasing in the chosen orientation,
\[
 \gamma=dt/ds=\sqrt{1+P^2/a^2},\qquad
        ds/dt=1/\gamma,\qquad d\ell/dt=P/(a^2\gamma),
\]
where $\ell$ is the length on a single unit speed spatial $h$-geodesic determined by the initial direction. The zero momentum case stays at rest. The time integrals give identical maximal durations and spatial lengths, including winding. The endpoint velocities agree by $a\to1$. At any common late $t$ the differences in duration and spatial length traversed are smaller than $C_{m,P}r^m$ for every $m$, by subtracting the integrals from that time to the end and using the flat value errors of the scales. The same estimates hold at equal remaining proper times since $ds/dt$ is uniformly positive for bounded $P$ and the scales are flat in value at either nearby time. All velocity and position comparisons are uniform on compact momentum ranges by smooth dependence of spatial flow on finite lengths.

Take an $h$-parallel spatial frame along that spatial path with first axis in the direction of motion for $P>0$, and scale by $a^{-1}$ to unit lengths $e_i$. Put $e_0=\partial_t$. Along the spacetime geodesic
\[
        \nabla_V e_0=(a'/a)(P/a)e_1,\quad
        \nabla_V e_1=(a'/a)(P/a)e_0,\quad
        \nabla_V e_2=\nabla_V e_3=0 .
\]
Indeed the time derivative of the scaling cancels the mixed time-space Christoffel and the spatial covariant parts vanish by parallelism. The remaining time component is obtained by orthogonality. With $\alpha=\operatorname{arsinh}(P/a)$ one has $d\alpha/ds=-(a'/a)(P/a)$. Consequently $V=\cosh\alpha\,e_0+\sinh\alpha\,e_1$ and $\sinh\alpha\,e_0+\cosh\alpha\,e_1$ are parallel, as are the other two axes. At rest the scaled axes themselves are parallel. The parallel map therefore depends only on the traveled spatial length and the endpoint scale given the initial frame. The terminal maps are identical and the same superpolynomial comparison holds along approach, in smooth reference frames on the common product. The unit direction at small nonzero momentum need not be selected continuously at zero. Uniform estimates follow using the compact set of all initial directions and frame choices.

**PROVED scope.** In vacuum this construction fails already at the timelike Ricci component $-3a''/a$. Indeed the only terms in $\operatorname{Ric}_{tt}$ for this product are $-\partial_t(3a'/a)-3(a'/a)^2$. A vacuum scale would be affine and constant by the shared middle interval. Thus the examples separate terminal observation from integral energy and locate precisely where the vacuum equation intervenes in this trial. They do not show how to recover that energy for a general vacuum development. Both admit both packet orders by 150.1, which uses only $a-1=O(r)$ and bounded positive scales here. No equality of the finite-window packet quantities is asserted. Neither equality of measurements at positive remaining time nor equality of their time derivatives is claimed.
