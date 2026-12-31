# 1. Main findings

I found three calculations that I would pursue seriously.

1. **P1.** There is a formulation of the amplitude response in which the central clock disappears by an exact integration by parts. The remaining problem is a signed feedback term from the scalar wave. At fourth order, a further change of variables gives a useful interval-variance representation and a positivity result for a class of concentrated profiles.
2. **P2.** The combination of the no-trapping mass estimate and interpolation of high derivatives offers a way to exclude rough self-similar limits of smooth solutions. In a different regime, where the average blueshift approaches one, even perturbations flat to infinite order at the singular cone can be amplified.
3. **P3.** There is an explicit spacetime connecting the two limiting plateau states. It predicts the constant \(2.63391579\ldots\) without fitting any parameters. Its linearization reduces to a scalar equation with a solvable potential. I checked its radial profile against the stored third and fourth solutions.

The third calculation is the most surprising. The first is the one I would prioritize for censorship.

I have distinguished exact calculations, conditional arguments, and conjectures below. I used only local files, with no web access or file modifications.

# 2. P1. Amplitude ordering

## 2.1 Remove the central clock before seeking positivity

Use the notation
\[
N=1-\mu,\qquad M=2m,\qquad a=\frac{\mu}{N},
\qquad \lambda=r_v,\qquad \nu=-r_y.
\]

Consider the addition of \(\epsilon\chi\), with initial data \(\epsilon f\). Write \(\delta\) for the coefficient of \(\epsilon^2\) in a geometric quantity. Define
\[
H=\delta K,\qquad S=-\delta r=\int_y^v\lambda H\,dw,
\qquad \zeta=-\frac{r\phi_y}{\nu}.
\]

The following variable is particularly useful:
\[
\boxed{I=H-\frac{aS}{r}.}
\]

It is the variation of \(K\) at fixed area radius along the incoming ray. The negative examples of `RATIO.md` imply that \(I\) need not be positive.

Nevertheless, it is a good variable for the **equation**, even though it is a poor variable for the **conclusion**.

The background equations give
\[
K_y=\frac{a\nu}{r},\qquad
M_y=-\nu N\zeta^2,\qquad
a_y=(1+a)\frac{\nu}{r}(a-\zeta^2).
\]

Differentiate the first equation. Since \(\delta\nu=S_y\), the term containing the clock variation is \(aS_y/r\). Integrate this term by parts, or equivalently differentiate \(I\). The result is

\[
\boxed{
 I_y=\frac{\nu}{Nr^2}
 \left(\frac{\delta M}{N}+\zeta^2S\right).
}
\tag{2.1}
\]

Also,
\[
\boxed{
 S=\nu\int_y^v\frac{\lambda}{\nu}I\,dw,\qquad
 H=I+\frac{aS}{r}.
}
\tag{2.2}
\]

These are exact identities. In particular, the equation for \(I\) has no central clock term.

The second term in (2.1) has a favorable sign whenever the radius response is favorable. It is precisely the outgoing radiation contribution that would be lost in an ingoing dust comparison.

At arrival, regularity gives \(a=O(r^2)\), so \(I=H\).

**Why this helps.** The very large cancellation observed on far rays in `RATIO.md` has been performed algebraically. One can now allow negative intermediate values of \(I\), while trying to prove positivity of its spatial primitive \(S/\nu\) and its final value.

## 2.2 The resulting closed response system

There is a convenient way to isolate the remaining difficulty.

Put
\[
\delta h=H\theta+b,\qquad
\delta\theta=H\theta+D,
\]
where the original field has no initial variation. Let
\[
\langle F\rangle=\frac1r\int_y^v F\lambda\,dw.
\]

Direct differentiation of the scalar equation and the averaging operation gives
\[
D=b-\langle b\rangle-
       \left\langle\theta\frac{S}{r}\right\rangle,
\qquad
b_y=K_yD+H\phi_y.
\tag{2.3}
\]

Here \(r\) inside the average denotes the radius at the integration point.

The mass constraint gives a second important cancellation. Using
\[
M_v=N\lambda\theta^2,\qquad
(\log g)_v=\frac{\lambda\theta^2}{r},
\qquad \nu=CgN,
\]
one obtains
\[
\boxed{
\frac{\delta M}{N}
=\frac1\nu\int_y^v\nu\lambda
\bigl[\theta_\chi^2+\theta^2 I+2\theta D\bigr]\,dw.
}
\tag{2.4}
\]

In particular, the coefficient multiplying the original incoming energy is exactly \(I\). No derivative of the metric response occurs.

Combining (2.1)–(2.4) gives a linear system for the response on the fixed background.

Its structure is worth spelling out.

| Contribution | Sign or role |
|---|---|
| \(\theta_\chi^2\) | Nonnegative input |
| \(\theta^2 I\) | Incoming gravitational feedback |
| \(\zeta^2S\) | Outgoing gravitational feedback |
| \(2\theta D\) | Signed scalar feedback |
| \(S/\nu\) | Spatial primitive of \(I\) with positive weight |

I checked the algebra using the field equations. Numerical evaluation of this particular system is **not checked**.

### 2.2.1 A comparison problem that might actually close

First suppress \(D\), keeping both gravitational feedback terms.

The remaining Volterra system has a nonnegative propagator on compact regular subtriangles. This follows by iteration of (2.1), (2.2), and (2.4), with the usual regular-center limits.

This supplies a useful comparison operator even when the background is a scalar solution of arbitrary strength.

Let \(\mathcal G\) denote that positive gravitational propagator, and let \(\mathcal B\) denote the linear operator obtained by solving (2.3) and inserting \(2\theta D\) in (2.4). Schematically,
\[
I=\mathcal G[\theta_\chi^2]+\mathcal G\mathcal B I.
\]

I would calculate the signed operator
\[
\mathcal G\mathcal B\mathcal G
\]
before estimating the full solution.

In particular, test whether its negative part is controlled **as a quadratic form on solutions of the added wave equation**, rather than on arbitrary spacetime sources.

The distinction matters. `ORDER_PROOF.md` already excludes a positive response to every point source. The physical inputs form a much smaller set.

The first plausible theorem would be an inequality of the form
\[
\bigl[\mathcal G\mathcal B\mathcal G
 (\theta_\chi^2)\bigr]_{\rm arr}
\geq
-c\bigl[\mathcal G(\theta_\chi^2)\bigr]_{\rm arr}
\]
in a regime where the higher iterates admit a suitable resummation.

**Most likely failure.** Near a critical solution, the scalar feedback has large unstable eigenvalues. An absolute contraction estimate will probably fail. A proof would have to exploit its signed structure or remove the unstable finite-dimensional part first.

## 2.3 A global quartic representation in interval-variance coordinates

Here is my most concrete calculation toward (E) and (F).

Normalize \(V=1\). Introduce the inverse distance to the last ray
\[
x=\frac1{1-v},\qquad 1\leq x<\infty.
\]

For initial data \(h\), define the tail average and its deviation
\[
m(v)=\frac1{1-v}\int_v^1h(w)\,dw,\qquad
g(x)=\frac{h(v)-m(v)}{x}.
\]

The notation \(g\) in this subsection is unrelated to the Bondi metric coefficient.

The transformation is linear and invertible modulo constants. In fact,
\[
\frac{dm}{dx}=-g(x),\qquad
h(v)=m(1_{\!x})-\int_1^x g(t)\,dt+xg(x),
\]
where \(m(1_{\!x})\) means the tail average at \(x=1\), that is, at \(v=0\).

The weak-field form becomes diagonal:
\[
\boxed{K_2(h)=\int_1^\infty(x-1)g(x)^2\,dx.}
\tag{2.5}
\]

There is a stronger simplification. For \(a<b\), write
\[
d=b-a,\quad
J(x)=\int_a^x g(t)\,dt,\quad U=\frac{J(b)}d,
\]
and
\[
P(a,b)=\int_a^b g(x)^2\,dx-\frac{J(b)^2}{d}.
\]

Then the variance of \(h\) on the original interval
\([1-1/a,1-1/b]\) is **exactly \(P(a,b)\)**.

To check this, differentiate both expressions with respect to \(b\). Both vanish at \(b=a\), and both have derivative
\[
p(a,b)=(g(b)-U)^2.
\]

Furthermore, the flat focusing measure transforms as
\[
q_2(u,w)\,du\,dw=\frac{P(a,b)}{(b-a)^2}\,da\,db.
\tag{2.6}
\]

This is an ordinary unweighted variance on a half-line. The transformation looks particularly suitable for Hardy inequalities and for decomposition into scales.

### 2.3.1 The quartic formula

Write
\[
1-\lambda=s^2K_2+s^4W_4+O(s^6).
\]

I obtain
\[
\boxed{
W_4=
\int_1^\infty\!\int_a^\infty
\frac{P(a,b)}{d^2}\,\mathcal Q_g(a,b)\,db\,da
-\frac12K_2^2,
}
\tag{2.7}
\]
where
\[
\begin{aligned}
\mathcal Q_g(a,b)={}&
\int_a^b(x^2-a^2)g(x)^2\,dx
-\int_a^b J(x)^2\,dx\\
&-2aU\int_a^b J(x)\,dx
+b(b^2-a^2)p(a,b).
\end{aligned}
\tag{2.8}
\]

The same formula holds for vector-valued \(g\), replacing products by inner products.

Consequently the mixed fourth-order coefficient for two independent fields is obtained simply by taking
\[
P_f\mathcal Q_h+P_h\mathcal Q_f
\]
in the double integral and subtracting \(K_2(f)K_2(h)\).

This is a simultaneous representation of the quartic problems for (E) and (F).

### 2.3.2 Where the clock went

Here is the essential derivation.

Let \(P_y\) be the flat variance on \([y,1]\), \(z_y=m(y)\), and \(d_y=1-y\). At a fixed earlier pair \(u<w\), the variation of that variance contributes
\[
\int_u^w
\frac{(h(w)-m(u,w))^2-(m(u,w)-z_y)^2}
     {d_y^2}\,dy.
\]

The radius and clock terms contribute
\[
\int_u^w\frac{2P_y}{d_y^3}\,dy-\frac{P_w}{d_w^2}.
\]

But \(P_y'=-|h(y)-z_y|^2\), so this last expression is
\[
-\frac{P_u}{d_u^2}+\int_u^w|z_y'|^2\,dy.
\]

The first term cancels against the corresponding contribution from the expansion of the Bondi \(g\) factor. Substitution of (2.6) gives (2.7)–(2.8).

The cancellation requires integration over the whole set of later cones influenced by \((u,w)\).

**Check.** For \(h(v)=v\), \(g(x)=1/(2x^2)\). The formula gives
\[
K_2=\frac1{24},\qquad K_4=\frac{13}{4320},
\qquad W_4=\frac{37}{17280}>0.
\]
An independent numerical quadrature of the original fixed-label expansion gave \(K_4=0.0030092562\), against \(13/4320=0.0030092593\).

General numerical cross-check of (2.7) is **not checked**.

## 2.4 A partial positivity result from the new representation

The last term of (2.8) is especially useful. Its coefficient after division by \(d^2\) is
\[
\frac{b(b+a)}{b-a}
=d+3a+\frac{2a^2}{d}.
\]

The last summand is large for intervals short relative to their distance from the origin.

Consider two transformed profiles supported in the same interval
\[
[L,L+1],\qquad L\gg1,
\]
normalized by \(\int g_f^2=\int g_h^2=1\).

I get the following lower bound for the mixed quartic coefficient \(E_1(f,h)\):
\[
\begin{aligned}
E_1(f,h)\ \geq\ &
\int_1^{L-1}
\frac{2a^2}{L+1-a}
\left(1-\frac1{L+1-a}\right)^2\,da\\
&-(L+1)^2-2(2L+3)(2+\log(L+1)).
\end{aligned}
\tag{2.9}
\]

In particular,
\[
\boxed{E_1(f,h)\geq 2L^2\log L-O(L^2).}
\]

The constants in the error are uniform in the profiles.

The proof is short enough to indicate.

* For \(a\leq L-1\), keep the positive \(2a^2p/d\) term and integrate the two mixed contributions over the support. Use
  \[
  P_f p_h+P_h p_f=\partial_b(P_fP_h).
  \]
  At the right endpoint, each variance is at least \(1-1/(L+1-a)\).
* Outside the support, \(J\) is constant and \(p=J^2/d^2\). Thus the \(dp\) term cancels the potentially nonintegrable tail of \(-d^{-2}\int J^2\).
* The remaining negative contribution in each orientation is bounded by the integral of
  \[
  \frac{P_f}{d^2}
  \bigl[\min(d,1)^2+2a\min(d,1)\bigr].
  \]
  Use \(\int P_f(a,a+d)\,da\leq\min(d,L+1)\).
* Finally \(K_2(f)K_2(h)\leq(L+1)^2\).

This proves positivity for sufficiently large \(L\), subject to the quartic identity above. The argument also allows a different common support width by rescaling the variables.

This class describes a thin packet relative to its distance from the last ray, in the transformed data.

It gives rigorous support to one part of the numerical picture. Concentration of the two added energies in the same narrow region has a substantial positive margin.

**What remains.** Profiles with significant energy over many logarithmic scales, and profiles concentrated at different scales. These are exactly where the elementary estimate above wastes the most.

### 2.4.1 The next calculation I would do

Decompose \(g\) on the half-line into dyadic intervals. Keep the positive term
\[
\frac{2a^2}{b-a}\partial_b(P_fP_h)
\]
for comparable scales.

For separated scales, use the exact variance decomposition
\[
P(a,c)=P(a,b)+P(b,c)
+\frac{(b-a)(c-b)}{c-a}
  |\bar g_{ab}-\bar g_{bc}|^2.
\]

This last square is the important resource. It is absent from a treatment that estimates each cone separately.

The target is a Bellman inequality for the integrated expression (2.7), with state variables consisting of the interval length, mean, and variance of each field.

The likely failure is that the primitive \(\int_a^bJ(x)\,dx\) requires a first moment as an additional state variable. I would include that moment from the beginning.

## 2.5 A dual characterization using the added wave equation

There is a useful refinement of the adjoint route in `ORDER_PROOF.md`.

On a fixed geometry let
\[
w=r\chi_v,\qquad
Z(y,v)=\int_y^v\frac{\nu(y,x)}{r(y,x)}w(y,x)\,dx.
\]

The wave equation and center regularity give
\[
r\chi_y=-Z,\qquad
w_y=-\frac{\lambda}{r}Z.
\tag{2.10}
\]

This expresses the full added wave by a triangular integral operator on an outgoing cone.

For a scalar weight \(A(y,v)\), direct integration by parts gives
\[
\begin{aligned}
\frac{d}{dy}\int_y^V A w^2\,dv
={}&\int_y^V A_yw^2\,dv\\
&+\int_y^V\partial_v\left(\frac{A\lambda}{\nu}\right)Z^2\,dv
-\left.\frac{A\lambda}{\nu}Z^2\right|_{v=V}.
\end{aligned}
\tag{2.11}
\]

The center term vanishes.

This is an exact two-direction energy identity. In particular, weights of opposite signs on \(w^2\) and \(Z^2\) can be exchanged by a total derivative.

Suppose the exact response has been written as
\[
\mathcal D_h(f)=\iint \omega_h(y,v)w^2\,dy\,dv.
\]

The reported negative response weights show that the multiplication operator \(\omega_h\) is indefinite. The right question is whether it is positive on the graph of (2.10).

I would formulate that question as a **backward operator Lyapunov equation** on the incoming-wave data. Start with the ansatz
\[
\mathcal E_y(w)=
\int_y^V A(y,v)w(v)^2\,dv
+
2\int_{y<x<v<V}B(y,x,v)w(x)w(v)\,dx\,dv.
\]

Choose \(A,B\) so that
\[
\mathcal E_y'(w)+\int_y^V \omega_h w^2\,dv\geq0,
\qquad \mathcal E_V=0.
\]

The extra kernel \(B\) is essential. Equation (2.11) describes what the diagonal part can accomplish, including its restrictive boundary signs.

For (F), the initial storage must dominate \(e^KK_2(f)\). In the coordinates of (2.5), the latter is a multiplication operator.

**First calculation.** Compute the off-diagonal kernel produced by one backward application of the integral operator in (2.10). Then test whether the Schur complement of its diagonal part remains positive as the cone approaches the center.

**Why this might work.** It uses all causally admissible scalar waves while excluding arbitrary point sources. It also permits the small negative central region to be paid for by a flux that has already crossed another part of the triangle.

**Most likely failure.** The necessary kernel develops a singularity at the center or a growing finite-rank component near a critical background. The latter would suggest separating a few modes before seeking a uniform estimate on the remaining kernel.

## 2.6 What the \(O(2)\) symmetry really supplies

The rotation current is
\[
j_a=r^2(\phi\,\partial_a\chi-\chi\,\partial_a\phi),
\qquad
\partial_y j_v+\partial_v j_y=0.
\]

Hence the scattering map for the test field on a fixed background preserves the antisymmetric flux pairing between any two test waves, up to the reversal of orientation.

Writing \(\psi=r\phi,\ \xi=r\chi\), the flux is simply
\[
j_v=\psi\xi_v-\xi\psi_v.
\]

There is a significant consequence for the involution approach. If \(T_h\) is test-field scattering from the initial cone to the incoming ray, then \(T_h\) is an anti-symplectic map between the two trace spaces. Reversing the background gives
\[
T_{S(h)}T_h=1.
\]

I would use this identity to construct the adjoint of \(T_h\) *without* evolving a singular adjoint field from the center.

The first calculation is to express the Hessian of the convex ray functional as a positive operator \(G_H\), and compare
\[
T_h^*G_HT_h
\]
with the positive flat operator in (2.5). The symplectic identity converts the adjoint into reversed propagation and endpoint differentiation.

The second-order background displacement still has to be included. My conjecture is that it is the boundary term of a relative energy identity for this transfer operator.

There is an important limitation. An antisymmetric pairing by itself does not imply contraction or expansion in a positive norm. Moreover, for \(f=h\) the rotation current vanishes identically. A proof of amplitude ordering cannot come from a positive lower bound on the rotation charge alone.

## 2.7 Which strength of ordering to target

I would organize the work in the following order.

1. Integrated mixed quartic positivity using (2.7).
2. Positivity of the finite-amplitude independent-field response at arrival.
3. The lower bound (F).
4. Concavity in \(s^2\).

I would postpone a Riccati equation directly in \(s\). The second variation of the scalar is precisely the uncontrolled quantity in that formulation. Equations (2.1)–(2.4) avoid it for the independent-field problem.

# 3. P2. Sharp transition for smooth data

## 3.1 Excluding rough self-similar limits by a collar estimate

I think there is an intermediate regularity theorem worth attempting before any classification of blow-up limits.

Use the coordinates of `ROUTE_TRAP.md`, with
\[
\sigma=\log(r/r_C),\qquad W=\nu/r,
\]
and \(\sigma=0\) on the singular cone. The scalar equation is
\[
D\theta=W(a\theta+\zeta),\qquad
D=\partial_t+(1-W)\partial_\sigma.
\]

The radial equations are
\[
W_\sigma=W(a-1),\quad
a_\sigma=(1+a)(\theta^2-a),\quad
\zeta_\sigma=-a\zeta-\theta.
\]

Put \(U_m=\partial_\sigma^m\theta\). Commuting gives the exact highest-order term
\[
\boxed{
DU_m=W\bigl((m+1)a-m\bigr)U_m+F_m.
}
\tag{3.1}
\]

Crucially, every derivative of \(\theta\) in \(F_m\) has order at most \(m-1\). The radial constraints cost no highest derivative.

Suppose the cone satisfies the window estimate
\[
\int_{t'}^t(1-a_C)\,ds\geq c(t-t')-C,
\tag{3.2}
\]
and \(a_C,\zeta_C\) are bounded.

Choose an integer \(m\) with \((m+1)c>1\). The homogeneous part of (3.1) then contracts on average in a sufficiently small collar.

The obvious problem is that lower derivatives might already be growing, so one cannot assume \(F_m\) is bounded.

### 3.1.1 The new ingredient

Use the no-trapping criterion **before** estimating the commutators.

On short radial intervals in the collar the 1991 criterion should give
\[
\int_I\theta^2\,d\sigma
\leq C|I|\log\frac{C}{|I|}.
\tag{3.3}
\]

The comparison of mass with \(\theta^2\) requires a uniform positive lower bound for \(N\), initially obtained from the short-interval criterion and the cone bound.

Now let \(M=\|U_m\|_\infty\). Taylor interpolation on intervals of length
\[
\ell=(1+M)^{-1/m}
\]
gives, for \(0\leq j<m\),
\[
\|\partial_\sigma^j\theta\|_\infty
\lesssim
(1+M)^{j/m}\sqrt{\log(2+M)}.
\tag{3.4}
\]

The powers follow by rescaling the interval and bounding a polynomial through its \(L^2\) norm and the Taylor remainder.

Inserting these estimates in the commutator yields the expected inequality
\[
|F_m|\leq
C_m(1+M)^{1-1/m}\log^{C_m}(2+M).
\tag{3.5}
\]

The important feature is the strict gap below the first power of \(M\).

For instance, differentiating \(a_\sigma\) \(m-1\) times produces products of derivatives of \(\theta\) whose total order is at most \(m-1\). The apparently dangerous commutator with \(W\) has the same derivative count once its highest term is removed.

The homogeneous contraction and (3.5) should give a uniform bound for \(M\), by taking a sufficiently large first maximum.

### 3.1.2 Managing the moving collar

A fixed-width collar is inconvenient because characteristics can temporarily approach the singular cone.

Use a bounded, time-dependent width. Set
\[
F(t)=\int_0^t(1-a_C-c/2)\,ds,\qquad
d(t)=d_0\exp\left(F(t)-\sup_{s\leq t}F(s)\right).
\]

By (3.2), \(d(t)\) is bounded below by a positive multiple of \(d_0\). Its boundary expands slowly enough that backward characteristics remain in the controlled collar, provided \(d_0\) is sufficiently small.

This addresses the boundary issue in applying the maximum estimate.

**Status.** Equation (3.1) and the interpolation calculation are checked. The complete commutator estimate, the two-sided version of (3.3), and the characteristic argument together are **not checked**.

**Likely failure.** The trapping criterion might fail to give uniform local mass bounds on all the required interior intervals without further assumptions on the background geometry.

### 3.1.3 Consequence for self-similar limits

If this estimate closes for arbitrarily large \(m\), a smooth untrapped solution satisfying (3.2) has a uniformly smooth collar at its singular cone.

In particular, any limit with \(a_C\to k^2<1\) and the corresponding bounded cone fields cannot develop the nonintegral power singularity of the rough self-similar family there.

This would turn the formal observation in `SECOND.md` §2.6 into an actual compactness argument, including the missing control of the lower jets.

One could then use the smooth self-similar exterior obstruction in `SS_EXTERIOR.md`. That report handles an exactly self-similar interior. The additional step for an asymptotically self-similar interior is to take late-time translates, obtain smooth convergence across the cone, and pass a strictly trapped sphere of the limiting exterior back to the original solution.

Only convergence on a finite spacetime neighborhood of that sphere is needed.

## 3.2 A sequence of scales can suffice for the self-similar case

Suppose the interior converges along a sequence of scales to a smooth self-similar interior, and assume the collar estimate of §3.1.

Take a further convergent subsequence of the two-sided collars. The limit has the prescribed self-similar interior, hence the same full jet on the singular cone.

The difference between the limiting exterior and the smooth self-similar exterior vanishes to every order there.

The weighted estimate in `SS_EXTERIOR.md` §4 is then especially powerful. Apply it from time \(-T\) to time zero on this eternal limiting solution. If the collar bounds are uniform, its right side tends to zero as \(T\to\infty\).

Thus the limiting collar must equal the smooth self-similar exterior. Extend through a finite region to the strict trapped sphere and use continuous dependence.

This would exclude **even a single self-similar subsequential blow-up limit** under the stated uniform hypotheses.

The same argument applies to an echoing limit with a known trapped exterior.

The key distinction is that trapping is an open condition at a finite rescaled location. The argument of `SHARP2.md` for non-monotone echoing blueshift, in contrast, compares two solutions at scales prescribed by their separation.

## 3.3 What to seek without a classified limit

I do not expect compactness alone to yield a self-similar or periodic limit.

A compact invariant set can have recurrent trajectories without periodic trajectories. The weak nonperiodic interiors in `UNIFORM.md` reinforce this concern, although they do not settle smooth realizability.

I would try to prove a weaker rigidity statement.

> Every eternal, uniformly smooth, untrapped limiting interior either develops a definite decrease of the central blueshift on each sufficiently long interval of logarithmic scales, or belongs to the self-similar class.

This is a statement about an observable, with no demand for periodicity.

### 3.3.1 A route through recurrent dynamics

After controlling the collar, take the compact hull of time translates of the renormalized solution. An invariant probability measure exists on each compact invariant component.

Write \(S_c\) for the central translation derivative used in `SHARP2.md` §4.

If an eternal orbit has \(S_c\geq0\) everywhere, try to derive a rigidity identity by averaging over the invariant measure. The useful candidate is the time derivative of a radial moment of the normalized mass profile.

The first calculation is
\[
\frac{d}{dt}\int_0^1 x^p N(t,x)\,dx.
\]

Use the mass flux equations to eliminate \(N_t\), integrate the transport term by parts, and exploit stationarity of the measure. Doing this for a continuum of \(p\) produces constraints on the averaged radial profiles.

The objective is an equality case that forces the two normalized scalar fluxes to have a fixed relation. The explicit spacetime in §4 below suggests testing relations involving
\[
2a-1+\theta\zeta.
\]

**Likely failure.** Averaged mass identities may leave too much freedom in the correlations between the two fluxes. I have not derived a coercive identity.

### 3.3.2 A more modest target using complexity

There is a useful alternative to classifying the invariant set.

Discretize central blueshift histories on successive logarithmic blocks to accuracy smaller than the observed decrease. Let \(N(M)\) be the number of distinguishable histories of length \(M\).

Suppose decreases occur with bounded gaps, and histories with a common code exclude label separations comparable to the scale of each decrease. The covering argument of `SHARP2.md` then gives approximately
\[
\dim_{\rm box}v_*(E)
\leq\limsup_{M\to\infty}
\frac{\log N(M)}{M|\log\rho|}.
\]

Zero entropy gives dimension zero. A sufficiently small positive entropy could already exclude an interval in the label variable.

This formulation includes quasiperiodic dynamics and certain more complicated recurrent sets.

The technical challenge is to control relative phases and the accumulated additive part of \(K_c\). Ordinary compactness on each fixed time interval does not bound \(N(M)\) adequately.

A sparse subsequence of echoing limits alone is insufficient for the separation argument. The prescribed separation between two singular labels may fall in an arbitrarily large gap between the good scales.

## 3.4 Smooth exterior perturbations in the almost maximal blueshift regime

There is an interesting exception to the usual obstruction for smooth exterior perturbations.

Put
\[
B(t)=t-\gamma(t).
\]

The amplification of a perturbation at label distance \(v\) is roughly \(e^\gamma f(v)\), and a fixed similarity width corresponds to \(v\sim e^{-B}\).

For fixed \(e=\langle a\rangle/(1-\langle a\rangle)<\infty\), flat perturbations lose. But suppose there are record times \(t_n\) such that
\[
B(t_n)=\max_{t\leq t_n} B(t),\qquad
B(t_n)\to\infty,\qquad
B(t_n)+\log t_n=o(\gamma(t_n)).
\tag{3.6}
\]

Then a different construction becomes possible.

Choose
\[
v_n=e^{-B(t_n)}t_n^{-p},\qquad
A_n=e^{-\gamma(t_n)}t_n^q,
\]
with \(p\) large and \(q>0\). Pass to a subsequence with disjoint shells and set
\[
f(v)=\sum_n A_n\,\psi(v/v_n),
\]
where \(\psi\) is a smooth bump supported in \([1/2,1]\).

For every fixed \(j\),
\[
\frac{A_n}{v_n^j}
=\exp\bigl(-\gamma(t_n)+jB(t_n)\bigr)t_n^{q+pj}
\longrightarrow0.
\]

Thus the perturbation extended by zero inside the cone is \(C^\infty\) and flat.

At time \(t_n\), its \(n\)-th shell has
\[
\sigma_n\asymp t_n^{-p},\qquad
L_n\asymp t_n^q.
\]

Consequently
\[
\sigma_nL_n^2\to0,\qquad
L_n^2\gg \log(1/\sigma_n).
\]

These are precisely the two competing inequalities in the last step of Theorem A.

### 3.4.1 Why record times are useful

The record condition ensures that the shell stays within a collar of width \(O(t_n^{-p})\) throughout its earlier evolution, assuming the standard comparison of \(\lambda\) with \(e^{-\gamma}\).

The exponential-in-time integration gain of assumption (A2) in Theorem A is unavailable here. Replace it by the crude factor \(t_n\).

For example, the expected estimates become
\[
|\Delta\log\lambda|
\lesssim t_n\sigma_n(L_n+L_n^2),
\]
and
\[
|\Delta w-f|
\lesssim A_n t_n^2\sigma_n(1+L_n).
\]

Choosing \(p>2q+3\) leaves room for these losses and logarithmic factors.

**Status.** The flatness and scale calculation are proved. The nonlinear bootstrap is **not checked**. In particular, the interaction of the infinitely many smaller shells needs a uniform envelope estimate.

If it works, this gives a genuine smooth version of the exterior instability mechanism for a class of singularities approaching the maximal average blueshift.

No fixed member of the known ladder satisfies (3.6). It is relevant to a hypothetical singularity drifting toward the infinite-rung limit.

## 3.5 What remains for isolation

Even if all self-similar limits are excluded and all the remaining profiles have recurring decreases, isolation requires control of transitions between distinct critical solutions.

I would seek a partial order on the limiting invariant sets, using the number of unstable directions as a candidate.

The desired statement is that, along the amplitude-selected exit of each higher solution, the orbit enters a trapping region before it can enter the stable set of a lower solution.

The relevant exit is a particular curve or circle selected by the amplitude derivative. It is unnecessary to classify the whole unstable manifold.

This restriction is important because `SHARP2.md` correctly identifies a topological obstruction to a universal exit hypothesis for solutions with several growing modes.

# 4. P3. An exact transition between the plateau states

## 4.1 An explicit limiting spacetime

This is the strongest new calculation I found.

Let \(q,\xi\in\mathbb R\), and set
\[
z=\tanh\frac{2q}{\sqrt3}.
\]

Consider
\[
\boxed{
\begin{aligned}
r^2&=e^{-2\xi}\cosh\frac{2q}{\sqrt3},\\
ds^2&=r^2\left[\frac43(-dq^2+d\xi^2)+d\Omega^2\right],\\
\phi&=\frac{\sqrt3}{2}\log\cosh\frac{2q}{\sqrt3}
-\frac{\xi}{\sqrt3}.
\end{aligned}}
\tag{4.1}
\]

This solves \(\operatorname{Ric}=2d\phi\,d\phi\).

For example, writing \(u=\log r\),
\[
u_q=\frac{z}{\sqrt3},\quad u_\xi=-1,\quad
\phi_q=z,\quad \phi_\xi=-\frac1{\sqrt3}.
\]

The scalar equation reduces to
\[
\phi_{qq}-\phi_{\xi\xi}
+2(u_q\phi_q-u_\xi\phi_\xi)=0,
\]
which follows immediately. Substitution also gives the two constraints and the radius equation.

Its compactness is
\[
N=\frac{3-z^2}{4},\qquad
\boxed{\mu=\frac{1+z^2}{4},\qquad
a=\frac{1+z^2}{3-z^2}.}
\tag{4.2}
\]

As \(q\to\pm\infty\), both ends approach the scale-invariant state with \(\mu=1/2\). The scalar velocity reverses.

At the middle of the transition,
\[
\mu=\frac14,\qquad a=\frac13.
\]

The spacetime has a singular center. It is a candidate for the limiting transition region of the ladder, outside the shrinking regular core.

I have not checked whether this exact solution has appeared previously under another coordinate system.

## 4.2 The number \(2.635\)

There is a small but important correction to the premise of P3. In `THIRD.md`, \(P\) in the variable \(t=-\log r_C\) grows. The product \(P(1-\langle a\rangle)\) approaches \(2.635\).

The explicit solution explains the second quantity.

On an incoming null ray, take \(\xi-q\) constant. Then
\[
dt=\left(1-\frac z{\sqrt3}\right)dq.
\]

One transition contributes
\[
\begin{aligned}
\int_{-\infty}^{\infty}(1-a)\,dt
&=\int_{-1}^1\frac{dz}{\sqrt3+z}\\
&=\log(2+\sqrt3).
\end{aligned}
\]

There are two transitions in a complete period. Hence the prediction is
\[
\boxed{
\lim_{n\to\infty}P_n(1-\langle a_n\rangle)
=2\log(2+\sqrt3)
=2.63391579385\ldots
}
\tag{4.3}
\]

This is conditional on convergence to the transition and negligible remaining integrated defect on the long plateaux.

| Rung | Reported product | Difference from (4.3) |
|---|---:|---:|
| 1 | 2.115009 | −0.518907 |
| 2 | 2.608945 | −0.024971 |
| 3 | 2.630993 | −0.002923 |
| 4, candidate | 2.634406 | +0.000490 |

The fourth-rung discrepancy is comparable to the uncertainty one should allow for the background approximation.

## 4.3 Independent checks against the stored solutions

Let \(\Theta=\theta\) on the cone and \(F=d\phi_C/dt\). The exact transition satisfies
\[
\Theta=\frac{z+1/\sqrt3}{1+z/\sqrt3},
\qquad
F=\frac{z-1/\sqrt3}{1-z/\sqrt3}.
\]

Eliminating \(z\) gives two parameter-free tests:
\[
\boxed{
F=\frac{2\Theta-\sqrt3}{2-\sqrt3\Theta},
\qquad
a=\frac{1+F\Theta}{2}.
}
\tag{4.4}
\]

At fixed outgoing cone, with \(x=r/r_C\), its radial equation is
\[
\boxed{
\frac{d\Theta}{d\log x}
=(1-\Theta^2)(\sqrt3-\Theta).
}
\tag{4.5}
\]

I used the local solver routines in memory, with bytecode writing disabled, to sample `P3a_K56.npz`, `p4_E_125_K24.npz`, and `p4_L_38_K24.npz`.

At the phase of minimum \(a_C\), I initialized (4.5) with the sampled cone value of \(\Theta\). No radial parameter was fitted.

For `p4_E_125_K24` I obtained:

| \(r/r_C\) | Exact model \(\theta\) | Numerical \(\theta\) | Exact model \(\mu\) | Numerical \(\mu\) |
|---:|---:|---:|---:|---:|
| 0.9 | 0.48855 | 0.48869 | 0.25382 | 0.25417 |
| 0.7 | 0.18419 | 0.18422 | 0.29839 | 0.29882 |
| 0.5 | −0.40589 | −0.40688 | 0.40863 | 0.40920 |
| 0.4 | −0.73875 | −0.73850 | 0.46280 | 0.46348 |
| 0.3 | −0.93442 | −0.93382 | 0.49108 | 0.49243 |
| 0.2 | −0.99247 | −0.97598 | 0.49899 | 0.50426 |

The other fourth-rung candidate also agrees. At \(x=0.5\), it gives \(-0.40016\) against \(-0.40027\).

On the third rung, the corresponding discrepancy is larger, approximately \(0.017\).

On a time interval of radius one about the transition, the maximum residuals of the two identities in (4.4) were approximately

| Background | Residual in \(a\) | Residual in \(F\) |
|---|---:|---:|
| Third | 0.030 | 0.056 |
| Fourth, first candidate | 0.0035 | 0.0118 |
| Fourth, second candidate | 0.0034 | 0.0137 |

These are floating-point checks using the existing solution reconstruction. No certification or independent PDE solver was used.

The agreement in both space and time makes (4.1) a compelling candidate for the outer transition.

## 4.4 Why the period increment is close to \(3.64\)

The static plateau has its own natural oscillation frequency.

Use polar-areal coordinates on the plateau, with \(\rho=\log r\). Write its metric as
\[
ds^2=2r^2(-dT^2+d\rho^2)+r^2d\Omega^2,\qquad
\phi=T.
\]

Let \(l\) be the perturbation of the logarithm of the radial metric coefficient, \(d\) that of the lapse, and \(p=\delta\phi\).

The linearized constraints give
\[
l_\rho=-l+p_T-d,\qquad
d_\rho=3l+p_T-d,\qquad
l_T=p_\rho.
\]

Eliminating \(p,d\) gives
\[
l_{\rho\rho}+2l_\rho+4l=l_{TT}.
\]

Thus for \(Y=e^\rho l\),
\[
\boxed{Y_{TT}=Y_{\rho\rho}+3Y.}
\tag{4.6}
\]

The static spatial exponents are
\[
-1\pm i\sqrt3.
\]

These agree with the static-core linearization implicit in the project's `core.py`. The spacetime calculation additionally supplies the time-dependent operator.

The observed increments are remarkably close to
\[
\boxed{
\Delta H=\frac{\pi}{\sqrt3}=1.81379936\ldots,
\qquad
\Delta P=\frac{2\pi}{\sqrt3}=3.62759873\ldots.
}
\tag{4.7}
\]

In particular,
\[
P_3-P_2=3.62866383\ldots
\]
differs from the prediction by approximately \(0.00107\).

My conjecture is that successive rungs correspond to an additional half-turn of the spatial oscillation during each half-period.

The missing calculation is the relation between the physical logarithmic length traversed by the matching solution and \(H\). The static radial calculation alone does not establish that relation.

## 4.5 The linearization of the exact transition

There is more structure in (4.1).

In conformal coordinates write
\[
ds^2=e^{2\omega}(-dq^2+d\xi^2)+r^2d\Omega^2,
\quad u=\log r,\quad
l=\omega-u,\quad A=\frac{\phi}{\sqrt3}-u.
\]

On the explicit solution,
\[
l=\frac12\log\frac43,\qquad A=\frac23\xi.
\]

Consider perturbations proportional to \(e^{k\xi}\). Denote their coefficients in \(u,l,A\) by \(U,L,B\), respectively.

The combination
\[
D=L-\frac32kB
\]
eliminates the residual conformal-coordinate gauge variation.

I obtain the following scalar equation from the linearized evolution equations and constraints:
\[
\boxed{
D''+2u_qD'-\left((k-1)^2+\frac53\right)D=0.
}
\tag{4.8}
\]

For clarity, two intermediate identities are
\[
\begin{aligned}
D''-k^2D
&=(1-k/2)(L''-k^2L)-\frac{4k}{3}D,\\
0&=\frac{k-2}{2}(L''-k^2L)
+\frac{8-2k}{3}D-2u_qD'.
\end{aligned}
\]

Combining them gives (4.8).

Now set \(k=1+i\eta\), and remove the first derivative by writing
\[
Y=\sqrt{\cosh(2q/\sqrt3)}\,D.
\]

The equation becomes
\[
\boxed{
Y''+
\left[
\eta^2-2-\frac13\operatorname{sech}^2
\left(\frac{2q}{\sqrt3}\right)
\right]Y=0.
}
\tag{4.9}
\]

Equivalently, with \(z_0=2q/\sqrt3\),
\[
Y_{z_0z_0}
+\left[\frac34(\eta^2-2)-\frac14\operatorname{sech}^2z_0\right]Y=0.
\]

This is a Pöschl–Teller scattering problem at a particularly simple parameter.

The derivation is algebraic. The full reconstruction of the metric perturbation from \(D\), including exceptional spectral parameters and the function spaces at the two ends, is **not checked**.

One useful immediate observation is that the transition has no bounded two-ended zero-energy resonance in this scalar equation. At \(\eta^2=2\), integration against \(Y\) yields the positive form
\[
\int\left(|Y'|^2+
\frac13\operatorname{sech}^2(2q/\sqrt3)|Y|^2\right)dq.
\]

A bounded solution at both ends must vanish.

## 4.6 A proposed mechanism for \(2n-1\)

The combination of (4.6) and (4.9) suggests the following program.

### 4.6.1 Build a transfer matrix from three pieces

Decompose a large-rung solution into

1. a regular inner core,
2. a long region near the static state,
3. the explicit transition (4.1).

The transition matrix can be computed analytically from (4.9), initially for complex Mellin frequency away from exceptional values.

The long static region has explicit oscillatory and growing solutions from (4.6).

The only numerically supplied object should eventually be the inner-core boundary map.

### 4.6.2 Count crossings instead of searching for roots

At zero growth rate, the static equation has phase advance \(\sqrt3\,\Delta\rho\). If adding a rung adds one half-turn in each half-period, the full matching problem gains two crossings.

The desired index recursion is
\[
\operatorname{ind}(n+1)-\operatorname{ind}(n)=2.
\]

Together with the first-rung index one, this gives \(2n-1\).

The mechanism could be made precise through a Maslov index of the matching subspaces, provided a conserved flux pairing makes the relevant reduced transfer problem symplectic and the crossings have a fixed orientation.

Equation (4.9) is useful here because its scalar Wronskian is conserved and its potential is explicit. Its absence of a zero-energy resonance removes one possible source of changes in the matching index.

### 4.6.3 The role of the sign reversal

Work with the half-period evolution composed with \(\phi\mapsto-\phi\). Remove the exact phase, scalar-shift and singular-label modes before computing the index.

The whole-period map is the square of this reduced half-period map. The two conjugate spatial oscillation channels should then contribute a pair of crossings whenever the matching phase advances by \(\pi\).

This gives a plausible explanation for the increment by two. The unpaired first mode would come from the lowest regular-core instability.

**Important limitation.** I have not proved that the matching problem is self-adjoint, that the core contributes a fixed index, or that its logarithmic matching length increases by exactly \(\pi/\sqrt3\). These are substantial missing steps. In particular, the complex pairs reported at higher dimensions warn against assuming a Sturm theorem for the original Floquet operator.

### 4.6.4 The first numerical experiment

For rungs two through four:

* Fit the transition by (4.1).
* On the adjoining plateau, express each known growing mode in the two solutions of the static equation.
* Measure the ratio of their coefficients before and after the transition.
* Compare it with the analytic scattering matrix of (4.9).
* Independently extract the phase of the decaying spatial oscillation of the background.

This would tell us whether the same transfer matrix explains both the period spacing and the index increment.

The existing fourth-rung candidates are adequate for this preliminary experiment. A converged fourth-rung solution becomes necessary for the actual count.

# 5. P4. A replacement for amplitude ordering without symmetry

## 5.1 Order the angular energy after transport

The steering calculation is compelling evidence against global amplitude ordering. It remains a model calculation for the absence of trapping at the larger amplitude.

The replacement I would pursue is ordering of an elliptic functional of the **transported focusing measure**, evaluated at one scale.

At leading short-pulse order, the relevant equation from `STAR4.md` is
\[
P(R)=R-\Delta R+\frac{|\nabla R|^2}{R}
=\frac M2.
\]

Let \(R[M]\) be its positive solution, and define
\[
\mathcal T(M)=\min_{\mathbb S^2}R[M].
\]

There is a useful exact dual representation for this quantity.

## 5.2 A variational formula for the angular trapping functional

For a smooth vector field \(Z\) on the sphere, put
\[
L_Z=1-\Delta+2Z\cdot\nabla-|Z|^2.
\]

Completing the square gives
\[
P(R)-L_ZR
=R|\nabla\log R-Z|^2.
\]

Consequently, whenever \(L_Z\) has positive principal eigenvalue,
\[
R[M]\leq\frac12 L_Z^{-1}M.
\]

Equality is attained by \(Z=\nabla\log R[M]\). The corresponding operator has positive principal eigenvalue, since it maps a strictly positive function to the nonnegative nonzero function \(M/2\).

Thus
\[
\boxed{
R[M](x)=
\frac12\inf_{Z:\lambda_1(L_Z)>0}
(L_Z^{-1}M)(x).
}
\tag{5.1}
\]

Taking the infimum over \(x\) gives the same representation for \(\mathcal T\).

This proves the following properties directly.

* \(\mathcal T\) is increasing in the focusing measure.
* It is positively homogeneous.
* It is concave.
* It is superadditive for nonnegative measures.

In particular, the numerical concavity observation in `STAR4.md` §3.4.7 has a simple analytic explanation.

The formula also identifies a family of positive test kernels against which a transported measure should be compared.

## 5.3 A quantitative way to include steering

Suppose the focusing measure on a later cone varies with a family parameter \(\tau\) as
\[
\partial_\tau M=gM-\operatorname{div}(Mb).
\]

Here \(g\) measures genuine energy amplification and \(b\) describes the change in angular transport.

At a fixed background let
\[
Z_*=\nabla\log R[M],
\]
and let \(G_x\) be the positive Green kernel for \(L_{Z_*}^{-1}\).

Linearizing the marginal-section equation gives
\[
\boxed{
\partial_\tau R(x)=
\frac12\int_{\mathbb S^2}
M\bigl(gG_x+b\cdot\nabla G_x\bigr)\,d\omega.
}
\tag{5.2}
\]

This is the comparison I would try to propagate.

The first term is favorable. The second is the steering contribution, with its physically relevant angular weight.

A sufficient local ordering condition is
\[
\int M gG_x>
\left|\int M b\cdot\nabla G_x\right|
\]
at every minimizing point of \(R\).

The statement does not require the shear energy to increase generator by generator.

It also explains the contrast between the short pulse and the three-beam arrangement. For a short pulse, angular transport changes little over the propagation interval. In the beam construction the accumulated displacement is large relative to the angular scale of the focused packet.

**First calculation.** Derive the transport estimate for the right side of (5.2) using the angular shift equation in the axisymmetric Bondi–Sachs system quoted in `STEER.md`. This is a scalar integral estimate with an elliptic weight.

**Likely failure.** The Green kernel gradient becomes large near angular concentration. Scale-invariant control of the displacement alone will be insufficient. One likely needs angular regularity relative to the concentration scale.

## 5.4 Local ordering near a singular point

A reasonable conditional theorem would be the following.

Suppose a singular cone has uniformly controlled rescaled geometry on a sequence of shrinking collars. Suppose that on each collar the transported shear and scalar focusing measure admits a perturbation for which the positive term in (5.2) dominates steering and the lower-order geometric errors by a fixed margin.

Then an open set of such perturbations produces strictly trapped sections arbitrarily close to the singular point.

The principal new input would be uniformity of the Green-kernel estimate on the rescaled collars.

For a non-round background the marginal-section operator also contains torsion, a nonconstant zeroth-order coefficient, and curvature terms. The abstract comparison remains available whenever the linearized elliptic operator has positive principal eigenvalue.

This is where I would use the stability operator of marginally outer trapped surfaces.

## 5.5 A local description of threshold walls

For smooth genericity near a known critical solution, I would put more weight on a Morse or Conley description than on any global mass monotonicity.

Define a scale-invariant neighborhood of a concentrating solution in the quotient by translations, rotations, and scaling. Seek an isolating neighborhood with two controlled exits.

The new element relative to a purely spherical graph transform is to attach to each exit a geometric certificate:

* a regularity estimate on the expanding side;
* a positive marginal-section functional, with error bounds, on the concentrating side.

For several concentrating centers, use a separate isolating neighborhood for each center. The total threshold can then have several sheets and intersections. Steering changes which sheet a family encounters.

The genericity target becomes a statement that the trapped and regular exits exhaust the complement of stable sets of positive codimension, locally in scale.

I would not expect a Hawking-mass monotonicity along arbitrary cones to provide this classification. Even when a mass is monotone, it contains insufficient information about where different packets meet.

There remains a separate global problem. A trapped surface in one concentrating region does not, without additional hypotheses, prove completeness of future null infinity.

# 6. Ranked research priorities

The probabilities below are my subjective estimates for obtaining a nontrivial theorem from the indicated project within roughly two years. They are not probabilities of proving full weak censorship.

| Rank | Project | Concrete theorem sought | Probability |
|---:|---|---|---:|
| 1 | **Exact transition solution and scattering, P3** | Establish the explicit outer model, its linear scattering theory, and a conditional asymptotic period law | **85%** |
| 2 | **High-derivative collar estimate, P2** | Exclude rough self-similar subsequential limits under bounded cone geometry and a uniform blueshift window gap | **60%** |
| 3 | **Interval-variance quartic representation, P1** | Prove integrated fourth-order positivity for all smooth profiles, first for (E), then for mixed (F) | **45%** |
| 4 | **Elliptic dual functional with steering, P4** | Prove a quantitative local ordering theorem allowing controlled angular transport | **40%** |
| 5 | **Clock-free response and wave-energy duality, P1** | Prove finite-amplitude ordering at arrival beyond small-slope perturbation theory | **25%** |

For the complete \(2n-1\) index law, I would presently assign about **15%**. The explicit transition makes the outer matching tractable, but the regular-core matching remains open.

For universal amplitude ordering at every regular solution, my estimate is about **12%** for a proof in that period.

The most consequential immediate calculation is to attack (2.7) using interval variance decomposition. The most promising independent discovery is (4.1). It supplies an explicit limiting spacetime, a predicted numerical constant, and a scalar scattering equation for a problem that previously depended almost entirely on numerical backgrounds.