# 120.0 Breaking all global Killing data by balancing gravitational waves

**PROVED under cited inputs.** On a smooth connected closed vacuum slice in 77 suppose there is no nonzero Killing initial datum $(N,Y)$ satisfying
\[
                           N\ge |Y|_g\quad\text{everywhere}.      \tag{120.1}
\]
Use the normalization that the deformation vector is $Nn+Y$ and the pairing is with the Hamiltonian and twice the momentum, as in 114. Then arbitrarily close in the full smooth topology there are smooth vacuum data with **zero** global KID kernel. Indeed if there are KIDs, there is a smooth exact arc with this property at every sufficiently small nonzero parameter. There is no CMC or symmetry assumption.

## 120.1 Reduced equation at an arbitrary compact datum

Let $d$ be the background pair. Take a basis of the global KID space $\mathcal K$ of dimension $l>0$ (if zero there is nothing to approximate). Use the fixed background volume and contractions to pair the four constraint components with KIDs. Denote the resulting row vector of functionals by $\Lambda$. Use the constraints $\Phi$ in the normalization of 92, using their dual shift $-Y$ for our $Y$ so the rows are exactly those just specified. Denote $P=D\Phi_d$, with formal adjoint $A$ using the conventions of 92. Let $W$ be a smooth inclusion of $\mathbb R^l$ into the target onto the orthogonal complement of $\ker\Lambda$, normalized by $\Lambda W=I$. Put $\Pi=I-W\Lambda$.

**CITED, opened again.** [Chruściel–Delay, Theorem 2.2, pp. 6–7](https://arxiv.org/pdf/gr-qc/0309001) applies at the base with $k=0$ in that theorem. Take both weights one, the exceptional compact set the whole manifold (the exterior estimate is vacuous), and smooth coefficients in finitely many relatively compact charts. The scaling property here reduces to the ordinary finite coordinate cover with no rescaling. The kernel elements are smooth and finite dimensional by 92.1. Thus $PA$ restricted to the orthogonal complement of $\mathcal K$ is invertible onto $\ker\Lambda$ from shift and lapse orders $H^3\times H^4$ to momentum and Hamiltonian orders $H^1\times L^2$. Indeed the projected operator there equals the unprojected one at the base by adjunction. Equivalently with $J$ the orthogonal projection onto the kernel, $PA+J$ is an isomorphism on the full spaces. In this formula identify rows and columns by the fixed background inner product in the cited convention.

Write $R=A(PA+J)^{-1}\Pi$. This right inverse modulo $\mathcal K$ maps to pairs of order $H^2$ and preserves smoothness by flow conjugation as in 92.1. For small $v\in\ker P$ in $H^2\times H^2$ solve
\[
                 \Phi(d+v+A u)+J u=0 .
\]
The implicit derivative in $u$ at zero is $PA+J$. The maps are smooth between the indicated spaces by 92.1, so this defines $u(v)$ with zero first derivative. Smooth finite-parameter families of smooth inputs give jointly smooth solutions as in 92.1, conjugating also $J$, whose kernel as an integral operator is smooth on the compact product. Define
\[
           r(v)=\Lambda\Phi(d+v+A u(v)).
\]
The constraints equal $W r(v)$, since $\Pi Ju=0$. The quadratic term in $r$ is $\tfrac12 Q(v,v)$ with
$Q(v,v)=\Lambda D^2\Phi_d[v,v]$, by $\Lambda P=0$. At any exact solution where the derivative of $r$ on even a finite-dimensional family of such $v$ is onto, there are no KIDs. Indeed differentiation supplies the whole range of $W$ by actual linearized constraint outputs. Also $\Pi D\Phi_{d+v+A u(v)} A$ on the original complement remains onto $\ker\Lambda$ by norm continuity and the inverse series. Subtracting $W$ components therefore gives every target. A nonzero smooth adjoint solution would contradict this surjectivity.

## 120.2 Localized oscillations and their charges

Use a smooth real phase $\theta$ with nonvanishing differential on a small coordinate ball, $\xi=d\theta$. Choose a compactly supported smooth symmetric array $T$ with $\operatorname{tr}_g T=0$ and $T(\xi^\sharp,\cdot)=0$. These exist by using a smooth local orthonormal frame with last vector $\xi^\sharp/|\xi|$. Use trial velocities in metric and second-form slots
\[
 h=\delta T\cos(\theta/\delta),\qquad
 q=\tfrac12|\xi| T\sin(\theta/\delta),\qquad \delta\downarrow0 .
\]
We first correct these to exact linearized velocities $v_\delta$, with difference tending to zero in $H^1\times L^2$. In the Hamiltonian linearization the only order $\delta^{-1}$ terms vanish by the scalar curvature symbol. Its remaining terms are bounded in $L^2$ and converge weakly to zero. In momentum the order $\delta^{-1}$ terms vanish by the divergence symbol. Cancel the order one terms by adding
$\delta(q_c\cos(\theta/\delta)+q_s\sin(\theta/\delta))$ to $q$ with fixed smooth supported coefficients. Indeed the remaining order one terms are sums of smooth coefficients times sine and cosine from differentiating amplitudes and the metric slot once. The momentum symbol on the second-form slot, up to the fixed convention factor, is contraction with $\xi^\sharp$ after trace reversal. It is surjective with smooth right inverse on this ball. In an adapted frame prescribe the last row of a symmetric matrix divided by $|\xi|$ and invert trace reversal. The phase derivative interchanges sine and cosine up to sign. This cancels both coefficients pointwise. The momentum remainder is $O(\delta)$ in $L^2$, bounded and weakly zero in $H^1$. All weak limits here follow for smooth tests by integration by parts against a vector field with derivative of $\theta$ equal to one, then by density and uniform bounds.

Call the augmented trial pair $z$. Now $v_\delta=z-RPz$ is an exact smooth kernel vector. Indeed $\Lambda Pz=0$. The subtracted term is weakly zero in $H^2\times H^2$ by the preceding target estimates, hence strongly zero in $H^1\times L^2$ by compactness. The initial augmentation costs $O(\delta)$ in the latter norm.

The integrated bilinear forms $Q$ are continuous in $H^1\times L^2$. To compute them one may also replace the fixed density in the row by the varying metric density on **kernel inputs**. The extra terms involve the constraints or their first variation, both zero. The second derivatives of either integrated expression have at worst $h\partial^2 h$ or $h\partial q$ with smooth coefficients, so the stated continuity follows by one integration by parts. Hence we may use the densitized Hessian on the uncorrected trials with $o(1)$ error. For a row $(N,Y)$ the result is
\[
 Q_{N,Y}(v_\delta,v_\delta)\ \longrightarrow\
       \frac12\int |T|^2 |\xi|^2\left(-N+
                         \frac{\xi(Y)}{|\xi|}\right)\,d\mu_g .      \tag{120.2}
\]

Here are the coefficients. The scalar metric Hessian has leading term
$-\int N\langle D\operatorname{Ric}[h],h\rangle$ plus a trace term paired with $\operatorname{tr}h=0$, by the integrated scalar variation of 114.1. Derivatives of $N$ and connection terms cost $O(\delta)$ since they have at most one derivative of $h$ in total. By the transverse trace-free symbol in 109.1 the leading integrand equals $-N|\xi|^2 |T|^2\cos^2(\theta/\delta)/2$ up to $O(\delta)$. The algebraic Hessian contributes $-2N|q|^2$ up to $O(\delta)$ because $\operatorname{tr}q=0$. In the momentum pairing $-\int\pi:\mathcal L_Y g$ of 114.1, the leading term is $-2\int q^{ij}(\mathcal L_Y h)_{ij}\,d\mu_g$. Indeed the other terms contain an undifferentiated $h$, and the shift is fixed. Its integrand is $|\xi|\xi(Y)|T|^2\sin^2(\theta/\delta)+O(\delta)$. Averaging squared sine and cosine by the same integration by parts proves (120.2). For finitely many disjoint trial supports all mixed charges of the corrected velocities tend to zero by the same continuity bound.

## 120.3 Exact cancellation

For every unit KID, some point and unit covector give $-N+\xi(Y)>0$ by failure of (120.1). Compactness of the unit sphere selects finitely many such evaluation rows with maximum uniformly positive on that sphere. Move their points slightly to distinct centers and realize their covectors by local phases. Take disjoint sufficiently small supports and normalize each $\frac12\int|T|^2|\xi|^2=1$. By continuity and finite dimension the limiting columns $b_i$ in (120.2) still have this uniform positivity property. Their convex hull contains zero in its interior, since otherwise a separating or supporting hyperplane gives a unit KID on which they are all nonpositive. There are strictly positive $c_i$ with $\sum c_i b_i=0$. Indeed a small negative multiple of $\sum b_i$ lies in the hull, and one adds the same small positive coefficient to every weight of this representation.

Use the corresponding velocities $v_{\delta,i}$. The map
\[
      a\mapsto Q\left(\sum_i a_i v_{\delta,i},\sum_i a_i v_{\delta,i}\right)
\]
converges coefficientwise to $\sum a_i^2 b_i$. The latter vanishes at $a_i=\sqrt{c_i}$ and has onto derivative by spanning. Fix $l$ independent derivative columns, freezing the other coordinates. The finite implicit function theorem with polynomial coefficients as parameters gives a nearby regular zero for all sufficiently small $\delta$. Fix one such $\delta$ permanently. Write $v(a)=\sum a_i v_{\delta,i}$. Now $2r(t v(a))/t^2$ extends smoothly to the last quadratic map at $t=0$, by integrating the second derivative along the segment with weight $2(1-s)$ for $0\le s\le1$. Solve its zero condition smoothly for the same $l$ coordinates as functions of $t$ by implicit inversion. For nonzero small $t$ the unscaled residual derivative with respect to these coordinates is still onto. Section 120.1 now gives exact smooth KID-free data along the arc approaching $d$. The order of choices matters. High frequency is fixed before sending the arc parameter to zero, ensuring convergence in every smooth order.


## 120.4 The flat product slice

**PROVED under the same inputs.** The same smooth KID-free approximation holds on a closed flat slice with $k=0$, even though (120.1) can hold. Add the single velocity $v_*=(0,g)$ to the list of waves. It lies in the kernel since the Hamiltonian is quadratic in $k$ and the trace reversal of $g$ is parallel. Its charge is
\[
                    Q_{N,Y}(v_*,v_*)=12\int_\Sigma N\,d\mu_g .
\]
Indeed the Hamiltonian at second form $t g$ is $6t^2$ and the momentum is zero. Every nonzero KID satisfying (120.1) has positive value on this extra column since $N$ is nonnegative and not identically zero. All other unit KIDs have positive value on some wave column. Mixed charges with the fixed velocity tend to zero since the trials converge weakly to zero in $H^1\times L^2$ by the oscillatory integration argument and the corrections converge strongly there. Thus the finite selection, regular zero and exact arc proof of 120.3 apply unchanged with this extra column. The trace is free to change.
