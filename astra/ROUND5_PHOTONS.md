# 58.0 Open smooth weak censorship close to unit compactness

**PROVED using 57.5.** Consider massless Einstein–Vlasov in spherical symmetry, $3+1$ dimensions, $\Lambda=0$, unit gravitational constant. Use a regular center and one asymptotically flat end, on the polar areal initial slice of Section 57 with standard Cartesian labels $X$ and orthonormal momenta $v$. Data are nonnegative smooth simultaneous-rotation invariant functions compactly supported on $\mathbb R^3\times(\mathbb R^3\setminus\{0\})$, with $2m_0<r$. Metric and second form are given by the polar constraints. Use any fixed compact phase region and the relative smooth topology, or the final topology for the nested compact exhaustions, meaning openness tested on every fixed compact support space. In particular no angular momentum floor or initial center vacuum is part of the **ambient** data class.

## 58.1 Theorem

There is an open set of data with complete future null infinity in the sense of 57.1 containing data with both initially ingoing and outgoing matter and maximum initial $2m/r$ arbitrarily close to one. This open set allows adding arbitrary sufficiently small populations through the center and at every momentum direction in any fixed compact window away from zero momentum. It is not asserted dense in the whole space.

Here is an explicit sufficient test for membership. Take $N\ge M>0$, $2N<R<D$ with $D>4N$. Write $a=N/(r-2N)$. Choose $b>0$ so large that $(1-\tanh b)a(R)<1/2$. Define $F=b$ through $D$ and for $r>D$ set
\[
             F(r)= b+\int_D^r \frac{3a(s)-1}{2s}ds .
\]
Use $w=v\cdot X/r,\ E=|v|,\ x=w/E,\ y=\operatorname{atanh}x$, where the radial limits are $\pm\infty$. Require everywhere on the initial support
\[
             r>R,\qquad y>\lambda(0,r)+F(r).                  \tag{58.1}
\]
Only the reference datum has to pass this test. The near-unit examples use the union of support windows. Openness restricts to every fixed window. For example normalize a smooth outward shell just above $R$ to mass $(1-\epsilon)N$ and put the remaining $\epsilon N$ in a distant inward shell. The bound $\lambda\le-\log(1-2N/r)/2$ suffices for both tests by choosing the first cone of momenta narrow and the second shell far out, since $F\to-\infty$. At the outer edge of the first shell $2m/r$ approaches one as $\epsilon$, the relative thickness and $R/N-2$ tend to zero from above. Every such datum belongs to the open set.

## 58.2 Polar equations and local estimates

Use $\rho=\int E f\,dv$, $j_{\rm vec}=\int v f\,dv$, $S=\int v\otimes v\,f\,dv/E$, $j=n\cdot j_{\rm vec},p=n^\mathsf{T}Sn$, $n=X/r$. In the equations of 57.2 replace $E$ by $\sqrt{w^2+L/r^2}$ and $\alpha$ by one where $L>0$. For rotation-invariant transport we may use the simplified Cartesian equations
\[
 X'=Bv/E,\quad v'=-(\Lambda w+B\mu_r E)n,\qquad
 \Lambda=-4\pi r B e^{2\lambda}j .
\]
The physical equations add $(e^\mu-B)(v-wn)/E$ to $X'$ and $(e^\mu-B)(wv-E^2n)/(rE)$ to $v'$. Indeed the coordinate spatial momentum is $v+(e^{-\lambda}-1)wn$ and the time momentum is $e^{-\mu}E$. The affine radial equation, with Christoffels as in 57.5 and angular term $-re^{-2\lambda}\sigma$, gives $w'=-\lambda_t w-B\mu_r E+B(E^2-w^2)/(rE)$, and the angular equation conserves $X\times v$. Together with the coordinate velocity these give the physical formulas at $\Lambda=\lambda_t$. The extra terms act by the same skew matrix $(e^\mu-B)(v\otimes n-n\otimes v)/(rE)$ on both vectors and annihilate invariant distributions. These equations extend smoothly across the center since $e^\mu-B=O(r^2)$ with smooth quotient by $r^2$.

For completeness here are local existence, finite-time continuity and continuation details, so a massive continuation theorem need not be assumed for photons. Given the distribution, set $m=4\pi\int_0^r s^2\rho\,ds$, $e^{-2\lambda}=1-2m/r$ and integrate $\mu_r=e^{2\lambda}(m/r^2+4\pi r p)$ from infinity with $\mu(\infty)=0$. Use $\Lambda$ above in the transport equation. These are the polar Einstein constraints and mixed equation in 57.2. The geometric formulas there depend only on the orthonormal stress components. The mass shell changes their momentum integrals as specified above. Along a smooth solution, integrating transport by parts in velocity gives
\[
 \rho_t=-B\,\mathrm{div}\, j_{\rm vec}-\Lambda(\rho+p)-2B\mu_r j .
\]
Since $B_r-2B\mu_r=-B(\lambda_r+\mu_r)=-4\pi r B e^{2\lambda}(\rho+p)$, integration in radius gives $m_t=-4\pi r^2 B j$ and $\lambda_t=\Lambda$. Thus transport is physical and $M$ is conserved. The remaining angular Einstein equation follows directly from conservation. Indeed for a compact test one-form contracted with a geodesic momentum, integration of its derivative along geodesic flow gives zero by invariance of mass-shell measure and transport. This is $\nabla_a T^{ab}=0$. In canonical cotangent coordinates the geodesic Hamiltonian flow preserves phase volume by cancellation of mixed derivatives and preserves the Hamiltonian. Restricting by the delta measure of the zero Hamiltonian on the future cone gives in orthonormal components $d\mathrm{vol}_g\,dv/E$, by integration of the time momentum. The contracted Bianchi identity then makes the Einstein residual divergence free. Its only possible mixed entries are equal angular diagonal entries $A$, whose radial divergence is $-2A/r$, proving the assertion by continuity.

On bounded spatial and momentum boxes with $E$ bounded away from zero and $1-2m/r\ge\beta>0$, the coefficient map for simplified transport is locally Lipschitz from invariant $C^j$ distributions supported there to $C^j$ coefficients for every integer $j\ge0$. At zero use
\[
 m/r^3=4\pi\int_0^1 s^2\rho(sX)\,ds,\quad
 \mu_r n=e^{2\lambda}[(m/r^3)X+4\pi S X],\quad
 r j w n=j_{\rm vec}(X\cdot v).
\]
For $\mu$ itself integrate on a fixed radius to the vacuum exterior and use the explicit tail $\mu=\log(1-2M/r)/2$. Derivatives of top order are bounded linearly by the top distribution norm with constants depending only on lower norms and the box and gap. The physical corrections enjoy the same estimates by factoring $1-e^{-\lambda}$ as $r^2$ times a smooth function of $r^2,m/r^3$. The velocity coefficients are homogeneous of degrees zero and one in $v$.

Iterate linear transport from the same initial datum starting with a frozen distribution. On a short interval enlarged boxes and half the initial gap suffice. Indeed coefficient bounds from a uniform supremum norm give bounded displacement and relative momentum change, and transport preserves the supremum. The gradient along the flow grows by at most an exponential in time times the uniform Lipschitz bound of the preceding coefficients in the exponent. Bootstrap twice the initial gradient plus one by choosing the time short. The displacement estimate then gives uniform closeness to initial data, retaining the gap. Differences of successive transports in supremum norm are bounded by a constant times the time integral of the preceding difference by subtracting and using the gradient bound. Iteration gives factorial convergence. At each higher order $j$ the differentiated transport equation bounds the norm of iterate $i+1$ by a fixed constant plus the integral of a constant times the sum of the order $j$ norms of iterates $i,i+1$ and one, by the linear top-order estimate and induction. Taking the maximum through any finite iteration and applying Gronwall gives uniform bounds. Interpolation and the equation give a smooth limit. Uniqueness and continuous dependence on a fixed regular slab follow by the same difference estimate and interpolation, using consecutive short intervals with the reference margins. These arguments also continue the solution when the gap and momentum boxes persist and the first derivatives stay bounded. The spatial box at finite times follows from speed at most one.


## 58.3 Continuation outside a vacuum ball

Suppose the support stays at $r\ge R>0$ with a uniform gap and $x\ge-1+\zeta$ for some $\zeta>0$ up to a finite time. Angular momentum $L=|X\times v|^2$ has a fixed upper bound $L_*$ by transport. For $x\le0$ the identity $E^2(1-x^2)=L/r^2$ already bounds $E$. For $x\ge0$ use
\[
 (\log E)'=-Bx e^{2\lambda} m/r^2+
   4\pi r B e^{2\lambda}\int xz(x-z)\,d\rho(z).
\]
The positive integrand requires $0<z<x$ and is bounded by $1-z$. Write $P(t)$ for two plus the running maximum of $E$ on the support. In the momentum integral $dv=\pi r^{-2}\,dw\,dL$, one has $E(1-z)\le L/(r^2 E)$ for $w\ge0$. Integrate over $0\le L\le L_*$ and $0\le w\le P$, using $E(1-z)\le E$ on $w\le1$ and $E\ge w$ above. This gives $(\log E)'\le C(1+\log P)$ using conservation of $\|f\|_\infty$. Integrate from the initial time or the last zero of $x$ and take the running maximum. Gronwall bounds $P$. Bounded stress now bounds $|(\log E)'|$ for either sign and gives a positive momentum lower bound.

We justify first derivative bounds without differentiating the distribution in the force. In the vacuum ball the metric is spatially flat with time-dependent lapse. On $r\ge R/2$ the orthonormal time-radial frame $e^{-\mu}\partial_t,e^{-\lambda}\partial_r$ and unit angular frame have bounded connection on compact angular charts. The radial connection coefficients use only $e^{-\lambda}\mu_r,e^{-\mu}\lambda_t$ and the spherical terms use $e^{-\lambda}/r$ and unit sphere coefficients divided by $r$, by differentiating the orthonormal coframe. No time derivative of $\mu$ enters. The lapse has a positive lower bound by 57.5. Curvature components are bounded as well. The angular sectional curvature is $(1-e^{-2\lambda})/r^2$ by the spatial warped metric and vanishing angular second form. Spherical symmetry including reflections leaves only the base sectional component and the mixed components $R_{a I b J}=D_{ab}\delta_{IJ}$ in addition, where $a,b$ are base slots. In fact the base Ricci block equals the base sectional coefficient times the base metric plus $2D$, and the angular Ricci coefficient equals the angular sectional curvature plus the base trace of $D$. These determine all unknowns from bounded Ricci by the Einstein equations. Curvature signs here use 46.1. One can use the global Cartesian spatial frame given by the inverse square root of the spatial metric, since it is obtained by an angular rotation and is constant in the vacuum ball.

For precision take a variation of the physical null geodesics from the initial support at fixed affine parameter. The parameter duration is bounded since $dt/ds=e^{-\mu}E$ is bounded below. The tangent components are bounded and the initial variation and covariant derivative are bounded by the smooth initial data and connection. The Jacobi equation in a parallel frame therefore bounds both variations by Gronwall, since change to a parallel frame and its inverse are bounded by the linear transport equation in the above frame. At fixed polar time add a multiple of the tangent to the position variation to kill its time component. This multiple is bounded by the lower bound for $dt/ds$, and the covariant momentum variation is unchanged since the tangent is parallel. Subtracting frame connection terms then bounds the ordinary derivatives of all orthonormal momentum components. The inverse characteristic map has the same bound by running this argument backward from the terminal slice. In particular the initial tangent for a backward variation is made from the terminal frame and $(E,v)$, and its covariant variation uses only that frame connection and momentum derivatives. Thus transported $f$ has bounded first derivatives in spatial and momentum variables. The equation gives time control. Section 58.2 now gives continuation.

## 58.4 Turning and escape of the reference solution

For $L>0$ equation (57.4) holds with $\alpha=1$. At first lower contact with $y-\lambda=F(r)+h(t)$ for a spatially constant correction $h$, the other particles have $z\ge x$, making the integral nonnegative. Purely outgoing radial particles retain $x=1$ away from the center and cannot be first contacts. More formally compare $x$ with the hyperbolic tangent of the finite barrier on the compact transported support. The strict inequality holds initially. A radial inward particle cannot arise because no such initial direction occurs and a center passage requires prior loss at $R$.

Take $h\ge0$. At contact, before subtracting $h'$, the derivative of $y-\lambda-F$ times $r/B$ is at least
\[
                 1-a+x(a-rF').
\]
For $R\le r<D$ it is greater than $1/2$ since $x\ge\tanh b$. Above $D$ it is at least $(1-a)/2>1/4$. At $D$ both one-sided estimates hold, so the left time derivative suffices. Contact at $R$ alone is impossible since there $x>0$. By the mass gap $\beta=1-2N/R$ up to contact and 57.5, $B\ge B_0>0$ throughout, using the inner vacuum. If $R_1$ bounds initial support radii, take
\[
 h(t)=\tfrac18 B_0\log(1+t/R_1).
\]
Then the remaining derivative is strictly positive since $r\le R_1+t$. This rules out contact. The comparison bounds $x$ away from $-1$ on every finite interval, so 58.3 gives global existence.

Since $h\to\infty$ and $F$ is bounded below on compact radii, for each $d>R$ all supported particles in $r\le d$ eventually have $x>1/2$. They cross $d$ in bounded additional time and cannot reenter. Thus the minimum support radius tends to infinity. Fix a late time when this radius forever exceeds $6N$. Apply the same minimum argument to $y-\lambda$ alone. Its contact derivative times $r/B$ is at least $1-2N/(6N-2N)=1/2$. A lower barrier starting below its current minimum and growing with the same logarithmic derivative proves that $x\to1$ uniformly on the support.

## 58.5 Test rays and the full open set

Consider now **any** null characteristic on this reference metric, even if its initial phase point carries no particles. The smooth finite-time flow exists on every compact time interval since the force is bounded by a slab constant times $E$. At sufficiently late times the matter is beyond $6N$ with $z>3/4$ everywhere. For a nonradial test ray with $x\le1/2$, (57.4) therefore gives
\[
                   (y-\lambda)'\ge B/(2r).
\]
Indeed $m=0$ inside the support's inner radius, and elsewhere $m/(r-2m)\le1/4$. On a nonradial test trajectory $r$ stays positive at finite times by angular momentum. As $B\ge B_0$ and $r$ grows at most linearly, the right side has divergent integral. Moreover $\lambda\to0$ uniformly since the matter escapes. Choose a late start with $\lambda<0.04$. While $y-\lambda\le0.45$, $x<1/2$, so every such ray eventually has $y-\lambda>0.45$ permanently. Radial ingoing photons pass through the regular center in finite time by $B\ge B_0$ and emerge radial outgoing. A ray from the center is outgoing. All these test rays therefore eventually escape at a uniform positive minimum speed once they have passed the indicated threshold.

Fix any compact initial phase window away from zero momentum. At some common finite time every test characteristic from it has $r>10N$ and $x>0.4$. To check uniformity use the strict tests $r>10N$ and $x>\tanh(0.45+\lambda)$ at late times, which persist by the preceding argument. Their preimages are open in initial phase space, also for outgoing radial rays. A finite subcover suffices. By 58.2 and continuous dependence of the physical geodesic ODE, all sufficiently close smooth initial distributions in this window exist to that time and have their entire support at $r>9N,\ x>0.35$, with mass $<2N$. There $\lambda\le-\log(1-4/9)/2<0.30$. For these nearby solutions the constant barrier $y-\lambda>0.04$ persists, since at contact with $r\ge9N$, $1-2m/(r-2m)\ge1-4/5>0$. It prevents any inward crossing of $9N$. Section 58.3 again gives global existence. Section 57.5 applies unchanged for the massless stress since the moment inequalities used there hold on $[-1,1]$. It gives the full future domain and complete null infinity.

For the final topology take as the open set all data for which **every** compact initial test window eventually satisfies the late escape property. To make the quantifier precise, it suffices to use the following equivalent finite witness on matter. There is a finite regular time at which all supported particles are at $r>9N$ and $x>0.35$ for some $N>M/2$. Indeed that witness implies the constant barrier above. The minimum of $y-\lambda$ then grows by logarithmic comparison as in 58.4 since $1-2m/(r-2m)>1/5$ and $B$ has a uniform lower bound. The uniform lower bound on $B$ follows from regularity and asymptotic flatness on the compact time interval up to the witness and from the fixed vacuum ball and gap thereafter. Hence all matter escapes with $x\to1$ and the test-ray argument applies to this new reference solution, using $6M$ in place of $6N$ for the late mass estimate. The converse follows by choosing a window containing the support with the late radius threshold taken larger than $9N$. Equivalently define the set by the finite witness alone. On each fixed window every member has nearby members by testing all rays in that window at a common sufficiently late time and applying continuous dependence. The empty distribution has the same property by straight null motion. This proves openness and the theorem.

**HEURISTIC limit.** This is a scattering class. It does not address density in a space containing collapse. The comparison becomes ineffective near the photon sphere for slow outward directions and ignores the possibility of a hidden singularity.


