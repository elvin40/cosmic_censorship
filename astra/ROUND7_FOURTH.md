# 69.0 Continuous strong censorship for oscillatory vacuum Bianchi IX

**PROVED under cited inputs.** In $3+1$ vacuum with zero cosmological constant take $G=SU(2)$ and any fixed finite subgroup $\Gamma$ acting by left translations. Use all smooth initial pairs on $\Gamma\backslash G$ whose lifts are left invariant on $G$ and satisfy the vacuum constraints. Use the relative smooth topology, equivalently convergence of the two tensors at the identity in any fixed basis. No diagonality in a preassigned frame is required. Use $k=\frac12\mathcal L_n h$ for future unit normal $n$.

**Theorem.** The maximal globally hyperbolic development (MGHD) has a continuous Lorentzian extension if and only if the initial data are Taub. In that exceptional case smooth vacuum extensions exist through either end. In every other case both ends are continuously inextendible. The non-Taub set is open and dense. If $\Gamma$ has no nonzero adjoint fixed vector, for instance the quaternion group of order eight, these non-Taub developments have no nonzero global spacetime Killing field. Local homogeneity remains a hypothesis.

Extensions mean smooth isometric embeddings onto proper open subsets of connected smooth manifolds of the same dimension with continuous nondegenerate Lorentzian metrics. Neither symmetry nor a field equation is required in the extension.

## 69.1 Inputs and conventions

**CITED, opened.** H. Ringström, [The Bianchi IX attractor](https://arxiv.org/pdf/gr-qc/0006035), Definitions 1.2–3 and 4.2–3, (2.1)–(2.3), Proposition 6.1, Lemma 18.1, Theorem 19.2, (21.4)–(21.12), Lemmas 21.2, 21.4, 21.6. Take the invariant vacuum subsystem with fluid density identically zero and set the unused parameter $\gamma=1$. In this subsystem generic in Definition 4.3 means exactly non-Taub, since the excluded F and P sets in Definition 4.2 have positive density. We use the formula $\sigma_{ij}=\theta_{ij}-\theta\delta_{ij}/3$ just before (21.4), with $\theta_{ij}$ the expansion, so that the shear is trace free. Our $k$ is this expansion, the negative of the initial second form convention in Lemma 21.2.

**CITED, opened.** J. Sbierski, [On the existence of a maximal Cauchy development](https://arxiv.org/pdf/1309.7591), Theorem 2.8 and Corollary 3.2, give maximal Cauchy embedding and uniqueness of embeddings preserving the initial identification and orientation. A. Bernal and M. Sánchez, [Smoothness of time functions and the metric splitting of globally hyperbolic spacetimes](https://arxiv.org/pdf/gr-qc/0401112), Theorem 1.1, supplies a smooth function with past timelike gradient on a smooth globally hyperbolic spacetime.

**PROVED internal input.** [49](ROUND4_TIDAL.md), based on [48](ROUND4_RIGIDITY.md), excludes a smooth timelike first exit in a continuous extension if along one sequence on it the metrics after constant rescalings admit fixed-size orthonormal normal charts converging in $C^5$ to a distinct-exponent vacuum Kasner limit. Either time orientation may be used.

## 69.2 The data and the two time directions

Choose a basis $X_i$ with $[X_j,X_k]=X_i$ cyclically, orthonormal for a fixed bi-invariant reference metric, and denote its dual by $\xi^i$. Rotations preserve the bracket. Diagonalize the initial spatial metric by a rotation and write its diagonal as $a_i^2$. In the spatial orthonormal frame $X_i/a_i$ the diagonal bracket coefficients are $n_i=a_i/(a_ja_k)$ cyclically. By (21.5) the expansion matrix commutes with the diagonal matrix of $n_i$. Repeated $n_i$ are exactly repeated lengths. Hence after rotation within those subspaces and a possible sign correction for orientation both tensors are diagonal. Write $H_i$ for the expansion eigenvalues. The data are Taub precisely when some pair of indices has both equal lengths and equal expansion eigenvalues.

For the homogeneous development use the proper-time form
\[
             -dt^2+\sum_i a_i(t)^2(\xi^i)^2 .
\]
In our notation the $a_i$ are lengths, the reciprocals of the evolving frame factors of (21.14) times the initial lengths. Write $\theta=\sum H_i$, $H_i=\dot a_i/a_i$ and
\[
 b_i=2n_i^2-(\textstyle\sum_l n_l)n_i,\qquad F=\tfrac12\sum b_i .
\]
Then (21.4)–(21.8) give
\[
 \dot H_i=-\theta H_i-b_i+F,\qquad
 \dot\theta=-\sum H_i^2,\qquad
 \theta^2-\sum H_i^2=F .
\]
Indeed the shear source is $b_i-2F/3$. Adding one third the trace evolution to the shear equation contributes $(\theta^2-\sum H_i^2)/3=F/3$ in addition to the $2F/3$ from trace removal. The solution exists on the maximal homogeneous interval by Lemma 21.2, and descends to the quotient. Compactness and bounded coordinate speeds on compact time strips give the Cauchy property of all slices as in Lemma 21.4. A finite internal limiting time of a causal curve gives a spatial limit and continuation. Equality of a pair of lengths and rates is preserved both ways by uniqueness under permutation. The Taub set is closed by compactness of rotations. It has empty interior. At fixed lengths the constraint is $\sum(H_i-\theta/3)^2=2\theta^2/3-F$. For positive right side one can perturb on the trace-plane circle to make all rates distinct. For zero right side first perturb $\theta$ to make its square slightly larger and choose distinct rates on the resulting small circle. This also preserves the momentum constraint by diagonality.

By Lemma 21.6 there is an expanding half and a contracting half. Reverse time on the contracting half. On each half take time increasing away from the singular end and use $\theta>0$, $d\tau/dt=\theta/3$. Then $\tau\to-\infty$ at that end. Indeed if its lower endpoint were finite the product $a_1a_2a_3$ proportional to $e^{3\tau}$ would stay bounded away from zero. Thus $n_1 n_2 n_3$ would be bounded. Sorting $n_1\ge n_2\ge n_3$ for this estimate gives $F=(n_1-n_2-n_3)^2/2-2n_2n_3\ge-2(n_1n_2n_3)^{2/3}$. Since $\theta$ is bounded below by its value at a fixed later slice, the constraint bounds $\sum H_i^2/\theta^2$. Thus $d\log\theta/d\tau=-3\sum H_i^2/\theta^2$ is bounded, giving bounded $\theta,H_i$ on this finite interval. Proper time to the endpoint would be finite, with all lengths bounded above and away from zero. The smooth ODE then extends, a contradiction.

## 69.3 Finding a distinct triple and resolving the geometry

For non-Taub solutions, Theorem 19.2 gives at least three non-special Kasner accumulation points at $\tau\to-\infty$ in each time orientation just chosen. The normalized variables are $N_i=n_i/\theta$, $\Sigma_{ii}=H_i/\theta-1/3$ and $(\Sigma_+,\Sigma_-)$ as in (21.11). At a Kasner point all $N_i$ vanish and $p_i=1/3+\Sigma_{ii}$ satisfy $\sum p_i=\sum p_i^2=1$ by the constraint. The special points are permutations of $(1,0,0)$. The only other repeated triples are permutations of $(-1,2,2)/3$, by solving the two relations with a pair equal.

If such a latter triple occurs, label it so that $(\Sigma_+,\Sigma_-)=(1,0)$. Proposition 6.1 includes the closure of its incoming vacuum type II connection in the accumulation set. Explicitly take $\Sigma_-=N_2=N_3=0$, $N_1>0$. Then $3N_1^2/4=1-\Sigma_+^2$ and $\Sigma_+'=2(1-\Sigma_+^2)(2-\Sigma_+)$ by (2.1)–(2.3). Its other endpoint $(-1,0)$ is special. Lemma 18.1 then gives infinitely many Kasner accumulation points. In all cases we can choose one with three distinct exponents.

Take proper times $t_m$ realizing that subsequence. Set $s_m=1/\theta(t_m)$, $t=t_m+s_m u$, $A_i(u)=a_i(t)/a_i(t_m)$, $h_i=s_m H_i(t)$ and $\nu_i=s_m n_i(t)$. The equations become
\[
 A_i'=h_i A_i,\quad \nu_i'=(2h_i-\textstyle\sum h_l)\nu_i,\quad
 h_i'=-(\textstyle\sum h_l)h_i-2\nu_i^2+(\textstyle\sum\nu_l)\nu_i +\sum_l\nu_l^2-\tfrac12(\textstyle\sum_l\nu_l)^2 .
\]
In particular $s_m\to0$, since $d\log\theta/d\tau=-3\sum H_i^2/\theta^2\le-1$ by Cauchy–Schwarz. The initial arrays tend to $(1,0,p_i)$ in order $A,\nu,h$. Thus on a fixed interval around zero the solutions converge in all derivatives to
\[
 A_i=(1+u)^{p_i},\quad \nu_i=0,\quad h_i=p_i/(1+u).
\]
Indeed a fixed ball about the limiting initial data gives uniform bounds and Lipschitz constants for the polynomial vector field, hence a common short interval and convergence by Gronwall. Differentiation gives all orders. Maximality of the homogeneous interval guarantees availability of these times.

Let $g_m\in G$ lift an arbitrary spatial center at time $t_m$. Set $d_i=s_m/a_i(t_m)$, suppressing the index $m$. Crucially $d_i^2=N_j(t_m)N_k(t_m)\to0$. Thus for bounded $x$ the group chart
\[
 x\longmapsto [g_m\exp(\textstyle\sum_i d_i x_i X_i)]
\]
is injective for large $m$. Indeed the group exponential is locally invertible, and a nonidentity deck transformation moves every point a fixed positive distance in the bi-invariant metric, uniformly over the finite group.

The rescaled metric $s_m^{-2}g$ in this box is $-du^2+\sum A_i^2(\xi^i/d_i)^2$. To control the coframe despite anisotropy, express the Lie bracket in the basis $d_iX_i$. Its cyclic coefficients are $d_j d_k/d_i=N_i(t_m)\to0$. The components of the pulled-back forms $\xi^i/d_i$ are the rows of
\[
                 \int_0^1\exp(-v\,\mathrm{ad}_x)\,dv
\]
in this basis. This follows by differentiating the matrix exponential in $SU(2)$ and translating the derivative to the identity, equivalently by integrating the linear variation equation for the one-parameter subgroup. The matrix $\mathrm{ad}_x$ is linear in $x$ with coefficients tending to zero. Hence on fixed boxes the forms converge smoothly to $dx_i$. The limiting metric is distinct-exponent Kasner at time one.

The center coordinate frame is orthonormal for every $m$. On a small fixed tangent ball the exponential maps converge with six derivatives by the geodesic ODE on the boxes. In detail bounded Christoffels control speeds by twice the initial size up to parameter one on a sufficiently small ball. Differentiating the first-order flow successively gives linear equations with convergent coefficients and lower-derivative sources, proving convergence by Gronwall. Shrink so endpoint derivatives differ from identity by less than $1/2$. Integration over line segments gives injectivity. Pullback gives $C^5$ convergence of normal metrics.

Any putative timelike first exit tends to one end by monotone time and compact regular strips. It crosses the selected sequence of slices there. Section 49 now excludes it. Every connected proper continuous extension would give such a segment since any two points can be joined by a finite chain of short smooth timelike segments of either orientation. The equivalence classes for such chains are open by common local timelike futures, and one takes the first missing point on the chain. Thus the development is continuously inextendible and is already the MGHD by the cited embedding theorem.

## 69.4 Global Killing fields on quotients

For a spacetime Killing field write $X=f\partial_t+Y$ in the product coordinates. The time and mixed equations give $\partial_t f=0$ and $\partial_t Y=\nabla_{h(t)}f$ for the spatial metric $h(t)$. The trace of the spatial equation is $\mathrm{div}_{h(t)}Y=-\theta f$. The volume form is a time-dependent constant multiple of one fixed volume form. Differentiating thus gives $\Delta_{h(t)}f=(\sum H_i^2)f$. Integrate against $f$ on a compact slice with $\theta\ne0$. This forces $f=0$. Hence $Y$ is independent of time and preserves the spatial metric and expansion. On a selected slice of 69.3 the expansion has simple spectrum, so the local flow preserves each normalized eigenframe vector with sign fixed by continuity. The lift commutes with all $X_i$ and hence with their flows by right multiplication, which generate all right translations since $G$ is connected. The lift is right invariant. Such a field descends precisely when its value at the identity is fixed by $\mathrm{Ad}_\Gamma$. For the unit quaternions the conjugations by $i,j$ fix distinct real axes among the imaginary quaternions, with zero intersection.

## 69.5 The exceptional case

For completeness here is the matching and extension for every Taub datum. Label lengths $a,b,b$ and expansion rates $H,K,K$. For parameters $l>0,m\in\mathbb R$ put $V=t^2+l^2$, $U=(-t^2+2mt+l^2)/V$ and use the component $U>0$ between its two simple roots. Consider
\[
   -dt^2/U+4l^2U(\xi^1)^2+V((\xi^2)^2+(\xi^3)^2).
\]
Proper-time differentiation is $\sqrt U\,\partial_t$. The rates are $H=U'/(2\sqrt U)$, $K=t\sqrt U/V$. Here prime denotes $t$ derivative. The bracket values are $n_1=2l\sqrt U/V$, $n_2=n_3=1/(2l\sqrt U)$. The constraint becomes
\[
             1+t U'+(t^2-l^2)U/V=0 ,
\]
by multiplying $4HK+2K^2-F$ by $V/2$. It holds by substitution. For the repeated direction the spatial equation is $\dot K+(H+2K)K=(U+tU')/V=-b_2+F=2l^2U/V^2-1/V$. For the first direction it is $\dot H+(H+2K)H=U''/2+tU'/V=-2l^2 U/V^2=-b_1+F$, by differentiating the constraint and extending across $t=0$. This verifies vacuum by 69.2, including the trace evolution obtained by summing and using the constraint.

Given $a,b,H,K$, set $z=2b^2K/a$, $l=b/\sqrt{1+z^2}$ and $t=lz$. For $t\ne0$ solve the linear equation $U(t)=a^2/(4l^2)$ for $m$. This realizes $K$, and the constraint fixes $H$ since $K\ne0$. At $t=0$ the initial constraint with $K=0$ gives $a=2b$. Take $m=l^2 H$ to fit the remaining rate. Thus the full open product on the interval between roots is a Cauchy development by compact regular strips.

To check maximality first work on the cover $G$. In its smooth MGHD all left translations of the data act by time-oriented isometries by maximality and uniqueness in 69.1. Indeed changing the initial identification gives embeddings, inverse elements give inverse embeddings, and composition is forced by uniqueness. The action is smooth. It is smooth with its differential on the initial slice by the prescribed action and preservation of the future unit normal. Along a finite chain of geodesic segments to any other point, propagate this by the exponential map for positions and parallel transport for differentials, since isometries preserve both. For each fixed group element, these ODEs depend smoothly on nearby group parameters by openness of the finite-time existence domain. Appending one variable short segment gives joint smoothness. On the product the action is the original one by uniqueness.

Average a smooth temporal function supplied by Bernal–Sánchez over this compact action, using normalized bi-invariant volume. Its gradient is past timelike since the cone is convex and the averaged vectors at each point comprise a compact subset of the open cone. The resulting function is invariant. Flow a point of the initial slice by its invariant timelike gradient, rescaled to a complete vector field. For the rescaling take a complete Riemannian metric on the MGHD and divide the gradient by a smooth positive invariant majorant of one plus its auxiliary norm. Such a majorant is obtained by bounding the norm over the compact group orbit, taking a smooth majorant of this continuous bound by a locally finite partition, and averaging. A complete auxiliary metric exists by conformally enlarging any Riemannian metric so a smooth proper exhaustion has bounded gradient, which makes closed bounded balls compact. Each flow line meets the initial slice exactly once by the Cauchy property, since a nonvanishing complete timelike flow cannot have a limiting endpoint. Thus the action is free everywhere by flow equivariance. Its three infinitesimal generators span a spacelike subspace at every point since they are tangent to a temporal level. Their Gram determinant is strictly positive. On the product this determinant is $4l^2 U V^2$ since the right-invariant generators are related to the left frame by an adjoint rotation. It tends to zero at either endpoint, excluding any first exit in this smooth MGHD. So the product is maximal.

Downstairs, any globally hyperbolic enlargement with the given Cauchy slice lifts to a development on the cover. Indeed the flow of a complete timelike field identifies it with a product of the slice and a line, giving the required covering. The lifted slice remains Cauchy since any projected causal curve with a limiting endpoint lifts near that endpoint into a single covering chart and is continuable. The inverse image of the original Taub product is the connected covering with lifted initial slice $G$ and identifies with the original product upstairs by lifting its time lines. Proper enlargement would therefore contradict maximality upstairs.

Finally right multiplication by $\exp(f(t)X_1)$ is well defined on the left quotient. It rotates the transverse coframe, sending $\xi^1$ to $\xi^1+f'dt$. Choose $f'=1/(2lU)$. Pullback cancels the $dt^2$ term, giving cross term $4l\,\xi^1dt$ in symmetric product notation. The remaining coefficients are analytic across either root with nondegenerate time-fibre block of determinant $-4l^2$. The continuation is vacuum by analyticity. This proves the dichotomy.

**HEURISTIC scope.** This establishes continuous censorship generically in a finite-dimensional vacuum constraint class with oscillatory singularities. It gives no stability under arbitrary perturbations of the lifted spatial geometry. Thirteen keyword searches included arXiv, GitHub, Zenodo, Hexagon, Physics Commons and alphaXiv, excluding opens and finds. No priority claim.
