# 11.0 Sharp concentration in complete spacetimes

**PROVED.** This label covers Theorem 11 and its proof.

## 11.1 Main result

Use four-dimensional spherical Einstein gravity with a neutral real massless scalar, $\mathrm{Ric}=2d\phi\otimes d\phi$. There is no genericity or perturbation assertion. On a regular outgoing cone from the center take two spheres of radii $r_1<r_2$, and write
\[
            d=r_2-r_1,\qquad D=m_2-m_1,\qquad \delta=d/r_2 .
\]

**Theorem 11.** In the class of smooth globally hyperbolic spacetimes with regular center, smooth asymptotically flat Cauchy data as in 9.3, causal geodesic completeness in both directions and complete future null infinity as in 9.5, consider solutions with global double-null domain $-\infty<u\le v<\infty$, center $u=v$, $r_u<0<r_v$ off the center. Then
\[
          \limsup_{\delta\downarrow0}
          \frac{D}{d\log(1/\delta)}=\frac14 .
\]
The limsup ranges over solutions and annuli. The lower sequence can have $\sup 2m/r\to0$ and no black hole region. The initial cones in that sequence have complete outgoing generators. In the convention $\eta=2D/r_2,\ \delta'=d/r_1$ the corresponding leading ratio $\eta/[\delta'\log(1/\delta')]$ is $1/2$.

The upper criterion of Theorem 6 applies more broadly to data supplied only on a pair of null segments. The lower result here shows that even requiring a smooth center and complete asymptotically flat examples cannot save a universal linear mass-versus-width trapping criterion.

## 11.2 Upper bound

On each outgoing cone the constraint gives nonnegative mass by integration from the regular center, where $m=0$. Follow the ingoing ray of the inner sphere to radius $d$ for $\delta<1/2$. This occurs before it meets the axis by the domain and sign hypotheses. Use its radius as $R$ in the rectangle between the ingoing rays of the two spheres. Then $r_R>0$, and Theorem 5 with $R_0=r_1$, $c=1$ applies. It gives the upper limit since $\log(r_1/d)=\log(1/\delta)+o(1)$.

## 11.3 Smooth data for reflection

Fix a smooth function $\chi:\mathbb R\to[0,1]$ zero for $t\le0$, one for $t\ge1$. For example on $(0,1)$ take $\exp(-1/t)/(\exp(-1/t)+\exp(-1/(1-t)))$. Let $T\to\infty$, $B=\sqrt T$, and set
\[
 b_T(t)=\frac{\chi(t)\chi(T+1-t)}{\sqrt{2(B+t)}}\quad(t>0),
 \qquad b_T(t)=0\quad(t\le0),\qquad
 f(s)=\int_{\log s}^{\infty}b_T(t)\,dt .
\]
Extend $f$ constantly to zero. It vanishes for $s\ge e^{T+1}$ and is constant for $s\le1$. The identities $sf'(s)=-b_T(\log s)$ and $s^2 f''(s)=(b_T-b_T')(\log s)$ give $\epsilon=O(B^{-1/2})$ in Theorem 8. Take the solutions of Theorems 8–10 for all sufficiently large $T$. In particular they have $\sup\mu=O(1/B)$.

In the exterior quadrant of Theorem 8 restrict to $1\le R=x\le e^T$, $0\le v=y\le d_0=1/100$. Use the notation $a=r_R,\kappa=r_v/F,\zeta=-r\phi_R,\theta=r\phi_v$ of Section 1.2. On $R=1$ the flat square gives $m=0,\theta=0,\kappa=1,r=1+v$. On $v=0$ the data give $r=R,\zeta=b_T(\log R)$. Thus the hypotheses of the calculation below are intrinsic to the joined solution.

## 11.4 Mass of the annulus

Write $t=\log R$, $K(t)=\sqrt{(B+t)/B}$. At $v=0$ the lapse equation integrates to
\[
 \kappa(t,0)=\exp\int_0^t b_T^2=K(t)(1+O(1/B)),\quad 0\le t\le T ,
\]
since the squared profile differs from $1/[2(B+t)]$ only for $t<1$ on this range. We give uniform error estimates for all $v\le d_0$.

Bootstrap $\kappa\le2K$. Since $0<F\le1$, $R\le r\le R+2d_0 K$, and $1\le a\le\exp(2d_0 K/R)<1.03$ by integrating $a_v/a=\kappa\mu/r$. By 8.5, $|\zeta|=a|p|\le C/\sqrt B$ here since $R\ge v$. Hence
\[
 |\theta_t|\le C K/\sqrt B,\qquad
 |\theta|\le CtK/\sqrt B,\qquad
 |\zeta-b_T|\le C tK e^{-t}/\sqrt B
\]
by (1) and the flat starting edge. It follows that
\[
 \left|(\log\kappa)_t-b_T^2\right|
 =\left|\frac{R\zeta^2}{ra}-b_T^2\right|
 \le C(1+t)^2e^{-t}/B .
\]
Indeed $|R/(ra)-1|\le4d_0 K e^{-t}$ and $K\le\sqrt{1+t}$. Integration gives $\kappa=K(1+O(1/B))$, improving the bootstrap from its strict starting value. The bound holds on the full strip by continuity.

For $1\le t\le T$, $K b_T=1/\sqrt{2B}$. In $\theta_t=(R/r)\kappa F\zeta$ use $\mu=O(1/B)$ and the estimates just obtained. They give
\[
 |\theta_t-1/\sqrt{2B}|\le
 C B^{-1/2}(B^{-1}+(1+t)^2e^{-t}).
\]
The integral over the omitted range $0\le t\le1$ of $|\theta_t|+1/\sqrt{2B}$ is $O(B^{-1/2})$. Thus $\theta(T,v)=T(1+o(1))/\sqrt{2B}$ uniformly.

Take the two spheres at $u=-e^T,\ v=0,d_0$. The initial outgoing cone starts at $v=u$, a regular vertex. Its two marked radii have $r_1=e^T$ and
\[
 d=\int_0^{d_0}\kappa F\,dv=d_0 K(T)(1+o(1)),\qquad
 D=\int_0^{d_0}\frac{\theta^2}{2\kappa}\,dv
     =\frac{d_0 T^2}{4B K(T)}(1+o(1)).
\]
We have $\log(r_2/d)=T+o(T)$ since $\log d=o(T)$. Therefore $D/(d\log(1/\delta))=T(1+o(1))/(4(B+T))\to1/4$. Finally $\delta'/\delta=r_2/r_1\to1$ and $\eta=2\delta D/d$, giving the second normalization. No bound uniform in the family on total mass or the size of the scalar's constant central value was used.
