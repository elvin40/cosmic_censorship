# 158.0 A finite inequality for A3

**PROVED.** For fixed datum, index and finite horizon $n\ge J$, failure is equivalent to a strict finite certificate with coefficients from unmarked trajectories. Exact lifetime input is required.

Write $D$ for the unmarked launch box restricted by the lifetime interval and $m$ for its flux mass. Choose a measurable comoving frame per launch by charts and boosts. The marks are its right translates by a fixed compact set $B$ of Lorentz matrices with bounded rapidity. At a collision let $A$ be the inverse first transported comoving frame times the second. The cutoff bounds its norm and inverse norm. Use the full unmarked pair measure $\lambda_j$ of 151 with $A$ adjoined and the factor $1/h$ included. Both marginals are bounded by $V\mu$ as there. The energy kernel is $e(b,c,A)=\min(1,\|b^{-1}Ac-I\|^2)$.

## 158.1 Two collisions

For a measurable real edge weight of modulus at most one let $T$ be its operator on $L^2(D,\mu)$ integrating the second input conditional on the first with base measure $\mu$. Both $TT^*$ and $T^*T$ have $L^1(\mu\times\mu)$ kernels. Indeed reverse edges by interchanging velocities and inverting $A$. From the first launch sample elapsed time in the window with density $1/h$, then partner velocity with hyperbolic volume and the restrictions and weights of the edge. This represents the operator by 146. For the second step vary signed time along the partner path from the first event, and the third velocity at the new event. Translation of time has Jacobian one. All restrictions including lifetime windows can be applied as measurable weights.

For fixed first event, partner velocity and signed time induce spacetime absolute continuity. Along each ray the transverse Jacobi matrix $J$ starts at zero with derivative identity in a parallel positive orthonormal basis and solves $J''+R J=0$ with symmetric $R$. Thus $J^TJ'$ is symmetric. At each singular time $J'$ sends the kernel isomorphically onto the orthogonal complement of the image by this identity and uniqueness. In bases adapted to kernel and image the missing square block therefore has invertible derivative, the other diagonal block is invertible and off-diagonal blocks vanish at that time. The block determinant formula gives invertibility at nearby distinct times. Thus singular times are isolated along each ray. The longitudinal direction is supplied by time. Fubini and countably many inverse charts prove the claim. Adjoining the third velocity gives phase volume absolute continuity, which projects to launch absolute continuity by 146. Total variations are finite by the marginal bounds. This proves the kernel assertion also on integrating the first label.

## 158.2 Certificate

Round the marks to a finite net of $l$ actual elements of $B$ with uniform energy error at most $\epsilon$ by compactness. For each window use the mass operator and the $l^2$ energy operators for individual net pairs. Let $P$ be averaging on a common finite partition of $D$, ignoring null cells. Define
\[
 r(T)=\sqrt{\|(I-P)_x(I-P)_y k_{TT^*}\|_1}
       +\sqrt{\|(I-P)_x(I-P)_y k_{T^*T}\|_1}.
\]
For $|f|,|g|\le1$,
\[
             |\langle f,(T-PTP)g\rangle|\le\sqrt m\,r(T).
\]
Split off $(I-P)T$ and $PT(I-P)$. The squared norm of $T^*(I-P)f$ is bounded by the first kernel norm by moving projections onto the kernel, and similarly for the second. Apply Cauchy–Schwarz. For fixed net and horizon make all errors arbitrarily small by one partition. Finite sums of rectangle indicators approximate each integrable kernel in $L^1$ by construction of product measure, and the two projected differences together cost at most four times this error.

Use variables $x_{\alpha b}\ge0$ with $\sum_b x_{\alpha b}\le1$ on each cell. These give actual subprobabilities per launch, constant on cells. Compute their quadratic observations $M_j(x),E_j(x)$ from the edge integrals on cell pairs. Put
\[
 D_n=\min_x\max\left(\{1/k-M_j(x):J\le j\le n\}
            \cup\{\sum_{j=J}^n2^j E_j(x)-k\}\right).
\]
Let $d_n$ denote the infimum over all original measures of this maximum, including zero. For $r$ the maximum of the finitely many $r(T)$ put
\[
 b_n=\sqrt m\,r+\sum_{j=J}^n2^j(\epsilon Vm+l^2\sqrt m\,r).
 \qquad\boxed{D_n-b_n\le d_n\le D_n.}                       \tag{158.1}
\]
Disintegrate with respect to flux and round, preserving all retained mass. Average the resulting probabilities on cells. For mass use the total retention function and for energy sum the $l^2$ bilinear errors. Conversely all cell choices are allowed. The infimum $d_n$ is attained by weak compactness and the fixed-datum proof of 147 with lifetime adjoined in the original frame bundle. Zero fails the mass floor.

Thus **$D_n>b_n$** excludes a packet. Failure at this horizon gives $d_n>0$ and therefore this strict inequality for a sufficiently fine net then partition. All coefficients including the errors are independent of the candidate packet. Even the strict sign can be witnessed by finitely many evaluations. Round each variable down to multiples of $1/N$, retaining feasibility. The maximum changes by at most $2/N$ times the largest sum of absolute quadratic coefficients in a row of tests by the product rule for differences on the unit interval. Increase $N$ until this margin fits. There is no claim of effective evaluation of the real coefficients.

Consequently by 147, A3 is equivalent to existence of $D_n>b_n$ for some datum in each nonempty relative open in $Y$, separately for each index, and some horizon, net and partition depending on those choices.
