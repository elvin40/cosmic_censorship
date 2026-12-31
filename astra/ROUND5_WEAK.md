# 57.0 Smooth asymptotically flat Einstein–Vlasov data with both streams

**PROVED under cited inputs.** No priority claim. The key is a minimum principle in radial rapidity, comparing only with particles at the same point in space. It yields an initial-data criterion for complete future null infinity with no outgoing or ingoing sign imposed, and a separate continuation test.

## 57.1 Setting and theorem

Use four-dimensional spherical Einstein–Vlasov with massive particles of unit rest mass, zero cosmological constant, a regular center and one asymptotically flat end. Use polar areal time normalized at infinity and the metric
\[
 -e^{2\mu}dt^2+e^{2\lambda}dr^2+r^2 d\omega^2.
\]
Let the freely prescribed distribution $f_0(r,w,L)$ be smooth nonnegative and compactly supported away from $r=0$ and $L=0$. Here $w$ is radial orthonormal momentum and $L$ squared angular momentum. Use the constraints in this slicing. Write
\[
 E=\sqrt{1+w^2+L/r^2},\quad x=w/E,\qquad y=\operatorname{atanh}x,
 \quad B=e^{\mu-\lambda},\quad m(t,r)=4\pi\int_0^r s^2\rho(t,s)ds.
\]
Assume $2m(0,r)<r$ for $r>0$. Put $M=m(0,\infty)$ and $C=2m/r$. Completeness is Christodoulou's spherical null-infinity condition as formulated in [Dafermos, Section 5.4](https://arxiv.org/pdf/gr-qc/0403032), opened. On an escaping outgoing radial ray parallel transport a future ingoing null vector along it. Use that vector to affinely normalize the ingoing radial rays at their intersections. Their future affine lengths within the past of null infinity must tend to infinity as the intersections go out the ray.

**Theorem 57A.** Fix a positive upper mass $N$, a number $\delta>0$ and $R>(3+\delta)N$. Put $H(r)=1-2N/r$. Choose $D>R$ and $L_0>0$ satisfying
\[
 \frac{L_0}{L_0+D^2}>(1+\delta)\frac N{R-2N},\qquad
 \frac12\log\frac{1+L_0/D^2}{1+L_0/R^2}
 -\frac{2+\delta}2\log H(R)-\frac12\log H(D)
 <-\operatorname{atanh}(1/(1+\delta)).                          \tag{57.1}
\]
These choices exist. In the second inequality the first term tends to $\log(R/D)$ at fixed $D$ as $L_0\to\infty$. Choose $D$ large enough for strict inequality in that limit, then $L_0$ sufficiently large for both inequalities.

Define for $r\ge R$
\[
 F(r)=\frac12\log\frac{1+L_0/r^2}{1+L_0/R^2}
        +\frac{2+\delta}2\log\frac{H(r)}{H(R)}.
\]
Assume $M\le N$ and on $\operatorname{supp}f_0$ require
\[
             r>R,\qquad L\ge L_0,\qquad y>\lambda(0,r)+F(r).       \tag{57.2}
\]
Then the solution exists for all positive polar times. No supported particle ever reaches $r=R$. Every outgoing radial ray escapes to infinite radius, and future null infinity is complete.

This is an all-data statement within an explicit support class. In particular one may fix any compact phase window $K$ inside
\[
 \{r>R,\ L>L_0,\ y>F(r)-\tfrac12\log H(r)\}.
\]
On smooth nonnegative distributions supported in $K$, with the ordinary smooth topology, every datum with $M\le N$ satisfies the theorem since $\lambda(0,r)\le-\tfrac12\log H(r)$. The set $M<N$ is relatively open and dense in $M\le N$ there by continuity and scaling down. The mass constraint permits every amplitude on each line up to and including the cap. Around $D$ these windows can contain both signs of $w$, including strictly ingoing particles, by (57.1). They may also include an outgoing shell arbitrarily near $R$ by taking $y$ large. Normalizing any nonzero smooth bump in that shell to mass close to $N$ gives initial maximum compactness arbitrarily close to $2/3$ from below as $\delta\downarrow0$, $R/N\downarrow3$, and the relative shell width tends to zero. One can add an ingoing population of arbitrarily small positive mass near $D$ before normalizing. These windows impose a support restriction. They are not open against adding particles at arbitrary momentum.

**Theorem 57B.** On the larger data class above with just a positive lower bound $L_0$ on $L$ in the support, suppose for some $\eta>0$
\[
                 C(t,r)\le 1/2-\eta                            \tag{57.3}
\]
throughout the maximal regular polar evolution. Then this evolution exists for all positive polar times, and future null infinity is complete. No initial speed sign or comparison to ADM mass is needed. Thus if weak censorship fails in this class the supremum of $C$ is at least $1/2$. The converse is not asserted.

## 57.2 Equations and minimum principle

**CITED, opened.** [Andréasson, Regularity results for the spherically symmetric Einstein–Vlasov system](https://arxiv.org/pdf/1006.2248), Section 2, equations (2.2)–(2.21) and Theorem 1, with its explicit statement for compact data. We use the regular polar solution, characteristic transport, and continuation if there is a fixed inner vacuum ball up to finite maximal time. His Theorem 2 instead imposes ingoing matter throughout the controlled interval and $3m\le r$. We use no extension result through a trapped region.

For a test function $g$ put
\[
 \int g(z)d\rho(z)=\frac{\pi}{r^2}\int g(w/E)E f(t,r,w,L)\,dw\,dL .
\]
The moments of orders zero, one, two are $\rho,j,p$. The equations give
\[
 \begin{split}
 e^{-2\lambda}&=1-C,\qquad
 \mu_r=e^{2\lambda}(m/r^2+4\pi r p),\qquad
 \lambda_r=e^{2\lambda}(4\pi r\rho-m/r^2),\\
 \lambda_t&=-4\pi r B e^{2\lambda}j,\qquad m_t=-4\pi r^2 B j,\\
 \dot r&=Bx,\qquad
 \dot w=-\lambda_t w-B\mu_r E+B L/(r^3 E),\qquad \dot L=0 .
 \end{split}
\]
Here dots are polar time derivatives on characteristics. We have $0<B\le1$ by $\mu\le0,\lambda\ge0$. At every finite regular time the mass is $M$ by finite propagation and the equation for $m_t$. Since $y=\operatorname{arsinh}(w/\sqrt{1+L/r^2})$, differentiation gives
\[
 \dot y=-x\lambda_t-B\mu_r+(B/r)\alpha,\qquad
 \alpha=L/(L+r^2).
\]
Indeed the centrifugal term contributes $B\alpha(1-x^2)/r$ and differentiation of the denominator contributes $B\alpha x^2/r$. Subtracting $\dot\lambda=\lambda_t+Bx\lambda_r$ gives
\[
 (\dot y-\dot\lambda)=\frac B r
 \left[\alpha-(1-x)\frac{m}{r-2m}
 +4\pi r^2e^{2\lambda}\int (1-z)(z-x)d\rho(z)\right].           \tag{57.4}
\]
The matter expression expands as $(1+x)j-p-x\rho$.

At a first contact from above of $y-\lambda$ with a function of $(t,r)$ on the transported support, every other particle there has $z\ge x$, so the last integral is nonnegative. This reasoning includes boundary points of the support by characteristic transport and continuity. On compact regular time intervals the transported initial support is compact. For positive $L_0$ it avoids $r=0$ on such intervals since the regular solution has finite momentum on compact subintervals. Thus a first equality exists if the inequality fails, and the contacting characteristic has nonpositive left derivative of the difference when that derivative exists.

## 57.3 Proof of Theorem 57A

Consider a first loss of either strict inequality in (57.2) at a finite regular time. Equality at $R$ would imply $y\ge\lambda+F(R)\ge0$, but if $y=0$ then there is simultaneous contact with the rapidity barrier. At barrier contact set $a=N/(r-2N)$, $\omega=L_0/(L_0+r^2)$. Since $m\le N$ and $r F'=(2+\delta)a-\omega$, (57.4) gives
\[
 \frac r B\frac{d}{dt}(y-\lambda-F)
    \ge (1+x)\omega-a[1+(1+\delta)x].
\]
For $R\le r\le D$, the first inequality of (57.1) gives $\omega>(1+\delta)a$, so this is positive since $1+x>0$. For $r\ge D$, at contact $y=F+\lambda$ is bounded above by the left side of the second inequality in (57.1), using $H(r)\le1$ and $\lambda\le-\frac12\log H(D)$. Hence $x<-1/(1+\delta)$, again giving strict positivity. Both contradict first contact. The remaining possibility of contact at $R$ with $y>0$ is impossible since $\dot r>0$ there. The matter stays outside $R$ and Theorem 1 of Andréasson excludes finite maximal time. Moreover $C\le 2N/R<1$.

## 57.4 Proof of Theorem 57B

Let $a_*=(1/2-\eta)/(1+2\eta)<1/2$ so $m/(r-2m)\le a_*$. Choose $r_0,c>0$ so that $L_0/(L_0+r_0^2)>2a_*+c$. Compare $y-\lambda$ to
\[
                  c\log(r_0/r)-A-Kt
\]
with $A$ large for strict initial inequality and $K>(2a_*+c)/r_0$. At contact the derivative of the difference is at least
\[
                  \frac B r (\alpha-2a_*-c)+K.
\]
This is positive for $r\le r_0$ by the choice of $r_0$ and for $r\ge r_0$ by $B\le1$. This proves the comparison. If the maximal time $T$ were finite, choose $\epsilon>0$ below the initial inner radius with $c\log(r_0/\epsilon)>A+KT$. At first arrival at $\epsilon$ one would have $y>0$ and hence $\dot r>0$, a contradiction. Theorem 1 again excludes finite maximal time.

## 57.5 Proof of complete future null infinity in both theorems

**CITED, opened.** For the use of a unique smooth maximal Cauchy development with the Cauchy embedding property, the massive case uses the standard result stated in [Fajman, Joudioux and Smulevici, §2.2, final paragraph](https://arxiv.org/pdf/1707.06141) (unnumbered there), with local geometric uniqueness as in [Rendall, Theorem 1.1](https://arxiv.org/pdf/gr-qc/9604001). The massless applications in §§58–59 use [Taylor, Theorem 12.1](https://arxiv.org/pdf/1602.02611). The smooth compactly supported matter here satisfies the support and decay requirements. The polar constraints give a Schwarzschild exterior on the initial slice.

**PROVED using these inputs.**

We have a regular solution on all polar times and a constant $\beta>0$ with $1-C\ge\beta$ everywhere. For $r\ge d>0$, integrating $\mu_r$ from infinity and using $0\le p\le\rho$ gives
\[
 |\mu|\le \beta^{-1}\left(M/r+\int_r^\infty m_s(s)/s\,ds\right)
 \le 2M/(\beta d).
\]
Here $s$ denotes radius on the time slice. Hence $B\ge\sqrt{\beta}\exp[-2M/(\beta d)]$. Outgoing radial null curves have $dr/dt=B$, so each reaches arbitrarily large radius, including rays starting at the regular center by first moving to positive radius. Ingoing radial rays from radius above $d$ reach $d$ in finite time. Every point belongs to the causal past of future null infinity, since timelike motion to a slightly later event can be followed by an outgoing ray.

For clarity on the global development, the future region in these coordinates is a Cauchy development. The initial surface can be thickened slightly to the past by local existence. Causal curves have Euclidean spatial speed at most one in Cartesian coordinates since $e^\mu\le1$ and the spatial metric dominates the Euclidean one. A curve ending at finite polar time thus has a limit and can continue at the regular center or elsewhere. The initial slice is Cauchy and the region embeds in the maximal globally hyperbolic development. In fact its future side cannot be enlarged there. If it could, a future timelike curve from the initial surface would first exit the polar region with $t\to\infty$. Choose a point $P$ strictly to the future of this hit in the larger development. By global hyperbolicity $J^-(P)$ meets the initial Cauchy surface in a compact set. To see the contradiction, start at points on the curve of arbitrarily large polar time and trace **past outward** radial null curves to time zero. From radii bounded away from zero, $B$ is uniformly bounded below, giving arbitrarily large initial radii. For 57A the interior vacuum gives constant $\mu$ and $\lambda=0$ up to $R$, so $B$ is bounded below everywhere. For 57B, use $a_*<1/2$ from 57.4. For $0<r<d$, since $(\mu+\lambda)_r=4\pi r e^{2\lambda}(\rho+p)$,
\[
 (\mu+\lambda)(d)-(\mu+\lambda)(r)
 \le 2\int_r^d\frac{m_s}{s-2m}ds
 =2\int_r^d\frac{m}{s(s-2m)}ds-\left[\log(1-2m/s)\right]_r^d
 \le 2a_*\log(d/r)+|\log\beta|.
\]
The lower bound at $d$ and $e^{-2\lambda}\ge\beta$ now give $B\ge c_d r^{2a_*}$ at all smaller positive radii uniformly in time. Thus the past outward ray takes bounded polar time to move from any $r\le d$ to $d$, since $\int_0^d r^{-2a_*}dr$ is finite. If it starts at the center it first moves to a positive radius by regularity, and the same bound follows by a limit. In either theorem these rays meet the original slice at unbounded radii, contradicting compactness. Thus no future enlargement is possible there.

Let $P_r=dr/ds$ for an affine parameter $s$ on either radial null family, $\varepsilon=\pm1$ for future outward or inward. The radial geodesic equation, using $\Gamma^r_{tt}=B^2\mu_r$, $\Gamma^r_{tr}=\lambda_t$, $\Gamma^r_{rr}=\lambda_r$, gives
\[
 \frac{d\log|P_r|}{dr}
 =-(\mu_r+\lambda_r+2\varepsilon\lambda_t/B)
 =-4\pi r e^{2\lambda}(\rho+p-2\varepsilon j).
\]
On the ray $dm/dr=4\pi r^2(\rho-\varepsilon j)$ by $dt/dr=\varepsilon/B$. Since $0\le(1-\varepsilon z)^2\le2(1-\varepsilon z)$, the total variation of $\log|P_r|$ on any ray segment at $r\ge d$ is at most $2M/(\beta d)$. Indeed $m$ is nondecreasing as a function of radius on that segment and lies in $[0,M]$. In particular the chosen outward ray is affinely complete and its affine $P_r$ stays bounded above and away from zero. At intersections with it the parallel transported future ingoing null vector has $|P_r|$ bounded above as well. Its inner product with the affine outgoing tangent is constant, and equals $-2 e^{2\lambda}|P_r^{\rm in} P_r^{\rm out}|$ there. The transported vector stays radial by the warped product connection. Thus the affine speed on each ingoing segment from an intersection at radius $r_*$ down to $d$ is bounded by a common constant $C_d$. The affine length is at least $(r_*-d)/C_d$, tending to infinity. Every point of those segments has an escaping outgoing ray, so these lengths contribute to the required completeness condition. This proves both completeness statements.

**HEURISTIC scope.** The initial impact barrier can permit substantial inward motion but excludes sufficiently radial inward particles. The most serious obstacle for general data is that a small population with arbitrarily low angular momentum can determine the minimum in (57.4). A small value of the distribution does not remove a particle from the support. Also (57.3) is a sufficient inequality, not an equivalence to censorship. Large compactness is compatible with complete null infinity.

**Search record.** Twenty-five keyword queries, including arXiv, GitHub, Zenodo, Hexagon, Physics Commons and alphaXiv. Direct opens and finds not counted.
