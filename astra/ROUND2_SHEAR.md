# 1.0 A logarithmic obstruction from nonspherical vacuum shear

**PROVED.** Sections 1.1–1.6 are a self-contained local theorem and an exact vacuum realization. Section 1.7 uses additional cited hypotheses. No genericity, asymptotic flatness, or generation from regular black-hole exterior data is assumed.

**CITED.** The framework and observer calculation are due to Yangcheng Li, [Sobolev inextendibility and the sharp endpoint for bifurcate vacuum weak null singularities](https://hexagonmath.org/pdf/2612.01346v1), opened directly at Hexagon, Lemmas 2.1–2.2, Theorems 1.1, 1.3 and the computation leading to (4.7). In the specified vacuum radiation classes Li obstructs extensions with connection in $L^p$, $1<p\le2$. The calculation below changes the normalization of the optical current, exploits the two-dimensional shear identity, and tests a logarithmic moment. All formulas needed for the local argument are rederived here.

## 1.1 Optical geometry and statement

Consider a smooth four-dimensional vacuum spacetime containing a product $I\times(-\delta,0)\times S$, with $I$ an open interval and $S$ a compact smooth two-manifold with fixed Riemannian metric $h$. Use increasing null coordinates $u,V$ and screen coordinates $y$. The metric has the form
\[
 -2a\,du\,dV+\gamma_{AB}(dy^A-s^Adu-t^A dV)(dy^B-s^Bdu-t^B dV).
\]
All bounds are uniform on every compact opposite strip $u\in J\Subset I$ at late $V$. Assume $a>0$, $a,a^{-1},s,t$ bounded, $c h\le\gamma\le C_0 h$. Write $K=-\nabla V=a^{-1}(\partial_u+s)$ and $L=-a\nabla u=\partial_V+t$. The null normals are future directed with $g(K,L)=-1$. Let $H$ denote the two-dimensional tangent plane to each screen and $D$ the projection of the spacetime connection onto $H$. For $X\in H$ put
\[
 B X=(\nabla_X K)_H,\quad C X=(\nabla_X L)_H,\quad
 \nabla_X K=\tau(X)K+BX,\quad \Theta=\nabla_K L,\quad \alpha=-L\log a .
\]
The optical tensors $B,C$ are symmetric, by the gradient formulas. Put $c_L=\operatorname{tr}C$ and $A=C-c_L{\rm Id}/2$. All screen norms use $\gamma$.

Fix $\sigma>1$, take $\delta<1$, and set
\[
 \ell(V)=\log(e/|V|),\qquad f(V)=|V|^{-1}\ell(V)^{-\sigma}.
\]
Assume on the stated strips
\[
 |B|+|\Theta|+|\tau|\le C_0,\quad |\alpha|\le G(V),\quad G\in L^1,\quad
 |C|+|D_K C|\le C_0 f,\qquad \int |D_H C|\,d\mu_g<\infty .       \tag{1}
\]
Here $\mu_g$ is metric volume. Assume also
\[
                   \liminf_{V\uparrow0}|C(u,V,y)|/f(V)>0          \tag{2}
\]
locally uniformly outside a closed measure-zero subset of the label space $I\times S$. More precisely every label outside that subset has a neighborhood with a positive common lower bound for sufficiently late $V$.

A crossing means a smooth isometric embedding into a smooth manifold with continuous nondegenerate metric and a chart with uniformly future timelike $\partial_\xi$ in which a positive-measure set of spatial labels has terminal vertical segments approaching boundary points with $V\uparrow0$, $u$ confined to $J\Subset I$. Take the segments in a common compact chart subset and a measurable family, for instance one ending on a continuous graph. The compact subinterval must lie inside the actual embedded interval, with full compact screens embedded throughout that interval.

**Theorem 1.** No such crossing has original-side Christoffel symbols locally in $L\log^{\sigma-1} L$ up to the boundary. This means finiteness of the integral of $|\Gamma|\log^{\sigma-1}(e+|\Gamma|)$ over each compact chart neighborhood intersected with the smooth image. The assertion also excludes every larger logarithmic exponent and every $L^p$ with $p>1$ by elementary comparison at infinity. It allows arbitrary smooth extension charts without symmetry.

## 1.2 The trace is cheaper than shear

The gradient identities imply $\nabla_K K=0,\ \nabla_L L=-\alpha L,\ \nabla_X L=-\tau(X)L+CX,\ \nabla_L K=\alpha K-\tau^\sharp$, and $\Theta$ is in $H$. For example symmetry of the Hessian of $-V$ gives $g(\nabla_L K,X)=g(\nabla_X K,L)=-\tau(X)$. The remaining components follow by differentiating the null normalizations.

The vacuum focusing equation is $L c_L=-\alpha c_L-|C|^2$. To see this, transport a screen basis by the flow of $L$ so $[L,X]=0$ and $D_L X=CX$. Projecting $\nabla_L\nabla_X L=\nabla_X\nabla_L L+R(L,X)L$ gives $(D_L C)X+C^2X=-\alpha CX+(R(L,X)L)_H$. The trace of the curvature term is $-\operatorname{Ric}(L,L)=0$. Integrating $L(c_L/a)=-|C|^2/a$ from a fixed late slice at the same $u$ gives
\[
 |c_L|\le C_1(1+|V|^{-1}\ell^{-2\sigma}).
\]
Indeed the derivative of $|V|^{-1}\ell^{-2\sigma}$ is at least $f^2/2$ at sufficiently late times. Compactness of the screens permits integration along the whole finite truncated generator. In particular $c_L=o(f)$ uniformly, and $|c_L|\ell^{\sigma-1}$ is volume integrable. The lower bound in (2) passes to the shear $A$.

## 1.3 Observers and endpoint labels

Assume such an extension with the stated integrability. On its smooth side normalize the chart time field to $T=\partial_\xi/\sqrt{-g_{\xi\xi}}$. The norm $|X|_T^2=g(X,X)+2g(T,X)^2$ is uniformly equivalent to the Euclidean norm on the compact chart patch. Metric compatibility and the normalization give $|\nabla T|_T\le C_1|\Gamma|$. Along almost every selected vertical the total proper-time integral of acceleration $a_T=\nabla_T T$ is finite by Fubini. Write
\[
 b=T(V),\quad \bar b=aT(u),\quad T=\bar b K+bL+w,\quad
 w\in H,\quad 2b\bar b=1+|w|^2 .
\]
Both $b,\bar b$ are positive. Differentiating the momenta $-g(K,T),-g(L,T)$ gives
\[
 T\log b=\alpha b+2\tau(w)-B(w,w)/b-g(K,a_T)/b ,
\quad T\log\bar b=-\alpha b-(\Theta^\flat+\tau)(w)-C(w,w)/\bar b-g(L,a_T)/\bar b.
\]
The last terms are bounded by $|a_T|_T$ since the rest projections of $K,L$ have lengths $b,\bar b$. Use $|w|\le b+\bar b$ and $|w|^2\le2b\bar b$ to bound the sum of absolute derivatives by
$C_1[T(u)+(1+G+f)T(V)+|a_T|_T]$.
This is integrable along each good line by monotonicity and $\sigma>1$. Hence both speeds are bounded above and away from zero there. Angular speed is also bounded by the expression for $T$. Countable exhaustion gives a positive-measure subset with uniform bounds, including a common terminal $V$ interval. The continuous quantities along each open segment can be tested at rational times for measurability.

On this family the labels $(u,y)$ converge to endpoints at rate $O(|V|)$ by the speed bounds. The endpoint distribution charges no closed zero-volume label set $N$. Indeed on a slab $-2h_0<V<-h_0$, all selected segments ending in $N$ lie in a $C h_0$-neighborhood of $N$ in label space. Each spends chart time at least $c h_0$ on the slab. Chart volume density is comparable to one. Reference volume is comparable to $du\,dV\,d\mu_h$. Thus the measure of those spatial labels is at most a constant times the label volume of the shrinking neighborhoods, which tends to zero by compact localization and continuity of measure. Apply this to the exceptional labels in (2). By countable exhaustion there is still a positive-measure family on which $|A|\ge c f$ throughout a common terminal interval. This follows by covering the good endpoint set with countably many smaller neighborhoods with closures inside neighborhoods of uniform lower bound and using the uniform convergence rate.

## 1.4 A bounded current in four dimensions

On the overlap put $Z=w/b,\ q=|Z|^2,\ S(X)=X+g(Z,X)K$ for $X\in H$. This map is an isometry onto a two-plane in the rest space of $T$ tangent to $V$ levels. Define
\[
                  Q=-A/f,\qquad W=S\bigl(QZ/(1+q)\bigr).
\]
Thus $W(V)=0$ and $W$ has bounded chart components. On any fixed positive compact $b$ range the following estimate holds throughout the overlap, without any upper bound on $\bar b$:
\[
 \operatorname{div} W=\frac{|A|^2}{f(1+q)^2}+\mathcal E,\qquad
 |\mathcal E|\le C_2(1+|\Gamma|+|c_L|+|D_H C|/f).                 \tag{3}
\]
We detail the cancellation. At a point take a screen orthonormal frame $E_i$ with projected connection zero there in all directions. Write $S_i=S(E_i)$ and $k=K/b$. Then
\[
 \begin{split}
 S_i\log b&=\tau_i-(BZ)_i-g(k,\nabla_{S_i}T),\\
 S_i Z_j&=-C_{ij}-(\bar b/b) B_{ij}-Z_i\Theta_j-Z_j\tau_i
             +Z_j(BZ)_i+b^{-1}g(S_j,\nabla_{S_i}T),\\
 {\rm div}\,S_i&=-\tau_i+Z_i{\rm tr}B+g(S_i,\nabla_k T).
 \end{split}
\]
For the first two formulas differentiate $b=-g(K,T)$ and $bZ_j=g(E_j,T)$, using $\nabla_{E_i}E_j=C_{ij}K+B_{ij}L$ and $\nabla_K E_j=\Theta_j K$. For the last, $\operatorname{div}E_i=\Theta_i-\tau_i$ and $K Z_i=-\Theta_i+g(S_i,\nabla_kT)$. Since $|k|_T=\sqrt2$ and $\bar b/b=(b^{-2}+q)/2$, errors following $-C_{ij}$ in the second formula cost $O(1+q+|\Gamma|)$.

For $R(Z)=Z/(1+q)$ its derivative is $\mathrm{Id}/(1+q)-2Z\otimes Z/(1+q)^2$, of norm at most $1/(1+q)$. Also $|R|\le (1+q)^{-1/2}$. The frame divergence term in $\operatorname{div}\sum_i(QR)_i S_i$ therefore costs $O(1+|\Gamma|)$. Derivatives of $Q$ cost $O(|D_H C|/f+1)$ since $S_i f=0$, $|D_K Q|\le C_2$ and $|Z||R|\le1$. The leading term is
\[
 \frac{\operatorname{tr}(AC)}{f(1+q)}
       -\frac{2\langle AZ,CZ\rangle}{f(1+q)^2}.
\]
In screen dimension two a symmetric trace-free matrix has eigenvalues $\pm\lambda$, so $A^2=|A|^2{\rm Id}/2$. This gives exactly the nonnegative term of (3), up to $-c_L\langle AZ,Z\rangle/[f(1+q)^2]$, bounded by $C_2|c_L|$. The same estimates yield $|W(\log b)|\le C_2(1+|\Gamma|)$ and $|W(u)|\le C_2$, using $S_i(u)=Z_i/a$.

## 1.5 The logarithmic test

Multiply $W$ by smooth cutoffs between zero and one compactly supported in the chart, in the interior $u$ interval and in a positive compact $b$ range, all one on the selected terminal tube. Multiply also by $\eta(V)\ell^{\sigma-1}$ with $0\le\eta\le1$ smoothly supported inside the common late interval. For fixed $\eta$ this is compactly supported in the smooth overlap because both the reference and chart factors have compact support in their respective manifolds, and the screen is compact. Integrate its divergence. Derivatives of the last factor vanish along $W$. All errors are bounded independently of $\eta$ by a constant times
\[
                 \int\ell^{\sigma-1}(1+|\Gamma|+|c_L|+|D_H C|/f)\,d\mu_g .
\]
Here the region is confined by the chart and opposite-strip cutoffs. The trace was handled in 1.2 and $\ell^{\sigma-1}/f$ is bounded. Where $|\Gamma|\ge|V|^{-1/2}$ the weight $\ell^{\sigma-1}$ is bounded by a constant times $\log^{\sigma-1}(e+|\Gamma|)$. The complementary bound $|V|^{-1/2}\ell^{\sigma-1}$ is integrable in the reference product.

The main term is nonnegative everywhere. Restriction to the selected tube, where $q$ is bounded, gives a lower bound $c\int\eta\ell^{\sigma-1} f\,dV$ using bounded chart densities and bounded vertical speeds. Exhaustion of the late interval contradicts $\int dV/(|V|\ell)=\infty$. This proves Theorem 1.

## 1.6 Exact sharpness in vacuum

**CITED background.** [Ori, Null weak singularities in plane-symmetric spacetimes](https://arxiv.org/pdf/gr-qc/9801086), opened, unnumbered construction, equations (1)–(2). We verify the particular example directly.

Take the flat two-torus as angular manifold with periodic variables $y_1,y_2$. Set
\[
 g=-2\,du\,dV+r(V)^2(e^{2P(V)}dy_1^2+e^{-2P(V)}dy_2^2),\qquad
 P'=\epsilon f,\qquad r''=-r(P')^2 ,
\]
with $P=0,r=1,r'=0$ initially at $V=-\delta$. The only nonzero Christoffel types up to symmetry are $\Gamma^u_{ij}=\gamma'_{ij}/2$ and $\Gamma^i_{Vj}=(\gamma^{-1}\gamma')^i_j/2$. The only possible nonzero Ricci component is $R_{VV}=-(\operatorname{tr} C)'-|C|^2=-2r''/r-2(P')^2=0$. The linear equation for $r$ has a smooth solution on every compact interval before zero by iteration of its first-order integral system on short intervals. While $r>0$ it decreases and
$1-r\le\epsilon^2\int_{-\delta}^0 |V| f^2\,dV<1/2$
for small positive $\epsilon$, by integrating twice. Thus both $r,P$ have finite limits with $r$ bounded below. Here $B,\Theta,\tau,\alpha,D_K C,D_H C$ vanish and $C$ has eigenvalues $r'/r\pm\epsilon f$. The integral estimate of 1.2 applied to $r''$ gives $|r'|\le C_2(1+|V|^{-1}\ell^{-2\sigma})$. Both (1) and (2) hold.

Reflect the continuous metric coefficients evenly across $V=0$. Their weak first derivatives are bounded by a constant times $1+f$ on each side and there is no surface term because the traces agree. This gives a crossing by straight timelike lines increasing in $u,V$. For $0\le d<\sigma-1$ the integral of $f\log^d(e+f)$ is finite by substitution of $\ell$. Theorem 1 excludes crossings with $d\ge\sigma-1$. This is an exact logarithmic threshold for this vacuum family. It makes no claim about a vacuum continuation on the reflected side in a weak solution class.

## 1.7 Application with cited geometric inputs

**CITED input.** In the direct Hexagon text cited at 1.0, opened, Proposition 6.3 specifies vacuum characteristic developments in Luk's existence class with the same exponent $\sigma>1$ on both initial faces, $h(w)=c/[(w_*-w)\log^\sigma(e/(w_*-w))]$. Use the explicit round sphere tensor of that proposition, whose initial shear norm is $h(w)(1-z^2)/\sqrt2$ for height $z$. Use the future-extension category of its Theorem 1.1. The argument here uses Li's geometric estimates as inputs and does not independently establish the vacuum existence result.

**Corollary with cited inputs.** For those developments a continuous future metric extension cannot have locally $L\log^{\sigma-1}L$ Christoffels.

Indeed, such an extension would in particular have $L^1$ Christoffels. The future graph and positive-measure open-face reduction used in the proof of Li's Theorem 1.1, specifically Lemmas 2.1–2.2 and Proposition 5.1, applies at this integrability. It gives the crossing family in 1.1 on one of the two open faces, exchanging null coordinates if necessary. Translate the singular coordinate to have endpoint zero. Proposition 5.1 supplies the metric bounds, the integrable envelope for $|\alpha|$, and the angular transported labels $Y$ with uniformly bi-Lipschitz angular maps and uniform Lipschitz dependence on $u,V$ on each compact opposite strip. Proposition 5.2 supplies the bounded regular optical fields, integrability of $|D_H C|$ and $|D_K C|\le c(1+|C|)$. Its proof at (5.1) gives comparison in both directions between $1+|C|$ and $1+|C_{\rm initial}(V,Y)|$ by integrating a linear system with bounded coefficients and forcing along the finite opposite strip. Equivalently integrate the displayed $D_K C$ bound forward and backward by Gronwall along $aK$, which preserves $Y$. Its initial upper estimate is $O(1+f)$ for this profile and the explicit initial shear supplies a lower estimate $c f$ uniformly away from the two poles. Thus (1) holds. The labels extend uniformly to $V=0$ on compact strips and retain the angular lower Lipschitz bound. The inverse image of the two poles at $V=0$ is closed and null in the label product, by injectivity on each sphere and Fubini. Off it the comparison gives (2). Li's exchanged pair is exactly the null pair of 1.1 with the shift in the other coordinate. Theorem 1 excludes the crossing in either case. Section 1.8 supplies the positive direction.

## 1.8 Positive direction for the same bifurcate profiles

**PROVED with the same cited inputs.** For the family in 1.7 a continuous future extension with locally $L\log^d L$ Christoffels exists whenever $0\le d<\sigma-1$.

Use the original gauge $t=0$ near the open $V$ face on a compact opposite strip starting at $u=0$. **CITED.** In Li, Proposition 5.3 and its proof (5.2)–(5.4), opened, the metric coefficients have continuous nondegenerate traces, angular derivatives up to order two are uniformly bounded, and so are $\partial_u\gamma,\partial_u a,\partial_u s,\partial_V s$. Li's Proposition 5.2 uses lapse $\Omega=1$ initially, so $a=2\Omega^2=2$ on $u=0$. The remaining derivatives require a stronger estimate than mere integrability.

First $\partial_V\gamma=2\gamma C$ is $O(f)$ by 1.7. For the lapse observe
\[
 g(R(K,L)K,L)=-K\alpha+2\tau(\Theta)+|\tau|^2 .
\]
Indeed $[K,L]=\Theta+\tau^\sharp-\alpha K$, the $K$ coefficient of $\nabla_K\tau^\sharp$ is $\tau(\Theta)$ by differentiation of its orthogonality to $L$, and $\nabla_K K=0$. Substitute into $R(K,L)K=\nabla_K(\alpha K-\tau^\sharp)-\nabla_{[K,L]}K$ and contract with $L$.

In vacuum the magnitude of this curvature component equals that of the spacetime sectional curvature of the screen. To verify, complete $T_0=(K+L)/\sqrt2,N=(K-L)/\sqrt2$ by an orthonormal screen pair $E_1,E_2$. Put $k_{ij}=g(R(e_i,e_j)e_j,e_i)$ in that frame. Subtract the $T_0$ Ricci component from the $N$ component, and subtract the sum of the two screen Ricci components from this difference. The mixed terms cancel, leaving $-2k_{T_0 N}-2k_{12}=0$. The first component has the desired magnitude by changing from $T_0,N$ to $K,L$. The screen second fundamental form is $C_{ij}K+B_{ij}L$. Substituting this decomposition of $\nabla_{E_i}E_j$ into the sectional curvature gives the intrinsic screen curvature plus the two paired second fundamental form products of the Gauss equation. The latter are bounded by a constant times $|C||B|$ because the normals are null. The intrinsic term is bounded by the uniform second angular derivative and ellipticity bounds in the finite angular atlas. Consequently $|K\alpha|\le C_1(1+f)$. Integrating along $aK$ at fixed $V$ from $\alpha=0$ on $u=0$ gives $|\alpha|\le C_2(1+f)$. Thus $|\partial_V a|=a|\alpha|\le C_3(1+f)$.

All metric derivatives are now bounded by a constant times $1+f$. Even reflection of the coefficients across the open face on a slightly smaller open opposite interval gives a continuous nondegenerate metric, with the claimed derivative integrability as in 1.6. Use the same metric block form with the reflected coefficients. The union with the original product in the common coordinates is open in a larger product manifold. There is a timelike crossing by taking an initial tangent with $du=dV=1,\ dy=s$ at a face point and continuing in that constant coordinate direction locally by continuity. The inverse metric is locally bounded, giving the stated Christoffel class. Thus 1.7 and 1.8 together yield the exact threshold with the cited geometric inputs.
