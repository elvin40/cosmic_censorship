# 128.0 The terminal area current of infinite pasts

**PROVED under stated inputs.** Use any smooth vacuum development of [77](ROUND8_SETUP.md) and every first timelike exit in a locally Lipschitz metric extension with locally $C^{1,1}$ charts and embedding. Orient toward the exit. Use a first missing graph $t=f(x)$ as in [108](ROUND11_FRONTS.md), in a relatively compact chart with $t$ temporal and $\partial_t$ future timelike. Its regular subgraph under consideration is in $I^+(\Sigma)$, where $\Sigma$ is the initial Cauchy surface. Shrink so time separation $\tau=d(\Sigma,\cdot)$ is bounded away from zero there. Put
\[
 \lambda(x)=\lim_{t\uparrow f(x)}\tau(t,x),\qquad E=\{x:\lambda(x)=+\infty\},
 \qquad F=t-f(x),\qquad
 J^i=-\sqrt{|\det g|}\,g^{i\alpha}\partial_\alpha F\big|_{t=f(x)} .
\]
Use spatial base coordinates $i=1,2,3$. Almost everywhere the vector density is the spatial representation of a future null tangent density on the graph. The following inequality holds on the base of every such chart, without smoothness of the graph:
\[
                  \operatorname{div}_x({\bf1}_E J)\le 0.          \tag{128.1}
\]
In particular, wherever the graph admits smooth coordinates $(s,y^1,y^2)$ by future null generators as specified below, infinite terminal time separation is constant as a yes/no condition along almost every generator. Along those generators on which it is infinite, the area density is nonincreasing. By 98.1 this is equivalently a restriction on the set of vertical approaches of infinite past four-volume above the initial slice. The result does not assume a common data open or a uniform bound on how quickly any time separation diverges.

There is a second conclusion for smooth patches with uniformly positive expansion. Take nested nonempty relatively compact base opens $U_0\Subset U_1$ in one generator chart of that kind. For any fixed $a>0$ put
\[
 m_T(U)=\int_U \exp(a\min(\lambda,T))\,d^3x.
\]
If $m_T(U_0)$ diverges as $T\to\infty$, then
\[
                         m_T(U_1)/m_T(U_0)\to\infty .              \tag{128.2}
\]
This also detects some concentrations on sets of zero area. The growth restriction compares **integrals on a chart**, not maxima on a single approach.

## 128.1 An inequality up to the missing graph

Use nonnegative $C^2$ test functions $\varphi$ compactly supported inside the extension chart, allowing nonzero values on the graph. Integrals below use only the regular subgraph $D$. Use either $b(u)=u$ or $b(u)=\exp(au)$, and write $b_T(u)=b(\min(u,T))$. For $\tau<T$, let $N$ denote the final tangent of a maximizing normal from $\Sigma$. We will use
\[
 \int_D {\bf1}_{\tau<T} b'(\tau) N\varphi\,d\mu_g
       \ \ge\
 -\int_D {\bf1}_{\tau<T}\big[b''(\tau)+3b'(\tau)/\tau\big]\varphi\,d\mu_g .
                                                               \tag{128.3}
\]
In this expression $N\varphi$ means the directional derivative. The subgraph test extended by zero elsewhere **in the original spacetime** is locally $C^1$. Indeed artificial sides have a margin, while no sequence approaching the missing graph can converge to an original point by Hausdorffness of the extension.

Here is the justification including cut and escape terms. **CITED, opened in earlier rounds.** [Graf, Corollary 2.15](https://arxiv.org/pdf/1910.13915) gives maximizing normals as used in [91.1](ROUND9_EARLIEST.md). The time separation is locally Lipschitz, and $d\tau=-g(N,\cdot)$ almost everywhere by the support argument there. One can see the almost everywhere identity just by taking derivatives along each coordinate line, using ordinary Lipschitz differentiability in one dimension and Fubini. At such points the tangent is unique since every support gives all the same coordinate derivatives. Bounded chart cones give $|N|_{\rm coord}\le C\partial_t\tau$. Consequently $b_T(\tau)$ has integrable first derivatives on the subgraph over compact base boxes, by vertical integration of its nonnegative time derivative. The set $\tau=T$ is null for volume by strict vertical increase. In particular the left side of (128.3) is absolutely integrable.

Use normal coordinates $(q,u)$ from $\Sigma$ until the supremum of times on each ray where defined and maximizing. This is a measurable interval assignment, since existence is open by ODE persistence, the equality $\tau=u$ is closed on the regular domain, and all earlier times then maximize as well. The set of included last times has parameter measure zero by Fubini and has image of volume zero by a countable smooth exhaustion. Interior segments are free of focal points and disjoint by the index and corner arguments of [98.1–2](ROUND10_VOLUME.md). The normal volume Jacobian $A(q,u)$ is positive there and $A^{1/3}$ is concave by the vacuum trace equation of 98.2 with $A(q,0)=1$. Thus $\partial_u A\le3A/u$ by the tangent-line inequality. Integrate in these coordinates up to the lesser of $T$ and the supremum time, using the change of variables of 98.1. Along any such ray integrate $b'(u)A\,\partial_u\varphi$ by parts on interior subintervals starting before the support. The final boundary term is nonnegative even for a ray escaping at a finite time. Drop it before taking the endpoint limit. The integrated negative error is bounded below by the right side of (128.3) on that ray. Absolute integrability on almost all rays for the left side and integrability of the displayed bound for fixed $T$ justify passage to the limit and integration over $\Sigma$. This proves (128.3).

## 128.2 A finite trace formula

Write $\psi(x)=\varphi(f(x),x)$. The graph is null almost everywhere. Indeed at differentiability points its tangent hyperplane has no timelike vector by achronality, and contains a null direction from a past generator by 83 and 108.2. Equivalently one may use the upper support in 108.2 at every point and differentiability of the Lipschitz graph almost everywhere (or equality of its coordinate line derivatives to the upper support derivatives almost everywhere). Hence $-g^{-1}dF$ is future null tangent. In particular differentiation of $\varphi$ along it agrees with tangential differentiation of $\psi$.

The left side of (128.3) equals
\[
 \int_D b_T(\tau)\Box_g\varphi\,d\mu_g
                   +\int b_T(\lambda) J^i\partial_i\psi\,d^3x .      \tag{128.4}
\]
Indeed it is $-\int_D g^{-1}(d(b_T(\tau)),d\varphi)d\mu_g$. Integrate once by parts in coordinates on $t<f(x)-\delta$. The coefficients $\sqrt{|\det g|}g^{\alpha\beta}$ are Lipschitz, so ordinary line integration gives the boundary co-normal $(1,-\partial_x f)$ with spatial coordinate measure. For the spatial derivatives this follows by differentiating the integral up to $f(x)-\delta$ on coordinate lines. Pass to zero $\delta$ by bounded convergence on the boundary using the vertical trace, boundedness of $\Box_g\varphi$ almost everywhere, and the integrability just proved in the bulk. This gives the claimed plus sign with the future density. No regularity of $\lambda$ beyond its vertical definition is required.

For $b(u)=u$ divide by $T$. The error integral in (128.3) divided by $T$ tends to zero since $\tau$ has a positive lower bound. The bulk term in (128.4) divided by $T$ tends to zero by dominated convergence, as $\tau$ is finite throughout the interior. The boundary term converges to $\int_E J^i\partial_i\psi\,d^3x$. Every nonnegative compactly supported smooth base function is available by a time cutoff equal to one around the relevant graph points. This gives (128.1).


## 128.3 Smooth patches and the area law

Here a generator chart means a $C^2$ change of base coordinates $x=x(s,y^1,y^2)$ with $C^2$ graph in this region, whose $s$-lines on the graph are future null generators and the $y$-sections spacelike. No differentiability of the metric outside the Lipschitz class is needed. Write $A(s,y)>0$ for the square root of the determinant of the induced two-metric. The integral of $J^i\partial_i\psi\,d^3x$ in these coordinates becomes
\[
                     \int A\,\partial_s\psi\,ds\,d^2y .
\]
In fact use coordinates $(F,s,y)$ off the graph by retaining $x=x(s,y)$. On the graph $g_{ss}=g_{sA}=0$ for the two section slots $A$ and $g_{Fs}<0$, since $\partial_F=\partial_t$ is future timelike. Thus $\sqrt{|\det g|}=|g_{Fs}|A$, $g^{sF}=1/g_{Fs}$, $g^{FF}=g^{AF}=0$. This proves the formula including the density transformation. It follows that $\partial_s(A{\bf1}_E)\le0$ distributionally.

For almost every $y$ the corresponding one-dimensional inequality holds. Test against products with a countable $C^1$-dense set of nonnegative compactly supported time tests on an interval exhaustion, then arbitrary nonnegative smooth $y$ tests. Passage from smooth to $C^1$ tests follows by convolution. The one-dimensional inequality makes $A{\bf1}_E$ equal almost everywhere to a nonincreasing function, by convolution on smaller intervals and passage at Lebesgue points. On the other hand $\lambda$ is nondecreasing on **every** generator by part 3 of 108.0. Since $A$ is positive continuous, an interior switch of $\mathbf{1}_E$ from zero to one is impossible on the good generators. This proves the assertion, including nonincrease of $A$ by continuity where $\lambda$ is infinite.

For (128.2) suppose $\partial_s A\ge c>0$ almost everywhere on the compact region used, equivalently a uniform positive lower bound on expansion $\partial_s\log A$ there up to a change of constant. Choose a nonnegative $C^2$ base cutoff equal to one over $\overline U_0$ and supported in $U_1$. Realize it as $\psi$ using a time cutoff. For $b(u)=\exp(au)$ one has
\[
         \int b_T(\lambda) A\,\partial_s\psi\,ds\,d^2y
                         \le -c'\, m_T(U_0),
\]
because $b_T(\lambda)$ is nonnegative nondecreasing along each generator, and the coordinate Jacobians are bounded above and away from zero on the compact support. Integration by parts is justified by one-dimensional monotone smoothing or the Stieltjes product rule with the Lipschitz function $A$. The absolute bulk term in (128.4) and error in (128.3) are together bounded by
\[
                C\int_{D,\ x\in U_1} b_T(\tau)\,dt\,d^3x .
\]
Combining gives $m_T(U_0)\le C_1\int_{D,\ x\in U_1} b_T(\tau)\,dt\,d^3x$. For any small $h>0$ the part below $f-h$ is bounded independently of $T$ by compact regularity after restricting to the fixed time support. The remaining part is bounded by $h m_T(U_1)$ by vertical monotonicity. Thus $m_T(U_0)\le C_h+C_1 h m_T(U_1)$ for every sufficiently small $h$, which proves (128.2).

## 128.4 What the limiting object does not rule out

**HEURISTIC.** For an S2 failure the remote branch of [111](ROUND11_REMOTE.md) supplies residual divergence in the base, but this need not give positive measure. Even on a Euclidean base one may cover a countable dense set by open balls of total volume below $2^{-j}$ for each $j$. The intersection of those dense open unions is residual and null. One can take a product with generator intervals, retaining monotonicity along each generator. Hence (128.1) could be vacuous. Even a nonzero current on a constant-area null sheet can have zero divergence. In a local flat null plane model one can take $E$ to be the whole sheet for this **formal** test. No realization by time separation of an actual maximal development is claimed. The higher moment test (128.2) rules out bounded ratios on expanding patches, but gives no contradiction at constant area or for divergent ratios. Finally, on the finite-separation branch the normalized current is zero.

**CONJECTURE.** To obtain a contradiction on the remote branch by this method, it would suffice to force a positive-expansion generator box with some fixed exponential moment diverging locally and having bounded mass ratios along a sequence as in (128.2). I have no argument forcing either condition. The topology of the residual set alone supplies neither. I give this route under 2% for eliminating the remote branch in another round.

**HEURISTIC search record.** 24 query strings in four six-site groups. The topics were low-regularity vacuum horizon focusing, area monotonicity, wave inequalities for time separation, and comparison through the cut locus. Each used arXiv, GitHub, Zenodo, Hexagon, Physics Commons and alphaXiv site restrictions. No priority claim.
