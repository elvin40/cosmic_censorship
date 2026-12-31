# 61.0 An invariant obstruction to (59.2)

**PROVED using 58 and 59.** Use the smooth massless Einstein–Vlasov data of [58](ROUND5_PHOTONS.md) and notation of [59](ROUND5_INTEGRAL.md). No angular support, inward flux or density peak restriction. If $T_*<\infty$ then
\[
 \limsup_{t\uparrow T_*,\,r\downarrow0}2m(t,r)/r\ge3/28. \tag{61.1}
\]
Even a fixed terminal cylinder with $2m/r\le3/28$ rules out breakdown. Thus (59.2) is **equivalent** to the following. For every nonempty relatively open $U$ in the fixed support window and every positive integer $n$ there are a datum in $U$ and $R>0$ with
\[
 \sup_{0\le t<\min(n,T_*),\,0<r<R}2m(t,r)/r\le3/28. \tag{61.2}
\]
Divergence through accumulation of uniformly low compactness scales is impossible. By 59, (61.2) suffices for residual complete null infinity. No conclusion about visibility follows from large compactness alone.

## 61.1 Exterior and connection estimates

Suppose $T_*<\infty$ with this compactness bound on $0<r\le2R$ on a terminal interval. Translate its regular start to zero, writing $T$ for the remaining duration. Put $B=e^{\mu-\lambda}$, $D=e^{\mu+\lambda}$,
\[
 q=m/(r-2m)\le h=3/50\quad(r\le2R),\qquad k=2h/(1-2h)=3/22 .
\]
Use the radial connection integrals of 59,
\[
 I=\int_r^\infty\lambda_t/B\,ds,\quad J=\int_r^\infty K\,ds,\quad K=2Dm/r^3-8\pi D(\rho-p).
\]
On a photon with $L>0$ write $x=w/E$, $y=\operatorname{atanh}x$. We have $\dot r=Bx$, $\dot y=B/r-\omega$ for $\omega=B\mu_r+x\lambda_t$ by $\dot w=-E\omega+BE(1-x^2)/r$, $\dot E=-w\omega$. Also $\omega=J-\dot I$ by 59.

Take a smooth nondecreasing cutoff $\chi$ equal to zero through $R$, one from $2R$ on. Put $Q_{\rm out}=\int_0^\infty\chi m_r/(r-2m)\,dr$. As in 59.1 integration by parts gives
\[
 Q_{\rm out}'=\int\chi m_t/(r-2m)^2\,dr-\int\chi' m_t/(r-2m)\,dr .
\]
The first term has absolute value at most $1/R$ by the $D_r$ estimate of 59.1. The second is bounded by $\|\chi'\|_\infty M/R$ since $|m_t|/(r-2m)=4\pi rD|j|$. Thus $Q_{\rm out}$ stays bounded and controls the absolute integral of $\lambda_t/B$ beyond $2R$ by $|j|\le\rho$. No uniform exterior gap is assumed.

On all radii $|J|\le A=\int_r^\infty 2Dm/s^3\,ds$. Indeed $J\le A$ and $J\ge A-2\int_r^\infty Dm_s/s^2\,ds\ge-A$, by integration by parts using $D_s\ge0$. For $r\le s\le2R$,
\[
 \log(D(s)/D(r))\le2\int_r^s m_u/(u-2m)\,du
 =2(\lambda(s)-\lambda(r))+2\int_r^s q(u)\,du/u .
\]
So $D(s)\le B(r)(1+2h)(s/r)^{2h}$. Since $m/s\le h/(1+2h)$ here, integration, bounding the remainder beyond $2R$ by $D\le1,m\le M$, gives everywhere
\[
                     |J|\le k B/r+C_0 .
\]

Fix any regular time $t_1<T$. Write $P$ for the larger of two and the maximum matter energy up to $t_1$. Transport and the momentum integral give $\rho\le C_f P^4$ and $m\le C P^4 r^3$. Set $\delta=dP^{-2}$ with fixed $0<d<R$. Uniformly through $t_1$,
\[
 |I|\le C+2h\log P=:H,\qquad |J|\le C_0+C_1 B/\delta\quad(0<r<\delta).
\]
All constants are independent of $P,t_1$. For $I$ integrate $m_r/(r-2m)=\lambda_r+q/r$ through $2R$, using $q\le CP^4r^2$ below $\delta$. For $J$ use the bound for $A$ at $\delta$, the mass estimate below $\delta$ and $D(\delta)\le C B(r)$ for $r\le\delta$, which follows from the same integrated estimate. Increase $C_0$ if necessary and take $H\ge1$.

## 61.2 One passage through the intermediate rapidities

On a characteristic put $Y=y-I$, $W=Y+C_0t$. Then
\[
 \dot Y=B/r-J,\qquad \dot W\ge(1-k)B/r>0.
\]
The quantity $Z=\sqrt L\cosh Y/r$ satisfies $|\log(Z/E)|\le H$ and
\[
 (\log Z)^{\cdot}=(\tanh Y-\tanh y)B/r-J\tanh Y .
\]
This uses $E=\sqrt L\cosh y/r$. Since $|y-W|\le H+C_0T$ and $Y\le W$, the first term integrated up to any $t\le t_1$ is at most
\[
 \frac1{1-k}\int_{\mathbb R}
 [\tanh u-\tanh(u-H-C_0T)]du=\frac{2(H+C_0T)}{1-k},
\]
by the log cosh primitive. The initial ratio $Z(0)/E(0)$ is bounded independently of $P$ by the initial connection integral.

Fix $v=99/100$, $b=\operatorname{atanh}v$. In $|W|\le H+C_0T+b$ the integral of $|J|$ is at most
\[
 C_0T+\frac{2k(H+C_0T+b)}{1-k}.
\]
In each of the at most two remaining intervals $r$ is monotone with $|\dot r|\ge vB$, since $|y|\ge b$ with fixed sign. Below $\delta$ the improved bound for $J$ therefore costs at most $C_0T+C_1/v$ per interval. Above $\delta$ each costs at most $C_0T+(k/v)\log(R_*/\delta)$ where $R_*>R$ bounds support radii through $T$ by speed at most one.

Combining,
\[
 \log E(t)\le C+
 \left[2h+\frac{4h(1+k)}{1-k}+\frac{4k}{v}\right]\log P.
\]
The bracket is less than one since it is $3/25+(6/25)(25/19)+200/363$. The estimate holds for radial support points by approximation by positive $L$ on the initial slice, smooth finite-slab dependence of the flow on phase labels and continuity of Cartesian energy. Indeed the positive set of the distribution is open and dense in its support and nonradial points are dense in this open set. This covers center crossings too. Empty support is trivial by the vacuum constraints.

Taking the maximum gives a uniform bound on $P$. The small-radius gap and bounded density give $A_{R,T}<\infty$, contradicting 59.1. This proves (61.1). Conversely on a regular slab through $n$, bounded density gives $2m/r=O(r^2)$ uniformly. Thus for each datum existence of $R$ in (61.2) is equivalent to $T_*>n$, proving the claimed equivalence.

**CONJECTURE.** The obstruction cannot persist on an open ball of data with uniformly bounded lifespans. The proof does not exclude this possibility.
