# 45. Volume collapse and integrable connection extensions

## 45.1. PROVED. A geometric obstruction

Use signature \((-+\cdots+)\). An extension here is a smooth isometric embedding onto a proper open subset of a connected smooth manifold of the same dimension carrying a continuous nondegenerate Lorentz metric. No equations or matter fields are required on the other side. We test local Lebesgue integrability of the **interior** Christoffel symbols up to the boundary in smooth extension charts. This condition is invariant under smooth coordinate changes by the connection transformation formula. A continuous \(W^{1,1}_{loc}\) extension satisfies it by local boundedness of the inverse metric. The same holds for continuous extensions with locally square integrable connection.

Let \(M\) be smooth, time oriented and globally hyperbolic. Suppose the future of a compact spacelike Cauchy hypersurface is smoothly foliated by compact spacelike Cauchy slices \(\Sigma_t\), with \(t\) decreasing toward zero in the future, in product coordinates
\[
 g=-n^2dt^2+h_t,\qquad 0<t\le t_*.
\]
Let \(N=-n^{-1}\partial_t\), \(S(X)=\nabla_X N\) for \(X\) tangent to the slices, and \(a=\nabla_N N\). Use spatial norms and the operator norm for \(S\). Put
\[
 B(t)=\max_{\Sigma_t} n(\|S\|+|a|),\qquad
 V(t)=\operatorname{Vol}_{h_t}(\Sigma_t).
\]
If
\[
 \liminf_{t\downarrow0} V(t)\exp\left(\int_t^{t_*}B(u)\,du\right)=0, \tag{45.1}
\]
there is no future boundary in such an extension with locally integrable interior connection. The time reverse holds. In particular \(V(t)\le Ct\) and \(\limsup t B(t)<1\) suffice, by integrating \(B\le p/t\) near zero for some \(p<1\).

**CITED.** J. Sbierski, [Uniqueness and non-uniqueness results for spacetime extensions](https://www.pure.ed.ac.uk/ws/portalfiles/portal/466600524/UniquenessExtensionsRev2.pdf), Definitions 2.1–2.2 and Proposition 2.3, opened. A future boundary point is reached at the end of a smooth timelike segment with future directed interior. Near it a chart as close to Minkowski in metric components as desired contains a Lipschitz graph of future boundary points, with the region below in the image of the chronological future of our chosen Cauchy surface.

**Proof.** Suppose such a boundary point exists. Work in the indicated chart with coordinates \((y,x)\), \(y\) timelike. Choose a small closed spatial ball \(D\) of positive Euclidean volume and constant \(b\) strictly below the boundary graph \(y=f(x)\) on \(D\). The closed strip from \(b\) to the graph is compact in the chart. The vertical segments point toward the future as \(y\) increases. Indeed their orientation is constant on the connected interior strip, and the chart at the boundary point can be taken with increasing time pointing along the exiting segment. Equivalently, the latter segment must approach the achronal graph from its lower side in the oriented boundary chart. If vertical segments instead ran toward the past, they would be past inextendible in the future of a Cauchy surface, which is impossible.

Set \(L=\sqrt{-\tilde g_{yy}}\), \(T=L^{-1}\partial_y\), and write \(s\) for proper time on a vertical line. Both \(L\) and \(\sqrt{|\det\tilde g|}\) are bounded above and away from zero. The lines have no future endpoint inside \(M\), since their limits lie on the boundary. On each, \(dt/ds=-E/n\) with \(E=-g(N,T)\ge1\). Thus \(t\) decreases to zero. A positive limiting value would confine a tail to a compact product slab inside \(M\). By compactness of the base there is a single \(t_1>0\) below all its \(t\)-values. For \(0<t\le t_1\) the lines give a smooth patch \(y=Y(t,x)\) of \(\Sigma_t\), by strict monotonicity and the implicit function theorem.

Write \(A=\nabla_T T\). Coordinate components of \(A\) are bounded by \(C|\Gamma|\), with a Euclidean component norm. Indeed differentiating \(T\) involves only \(\partial_y L\), controlled by metric compatibility. Since \(A\perp T\), its spacelike length is bounded by the same expression after changing \(C\). Fubini and \(ds=L\,dy\) give
\[
 J(x)=\int_b^{f(x)} |A|L\,dy <\infty
\]
for almost all \(x\). Choose \(D'\subset D\) of positive measure with \(J\le J_0<\infty\) there.

Write \(T=E N+X\), so \(|X|^2=E^2-1\). The projection of \(N\) to \(T^\perp\) also has length \(\sqrt{E^2-1}\). Differentiating \(E\) yields
\[
 \left|\frac{dE}{ds}\right|
 \le E |a||X|+\|S\||X|^2 + E|A|.
\]
After division by \(E\), integration and substitution of \(|dt|=E\,ds/n\),
\[
 E(t,x)\le \max_D E(t_1,\cdot)\,\exp\left(J_0+\int_t^{t_1}B(u)\,du\right),\qquad x\in D'.
\]
In coordinates \((t,x)\) on the patch the spacetime volume density is \(n\) times the spatial density, even with shift, since \(g^{-1}(dt,dt)=-n^{-2}\). The Jacobian \(|\partial_tY|=n/(LE)\) therefore gives
\[
 d\operatorname{Vol}_{h_t}=\frac{\sqrt{|\det\tilde g|}}{LE}\,d^d x,
 \qquad d=\dim\Sigma.
\]
Integration over \(D'\) contradicts (45.1). This proves the one-sided assertion. If both ends satisfy the criterion then no proper extension exists. Indeed in a connected continuous Lorentz manifold every two points can be joined by a finite chain of smooth timelike segments with either orientation. Reachability is an equivalence relation with open classes since one can use a common nearby timelike future in a small chart. Follow a chain from inside to outside to its first exit. That exit gives a future or past boundary point. \(\square\)

## 45.2. CITED. The end estimates

We use \( \operatorname{Ric}=d\phi\otimes d\phi,\ \Box_g\phi=0\), with zero cosmological constant, including vacuum for constant scalar. Write \(k=\frac12\mathcal L_\nu h\) for normal \(\nu\) pointing in the direction of **increasing** \(t\), away from the singularity. The scalar data are \(\phi_0,\phi_1=\nu\phi\). The constraints are
\[
 R(h)-|k|_h^2+(\operatorname{tr}_h k)^2=\phi_1^2+|d\phi_0|_h^2,
 \quad \operatorname{div}_h k-d\operatorname{tr}_h k=\phi_1 d\phi_0.
\]

**CITED.** H. Oude Groeniger, O. Petersen and H. Ringström, [Formation of quiescent big bang singularities](https://arxiv.org/pdf/2309.11370), cited by arXiv v3 numbering. Opened Proposition 70, Definitions 73, 82 and 87, Theorem 90 and Remarks 91–93. We use the following specialization of the frame estimates (73)–(74), (97)–(104), (108). No distinctness of eigenvalues is required here. Fix a closed \(d\)-manifold with smooth global orthonormal reference frame, \(d\ge3\). Fix \(0<\sigma_p<1\), \(\sigma_V=1/2\), \(\sigma=\min(\sigma_V/3,\sigma_p/5)\), \(k_0=10+\lceil(d+1)/2\rceil\), and an integer
\(k_1>(2d+3)(1+2\sigma)(2k_0+3)/\sigma\).
Let \(\bar e_I\) be orthonormal for smooth comparison data satisfying the constraints with second form diagonal in this frame, entries \(p_I/t_0\), \(\sum p_I=1\). Denote the dual by \(\bar\omega^I\) and bracket coefficients by \(\bar\gamma_{IJK}=\bar\omega^K([\bar e_I,\bar e_J])\). Require
\[
 p_I+p_J-p_K<1-\sigma_p\quad(I\ne J).
\]
The following quantities must be uniformly bounded, in reference components, for every set of indices. Here \(\langle z\rangle=(1+z^2)^{1/2}\).
\[
\begin{split}
 &t_0^{p_I}\bar e_I,\quad t_0^{-p_I}\bar\omega^I,\quad
 p_I,\quad \bar\phi_0-t_0\log(t_0)\bar\phi_1,\quad t_0\bar\phi_1
 &&\text{in } H^{k_1+2},\\
 &\langle\log(t_0)\rangle^{-1}t_0^{p_I+p_J-p_K}\bar\gamma_{IJK}
 &&\text{in }H^{k_1+1}.
\end{split}
\]
For all sufficiently small \(t_0\), with threshold depending on those bounds and the fixed parameters, actual smooth constraint data of trace \(1/t_0\) with deviation \(D(t_0)\le t_0^\sigma\) in (104) admit a CMC development \(g=-n^2dt^2+h_t\) covering \(0<t\le t_0\), smooth through \(t_0\), with Cauchy slices of trace \(1/t\). The orthonormal frame components satisfy
\[
 \sup |t k_{IJ}-p_I\delta_{IJ}|\le C t_0^\sigma,\quad
 \sup |n-1|\le C t_0^\sigma t^\sigma,\quad
 \sup t|d_{\Sigma_t}n|_{h_t}\le C t_0^\sigma t^{4\sigma}. \tag{45.2}
\]
Indeed the comparison second form in Definition 82 is \(p_I\delta_{IJ}/t\). These are exactly the zeroth order consequences of (102a,c) and (108), absorbing dimension factors. The constant is uniform as \(t_0\) decreases.

## 45.3. PROVED. A stable end

Suppose the comparison data in 45.2 form a family for \(t_0\downarrow0\) with \(\max_I\sup |p_I|\le q<1\). For every sufficiently small fixed \(t_0\) the conclusion (45.1) holds on the end given by 45.2 for all sufficiently close smooth constraint data of the same trace. Closeness in \(C^{k_1+4}\) suffices.

**Proof.** Choose the actual orthonormal frame by Gram–Schmidt from the comparison frame. For fixed \(t_0\) this operation and dualization are continuous in \(C^{k_1+4}\). The bracket coefficients lose at most one derivative. By Definitions 82, 87 and Remark 92, \(D(t_0)\) is a finite sum of weighted norms of differences of the frame, coframe, bracket components, second form components and scalar derivatives, of orders at most \(k_1+1\), with fixed weights at this \(t_0\). All differences vanish for the comparison data. Hence \(D(t_0)<t_0^\sigma\) on a sufficiently small neighborhood.

The operator norm of \(tS\) is at most \(q+dCt_0^\sigma\) by (45.2), since changing normal only changes the sign. The spatial components of \(\nabla_N N\) equal the gradient of \(\log n\), by \(\Gamma^i_{tt}=n h^{ij}\partial_j n\). Hence \(\limsup_{t\downarrow0}tB(t)<1\) for small \(t_0\). Finally,
\[
 \partial_t \log\sqrt{\det h_t}= n\operatorname{tr}_h k=n/t.
\]
The difference from \(1/t\) is integrable uniformly in space by (45.2). Integrating from \(t\) to \(t_0\) bounds the volume density above by a constant times \(t\) times the density at \(t_0\). This gives (45.1). \(\square\)

## 45.4. PROVED. Passing from unrestricted smooth spacelike data to the end slices

We use a compact regular slab of a smooth solution in proper time \(\tau\), \(g=-d\tau^2+h(\tau)\), around the initial slice and one or two distinct target slices \(\tau=b\). Suppose the slices have spatially constant mean curvature \(\theta(\tau)\) with \(\theta'(b)<0\). Assume space is a torus with spatially constant positive definite \(h(\tau)\) or a three-sphere with \(h(\tau)\) a multiple of the round metric. Then in the developments of sufficiently close smooth constraint data on the initial slice, there are smooth compact spacelike slices of mean curvature exactly \(\theta(b)\). Their induced data are as close as desired in any **fixed finite** \(C^m\) norm to the target data. No constant mean curvature assumption is made on the perturbed initial slice.

**CITED.** H. Ringström, [The Cauchy Problem in General Relativity](https://ems.press/books/esi/66), EMS 2009, Theorem 15.10 with its proof, Proposition 9.17 with its proof, and Theorem 16.6, opened. The first supplies Cauchy stability on a fixed compact regular slab for the Einstein scalar system. The last gives the maximal globally hyperbolic development (MGHD) into which all globally hyperbolic developments of those data embed, respecting the data. We spell out a detail of the stability input since the statement of Theorem 15.10 describes data at fixed times.

**Proof.** Take a sequence of smooth constraint data converging smoothly to the initial data. Translate the initial time to zero. Apply the construction in the proof of Theorem 15.10, pp. 173–175, with Sobolev order \(\ell\) as large as needed. In those slab coordinates the spacetime fields converge in any prescribed finite \(C^r\) norm, choosing \(\ell>r+d/2+3\). Indeed that construction covers the slab by finitely many short time strips and spatial patches of the reduced wave system. Proposition 9.17 controls the difference of the coordinate unknowns in \(H^{\ell+1}\) in space and of their time derivatives in \(H^\ell\). The control on each short closed time interval is uniform by the energy inequality in its proof, which bounds all intermediate times by Gronwall with the same initial difference. On the next strip the convergent data are supplied by the preceding strip. Higher time derivatives follow recursively by solving the wave equations for \(\partial_\tau^2\) (the coefficient \(g^{\tau\tau}\) stays bounded away from zero), differentiating and using the Sobolev product rule. Each extra time derivative costs at most one spatial order. Sobolev embedding gives the asserted convergence.

For a small graph \(\tau=b+u(x)\) let \(F(g,u)\) be mean curvature for the increasing-time normal minus \(\theta(b)\). Fix integer \(s>m+d+6\) and take \(r>s+5\). On a neighborhood of the background and zero this is a \(C^1\) map from \(C^r\times H^{s+2}\) to \(H^s\). In local coordinates the normal is the normalized negative gradient of \(\tau-b-u\). Its divergence on the graph is a smooth function of \(g,\partial g\) evaluated on the graph, \(du\), and \(d^2u\), with denominators bounded away from zero. The claimed differentiability follows by the chain and product rules. More explicitly, a spatial derivative through order \(s\) of a composite is a sum of bounded coefficient functions times products of derivatives of these arguments. At most one factor needs an \(L^2\) bound, since two factors with more than \(s/2\) derivatives cannot occur and \(s/2>d/2\). The same bounds for the differentiated formula, using one more derivative of the ambient coefficients and Taylor's formula, give Fréchet differentiability and continuity. For smooth ambient fields the map is smooth in \(u\) by the same reasoning at every derivative order.

At the background the normal to \(\tau=b+\epsilon v\), extended using the level sets of \(\tau-\epsilon v\), is \(\partial_\tau+\epsilon\operatorname{grad}_{h(\tau)}v+O(\epsilon^2)\). Taking divergence and shifting the evaluation time gives
\[
 D_uF(g,0)v=\Delta_{h(b)}v+\theta'(b)v.
\]
This is an isomorphism \(H^{s+2}\to H^s\). In the torus Fourier basis or round sphere harmonics the multipliers are \(-\lambda+\theta'(b)\), with \(\lambda\ge0\) the eigenvalues of \(-\Delta_{h(b)}\). Their absolute values are comparable to \(1+\lambda\), the two-derivative weight in the spectral Sobolev norm.

The Banach implicit function theorem gives small graphs converging to zero in \(H^{s+2}\). They are smooth for each smooth ambient metric. To see this without losing derivatives, use translations of the torus or the left action of unit quaternions on the round sphere. The translated metric depends smoothly on the group parameter with values in \(C^r\). The translated function solves the corresponding graph equation and stays in the uniqueness neighborhood by continuity of translations. The equation with group parameter and unknown graph is smooth to all orders since the particular ambient field is smooth. Its graph derivative remains invertible by openness. Hence the translated function depends smoothly on the group parameter in \(H^{s+2}\). Differentiation at the identity gives every iterated derivative along a spanning frame in \(H^{s+2}\), which proves smoothness. The induced metric, second form and normal derivative of the scalar involve at most two graph derivatives and one ambient derivative. They converge in \(C^m\). Sequential convergence proves the neighborhood assertion because the smooth topology on compact spatial data is metrizable.

For clarity, each resulting compact connected embedded spacelike slice is Cauchy in the connected MGHD. Take a smooth future timelike vector field rescaled to be complete (bound its speed in a complete auxiliary Riemannian metric). Its flow from the compact initial Cauchy surface provides product coordinates \((z,x)\in\mathbb R\times\Sigma\). Each flow line is inextendible, since a limit in the manifold would contradict a local flow box. Projection of the new slice to \(\Sigma\) is a local diffeomorphism by spacelikeness and is a finite covering by compactness and connectedness. The sheets are globally ordered by \(z\), so connectedness gives one sheet \(z=w(x)\). Every future directed inextendible causal curve crosses \(z=0\) from below. On its future tail \(z\to+\infty\), and on its past tail \(z\to-\infty\). Indeed repeated visits to a compact strip would accumulate and contradict strong causality, or give a curve endpoint if the curve eventually stayed in every neighborhood of an accumulation point. Since \(w\) is bounded there is a crossing. Every crossing is from below by spacelikeness and the timelike flow orientation, giving uniqueness.

Consequently the end development of 45.3 for data on such a graph embeds into the original MGHD. In detail, the original MGHD embeds into the MGHD of the graph by Theorem 16.6. The original initial slice in the latter is again compact connected embedded spacelike, hence Cauchy by the same argument. The latter MGHD thus embeds back as a development of the original data. This suffices to place the end inside the original MGHD. Its open product development across the graph exhausts the whole side toward \(t=0\). Otherwise a timelike curve from the graph to a missed point on that side would first exit this product through a boundary of the prohibited orientation, contradicting 45.1 in the smooth ambient MGHD. Here one can restrict the product to \(0<t<t_0+\epsilon\) and use \(t=t_0\) as the Cauchy surface for 45.1. The extra endpoint \(t=t_0+\epsilon\) lies in the opposite direction. \(\square\)

## 45.5. PROVED. Two-ended strong cosmic censorship on an open set of scalar data

On \(S^3\) let \(\gamma\) be the round metric of sectional curvature one. There is a relatively open neighborhood of
\[
 (h,k,\phi_0,\phi_1)=(\gamma,0,0,\sqrt6)
\]
in the **full smooth constraint space** for the \(3+1\) Einstein massless real scalar equations with zero cosmological constant, for which the MGHD has no extension as in 45.1 with locally integrable interior Christoffel symbols. Neither time direction is excluded from this claim. No symmetry, CMC condition or restriction to fixed spatial metric is imposed on perturbations. For example every sufficiently close smooth metric \(h\) occurs, since \((h,0,0,\sqrt{R(h)})\) solves the constraints and \(R(h)>0\) by continuity.

**Proof.** Use the smooth solution
\[
 g=-d\tau^2+a(\tau)^2\gamma,\qquad
 a(0)=1,\quad a'(0)=0,\quad a''=-2a^{-5},
 \qquad \phi(0)=0,\quad \phi'=\sqrt6\,a^{-3}.
\]
Multiplication of the scale equation by \(2a'\) gives \((a')^2=a^{-4}-1\). The scale is even by uniqueness and decreases to zero in finite positive time since \(\int_0^1 a^2(1-a^4)^{-1/2}\,da<\infty\). It also vanishes at the negative endpoint. The non-spatial Christoffel symbols that can be nonzero are \(\Gamma^\tau_{ij}=aa'\gamma_{ij}\), \(\Gamma^j_{i\tau}=(a'/a)\delta_i^j\) and their lower index swaps. Substitution with \(\operatorname{Ric}(\gamma)=2\gamma\) gives
\[
 \operatorname{Ric}_{\tau\tau}=-3a''/a=6a^{-6},\quad
 \operatorname{Ric}_{\tau i}=0,\quad
 \operatorname{Ric}_{ij}=(aa''+2(a')^2+2)\gamma_{ij}=0.
\]
The wave equation is \((a^3\phi')'=0\). Also \(\theta=3a'/a\) has derivative \(3(a''/a-(a'/a)^2)<0\).

At either end orient proper time **away** from that end, reversing the scalar velocity as needed. Write \(\epsilon=\pm1\) for the sign of this velocity. Choose a comparison slice of small scale \(a\). It has
\[
 t_0=\frac{a^3}{3\sqrt{1-a^4}},\qquad p_I=1/3,\qquad
 t_0\bar\phi_1=\frac{\epsilon\sqrt6}{3\sqrt{1-a^4}}.
\]
Take a fixed round orthonormal frame \(E_I\) from unit quaternion multiplication, with \(\bar e_I=a^{-1}E_I\). Its bracket coefficients in the rescaled frame are \(a^{-1}\) times fixed smooth functions. Since \(t_0^{1/3}/a\) stays bounded above and below, all the frame and bracket bounds in 45.2 follow. Choose \(\sigma_p=1/4\). The scalar satisfies
\[
 \frac{d\phi}{da}=\frac{\epsilon\sqrt6}{a\sqrt{1-a^4}},
 \qquad \phi=\epsilon\sqrt6\log a+C_\epsilon+O(a^4).
\]
As \(\log t_0=3\log a-\log 3+O(a^4)\), the combination \(\bar\phi_0-t_0\log(t_0)\bar\phi_1\) is bounded. All scalar quantities are constant spatially. This verifies every comparison bound uniformly. Both ends have \(q=1/3\).

First choose the two target slices close enough to their respective ends for 45.3. Then apply 45.4 on the intervening regular slab enlarged slightly at each end, with \(m=k_1+4\). Changing normal at the positive-time target changes the signs of both \(k\) and \(\phi_1\), preserving the constraints. This gives the required ends for all sufficiently close data on the original middle slice. Apply 45.1 in both directions. \(\square\)

## 45.6. PROVED. A vacuum application in ten spatial dimensions

On \(T^{10}\) consider vacuum data on the unit-time slice of
\[
 g=-d\tau^2+\sum_{i=1}^{10}\tau^{2p_i}(dx^i)^2,\qquad \tau>0,
\quad
 p_1=p_2=p_3=(1-\sqrt{21})/10,\qquad
 p_4=\cdots=p_{10}=(1+3\sqrt{21}/7)/10 .
\]
There is a relatively open neighborhood in the full smooth vacuum constraint space with no past boundary as in 45.1 for any extension with locally integrable interior connection. Reversing the data gives a future statement. This is a **one-sided** conclusion.

**Proof.** The sum of the exponents is 1. Their deviations from \(1/10\) have sum of squares \((3+9/7)21/100=9/10\), so the sum of squares is 1. Writing \(H_i=p_i/\tau\), the Christoffel symbols involving time are \(\Gamma^i_{\tau i}=H_i,\ \Gamma^\tau_{ii}=\tau^{2p_i}H_i\) and lower index swaps. Thus the only potentially nonzero Ricci components are \(-\sum_i(H_i'+H_i^2)\) in the time direction and \(\tau^{2p_i}(H_i'+H_i\sum_j H_j)\) in direction \(i\). Both vanish. The mean curvature is \(1/\tau\) with negative derivative. Put \(t_0=\tau\) at the comparison slice. All \(|p_i|<1/2\). The largest combination \(p_i+p_j-p_k\) is \((1+13\sqrt{21}/7)/10<0.99\), so take \(\sigma_p=0.01\). In the normalized coordinate frame \(\bar e_i=t_0^{-p_i}\partial_i\) the brackets vanish and the weighted frame and dual components are constant. Take the scalar and its derivative zero. The bounds of 45.2 hold. Choose a small fixed \(t_0\) by 45.3. Apply 45.4 at that time to perturbations of the unit-time slice with vanishing scalar data. The scalar remains zero by uniqueness for the homogeneous linear wave equation on the resulting smooth development. Equivalently, the vacuum development with scalar identically zero solves the coupled system and uniqueness identifies them. Hence 45.1 gives the assertion. \(\square\)

## 45.7. HEURISTIC. Scope and limits

The obstruction uses finite integrated acceleration of almost every vertical observer in a boundary chart. Continuity alone gives no such bound by this proof. For the closed scalar model the predicted obstruction is robust even when the limiting spatial exponents split. The examples do not address asymptotically flat black holes, density of the open set, or vacuum in three spatial dimensions. Section 46.5 obtains the continuous result by a separate volume comparison. The endpoint \(tB\approx1\) also requires caution. In flat compactified Milne times a flat torus the slice volume is proportional to \(t\) and one principal rate is \(1/t\), so (45.1) gives no contradiction.

**CITED.** Search record for this investigation: 36 keyword queries including arXiv, GitHub, Zenodo, Hexagon, Physics Commons and alphaXiv. The searches were not an exhaustive priority check. No novelty claim is made. The argument uses the frame estimates directly, so does not need a separate convergence theorem for repeated limiting eigenvalues.
