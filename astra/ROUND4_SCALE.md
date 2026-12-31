# 45.8. PROVED. Uniform normal charts at the collapse scale

This supplements the two scalar ends of §45.5 of ROUND4_VOLUME.md. Shrink the target times \(t_0\) and the data neighborhood there as needed. All constants below are independent of the perturbed solution in that neighborhood and of \(P\) in either end with \(T=t(P)\) sufficiently small.

Put \(G=T^{-2}g\), a constant rescaling at the chosen point. Use the \(G\)-orthonormal frame at \(P\) obtained by multiplying the physical frame in §45.2 by \(T\), with timelike vector either choice of slice normal. The exponential map based at \(P\) in this frame gives a diffeomorphism of a Euclidean ball of **fixed positive radius** onto its image, with a slightly larger closed ball mapped into a compact subset of the development. In these coordinates
\[
 G(0)=\eta,\qquad \partial G(0)=0,\qquad
 \|G\|_{C^5}+\|G^{-1}\|_{C^5}\le C,\qquad T/2<t<2T .
\]
By decreasing the radius, \(G\) is as close to Minkowski as desired in \(C^0\). Throughout the ball, with \(V^0\) the coordinate time component,
\[
 \operatorname{Ric}_{G}(V,V)\ge c(V^0)^2 \quad\text{for every causal }V,\qquad
 R_G\le -c
 \tag{45.3}
\]
for a fixed \(c>0\). In physical variables \(R_G=T^2R_g\) and \(\operatorname{Ric}_G=\operatorname{Ric}_g\) as covariant tensors. Equivalently at the center \(T^2\operatorname{Ric}_g(W,W)\ge c(W^{\hat0})^2\) in the physical orthonormal frame.

## 45.8.1. CITED. Additional bounds used in the proof

Use the same opened paper of Oude Groeniger, Petersen and Ringström as in §45.2, Proposition 70 equations (42)–(43), Definition 82 equation (99), Definition 87 equations (100)–(104) and Theorem 90 equation (108). In notation of that section \(e_0=n^{-1}\partial_t\), \(e_I=e_I^i\partial_i\) and \(\omega^I\) are the spatial frame and coframe, and \(\bar\phi_1\) is the scalar normal derivative for the comparison data. Write \(I_3\) for the identity matrix. All \(C^j_x\) norms here use a fixed finite system of reference charts on the sphere and spatial derivatives alone. Equivalence with the reference frame norms follows by expanding each coordinate derivative in the reference frame on relatively compact subcharts, and conversely. With \(k_0\ge 10\) one has on \(0<t\le t_0\)
\[
\begin{split}
 &\|t k-I_3/3\|_{C^{10}_x}
 +\|t e_0\phi-t_0\bar\phi_1\|_{C^{10}_x}
 \le C t_0^\sigma,\\
 &\|t e_I\phi\|_{C^{10}_x}\le C t_0^\sigma t^{2\sigma},
 \qquad \|n-1\|_{C^{10}_x}\le C t_0^\sigma t^\sigma,\\
 &\partial_t e_I=-n k_{IJ}e_J,\qquad
 \partial_t\omega^I=n k_{IJ}\omega^J .
\end{split} \tag{45.4}
\]
Here \(k\) denotes the matrix of frame components. The comparison scalar in (99) is spatially constant. Thus the spatial scalar derivative term in (102d) controls the actual derivative.

## 45.8.2. PROVED. First coordinates and curvature bounds

Fix \(\delta=1/30\). In any of these spatial charts the frame and its inverse satisfy
\[
 \|e(t)\|_{C^{10}_x}\le C t^{-1/3-\delta},\qquad
 \|\omega(t)\|_{C^{10}_x}\le C t^{1/3-\delta}.
 \tag{45.5}
\]
Indeed the equations for \(t^{1/3}e\) and \(t^{-1/3}\omega\) in log time have matrix coefficients bounded by \(C t_0^\sigma\) in \(C^{10}_x\), by cancellation of \(I_3/3\). Apply the product rule, integrate the norm inequality backward from \(t_0\) and use Gronwall with \(C t_0^\sigma<\delta\). Norms at fixed \(t_0\) are uniformly bounded by the choice in §45.3.

Choose a chart whose larger domain has uniformly positive coordinate margin around \(x_P\). Use provisional coordinates
\[
 u=(t-T)/T,\qquad x^i=x_P^i+T e_I^i(P)\xi^I .
\]
They are defined for \(|u|\le1/2,\ |\xi|\le1\) when \(T\) is small since \(T\|e(P)\|\le CT^{2/3-\delta}\). The coframe matrix for \(G\) in space is \(W^I{}_J=\omega^I_i(t,x)e_J^i(P)\). It equals identity at the origin. Every derivative of positive order \(j\le10\) in \(\xi\) is bounded by
\[
 C T^{-2\delta+j(2/3-\delta)}
\]
by (45.5). At \(u=0\) this gives uniform bounds for \(W,W^{-1}\) on a fixed small ball. They persist for \(|u|\le1/2\) by \(\partial_u W=TnkW\) and its inverse equation, with uniformly bounded coefficients. Spatial derivatives of the inverse are bounded by differentiating \(W^{-1}W=I_3\).

Thus \(G=-n^2du^2+|W\,d\xi|^2\) has bounded spatial derivatives through order ten, and so do its inverse and the rescaled frame \(\mathcal E_a=T e_a\). Connection coefficients in that orthonormal frame are bounded with nine spatial derivatives. For spatial indices use the spatial metric and \(Tk_{IJ}\). For timelike differentiation use Fermi propagation \(\nabla_{\mathcal E_0}\mathcal E_I=(\mathcal E_I\log n)\mathcal E_0\) from Proposition 70 and metric compatibility. This avoids any time derivative of the lapse.

Set \(F=d\phi\). All frame components of \(F\) have bounded spatial derivatives through order ten by (45.4). Purely spatial components of \(\operatorname{Riem}_G\) are bounded with eight spatial derivatives by Gauss, since they involve the spatial curvature and products of \(Tk\). Components with one time index are bounded to the same order by Codazzi, since they involve first spatial covariant derivatives of \(Tk\). Those with two time indices follow by taking the spatial Ricci components \(\operatorname{Ric}_{G,IJ}=F_I F_J\) and subtracting the spatial contraction, which leaves the time contraction. All other components follow by antisymmetry.

In fact all frame components of spacetime covariant derivatives through order six of \(\operatorname{Riem}_G\) and \(F\) are bounded. For \(F\) use \(\nabla_0 F_I=\nabla_I F_0\) and \(\nabla_0 F_0=\sum_I\nabla_I F_I\). For curvature with purely spatial first antisymmetric pair use the differential Bianchi identity in indices \(0,I,J\) to replace a time derivative by spatial ones. For one time index use pair interchange to put it in the second pair. For two time indices differentiate the Ricci contraction just used. These are component equations for covariant derivatives, since the metric is parallel.

For detail on iteration, at order \(j\) retain \(8-j\) spatial coordinate derivatives of all components. If the outer derivative index is spatial, take one spatial derivative of the order \(j-1\) components and add bounded frame connection terms. For an outer time derivative commute it past the other \(j-1\) indices by the Ricci identity. Each interchange adds contractions of curvature derivatives of order at most \(j-2\) with derivatives of the tensor of order at most \(j-2\), by Leibniz. In the innermost time slot apply the differentiated tensor equations above with the other \(j-1\) indices as spectators. The new spatial derivative slot can be moved to the outside by the same commutations. In the differentiated Ricci equation terms of order \(j\) on \(F\) are already controlled by doing \(F\) first. These identities hold before evaluating in a frame, so they never differentiate connection coefficients in time.

Finally \(|F_0|\ge c_1>0\) in this rescaled frame by (45.4), \(T/t\in[2/3,2]\), and \(|t_0\bar\phi_1|\to\sqrt6/3\). The spatial components have Euclidean norm at most \(c_1/2\) upon shrinking \(t_0\). Thus \(R_G=-F_0^2+\sum F_I^2\le-3c_1^2/4\), and \(|F(V)|\ge c_1|V^{\hat0}|/2\) on causal vectors in this frame.

## 45.8.3. PROVED. Passing to normal coordinates

Take the increasing-time normal first. Write \(\gamma(s,v)=\exp_P(sv)\) in provisional coordinates, with \(v\) specified in the initial orthonormal frame, \(0\le s\le1\), \(|v|\le r\) Euclidean. The velocity components \(w\) in the moving frame satisfy \(|w'|\le C |w|^2\) by the connection bound. Hence \(|w|\le 2r\) for sufficiently small \(r\). The coordinate speeds are bounded by \(Cr\). The geodesic ODE therefore exists on the stated interval, since its position and velocity remain inside a compact subset of the provisional chart and tangent space for each fixed solution and center. A parallel frame along the geodesic starting at the initial frame has matrix \(I+O(r)\) in the moving frame by the linear transport equation. These estimates are uniform.

Write \(J_a=\partial_{v^a}\gamma\) in this parallel frame. The Jacobi equation has coefficients bounded by \(Cr^2\) by the curvature bound and constant parallel-frame velocity \(v\). Its initial value is zero and initial derivative the \(a\)-th basis vector. Twice integrating gives \(J_a(s)=s\,\mathbf e_a+O(r^2)\), by first bounding the supremum by \(1+Cr^2\sup|J_a|\). In provisional coordinates the moving frame differs from identity by \(O(r)+O(t_0^\sigma)\) along these curves, by the spatial and \(u\) derivative bounds on \(W\) and the pointwise lapse bound. Hence the endpoint map in provisional coordinates has derivative within \(1/2\) of identity in operator norm after taking \(t_0,r\) small. Integration along straight segments in the velocity ball proves injectivity and a uniform lower bound on distances in those coordinates. The inverse function theorem gives a normal chart. Halve its radius to ensure the closure and enlargement assertions.

For completeness, uniform control of the metric through five derivatives follows by parameter differentiation of the Jacobi equation. Write \(P_b\) for the parallel frame and \(B_{ab}\) for \(\nabla_{\partial_{v^a}}P_b\) in that frame. Commutation with parallel transport gives \(\partial_s B_{ab}=\operatorname{Riem}_G(\dot\gamma,J_a)P_b\) in parallel components, up to the curvature sign convention, and \(B_{ab}(0)=0\). For \(Q_j\) the components of \(\nabla^j\operatorname{Riem}_G\) in the parallel frame, \(\partial_{v^a} Q_j\) consists of \(Q_{j+1}\) evaluated with \(J_a\) in the new slot and terms replacing one frame argument of \(Q_j\) by \(B_{ab}\). These formulas follow by differentiating each frame evaluation. At order zero \(J,\partial_s J,B,Q_j\) are bounded for \(j\le6\). If all parameter derivatives of orders \(i<m\) are bounded with \(j+i\le6\), the last formula controls order \(m\) on \(Q_j\) for \(j+m\le6\). The differentiated Jacobi equation for order \(m\) on \(J\) is then a bounded linear ODE with bounded forcing, since derivatives also falling on \(v\) are bounded. Its initial data are zero for \(m>0\). Gronwall bounds these derivatives and their \(s\)-derivatives. Integrating the differentiated equation for \(B\) completes the induction. At \(s=1\) the metric coefficients are the Minkowski inner products of the \(J_a\). This proves the asserted bounds and, by uniform nondegeneracy, the inverse bounds. The error \(O(|v|^2)\) in the Jacobi estimate gives vanishing first derivatives at zero.

On causal vectors in normal coordinates \(|V|\le C|V^0|\) by closeness to Minkowski. The differential in moving frame components is \(I+O(r)\) by parallel transport and Jacobi, so \(|V^{\hat0}|\ge |V^0|/2\) for small \(r\). Equation (45.3) follows from §45.8.2 and \(\operatorname{Ric}=F\otimes F\). Reversing the initial timelike vector reflects just the first normal coordinate and preserves all conclusions. \(\square\)

**HEURISTIC.** These bounds apply to small fixed normal balls in rescaled units. Lorentz boosts of unbounded rapidity need separate control. No uniform estimate in an arbitrary extension chart is asserted.
