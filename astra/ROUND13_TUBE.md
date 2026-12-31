# 131.0 The alternative to local symmetry on an imprisoned tube

**PROVED under stated inputs.** Use the hypotheses of [127](ROUND13_OPPOSITE.md) on a smooth totally geodesic null exit patch with a smooth collar, except that the forward imprisoned generator can have **either** affine length. Assume the regular collar near its compact closure lies to the future of the chosen Cauchy surface. Then one of the following holds.

* There is a nontrivial Killing field on an interior open set.
* At **every accumulation point at infinite forward flow time** of the orbit, on an open neighborhood in the patch, every vertical approach has infinite terminal time separation from the initial surface. Here vertical can be the flow of any fixed smooth future timelike transverse field. The approach sees infinite spacetime volume above the initial slice outside every precompact subset of the extension. In particular that volume is not confined to a bounded smooth collar.

The second alternative is necessary on the residual full-rank set of 121 and 123. For such data even one accumulation point with finite vertical separation excludes this imprisonment mechanism. This tests individual solutions independently of all deformations.

## 131.1 Long segments ending at prescribed points

Use the tube $F(t,x)$, $\alpha$, $b$ and the compact trapped set $K$ of 127.1 **before** defining the affine length function. If the central affine length is finite we already have the first conclusion. Otherwise, for every $t_j\to\infty$,
\[
                   \int_0^{t_j}\exp\left(\int_0^v b(w,0)dw\right)dv
                   \longrightarrow\infty .
\]
Fix an accumulation point $q$ and pass to $z(t_j)\to q$. By uniform local inverse bounds on the tube, every point $q'$ on a fixed smaller patch about $q$ has preimages $(t_j+\delta_j,x_j)$ for all large $j$ with $|\delta_j|$ bounded and $x_j$ in a fixed smaller closed disk. Here $x_j,\delta_j$ may depend on $q'$. Follow $F(t,x_j)$ from zero to that preimage. The affine lengths $S_j$, with initial velocity $n$, tend to infinity uniformly in this choice. Indeed $\alpha\ge1/2$ and the integral of $b(w,x_j)-b(w,0)$ from zero to any upper limit is uniformly bounded as shown in 127.1. The trajectories stay in a fixed compact subset of the smooth patch. Shrink the transverse disk at the start so the entire tube stays where the collar is above the initial surface, possible by compactness and the uniform transverse derivative bound. This use of the inverse tube lets the endpoints be exact rather than just converging.

## 131.2 Pushing into the regular side

**CITED as inspiration, opened.** Adapt the calculation of [D'Ambrosio, Lemma 2.2](https://hexagonmath.org/pdf/2612.06009v1#page=5), a recent preprint. We give the local finite-segment argument here. No global compact Cauchy horizon theorem is used.

For the prescribed transverse field $T$ along the targets choose a smooth future timelike field on the entire compact tube and collar agreeing near the target, by convexity with a partition of unity. For an affine segment $p(s)$ as above put $G=-g(p',T)>0$. Compactness gives
$|p'|_{\rm aux}\le C G$, $|G'|\le C G^2$, since $G'=-(\mathcal L_Tg)(p',p')/2$. Hence $G^{-1}\le C(1+s)$ uniformly by the initial normalization. With $\Phi$ the flow of $T$ set
\[
             y=1/(k(1+s)),\quad d=y/G,\qquad x(s)=\Phi_{-d(s)}p(s).
\]
Choose $k$ large so $0<d\le C/k$ stays in the regular collar. The metric evaluated on the pushed tangent equals $(\Phi_{-d}^*g)(p'-d'T,p'-d'T)$. Taylor in the flow parameter, using the nonpositive term quadratic in $d'$, gives
\[
 g(x',x')\le 2dG'+2d'G+C(d^2G^2+d|d'|G)
              \le 2y'+C' y^2+C d|y'|\le -y^2 .
\]
The last bound follows since $y'=-ky^2$. The velocity is future. Pair with the timelike field $T$. Its pairing equals $-G+O(d G)-d' g(T,T)$ evaluated with the pulled metric in the last term. Since $|d'|/G\le k d^2+C d$, it is negative for large $k$. Thus the separation at $\Phi_{-d(S_j)} q'$ is at least $k^{-1}\log(1+S_j)$, by preceding the segment with a causal path from the initial slice. The vertical terminal value must be infinite. Apply the chronological volume equivalence of [98](ROUND10_VOLUME.md) to an increasing sequence on the vertical. Any precompact extension region has finite volume by local boundedness of the metric. This proves the escape assertion.

**HEURISTIC limit.** Compact imprisonment on a smooth totally geodesic patch therefore requires either an exact local symmetry or unlimited access to volume elsewhere. A noncompact patch allows such causal communication through its sides. The argument supplies no upper bound on that volume.
