# 20.0 Smooth exterior perturbations into the interior of the WCC set

**PROVED.** This argument uses the local AC inputs of 20.2 and the direct global reduction in Section 18. The conclusions are relative to the AC development and completeness conventions there.

## 20.1 Statement

Take four-dimensional spherical $\mathrm{Ric}=2d\phi\otimes d\phi$, $\Box_g\phi=0$ with real scalar and zero cosmological constant. Work on a complete outgoing initial cone $u=0$, $r=v/2$, $0\le v<\infty$ with regular center $u=v$. Fix the scalar value $c$ at the vertex. Give
\[
 f(v)=r\phi_v(0,v),\qquad
 \phi(0,v)=c+2\int_0^v f(s)\,\frac{ds}{s}.
\]
Let $X$ be the Banach space of real locally absolutely continuous functions on the closed half-line with $f(0)=0$ and finite norm
\[
       \|f\|_X=\|f'\|_1+\|f/v\|_1+\|f\|_2.
\]
Optionally intersect with any finite or countable family of $W^{1/p,p}(0,\infty)$ for $1<p<\infty$, with the joint topology. The fractional seminorm to the power $p$ is the double integral of $|f(v)-f(w)|^p/|v-w|^2$. Optionally fix the scalar limit at infinity, a closed affine constraint. Call the chosen data space $Y$. These are complete metrizable spaces. Indeed derivative convergence in $L^1$ gives uniform convergence by anchoring at zero, hence identification of all other norm limits, including the fractional difference quotients, by almost everywhere subsequences. For countably many norms take the sum of their distances truncated at one with positive summable weights.

Let $E\subset Y$ be the data with incomplete future null infinity in the characteristic AC theory of 20.2.

**Theorem 20.** The closure of $E$ in $Y$ has empty interior. Thus $Y\setminus\overline E$ is open dense and satisfies WCC. More precisely, for each $f\in E$ there is a label $V>0$ such that for every nonzero real $\tau$, and every nonconstant real $\chi\in C^\infty_c((0,1))$, the following data lie in $Y\setminus\overline E$ for all sufficiently small $h>0$:
\[
 f_h(v)= f(v)+\tau\,\frac{v}{V}\chi'\!\left(\frac{v-V}{h}\right).   \tag{20.1}
\]
The perturbation preserves both end values. Its support can be confined arbitrarily close to $V$ on the right. The assertion concerns the topology on $Y$. It gives no density conclusion in the smooth topology.

## 20.2 Inputs and normalization

**PROVED using cited local inputs.** Use [Section 18](ROUND2_ESCAPE.md) for the completeness convention and geometric reduction. **CITED comparison.** [An and Tan, A Proof of Weak Cosmic Censorship Conjecture for the Spherically Symmetric Einstein-Maxwell-Charged Scalar Field System](https://arxiv.org/pdf/2402.16250), opened, Corollary 6.2, its proof and Section 9 (9.1)–(9.4). Take the real sector, zero electric field. Their scalar is $\phi/\sqrt{4\pi}$ in our normalization. The input used here is that each exceptional datum has a first finite terminal center label $V>0$. Its solution is regular characteristic AC on every closed triangle
$D_b=\{0\le u\le v\le b\}$ for $b<V$. Every earlier outgoing ray $u<V$ remains untrapped and escapes to infinite radius. Compact segments of $v=V$, $u<V$ are regular at positive radius. On this ray $r\to0$ and the Doppler exponent tends to infinity. In the real sector $\lambda=r_v=\tfrac12\exp(-\gamma)$ on the ray, by integration of the mixed equation below. The first lines of the cited proof appeal to AC versions of Dafermos's completeness criterion and a positive-radius extension principle. Section 18 gives the needed implication directly for our real data. Thus the cited corollary is not needed as a premise.

**CITED.** [An, Chen and He, An absolute continuity extension principle for Einstein–Maxwell–charged scalar field system with finite terminal Doppler exponent](https://arxiv.org/pdf/2612.33501), opened, Definitions 2.1, 2.3, Theorem 1.1 and Proposition 7.1 (7.2). Write
\[
 \nu=r_u,\quad \lambda=r_v,\quad \theta=r\phi_v,\quad \zeta=r\phi_u,\quad
 F=1-2m/r,\quad \alpha=\phi+\theta/\lambda,\quad \beta=\phi+\zeta/\nu.
\]
A regular closed triangle has continuous fields, $\lambda>0,\nu<0$, $F>0$ with $F=1$ at the axis, uniformly bounded characteristic variations and absolute continuity on the rays in the sense of that definition. For any such $D_B$ with data given slightly farther on the initial cone, Proposition 7.1 gives
\[
 \liminf_{a\uparrow B} {\rm TV}_{[a,B]}\alpha(a,\cdot)=0.       \tag{20.2}
\]
Indeed the terminal-prefix condition holds by restriction, and $\gamma(u,B)=\log((1/2)/\lambda(u,B))$ is bounded by positivity on the closed triangle. This use of the proposition avoids inferring uniform integrability from bounded variation alone.

**CITED.** The same paper, opened, Proposition A.1, Lemma A.7 (A.25)–(A.26), Proposition A.12 (A.53) and Appendix A.6. In normalized coordinates $r(0,v)=v/2$, on sufficiently short center triangles with sufficiently small initial variation of $\alpha$ and bounded vertex value, one has regular AC existence. Uniqueness on common strict triangles holds without the smallness condition. For such small triangles, convergence of $\alpha(0,\cdot)$ in $W^{1,1}$ on a common interval gives uniform convergence of $\lambda,\nu,\alpha,\beta,\phi,2m/r$. It gives strong convergence of $\partial_v\alpha$ and $\partial_v\log\lambda$ in $L^1$ on outgoing segments uniformly in the label. In detail, the cited difference estimates bound these errors for smooth approximants by a constant times the sup difference and the $L^1$ derivative difference of the initial profiles. The constants are uniform for a fixed vertex bound, sufficiently short length and sufficiently small variation. Approximation and uniqueness as in Appendix A.6 give the same conclusions for AC solutions, shrinking the thresholds to leave a margin. Also the outgoing derivatives of $\alpha,\lambda$ extended by zero below $v=u$ are continuous in $u$ as $L^1$-valued functions. Indeed they are uniform-in-$u$ limits of such functions for smooth approximations. This follows for $\lambda$ by multiplication by the uniformly converging $\lambda$ in the logarithmic derivative estimate.

**CITED normalization details.** An, Chen and He, same opened paper, (2.3)–(2.11) and Proposition A.6. Both papers use $m_v=2\pi F\lambda|\alpha-\phi|^2$ in the real uncharged sector in their own scalar variables. Multiplying the scalar by $\sqrt{4\pi}$ gives $m_v=F\theta^2/(2\lambda)$ here. Real data remain real with $Q=A_u=0$ by uniqueness, or by taking coupling zero. At a new vertex the scalar value can vary with the approximating datum. In the real sector subtract the new vertex value from each scalar before comparison, a symmetry of the equations. This gives a common vertex value zero. Add the constants back after taking limits. Proposition A.6 extends the normalized data constantly beyond a short comparison interval to twice that interval for approximation. This extension preserves $W^{1,1}$ convergence and the variation bound. Common strict-triangle uniqueness identifies the solutions on the original interval, including its end by continuity.

**CITED comparison.** [Junbin Li, Interior instability](https://arxiv.org/pdf/2508.07655), opened, Remark 1.7. Li discusses residual genericity via Cauchy stability. The present argument locates every exceptional datum in the closure of the open interior of the good set by a single finite smooth perturbation. It uses the variance bound instead of a test on an infinite perturbation profile.

## 20.3 Data and regular rectangles

The free normalized profile $\alpha(0,v)=\phi(0,v)+2f(v)$ depends continuously on $f$ in $W^{1,1}$ on each compact interval. Each datum is admissible. In fact $m_v=F f^2$ initially, so $G=r-2m$ solves
\[
             G_v=\tfrac12-4f^2 G/v,\qquad G(0)=0 .
\]
The coefficient is integrable by boundedness of $f$ and $f/v\in L^1$. The integrating factor gives $G>0$ for $v>0$, $G/r\to1$ at zero, and $0\le m\le\|f\|_2^2$. These formulas also give continuous dependence of $m$ on the initial ray, in particular in $W^{1,1}$ on compact subintervals away from zero. The remaining vertex and cone conditions follow by the normalized construction in Proposition A.1 and the initial constraints of the cited papers.

Here is a compact rectangle argument. With $r>0,\lambda>0,\nu<0,F>0$, transport the two groups $X_1=(r,\nu,\phi,\zeta)$ and $Y_1=(\lambda,m,\theta)$ by
\[
 (X_1)_v=(\lambda,L,\theta/r,-\nu\theta/r),\quad
 (Y_1)_u=(L,F\zeta^2/(2\nu),-\lambda\zeta/r),\quad
 L=\nu\lambda(1-F)/(rF).                                       \tag{20.3}
\]
Data are $X_1$ on the left and $Y_1$ on the bottom. On a compact regular reference rectangle, small sup perturbations give close solutions. Smoothly cut off the sources outside a bounded neighborhood of the compact range staying inside the four strict inequalities. Integrate from the two edges. In the supremum norm weighted by $e^{-N(u+v)}$ the integral operator is a contraction for $N$ larger than twice the joint Lipschitz bound, by integration of the exponential. The geometric series of successive differences proves existence, uniqueness and continuous dependence. On the finite rectangle the weighted and ordinary sup norms are equivalent. Close data therefore keep the cutoff inactive. Any given uncut solution agrees by the same difference argument on compact ranges.

On compatible AC edges these equations preserve the constraints. First $r_u=\nu$ by integrating $\lambda_u=\nu_v$. Then $\partial_v\phi_u=\partial_v(\zeta/r)$ by the equation for $\theta_u$, so $\phi_u=\zeta/r$. Finally the defect $C=m_v-F\theta^2/(2\lambda)$ satisfies $C_u=-\zeta^2 C/(r\nu)$, by differentiation of the two expressions and substitution of (20.3). Its bottom value is zero. These calculations use the integral equations. For instance $X_1$ is continuously differentiable in $v$ and the $v$ derivative of $Y_1$ solves the linear inhomogeneous equation obtained by differentiating its integral in $u$. To justify that step with AC data, approximate the bottom values by smooth functions converging in $W^{1,1}$. For the cut-off problem $X_{1,v}$ converges uniformly. The equation
\[
    (\partial_v Y_1)_u=D_X{\cal G}\,X_{1,v}+D_Y{\cal G}\,\partial_v Y_1
\]
for the second right side $\mathcal G$ of (20.3) bounds $\partial_vY_1$ in outgoing $L^1$ uniformly in $u$ by integration and Gronwall. Subtract two such equations. The coefficients converge uniformly and the initial derivatives converge in $L^1$. Thus the derivatives converge in that same norm, proving the formula and the corresponding stability under varying edges. The other direction follows by exchanging the roles. In particular convergence on the left in sup norm and on the bottom in $W^{1,1}$ implies convergence of outgoing $\alpha,\lambda$ in $W^{1,1}$ on fixed segments. All fields are characteristic AC with bounded variations on the rectangle, with lapse fixed by $\Omega^2=-4\nu\lambda/F$. This is the real positive-radius system of the cited AC theory.

## 20.4 Stability at every regular compact triangle

Suppose the reference data have a regular closed triangle $D_L$. Suppose the normalized free data converge to those of the reference in $W^{1,1}([0,L])$. Equivalently for our application it suffices that the initial $\theta$ converge in $X$ restricted to $[0,L]$. For each $b<L$ the nearby data admit regular solutions on $D_b$ with uniform convergence of $\nu,\lambda,\alpha,\beta,\phi,2m/r,r$ and $W^{1,1}$ convergence of $\alpha,\lambda$ along each fixed outgoing segment. If a nearby datum is exceptional then its terminal label is greater than $b$. Indeed, equality or an earlier terminal label would contradict positivity of $\lambda$ at the corresponding regular center point. Uniqueness on strict triangles and continuity up to the compact prefixes identify the $\lambda$ on the terminal ray with that of the regular solution, whereas the exceptional $\lambda$ tends to zero.

Here are details. Use the small triangle results of 20.2 to start, since absolute continuity makes the initial variation small near the vertex. For clarity, the initial $W^{1,1}$ convergence of $\alpha$ also suffices for the initial mass convergence used in 20.3. The average $\phi(0,v)=v^{-1}\int_0^v\alpha(0,s)ds$ has derivative $v^{-2}\int_0^v s\alpha'(0,s)ds$, of $L^1$ norm bounded by $\|\alpha'\|_1$ by order reversal. Hence $\theta=(\alpha-\phi)/2$ converges both in $W^{1,1}$ and in $L^1(dv/v)$.

If the supremum of the stable endpoints were $B<L$, choose $a<B$ so close to $B$ that $2r(a,B)$ is less than half the permitted short length and the variation in (20.2) is less than half the permitted variation. Use fixed bounds on vertex values from the reference triangle, increased by one. Choose $D$ with $B<D<L$ keeping both strict inequalities with some margin. This is possible by absolute continuity on the fixed outgoing segment at $a$. Choose $a<b<B$ with stability up to $b$. By 20.3 fill $[0,a]\times[b,D]$ using the converging left traces from $D_b$ and the converging initial traces. This gives $W^{1,1}$ convergence of $\lambda,\alpha$ on $\{a\}\times[a,D]$.

On this segment use $t=\xi(v)=2r(a,v)$ and relabel $u$ by the same function. Use the corresponding $\xi_j$ for the approximations. They converge in $C^1$ with derivatives uniformly bounded above and below by positive constants and converging in $W^{1,1}$ since $\xi'_j=2\lambda_j(a,\cdot)$. Choose $B<D'<D$ and a common normalized endpoint strictly between $\xi(D')$ and $\xi(D)$. The free data $\alpha_j(a,\xi_j^{-1}(t))$ converge in $W^{1,1}$ up to this endpoint. Composition here follows by approximating the fixed limiting function by smooth functions, using $C^1$ convergence of the maps and the uniform $W^{1,1}$ composition bound by change of variables. Variation is unchanged on corresponding segments. Normalization makes the outgoing radial derivative $1/2$ and centers the vertex at label zero.

Apply 20.2 and pull back to $a\le u\le v\le D'$. The scalar ratio $\alpha$ pulls back as a function, $\lambda$ as a function multiplied by $\xi'_j(v)$ and $\nu$ by $\xi'_j(u)$. Uniform convergence follows. For each fixed original outgoing segment the transformed outgoing label $\xi_j(u)$ may vary with $j$. The continuity in that label of the limiting derivatives in outgoing $L^1$ and the uniform derivative convergence in 20.2 give strong convergence on the transformed segments, extending the functions constantly on the omitted initial parts. The composition bound just proved and the product rule then give the asserted $W^{1,1}$ convergence in the original variables.

The new triangle agrees on its common edge with the previous solutions. Indeed the given $r,\alpha$ on the edge determine $\phi$ by radial averaging and then $m$ by the outgoing constraint. The transverse $\nu$ is fixed by its center value $-\lambda$ and $\nu_v=L$, and $\zeta$ by its zero center value and (20.3). The linear coefficient for $\nu$ is integrable there, since the prior nonvanishing $\nu$ has absolutely continuous logarithm. The new solution agrees on the overlap by center uniqueness. The union of the triangles and rectangle therefore gives stability through $D'>B$, a contradiction. This proves the claim. In particular, for any fixed $A<V$, convergence of the initial traces through $V$ to an exceptional datum implies convergence along $[0,A]\times\{V\}$. Choose $A<b<L<V$ and apply 20.3 between $b$ and $V$ after the triangle argument.

## 20.5 Vanishing of the transfer factor

Fix $f\in E$ and its terminal label $V$. Write $\kappa=\lambda/F$. The equation $\partial_u\log\kappa=\zeta^2/(r\nu)$ follows from (20.3). Thus $\kappa$ decreases weakly in $u$. Along $v=V$ it tends to zero. Otherwise, set $R=r(u,V)$ and $b(R)=-\zeta(u,V)/\nu(u,V)$. The equations on this ray give
\[
       (\log\kappa)_R=b^2/R,\qquad m_R=F b^2/2 .
\]
A positive lower bound for $\kappa$ gives $\int_0^{R_0}b^2\,dR/R<\infty$. Since $0\le 2m\le R$, the mass tends to zero at the lower endpoint, and
$2m(R)/R\le\int_0^R b(s)^2\,ds/s\to0$.
Then $\lambda=\kappa F$ cannot vanish in the limit. This contradicts 20.2.

## 20.6 A finite witness separating the perturbed data from all bad limits

Let $\sigma>0$ be the standard deviation of $\chi'$ on the uniform unit interval. It is positive since a nonconstant compactly supported function cannot have constant derivative. Fix $\tau\ne0$. Choose $A<V$ so that for $K=\kappa(A,V)$ one has $|\tau|\sigma/K>30$. Write $R_0=r(A,V)>0$. The past of the inner ray is unchanged by (20.1).

For the data $f_h$ solve (20.3) on $[0,A]\times[V,V+h]$ from that fixed inner ray and the initial data. As $h$ decreases, at $(u,V+ht)$ uniformly for $u\in[0,A], t\in[0,1]$,
\[
 \begin{aligned}
 (r,\nu,\phi,\zeta,\lambda,m)_h(u,V+ht)
       &=(r,\nu,\phi,\zeta,\lambda,m)(u,V)+o(1),\\
 \theta_h(u,V+ht)&=\theta(u,V)+\tau\chi'(t)+o(1).
 \end{aligned}                                                   \tag{20.4}
\]
To prove this, rescale the $v$ integrals to $t$. The first four equations acquire a factor $h$. The three $u$ equations have right sides independent of $\theta$, and at $h=0$ their solutions are precisely those displayed since the initial mass increment is $O(h)$ by boundedness of $f_h$. The initial $\lambda$ is unchanged. Cut off the sources off a compact neighborhood of this limiting range. The same contraction as in 20.3 using the weight $e^{-N(u+t)}$ is uniform for $h\le1$. The residual of the limiting solution tends to zero, so uniform convergence follows. The strict reference signs keep the cutoff inactive.

Let
\[
 w_h=\int_V^{V+h}\kappa_h(A,v)\,dv,\quad
       dP_h=\kappa_h(A,v)\,dv/w_h .
\]
Then $w_h/h\to K$ and the standard deviation of $\theta_h/\kappa_h$ on this outgoing segment with measure $P_h$ tends to $|\tau|\sigma/K$. Indeed in $t$ the densities converge uniformly to one and (20.4) applies. Choose any sufficiently small $h$ so that this standard deviation exceeds 20 and $16w_h<R_0$. Fix it. Choose $A<A'<V$ so late that $r(A',V)<8w_h$.

Suppose $f_j\in E$ tend to $f_h$ in $Y$. Their initial data through $V$ converge to those of $f$. By Section 20.4, their terminal labels eventually exceed $A'$ and the traces on $[0,A']\times\{V\}$ converge. By Theorem 18 their entire rectangles through $A'$ and $V+h$ are untrapped. On the part through $A$ the compact rectangle estimate gives convergence to the fields for $f_h$ above. Hence their corresponding widths $w_j$ converge to $w_h$, the normalized standard deviations eventually exceed 10, and
\[
              r_j(A',V)<16w_j<r_j(A,V).
\]
Use the inner radius $R=r_j(u,V)$ as parameter down to $16w_j$ and the outgoing parameter $w=\int_V^v\kappa_j(A,s)\,ds$. The physical scalar profile in this gauge at $u=A$ is $\theta_j/\kappa_j$, and the transformed lapse there is one. All hypotheses of the variance estimate in [Theorem 1](LEMMA_1_STRIP.md) hold with characteristic AC regularity. Indeed its Sections 1.3–1.5 use only the integral equations (1), continuous fields, and integration and differentiation in the transport directions. On these compact positive-radius rectangles the transport right sides are continuous, so those operations hold directly by the fundamental theorem of calculus. The two coordinate changes have continuous nonzero derivatives, preserve the integral equations, and the mass is nonnegative by outgoing monotonicity. Theorem 1 bounds this same standard deviation by 10. The contradiction proves $f_h\notin\overline E$.

## 20.7 Topological conclusion

The integral of the added function divided by $v$ is zero because it is proportional to $\int_0^1\chi'(t)\,dt$. For $h<\min(V,1)$ its $X$ norm is at most $C_\chi|\tau|$ by differentiation and substitution. For the optional fractional norms extend the bump by zero to the entire line. After removing $\tau$ and rescaling it is $(1+ht/V)\chi'(t)$, uniformly bounded and uniformly Lipschitz with support in $(0,1)$. Its fractional seminorm is bounded uniformly for each $p>1$. The difference integrand is bounded by $C|t-s|^{p-2}$ near the diagonal and $C|t-s|^{-2}$ away from it, with at least one argument in the support. The seminorm is unchanged by dilation and translation by change of variables. The $L^p$ term is bounded as well. Thus in any neighborhood in $Y$ first choose $\tau$ sufficiently small and nonzero for the finitely many required norms. Then choose $h$ as in 20.6. Every member of $E$ therefore belongs to the closure of $Y\setminus\overline E$. This implies the latter open set is dense, since any nonempty open subset of $\overline E$ must meet $E$. This proves Theorem 20.

**HEURISTIC limitation.** The derivative cost in the first uniform derivative norm is of order $|\tau|/h$. The choice of $h$ is made only after $K$ is fixed tiny compared with $|\tau|$. The argument gives no lower bound on usable $h$. Consequently even for smooth initial profiles and smooth added bumps, smallness of the perturbation in a smooth topology has not been achieved.
