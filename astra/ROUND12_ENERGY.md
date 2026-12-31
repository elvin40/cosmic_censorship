# 112.0 An invariant signature and a quantitative obstruction to transferring the pulse of 110

**PROVED under the stated hypotheses.** Work with arbitrary smooth vacuum developments of [77](ROUND8_SETUP.md). In each of a sequence of them take a smooth spacelike section with an oriented adapted frame, a small ball on that section and the two-scale deformation of [110](ROUND11_NONLOCAL.md). Orient time from the original data toward the section. We use a fixed amplitude $A>0$. All the lower bounds below are on the **deformed solution**.

Let $r\downarrow0$. In spatial normal coordinates $x$ of the original section use the rescaled fields $g_r(X)=g(rX)$ and $k_r(X)=r k(rX)$ for the metric and second form. Use $Q,q$ of 110.2 on a fixed Euclidean ball $B$ containing the support of $q$ strictly in its interior. For the deformed fields assume on $B$
\[
   g_r-I=o(Ar)\ \text{in }H^2,\qquad
   k_r-D_r-Ar q=o(Ar)\ \text{in }H^1,\qquad
             |D_r|=o(\sqrt{Ar})                              \tag{112.1}
\]
for spatially constant symmetric matrices $D_r$. A constant metric discrepancy may also be subtracted: it suffices that $g_r-G_r=o(Ar)$ in $H^2$ for constant positive $G_r\to I$. The pulse in 110 satisfies (112.1) with this allowance at any fixed smooth point and on sufficiently small scales along **any sequence** of eligible moving sections, by 112.1 below. There is no assertion that all choices of scales on moving sections meet these tests.

Let $N$ be the future unit normal, $|\,\cdot\,|_N$ the array norm in an orthonormal frame with time axis $N$, and $R$ the spacetime curvature. With $c>0$ depending only on the fixed profile, the Kretschmann scalar satisfies
\[
                R_{abcd}R^{abcd}<-c A^2/r^2
          \quad\text{on section volume at least }c r^3,
 \qquad
               \|\nabla R\|_{L^2_N(rB)}\ge c A/\sqrt r.      \tag{112.2}
\]
The first bound is invariant under arbitrary Lorentz boosts. Changing the final observer without concentrating curvature cannot produce this pulse.

Consider smooth, possibly moving, compact slabs from the original marked data to the section, with final spatial domain containing $rB$. They can have walls and do not need a constant mean curvature slicing. The following quantities, specified precisely in 112.2 below, describe the price of producing (112.2):

* $E_i(0)$ is the initial $L^2_N$ norm of $\nabla^i R$, $i=0,1$. $\mathcal F_i$ is incoming squared-energy flux through any lateral walls, zero on closed slices or walls excluding inflow.
* $n$ denotes the spatial supremum of the lapse. $P$ bounds $|\nabla N|_N$, $\Gamma$ bounds the spatial connection in local adapted frames, and $B_0$ accounts for spatial cutoffs and boundary traces. All can vary with the foliation parameter $t$. Set
\[
       I=\int_0^T n(P+\Gamma)\,dt,\qquad
       W=\int_0^T n\Gamma(P+\Gamma+B_0)\,dt .
\]

If the deformed developments transfer back to data converging in 77, then necessarily
\[
 \boxed{\displaystyle
   \frac{A}{\sqrt r}\le C e^{C I}
            \left[1+\sqrt{\mathcal F_1}
                       +W(1+\sqrt{\mathcal F_0})\right].}       \tag{112.3}
\]
Here and below constants are uniform over the chosen sequence with fixed trace constant. The estimate applies to **every** comparison slab satisfying the hypotheses. Thus a single choice with right side $o(A/\sqrt r)$ excludes that transfer, independently of whether the observer retains access. In particular, for bounded wall flux and bounded $W$, the integrated first-derivative cost $I$ has to grow at least logarithmically in $1/r$. For bounded $I$ and zero incoming flux, $W$ must grow at least as fast as $r^{-1/2}$ at fixed $A$. No assumption of uniformly bounded spatial curvature is needed for this propagation estimate.


## 112.1 Lower bounds from the profile

Use the last amplitude $a=A$. Smoothness of the undeformed normal-coordinate data gives metric error $O(r^2)$ in $H^2(B)$ and second form error $O(r^2)$ in $H^1(B)$ after subtracting $D_r=r k_{\rm old}(0)$. For each fixed slice, [110.2](ROUND11_NONLOCAL.md) gives the metric and second form correction $(w_g,w_k)$ of size $O_A(r^{3/2})$ in unscaled $H^2\times H^1$ and $O_A(\sqrt r)$ in $H^3\times H^2$. In particular
\[
     \|w_g\|_{C^1}+\|w_k\|_{C^0}=O_A(\sqrt r)
\]
by the fixed-domain Sobolev embedding in dimension three. Take $G_r=I+w_g(0)$. The zeroth and first order metric errors after subtracting this constant, and zeroth order scaled second form error, are $O_A(r^{3/2})$ from the corrections. The highest derivatives in (112.1) have correction norms bounded by $r^{2-3/2} O_A(r^{3/2})=O_A(r^2)$ by change of variables. This proves the claimed availability. For moving sections choose $r$ on section $j$ below $1/j$ so all normalized errors in (112.1), including $|G_r-I|$ and $|D_r|/\sqrt{Ar}$, are below $1/j$. This only uses pointwise existence of sufficiently small scales. It permits large constants in 110 on successive sections.

Set $U_r(X)=r^2 R(rX)$ expressed in the adapted orthonormal frame obtained by spatial Gram–Schmidt. Its purely spatial entries are given by intrinsic curvature of $g_r$ plus signed quadratic terms in $k_r$. Its entries with one time index are up to sign and permutation
\[
             (D_i k_r)_{ja}-(D_j k_r)_{ia},
\]
in that scaled frame, with $D$ the spatial metric derivative. Indeed decompose $\nabla_X Y=D_XY+k(X,Y)N$ and $\nabla_X N=k(X,\cdot)^\sharp$ for spatial vectors, reversing both $k$ signs if using the other convention. Alternating two derivatives and subtracting the bracket, the spatial part gives spatial curvature plus $k(Y,Z)k(X,\cdot)^\sharp-k(X,Z)k(Y,\cdot)^\sharp$. The normal part gives the displayed difference. Each derivative or second form picks up one $r$ under scaling. The entries with two time indices are contractions of the spatial entries since $\mathrm{Ric}=0$.

The scaled spatial Christoffel symbols are $o(Ar)$ in $L^4$ and the scaled $k_r$ is $o(\sqrt{Ar})$ there by (112.1) and $H^1\subset L^4$. The frame change tends uniformly to identity by $H^2\subset C^0$. The spatial curvature is $o(Ar)$ in $L^2$ from its second derivative and first derivative squared terms. The same holds for every product of connection and second form or of two second forms. Thus
\[
                    U_r/(Ar)\to U_*\quad\text{in }L^2(B)
\]
with only the mixed entries left, determined by the flat curl of $q$. This smooth compactly supported array is nonzero since $\partial_2 q_{11}-\partial_1 q_{21}=1$ on the square. Its signed square in the Lorentz metric is $-|U_*|^2$ since each surviving entry has exactly one time index. By Cauchy–Schwarz, $r^2 R_{abcd}R^{abcd}/A^2$ converges in $L^1(B)$ to this negative square. On a smaller ball where the limit is bounded strictly below zero, the error exceeds half that absolute lower bound on a set of volume tending to zero. The volume form in $x$ is uniformly comparable to $r^3dX$. This proves the first bound.

Some first derivative of some entry of $U_*$ has nonzero pairing with a fixed smooth compactly supported test function, since the array is nonzero and vanishes near the boundary. Integrate by parts to pass that pairing to the limit from $U_r/(Ar)$. Replacing the partial derivative on the latter array by the corresponding scaled spacetime covariant derivative has pairing error tending to zero. Indeed the frame coefficients of the connection in the $X$ directions are bounded by $C(|\partial_X g_r|+|k_r|)=o(1)$ in $L^2$ by smooth dependence of Gram–Schmidt near identity. They multiply an array bounded in $L^2$. The remaining derivative pairing is bounded by
\[
       C\,\frac{r^3}{Ar}\,r^{-3/2}\|\nabla R\|_{L^2_N(rB)} .
\]
Here $r^3$ comes from differentiating the scaled curvature in $X$, and $r^{-3/2}$ from the spatial volume. This proves the second bound in (112.2).


## 112.2 Slabs and Bianchi currents

Use signature $(-+++)$. A slab has smooth time function $t$ with timelike gradient and compact spatial domains $\Sigma_t$ with smooth boundaries varying smoothly in $0\le t\le T$. Allow no boundary as well. The bottom lies on the marked initial slice, the top on the prescribing slice, and $N$ is the normal pointing toward increasing $t$. Write $n=\sup_{\Sigma_t}(-g^{-1}(dt,dt))^{-1/2}$. Use $P=\sup_{\Sigma_t}|\nabla N|_N$. At each time choose finite spatial frame charts with time axis $N$ and smooth nonnegative subordinate partition of unity $\chi_\alpha$. Take as $\Gamma$ an upper bound on all spacetime connection coefficients in those frames differentiated in spatial unit directions. Take $B_0$ to bound $\sum_\alpha |D\chi_\alpha|$ pointwise and to satisfy
\[
 \int_{\partial\Sigma_t} u\le C_{\rm tr}\int_{\Sigma_t}|Du|
                       + B_0\int_{\Sigma_t}u
\]
for every smooth nonnegative scalar $u$, with fixed $C_{\rm tr}$. Integrals use induced volume. For example extend the spatial outward unit normal in a small collar with length at most one and cut off inward. Its divergence bound suffices for the trace part by the divergence theorem. Assume measurable bounds and finite $I,W$. No time derivative of the chosen charts enters.

Define $E_i(t)=\|\nabla^i R\|_{L^2_N(\Sigma_t)}$ for $i=0,1$. Regard $U=\nabla^iR$ as a bundle-valued two-form with form indices the first curvature pair. Its covariant divergence and exterior covariant derivative vanish for $i=0$ by contracted and differential Bianchi. For $i=1$ they are bounded by $C|R|_N^2$, by commuting the single derivative past divergence and curl. Each commutator acts by curvature on each tensor slot. In an oriented orthonormal frame with $e_0=N$ define for each collection of remaining indices
\[
        e_a=U_{0a\,\cdots},\qquad b_a=\tfrac12\epsilon_{abc}U_{bc\,\cdots}
\]
where $e_a$ in this display denotes an electric component. The current $J_i$ has density $4\sum (|e|^2+|b|^2)/2=|U|_N^2$ along $N$ and spatial flux $-4\sum e\times b$. The sums run over remaining indices with array weights. It is independent of spatial frame including orientation, since both occurrences of the orientation tensor change sign together. It is future causal or zero by $2|e\times b|\le |e|^2+|b|^2$.

To compute divergence at a point extend the frame with all spatial rotation coefficients zero there, possible by prescribing the first derivatives of a rotation at the point. Remaining connection coefficients are bounded by $CP$. Up to errors bounded by $C(P|U|_N+\mathbf 1_{i=1}|R|_N^2)$, divergence of $U$ gives $Ne=-\operatorname{curl} b$ and exterior derivative gives $Nb=\operatorname{curl} e$, using spatial directional derivatives. Multiplying by $e,b$ and summing, the main terms are $\operatorname{div}_{\rm spatial}(e\times b)$ for each index choice, cancelling the flux divergence. Derivatives of the current frame give at most $CP|U|_N^2$. Therefore
\[
 |\operatorname{div} J_i|\le C P|U|_N^2+
                  C\mathbf 1_{i=1}|U|_N |R|_N^2 .
\]
Use $\mathcal F_i$ equal to the integral of the negative part of the outward flux density on the whole lateral boundary. Use the divergence theorem convention so the top integral is $E_i(T)^2$ and the bottom integral $-E_i(0)^2$. For instance use a positive auxiliary boundary density and the outward flux of the spacetime volume density contracted with $J_i$, valid also on null walls. The negative part integral is independent of the auxiliary density. Integrating up to $t$ and using spatial Cauchy–Schwarz gives
\[
 E_i(t)^2\le E_i(0)^2+\mathcal F_i+C\int_0^t nP E_i^2\,ds
 +C\mathbf 1_{i=1}\int_0^t n E_1\,\|R\|_{L^4_N}^2\,ds .           \tag{112.4}
\]

Under convergence in 77 both initial norms are uniformly bounded. On compacta this follows from the decomposition in 112.1, which also determines spatial covariant derivatives by differentiation in the adapted frame. The uncommuted Bianchi equations just written express all normal derivatives of $R$ by spatial covariant derivatives at a point using a spacetime frame parallel to first order there. On each end with radius $\rho$ and weight exponent $\beta>1/2$ in 77, curvature is $O(\rho^{-2-\beta})$ and its derivative $O(\rho^{-3-\beta})$ by the same formulas. Indeed spatial connections in an orthonormalization of the coordinate frame are $O(\rho^{-1-\beta})$, with each further spatial derivative gaining one inverse power. Both squared bounds are integrable uniformly since volume is comparable to Euclidean.


## 112.3 Eliminating the supremum of curvature

Adapt the integration by parts of [83](ROUND8_LIPSCHITZ.md). Write $f=|R|_N$. In the chosen adapted frames every curvature entry is by vacuum and pair symmetry a fixed linear combination of entries $R_{ab\mu\nu}$ with $a,b$ spatial. Each of these has form
\[
   e_a(\omega_{\mu\nu}(e_b))-e_b(\omega_{\mu\nu}(e_a))
                          + O(\Gamma^2)
\]
up to sign, with $e_a$ now a spatial frame vector and $\omega$ the spacetime connection forms. Indeed the bracket is spatial with coefficients $O(\Gamma)$ by torsion freeness, and the other terms are products of connection coefficients in spatial directions. In $\int f^4$ insert the partition and replace one factor of each term $f^2 R_{\cdots} R_{\cdots}$ by this formula. Integrate the spatial derivatives by parts. The divergence of $e_a$ is $O(\Gamma)$ and derivatives of curvature components are bounded by $C(|\nabla R|_N+\Gamma f)$. Derivatives falling on the partition contribute at most $C B_0\Gamma\int f^3$. The sum of boundary terms is at most $C\Gamma\int_{\partial\Sigma_t} f^3$ since the partition is nonnegative. The trace bound applied by approximation to $f^3$ gives
\[
 \int f^4\le C\Gamma\int f^2|\nabla R|_N
                   + C\Gamma(\Gamma+P+B_0)\int f^3 .
\]
For the trace step use $(f^2+\delta^2)^{3/2}$ and let $\delta\downarrow0$. The spatial derivative of $f^2$ is at most $C f(|\nabla R|_N+P f)$ by differentiating the positive array metric $g+2N^\flat\otimes N^\flat$. Hence Cauchy–Schwarz and division by $\|R\|_{L^4_N}^2$ when nonzero give
\[
         \|R\|_{L^4_N}^2
        \le C\Gamma E_1+C\Gamma(\Gamma+P+B_0)E_0.                 \tag{112.5}
\]

Write $M_i=\sup_{0\le t\le T}E_i(t)$ and $a_i=E_i(0)^2+\mathcal F_i$. In (112.4) for $i=1$ substitute (112.5) and bound the term involving both energies by $C W M_0M_1$. Then
\[
        M_0^2\le e^{CI}a_0,\qquad
        M_1^2\le e^{CI}(a_1+C W M_0 M_1).
\]
Indeed in each inequality $u(t)\le a+\int_0^t b(s)u(s)ds$, the derivative of the right side is at most $b$ times that side for $b\ge0$, giving the exponential bound by integration. Either $M_1^2\le 2 e^{CI}a_1$ or $M_1\le 2 C e^{CI}W M_0$. Together with the uniform initial bounds and (112.2) this proves (112.3).

## 112.4 Scope

**HEURISTIC.** The local profile forces a large derivative energy even when its curvature energy on the ball vanishes in the limit. For example, slabs of bounded parameter duration with uniformly bounded $n,P,\Gamma$ and $B_0\le C/(r+T-t)$ have $I=O(1)$ and $W=O(1+|\log r|)$. Thus bounded incoming flux would exclude transfer in this regime. Such a slab need not exist. Even if there is a regular chart at an endpoint, its past can receive large incoming derivative energy from elsewhere. The estimates do not imply a lower bound on the amount of incoming flux in every possible gauge separately from the costs $I,W$. They also leave open simultaneous choices of $r$ and moving points outside (112.1) that retain a loop signal. No sufficiency for smooth transfer and no generic censorship conclusion follow here.
