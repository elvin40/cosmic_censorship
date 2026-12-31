# 44.0 Vacuum collapse. A curvature cost for a smooth self-similar core

## 44.1 What has been constructed

**CITED.** In four space-time dimensions, with zero cosmological constant and no matter, Rodnianski and Shlapentokh-Rothman constructed the exterior. See [their Theorem 1 and Definition 1.1, opened](https://arxiv.org/pdf/1912.08478), [Annals of Mathematics 198 (2023), 231–391](https://annals.math.princeton.edu/2023/198-1/p03). See [Shlapentokh-Rothman, Theorems 1.1, 1.2 and 1.3, Remark 1.2, opened](https://arxiv.org/pdf/2204.09891) for the interior, the exterior statement in compatible notation, and the gluing. I use the arXiv version of the interior paper. Theorem 1.3 states maximal development from a complete asymptotically flat characteristic cone and incomplete future null infinity in the paper's affine-length sense. It is an existence theorem for particular data. In Theorem 1.1 the interior homothety has generator $u\partial_u+v\partial_v$ in double-null coordinates. The shift can make it spacelike on the past cone. Theorem 1.3 gives $C^N$ away from that cone, for arbitrarily prescribed sufficiently large finite $N$. Across it the theorem gives $C^{1,s}$ transversely in an adapted coordinate and $C^N$ tangentially for some $s>0$. Remark 1.2 explicitly says that the characteristic data are not smooth. This should not be read as a theorem about a smooth spacelike Cauchy surface.

**CONJECTURE / status.** I found no theorem deciding existence for smooth, asymptotically flat, regular-center vacuum data in $3+1$ dimensions, or proving nonlinear stability or instability of these full vacuum examples under general gravitational perturbations. The family of admissible gluing data does not by itself establish openness. Stability of a truncated regular region would not settle persistence down to the singular point. Smoothness here concerns data, with no smooth continuation through the naked point supposed. The question also differs from whether smoothing the transverse loss just in one chosen coordinate removes it geometrically.

## 44.2 A necessary condition on finite regions

**PROVED.** Take a $C^3$ Ricci-flat metric of signature $(-+++)$ on the interior of a shrinking region with spacelike cuts $\Sigma_t$, $-1\le t<0$. Assume the foliation is smooth, with lapse $n$, future unit normal $N$, spatial metric $h$, and
\[
 k_{ij}=-g(\nabla_i N,e_j),\qquad S=k-\tfrac13(\operatorname{tr} k)h ,
 \qquad
 b(t)=\sup_{\Sigma_t} n\big(\operatorname{tr} k+\sqrt6 |S|_h
                                    +3|\nabla_h\log n|_h\big).
\]
Assume $b$ locally integrable up to any $t<0$. Denote by $e=|E|_h^2+|H|_h^2$ the sum of the squared electric and magnetic Weyl norms measured by $N$. Consider any compact slab from $-1$ to $-\tau$, $0<\tau<1$, with initial and final parts $D_0,D_1$ of those cuts, and piecewise smooth lateral boundary. Require the outward conormal on the side to be nonnegative on every future causal vector. For example, one can truncate the region from inside by incoming null hypersurfaces. Require the metric to have the above interior regularity through the slab. No regularity is needed at a more distant null edge omitted from the slab.

**Theorem 44.** Suppose a subregion $P_\tau\subset D_1$ has $\tau\int_{P_\tau} e\,dV_h\ge d>0$. Then
\[
               \int_{D_0} e\,dV_h\ \ge\
      \frac{d}{\tau}\exp\left(-\int_{-1}^{-\tau} b(t)\,dt\right).       \tag{44.1}
\]
In particular, if there is a uniform finite bound for the energy on the initial portions and a sequence $\tau\downarrow0$ with the same $d$, then along that sequence
\[
          \liminf \frac{\int_{-1}^{-\tau} b(t)\,dt}{\log(1/\tau)}
                                \ \ge\ 1 .                         \tag{44.2}
\]
With a finite positive bound $M$ and $\int b\le C+c\log(1/\tau)$, $c<1$, the smallest possible $\tau$ is bounded below by $(d e^{-C}/M)^{1/(1-c)}$. All estimates apply also to different spacetimes for different $\tau$, with common constants.

**CITED input.** [Burtscher, Grant and LeFloch, Propositions 2.1–2.2 and equation (2.6), opened](https://arxiv.org/pdf/1105.0168). I use the standard vacuum Bel–Robinson identities. Their Theorem 2.4 and Proposition 2.5 give a one-sided energy bound using a matrix critical root. Below the deformation estimate exploits the symmetric trace-free constraints on the two curvature matrices, and we keep track of the causal side and the initial cost of each scale.

**Proof.** Write $Q$ for the Bel–Robinson tensor. It is symmetric, trace-free and divergence-free. In an orthonormal frame with $e_0=N$ the cited identities give
\[
 Q_{0000}=e,\quad Q_{ij00}=e\delta_{ij}-2(E^2+H^2)_{ij},\quad
 Q_{i000}=\pm 2\varepsilon_{ijk}E_{jl}H_{kl}.
\]
Here $E,H$ are real symmetric trace-free. The vector with components $Q_{i000}$ has norm at most $2|E||H|\le e$ by taking the cross products of the columns and applying Cauchy–Schwarz. Thus $J^a=-Q^a{}_{bcd} N^bN^cN^d$ is future causal or zero.

For every real symmetric trace-free $3$-matrix $L$,
\[
 \operatorname{tr}(L^4)=\tfrac12 |L|^4,\qquad
       |L^2-\tfrac13|L|^2 I|= |L|^2/\sqrt6 .
\]
Indeed diagonalize and substitute $x,y,-x-y$ for the eigenvalues in the first identity. Expanding the square yields the second. The triangle inequality then gives
$|(E^2+H^2)_{\rm tf}|\le e/\sqrt6$.
Using $\nabla_NN=\nabla_h\log n$ (differentiate $N^\flat=-n\,dt$ in one spatial and one normal slot), the product rule gives
\[
 \operatorname{div}J=3(k_{ij}Q_{ij00}+(\nabla_h\log n)_i Q_{i000})
       \le(\operatorname{tr}k+\sqrt6|S|+3|\nabla_h\log n|)e .
\]
The coefficient $\sqrt6$ is sharp in this **algebraic** estimate for zero acceleration. Take any nonzero $E$, $H=0$ and $S=-(E^2)_{\rm tf}$. This concerns pointwise Weyl tensors and second fundamental forms, with no assertion of sharpness for solutions.

Multiply $J$ by $\exp(-\int_{-1}^t b(s)ds)$. Its divergence is nonpositive since $dt(J)=e/n$. The divergence theorem applies also for the absolutely continuous time weight by smoothing its primitive in $W^{1,1}$ on the compact time interval, which gives uniform convergence and convergence of the time derivative in $L^1$. The side flux is nonnegative. The fluxes of $J$ on the future and past cuts are respectively $e$ and $-e$ against induced volume. Hence the final weighted energy does not exceed the initial energy. Use $P_\tau$ on the final cut to obtain (44.1). Taking logarithms gives both consequences.

## 44.3 Echoes and transverse regularity

**PROVED. Corollary 44.** Suppose a discrete homothety $\Phi$ with $\Phi^*g=\lambda^2g$, $0<\lambda<1$, sends cut $t$ into cut $\lambda t$. Assume $\Phi$ preserves the time orientation. Suppose the entire region up to $t=-1$ as used here is repeated towards the tip, meaning that every later point is the image under iterates of some point at time $-1\le t\le-\lambda$. Take a nonflat interior patch on one cut of this fundamental interval with compact closure and positive energy. Shortening the initial time interval to start at that cut and normalizing its time to $-1$ is allowed. Require compact slabs as above with final portion containing each image patch $P_{\lambda^j}$ and bounded initial energies. The latter is automatic if the strip can use a common compact smooth bottom cut. If $\Phi$ maps full cuts onto full cuts and
\[
                      \int_{-1}^{-\lambda} b(t)dt<\log(1/\lambda)    \tag{44.3}
\]
then such a patch cannot exist. In particular there is no smooth nonflat discretely self-similar interior of this kind. No restriction on angular symmetries or on the direction of a continuous homothety at a possible null edge occurs in this criterion.

In fact $e\circ\Phi=\lambda^{-4}e$. Under a constant rescaling of the metric the connection does not change, the covariant curvature gains a factor $\lambda^2$, and each orthonormal frame vector contributes $\lambda^{-1}$. Both curvature matrices therefore scale as $\lambda^{-2}$. The slice volume scales as $\lambda^3$. Thus $\tau\int_{P_\tau}e$ is constant and positive for $\tau=\lambda^j$. Nonzero curvature gives positive energy by the decomposition in the cited Proposition 2.1. The lapse is invariant and $b(\lambda t)=b(t)/\lambda$ since orthonormal second fundamental form entries and acceleration scale inversely. Hence the integral per logarithmic period is independent of the starting phase, and (44.3) contradicts (44.2). The normalization by the time of the initial patch does not alter this integral, because a constant time rescaling changes the lapse by the reciprocal factor.

The same obstruction applies without exact repetition if the rescaled final patches of $(\tau^{-2}g,t/\tau)$ have a nonflat limit in $C^2$ near a fixed compact spacelike patch with nonzero curvature somewhere in its relative interior. Here one uses identifications preserving the normalized cut, and the limiting metric must be nondegenerate. Indeed continuity of all ingredients gives $\tau\int_{P_\tau}e\ge d$ after possibly restricting the patch. Use the hypothesis $\limsup(\int b)/\log(1/\tau)<1$ on that sequence instead of (44.3).

**Transverse cost.** Allow an initial cut rough near a two-dimensional edge with inward coordinate $0<\xi<\xi_0$ and bounded volume density against $d\xi$ times a fixed finite angular measure. Assume the rest of the cut has finite energy. Suppose the compact slab for scale $\tau$ needs only $D_0\subset\{\xi\ge h\tau^p\}$, with $h,p>0$ fixed (regard the rest of the cut as included). If $\int b\le C+c\log(1/\tau)$ with $c<1$ and $e^{1/2}\le C_0\xi^{s-1}$ on the edge collar, then
\[
                        p(1-2s)\ge 1-c .                           \tag{44.4}
\]
Indeed the lower bound (44.1) grows as $\tau^{-(1-c)}$. Integrating $\xi^{2s-2}$ gives a bounded upper bound for $s>1/2$, at most logarithmic growth for $s=1/2$ and at most $C'(1+\tau^{-p(1-2s)})$ for $s<1/2$. This proves (44.4). Equality also precludes $e^{1/2}=o(\xi^{s-1})$ uniformly by splitting at a fixed small collar and taking the prefactor arbitrarily small there. The collar hypothesis on curvature is an extra condition. Bare $C^{1,s}$ regularity does not supply this pointwise second derivative bound.

A sufficient geometric condition for the cutoff in (44.4) is an inward function $\xi$ in the spacetime region with $\xi\circ\Phi=\lambda^p\xi$, positive on the patch, and $d\xi$ nonpositive on all future causal vectors. If the portions $\xi\ge h\tau^p$ of the slabs are compact with piecewise smooth boundary consisting just of this level and the end cuts, choose $h$ below the initial patch minimum. Then the lateral outward conormal is a positive multiple of $-d\xi$, as required (take regular levels).

**HEURISTIC scope.** A smooth candidate with repeated concentration must avoid (44.3) in every adapted foliation satisfying the stated domain assumptions. The criterion allows a large strain on short subintervals. A uniformly smooth approximation that retains a fixed rescaled curvature signal down to ever smaller scales and maintains subcritical strain must pay divergent initial curvature energy. This is an obstruction to a particular approximation program, not dynamical instability of the published naked examples. I have not verified the strain or optical cutoff assumptions for those examples. The bound on the initial energy concerns a spacelike cut. I draw no inference about curvature on an initial null cone merely from the Hölder index in Theorem 1.3.

## 44.4 A separate obstruction without a strain bound

**PROVED.** Suppose a compact Ricci-flat $C^3$ slab has spacelike initial and final cuts and a smooth null side. Let $X$ be $C^2$, future timelike in the interior including the interiors of both cuts, with $\mathcal L_X g=-2g$. Suppose $X$ restricts to a nonzero null generator of the side, and its time-$s_0$ flow maps the initial cut onto the final one for $s_0>0$, carrying the slab along these trajectories from the initial cut. Then the slab is flat.

**Proof.** The current $J^a=-Q^a{}_{bcd}X^bX^cX^d$ is divergence-free by trace-freeness and the homothety equation. It is future causal or zero by the orthonormal-frame argument of 44.2 with $X$ normalized to unit length. We show its side flux vanishes. Along any generator let $L$ be an affinely parametrized future tangent. On the side $X=fL$, $f>0$. For tangent screen vectors $A,B$ (modulo $L$),
\[
             g(\nabla_A L,B)=-g(A,B)/f.
\]
Indeed the left side is symmetric as $L$ is normal to the null hypersurface, and the homothety equation gives its symmetric part on this screen. On the screen let $S(A)=[\nabla_A L]$. Along $L$ the induced derivative of $S$ satisfies
\[
               (\nabla_L S)(A)=[\operatorname{Riem}(L,A)L]-S^2(A)
\]
in the convention $[\nabla_L,\nabla_A]-\nabla_{[L,A]}=\operatorname{Riem}(L,A)$. To check this choose $[L,A]=0$ and use $\nabla_L L=0$, $\nabla_L A=\nabla_A L$. Since $S$ is scalar, $[\operatorname{Riem}(L,A)L]$ is scalar. Its trace vanishes by vacuum, so every screen component $R(L,A,L,B)$ vanishes. In an adapted null frame the same is true for the left dual because the Hodge star sends $L\wedge A$ to $\pm L\wedge A^\perp$ for orthonormal screen partners. This follows by writing $L$ as a multiple of $e_0+e_3$ and taking duals of its wedges with $e_1,e_2$. By antisymmetry only screen slots can contribute to the contractions in $Q(L,L,L,L)$, since any other slot pairs against a repeated $L$. Hence $Q(L,L,L,L)=0$. The conormal is proportional to $L^\flat$, proving zero flux.

It follows that the integrals of $Q(N,X,X,X)$ over the two cuts are equal, with $N$ the corresponding future unit normal. Write $\lambda=e^{-s_0}$. Pullback by the flow preserves $X$ and the all-covariant $Q$ (two covariant curvatures give $\lambda^4$, two inverse metrics give $\lambda^{-4}$, and the Hodge star on two-forms is unchanged). Pulled-back $N$ is $\lambda^{-1}$ times the original normal. Together with the volume factor $\lambda^3$, this scales the integral by $\lambda^2<1$. Thus both integrals vanish. In the unit frame of $X$ the integrand is at least $|X|^3(N^0-|\vec N|)e_X$, where $|X|=\sqrt{-g(X,X)}$ and $e_X$ is the electric plus magnetic squared norm in this frame. Hence curvature vanishes on the initial cut by continuity. The homothety carries it to zero on the whole slab.

**HEURISTIC scope.** This last argument excludes a causally aligned continuous homothety with regular null flank. The twisting mechanism permits a spacelike generator of the scaling symmetry, in which case the proof loses both positivity and its side-flux argument. It gives no exclusion of general smooth vacuum naked collapse.

**Search record.** Thirty keyword queries including arXiv, GitHub, Zenodo, Hexagon, Physics Commons and alphaXiv. Direct opens and text finds excluded. No priority claim.

