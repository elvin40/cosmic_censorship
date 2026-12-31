# 118.0 A moving-slab obstruction with no curvature in its cost

**PROVED under stated hypotheses.** Take the arbitrary smooth vacuum slabs, pulse, cutoff and initial bounds of [117](ROUND12_HIERARCHY.md). Use $P,n$ there and adapted frame charts with a nonnegative subordinate partition on the slices as in [112.2](ROUND12_ENERGY.md). Only spatial derivatives of the frame enter $\Gamma$, measured on the support of the partition elements. Enlarge $\Gamma$ by a fixed dimensional constant as needed to dominate $|\nabla_{\rm sp}N|$. Put
\[
 L=1+\Gamma+\sup |D_{\rm sp}w|+\sup\sum_\alpha |D_{\rm sp}\chi_\alpha|,
       \qquad I=\int_0^T n(P+\Gamma)\,dt .
\]
All suprema can be taken on the spatial support of the causal weight. Assume measurable finite bounds on each slab. Here is an alternative to 117 when no estimate on curvature is available. If $I$ stays bounded, smooth return forces for every fixed $m\ge1$
\[
                      1+\int_0^T n\Gamma L^m\,dt
                              \ \ge\ c_m r^{-m+1/2}.          \tag{118.1}
\]
In particular $\liminf \log(\sup_t L)/\log(1/r)\ge1$. With the correction budget of 115 the lower exponent relative to $\rho$ is at least $7/3$. Thus even a large concentration of curvature cannot give the required backward gain if the integrated first derivatives remain bounded and the spatial frame and cutoff costs grow only like $r^{-\alpha}$ with fixed $\alpha<1$. No lower bound on injectivity radius or Sobolev radius of the slices is used. Closed slices allow $w=1$.

## 118.1 Interpolation starting with the connection

Keep $U_i,H_i,Y_i$ of 117. For fixed $m\ge1$ put
\[
  Z=\sum_{i=0}^m L^{m-i} H_i,\quad p_j=2(m+1)/(j+1),\quad X_j=\|Y_j\|_{p_j},
                 \qquad 0\le j\le m .
\]
We prove
\[
       X_j\le C_m \Gamma^{1-(j+1)/(m+1)} Z^{(j+1)/(m+1)} .       \tag{118.2}
\]
At the top use $X_m\le Z$. The case $Z=0$ is immediate. If $\Gamma=0$ the curvature vanishes on the open set $w>0$ by the spatial frame identity of 112.3 on each open chart where its partition member is positive. Then all derivatives vanish there by (117.2), giving the result. Take $\Gamma,Z>0$.

For $0<j<m$ the same integration by parts as in 117.1 gives
\[
 X_j^2\le C_m\left(X_{j-1}X_{j+1}+ L\|Y_{j-1}\|_{p_j} X_j+
                        \sum_{a+b=j-2}\|Y_aY_b\|_{p_j}^2\right).
\]
Indeed only spatial derivatives of the positive metric and projector occur, bounded by $C\Gamma$. The reciprocal exponents of $X_{j-1},X_{j+1}$ again add to $2/p_j$. The new bottom inequality is
\[
             X_0^2\le C_m\Gamma\big(X_1+L\|Y_0\|_{p_1}\big).      \tag{118.3}
\]
To see it put $p=p_0$ and in $\int w^p|R|^p$ use the partition, replacing one curvature factor by a spatial derivative of a frame connection coefficient plus $O(\Gamma^2)$ as in 112.3. Integrate by parts on the slice. Derivatives on the remaining curvature product cost $C_m |R|^{p-2}(|U_1|+\Gamma |R|)$, on the weight cost at most $p L w^{p-1}$, and on the partition cost $L$ after summation. Frame divergences cost $C\Gamma$. The wall term is zero. Hence the integral is at most
$C_m\Gamma\int Y_0^{p-2}(Y_1+L Y_0)$.
Divide by $X_0^{p-2}$ after Hölder, with $X_0=0$ trivial.

Normalize using
\[
 M=\max\left(1,\max_j
   (X_j/(\Gamma^{1-(j+1)/(m+1)} Z^{(j+1)/(m+1)}))^{1/(j+1)}\right).
\]
Let $x_j$ be the ratio inside parentheses divided by $M^{j+1}$. Interpolation with $H_i\le L^{i-m}Z$ gives, for $i<m$,
\[
 \|Y_i\|_{p_{i+1}}\le
 M^{i+1}\Gamma^{1-(i+2)/(m+1)} Z^{(i+2)/(m+1)} L^{-1},
\]
using weight $1/(m-i)$ on the $L^2$ norm. For a commutator product use this estimate on $a$ and $X_b$ on $b$. Their reciprocal exponents add to $1/p_j$ since $a+b=j-2$. Relative to the normalizing factor for $X_j$ this costs at most $\Gamma/(LM)\le M^{-1}$. Thus for $0\le j<m$,
\[
 x_j^2\le C_m (x_{j-1}x_{j+1}+M^{-1}+M^{-2}),\qquad x_{-1}=1 ,
\]
including (118.3). If $M\to\infty$, pass to limits with one fixed $x_j=1$, while $x_m\to0$. Descending gives all limits zero through index zero, impossible. This proves (118.2).

## 118.2 Evolution with this interpolation

The exponents and weights for $a+b=m-1$ now give
\[
        \|w^{m+1}|U_a||U_b|\|_2\le X_a X_b\le C_m\Gamma Z .
\]
Use the current calculation of 117.2. This time the $H_m$ term in $Z$ contributes to the exponential, with constant allowed to depend on $m$. Integrating the scalar inequalities for each order through $m$ as in (117.4), and using bounded $I$ and bounded initial norms, gives
\[
 \sup_t H_0(t)\le C,\qquad
 \sup_t H_j(t)\le C_j\left(1+
      \sum_{i<j}\sup_t H_i(t)\int_0^T n\Gamma L^{j-i}\,dt\right)
                                  \qquad (1\le j\le m).
\]
Take $J=1+\int n\Gamma L^m$. For $i<j\le m$ Hölder with measure $n\Gamma\,dt$ of bounded mass gives a bound $C J^{(j-i)/m}$ for the integral on the right. Induction therefore gives $\sup H_j\le C_j J^{j/m}$. If $J=o(r^{-m+1/2})$ on a subsequence, the rescaled arrays of 117.3 obey
$\|T_j\|_2\le C_j\sqrt r(r J^{1/m})^j$ for $1\le j\le m$. Hence they are $o(1)$ and the top one is $o(r)$. The same normalized compactness contradiction in 117.3 proves (118.1). Since $J\le 1+I(\sup L)^m$, the logarithmic conclusions follow by taking each fixed order and then letting that order increase.

**HEURISTIC limitation.** This estimate localizes only to domains admitting the causal cutoff. A thin wall with uncontrolled inflow can make the cutoff impossible. A bounded connection chart about an exit can cover far less than the past required for such a cutoff. The argument does not assume that the return of a prescribed pulse into a data open gives a common comparison gauge.
