# 152.0 Why compactness can fail in the limit

**PROVED.** In every development, fix the unmarked collision operators of 151 and any weak operator limit $K$ along a subsequence tending to infinite dyadic index. Write $D$ for the part of the launch box with lifetime in $[a,b]$. Every label $p$ there has terminal chronological past
\[
             I_p=\bigcup_{0<t<\tau(p)}I^-(\gamma_p(t)).
\]
Use a countable dense sequence $x_i$ of regular spacetime events, and nonnegative lengths
\[
              L_i(p)=\lim_{t\uparrow\tau(p)}d(x_i,\gamma_p(t))
\]
allowing infinity. Here separation is zero outside the chronological future. Let $\mathcal B$ be the sigma algebra of the countable vector of lengths on $D$.

1. $K$ commutes with multiplication by every bounded $\mathcal B$-measurable function. The same is true of the indicators of membership of any fixed point in $I_p$.
2. Define a finite measure $\nu$ on the vector of lengths by pushing forward $(K1)d\mu$. On the nonatomic part of this measure, **any positive mass forces noncompactness**, even on bounded functions. In particular, if the distribution of the lengths under $\mu|_D$ has no atoms then a compact limit must be zero. A zero limit along a subsequence excludes every packet on that box.
3. More generally a compact limit must be a direct sum over positive-mass fibers of identical length vectors, with compact restrictions and restriction norms tending to zero if there are infinitely many. These conditions are also sufficient for compactness if the limit vanishes elsewhere.

These are assertions about operators from **all** regular labels, for arbitrary vacuum developments, with no choice of extension or mark.

## 152.1 The commuting algebra

The lengths are nondecreasing in time by timelike concatenation and measurable by lower semicontinuity of interior distance and regular flow. Lower semicontinuity follows by shortening a timelike competitor slightly at its ends and using chronological openness to keep the interior portion. For each finite nonnegative rational $r$, let $A=\{L_i>r\}$. At a meeting the two instantaneous tests $d(x_i,x)>r$ have the same value. For each label, for all sufficiently late times this value equals $1_A$. Consequently
\[
 \frac1h\int_{\text{pairs in 151}}\chi(v,w)|1_A(p)-1_A(q)|
                    \,d\pi_x(v)d\pi_x(w)dV_g(x)\to0 .
\]
Indeed replace each indicator separately by the instantaneous value. The error is at most $V$ times the integral over labels of the mean absolute error on the late window by the velocity volume bound, and this tends to zero by dominated convergence. Testing with bounded functions and using uniform norm bounds gives commutation for $K$ on $L^2$. Commuting indicator projections are closed under complement, finite intersection and increasing countable union by strong convergence. This gives all bounded multipliers in the specified algebra. For arbitrary $x$, membership in $I_p$ is equivalent to membership of some $x_i\in I^+(x)$ by chronological openness. These are countable unions of positive-length tests. All operators vanish off $D$.

## 152.2 A quantitative obstruction to averaging

Every limit preserves nonnegativity of real inputs by testing against nonnegative functions. Its row sum $K1$ is bounded between zero and $V$ almost everywhere by the same comparison. Suppose the nonatomic part of $\nu$ has positive mass. On its inverse image $B$ take finite measurable partitions pulled back from the length vector, with maximum cell $\nu$ mass going to zero. For example compactify each coordinate by $u/(1+u)$ including infinity, take nested grids on successively more coordinates with mesh tending to zero and remove the countably many atoms. A sequence of cells with masses bounded below would by compactness concentrate positive mass at a point of the atom-removed measure, impossible.

For each partition take independent signs on the cells and zero off $B$, giving $f$. Then $Kf=fK1$, so $\|Kf\|_2=\|1_B K1\|_2>0$. For any bounded test the mean square pairing of $Kf$ with that test is at most its squared supremum times $\nu(B)$ times the maximum cell mass, where $\nu(B)$ denotes the mass of the target part. Extract signs along sufficiently fine grids tending weakly to zero against a countable dense bounded family as in 151.2. Hence $Kf$ has no strongly convergent subsequence. This contradicts compactness even on bounded inputs.

When $\nu$ has only atoms, $K$ vanishes on the remaining part by positivity, commutation and $|Kf|\le\|f\|_\infty K1$ for bounded real inputs, followed by density. The projections on the countably many atomic fibers commute with $K$. The direct sum criterion follows since unit vectors in distinct fibers are orthogonal and finite sums of compact restrictions approximate the whole operator in norm precisely when the tail norms tend to zero. Finally if $K=0$, $(K_j1,1)\to0$ along the subsequence, impossible for a packet by domination.

**HEURISTIC.** The predicted mixing mechanism must respect *every* terminal length test. On diffuse length labels, compactness of a weak limit already requires loss of the entire collision mass along that subsequence. This identifies a defect in arguing from local averaging to global mixing. A flow may retain many common records of its past even when local curvature is large.
