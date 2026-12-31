# 26.0 Sharp connection and scalar thresholds at the naked center

**PROVED.** Use [Theorem 25](ROUND2_VERTEX.md), choosing $P$ nonnegative with an interval of strict increase on which it is positive. The construction is in the uncharged spherical Einstein real massless scalar field, with no genericity assumption.

## 26.1 Statement

A comparison extension here is a $C^1$ isometric embedding of the regular late past of the missing point, including the regular axis, as an open subset of a manifold with continuous nondegenerate Lorentzian metric. Require that the axis have a future endpoint in the extension. The late past contains a full triangle $b<u\le v<V$ in the original center gauge for some $b<V$, with full spheres. In endpoint charts use ordinary Lebesgue measure and Euclidean component norms. Write $L^4\log^d L$ for local integrability of $|f|^4\log^d(e+|f|)$, $d\ge0$. For a connection we require weak first derivatives of the metric, equivalently Christoffels by the coordinate formulas, in this class. For the scalar the negative result already concerns its gradient on the original side measured on chart compacts up to the endpoint.

**Theorem 26.** For these examples continuous extensions across the vertex with connection in $L^4\log^d L$ exist exactly for $d<3$. For the scalar gradient the exact range is $d<1$. The positive ranges hold together in the chart of Theorem 25. The negative statements apply to all comparison extensions, without symmetry and without imposing any equations on the added region. In particular no such extension has metric in $W^{1,p}_{\rm loc}$ for $p>4$.

For sufficiency repeat 25.5 with the logarithmic weight. The logarithm of the derivative majorant with $e$ added inside is at most $C(1+|\log x|+|\log(|y|/x)|)$. The extra transverse logarithms cost a finite integral since $8\eta+\delta<1$. In the metric estimate the radial integral is bounded by a constant times $\int_0^h(1+|\log x|)^{d-4}dx/x$, and for the scalar the exponent is $d-2$. The stated ranges follow, passing to the limit by almost everywhere convergence and Fatou.

## 26.2 Pulse regions with timelike gradient

Use the negative $y$ side of 25.3 and write $z=-y$. Select a compact interval $[l,h]\subset(1,2)$ of positive length where $P,P'$ are bounded below by a positive constant. Work in the boxes
\[
               l s_i<x<h s_i,\qquad \tau s_i<z<2\tau s_i
\]
with full angular range. Choose $\tau>0$ small first and then increase the spacing $L$ of 24.2 so $2e^{-L}<\tau$. Thus the short labels are in a gap. On $[s_i,2s_i]$ we have $A_N(x)\le C e_i$ for $N\ge i$ uniformly in $L\ge11$ by summing the geometric majorant with the polynomial amplitude ratios.

On the seam $\phi,p\ge c_1 e_i$ in the given $x$ interval. Integrate $\phi_y=bq/r$ and $p_y=-b(q+\mu p/F)/r$ using (25.1) and $b\le C(x/|y|)^\delta$. Their changes are at most $C e_i \tau^{1-\eta-\delta}$. This fixes how small to take $\tau$. At the axis $x=z$, $j(z,-z)=h_{\rm field}(z,-z)$ where $h_{\rm field}=\phi+p$. The seam value of this latter field at $x=z$ is zero. Its change is $O(A_N(z)^3)$ by 16.3. Throughout $z\le w\le h s_i$, $A_N(w)\le C_\tau e_i$ by power comparison. Integrate $j_x=-aBq$ using (25.1) and $w/z\le h/\tau$ to obtain $|j(x,-z)|\le C_\tau e_i^3$. These bounds pass to the limit at each fixed $i$. Thus for large $i$,
\[
          p\ge c_2 e_i,\qquad q=j-\phi\le-c_2 e_i,\qquad
                        |p|+|q|\le C_\tau e_i.
\]
Since $g^{-1}(d\phi,d\phi)=Fpq/r^2$, the gradient is uniformly timelike of size comparable to $e_i/s_i$ in the radial orthonormal frame obtained by normalizing the sum and difference of $a^{-1}\partial_x,b^{-1}\partial_y$. Its angular components vanish. Each box and any fixed fractional inner box has spacetime volume comparable to $s_i^4$ by the bounds for $a,b,r,F$ there. Fix smooth cutoffs in $x/s_i,z/s_i$, supported inside each box, equal to one on an inner box, with old orthonormal derivatives bounded by $C/s_i$.

## 26.3 Confinement and scalar obstruction

In any comparison extension choose a closed coordinate box about the endpoint inside the chart. By linear normalization and continuity it can be chosen so every future causal vector has positive time component and spatial speed per unit coordinate time at most 2. All sufficiently late past points lie in the box. Indeed for such a point with center labels $u<v$ take an earlier axis event with label below $u$ and a later one with label above $v$ and below $V$, both tending to $V$ as $u,v\to V$. Join them through the point at fixed angle by two linear future timelike segments in the original null coordinates. Move the middle vertex linearly to the axis point of label $(u+v)/2$. Both coordinate increments on each segment stay strictly positive. This gives a continuous homotopy to the axis segment, fixing endpoints. The latter is inside the box by the endpoint property. Any curve of the homotopy staying in the closed box is strictly inside for sufficiently late endpoints, by the speed bound and their vanishing coordinate time separation. The set of parameters for which the curve stays inside the closed box is closed by continuity and open by this strict inclusion and compactness of each curve. It is therefore the entire interval.

The pulse boxes are thus in this one compact chart region for large $i$. The chart volume density is bounded above and below. The inverse metric is bounded so $|\partial\phi|\ge c e_i/s_i$ there. Consequently the gradient integral for exponent $d$ costs at least $c' e_i^4 i^d$ per box since $\log(e_i/s_i)\asymp i$. These disjoint costs diverge for $d\ge1$.


## 26.4 Changing coordinates in the weak Ricci identity

Assume for contradiction that the metric has weak derivatives in $L^4\log^3 L$ in the comparison chart. We need the Ricci identity only on open interior pulse boxes. In the old coordinates there the metric $g$ is locally Lipschitz by 16.6 and $\mathrm{Ric}(g)=2d\phi\otimes d\phi$ in distributions by 24.3. Work locally in angular charts. Let $F$ now denote the $C^1$ inverse embedding from the new chart to the old coordinates and let $A=DF$, $B=g\circ F$. Thus $G=A^T B A$ is the new metric and $B$ is locally Lipschitz.

We first prove $F\in W^{2,2}_{\rm loc}$. On a small ball freeze the invertible matrix $P=A^T B$ at the center, calling the constant $P_0$. Use forward difference quotients $\Delta$ of step $h$ in any coordinate direction, with the subscript $h$ for translation. Then
\[
   \Delta G=(\Delta A)^T B_h A_h + A^T(\Delta B)A_h + A^T B\Delta A .
\]
On shrinking the ball and taking small steps,
\[
   |2\operatorname{sym}(P_0\Delta A)|
       \le |\Delta G|+C|\Delta B|+\varepsilon|\Delta A|
\]
for arbitrarily small $\varepsilon$ by continuity. For a vector field $w$ compactly supported on the ball,
$\|Dw\|_2^2\le2\|\operatorname{sym}Dw\|_2^2$, since the difference of right and left is the integral of $(\operatorname{div}w)^2$ by integration by parts and approximation. Apply this to $w=\eta P_0\Delta F$ with a smooth cutoff equal to one on a smaller ball. The terms with $D\eta$ are bounded uniformly because $F$ is $C^1$. The $L^2$ norms of $\Delta B,\Delta G$ on the support are uniformly bounded by integrating the first derivatives along short translations and using Cauchy–Schwarz, first for mollifications and then by convergence. Absorb the last term using $P_0^{-1}$ and small $\varepsilon$. Thus $\eta\Delta A$ is bounded in $L^2$. Weak compactness and testing against smooth functions identify its limits on the smaller ball with the distributional derivatives. This proves the claim.

Here are details of the weak change of coordinates. On still smaller balls mollify $F$ to $F_j$ in $C^1$ and $W^{2,2}$, and mollify $g$ to $g_j$ in $C^0$ and $W^{1,2}$ on a fixed old neighborhood. The $F_j$ are smooth uniformly bi-Lipschitz diffeomorphisms onto their images since their derivatives are close to a fixed invertible matrix, by shrinking the original ball. The pullbacks $G_j$ converge to $G$ uniformly and in $W^{1,2}$. Indeed the derivatives use second derivatives of $F_j$ and $(Dg_j)\circ F_j$. The latter converge in $L^2$ by the uniform Jacobian bounds and approximation of $Dg$ by continuous functions. Inverse metrics converge uniformly on compact subsets. Thus both old and new Christoffels converge strongly in $L^2$ locally, and their quadratic products in $L^1$.

For any compactly supported smooth test tensor density on the smaller new ball, use the classical pullback identity for $\mathrm{Ric}(G_j)$. Its right hand side pairs $\mathrm{Ric}(g_j)$ against the old-coordinate test obtained by multiplying the original test by two factors $DF_j$ and $|\det DF_j|^{-1}$ and composing with $F_j^{-1}$. These tests, extended by zero, have common compact support, converge uniformly and are bounded in $W^{1,2}$. Indeed the source support stays a uniform distance from the image boundary after mapping, the inverse maps converge uniformly on common compact interior neighborhoods by the bi-Lipschitz bounds, and the only second derivatives are factors $D^2 F_j$ controlled by change of variables. For the common neighborhoods one may take a sufficiently small fixed enlargement of the image of the test support under $F$, contained in all large-$j$ images by uniform convergence and the uniform distance to the image boundary. Their gradients therefore converge weakly in $L^2$. The terms differentiating the old Christoffels pass by strong against weak $L^2$ convergence and the quadratic terms by $L^1$ convergence against uniformly convergent tests. The limiting old Ricci identity applies to these continuous $W^{1,2}$ tests by mollification in both norms. The new-coordinate side converges distributionally by the same Christoffel bounds. Changing variables back gives
\[
                  \mathrm{Ric}(G)=2d(\phi\circ F)\otimes d(\phi\circ F)
\]
on the pulse boxes. This is local and hence valid on their full images. No uniform estimates on the coordinate changes as $i\to\infty$ were assumed.

## 26.5 Testing the positive trace

Let $J$ be the matrix of new coordinate vectors in the old orthonormal frame and measure its entries by a Euclidean matrix norm. Then $|J|\ge c$ by nondegeneracy of the chart metric. Choose four fixed independent combinations of chart coordinate vectors which are timelike throughout a small endpoint box, by continuity. In the old frame a timelike vector $W$ has spatial part shorter than its time component. The uniform timelike estimate of 26.2 gives $|d\phi(W)|\ge c(e_i/s_i)|W|$ in Euclidean frame norm, since the difference of the absolute temporal and spatial covector sizes is bounded below by that order. Applying this to the four chosen combinations and inverting their fixed coefficient matrix gives
\[
        |\partial_{\rm new}\phi|\ge c(e_i/s_i)|J|,\qquad
        |\partial_{\rm new}\chi|\le C|J|/s_i
\]
for the cutoffs of 26.2 pulled into the chart. Test the **Euclidean** trace of the last Ricci identity against $\chi^2$ with coordinate Lebesgue measure. The $C^1$ compactly supported cutoff is permissible by $C^1$ approximation. Write $X_i=\|\Gamma\|_{L^2(\text{box }i)}$ and $Y_i=s_i^{-1}\|\chi J\|_2$ in the new chart. The derivative terms of Ricci pair against $2\chi\partial\chi$, and the remaining terms are quadratic. Cauchy–Schwarz yields
\[
                    e_i^2 Y_i^2\le C(X_iY_i+X_i^2).
\]
Since $Y_i\ge c s_i$ by the inner box volume, dividing by $Y_i^2$ and considering $X_i/Y_i$ above or below one gives $X_i\ge c'e_i^2 s_i$.

The portion where $|\Gamma|\le s_i^{-1/2}$ contributes only $O(s_i^3)$ to $X_i^2$, negligible compared with $e_i^4s_i^2$. On the remainder the logarithm is at least a constant times $i$. Cauchy–Schwarz and the volume upper bound $C s_i^4$ therefore give
\[
        \int_{\text{box }i}|\Gamma|^4\log^3(e+|\Gamma|)
                       \ge c i^3 e_i^8 .
\]
The disjoint contributions diverge like the harmonic series. This is the contradiction. Every larger logarithmic exponent and every ordinary power above four also imply the excluded local integrability by pointwise comparison.

