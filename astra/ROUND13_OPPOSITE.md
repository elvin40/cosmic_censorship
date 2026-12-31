# 127.0 A single imprisoned generator on a noncompact exit patch

**PROVED under stated inputs.** Use either full smooth vacuum data space of 77. Suppose some extension has a smooth open null hypersurface $H$ in its future boundary and a smooth Lorentzian metric up to it from the inside. Require a one-sided collar locally at each point of $H$ in the development, on the past side. The extension need not be vacuum beyond $H$. Assume $H$ is totally geodesic. If just **one** future generator remains in a compact subset of $H$ from some point onward, has no future endpoint in $H$, and has finite remaining affine length, the development contains a nonempty open set with a nonzero Killing field. No compactness of $H$, periodic flow or constant surface gravity is assumed. Equivalently the generator can be specified as a forward orbit for a smooth nonvanishing future null tangent field, defined for all forward flow time in a compact subset and affinely incomplete. Reverse time for past exits.

By 121 and 123, this mechanism is excluded for a comeagre subset of the unrestricted data. A failure open cannot rely on this mechanism for all its members. The property is tested on any extension with the indicated smooth patch, even if the remainder of the boundary is irregular.

**CITED for comparison only, opened.** [Friedrich–Rácz–Wald, Theorems 3.1, 4.1 and Proposition 4.1](https://arxiv.org/pdf/gr-qc/9811021) use periodic Gaussian null coordinates and an auxiliary bifurcation surface in their compact setting. I use the bifurcation idea locally. [Gurriaran–Minguzzi, Theorem 7](https://arxiv.org/pdf/2108.04056), reopened here, treats constant surface gravity on compact nondegenerate horizons. Section 93 treats the entire smooth compact horizon. Here the issue is whether removing most of the horizon and replacing closed generators by drifting ones can evade those exclusions.

## 127.1 A uniform tube and a normalized generator

Write $n$ for a smooth nonvanishing future null field on $H$, for example normalized with a smooth positive definite auxiliary metric. The ambient metric on the collar is denoted $g$. On $H$ let $q$ be its induced degenerate metric. Total geodesy gives
$\nabla_X n=\omega(X)n$ for tangent $X$, since $\nabla_X n$ pairs to zero with every tangent vector. In particular $\mathcal L_n q=0$. Also $i_n d\omega=0$. In fact $R(X,Y)n=d\omega(X,Y)n$ for tangent arguments by direct differentiation. Contracting $\mathrm{Ric}(X,n)$ in a null frame $(n,m,e_1,e_2)$ with $g(n,m)=-1$ gives $d\omega(n,X)$ up to sign, since the screen traces pair multiples of $n$ with spatial vectors and the contraction pairing the curvature output with $n$ vanishes. Vacuum extends by continuity to $H$.

Let $z(t)$ be the orbit as in the statement, with compact closure $K\subset H$. Along it choose smooth lifts $E_1,E_2$ of the screen basis transported by the $n$ flow on $TH/\mathbb R n$, choosing representatives orthogonal to $n$ for the auxiliary metric. Their $q$-orthonormality follows from flow invariance. These pairs lie in a compact set of adapted frames over $K$, and their parameter derivatives are bounded in all orders in finite charts. Indeed the screen transport is a smooth autonomous flow on the bundle of such frames induced by the derivative of the $n$ flow on the quotient. Each time derivative is obtained by iteration of its smooth generating vector field on a compact set.

For all $t\ge0$ and $|x|<a$ on a fixed small two-disk use
\[
                 F(t,x)=\exp_{z(t)}(x^A E_A(t)).
\]
Here one uses the smooth induced torsion free connection on $TH$ obtained by restriction of the ambient connection. All derivatives have uniform bounds by compactness after decreasing $a$. The pullback is a coordinate chart locally everywhere on this tube, with uniformly bounded inverse derivatives on local branches, by the independent columns at $x=0$ and compactness. There may be many overlaps.

Crucially $F_t=\alpha n$ with $1/2\le\alpha\le2$. In a flow box for $n$, $q=q_{AB}(y)dy^A dy^B$ with $y$ transverse and the coefficients independent of flow time. The induced connection preserves $q$ and is torsion free. Its transverse Christoffels with a flow index are zero by $\nabla_X n=\omega(X)n$ and torsion freeness, and its other transverse output coefficients are those of the transverse Riemannian metric by the metric and torsion equations. Thus each exponential segment projects to the transverse metric geodesic with the indicated projected initial frame. These initial projections are locally independent of $t$ by flow transport. Use finitely many such boxes with smaller interiors covering $K$ and decrease $a$ so segments remain in one of these boxes for nearby times. The transverse projections of $F$ are locally constant in $t$. The claimed bounds follow by continuity with uniform derivative control and $\alpha(t,0)=1$.

Write $F^*\omega=b\,dt+c_A\,dx^A$. Then $\partial_A b=\partial_t c_A$. Consequently
\[
 \int_0^v [b(t,x)-b(t,0)]\,dt
            =\int_0^1 x^A[c_A(v,sx)-c_A(0,sx)]\,ds .
\]
The right hand side is bounded uniformly with all transverse derivatives. The affine length from a point with initial velocity $n$ equals
\[
      \ell(F(t,x))=\int_t^\infty
           \alpha(v,x)\exp\left(\int_t^v b(w,x)\,dw\right)dv.
\]
Indeed the affine tangent is $n$ times the inverse exponential, by the generator equation. The tube covers all future flow time from any of its points since $\alpha\ge1/2$. Starting the tube slightly earlier than zero is harmless. By the identity above and finite length on the central orbit the integral converges, also after all transverse derivatives, uniformly on compact starting-time intervals. Time derivatives follow from $\partial_t\ell=-\alpha-b\ell$. The answers agree on all overlaps since they use the same future orbit and normalization. This gives a positive smooth function on an open neighborhood of the **whole closure** $K$. To see coverage of limit points, the coordinate images around every $(t,0)$ contain a ball of fixed auxiliary radius, by the uniform invertibility and second derivative bounds in a finite atlas (apply contraction after constant linear normalization). Allow a small negative time interval for the first point.

Now $k=\ell n$ satisfies $\nabla_k k=-k$ by the length equation. Its integral curve through the central point exists for all future times in $K$ since $\ell$ is positive with compact upper and lower bounds there. Put $\nu=\omega+d\log\ell$. Then $\nabla_X k=\nu(X)k$ and $\mathcal L_k\nu=i_k d\nu+d(\nu(k))=0$. Hence $k$ preserves the Riemannian metric $q+\nu^2$ on this neighborhood. The flow of a sufficiently small transverse disk through the point now exists for all forward times within a compact subset of that neighborhood. Indeed take the disk inside a small Riemannian ball, join its points to the center by short segments, and flow the whole ball. Length preservation keeps all images within that same small distance of $K$. A sufficiently small closed thickening of $K$ is compactly contained in the neighborhood, so finite-time failure is impossible by the ODE continuation theorem. These flow charts and their derivatives have uniform bounds at all orders on a smaller disk. For first derivatives use local isometry and compactness. For higher derivatives differentiate the local isometry identity for the connection, which expresses second derivatives via the two sets of Christoffels and the first derivatives, then iterate. Flow-time derivatives also follow directly from the vector field.


## 127.2 Bounded jets replace periodicity

Use $u$ for the normalized flow time. Extend the immersion by null geodesics with affine parameter $r$ starting on the hypersurface, orthogonal to the transverse disks and with initial pairing $-1$ with $k$. They point to the future, so $-\delta<r<0$ is inside. All coefficient bounds, including all derivatives, are uniform for $u\ge0$ by compactness and smoothness. Indeed the transverse tangents keep a nonsingular screen metric by $q$ invariance. This determines the null transverse vector smoothly with uniform bounds. The geodesic flow through these compact sets of vectors exists for a common short interval. Invertibility and sidedness hold on a uniform interval by a finite cover of the compact set, allowing overlaps. Use signature $(-+++)$. The metric is
\[
 -2du\,dr+Fdu^2+2h_A du\,dx^A+\gamma_{AB}dx^A dx^B,
 \qquad F|_0=h|_0=0 .
\]
Here $F$ now denotes a scalar coefficient. The $r$ components are constant by differentiation along the geodesics and null speed. At $r=0$ one has $F_r=-2$, $(h_A)_r=2\nu_A$ from $\Gamma^u_{iu}=\partial_r g_{iu}/2$, and $\gamma|_0$ and $\nu_A$ are independent of $u$ by the two invariances. Horizon restrictions are taken from the smooth inner side.

All Taylor coefficients at $r=0$ are independent of $u$. Suppose $\gamma$ is known independent through degree $n-1$ and $h,F$ through degree $n$ for $n\ge1$. In $\mathrm{Ric}_{AB}$ at order $n-1$ the terms involving the unknown $C_{AB}=[r^n]\gamma_{AB}$ sum to
\[
                         n\,\partial_u C_{AB}-n^2 C_{AB}.
\]
To verify, inverse components have $g^{ur}=-1$, $g^{uu}=g^{uA}=0$, $g^{rA}=h^A$, $g^{rr}=-F+h^Ah_A=2r+O(r^2)$, with spatial raising by $\gamma^{-1}$. The $u,r$ Christoffels with two disk arguments are
\[
 \Gamma^u_{AB}=\tfrac12\partial_r\gamma_{AB},\qquad
 \Gamma^r_{AB}=\tfrac12(\partial_u\gamma_{AB}-D_Ah_B-D_Bh_A
                                      -g^{rr}\partial_r\gamma_{AB}),
\]
with $D$ the disk connection. Differentiating in $u,r$ respectively gives the displayed unknown terms. Disk divergence contributes none, since $\Gamma^C_{AB}$ has the disk symbols plus $-h^C\partial_r\gamma_{AB}/2$. The trace Christoffels $\Gamma^a_{ai}=\partial_i\log\sqrt{\det\gamma}$ enter differentiated only in disk directions for the differentiated trace. In the product $\Gamma^a_{ai}\Gamma^i_{AB}$ the possible unknown at order $n-1$ multiplies $\Gamma^r_{AB}|_0=0$ or the zero $u$-trace at zero. In the other product $-\Gamma^a_{Bi}\Gamma^i_{Aa}$ the only unsuppressed unknown terms at that order arise from $\Gamma^u_{BC}$ or $\Gamma^C_{Br}$ and their counterparts with $A,B$ exchanged. Their paired factors are $\Gamma^C_{Au}|_0=0$ or $\Gamma^r_{AC}|_0=0$. This includes $n=1$, since the zero factors are independent of the unknown. Higher coefficients cannot contribute by the same formulas. Thus the vacuum equation has the displayed form plus a known function of $x$ alone. Boundedness through all $u\ge0$ excludes the homogeneous $e^{nu}$ solution.

Next in $\mathrm{Ric}_{ri}$, $i=A,u$, at order $n-1$ the only degree $n+1$ coefficient is $-[n(n+1)/2]\,[r^{n+1}]g_{ui}$. Indeed $\Gamma^r_{ri}=(-\partial_r g_{ui}+h^C\partial_r g_{Ci})/2$ and the divergence differentiates it in $r$. The trace derivative is $-\partial_i\partial_r\log\sqrt{\det\gamma}$, and all other terms contain at most one radial derivative per factor. Since $h^C|_0=0$ there is no other unknown. This determines both missing coefficients independently of $u$. Induction proves the assertion.

## 127.3 Two characteristic sheets

Put $U=e^{-u}$ and $r=-UV$ on a small positive quadrant. Substitute $F=-2r+r^2 f$ and $h_A=r H_A$. Then
\[
     g=-2dU\,dV+ V^2 f\,dU^2+2V H_A dU\,dx^A+\gamma_{AB}dx^A dx^B .
\]
The coefficients $f,H,\gamma$ are evaluated at $(-\log U,-UV,x)$. They extend smoothly to the closed quadrant. Indeed Taylor in $r$ through any order $m$ gives a polynomial in $-UV$ with coefficients depending only on $x$. The remainder is $(-UV)^{m+1}$ times a function with all fixed derivatives bounded uniformly by Taylor's formula and the tube bounds. Differentiating fewer than $m+1$ times in each of $U,V$ leaves a positive power of each of them, since $\partial_U$ costs at most one inverse $U$ and similarly for $V$. This proves the smoothness assertion in every order by integration of the limiting derivatives, including at the corner. The field
\[
                          X=-U\partial_U+V\partial_V
\]
has $\mathcal L_X g$ vanishing to all orders on both faces, by invariance of the polynomial terms and the preceding remainder estimate. Both faces are null.

For using ordinary smooth wave equations extend each of the three coefficient functions through the faces by smooth representatives of the same radial jets. For example use the Taylor series at $r=0$ with the $j$-th term multiplied by a cutoff equal to one near zero and supported in $|r|<a_j$. Take $a_j$ small enough that each term of degree $j\ge1$ has norm through order $j-1$ below $2^{-j}$ on a smaller disk, possible since the derivatives leave at least one power of $a_j$. This gives convergent tails in every fixed order and the required jets. Using these smooth jet representatives evaluated at $r=-UV$ off the positive quadrant gives a smooth metric on a neighborhood of the corner by agreement of all jets on the faces. No vacuum assertion is needed outside.

## 127.4 An actual local symmetry

Use time increasing with $U+V$ in this auxiliary problem, opposite to the original physical orientation. Shrink to a small coordinate box about the center of the corner disk. Normalize the disk coordinates by a constant linear map. Interpolate to the flat values by a cutoff inside this box and extend as flat on $\mathbb R^4$. The metric stays uniformly close to Minkowski. Thus $t=(U+V)/\sqrt2$ is temporal with Cauchy slices, by uniform causal speeds and continuation at any finite limiting time. Preserve the displayed metric form, with $f,H$ cut off and $\gamma$ uniformly positive.

The closed positive quadrant is future invariant. Indeed $\partial_V$ is future null, giving $\dot U\ge0$ on future causal tangents. Completing the disk square gives $\dot V\ge-C V^2\dot U$ if $\dot U>0$. When $\dot U=0$ a future causal vector is proportional to $\partial_V$. Thus $V$ cannot cross from nonnegative to negative by the scalar inequality in the $t$ parametrization.

Let $L$ be the covariant wave operator on vector fields, the trace of the second derivative with a global sign reversal allowed to match conventions. Inside the positive quadrant before spatial cutoff, $\Box X$ vanishes to infinite order at the faces, since there $\mathrm{Ric}=0$ and
\[
 \nabla^a(\mathcal L_X g)_{ab}-\tfrac12\nabla_b \operatorname{tr}\mathcal L_X g
                     =\Box X_b+\mathrm{Ric}_{ba}X^a
\]
by commuting the contracted derivatives. Take source $-L X$ in the quadrant multiplied by a smooth compact cutoff supported where the metric is unchanged and equal to one near the corner. Set the source zero outside the quadrant. This is smooth. **CITED, opened.** [Bär–Ginoux–Pfäffle, Theorem 3.2.11](https://arxiv.org/pdf/0806.1036#page=91) supplies a smooth solution $Y$ with zero data before the source and support in its causal future. For the one-sided support statement the theorem gives support in the union of causal future and past. At any event outside the causal future, cut the source off just after the event's time, so its remaining support avoids also the causal future of the event. This is possible by compactness and positive time separation from the event of the original source points in its causal future, since the event itself is outside the closed support. Uniqueness on an open past time strip containing the event and the initial slice gives the same value there. Events before the initial slice have zero solution by uniqueness. Thus $Y$ vanishes to all orders on the faces since it is supported in the closed quadrant.

In a smaller corner box in the quadrant $Z=X+Y$ now satisfies $\Box Z=0$. Let $p=\mathcal L_Z g$. Its trace-reversed divergence vanishes by the same identity, and the linearized Ricci tensor on $p$ is zero by naturality and vacuum. In detail the variation of the connection is
$\delta\Gamma^c_{ab}=(\nabla_a p_b{}^c+\nabla_b p_a{}^c-\nabla^c p_{ab})/2$.
Taking $\nabla_c\delta\Gamma^c_{ab}-\nabla_b\delta\Gamma^c_{ac}$ and using the trace-reversed divergence yields
\[
 \Box p_{ab}=[\nabla_c,\nabla_a]p_b{}^c+[\nabla_c,\nabla_b]p_a{}^c .
\]
The right hand side is a smooth algebraic curvature operator on $p$. Since all jets of $p$ vanish at both faces, extend it by zero outside the quadrant. It satisfies this linear wave equation on the entire smaller box. Multiply by a cutoff equal to one on a neighborhood of the corner center, compactly supported in the box, to get a global wave equation with smooth compact source supported away from the center and in $t\ge0$. There are zero data at negative time. By the same wave theorem and the uniform causal speeds this cutoff solution vanishes in a yet smaller neighborhood of the center. Hence $Z$ is Killing on the inner quadrant there. It is nonzero on some open subset as $X=-U\partial_U$ on $V=0,\ U>0$ and $Y$ vanishes there. Restrict the immersion to a regular open coordinate patch of the physical development to obtain its nontrivial local Killing field. No descent around a closed loop is needed.

## 127.5 Tests that failed

**HEURISTIC.** I tried to replace the exactly symmetric cylinder of 113 by a smooth future exit carrying a wandering family of generators. Without periodicity one might expect free radiation to enter from the sides of a small tube. On a smooth totally geodesic patch even a single forward-trapped orbit with finite affine future length makes that plan fail. The transverse screen metric is conserved. The resulting tube has uniformly controlled coefficients and supplies the second characteristic sheet after unwrapping. A singularity developing in another region or loss of a global Killing field cannot restore genericity.

**HEURISTIC.** Starting with only one bounded-affine-length generator, I first tried to rescale the field by the remaining affine length directly. Pointwise convergence of a future integral does not imply smoothness or even a neighborhood of convergence. The transverse exponential tube and the identity $i_n d\omega=0$ supply that missing estimate. A second shortcut, treating vanishing jets of a smooth deformation tensor as an exact symmetry, is invalid. Smooth functions can be flat on a null sheet without vanishing in its interior. The second sheet and wave construction are needed here.

**CONJECTURE.** A stable smooth counterexample would have to evade at least one geometric hypothesis at every such patch for residual data. Generators may leave all compact subsets of the smooth horizon patch, the horizon may have nonzero null second form, or remaining affine length may be infinite. A merely Lipschitz exit need not supply the smoothness used even for the first tube. I cannot rule out these escapes or construct a smooth extendible datum with dense rank. My subjective chance of excluding one further escape by this approach in another comparable round is 7 percent, and of excluding all stable Lipschitz failures below 1 percent.


## 127.6 An alternative based on trapped patches

**PROVED under stated inputs.** In 127.0 one can replace total geodesy on $H$ by the following assumptions. There is an open patch $A\subset H$ with compact closure in $H$, preserved into itself by the backward flow of a smooth future generator $n$ on $H$ for every backward time. Each of its generators is affinely complete to the past in this patch. The single specified future trapped orbit has compact closure inside $A$ and finite future affine length. No condition on the null second form is required outside $A$.

Here is the proof. For an affine future tangent $l$ along a generator, the optical endomorphism $S$ of the screen is induced by $X\mapsto\nabla_X l$. It is well-defined modulo $l$ since $\nabla_l l=0$, and symmetric by orthogonality of $l$ to $H$ and torsion freeness on its tangent fields. One can choose $l$ locally affine in a flow box and compute on a Lie-transported screen basis $X$ modulo $l$. Commuting derivatives gives $\nabla_l\nabla_X l=R(l,X)l$. The derivative of the argument $X$ contributes $S^2X$ by $\nabla_l X=\nabla_X l$. The trace of the curvature term vanishes by vacuum. Therefore $\theta=\operatorname{tr} S$ satisfies $d\theta/ds=-\operatorname{tr} S^2\le-\theta^2/2$ in affine time $s$, with this computation valid along the entire orbit by changes of flow box. A positive value would stay positive to the past, with $(1/\theta)'\ge1/2$, impossible on a past complete orbit. Thus $\theta\le0$ and the expansion for $n$ is also nonpositive by positive rescaling.

On $H$ take the positive smooth density obtained by evaluating the screen area on two complementary tangent vectors and assigning unit length to $n$ perpendicular to a smooth complement. This is independent of complement since changing the representative only adds a multiple of $n$. The density has finite integral on $A$ by compactness of its closure. Its Lie derivative along $n$ is the expansion for $n$ times the density. Indeed on a basis formed by $n$ and two Lie-transported vectors the area derivative is half the screen metric trace of $\mathcal L_n q$, precisely the expansion. Thus each backward flow map on $A$ has Jacobian at least one. Its image lies in $A$ and the map is injective, forcing Jacobian exactly one by finite volume and continuity. Consequently the expansion vanishes on $A$. The affine trace equation and symmetry force $S=0$ throughout $A$. This is total geodesy there by differentiating the orthogonality of $l$ to tangent vectors. Apply 127.0 with $A$ as the null patch.

**HEURISTIC limit.** A backward-invariant patch alone does not supply a forward trapped orbit compactly inside it. Nor does one generator of finite future affine length imply past completeness for neighboring orbits. The sign argument requires those hypotheses separately.
