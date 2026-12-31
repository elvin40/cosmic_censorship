# 1.0 A bound on pulse variance in the absence of trapping

**PROVED.** This label covers Theorem 1 and its derivation. All logarithms are natural.

## 1.1 Problem and result

Use the four-dimensional spherically symmetric Einstein equations
$\mathrm{Ric}=2\,d\phi\otimes d\phi$ with a real massless wave $\Box_g\phi=0$. There is no charge or cosmological constant. There is no genericity restriction. Use smooth solutions on closed rectangles, with one-sided derivatives allowed at the edges. The two future coordinates are $u=-R$ and $v$. Write
\[
 g=-4a\kappa\,du\,dv+r^2d\omega^2,\quad
 a=r_R>0,\quad \lambda=r_v=\kappa F,\quad
 F=1-2m/r,\quad \theta=r\phi_v,\quad \zeta=-r\phi_R .
\]
Here the cross term is the symmetric line element, $r,\kappa>0$, and $m$ is the Hawking mass. Use the gauge
\[
 r(R,0)=R,\qquad \kappa(R_0,v)=1,\qquad
 16w\le R\le R_0,\quad 0\le v\le w .
\]
Take $w>0$. Thus $w$ is the integral of the original $\kappa\,dv$ on the initial edge. Set $L=\log(R_0/w)$. Assume $m(R,0)\ge0$ throughout. Assume $\lambda\ge0$ throughout, allowing marginal spheres.

**Theorem 1.** There is a constant $A$ with
\[
 |A|\le\sqrt{(L-\log16)/2},\qquad
 \left(\frac1w\int_0^w|\theta(R_0,v)-A|^2\,dv\right)^{1/2}\le10.
\]
In particular the standard deviation is at most 10. The mass increment satisfies
\[
 D(R_0):=m(R_0,w)-m(R_0,0)
 \le \tfrac w2\left(10+\sqrt{(L-\log16)/2}\right)^2 .
\]
If either bound on standard deviation or mass fails, a smooth rectangle with the other geometric hypotheses must contain a strictly trapped sphere. This is conditional on reaching the indicated inner radius with the stated regularity. No extension principle, regular center or asymptotic end is assumed.

## 1.2 Reduced equations

We use
\[
 a_v=2a\kappa m/r^2,\quad
 \kappa_R=\kappa\zeta^2/(ra),\quad
 m_v=\theta^2/(2\kappa),\quad m_R=F\zeta^2/(2a),\quad
 \theta_R=\kappa F\zeta/r,\quad \zeta_v=a\theta/r.                 \tag{1}
\]
For verification, with $H=4a\kappa$, the two base Christoffels of $-Hdu\,dv$ are $(\log H)_u,(\log H)_v$ in slots $u,uu$ and $v,vv$. The additional symbols for sphere indices are the unit sphere symbols,
$\Gamma^i_{Aj}=r_A\delta^i_j/r$ and $\Gamma^A_{ij}=-r g^{AB}r_B\sigma_{ij}$, where $\sigma$ is the unit sphere metric and capitals denote the base. Substitution into the Ricci contraction gives base components
$\mathrm{Ric}^{base}_{AB}-2(r_{AB}-\Gamma^C_{AB}r_C)/r$ and sphere components
$(1-|\nabla r|^2-r\Box_{base}r)\sigma_{ij}$, with mixed components zero. Here the base has only $\mathrm{Ric}^{base}_{uv}=-(\log H)_{uv}$ and its transpose. Since $|\nabla r|^2=F$ and $\Box_{base}r=-4r_{uv}/H$, the angular equation gives $a_v$ in (1). The $uu$ constraint gives $\kappa_R$. The $vv$ constraint is $\lambda_v-(\log H)_v\lambda=-\theta^2/r$. Inserting $\lambda=\kappa F$ and $a_v$ gives $m_v$ without dividing by $F$. Differentiating $\kappa F=r_v$ in $R$ and using $a_v$ gives $m_R$. The wave equation is $r\phi_{uv}=-r_u\phi_v-r_v\phi_u$, giving both scalar equations.

Conversely these identities suffice. The two proposed derivatives of $\phi$ have equal cross derivatives by (1), so integrate on the rectangle. For the remaining component, differentiate $(\log a)_v=2\kappa m/r^2$ in $R$ and $(\log\kappa)_R=\zeta^2/(ra)$ in $v$. The terms proportional to $\zeta^2$ cancel, leaving
$(\log H)_{Rv}=-4a\kappa m/r^3+2\zeta\theta/r^2$.
This gives $\mathrm{Ric}_{uv}=2\phi_u\phi_v$. The other computations reverse.

## 1.3 A mass budget going backwards

Put $s=\log(R/(16w))$, $S=L-\log16$, $x=w/R=e^{-s}/16$. Subscripts 0 on functions below mean the edge $v=0$. Since $m_v\ge0$ and $F\ge0$, we have $0\le F\le1$. By (1), $\kappa\le1$, so
\[
 R\le r\le R+w,\qquad
 1\le a=\exp\int_0^v\kappa(1-F)/r\,dv'\le e^x\le1.07 .
\]
Throughout this proof integrations in $s$ go towards the initial edge. Differentiating $D=\int_0^w\theta^2/(2\kappa)\,dv$ gives
\[
 D_s=\int_0^w\frac Rr\left(\theta F\zeta-
              \frac{\theta^2\zeta^2}{2\kappa a}\right)dv
 \le\int_0^w\frac{R\kappa aF^2}{2r}\,dv\le 0.535w .
\]
The inequality maximizes a quadratic in $\theta\zeta$. At $s=0$ we have $2D\le17w$. Consequently
\[
 2D\le(17+1.07s)w,\qquad |F-F_0|\le(18+1.07s)x .               \tag{2}
\]
Indeed the contribution of the mass difference is at most $2D/R$, and that from the radius difference at fixed $m_0$ is at most $w/R$.

## 1.4 Dependence of the lapse on the ray

At fixed $v$ write $c=\sqrt{R/(ra)}$, $z=c\zeta$, $b=\zeta_0$, $e=z-cb$. Then
\[
 \kappa_s=\kappa z^2,\quad (\kappa_0)_s=\kappa_0 b^2,\quad
 c^{-2}\le(1+x)e^x\le1.14,\quad 0\le1-c^2\le 2x.
\]
For the last estimate use $1-e^{-x}\le x$ and $1-1/(1+x)\le x$. By integrating $\zeta_v$ and using $\int\theta^2\,dv\le2D\le R+w$,
\[
 |e|\le|\zeta-b|\le1.07\sqrt{w(R+w)}/R\le1.11\sqrt x .
\]
Unless indicated otherwise all subsequent integrals run from $0$ to $S$ in $s$. We have
\[
 \int\kappa_0 b^2\le1,\qquad \int\kappa z^2\le1,\qquad
 \int\kappa b^2\le 2(1.14)(1+1.11^2/16)<2.5 .
\]
For $h=\kappa-\kappa_0$ we have $h_s=b^2h+\kappa(z^2-b^2)$ and $h(S)=0$. The backwards integrating factor from $t$ to $s\le t$ is $\exp(-\int_s^t b^2)\le1$. Thus
\[
 |h(s)|\le\int_s^S\kappa(2xb^2+2|b e|+e^2)\,dt
 \le 5x(s)+2(1.11)\sqrt{2.5x(s)}+1.11^2x(s)
 \le 5.3\sqrt{x(s)} .
\]
Here $\int_s^S x(t)\,dt\le x(s)$. Also $|h|\le\kappa+\kappa_0$, so
\[
 \int |hb|\le
 \left(\int(\kappa+\kappa_0)b^2\right)^{1/2}
 \left(\int 5.3\sqrt x\right)^{1/2}
 \le\sqrt{3.5\cdot5.3/2}<3.05.                                 \tag{3}
\]
In particular no positive uniform lower bound for $F$ or $\kappa$ entered this estimate.

## 1.5 Extracting the constant mode

Set $A=\int\kappa_0 F_0 b\,ds$. Since $(\kappa_0^2)_s=2\kappa_0^2 b^2$, Cauchy–Schwarz gives $|A|\le\sqrt{S/2}$. From (1),
\[
 |\theta(S,v)-\theta(0,v)-A|
 \le\int\bigl(\kappa|\zeta-b|+
    \kappa|b|(19+1.07s)x+|hb|\bigr)\,ds .
\]
Here the first argument of $\theta$ denotes $s$. The three terms are bounded by $1.11/2$, by
$\sqrt{2.5}\,(19/\sqrt2+1.07/2)/16<1.39$
and by $3.05$. The middle estimate uses (2), $|R/r-1|\le x$, and the $L^2(0,\infty)$ norms of $e^{-s}$ and $s e^{-s}$. The normalized initial-in-$s$ norm of $\theta(0,\cdot)$ is at most $\sqrt{17}$. The triangle inequality gives the claimed 10. The mean minimizes squared distance to constants by expansion of the square. Finally $2D(R_0)=\int\theta(S,v)^2\,dv$ in the chosen gauge. A failure of nonnegative $\lambda$ is strict trapping since $r_u=-a<0$. This proves the result.
