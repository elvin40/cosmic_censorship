# 92.0 Actual perturbations on closed slices

**PROVED under cited inputs.** Use the full closed smooth vacuum constraint space of 77. Write $\Phi$ for the vacuum momentum and Hamiltonian constraints in that order, with any fixed conventional constant factors. A Killing initial datum (KID) is a pair in the kernel of the formal adjoint of $P=D\Phi$. At each datum $d$ with zero KID kernel, **every smooth linearized constraint direction** $v$ integrates to an actual smooth constraint curve $d(t)$ with
\[
 d(0)=d,\quad d'(0)=v,\quad
 d''(0)=-A(PA)^{-1} D^2\Phi_d[v,v] .
\]
Here $A$ can be chosen as the smooth adjoint at $d$ in the conventions below. A finite order version gives the smoothing needed in 93. This supplies genuine nonlinear input to 88–89. No KID-free assumption is made on the initial slice in the generic result of 93.

## 92.1 The right inverse and regularity

**CITED, opened.** Chruściel–Delay, [Manifold structures for sets of solutions of the general relativistic constraint equations](https://arxiv.org/pdf/gr-qc/0309001), Theorem 6.1 and the isomorphism step in the proof of Theorem 5.2, p. 16, using Theorem 2.2 there. On compact manifolds all weights are one. Use their ordering of the second form and metric and their constraint normalization. At a sufficiently regular KID-free pair the composition of $P$ with its adjoint is an isomorphism
\[
            H^3\times H^4\longrightarrow H^1\times L^2
\]
on shift and lapse variables. It remains so when replacing the adjoint coefficients by ones from a sufficiently close smooth reference. The adjoint maps into $H^2\times H^2$. The argument below uses this low order isomorphism only. At the high finite regularities used below a weak adjoint kernel element in the shift and lapse spaces $H^1\times H^2$ is classical. Indeed (2.3) gives the symmetrized shift gradient from the lapse by tracing the first equation. Differentiating and taking two cyclic permutations minus the third, commuting derivatives, expresses the full shift Hessian in terms of the pair and first derivatives. Tracing and substituting in the second equation does the same for the lapse Hessian. Iteration of these identities in local coordinates and Sobolev embedding give classical regularity.

Let $A$ be the adjoint taken at a smooth reference as just described. Smooth approximation for this choice is in a finite coefficient norm by chart convolution. For a smooth datum we may use the datum itself. Use $\mathcal E=H^3\times H^4$ for the unknown pair and $\mathcal D=H^2\times H^2$ for the tensor data. Solve
\[
                          \Phi(e+A u)=0
\]
by the implicit function theorem about $(d,0)$ with $e$ in $\mathcal D$. The map is smooth into $H^1\times L^2$ by the coordinate constraint formulas. Indeed in dimension three $H^2$ is an algebra, first derivatives lie in $L^4$, multiplication by $H^2$ preserves $H^1$ and $L^2$, and inversion near a fixed positive metric is smooth by the local inverse series. These give all product estimates including those with a highest second derivative in $L^2$. The solution depends smoothly also on small changes of the coefficients of $A$ in $C^2$, since their multiplication defines bounded operators into $\mathcal D$ from the indicated orders. Denote it by $u(e,A)$.

Here are details of the smoothness upgrade. For a smooth family of small diffeomorphisms $\varphi_s$ obtained by composing finitely many flows of smooth fields, put $A_s=\varphi_s^* A (\varphi_s^{-1})^*$ on the corresponding bundles. It has smooth coefficients depending smoothly on $s$ in $C^2$. Naturality and uniqueness in the implicit function theorem give
\[
             \varphi_s^* u(e,A)=u(\varphi_s^*e,A_s)
\]
for small parameters, using continuity of Sobolev pullback by these smooth flows (first for smooth sections by the chain rule and then by density and uniform operator bounds). If $e$ is smooth the right hand side is smooth in $s$ into $\mathcal E$. Differentiating weakly at zero recovers all ordered Lie derivatives on the left by testing against smooth densities. Localize vector fields agreeing with coordinate directions on smaller charts. This gives all derivatives in $\mathcal E$ there, hence smoothness. For a smooth curve of seeds the same argument gives joint spatial and parameter smoothness by mixed derivatives, using Sobolev embedding on finitely many charts. For a seed of class $H^{m+2}$ the argument through $m$ derivatives gives continuity of the solution in $H^{m+3}\times H^{m+4}$ with respect to such seeds in the original implicit function neighborhood. Indeed each derivative is obtained by differentiating the right side a finite number of times at zero, continuously in the corresponding orbit derivatives of the seed. Applying $A$ gives continuity of the corrected data in $H^{m+2}$.

Take $e(t)=d+tv$. The first implicit derivative of $u$ vanishes because $Pv=0$. Differentiating again gives the displayed formula. On any interval inside the implicit function domain where $\|(D\Phi_{d(t)}A)^{-1}\|\le C$ and $\|D^2\Phi_{d(t)}\|\le B$ in these Sobolev spaces,
\[
 \|d''(t)\|_{\mathcal D}\le \|A\| C B\|d'(t)\|_{\mathcal D}^2.
\]
These constants are finite on a sufficiently small closed interval by continuity. If $c=\|A\|CB$, integration gives $\|d'(t)\|\le 2\|v\|$ for $c|t|\|v\|\le1/2$ there (integrate the scalar quadratic inequality). Hence the data remainder is at most $2c t^2\|v\|^2$. For any fixed higher order the differentiated pullback identities give a finite second derivative bound on a compact subinterval as well. Evolution to a finite experiment is handled by 88.

## 92.2 Smoothing finite differentiability approximants

**PROVED subject to the same inputs.** If $d$ is a KID-free vacuum pair of sufficiently high finite Hölder order, take it as the implicit base with the smooth reference in 92.1. Approximate $d$ by smooth seeds in $H^{m+2}$ within its available regularity. The corrected results are smooth and converge to $d$ there because $u(d,A)=0$. Choosing $m$ sufficiently large gives convergence through any prescribed finite lower $C^l$ order by Sobolev embedding. They stay KID-free by invertibility of $D\Phi A$ on the low spaces, since a smooth element of the adjoint kernel would annihilate its whole range. This uses no density of smooth functions in the top Hölder norm.
