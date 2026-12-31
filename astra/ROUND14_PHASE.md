# 139.0 A first order bound uniform in pulse frequency

**PROVED.** Use the full marked spaces and the no-violation test of 126, with the same $K,L$ (below we denote the length budget by $L_0$). At **any** framed regular event of an old smooth vacuum development choose the disk of 133 made of second-axis geodesics along the base. Use the pulse of 132 with transverse cutoff one on a neighborhood of the tested segment. There exist $C,n_0,a_0>0$ depending only on the fixed profile, with this property for every sufficiently small $h$ at that event, including $h<L_0/10$. For either sign, all $n\ge n_0$ and $0<a\le a_0$, any vacuum realization with these characteristic data, corner frame and the specified prefix of length below $L_0/2$, satisfying the test, must obey
\[
                              a\le C K h.                       \tag{139.1}
\]
Thus even $a=(Kh)^{3/4}$, whose added focusing scale $a^2/h$ tends to zero for fixed $K$, cannot be returned with that access anywhere in a common test open. Along moving events choose the spatial and affine scale small enough at each event as specified below. All constants in (139.1) are uniform. We do not assume uniform lower bounds on usable scales. There is no full return map in this conclusion.

## 139.1 Controlling the unobserved component

Use scaled coordinates $(u,y^1,y^2)$ on the outgoing sheet, original affine and disk coordinates divided by $h$. Put $L=h^{-1}\partial_u$, $J_i=h^{-1}\partial_i$ as ambient vectors and $G_{ij}=g(J_i,J_j)$. Along the base $y^2=0$, the two initial coordinate tangents are axes 1 and 2 and $L=e_0+e_3$ is parallel along the base. On the cuts write
\[
 \nabla_{\partial_i}\partial_u=\chi_i{}^j\partial_j+\zeta_i\partial_u,\qquad
 \chi_i{}^j=\tfrac12G^{jk}\partial_u G_{ik}.
\]
This follows by null normality, commuting label derivatives and symmetry of the second form. In these conventions vacuum gives
\[
 \partial_u\zeta_i+(\operatorname{tr}\chi)\zeta_i
       =\partial_i\operatorname{tr}\chi-\nabla^{G}_j\chi_i{}^j.
\]
Indeed trace the map $V\mapsto R(V,\partial_i)\partial_u$. Its image is tangent by curvature antisymmetry. The $\partial_u$ column contributes $\partial_u\zeta_i+\chi_i{}^j\zeta_j$. For the two spatial columns use the cut connection for the tangential spatial projection and commute derivatives. They give $\nabla^G_j\chi_i{}^j-\partial_i\operatorname{tr}\chi+\zeta_i\operatorname{tr}\chi-\zeta_j\chi_i{}^j$, proving the formula.

Here are the small-scale choices. At the corner along the base both null second forms vanish. Indeed the base is geodesic, its second tangent is parallel there, and the second coordinate curves are geodesics. In any realization the second tangent is also parallel along the base since its tangential derivative and both normal pairings are fixed by the corner data. Hence the old $G=I$ and $\partial_u G=0$ there initially. Taylor bounds give old $b,z$ and their first $u$ derivatives of order $O_{\rm old}(h^2)$ along the tested generators through $u=1/2$. Take $h$ so small these are at most $Kh$. Take it also so small that the initial normal connection in scaled coordinates, corner basis changes and inverses, corner expansions in scaled units, and their first scaled angular derivatives are bounded by 10 near the segment. The old $b,z$ and their first $u$ derivatives are uniformly small there with first angular derivatives bounded by 10, and the scaled initial radius derivative uniformly small. These choices are possible on a shrinking disk by smoothness at the event, using the orthonormal basis construction of 133. They are hypotheses on how far one shrinks at each moving event.

The new $b,z$ and first $u$ derivatives remain uniformly small for small $a_0$, independently of $n$, with first angular derivatives bounded, since the added term is independent of the labels in that basis. In the radius equation $r''=-Pr$ the coefficient is uniformly small and its first angular derivatives bounded by 132.1. Hence $1/2\le r\le 2$ through the pulse by integrating twice, and differentiating once in labels gives a bounded inhomogeneous linear system for $\partial_i(r,r')$ with bounded initial data. Applying the basis changes gives uniform bounds for $G,G^{-1},\chi$ and first label derivatives. The displayed equation therefore bounds $\zeta$ by integration on the same interval. In a parallel frame along each generator,
\[
                      J_i'=\chi_i{}^jJ_j+\zeta_i L
\]
with primes in $u$. Consequently $J_i,J_i'$ have uniformly bounded full frame components, including the multiple of $L$. This is where transverse regularity and the second vacuum constraint matter. No second affine derivative of the prescribed metric has been bounded.

## 139.2 Testing the derivative at a single phase

Take the position map $Z$ of 126.1, normalized at the incoming end of the base. For the parallel frame $P$ obtained along the prefix, base and generator we have $\|dZ P-I\|\le32Kh$ throughout. At fixed $u$, along the cross path $0\le y^1\le1$, in the arriving frame at each point $L$ has constant components $\ell=e_0+e_3$. The derivative of $dZ L$ along the cross path equals
\[
              dZ(\nabla_{\partial_1} L)+O(Kh)
                   =dZ(J_1')+O(Kh)                             
\]
almost everywhere. To justify the error at any point start with its arriving parallel frame and append an arbitrarily short piece of the cross path. Its frame length per unit label tends to $h|P^{-1}J_1|\le Ch$ there. The appended piece fits the strict budget. The frame row of 87 estimates the difference in $dZ$ applied to the parallel translate of $L$ by $CK$ times this length. The remaining change divided by label difference tends to the covariant derivative term by smoothness and continuity of $dZ$. Local Lipschitz regularity allows integration. Both end values of component one of $dZ L$ are $O(Kh)$. Thus
\[
               \left|\int_0^1 (P^{-1}J_1')^1\,dy^1\right|\le CKh. \tag{139.2}
\]
Only the observation phase is held fixed. There is no change of phase depending on the label.

In the parallel screen along the tested generators write $J_1$ modulo $L$ as $r e^b(\cos\theta,\sin\theta)$ with $\theta(0)=0$. By 137.2, $\theta'=e^{2b}z'/2=O(Kh)$, so $|\theta|\le CKh$. Since $r'(0)=0$ there, $r'\le0$. Take a closed interval where $\phi$ has fixed sign and magnitude at least $c>0$. For every sufficiently large $n$ choose a common phase $u$ there with $\sin(nu)=0$ and the signed cosine making the added $b'$ negative. Then
\[
 (P^{-1}J_1')^1
     =e^b[(r'+r b')\cos\theta-r\theta'\sin\theta]
     \le -c' a+C Kh
\]
uniformly by the old bounds, positivity and smallness above. Integration proves (139.1).

**PROVED consequence.** Suppose a datum is interior to a common failure set of 94.2. There is a neighborhood of it given by finitely many weighted seminorm bounds in 77 inside that open. Hence a sequence of realized pulses violating (139.1) at the permitted moving scales cannot converge to that datum with the same short prefix access. In fact the maximum of those finitely many seminorm differences is bounded below by the minimum defining tolerance for each such return in the data space. This also applies to realizations retaining only the portion through the tested phase. The neighborhood bound depends on the assumed interior. Unlike (137.1) it supplies no intrinsic seminorm radius outside a common test open.

**HEURISTIC limitation.** The strict inequality cannot force a pulse to be present. The construction uses smooth initial disk controls at the chosen scale. The bound does not apply to angular cutoffs that oscillate along the tested segment or to arbitrary incoming radiation already present on a late large strip.
