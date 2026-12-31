# 35.0 Sharp amplitude ordering through a thin incoming pulse

**PROVED.** Use the four-dimensional spherical real massless scalar system with zero cosmological constant, $r(0,v)=v$ and center $u=v$. Normalize the outer label to 1 by scaling both null coordinates and radius. Set $j=\partial_v(r\phi)/r_v$ on the initial cone and subtract a scalar constant.

## 35.1 Statement

**Theorem 35.** Fix $0<B<1$. On $0\le v\le1$ prescribe $j(0,v)=s h(v)$ with $h$ smooth, vanishing on $[0,1-\epsilon]$ and $\int_0^1 h^2=1$. Data after 1 do not matter. There is $\epsilon_B>0$ independent of the shape of $h$ such that for $0<\epsilon<\epsilon_B$ the following statements hold.

1. Write $z=s^2$ and $\mathcal D_B=\{0\le u\le B,\ u\le v\le1\}$. The set of $z\ge0$ admitting a regular strictly untrapped solution on $\mathcal D_B$ is exactly $[0,z_*)$, with
\[
                          z_*=\log(1/B)+O_B(\epsilon).
\]
At $z_*$ there is a marginal sphere. For each larger $z$ there is a strictly trapped sphere in this region, possibly in a smaller regular prefix.
2. Throughout this amplitude interval at every ray of $\mathcal D_B$,
\[
                s\partial_s K\ge2(e^K-1),\qquad K=-\log r_v.
\]
It is strict if $s u>0$ and $p(v)=\int_0^v h^2>0$. In fact with $\lambda=r_v$,
\[
          \partial_z\big[(1-\lambda(u,v))/z\big]
                     \ \ge\ \tfrac14 u p(v)^2.                   \tag{35.1}
\]
3. With $Z=\log(1/B)+1$, regular positive-radius rectangle evolution through the pulse exists even across zeros of $\lambda$ for $0\le z\le Z$, and satisfies
\[
  \left\|-\partial_u\lambda(u,v)
       -\frac{\exp(zp(v))-1}{(1-u)^2}\right\|_{C_z^2([0,Z])}
                           \le C_B\epsilon .                     \tag{35.2}
\]

The statement concerns a finite development. The inner edge $1-\epsilon$ lies strictly beyond $B$. The result covers arbitrarily oscillatory or concentrated smooth profiles in this support interval. One may instead prescribe $r\phi_v=s h$ with the same assumptions and normalization. The proof for this second convention is included below.

## 35.2 Uniform estimates without division by the outgoing expansion

Put $v_0=1-\epsilon$. The part through $v_0$ is flat, with $r=v-u$ there. On $[0,B]\times[v_0,1]$ use the system of [2.2](LEMMA_2_SHARPNESS.md) with $R=v_0-u$ and left scalar derivative zero. Put $a=-r_u$, $F=1-2m/r$, $\lambda=\kappa F$, $r\phi_v=s\Theta$, $r\phi_u=s P$. The evolution reads
\[
 \begin{aligned}
 a&=\exp\int_{v_0}^v 2\kappa m/r^2\,dv',&
 P&=\int_{v_0}^v a\Theta/r\,dv',\\
 r_u&=-a,& m_u&=-z F P^2/(2a),\\
 \kappa_u&=-z\kappa P^2/(ra),&
 \Theta_u&=-\kappa F P/r .
 \end{aligned}                                                    \tag{35.3}
\]
Here the constraints propagated in 2.2 are $r_v=\kappa F$ and $m_v=z\Theta^2/(2\kappa)$. In particular
\[
                       -\lambda_u=2a\kappa m/r^2 .                 \tag{35.4}
\]
The scaled equations extend smoothly to $z=0$.

At $u=0$ we have $r=v$, $\Theta=H=h-v^{-1}\int_{v_0}^v h$ or just $H=h$ in the alternative convention. In both cases $\|H-h\|_2\le2\epsilon$ by Cauchy–Schwarz if $\epsilon<1/2$. The equation for $g=v-2m(0,v)$ is $g'=1-z H^2 g/v$, with $g(v_0)=v_0$. Put $E(v)=\int_{v_0}^v H^2(t)dt/t$. Then
\[
             F(0,v)=v^{-1}e^{-zE(v)}
                    \left(v_0+\int_{v_0}^v e^{zE(w)}dw\right).
\]
Since $\sup |E-p|\le C\epsilon$ by the two norm bounds, uniformly on the strip of labels,
\[
 \kappa(0,v)=1/F(0,v)=e^{zp(v)}+O_B(\epsilon),\qquad
 2m(0,v)=1-e^{-zp(v)}+O_B(\epsilon) .                            \tag{35.5}
\]
Both estimates hold with two $z$ derivatives. Indeed the $z$ derivatives of the exponential up to order two are the exponential times powers of its bounded exponent coefficient. They are Lipschitz in that coefficient on the relevant compact set. The bracket is $1+O_B(\epsilon)$ with its derivatives of positive order $O_B(\epsilon)$ and is bounded below by $v_0$.

We give details on uniform parameter control for (35.3). On the Banach space of continuous functions of $v$ use the supremum norm for $r,m,\kappa,\Theta-H$. To avoid dependence on the size of $\sup|H|$, form $P$ by integrating $H+(\Theta-H)$. The contribution from $H$ is bounded by $C\sqrt\epsilon$ by Cauchy–Schwarz. Compare the vector field for these four variables to $(-1,0,0,0)$ in that order. On any fixed bounded set with $r,\kappa$ bounded away from zero, the first three errors are $O_B(\epsilon)$, the fourth is $O_B(\sqrt\epsilon)$. These bounds hold for all mixed derivatives in the variables and $z$ through order three, in multilinear operator norm. To check this, each integral in the exponent of $a$ costs $\epsilon$ even after differentiation, by the product rule and bounded derivatives of $1/r$. Each integral in $P$ costs at most $C\sqrt\epsilon$ also after differentiation, since the term containing the fixed $H$ is linear in it and all other integrands are bounded on unit variations. Products $P^2$ retain two factors with that bound. Exponentials and reciprocals are taken on bounded ranges with positive lower bounds for the denominators. This proves the asserted estimates.


Choose a fixed tube around the comparison solution
\[
          (v-u,\ (1-e^{-zp})/2,\ e^{zp},\ 0)
\]
with $r\ge(1-B)/4$, $\kappa\ge1/2$, and a fixed margin, for $\epsilon<(1-B)/4$. Local contraction and restart follow as in 2.2. Integrating the uniform errors and (35.5) shows the solution stays within the tube, with the stated orders for its four differences, if $\epsilon$ is small enough. Thus the whole rectangle exists. The smoothness and constraint verification of 2.2 apply for each fixed smooth profile, without uniform bounds on its higher derivatives.

For completeness the $z$ derivatives on compact parameter intervals follow by taking difference quotients in the integral equation. If the vector field is $G(X,z)$, the derivative satisfies $X'_u=G_X X'+G_z$. Averaging the derivatives on line segments gives the difference quotient equation and the coefficients converge uniformly for each fixed profile by the derivative bounds and continuity in $z$ obtained by integrating the Lipschitz estimate. The exponential integral inequality then gives convergence to the derivative. Repeating gives $X''_u=G_X X''+G_{XX}[X',X']+2G_{Xz}X'+G_{zz}$. In these equations first bound the first and then the second derivative by the exponential integral inequality, using the initial bounds. They are uniformly bounded independently of the profile. Substitution into the same equations gives $O_B(\epsilon)$ differences from the derivatives of the comparison solution for the first three components and $O_B(\sqrt\epsilon)$ for the last. This also works at the endpoints by one-sided limits. Now (35.4) and $v=1+O(\epsilon)$ on the strip prove (35.2). Before the strip both sides of the approximation vanish.

## 35.3 Restoring small prefix energy and locating the threshold

For any $v$ with $p(v)>0$, restrict the initial cone to $[0,v]$ and replace $h$ by $h/\sqrt{p(v)}$ there. The proof uses only the interval from $v_0$ to the endpoint, its length at most $\epsilon$, and its distance at most $\epsilon$ from 1. Hence (35.2) at this endpoint holds in the parameter $w=z p(v)$ with leading term $(e^w-1)/(1-u)^2$ and exactly the same error bound. These solutions agree at the corresponding amplitudes by uniqueness. If $p(v)=0$ the prefix is flat. For $p(v)>0$ put $D(w)=-\lambda_u$ in the normalized problem. We have $D(0)=0$ and $D''(w)\ge1/2$ for $0\le w\le Z$ by shrinking $\epsilon_B$, since the leading second derivative is at least one. Thus
\[
            (D(w)/w)'=\int_0^1 t D''(tw)dt\ge1/4 .
\]
Integrating in $u$ and applying the chain rule gives (35.1) including its continuous limit at zero. Moreover $D'(0)>0$ by (35.2) for the normalized prefix, so $\lambda$ decreases strictly for $u p(v)>0$ throughout $[0,Z]$. The sharp inequality follows from the equivalence in 31.3 on the untrapped part.

By the propagated mass constraint $m\ge0$ and (35.4) gives $\lambda_u\le0$. Hence the minimum on $\mathcal D_B$ occurs on $u=B$, including the flat part. From (35.2) its value is
\[
                  1-\frac B{1-B}(e^z-1)+O_B(\epsilon)
\]
by integration and $p(1)=1$. The minimum is continuous by compactness. It starts positive and ends strictly negative at $Z$. At any zero a minimizing label has $p>0$, so strict decrease at that label excludes any later nonnegative minimum. This proves uniqueness of the crossing and the stated error in $z_*$ by the derivative of the leading term. At a negative value the other expansion is negative since $r_u=-a<0$. The crossing and the trapped spheres occur at positive radius in the regular rectangle.

Finally if $z>Z$, choose a prefix with $p(v)=Z/z$ by continuity. In the normalized solution on it the effective parameter is $Z$, and $\lambda(B,v)<0$ by the same leading formula at that endpoint. This prefix is regular and determined irrespective of evolution farther out. It precludes a strictly untrapped solution on the whole region and supplies the claimed trapped sphere. The argument applies unchanged if the datum being scaled is $r\phi_v$.

**HEURISTIC limitation.** The estimates depend on $1-B$. They give no order on rays for which the center has already received part of the pulse. A finite untrapped region is not sufficient for unlimited escape.


