# 151.0 One operator on the marked slice

**PROVED.** In either orientation fix a compact launch box $P$ as in 147 and rationals $0<a<b$. Use **all** unmarked launches there with $a\le\tau\le b$. For $h=2^{-j}<a/4$ let $K_j$ be the self-adjoint operator on $L^2(P,\mu)$ with form
\[
 (K_j f,g)=\frac1h\int f(p)\overline{g(q)}\,\chi(v,w)
             \,d\pi_x(v)d\pi_x(w)dV_g(x).
\]
Here the two velocities at $x$ come from launches $p,q$ in the indicated set with remaining proper times in $(h,2h)$, and $\chi$ is the relative rapidity cutoff of 15.1. Off those sets take zero. This uses no extension, frame marks or unknown geometry outside the maximal development.

1. Every $K_j$ maps the unit ball of $L^\infty$ into a relatively compact part of $L^2$, and $\|K_j\|\le V$ where $V$ is the volume of the hyperbolic ball of radius two.
2. If an extension in L or C exists, some box, orientation and $a,b$ admit constants $c,C>0$ with the following property for every sufficiently large integer $m$. There is a subspace $S_m$ of dimension at least $c2^{3m}$ such that
\[
             (K_j f,f)\ge c\|f\|^2
               \qquad(f\in S_m,\ j\ge m+C).                   \tag{151.1}
\]
The same subspace works for the **entire tail**. In particular *every* weak operator cluster point along that tail has distance at least $c$ from the compact operators on $L^2$ (decreasing $c$ as needed). It even fails to map the $L^\infty$ unit ball into a relatively compact part of $L^2$. Weak convergence means convergence of all matrix coefficients.
3. For any packet of 15.1 the unrestricted operators have norms bounded below at every late scale. Consequently $\liminf_j\|K_j\|=0$ on a residual set for every box and lifetime interval would give A3. For both censorship targets it suffices instead to have **one compact weak limit** per box and interval on a residual set, with no norm convergence required.

## 151.1 Individual compactness

Flux invariance gives both marginals of the collision measure bounded by $V\mu$, hence the norm estimate by Cauchy–Schwarz. Symmetry gives self-adjointness. For compactness on bounded functions the following exhaustion suffices.

For any $p$ with $a\le\tau(p)\le b$, the launch at elapsed time $u$ in the window is regular. The set of all such points need not be precompact since lifetime is only lower semicontinuous. To handle this, use an exhaustion by compact regular flow pieces and keep the supremum bound on the inputs when estimating the discarded mass.

Indeed if $f_i$ tend weakly to zero in $L^2$ and have supremum bounds one, test against arbitrary $g_i$ with supremum bounds one. The sharp window can be replaced by a smooth subcutoff with error $O(\epsilon/h)$ for endpoint widths $\epsilon$ by the marginal estimate. A compact exhaustion in regular phase space discards a tail of arbitrarily small measure at fixed window, also by the bounded rapidity volume. On compact pieces approximate the kernel by finite sums of smooth products as in 147.3. Each velocity average weighted by $f_i$ tends strongly to zero by 147.2, since its weak limit is zero by pulling tests back along the fixed flow with finite time measure. The other factor is bounded. Thus $\|K_j f_i\|_1\to0$. Since $\|K_j f_i\|_\infty\le V$, this gives strong convergence in $L^2$. Every bounded sequence in the unit ball has a weakly converging subsequence by extraction on an orthonormal basis, with limit in the same ball by testing on measurable sets, proving the compactness claim. If additionally one compresses on both sides to any compact set of allowed launches on which $\tau$ is continuous, one gets ordinary $L^2$ compactness. The closed window is then a compact regular tube with bounded chart velocities. For an input of $L^2$ norm one its transported density has bounded $L^2$ norm there by 146, and integration of the squared density over the two end strips is at most $2\epsilon$. Thus the same approximation and 147.2 apply with $L^2$ inputs (Cauchy–Schwarz on the bounded fibers). No full-box $L^2$ compactness at fixed $j$ is needed.

## 151.2 A fixed family of spatial labels survives arbitrarily late

Use the retained beam of 146, with endpoint spatial coordinate $z(p)$ on the missing graph. Its image measure on the base satisfies
\[
                \mu_{\rm beam}\{z\in Q\}\le C r^3
\]
for each cube of side $r$. Indeed sweep the indicated launches through a late window of size $h$. The phase volume is $h$ times their flux. Speeds are bounded, so all points have spatial projection within $C h$ of the cube and depth at most $C h$. The velocity volume is bounded. Divide by $h$ and let $h$ tend to zero. The map $z$ is measurable by limits from inside the tube.

Partition a fixed bounded base box containing the endpoints by half-open cubes of side $r=2^{-m}$. There are at most $C_0r^{-3}$ meeting it. With $M>0$ the retained flux, cubes carrying less than $Mr^3/(2C_0)$ in total per cube discard at most half that flux. The upper bound above implies that at least $c_1r^{-3}$ heavy cubes remain. Keep a largest residue class of grid indices modulo 3 in each coordinate. Distinct retained cubes have mutual distance at least $r$ and still number at least $c_1r^{-3}/27$. Write $A_i$ for the retained beam labels ending in such a cube. Their masses lie between fixed positive multiples of $r^3$.

For all $h\le c_2 r$ sufficiently small, no collisions are possible between different $A_i$ since each spatial projection lies within $C h$ of its own cube. For one $A_i$ the cutoff is one, its velocity density integrates to $h\mu(A_i)$ and its spacetime support has volume at most $C h r^3$. Thus
\[
        (K_j1_{A_i},1_{A_i})\ge \mu(A_i)^2/(C r^3)
                                \ge c_3\mu(A_i).
\]
Linearity on their span proves (151.1). Passing to any weak operator cluster point retains all these subspace bounds. Such points exist by boundedness and extraction on pairs from a countable dense set. On any subspace of dimension larger than a finite-rank approximant's rank there is a unit vector in its kernel. Compact operators admit finite-rank approximants by projecting on the span of a finite net of the image ball. This gives the essential norm bound.

More strongly choose signs on the $A_i$ so $f_m=\sum_i\pm1_{A_i}$ tends weakly to zero while its norm stays bounded below. For each unit test the mean square pairing over independent signs is at most $\max_i\mu(A_i)$ by Cauchy–Schwarz and disjointness. Choose a signing with the sum over the first $m$ basis tests at most $Cm r^3$. These functions have supremum norm one and contradict compactness on bounded functions for every limiting operator by (151.1). Finally for any packet with projected density $p\le1$ we have $(K_jp,p)=M_j\ge1/k$. This gives the last assertion by the operator norm bound from below and proves all implications.

**HEURISTIC.** Compactness at each fixed scale does not imply even one compact weak operator limit. The endpoint labels in a genuine extension supply high-dimensional spaces that survive every subsequent refinement. The proof uses the actual terminal cube, an extra input beyond abstract mark alignment.
