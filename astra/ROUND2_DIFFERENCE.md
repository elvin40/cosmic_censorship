# 12.0 A quantitative restriction on two exceptional continuations

**PROVED.** Natural logarithms are used throughout.

## 12.1 Terminal geometry

Use the real uncharged Einstein massless scalar model and the first-order equations (1) in [Section 1.2](LEMMA_1_STRIP.md). In this file $R$ is the radius on the distinguished incoming ray $v=0$. On the initial outgoing cone $R=R_0$ use the physical coordinate $v=r-R_0$ to its right. Thus $\lambda=r_v=1$ initially. We use $a=r_R$, $F=1-2m/r$, $\kappa=\lambda/F$, $\zeta=-r\phi_R$, $\theta=r\phi_v$.

Fix $R_0,v_1>0$. Consider two solutions with the same inner data $r=R$, $a=1$, $m=m_0(R)\ge0$, $\zeta=b(R)$ and $\kappa=K(R)>0$ on $v=0$. Assume that for every $R>0$ down to zero and $0\le v\le v_1$ they are untrapped, with positive $a,\lambda,F$, and solve (1). Work on closed subrectangles with $R>0$. Continuous unknowns and continuous derivatives in just the directions of the first-order equations suffice. Bounds on the top edge are allowed in the constants. Define
\[
 t=\log(R_0/R),\qquad G(t)=\log(K(R_0)/K(R))=\int_0^t b(R_0 e^{-s})^2 ds,\qquad
 B(t)=\max_{0\le s\le t}(s-G(s)).
\]
We use $s$ also as an argument for quantities at radius $R_0e^{-s}$. Assume $G(t)\to\infty$.

**Theorem 12.** Write $K_*=K(R_0)$ and $N=1+t+G(t)$. For all sufficiently large $t$, put
\[
 h=\frac{R_0}{K_*}e^{-B(t)}N^{-5}.
\]
Then for the two initial profiles,
\[
 \left(h^{-1}\int_0^h|\theta_1(R_0,v)-\theta_2(R_0,v)|^2\,dv\right)^{1/2}
 \le C K_* e^{-G(t)}\sqrt N .                                      \tag{12}
\]
A more useful version for slow growth follows. If $0<p<1$, $C_0\ge1$ and at a sequence of times $t\to\infty$
\[
 G(t)-G(s)\le p(t-s)+\log C_0\qquad(0\le s\le t),                 \tag{13}
\]
then on that sequence one can instead take $h=cR/K(R)$ and the right side $C_c K(R)$, for all sufficiently small fixed $c>0$. Here $C_c$ may also depend on $p,C_0$. Constants can be chosen uniformly for common bounds on the initial profiles and inverse initial $F$ in a fixed right neighborhood. There is no genericity assumption.

## 12.2 Mass and lapse control for either solution

Write $S=R_0e^{-s}$, $X=hK(S)/S$, $L=1+\log(1/X)$. The following proof works whenever
\[
 \sup_{[0,t]}X\ll1,\qquad
 J=\int_0^t X L(1+b^2)\,ds\ll1,                                 \tag{14}
\]
with smallness depending only on the top bounds and $R_0$. Work first under $1/2\le\kappa/K\le2$. This holds strictly at the top for small $h$ since $\kappa=1/F$ and $m_v=F\theta^2/2$ there. All suprema on a slice and root mean squares below concern $[0,h]$. In estimates $C$ may increase from one line to the next.

At each slice change coordinate by $dV=\kappa(S,v)dv$. Its new width $H$ is between $hK/2$ and $2hK$. Since $16H<S$, [Theorem 1](LEMMA_1_STRIP.md) applies from this slice down to inner radius $16H$. This step needs only nontrapping on the smaller radii, not the bootstrap there. Its proof differentiates only in the directions assumed in 12.1. The mass bound gives
\[
 0\le m-m_0\le C h K L,\quad
 \|\theta\|_{\rm rms}\le C K\sqrt L .
\]
The second estimate uses $\int\theta^2\le2\sup\kappa\,[m(S,h)-m_0]$. Integrating the $v$ equations and using $0<F\le1$ gives
\[
 0\le(r-S)/S\le 2X,\quad 1\le a\le e^{2X},\quad
 |F-F_0|\le C XL,\qquad |\zeta-b|\le C X\sqrt L .
\]
Indeed $(\log a)_v=\kappa(1-F)/r$ and $\zeta_v=a\theta/r$. Consequently
\[
 |\partial_s\log(\kappa/K)|=\left|b^2-\frac{S\zeta^2}{ra}\right|
                   \le C X L (1+b^2).
\]
This closes the bootstrap by integration under (14), using continuity on the finite rectangle.

## 12.3 Difference estimate

Use $\Delta$ for subtraction. Let $d(s)=\|\Delta\theta\|_{\rm rms}$ and let
\[
 z=\|\Delta\log\kappa\|_\infty,\quad
 y=\|\Delta F\|_\infty,\quad
 w=\|\Delta a\|_\infty+\|\Delta r\|_\infty/S,\quad
 D=d/K .
\]
These symbols are local to the proof. On a slice, integrating in $v$ from identical left data yields
\[
 w\le C X(z+y+w),\qquad
 y\le C w+C X(\sqrt L D+L z),\qquad
 \|\Delta\zeta\|_\infty\le C X(D+\sqrt L w).                     \tag{15}
\]
For the first estimate subtract $r_v=\kappa F$ and $(\log a)_v=\kappa(1-F)/r$, using $|\Delta\kappa|\le2K z$ and bounded $a$. For the second use $2m/r=1-F$ and integrate $\theta^2/(2\kappa)$. The difference of squares has integral at most $C h K\sqrt L\,d$ by Cauchy–Schwarz, and the reciprocal difference is at most $Cz/K$. The last estimate follows by subtracting $\zeta_v=a\theta/r$. Absorption for small $X$ gives
\[
 w\le C X(z+X\sqrt L D),\qquad y\le C X(\sqrt L D+L z).
\]
On the top edge $z(0)\le C h d(0)$ by subtracting $m_v=F\theta^2/2$ with identical initial mass. More explicitly the mass difference is bounded by $C h d(0)+C h\sup|\Delta m|$ before absorption.

Set $W=XL(1+b^2)$. From $\partial_s\log\kappa=-S\zeta^2/(ra)$, (15), and $|\zeta|\le |b|+C X\sqrt L$,
\[
 z(s)\le z(0)+C\int_0^s W(\sigma)(z(\sigma)+D(\sigma))\,d\sigma .
\]
Since $K$ is nonincreasing in $s$, multiplying by $K(s)$ and applying the scalar integral majorant inequality gives
\[
 \sup_{s\le t} K(s)z(s)\le C(h+J)\sup_{s\le t}d(s).
\]
We also need the integral with $|b|$. Simply using the supremum here would cost a large time factor. Instead use the same inequality before taking the supremum:
\[
 K(s)z(s)\le C d_{\max}
 \left(h e^{-G(s)}+\int_0^s e^{G(\sigma)-G(s)} W(\sigma)\,d\sigma\right),
 \qquad d_{\max}=\sup_{s\le t}d(s).
\]
This follows by the integrating factor $e^{C\int W}\le e^{CJ}$ applied to the inequality for $z$. Subtracting $\partial_s\theta=-S\kappa F\zeta/r$ gives
\[
 \|\partial_s\Delta\theta\|_{\rm rms}
 \le C[(1+|b|)K z+W d] .
\]
Here (15) bounds all terms involving $y,w,\Delta\zeta$, and $X L$ is bounded. Thus it suffices that
\[
 I=\int_0^t(1+|b(s)|)
 \left(h e^{-G(s)}+\int_0^s e^{G(\sigma)-G(s)}W(\sigma)d\sigma\right)ds
\]
be small as well. For $C(I+J)<1/4$ we have $d_{\max}\le d(0)+d_{\max}/4$ and $d(0)\le d(t)+d_{\max}/4$. Hence $d(0)\le 2d(t)\le C K(R)\sqrt{L(t)}$.

## 12.4 The two width choices

For (12), $X\le N^{-5}$, $L\le 1+5\log N+G(t)+B(t)\le C N$, so $J\le C N^{-3}$. By Cauchy–Schwarz $\int_0^t(1+|b|)\le C N$, whence $I\le C N(h+J)=o(1)$. This proves (12).

Under (13), $X(s)\le c C_0e^{-(1-p)(t-s)}$, while $L(s)\le1+\log(1/c)+t-s$. On a backward unit block $j\le t-s\le j+1$ the integral of $1+b^2$ is at most $1+p(j+1)+\log C_0$. Consequently
\[
 \int_0^t W(s)(1+t-s)\,ds\le C_{p,C_0} c(1+|\log c|).
\]
For the inner integral in $I$ interchange the order. The tail integral from $\sigma$ to $t$ of $1+|b|$ is at most $C_{p,C_0}(1+t-\sigma)$ by (13) and Cauchy–Schwarz. The initial term is at most $C h(1+t)$, which tends to zero since $h\le C c e^{-(1-p)t}$. This proves the second assertion by first fixing small $c$, then taking large $t$.
