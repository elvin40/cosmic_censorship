# 119.0 Can a stable obstruction rely on a locally symmetric region?

**PROVED under stated inputs.** In the **full closed** smooth vacuum constraint space of [77](ROUND8_SETUP.md), on a comeagre set of data, at least one of the following holds.

1. Every smooth spacelike Cauchy slice admits a nonzero global Killing initial datum (KID).
2. The points satisfying (114.2) are open dense throughout the maximal globally hyperbolic development. In particular no nonempty spacetime open set supports a nonzero local Killing field on a connected component.

Thus on a failure open of S2 containing a datum admitting some KID-free slice, the second conclusion holds on a residual subset of a nonempty subopen. It applies arbitrarily close from inside to **every** exit. No CMC hypothesis occurs. This is qualitative. A determinant can be nonzero densely and still tend to zero at any required rate.

The main local assertion is stronger. On any smooth closed KID-free vacuum slice with $k(p)=0$, the map from smooth exact constrained perturbations to the vacuum curvature and its first covariant derivative at $p$ in an adapted orthonormal frame contains a smooth 34-parameter family with invertible differential in the independent components. The choice of orthonormalization of a fixed coordinate basis is fixed and smooth. There is no constraint on $k(p)$ for the perturbed data.

## 119.1 Algebra of the test

Use signature $(-+++)$. In an orthonormal frame at the event write $E_{ij}=R_{0i0j}$ and $B_{ij}=\epsilon_{ikl} R_{kl0j}/2$, with spatial indices and a local orientation. They are symmetric trace free. Indeed the pair symmetries and vacuum give this for $E$, the algebraic Bianchi identity gives the trace of $B$, and contracting its skew part with $\epsilon$ gives a mixed Ricci component. They determine the tensor, since
\[
 R_{ij0k}=\epsilon_{ija} B_{ak},\qquad
 R_{ijkl}=-\epsilon_{ija}\epsilon_{klb} E_{ab}.
\]
For the latter, writing the spatial slots as a symmetric matrix on spatial two-forms and contracting gives its trace times identity minus that matrix, which must equal $E$ by vacuum.

Take frame components of covariant derivatives, denoted $D$. For each array $F=E,B$ the spatial arrays $D_iF$ have $\sum_i D_i F_{ij}=0$ by divergence of curvature and its dual. The normal derivatives are determined by
\[
 D_0 E_{ij}=\sum_{a,l}\epsilon_{ail} D_a B_{lj},\qquad
 D_0 B_{ij}=\sum_{a,l}\epsilon_{ial} D_a E_{lj}
\]
from divergence and differential Bianchi in a frame parallel to first order at the point. These curls are trace free by symmetry and symmetric by spatial divergence and trace. The numbers of components are $5+5+12+12$. To see the last dimensions, the three divergence equations on the 15 spatial derivatives of a trace-free symmetric matrix are independent, since the first row of one such matrix can be arbitrary.

The determinant in (114.2) in these variables is polynomial and nonzero somewhere. Choose $E=\mathrm{diag}(1,2,-3)$, $B=0$. The six infinitesimal Lorentz actions span the two off-diagonal triples. Rotations act by commutators, and a boost with spatial part $b$ changes $B_{ij}$ by
$\epsilon_{ikl} b_k E_{lj}+\epsilon_{jkl} b_k E_{il}$ up to a common sign, obtained by substitution into the four slots above. These span by distinct eigenvalues and boosts do not change $E$ here. Write $e_i$ for the coordinate axes. Prescribe
\[
 D_1 E=\mathrm{diag}(0,1,-1)+e_2\otimes e_3+e_3\otimes e_2,\quad
 D_2 E=\mathrm{diag}(1,0,-1),\quad D_3 B=\mathrm{diag}(1,-1,0)
\]
and other spatial derivatives zero. Divergences vanish. The spatial derivatives span three diagonal directions modulo the off-diagonals. The only diagonal contribution of the normal derivative is in $B$, proportional to $\mathrm{diag}(0,-1,1)$ by the displayed curl. This gives the fourth. Thus full rank is open dense in this vector space. A polynomial vanishing on an open box would vanish identically by the one-variable identity successively.

**NUMERICAL.** The [integer-column diagnostic](code/round12_jet.js) using floating elimination gives ranks 12 and 10 and zero divergence in [this output](code/round12_jet.csv). The checks here and below do not depend on it.

## 119.2 Flat generating directions

In Euclidean coordinates take a nonzero vector $n$ and any trace-free symmetric $T$ with $Tn=0$. There are smooth compactly supported trace-free divergence-free symmetric arrays equal to
$T(n\cdot x)^l/l!$ near zero for every $l\ge1$. In fact set
\[
 A_{ij}=\delta_{ij}\Delta-\partial_i\partial_j,\qquad
 S_{ij}=(A_{ia} A_{jb}-A_{ij} A_{ab}/2)T_{ab}
   \left[\chi(x)(n\cdot x)^{l+4}/((l+4)!\,|n|^4)\right].
\]
Here $\chi$ is a smooth cutoff equal to one near zero. The identities $\partial_i A_{ij}=0$, $A^2=\Delta A$, $\operatorname{tr}A=2\Delta$ give the two required equations. On the polynomial the fourth derivatives contract with four copies of $n$, giving $T$ by transversality and trace. Thus either slot $(S,0)$ or $(0,S)$ solves the flat linearized constraints.

At flatness a metric perturbation of this form gives electric curvature $-\Delta S/2$ by the Ricci symbol of 109.1 and Gauss. A second-form perturbation gives magnetic curvature $\pm\epsilon_{ikl}\partial_k S_{lj}$ by Codazzi. The other array is zero in each case. In particular for powers two and one respectively, the outputs span both trace-free symmetric arrays. Indeed on the transverse trace-free matrices the curl factor $n\times$ acting on columns is an isomorphism (its square is $-|n|^2$ there, and direct multiplication in a transverse pair of axes preserves symmetry and zero trace). The three choices of coordinate axes for $n$ span the two diagonal directions and all three off-diagonals.

Increasing each power by one gives spatial derivative outputs spanning all 12 directions for each array. To check this, write the derivative tensor as $D_iF_{ab}$. The axes supply six independent directions, two for each $i$. All six components $c_{ij}=D_i F_{ij}$ with $i\ne j$ vanish on these directions (no sum). For each $i<j$, with third index $k$, take
\[
 n=e_i\pm e_j,\quad T=(e_i\mp e_j)^{\otimes2}-2e_k^{\otimes2}.
\]
In $n\otimes T$ the two entries $(c_{ij},c_{ji})$ are $(\mp1,-1)$, and the other four vanish. These six additional directions are independent modulo the first six. Constants and the curl factor can be inverted on the polarization plane. This proves the spanning assertion.


## 119.3 Exact constrained jets

Use normal coordinates on the fixed slice through $p$. For $d=2,3$ use seeds
\[
       v_\delta=(\delta^d h(x/\delta),\ \delta^{d-1}q(x/\delta)),
\]
taking just one nonzero slot at a time from 119.2 of powers $d,d-1$ respectively. Use $d$ here only as a degree index. Denote the actual linearized constraint operator by $P$. With momentum first,
\[
 \|(Pv_\delta)_{\rm mom}\|_{H^{1+j}}+
 \|(Pv_\delta)_{\rm Ham}\|_{H^j}\le C_j\delta^{d+1/2-j},
                         \qquad 0\le j\le3.                      \tag{119.1}
\]
Indeed the metric differs from Euclidean by $O(\delta^2)$ in scaled smooth norms and the old second form and spatial connection are $O(\delta)$ there. The highest flat terms vanish. In the scalar equation the errors of second derivative, first derivative and undifferentiated metric terms are respectively bounded by constants times $\delta^2\delta^{d-2}$, $\delta\delta^{d-1}$ and $\delta^d$. The second form enters multiplied by the old one. In momentum the new second-form derivative has the metric error factor, its undifferentiated term the connection factor, and a first metric derivative is multiplied by the old second form. Undifferentiated metric terms cost $O(\delta^d)$. These estimates persist through any fixed scaled derivatives. A physical derivative costs $\delta^{-1}$ and the square root of support volume gains $\delta^{3/2}$. This proves (119.1).

**CITED as in [92.1](ROUND9_CONSTRAINTS.md).** Use Chruściel–Delay, Theorem 6.1 and the isomorphism step of the proof of Theorem 5.2 using Theorem 2.2, opened in round nine. The fixed KID-free closed slice has a smooth right inverse $R=A(PA)^{-1}$ bounded from $H^{1+j}\times H^j$ to $H^{2+j}$ in both slots. At zero order this is 92.1. For the other orders conjugate $PA$ by small flows as there. The inverses are smooth in the flow parameters in the zero-order operator norm by smooth coefficients and the inverse series. Differentiating their action on translated smooth sources gives the bounds by the product rule, using finitely many cutoff coordinate fields in charts, as for the nonlinear problem there.

Thus $v_\delta-RPv_\delta$ is a smooth constrained velocity. For $u=RPv_\delta$ one has at $p$
\[
 |\partial^m u|\le C\delta^{d+1-m},\qquad m=2,3.
\]
Indeed the $H^2$ embedding on a $\delta$-ball after rescaling bounds this value by $C\delta^{-3/2}\sum_{i=0}^2\delta^i\|\partial^{m+i}u\|_2$ there. Use (119.1) at $j=m+i-2$. For derivatives of orders zero and one the unscaled $H^3$ bound $O(\delta^{d-1/2})$ suffices.

All jet measurements are smooth functions of metric derivatives through three and second-form derivatives through two by Gauss, Codazzi and spatial covariant differentiation with the adapted frame connection. At the center their highest derivative coefficients are the flat ones of 119.2, since the metric is identity and the coordinate frame is orthonormal. In particular the electric array uses at most two metric derivatives, the magnetic array one second-form derivative and at most one metric derivative. In the spatial derivatives of the magnetic array there are at most two metric derivatives. Derivatives of the frame or projector in this calculation cost at most first metric derivatives or a factor of the second form, with no derivative of the curvature. The seeds have vanishing lower jets below the indicated powers. Consequently the $d=2$ columns give the prescribed curvature to $o(1)$ and bounded first derivative output. The $d=3$ columns give $o(1)$ curvature and the prescribed first-derivative arrays to $o(1)$. This uses the pointwise bounds just proved, in particular only $O(1)$ on third metric derivatives of the $d=2$ correction.

Choose the 10 and 24 basis columns of 119.2. The resulting block matrix is invertible for all sufficiently small fixed $\delta$ since its diagonal blocks tend to invertible matrices and its upper-right block tends to zero with bounded lower-left block. Apply 92.1 to the linear combination of these velocities as seed. Its correction has zero differential because the velocities solve the linearized constraints. This gives a jointly smooth 34-parameter family. Ordinary finite-dimensional inverse mapping and 119.1's algebraic calculation show that arbitrarily small smooth vacuum changes can make (114.2) hold at $p$. There is no assertion of a common original-data radius for different slices.

## 119.4 From one slice to spacetime

First allow arbitrary $k(p)$ on a closed KID-free slice. One may alter the slice in a small coordinate ball at $p$, keeping the point and tangent plane and setting $k(p)=0$ while preserving KID exclusion. For detail, there is a small ball whose connected open exterior has no KID. Otherwise increasing connected exteriors exhausting the punctured manifold have nonzero KIDs. Their images in the ten initial jet components at a fixed exterior point decrease and stabilize by the first-jet system of 92.1. A nonzero stabilized element gives compatible KIDs on the punctured slice by uniqueness. It extends across the puncture. Indeed smooth bounded coefficients of the first-jet system bound its jet by transport on finite radial segments from a compact sphere. Derivatives of the jet are then bounded, and short arcs and radial segments between nearby points approaching the puncture give a unique continuous limit. The first-order equations extend by integration along lines across the point, giving continuous first derivatives, then smoothness by iteration. This contradicts KID exclusion. In Gaussian coordinates use a graph supported inside the chosen ball with value and differential zero and Hessian $-k(p)$ at the center. A quadratic polynomial times a shrinking cutoff has arbitrarily small $C^1$ norm. The graph is spacelike, has the stated second form by the graph formula in 114.1, and is Cauchy by [93.1](ROUND9_COMPACT.md). A KID would vanish on the unchanged exterior, hence everywhere.

A point satisfying (114.2) excludes KIDs on every connected slice neighborhood containing it. In fact the zero adjoint equations say precisely that the deformation by $Nn+Y$ has vanishing metric and second-form variations, in the convention of 114 (the exact adjoint equations of Chruściel–Delay (2.3), opened in 92). Equivalently use the full Hamiltonian variation of 114 with the quadratic terms retained. In an orthonormal basis write $L=k-\tau I$. The variation of the quadratic density with respect to the metric at fixed momentum contributes
$-N[2L^2-\operatorname{tr}(L)L-(\operatorname{tr}(L^2)-\operatorname{tr}(L)^2/2)I/2]=-2N(k^2-\tau k)+NRI/2$
to the momentum variation divided by the density. Adding the scalar variation of 114.1 gives exactly the derivative of $\pi$ along $\delta g=2Nk$ and $\delta k=\nabla^2N-N\operatorname{Ric}-N\tau k+2Nk^2$ by the product rule and $\delta\tau=\Delta N-NR-N\tau^2$. The shift adds Lie derivatives. To see the consequence, move the slice with that velocity. The transported-by-label orthonormal frame has an infinitesimal Lorentz variation $B$ and all its curvature components have zero variation by Gauss, Codazzi and vacuum, as the induced variations vanish identically. Therefore $\nabla_{Nn+Y}W+B\cdot W=0$. Injectivity kills the displacement and frame variation. Since the induced metric variation vanishes, orthonormalization changes no coefficients to first order. The variation of the coordinate tangents is $\nabla_i(Nn+Y)$, now zero. Together these are zero first-jet data, forcing a zero KID. The same reasoning for a Killing field follows directly by differentiating its isometries and using uniqueness of the Killing jet as in 93.2.

Suppose a spacetime admits one KID-free smooth spacelike Cauchy slice. For any regular open spacetime neighborhood one can approximate the marked data by data having a full-rank event in the continued neighborhood. Start by making one event of the given slice full rank using the preceding construction. Return to the original marked slice by compact Cauchy stability and the change of slice argument of [93.2](ROUND9_COMPACT.md). This works for an arbitrarily small change, with all finitely specified compact regular neighborhoods and spacelike slices retained. Each continued connected compact spacelike slice is again Cauchy by 93.1.

Here are details for reaching the desired neighborhood. In the original spacetime any two events are joined by a finite sequence of pairs lying on common smooth spacelike Cauchy surfaces. Indeed this reachability is an equivalence relation with open classes. Through any event take a smooth Cauchy leaf using the smooth temporal splitting cited in 93.1. Take a second distinct point on the leaf. Every event sufficiently close to the first lies on a small graph deformation of the leaf supported away from the second point, by a bump in the splitting time. The graph is spacelike by smallness and Cauchy by compactness. This proves openness and connectedness gives the claim.

Fix such a finite sequence starting at the first event. Retain these marked events and surfaces by the regular embeddings, including their incidences. At each step the common surface containing the preceding full-rank point has no KID by the preceding argument. Apply the local construction at the next event on that surface, modifying the surface locally first if necessary. When transferring back, the point on the modified data surface is retained as the next marked point. The other surfaces can be continued by the same embeddings, taken to agree with the marked embeddings on the prescribing surface as in Cauchy stability. Previously full-rank events remain so by openness. Since there are finitely many steps, choose each change sufficiently small to remain in any prescribed initial open and keep the last point inside the continued target neighborhood. This proves the approximation assertion. The property of admitting some KID-free slice is open by compact continuation of that slice and the isomorphism of 92.1, which persists for small changes of its coefficients.

## 119.5 Countable tests

Use a countable dense system of starting labels with initial frames in local charts as in 78. Allow finitely many geodesic links with initial frame components varying in rational open boxes, transporting the frame at every step. Require an extra last link with components in a small open box about zero. For each such record the set of data having some regular realization ending at a full-rank point is open by finite persistence. Remove its boundary, for all countably many records. This removes a meagre set.

At a remaining datum admitting a KID-free slice, take any nonempty spacetime open set. A regular chain from an initial label reaches it, by joining points in convex neighborhoods on a finite subdivision of a path. Choose boxes about its components so small that all chains are regular and end in the open set, including the extra short last link. The last link with earlier components fixed covers a neighborhood of the old endpoint by inverse mapping at zero. This coverage persists on a smaller neighborhood under the finite perturbations of 119.4. Indeed the endpoint maps are smoothly close in the regular identifications, so the local inverse on a smaller ball persists by contraction after linear normalization. Produce a full-rank point there by 119.4. Thus the original datum lies in the closure of the open realization set for this record. Since it avoids its boundary, it already has a realization. This proves density, and openness of full rank follows by continuity. A nontrivial local Killing field would have zero Killing jet at a full-rank point of its connected domain, impossible. The assertion on a failure open follows by restriction to the open slice condition and the Baire property of 77.

**HEURISTIC limit.** This excludes using even a small exactly symmetric spacetime region to explain a full open in this branch. It supplies no uniform lower bound on the accessible scales of 115 and no extension of curvature jets to a missing boundary.
