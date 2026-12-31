# 41. Transmission of a derivative tail in a nonlinear charged interior

## 41.1. Statement

**PROVED under cited inputs.** Theorem 41. Work in spherical symmetry for Einstein–Maxwell with constant charge \(e\ne0\) and a neutral real massless scalar. Take a smooth solution up to its event horizon in regular coordinates on finite slabs. Assume the characteristic hypotheses of Luk–Oh I, Theorem 5.1, with \(s=3\), \(0<|e|<M\), in their gauges (5.11), (5.13). Use their \(u,v\) coordinates. In particular \(v\ge1\), the event horizon is \(u=-\infty\), and \(g=-H\,du\,dv+r^2d\omega^2\) with \(H=\Omega^2\). Put
\[
 \theta=r\partial_v\phi,\quad \zeta=r\partial_u\phi,\quad
 A(v)=v^4\theta(-\infty,v),\qquad r_\pm=M\pm\sqrt{M^2-e^2}.
\]
Assume \(A\) bounded. On \(u\le-U\), for a sufficiently large fixed \(U\), the following hold.

1. \(|\theta|\le C v^{-4}\). If \(A(v)\ge a>0\) eventually, then \(\theta\ge c v^{-4}\) for all sufficiently large \(v\), uniformly. Both signs may be reversed.
2. Suppose in addition to boundedness that
   \(\sup_{|h|\le D}|A(v+h)-A(v)|\to0\) for each finite \(D\). No sign is required here. Then for each fixed \(u\le-U\),
   \[
   v^4\theta(u,v)=\tfrac12(r_+/r_-+r_-/r_+)\,A(v)+o(1).
   \]
   The error is uniform on compact \(u\)-intervals in this range.

**CITED.** [Luk–Oh I](https://arxiv.org/pdf/1702.05715), Theorem 5.1 and (5.1)–(5.4), opened, provide the geometric estimates used below. The pointwise bounds in part 1 have close precedent in [Van de Moortel](https://arxiv.org/pdf/2510.07431), Lemma 7.1 and the proof of Theorem 3.8, (7.8)–(7.10), opened. We supply an argument independent of that lemma. No claim of priority is intended.

## 41.2. Proof

Write \(\tau=u+v\), \(b=|u|\), \(\nu=r_u\), \(\lambda=r_v\), \(c_+=2\kappa_+>0\), \(k=2\kappa_->0\). Let \(R(\tau)\) denote the reference Reissner–Nordström radius, with \(R(-\infty)=r_+\), \(R(\infty)=r_-\). By the cited estimates, on \(u\le-U\) for \(U\ge1\) sufficiently large, \(r\) is bounded above and away from zero. Indeed the error is \(O(v^{-3}+b^{-2})\) at large \(v\), and for bounded \(v\) use continuity at the positive-radius event horizon, shortening the initial segment if necessary. Also \(H\asymp-4R'(\tau)\), hence \(H\asymp e^{c_+\tau}\) for \(\tau\le0\) and \(H\asymp e^{-k\tau}\) for \(\tau\ge0\). We have \(|\phi_v|\le Cv^{-3}\), \(|\lambda-R'|\le Cv^{-3}\), and
\[
 |\nu-R'|\le C
 \begin{cases}e^{c_+\tau}v^{-3}&\tau\le0,\\ b^{-3}&\tau\ge0.\end{cases}
\]
The constants below can be fixed before increasing \(U\) further. The scalar wave equation
\(\partial_u(r^2\phi_v)+\partial_v(r^2\phi_u)=0\)
and the outgoing null constraint give
\[
 \theta_u=-\lambda\zeta/r,\qquad \zeta_v=-\nu\theta/r,\qquad
 (\lambda/H)_v=-r\phi_v^2/H.
\]
For \(\tau\ge0\) the last identity integrated from \(v=b\) gives
\[
 |\lambda|\le C e^{-k\tau}+C\int_b^v e^{-k(v-w)} w^{-6}\,dw
 \le C(e^{-k\tau}+v^{-6}).
\]
On \(w\le v/2\) use exponential smallness and \(\int_1^\infty w^{-6}dw<\infty\). On \(w\ge v/2\) integrate the exponential.

Fix a finite cutoff \(V_0\ge1\). Let \(N(x)\) be the supremum of \(v^4|\theta|\) over \(u\le-U,\ 1\le v\le V_0,\ \tau\le x\). This nondecreasing function is bounded for each cutoff by the preliminary \(v^{-3}\) bound. At \(v=1\), \(|\zeta(u,1)|\le Ce^{-c_+b}\) by the exponential coordinate relation (5.8) and the regular data. For \(v\le V_0\), integrate \(\zeta_v\) to obtain
\[
 |\zeta(u,v)|\le C(1+N(\tau))
 \begin{cases}
 e^{c_+\tau}v^{-4}&\tau\le0,\\
 b^{-4}&\tau\ge0 .
 \end{cases}
\]
In the first case use \(\int_1^v e^{c_+(w-v)}w^{-4}dw\le Cv^{-4}\) by the same split, and \(e^{-c_+b}=e^{c_+\tau}e^{-c_+v}\). In the second case start with this estimate at \(v=b\), then use
\(\int_b^\infty(e^{-k(w-b)}+b^{-3})w^{-4}dw\le Cb^{-4}\).
Consequently
\[
 v^4|\theta_u|\le C(1+N(\tau))K(\tau),\qquad
 K(x)=
 \begin{cases}
 e^{c_+x}&x\le0,\\
 e^{-kx}(1+x)^4+(1+x)^{-2}&x>0.
 \end{cases}
\]
Indeed \(v/b\le1+\tau\) and \(v\ge1+\tau\) on the positive side. Integration from \(u=-\infty\) and a supremum give
\[
 1+N(x)\le 1+\sup |A|+C\int_{-\infty}^x (1+N(y))K(y)\,dy .
\]
The right side has derivative bounded by itself times \(CK\) almost everywhere. Its limit at \(-\infty\) is \(1+\sup |A|\). Integration of its logarithmic derivative gives a bound independent of the cutoff since \(K\) is integrable. Thus the \(\theta,\zeta,\theta_u\) bounds hold without cutoff with \(1+N\) absorbed into the constants.

For the lower bound choose \(T<0\) sufficiently negative that on \(\tau\le T\)
\[
 |v^4\theta-A(v)|\le C\int_{-\infty}^T K(y)\,dy<a/2 .
\]
Take \(v_0\) large so that \(\theta\ge (a/2)v^{-4}\) there for \(v\ge v_0\). On this same range \(-\nu\asymp e^{c_+\tau}\) by increasing \(v_0\). At \(\tau=T\), \(v=b+T\), \(\zeta\) is positive for all sufficiently large \(b\). Indeed its value at \(v_0\) is \(O_{v_0}(e^{-c_+b})\), its derivative thereafter is positive up to this line, and the last unit of integration contributes at least \(c_T v^{-4}\). On \(\tau\ge T\) we have \(\nu<0\) by the incoming null constraint \((\nu/H)_u=-r\phi_u^2/H\) starting at the event horizon side (take a finite point with \(\tau<T\) on the same large \(v\) slice). Also \(\lambda<0\) on \(\tau=T\) for large \(b\) since \(R'(T)<0\), and hence throughout \(\tau\ge T\) by the outgoing constraint. Increase \(U\) so that all these large \(b,v\) conditions hold in \(\tau\ge T\). The two scalar transport equations now have nonnegative off-diagonal coefficients. On the compact past characteristic triangle of each point down to \(\tau=T\), both components stay positive. Otherwise at the earliest zero in \(\tau\), integration along the corresponding characteristic gives at least the strictly positive initial value. Hence \(\theta\ge(a/2)v^{-4}\) there too. This proves part 1.

For part 2 define
\[
 P(x)=\tfrac12(r_+/R(x)+R(x)/r_+),\qquad
 Q(x)=\tfrac12(r_+/R(x)-R(x)/r_+).
\]
These satisfy \(P'=-(R'/R)Q\), \(Q'=-(R'/R)P\) and \((P,Q)(-\infty)=(1,0)\). Fix \(B>0\) and \(T<0\). Take the triangle \(u'\le B-v,\ v'\le v,\ u'+v'\ge T\). All its points have \(v'\ge v-(B-T)\), so as \(v\to\infty\) it lies in the stated domain. Compare the pair \(v^4(\theta,\zeta)(u',v')\), with the multiplier \(v^4\) held constant, to \(A(v)(P,Q)(u'+v')\). At \(\tau'=T\) their difference in maximum norm is at most \(Ce^{c_+T}+o_{B,T}(1)\). This follows from the estimates for \(\theta_u,\zeta\), the bounded-shift hypothesis, \(v/v'\to1\), and \(r_+-R(T)=O(e^{c_+T})\). The constant in the limiting bound is independent of \(T\).

On the triangle both transport coefficients converge uniformly to \(-R'/R\) at the corresponding \(\tau'\) by the cited estimates. The comparison pair is uniformly bounded. Integrating the difference equations up to \(\tau'=x\), the maximum \(E(x)\) of both absolute errors on that slice satisfies
\[
 E(x)\le Ce^{c_+T}+o_{B,T}(1)
       +\int_T^x (|R'(y)|/R(y)+o_{B,T}(1)) E(y)\,dy .
\]
Here the additive small term includes the integrated coefficient error times the bounded comparison pair. The integration variable is \(\tau'\) on either characteristic. The logarithmic derivative argument above bounds \(E(B)\) by the initial and additive bound times \(\exp(\log(r_+/r_-)+o_{B,T}(1))\), since \(R\) decreases. First send \(v\to\infty\), then \(T\to-\infty\). Thus \(v^4\theta(B-v,v)-P(B)A(v)\to0\). Integrating the \(\theta_u\) bound from \(B-v\) to any larger \(u\le-U\) costs at most \(C\int_B^\infty K\) in the scaled variable. Let \(B\to\infty\) and use boundedness of \(A\) to conclude part 2.

## 41.3. Normalization and area coefficient

**PROVED under cited inputs.** Part 3 of Theorem 41. Let \(w\) be the horizon gauge \(r_w/(1-\mu)=1\) with the horizon limits and assumptions of Luk–Oh I, Proposition B.1 (opened). If
\[
 \lim_{w\to\infty}w^4 r\phi_w(-\infty,w)=A_*,
\]
then \(A(v)\to A_*\). On every fixed early ray \(u\le-U\) we have
\[
 \lim_{v\to\infty}v^8 r r_v(u,v)
   =-\frac{A_*^2}{2\kappa_-}
       \left(\frac{r_+/r_-+r_-/r_+}{2}\right)^2 .
\]
The same limit holds uniformly on any compact connected \(u\)-interval containing such a ray where \(r\) is bounded above and away from zero and \(H\le Ce^{-kv}\) uniformly for all large \(v\).

Proof. Let \(Y\) be the regular transverse coordinate denoted by \(U\) in Luk–Oh. Put \(F=-2g(\partial_Y,\partial_w)\) on the event horizon. Then \(F=-4r_Y>0\). The mixed equation \((r r_Y)_w=-F(1-e^2/r^2)/4\) gives
\[
 (\log F)_w=(1-e^2/r^2-r_w)/r\longrightarrow c_+,
\]
using \(r_w\to0\) by the limiting mass and radius in this gauge, and \(r_+r_-=e^2\). In (5.11) the same transverse coordinate gives \(F=C_0 e^{c_+v(w)}v'(w)\) for a constant \(C_0>0\). Therefore
\[
 v'(w)=F(w)\left(C_0 e^{c_+v(1)}+c_+\int_1^w F(t)\,dt\right)^{-1}\to1.
\]
Indeed both numerator and denominator diverge and the ratio of their derivatives tends to one. Thus \(v/w\to1\), and the chain rule proves the claim on \(A\).

Fix the early ray. By Luk–Oh I, Theorem 5.1 with (5.10), \(r\to r_0>0\) and \(e^{kv}H\to H_0>0\) on it. By part 2, \(v^4\theta\to D=P(+\infty)A_*\). Integrate the null constraint for \(\lambda/H\). Its source magnitude is \(\theta^2/(rH)\). The integral of this magnitude from 1 to \(v\), divided by \(e^{kv}v^{-8}\), tends to \(D^2/(kr_0 H_0)\). To see this, the derivative ratio tends to this constant and the denominator is eventually increasing to infinity, so integrate the two derivative inequalities with any fixed positive tolerance. The initial term is negligible and multiplying back yields \(v^8r\lambda\to-D^2/k\). Finally \((rr_v)_u=-H(1-e^2/r^2)/4\), so its integral over the stated interval is uniformly \(O(e^{-kv})\). This proves the compact-interval assertion.

**CITED.** [Gautam](https://arxiv.org/pdf/2412.17927), Theorems 1.15 and 10.17, (1.10) and (10.126), opened, provide the derivative limit in the \(w\) normalization for the smooth compact scalar data of Section 42.

## 41.4. Scope

**HEURISTIC.** The main use for Section 42 is part 1. A change of horizon gauge with bounded derivative and inverse derivative suffices for that application. Such bounds alone do not imply the bounded-shift condition in part 2. This proof uses the neutral scalar transport equations and makes no inference for charged scalar matter or vacuum Kerr. Six fresh keyword queries targeted arXiv, GitHub, Zenodo, Hexagon, Physics Commons and alphaXiv before writing this argument.
