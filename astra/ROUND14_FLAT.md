# 144.0 Actual curvature jets vanish on the expanding part

**PROVED under cited inputs.** Suppose the hypotheses of 135 hold in the smoothly continued parameter charts of 141 covering a window where the pairing in 136 is positive. Then there is a set of **positive base measure** within the window where the graph has strictly positive expansion in the almost-everywhere second derivative sense, has no $C^2$ graph neighborhood, and
\[
                          \nabla^m R=0\quad(m=0,1,2,\ldots).
\]
These are full tensors. Moreover with just $C^{2r+5}$ parameter metric continuation for any integer $r\ge0$ one obtains simultaneous vanishing through order $r$. Thus even the condition that the full curvature tensor be nonzero at almost every boundary point of a $C^5$ parameter continuation excludes such a window. For the finite version take interior coordinates smooth and the same chart, frame and graph conditions as in 141.

## 144.1 The expanding set has positive measure

**CITED, opened.** Use the last assertion of Alexandrov's theorem as stated in [Figalli–Rifford, Mass Transportation on Sub-Riemannian Manifolds, Theorem A.5](https://arxiv.org/pdf/0803.2917#page=33). For a locally semiconcave function its gradient is differentiable almost everywhere on its differentiability set with the symmetric second derivative. Local semiconcavity follows here from the uniform upper supports of 141.3. Subtracting a sufficiently large multiple of squared coordinate distance gives local midpoint concavity by the second difference bound, hence concavity by continuity.

In the coordinates of 141.3 use the a.e. gradient and its derivative at these points to differentiate the graph tangent vectors and use ordinary first derivatives of the ambient metric. Call the resulting divergence of $J$ the ordinary divergence. It is the area density times expansion in adapted coordinates. Here is a pointwise verification. The graph tangent Gram matrix is $m$ and $\operatorname{adj}m=J J^t$ by 136. At a point change base coordinates linearly so the first tangent is future null and the two spatial tangents are orthonormal and perpendicular to it. Then $J=(1,0,0)$ there. Differentiate the cofactor identities to get
\[
           \partial_1 J^1=\tfrac12\partial_1(m_{22}+m_{33}),\qquad
           \partial_A J^A=-\partial_A m_{1A}\quad(A=2,3\text{ separately}).
\]
The divergence is consequently $\sum_A g(\nabla_A(J^i X_i),X_A)$ there, where $X_i$ are the graph tangents. Indeed the terms differentiating $J^A$ give exactly the second terms and $\nabla_A X_1=\nabla_1 X_A$ gives the first. The first-order identities hold by differentiating on the full-measure differentiability set. In particular positive ordinary divergence implies a nonzero screen component of $\nabla_X l$ for some screen tangent $X$, for any smooth normalization of the generator as a function of the point and graph gradient. Rescaling the generator only multiplies this projection by the positive rescaling factor.

Ordinary divergence must be positive on a set of positive measure. Otherwise in each box use exactly the mollification of 141.3. At almost every point the divergences of $A\,df_\epsilon+B$ tend to ordinary divergence. Indeed in convolution of $df$ against the differentiated kernel its constant term drops out, the first order polynomial gives the derivative, and the remainder $o(\epsilon)$ almost everywhere on the kernel ball costs $O(1/\epsilon)$ in kernel norm. All other factors converge by the same differentiability. Since the divergences are uniformly bounded above, Fatou applied to their differences from that upper bound gives nonpositive distributional divergence. As in 141.3 this contradicts the positive window test. By 141.2 the expanding points lie outside all $C^2$ graph patches.

## 144.2 Differentiating the vanished components

Let $E$ be the positive-measure set just obtained, working locally in one box. Along the graph at differentiability points take a null frame with first vector $l$ in the generator direction, depending smoothly on position and slope. This can be done on small direction patches by fixing a normalization and completing a basis orthogonally, using countably many patches. At points of $E$ the frame is differentiable relative to the set by 144.1. A component function zero on a measurable subset of $E$ has zero differential there almost everywhere on that subset whenever differentiable in this relative expansion sense. Indeed on almost every coordinate line the isolated points of the subset are countable, so at almost every point of it one has approaching points in each coordinate direction by Fubini. Equivalently use density points and sequences approaching each coordinate direction in arbitrarily narrow cones. This justifies the following differentiations after discarding null sets, including at successive induction stages. The sets can be taken measurable by expressing derivative limits through the measurable almost everywhere gradient and its mollifications.

By 143 all components of weight $\ge0$ vanish at these points. Under the finite regularity hypothesis this holds through jet order $2r+2$. Indeed the equations of 143.1 for those orders are $C^1$ and the implicit direction field is $C^1$, enough in 142.2 to obtain a $C^2$ graph by the same argument. All preceding support and sign arguments need at most the stated regularity.

Suppose by induction that all components of weight greater than $-d$ vanish on the surviving set for all jet orders through $M$, starting with $d=1$ and $M=2r+2$ in the finite case. For $m\le M-1$ differentiate the zero components of $\nabla^m R$ of weight $1-d$ in a screen direction $X$ with nonzero projection of $\nabla_X l$ to the screen. The derivative acting on the tensor gives a component of $\nabla^{m+1} R$ of weight $1-d$, hence zero. In the terms acting on the moving frame, a change preserving or increasing the input weight also gives zero. The weight-lowering part of the frame derivative is exactly $|v|P$ of 143.1 with $v$ the nonzero screen projection and $e_1=v/|v|$ at the point. In fact $l$ changes by $v$ modulo $l$, each $e_i$ changes by $\langle v,e_i\rangle n$ modulo the screen and $l$ by differentiation of orthogonality, and $n$ has no lower-weight change. This computation uses the covariant derivative of the frame along the graph and is independent of the screen basis chosen at the point.

Write $T$ for the part of weight $-d$ of the tensor of order $m$. We have proved $\mathcal P T=0$, since the only potentially nonzero evaluations are on lists of weight $1-d$. With the auxiliary Euclidean inner product of 143 one has
\[
       \|\mathcal Q T\|^2=\langle T,[\mathcal P,\mathcal Q]T\rangle
                           =-d\|T\|^2 .
\]
For clarity, the commutator acts on a covariant slot by inserting $QP-PQ$, taking $l$ to $l$, $n$ to $-n$, and annihilating the screen. Hence $T=0$. This proves the induction step decreasing $M$ by one.

The lowest possible weight in $\nabla^m R$ is $-m-2$ by antisymmetry of each curvature pair. After $r+2$ steps the surviving orders include every $m\le r$ and no component can remain there. For a smooth continuation intersect the full-measure conclusions within $E$ for countably many $r$. This proves the tensor assertion.

**HEURISTIC limit.** Flatness of all jets at many boundary points does not imply interior flatness by a Taylor argument for smooth data. In particular the dense full-rank conclusion in 123 alone does not preclude it.
