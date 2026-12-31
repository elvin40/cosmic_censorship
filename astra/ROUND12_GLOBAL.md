# 121.0 Global Killing data on closed slices and the unrestricted interior

**PROVED under cited inputs.** On every connected closed smooth three-manifold, in the full smooth vacuum constraint space of 77 with zero cosmological constant, the subset with **no nonzero global Killing initial data is open dense**, without any mean curvature assumption. On a comeagre subset the maximal development has (114.2) on an open dense set of events, hence no nontrivial local Killing vector on any connected spacetime open set. In particular any open obstruction to strong censorship must contain a residual subset with this property arbitrarily close on the regular side of every exit.

The statement concerns the smooth topology and vacuum in dimension $3+1$. The question of removing CMC appears after [Beig–Chruściel–Schoen, Theorem 1.3(5)](https://arxiv.org/pdf/gr-qc/0403042#page=3), **CITED, opened**. No assertion here concerns all data of a fixed finite Hölder regularity. No priority claim is intended.

## 121.1 When the charge cone misses a direction

The only remaining case after 120 admits a nonzero KID with $N\ge |Y|$. Its lapse is strictly positive. Indeed at a zero $p$ one has $dN=0$ by nonnegativity, $Y=0$ and $\nabla Y=0$ by $|Y|\le N=O(d(p,\cdot)^2)$. Zero first jet forces the KID to vanish identically by 92.1.

We show more generally that any KID of strictly positive lapse on a closed vacuum slice gives a flat product development. Form the smooth metric on $\mathbb R\times\Sigma$
\[
                 -N^2 dt^2+g_{ij}(dx^i+Y^i dt)(dx^j+Y^j dt)
\]
using the same fields at every time. The slices have the prescribed data. Indeed their normal is $n=(\partial_t-Y)/N$ and $2Nk+\mathcal L_Y g=0$ by 119.4. The second KID equation in that calculation reads
\[
       \nabla^2 N-N\operatorname{Ric}_g-N\tau k+2Nk^2+
                                      \mathcal L_Y k=0.
\]
This is precisely the vanishing spatial spacetime Ricci equation for $\partial_t k=0$. To check it, without imposing vacuum, the Gaussian Christoffels of 114.1 give
$\partial_{\rm Gaussian} k=\operatorname{Ric}^{(4)}_{\rm sp}-\operatorname{Ric}_g-\tau k+2k^2$.
The graph variation of 114.1 multiplies by $N$, adds the Hessian and adds the shift variation. Thus $\operatorname{Ric}^{(4)}_{\rm sp}=0$ as $N>0$. The remaining components vanish by the constraints. Specifically the mixed Ricci entries are the momentum up to sign and twice the normal Einstein tensor is the Hamiltonian by contraction of Codazzi and Gauss. With only the normal-normal Ricci entry left, twice the normal Einstein entry equals it.

The coordinate $t$ is temporal. A causal curve parametrized by $t$ has $|dx/dt+Y|\le N$, with length density at most $N$. Thus spatial speeds are bounded on the compact base. A finite time endpoint gives a limit and allows continuation. Every time slice is Cauchy and the product is globally hyperbolic. Nothing in this reasoning requires the Killing field to be timelike.

## 121.2 Finding a complete timelike line

Put $a=\min N>0$, $b=\max N$. For every $T>0$ the paths satisfying $dx/dt=-Y(x)$ exist throughout $[0,T]$ with length at least $aT$. Take a maximizing causal geodesic between the endpoints of one such path, by [Graf, Proposition 2.13](https://arxiv.org/pdf/1910.13915), **CITED, opened in round ten**. It is timelike by positive length. Its proper time measure $\mu$ in the time coordinate has density at most $b$ and mass at least $aT$.

For each integer $j\ge1$ fix $R_j$ increasing so fast that $\sum_{j\ge1} 2j/R_j<a/4$. For $s\in[0,T-R_j]$ call the point forward bad if $\mu([s,s+R_j])<j$. Each successive block of time length $R_j$ contains at most $j$ measure of such points. Indeed from the first such point, or the limit of a sequence decreasing to their infimum, to the end of the block there is at most $j$ measure by continuity. This holds also on a last partial block. The analogous backward bad set has the same estimate by reversal. For each $m$ take $T$ so large that
\[
                 2bR_m+\sum_{j=1}^m 2j(T/R_j+1)<aT .
\]
There exists a time at least $R_m$ from either end which is good both ways through index $m$.

Translate this time to zero by the stationary isometry. The positions and tangents normalized by $dt=1$ lie in a compact set by the speed bound. Pass to a subsequence as $m\to\infty$. The $t$-parametrized geodesic equation is a smooth ODE on causal directions with $dt=1$, including the null directions. In coordinates its acceleration is $-\Gamma^\alpha(v,v)+v^\alpha\Gamma^t(v,v)$, so the time component stays one and the squared Lorentzian norm solves a homogeneous scalar linear equation. Compactness on finite time strips permits continuation and smooth convergence on each fixed strip. Proper time on $[0,R_j]$ and $[-R_j,0]$ is at least $j$ in the limit by continuity of the length density on the compact causal directions. Thus the limit is timelike, complete in both proper time directions, and maximizing on every segment. For the last assertion, a strictly longer competitor between limiting endpoints would yield a longer timelike geodesic there by the same maximizing theorem. Small endpoint changes of that smooth timelike competitor preserve a strict length advantage by smooth perturbation at its ends. This contradicts maximality of the approximants.

## 121.3 Splitting, approximation and the generic conclusion

**CITED.** Use Galloway's Lorentzian splitting theorem without a completeness assumption, in the form of [García-Parrado and Senovilla, Theorem 5.4](https://arxiv.org/pdf/gr-qc/0501069#page=45), opened here (original 1989 paper not used directly). A connected globally hyperbolic spacetime satisfying timelike convergence and containing a complete maximizing timelike line splits isometrically as time times a complete Riemannian manifold with product metric. All hypotheses hold by 121.1–2. The spatial factor is compact, since each product time line meets the original compact Cauchy surface and projection of that surface covers the factor. It is Ricci flat by vacuum, hence flat by the three-dimensional curvature identity in 119.1 with zero Ricci contraction. Product slices have zero second form and are Cauchy by the same speed bound. This development already equals the MGHD since it is timelike geodesically complete. Indeed in any proper smooth connected extension a finite chain of timelike geodesic segments of either orientation from an interior point to an exterior one exists by openness of the reachability classes in small convex neighborhoods. The first exit segment contradicts completeness by uniqueness of the geodesic.

Approximate the flat product slice in the smooth vacuum space by KID-free data using [120.4](ROUND12_TAUB.md). This uses a pure trace direction together with oscillatory directions and allows the mean curvature to change. The Beig–Chruściel–Schoen theorem is used for historical comparison only in this file. Transfer back to the marked slice using compact stability as in 93.2. The new marked data have no global KID. Indeed a KID on the marked Cauchy surface gives a Killing field in its domain of dependence by [Chruściel–Delay, immediately following (2.3)](https://arxiv.org/pdf/gr-qc/0309001#page=4), **CITED, opened**, which would restrict to a nonzero KID on the perturbed product slice by 93.2. Alternatively a self-contained avoidance of this correspondence in the density conclusion is below.

Openness of KID exclusion is given by 92.1 or by normalized first-jet transport as in 113.1. This and 120 prove the open dense assertion. Intersect with the residual set of 119. It gives the full spacetime conclusion.

For an alternative avoiding the KID-to-Killing citation, after approximating the product slice, apply 119.4 in the perturbed product development. Make a first full-rank event on the new product slice and move by a finite chain of common Cauchy surfaces to a specified event of the continued original slice. Retain the original slice by the same embeddings at each step. The final event lies on it and has full rank, so 119.4 excludes KIDs on that slice. At each approximation step one can meet any finite-order tolerance on the original marked data, hence obtain a sequence converging in the smooth topology.

**HEURISTIC limit.** This argument removes a possible exact symmetry obstruction in regular regions, even when the hypothesized open consists of data without a CMC slice. There is no estimate on how well a high-curvature jet breaks an approximate symmetry in a shrinking patch. A boundary could be locally extendible with an entirely nonsymmetric regular side.
