# 42.0 The global connection threshold for a charged geometry

**PROVED subject to cited inputs.** This is a deduction using specified external inputs, including preprints. [Section 52](ROUND4_POSITIVE.md) proves the crossing reduction directly in the positive-radius case. In particular the global reduction uses the Hexagon text of Yangcheng Li. The black hole has nonzero Maxwell charge. The scalar is real, massless and electrically neutral.

## 42.1 Statement

Consider smooth two-ended asymptotically flat future-admissible spherical Einstein–Maxwell–real scalar Cauchy data in four dimensions, zero cosmological constant, fixed charge $e\ne0$, with compactly supported scalar data (both components). Use [Luk–Oh I](https://arxiv.org/pdf/1702.05715), Definitions 3.1, 3.9, 3.12 and Theorem 3.14 with $\omega_0=3$. Require both future asymptotic quantities of 3.9 nonzero. Openness is relative to the compact scalar support class, allowing the support to vary, with their $d_{2,3}$ topology. Extensions are proper future extensions with continuous nondegenerate metric and smooth isometric identification on the original side, without symmetry or an equation on the added side.

For a finite nondecreasing convex function $\Phi$ vanishing at zero and unbounded at infinity use local Orlicz membership, meaning finite integral of $\Phi(|\Gamma|/C)$ on compact chart sets for some $C>0$ depending on the set. Equivalently require weak metric first derivatives in that class. Indeed convexity gives local $L^1$, and on compact sets the Christoffel and metric compatibility formulas are bounded linear combinations in the derivatives and connection respectively. Smooth changes of chart only add bounded terms and bounded multipliers, absorbed by convexity and changing $C$.

**Theorem 42.** Under the cited inputs below, on this nonempty relatively open class the maximal globally hyperbolic future development admits such an extension exactly when
\[
       \int_0^{e^{-10}}\Phi\left(\frac{c}{t(\log(1/t))^8}\right)\,dt
                       <\infty\quad\text{for some }c>0.             \tag{42.1}
\]
In particular the range for $L\log^\alpha L$, $\alpha\ge0$, is exactly $\alpha<7$. At the threshold, dividing the defining integrand by $(\log\log(e^e+|\Gamma|))^\beta$ gives existence exactly for $\beta>1$. This concerns all extension charts in the nonexistence direction. No assumption that an observer crosses a prescribed face is needed.

## 42.2 Inputs

**CITED, opened.** Luk–Oh I, Theorem 3.14 and Remark 3.15 give openness. The scalar perturbations used for density are compactly supported, as discussed in their introductory footnote 19 and the proof and discussion following Theorem 3.14. In particular the compact scalar class with both quantities nonzero is nonempty. See Theorem 6.3 and the proof of Corollary 3.21 on pp. 29–30. We impose no compact support on the changes of geometry. Theorems 4.1, 5.1 and 5.5, Remarks 5.2–5.3, Proposition B.1, (5.10) and Section 10 give the two ends, regular positive-radius interior collars and the equivalent gauges used below. In $g=-H\,du\,dv+r^2 d\omega^2$, their compactifying coordinate satisfies
\[
        dV/dv=e^{-kv},\quad V\to1,\qquad k=2\kappa_->0 .
\]
On a compact tangential interval of an open positive-radius Cauchy face $H e^{kv}$ and $r$ are bounded above and below by positive constants. Use the corresponding labels on the other end. In the early collar the first derivatives in $u$ of $\phi,r,\log H$ are bounded on fixed compact tangential intervals by Theorem 5.1. The $v$ coordinate of (5.11) and the event-horizon normalization $r_v/(1-\mu)=1$ of Remark 5.2 are equivalent with positive derivative bounded above and below. Here $\mu$ uses the Hawking mass.

**CITED, opened.** [Gautam](https://arxiv.org/pdf/2412.17927), Section 2.4, Theorems 1.15 and 10.17, especially (10.126) for $k=0,1$ in that paper's notation. At each event horizon $\phi=O(v^{-3})$ and $|\phi_v|\asymp v^{-4}$, with eventual fixed sign, in the horizon-normalized gauge. These bounds persist in the equivalent gauge. Thus the integrated hypothesis (5.15) of Luk–Oh holds, for example with $s=3$ and noninteger exponent $7.5$ whose ceiling is $8<4s-2$. This also verifies the radiation hypothesis for Li below.

**CITED, opened.** [Van de Moortel](https://arxiv.org/pdf/2510.07431), Lemma 7.1, (7.1)–(7.4) and the first part of the proof of Theorem 3.8, (7.8)–(7.10). Applied with exponent 4 these give $|\phi_v(u_*,v)|\asymp v^{-4}$ on a fixed sufficiently early interior ray on either side. Reverse the scalar sign for the lower estimate on an end if needed. Only an early ray is needed. The application preceding the discussion of the zero-radius set uses no assumption that such a set exists. This lemma is sketched in the source. The proof here instead uses [Theorem 41, part 1](ROUND4_TRANSFER.md) for this step. We do not infer the endpoint power from integrated blow-up alone.


## 42.3 Transfer and necessity

**CITED, opened.** Use [Yangcheng Li, Hexagon 2612.01235v1](https://hexagonmath.org/pdf/2612.01235v1), Theorem 1.1 and its proof in Section 6, specifically Lemmas 2.2 and 2.11, Propositions 4.2, 5.1 and 5.3. This is a preprint dependency. We use its reduction at the $L^1$ level. In any putative continuous future extension with locally integrable weak first derivatives the proof gives a relatively compact graph chart with a positive measure family of vertical lines exiting on one open positive-radius face. In particular the geodesic entry argument, exclusion of zero-radius endpoints and exclusion of the corner are needed here. Use the compact strip and first-exit subfamily of that proof. Write $a=H e^{kv}$, so the radial metric there is $-a\,du\,dV$. On the strip $a,r$ are bounded above and below by positive constants, and $r_u\le0$. If $-r_V\ge m(V)\ge0$, Lemma 2.2, (2.3) at power 1 gives, after restricting to a tail,
\[
 \int m(V)\psi(V)dV\le C\int_{\mathcal O}\psi(V)(1+|\Gamma|)\,d\mathrm{vol}_g
 \tag{42.2}
\]
for nonnegative test weights supported there. The overlap $\mathcal O$ is within the strip and the relatively compact chart. All connection components on the right are in the extension chart. This is the global input. A radial lower bound in a preferred chart alone would not give the theorem.

**PROVED subject to cited inputs, deduction.** At $u=u_*$ use Raychaudhuri in the Luk–Oh normalization,
\[
 -r_v=H\left(C_*+\int_{v_*}^v r\phi_w^2/H\,dw\right).
\]
The last unit interval gives a lower bound of order $v^{-8}$, since $H\asymp e^{-kv}$ and the constant term is exponentially small. Splitting at $v/2$ gives a matching upper bound by exponential decay on the first piece and integration of $e^{-k(v-w)}$ on the second. Thus for $t=1-V=e^{-kv}/k$,
\[
 -r_V\asymp B_8(t),\qquad B_j(t)=t^{-1}\log^{-j}(1/t).
\]
On any compact tangential interval continuing along that open face, enlarge the interval to include the initial ray. The positive-radius bounds give
\[
 (r r_V)_u=-a(1-e^2/r^2)/4=O(1).
\]
Integration gives the same comparison uniformly, as $B_8$ tends to infinity. The proof applies to both ends.

Take $m=c_0 B_8$ in (42.2). By testing weights, almost every radial fiber has integral of $1+|\Gamma|$ against the disintegrated volume at least $m/C$. The fiber measure in $du\,d\omega$ is $ar^2/2$ restricted to the overlap and has mass bounded above by a common $D$. Pad by zero values to mass $D$ and use Jensen's inequality. Thus
\[
 \int\Phi\big(m/(CDL)\big)dV
 \le D^{-1}\int_{\mathcal O}\Phi((1+|\Gamma|)/L)\,d\mathrm{vol}_g .
\]
Choosing $L$ sufficiently large gives a finite right side by convexity and the chart volume bounds. This proves necessity.

## 42.4 Sufficiency

Work on a closed short $u$ interval in an early collar, with a little margin. All the following estimates are uniform there. From the early bounds in 42.2 of this file and $r_v=O(v^{-8})$, the wave equation $(r\phi_v)_u=-r_v\phi_u$ gives $\phi_v=O(v^{-4})$. We detail tangential regularity since the compactifying lapse itself could have much worse transverse derivatives than the radius.

Put $L=\log H$. The mixed equations read
\[
 r_{uv}=-r_u r_v/r-H(1-e^2/r^2)/(4r),\qquad
 L_{uv}=-2\phi_u\phi_v+2r_u r_v/r^2+H(1-2e^2/r^2)/(2r^2).
\]
Thus $r_{uv},L_{uv},\phi_{uv}$ are $O(v^{-4})$. Differentiate these equations and $\phi_{uv}=-(r_u\phi_v+r_v\phi_u)/r$ once in $u$. Terms with a second pure $u$ derivative carry a factor $O(v^{-4})$, and the other terms are $O(v^{-4})$ using $H_u=HL_u$. Hence for $Y=(r_{uu},\phi_{uu},L_{uu})$, $|\partial_vY|\le C v^{-4}(1+|Y|)$. Integrating from a fixed regular slice gives bounded $Y$ by Gronwall. In particular $|H_u|+|H_{uu}|\le C H$.

Set $X=\int_{v_*}^v H(u,w)dw$. Its limiting graph $X=X_\infty(u)$ is $C^2$ by these uniform integrable bounds. In $(u,X)$ the metric is
\[
             -du\,dX+X_u\,du^2+r^2d\omega^2 ,
\]
where $X_u$ is evaluated at fixed $v$ before substitution. Its $X$ derivative is $L_u$, and its $u$ derivative at fixed $X$ is $X_{uu}-X_u L_u$, both bounded. Write $z=X_\infty-X\asymp e^{-kv}$. The radius extends continuously by uniform convergence, and its derivatives $r_v/H$ and $r_u-X_u r_v/H$ are $O(1+B_8(z))$. The lapse coefficient extends continuously by the same convergence for $X_u$. Reflect the two coefficient functions $r,X_u$ across the graph in $X$, leaving the mixed term unchanged. The reflection has bounded differential and absolute Jacobian one. The metric remains continuous and nondegenerate. Its distributional first derivatives are the piecewise ones, by integrating on each side up to distance $\epsilon$ and cancelling the limiting boundary terms by uniform continuity. Their Orlicz integrability follows from (42.1), convexity and bounded multipliers. Attach this open collar along its entire original side to the development. Distinct points across the two pieces can fail separation only if a sequence of overlap points converges to an old point and to the new graph. This is impossible since $v\to\infty$ on that sequence in the interior face chart of the continuous completion of Luk–Oh. Equivalently one can use the local collar attachment in Li Section 6. A fixed-angle crossing with positive $du$ and sufficiently large positive $dX/du$ is future timelike. This gives a proper future extension.

Finally $\log(c B_8(t))\sim\log(1/t)$ near zero. With $y=\log(1/t)$ the power-log integral is comparable at infinity to $\int y^{\alpha-8}dy$, and at the borderline with the extra divisor to $\int dy/[y(\log y)^\beta]$. A modification of the defining functions near zero to make them convex and increasing has no effect on compact sets. This proves the stated endpoints subject to the inputs.
