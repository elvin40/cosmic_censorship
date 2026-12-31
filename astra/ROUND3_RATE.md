# 27.0 Large compactness on intermittent intervals

**PROVED.** The statements below use the round-two characteristic AC theory and its cited inputs. All logarithms are natural.

## 27.1 A signed geometric test

In the four-dimensional spherical real massless scalar problem with zero cosmological constant take $X$ from [20.1](ROUND2_AC.md) with smooth initial profiles, or $C^k$ through the vertex with $k\ge1$ as in [14.1](ROUND2_HIGHER.md). Suppose future null infinity is incomplete. Use its last cone $v=V$ as supplied by [Theorem 18](ROUND2_ESCAPE.md). Set $x=r(u,V)$ and $t=\log(x_0/x)$ on outgoing cuts from any fixed regular cut $x_0$. Use $r\in[0,x]$ on each such cut. Write
\[
 \mu=2m/r,\quad F=1-\mu,\quad a=r_x|_v=\exp\left(-\int_r^x\frac{\mu}{F}\frac{ds}{s}\right),
 \quad b=r_v,\quad j=\phi+r\phi_v/b,\quad Q=j-\phi.
\]
Thus $Q^2=(\mu+r\mu_r)/F$ by the mass equation. For $0<d<1$ define
\[
 L_d(r)=\int_0^1 y^{3-d} Q(yr)^2dy,\quad
 B_d=\frac{2\mu+|3\mu-Q^2|\min\{1/(2-d),3L_d/Q^2\}}F,
\quad
 P_d(t)=\max_{0<r\le x}\frac{xa}r(B_d-d).
\]
At $Q=0$ use the first argument of the minimum. For continuity at an interior zero with $L_d=0$, observe that then $\mu=0$. The input to this test is solely the radial mass ratio on the past cuts.

**Theorem 27.** Every such incomplete datum satisfies
\[
                 \inf_{T\ge0}\int_0^T[P_d(t)-(1-d)]dt>-\infty      \tag{27.1}
\]
for each $d$. No upper compactness gap uniform towards the last center is required. In particular the opposite condition for even one $d$ rules out a first singular center of the type required by incompleteness.

**CITED.** [An, Chen and Singh](https://arxiv.org/pdf/2610.20468), opened, equation (3) and Theorems 1.1–1.3. We use their differentiated transport equation and rederive it. Their Theorem 1.3 imposes a finite Doppler hypothesis for the $3/8$ threshold. Here we test a time integral with the Doppler exponent allowed to diverge. [An, Chen and He](https://arxiv.org/pdf/2612.33501), opened, Proposition A.1 and Appendix A, provide short small-variation AC existence and uniqueness, as specified in 20.2.

## 27.2 Controlling the derivative up to regular axes

On positive radii write $J=j_r=j_v/b$. The equation along a fixed incoming label, with radius increasing to the past, is
\[
           \frac{dJ}{d\log r}=-\frac{2\mu}{F}J+
                       \frac{(3\mu-Q^2)Q}{rF}.                    \tag{27.2}
\]
Indeed $j_x=-C Q$, $C=a\mu/(rF)$, $b_x=bC$, $Q_v=bJ-bQ/r$ and $C_v=ab(Q^2-2\mu)/(r^2 F)$ as in 22.3. Differentiate $j_x$ and divide by $b$, using $dr/dx=a$. On compact positive-radius parts with initial $v$ data of class $C^1$ the differentiation is valid by the integral equation for $j$, since $C,\phi$ have continuous $v$ derivatives. One can equally use the differentiated rectangle argument of 20.3.

For clarity we prove boundedness of $J$ on any compact regular prefix of the triangle from the original initial cone. Stop at any outgoing label strictly before the last center and allow $v$ through $V$. On that compact truncated triangle $Q,\mu$ are uniformly small at small $r$ by continuity and the axis values. Fix $\rho>0$ sufficiently small there. On $0<r\le\rho$ integrate (27.2) at fixed label down from $R$ equal to the smaller of $\rho$ and the initial radius at this label. The entry $J$ is bounded by regularity at positive radius and the initial $C^1$ profile including the vertex. First $|J|\le C/r$ by integrating the forcing $C/s$ against $(s/r)^{1/2}d\log s$ since $2\mu/F<1/2$ here. The identity
\[
                 Q(r)=r^{-1}\int_0^r s J(s)ds
\]
on each outgoing cut follows from $(rQ)_r=rJ$ and the regular center. Substitute this expression only for the last factor $Q$ in (27.2). Treat $3\mu-Q^2$ as a known coefficient. In the integrated equation for $J$ the linear part on the space with norm $\sup r^\alpha |J|$ has norm at most
\[
            \frac1\alpha\sup_{r\le\rho}
                  \left(\frac{2\mu}F+\frac{|3\mu-Q^2|}{F(2-\alpha)}\right).
\]
This uses $\int_r^R(r/s)^\alpha d\log s\le1/\alpha$ and the fact that the inner radial integrations stay on the prefix. For $\alpha=1,1/2$ these are contractions. The same iterates from zero converge in both norms by summing geometric differences, so the actual solution in the first space also satisfies the second bound. Thus $Q=O(\sqrt r)$ and $\mu=O(r)$ by the mass constraint. Equation (27.2) now has right hand side $O(\sqrt r)$, integrable against $d\log r$. This proves boundedness of $J$. Consequently $r^d J$ extends continuously with value zero on the axis. The argument only uses regular portions, with no uniform bound assumed between prefixes.

## 27.3 Estimate and continuation

On a cut put $D=r^d J$ and $A(t)=\sup|D|$. Integrating $(r^3 Q^3)_r=3r^3 Q^2 J$ and using also the formula for $Q$ gives
\[
  r^{d-1}|Q|\le A(t)\min\{1/(2-d),3L_d/Q^2\}.
\]
At a point of nonzero maximum, (27.2) and $dr/dt=-xa$ along fixed $v$ give
\[
              \partial_t|D|\le (xa/r)(B_d-d) A(t).
\]
The coefficient defining $P_d$ goes uniformly to $-\infty$ at the axis on compact prefixes because $a$ is positive there and $\mu,Q\to0$. Thus $P_d$ is continuous by maximization away from zero. The interval of $v$ labels shrinks. Multiply $D$ by $\exp(-\int_0^t(P_d+\eta))$, $\eta>0$. At a first contact of its absolute maximum with $A(0)+\eta$ the point is off the axis and the same label was present earlier. The derivative must be nonnegative, contradicting the preceding strict weighted bound. Let $\eta\downarrow0$. Hence
\[
 \mathrm{TV}_{[u,V]}j(u,\cdot)
 \le\frac{x_0^{1-d}A(0)}{1-d}
              \exp\int_0^t(P_d-1+d)ds .
\]
If (27.1) fails then arbitrarily short cuts have arbitrarily small variation. On one such cut extend the interval slightly beyond $V$ while retaining both smallness conditions, possible by regularity on the escaping ray at positive radius. Normalize the coordinate by twice radius and subtract the vertex scalar, a symmetry. The local theorem cited in 27.1 gives a regular triangle past the putative endpoint. Its prescribed data and the original solution agree by uniqueness as in 20.4. This contradicts Theorem 18.


## 27.4 An explicit duration threshold

Write $U=\sup_{\rm cut}\mu$. Then
\[
 B_d\le\frac{2\mu+3\max\{\mu/(2-d), L_d\}}F,\qquad
 L_d=-\log F(r)+\int_0^1 y^{3-d}[\mu/F+(4-d)\log F](yr)\,dy.
\]
For the first inequality split according to the sign of $3\mu-Q^2$. For the second integrate by parts using $Q^2=\mu/F-r(\log F)_r$. If $U\le1/2$, the bracket is nonpositive since $-\log F\ge\mu$. Also $xa/r\ge1$ by the formula for $a$. Thus whenever
\[
       H(U)=(2U-3\log(1-U))/(1-U)<d
\]
we have $P_d\le H(U)-d$. In particular no incomplete solution can eventually have all cuts below a fixed $U$ satisfying $3U-3\log(1-U)<1$, by choosing $H(U)<d<1$.

Now allow measurable exceptional times $E$ with $\mu\le H<1$ everywhere on these cuts, and $\mu\le U$ for $r<\alpha x$, $0<\alpha<1$. At other times require $\mu\le U$ throughout. Take $H(U)<d<1$ as above, writing $g=d-H(U)$ and using $H$ without argument for the large bound. On the core of a bad cut $B_d<d$ by the same integral calculation restricted to that core. Elsewhere $L_d\le H/(1-H)$ by $\int_0^r F Q^2 ds=r\mu(r)$, and $xa/r\le1/\alpha$. Hence $P_d\le C_H/\alpha$ there, where $C_H=(2H+3H/(1-H))/(1-H)$. If these conditions hold eventually, (27.1) requires
\[
             \liminf_{T\to\infty}|E\cap[0,T]|/T
                  \ge (1-d+g)/(C_H/\alpha+g).                    \tag{27.3}
\]
This follows by integrating the two bounds and dividing by $T$. Arbitrarily large compactness below one is allowed for sufficiently short episodes. The actual test (27.1) requires no fixed core or uniform gap.

## 27.5 One conditional smooth genericity test

Use the full $X$ plus smooth topology of Section 14. For each incomplete datum write $G(T)=\log(K(x_0)/K(x_0 e^{-T}))$, where $K=b/F$ on the terminal cone. Here $G$ is distinct from the question's blueshift. A sufficient hypothesis for an open dense set of complete data is that each incomplete datum admit $0<d<1$ and $c>0$ satisfying the single inequality
\[
   \limsup_{T\to\infty}\frac{1}{T}
       \left(\int_0^T(P_d-1+d)dt-c G(T)\right)<-c .               \tag{27.4}
\]
Indeed (27.1) implies $\liminf G(T)/T>1$ in that case, so [14.4](ROUND2_HIGHER.md) puts all such data on one closed nowhere dense boundary. Even replacing strict inequality by $\le$ gives the required $\liminf G/T\ge1$. In $C^k$ replace the right side by $-ck/(1+k)$ and keep strict inequality. The additive choices of starting cut have no effect. This is a sufficient test only. In particular (27.4) would fail on any genuine slow-focusing smooth exceptional solution by (27.1). The new deterministic restriction on such a solution is the duration requirement, not a proof of universal fast focusing.

