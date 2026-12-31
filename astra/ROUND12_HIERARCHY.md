# 117.0 A return obstruction at every derivative order

**PROVED under stated hypotheses.** Use any smooth vacuum slabs of [112.2](ROUND12_ENERGY.md), allowing compact spatial domains with moving walls. Use $P,n,N,E_i,\mathcal F_i$ there, now for $U_i=\nabla^i R$ at all orders, retaining **all** spacetime slots. Use future toward increasing slab time, reversing the original time orientation if necessary. Take a smooth weight $0\le w\le1$, nonincreasing along future causal curves, at least $c_*>0$ on the entire final pulse ball. Require $w=0$ on any lateral wall. Closed slices allow $w=1$. Put $B_0=\sup_{\Sigma_t}|D_{\rm sp}w|$. There is no frame-chart cost $\Gamma$. Set
\[
 D=\int_0^T nP\,dt,\qquad B=\sup_{\Sigma_t}|R|_N,\qquad
 V=1+\sup_{0\le t\le T}(P+B_0+\sqrt B)+\int_0^T n B\,dt .
\]
Use fixed physical units. Suppose the initial data converge in 77. The final section contains the profile (112.1) at radius $r\to0$ and fixed $A>0$, with the additional bound
\[
   \|\partial_X g_r\|_\infty+\|k_r\|_\infty=o(1)
\]
on the fixed inner ball. This holds for 110 on sufficiently small scales and for the uniform constructions of 115.

There is a constant $C$ independent of the derivative order such that, for every fixed integer $m\ge1$, eventually
\[
              e^{CD} V\ \ge\ c_m r^{-1+1/(2m)}.                 \tag{117.1}
\]
In particular $\liminf(\log V+CD)/\log(1/r)\ge1$. In the setting of 115 it follows that $\liminf(\log V+CD)/\log(1/\rho)\ge7/3$. Only finitely many initial bounds through order $m$ enter each estimate. No direct smallness of the initial perturbation in a late frame is assumed.

## 117.1 A spatial product estimate for all spacetime slots

All norms on a slice below use spatial measure and the positive array norm of 112. Write $H_j=\|w^{j+1} U_j\|_2$. In any adapted frame
\[
 |U_j|\le C_j\left(|(U_j)_{\rm sp}|+
                 \sum_{a+b=j-2}|U_a||U_b|\right),\qquad j\ge1,          \tag{117.2}
\]
where only the outermost derivative is restricted to spatial directions. Commute a normal outer derivative to the innermost derivative slot. Each commutation gives curvature times a lower covariant derivative, with remaining derivatives distributed by the product rule. For the innermost derivative, use the divergence and curl identities on the first curvature pair as in 112.2, expressing normal derivatives by spatial ones. More explicitly take the fully differentiated tensor identities $\nabla^{j-1}\mathrm{div}R=0$, $\nabla^{j-1}d^\nabla R=0$, then take components at one point. Thus no frame derivatives appear. Commute the resulting spatial derivative back to the outer slot. All errors have the displayed total order. This also bounds the initial $H_j$ uniformly by induction from smooth convergence. Indeed the spatial components on the right are spatial derivatives of the preceding arrays plus connection times those arrays in an adapted frame. Starting with Gauss and Codazzi as in 112.1 gives uniform estimates with all spatial derivatives on initial compacta. On an end with coordinate radius $s$ and weight $\beta$ of 77, the same recursion gives $O(s^{-2-\beta-j})$ with each spatial derivative gaining a power, since commutation products decay even faster. They are square integrable.

For fixed integer $k\ge1$ put
\[
 Z=\sum_{i=0}^k V^{k-i}H_i,\qquad X_0=B,\qquad X_j=\|w^{j+1} U_j\|_{2k/j}
                          \quad(1\le j\le k).
\]
We show
\[
                    X_j\le C_k B^{1-j/k} Z^{j/k}.               \tag{117.3}
\]
If $B=0$ on the slice, all arrays vanish there recursively by (117.2), since spatial differentiation of a vanishing tensor along the slice gives zero. If $Z=0$ all weighted arrays through order $k$ vanish almost everywhere and the conclusion holds too. Assume $B,Z>0$.

For $0<j<k$, $p=2k/j>2$, insert (117.2) squared into $\int w^{(j+1)p}|U_j|^p$, using as multiplier $w^{(j+1)p}|U_j|^{p-2}$. In the spatial square integrate one derivative of $U_{j-1}$ by parts on the slice. The positive slot metric is $g+2N^\flat\otimes N^\flat$, with covariant derivative bounded by $CP$. The spatial projector has the same derivative bound. The derivative of the other gradient factor is bounded by $C_j(|U_{j+1}|+P |U_j|)$ in the projected divergence, including the difference of ambient and intrinsic connections on spatial slots. Differentiating the multiplier costs $C_k |U_j|^{p-3}(|U_{j+1}|+P|U_j|)$, always multiplied by a slot bounded by $|U_j|$. The boundary term vanishes. Differentiating the weight costs $(j+1)p B_0 w^{(j+1)p-1}$. The product with the gradient factor in the multiplier calculation is continuously differentiable even at zero for $p>2$ (the radial map $x\mapsto |x|^{p-2}x$ is $C^1$).

Write $Y_i=w^{i+1}|U_i|$, so $\|Y_0\|_\infty\le X_0$. Hölder and division by $X_j^{p-2}$ when nonzero now give
\[
 X_j^2\le C_k\left(X_{j-1}X_{j+1}+V\|Y_{j-1}\|_p X_j+
                        \sum_{a+b=j-2}\|Y_aY_b\|_p^2\right).
\]
Indeed the weights of $Y_{j-1}Y_{j+1}$ add to $2j+2$, and those of $Y_{j-1}Y_j$ to $2j+1$. The squared commutator products require only $2j$ powers. The factor $w\le1$ absorbs spare powers.

Put $M=\max(1,\max_{1\le i\le k}(X_i/(B^{1-i/k}Z^{i/k}))^{1/i})$. By interpolation between $X_i$ and $H_i\le V^{i-k}Z$, for $0\le i<k$,
\[
 \|Y_i\|_{2k/(i+1)}\le M^i B^{1-(i+1)/k} Z^{(i+1)/k} V^{-1}.
\]
Indeed the weight of the $L^2$ endpoint is $1/(k-i)$. Set $x_i=X_i/(M^i B^{1-i/k} Z^{i/k})$. Use the interpolated bounds also on both factors $Y_a,Y_b$, with $a+b+2=j$. Since $B/V^2\le1$, the last inequality for $X_j$ gives
\[
            x_j^2\le C_k(x_{j-1}x_{j+1}+M^{-1}+M^{-4}).
\]
If $M$ were unbounded, on a subsequence the $x_i\in[0,1]$ converge with $x_k\to0$ and some fixed positive index attaining one. Descending from $k$ forces all positive limiting indices zero, impossible. This proves (117.3), with $k=1$ immediate.

## 117.2 Evolution at high order

Take $k=m-1$ in (117.3) for $m\ge2$. Hölder gives
\[
 \| w^{m+1}|U_a||U_b|\|_2\le C_m B\sum_{i=0}^{m-1}V^{m-1-i}H_i,
                       \qquad a+b=m-1 .
\]
For $m=1$ the same follows directly from the supremum. Apply the current of 112.2 to $U_m$, now with multiplier $w^{2m+2}$. Commuting all derivatives past divergence and exterior derivative gives source terms exactly of the indicated orders by the product rule. The multiplier derivative is nonpositive by causality of the current, and the wall flux vanishes. The connection cost in divergence is at most $C(m+4)P|U_m|^2$ before weighting, with **absolute** $C$. In the frame used in 112.2 there is one bounded matrix action per tensor slot and a fixed number of current-frame terms. Each slot action costs only the operator norm of a four by four matrix on the full array by summing squares over the spectator indices. Consequently
\[
 H_m(t)\le e^{C(m+4)D(t)}
 \left[H_m(0)+C_m\int_0^t e^{-C(m+4)D(u)}
 nB\sum_{i<m} V^{m-1-i}H_i(u)\,du\right],                       \tag{117.4}
\]
with $D(t)$ the running integral, and the sum absent at $m=0$. Indeed apply the divergence inequality to short time intervals, divide the squared-energy differential inequality by $2\sqrt{H_m^2+\delta^2}$, integrate with the indicated factor and take $\delta\downarrow0$. Inducting and using $\int nB\le V$ gives
\[
                   H_m(t)\le C_m e^{C(m+4)D(t)} V^m.            \tag{117.5}
\]
The constants outside the exponential depend on the initial bounds through this order.

## 117.3 Detecting high derivatives with a low-order profile

Assume contrary to (117.1) that along a subsequence
$e^{C' D}V=o(r^{-1+1/(2m)})$ for $C'\ge5C$ of (117.5). In the adapted orthonormal frame of 112.1 on the final inner ball put
\[
             T_j(X)=r^{j+2}U_j(rX),\qquad 0\le j\le m .
\]
For $1\le j\le m$,
$\|T_j\|_2\le C_j\sqrt r\,(r e^{C'D}V)^j=o(1)$ by (117.5), volume scaling, and the lower bound on $w$. In particular $\|T_m\|_2=o(r)$. By 112.1, $T_0/r$ converges strongly in $L^2$ to $A U_*$, a nonzero smooth array vanishing near the boundary. All these norms now use $dX$.

Let $b=\sum_{j=0}^m\|T_j\|_2\ge c r$. The arrays $T_j/b$ for $j<m$ are bounded in $H^1$ on this fixed ball. Their spatial partial derivatives are bounded frame combinations of $T_{j+1}/b$ plus connection times $T_j/b$, with scaled connection $o(1)$ uniformly by hypothesis. The frame combinations converge uniformly to the coordinate ones. Pass to a subsequence with strong $L^2$ limits $L_j$ by compactness, including $L_m=0$. We have $\sum\|L_j\|_2=1$ and
$\partial_i L_j=(L_{j+1})_{i\,\cdots}$ distributionally for spatial $i$. In addition (117.2) gives that if all spatial outer components of $L_j$ vanish for $j\ge1$, then $L_j=0$. Indeed the scaled products $|T_a||T_b|/b$ tend to zero in $L^1$ since $\|T_a\|_2\to0$ and $\|T_b\|_2/b\le1$ (in this sentence the product subscripts denote orders).

If $L_0=0$, induction forces all arrays zero. Otherwise $L_0$ is a nonzero multiple of $U_*$, passing to a subsequence of $r/b$. All spatial derivatives of order $m$ of $L_0$ vanish by the recursion. On a ball this makes the smooth array a polynomial of degree at most $m-1$ by Taylor on segments. Vanishing on a collar forces the polynomial zero. Both cases are impossible. This proves (117.1), and taking the supremum of the fixed-order liminf bounds proves the logarithmic assertions.

**HEURISTIC limit.** A weight that must drop across distance $O(r)$ may cost $1/r$ itself. On closed slices this issue disappears. Even there $V$ can be large, and the bound gives no direction of propagation of the incoming signal. The result is an obstruction for every admissible slab, with no assertion that slabs of low cost exist.
