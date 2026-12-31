# Early cones for the data of 77

**PROVED conditional on the exterior existence theorem cited below.** For each datum on each marked end one can use the outgoing null normals of all sufficiently large coordinate spheres. The cone satisfies E after a fixed smooth relabelling if necessary. The choices can be made on countably many open sets covering the whole space. Here "conformally round" is intrinsic on the sphere. The argument below also gives a choice of conformal labelling on open patches.

**CITED.** Use Shen, [Exterior stability of Minkowski spacetime with borderline decay](https://arxiv.org/pdf/2405.00735), Definition 1.2, §2.1, §§3.1.4–3.2, Theorem 3.3, **only for the existence of the exterior development foliated by the two optical functions from the initial spheres**. The optical initial functions are opposite radial coordinates. The smallness test tends to zero on the end. Indeed under dilation of an annulus of radius R to unit size, the data (including the scaled second form) differ from flat by o($R^{-q}$) in every fixed smooth norm. Finite jets on the initial section of the optical functions and of the metric in Gaussian time are smooth functions of finite data jets there, by solving the eikonal equation on its assigned branch and the evolution equations recursively. Thus the scaled Ricci coefficient errors, scaled curvature and their scaled derivatives in that test are o($R^{-q}$), as is the relative area radius error. The normalized sphere norms are bounded by the supremum. For an inner edge at coordinate radius R₀ add its area radius minus R₀ to the radial label, then undo the corresponding opposite constant shifts of the optical functions. At R≥R₀ the relative shift is bounded by o($R_0^{1-q}$)/R, which is uniformly small. Apply the exterior theorem separately beyond a compact inner collar of each marked end. The initial region used by the theorem is only that outside the collar, diffeomorphic to the exterior of a ball, embedded by the open-domain argument of [62.1](ROUND6_EXTERIOR.md). There the common domain is a past set above the slice, and compact shadows inside the open initial part exclude non-Hausdorff pairs upon gluing. No small interior or global gauge on the slice is needed.

**HEURISTIC issue.** The theorem's finite list of estimates by itself does not state smooth convergence on affine cuts. Below is an additional estimate. All norms and weights below are our own. The positive gap q−½ will be spent on the incoming flux and torsion.

## 1. Gauge and system

**PROVED using the null identities in Shen §§2.1, 2.4–5.** Write U=−u, V=v for the positive initial radius labels of outgoing and incoming leaves. Work on R≤U≤V and set r=(V+U)/2, a comparison radius. Take e₄=2∂ᵥ in coordinates transported outwards, e₃=−grad v=2λ⁻¹(∂ᵤ+b), g(e₃,e₄)=−2, λ=4Ω² in Shen's notation. These are constant boosts of his frame. Use projected metric derivatives
\[
 L=\nabla_4/2,\qquad M=λ\nabla_3/2,\qquad D=r\not\nabla .
\]
For scalars Lr=1/2, Mr=−1/2. Write χ, χ̄ for the two second forms (as endomorphisms), η, η̄ for the torsions of the 4 and 3 transport equations respectively, and ω for the outgoing inaffinity coefficient. Here ζ=−η̄, ∇logλ=η+η̄ on the spheres and L logλ=−ω. The notation ∇ without a subscript below denotes sphere differentiation.

**PROVED.** With m≥6 use sphere norms Hᵐ formed from 0 through m derivatives D and measure r⁻²dA. Tensor sizes use the physical sphere metric. Put a∈(1/2,q), δ=2a−1 and
\[
 G=V^{-3/2}U^{-δ/2},\qquad B=V^{-1}U^{-a}.
\]
We bound the following groups in Hᵐ by constants times the indicated weights:
\[
 g=(χ-r^{-1}I,\ η̄,\ ω):G,\qquad
 d=(χ̄+r^{-1}I,\ η):B,\qquad \log λ:VB .
\]
Here g in a norm denotes only this list. Curvature groups in order are
\(P_0,...,P_4=α,β,(ρ,σ),β̄,ᾱ\), **unrenormalized**. Signs of Hodge duals are immaterial in the estimates. For clarity the following is the complete list of types needed in the energy computation. In pair i=0,...,3 the principal equations are
\[
 MP_i+\tfrac{i+1}4 λ\operatorname{tr}χ̄\,P_i
 =\tfrac λ2 A_i P_{i+1}+λ E_i,\qquad
 LP_{i+1}+\tfrac{4-i}4\operatorname{tr}χ\,P_{i+1}
 =-\tfrac12 A_i^* P_i+F_i .
\]
The adjoint here uses constant positive rescalings of the component inner products **per pair**. The angular pairs are symmetric trace-free gradient and divergence, gradient plus dual gradient and div-curl, then the reversed two pairs. The factors of two in symmetric gradients are absorbed by the rescalings. In the table a letter times an index means any fixed contraction with that component. Trace terms on the left are separate.

| i | Eᵢ allowed | Fᵢ allowed |
|---|---|---|
|0|g2, (g+d)1|g1, (g+d)0|
|1|g3, (g+d)2|d0, (g+d)1|
|2|g4, (g+d)3|d1, (g+d)2, g3|
|3|(g+d)4|d2, (g+d)3, g4|

**PROVED.** This is the ordinary vacuum Bianchi system (compare [Luk, §2, p. 6](https://arxiv.org/pdf/1107.0898#page=6) with the frame normalization above), obtained also by replacing the renormalized middle pair in Shen (2.17) by the raw pair in Proposition 2.13. The product derivatives of the two shears cancel using (2.20), leaving the shear times extreme curvature in the middle equations. In particular the coefficient of P₄ in E₂ is **outgoing** shear. The only undifferentiated self coefficient of P₄ on the last right side is a multiple of ω.

**PROVED.** The transport equations used with these pairs have the following estimates before commuting. Let h=χ−I/r, k=χ̄+I/r and ℓ=logλ. O denotes a smooth bounded linear combination of the listed products, allowing bounded smooth functions of ℓ.
\[
\begin{aligned}
 (L+1/r)h&=O(P_0,ω/r,h^2,ω h),\\
 (L+1/(2r))η&=O(P_1,η̄/r,h(η,η̄)),\\
 Mk&=O(P_4,k/r,k^2,ℓ/r^2),\\
 Mη̄&=O(P_3,(η,η̄)/r,k(η,η̄)),\\
 Mω&=O(P_2,(η,η̄)^2).
\end{aligned}
\]
These follow from the two Riccati equations, the two torsion equations and the lapse equation. In particular neither Mη̄ nor Mω differentiates curvature.

## 2. A weighted energy with unequal powers on the middle pairs

**PROVED.** Use
\[
 W_i=U^δ \exp(K(U/V)^{1/4})(V^2,V^2,VU,U^2)_i.
\]
Let Zₘ² be the sum, over pairs and angular orders ≤m, of the supremal outgoing flux of Pᵢ with weight Wᵢ, the supremal incoming flux of Pᵢ₊₁ with that same weight, and the integrated bulk for each component with weights
\[
 D_j^*= U^δ \exp(K(U/V)^{1/4})
 (V^2/U,V^2/U,V,U,U^2(U/V)^{1/4}/V)_j .
\]
Flux uses dA dV or dA dU, bulk dA dU dV. In these definitions take all truncated triangles, cutting at any outgoing U and incoming V. The same estimates work on rectangles or on U/V≤c with incoming and outgoing lower edges included as data. Below K is fixed sufficiently large depending on δ. Constants can depend on it.

**PROVED.** Multiply the differentiated pair equations by twice the corresponding differentiated component, times Wᵢ for the first and λWᵢ for the second. Angular principal terms cancel by integration by parts up to a gradient of λ. The area derivatives of M,L are λ trχ̄/2 and trχ/2. In the flat coefficients the two residual factors on the right, divided by Wᵢ, are
\[
 -\frac{δ+n_i}{U}-\frac{K(U/V)^{1/4}}{4U}+\frac{i}{r},
 \qquad
 \frac{2-n_i}{V}-\frac{K(U/V)^{1/4}}{4V}-\frac{3-i}{r},
 \quad n=(0,0,1,2).
\]
For U/V small the first is ≤−δ/(2U), the second ≤−c/V except i=3 where the K term alone remains. On the complementary compact ratio range choose K large. Thus summing gives at least c times the displayed bulk. The variable multipliers require no incoming derivative of λ. The area errors cost B on M, G on L, and the L derivative of logλ costs G. The diagonal initial cost is bounded by
\[
 C_m\int_R^∞ V^{δ-2q}\,dV
\]
since the curvature is O($V^{-2-q}$) with all scaled derivatives. This tends to zero.

## 3. Differentiation and closure

**PROVED.** Here are details of the error estimates. Work first under a bootstrap bound Xₘ≤1, the sum of the supremal ratios in §1, and Zₘ≤1 on a finite triangle. Use the outward angular coordinates on each leaf. The equation for r⁻²γ has logarithmic derivative h along L (γ is the cut metric). Thus a uniform Sobolev constant follows by comparison with the initial sphere, since ∫G dV≤2U⁻ᵃ. For bootstrap start with twice the initial metric comparability, use the scalar two-dimensional Sobolev inequalities by this comparison, then improve for R large. For tensors use the scalar inequalities on the lengths of their covariant derivatives, by Kato. In particular products in Hᵐ cost the product of the norms by Leibniz, putting the factor with ≤m−2 derivatives in supremum. On raising m by one, all products other than top against order zero can instead use bounds through m−1 (for m≥7, put the lower derivative in supremum). All estimates below are on actual smooth finite regions.

**PROVED.** On a sphere tensor T the errors commuting L with D are contractions of r h with ∇T and r∇h with T. For M replace h by λχ̄+I/r. To see this, pull the metric back by the normal flow. The projected derivative differs from the Lie derivative on indices by the deformation endomorphism S (χ/2 or λχ̄/2). Differentiating the Levi-Civita formula gives the three permutations of ∇S in the derivative of the connection. The extra derivative index contributes −S, cancelling the flat part against the derivative of r. Hence after j≤m commutations the errors in sphere L² are bounded by
\[
 C_m \|h\|_{H^m}\|T\|_{H^m},\qquad
 C_m (\|k\|_{H^m}+V^{-1}\|ℓ\|_{H^m})\|T\|_{H^m}
\]
respectively under the bootstrap. There are no time derivatives on the right. Angular commutation with a first order Hodge operator costs terms
\(r^{-1}D^l(r^2 K_γ)D^{j-1-l}T\), 0≤l≤j−1, by the intrinsic Ricci identity. The projected order-j operator acts on the original slots, leaving derivative slots as additional tensor indices, so its formal adjoint still pairs by metric compatibility. Terms differentiating λ in λAᵢ cost O(B) times the neighbor in Hᵐ.

**PROVED.** The Gauss equation gives a bounded Hᵐ⁻¹ norm of r²K_γ. For the curvature part use the L equation of P₂ with integrating factor r³ and the outgoing fluxes of P₀,P₁. In Hᵐ⁻¹ the angular source is ≤C V⁻¹ times their Hᵐ norms, including the products in F₁. Commutator and trace errors on P₂ are O(G) times its Hᵐ⁻¹ norm. The varying normalized measure contributes the same error, so Gronwall costs a bounded factor. In particular
\[
 \|P_2\|_{H^{m-1}}≤ C_m V^{-3}
 (U^{1-q}+V^{1/2}U^{-δ/2} Z_m).
\]
Here Cauchy–Schwarz uses ∫V⁴U^δ‖P₀,P₁‖²dV≤C Zₘ². This bound is more than needed. In the angular commutator one factor can again be put in supremum. For the induction at high order the contribution of the highest Gauss derivative is linear in 1+Zₘ+Xₘ with a constant depending on lower orders. Indeed the P₂ estimate in that case uses only lower connection orders and the top P₁ flux.

**PROVED.** To check absorption put x=U/V. The following ratios, with exponential and U^δ cancelled, bound **all** the curvature errors up to fixed constants. For each pair the two adjacent-component errors, including intrinsic commutation, have ratio
\[
 W_i/(V\sqrt{D_i^*D_{i+1}^*})
   =(x,x^{1/2}, x^{1/2}, x^{3/8})_i
\]
where the middle bulk for P₂ comes from VU/U and V²/V, both V after removing the common factor. The nonadjacent errors (i,j,k) for multiplier i, tested component j and source k are
\[
 (0,0,2;G),\ (1,1,3;G),\ (2,2,4;G),
 \ (1,2,0;B),\ (2,3,1;B),\ (3,4,2;B).
\]
In each case Wᵢ times the last coefficient divided by √(Dⱼ*Dₖ*) is ≤C U⁻ᵃ x^{3/8}, by substitution. Self errors have ratios ≤C UB for the M equation and ≤C VG $x^{-1/4}$ for the L equation. Angular errors from λ use B in place of 1/V. In the order displayed the six exponents on x after removing U⁻ᵃ are 1, 1/2, 3/8, 1/2, 1, 7/8. Thus at fixed bounded connection and Gauss constants each ratio tends uniformly to zero in the far region x→0. On x≥c>0 terms carrying G or B are small for large R. The angular commutator with the **constant** part of r²K_γ is only lower order on its source component. For this term use Young with an arbitrarily small fraction of the tested bulk and a fixed multiple of the bulk one order lower. This works also for the entire bounded Gauss factor (the differentiated source has at most m−1 derivatives). Sum all four pairs at each order, then sum with successively smaller positive coefficients on higher orders to absorb the lower terms. Choose R after fixing those coefficients. In the base bootstrap the bound on that factor is independent of the truncation. It follows that Z₆≤C times the square root of the initial cost. The conclusion follows first for any upper pair of edges by the divergence identity, then for their suprema. All edges carry nonnegative flux.

**PROVED.** The connection estimates closing the bootstrap are given here to detail the coupled transport. Write the norm ratios of h,η, k,η̄,ω,ℓ as in §1. The L equations for h,η have integrating factors r²,r, respectively. In the incoming equations integrate from U=V downwards. The direct curvature terms after division by the desired weights are bounded by C Zₘ. Indeed the outgoing integrals use
\[
 \int_U^V v^2\|P_0\|dv≤ C\sqrt V U^{-δ/2} Z_m,
 \qquad \int_U^V v\|P_1\|dv≤ C U^{-a} Z_m.
\]
Incoming integrals of P₄, P₃, P₂ use respectively the inverse square roots of the weights V² times (u^{2+δ},Vu^{1+δ},V²u^δ) in L²([U,V],du). They are ≤C times B,G,G. Here and below the dummy variable u in these positive integrals denotes the running absolute label. The initial terms divided by the weights are O($R^{a-q}$). Commuting the transport equations costs the same products as above, including for the sphere measure. For the incoming equations, multiplying a flat coefficient by ℓ costs at most VB. In particular ℓ/r² in the equation of k is retained.

**PROVED.** For precision multiply all ratios additionally by exp(J x^{1/4}), J>0, for this transport estimate only. Along either integration direction the ratio of the final to the initial exponential is at most one. The following list gives the linear sources and their normalized integral kernels, up to constants, with the exponential ratio omitted. Write y=U/v on an outgoing integral and y=u/V on an incoming integral, x≤y≤1. Each listed expression is integrated against dy.
 
| target from source | kernel bound |
|---|---|
| h from ω/r | √x y⁻³ᐟ² |
| η from η̄/r, ℓ from ω | y⁻¹ᐟ² |
| k from k/r or ℓ/r² | xᵃ y⁻ᵃ |
| η̄ from η/r | x^{δ/2} y⁻ᵃ |
| η̄ from η̄/r | x^{δ/2} y^{−δ/2} |

**PROVED.** These have bounded integrals. The last four incoming or torsion kernels, including y⁻¹ᐟ², have uniformly small integrals with the exponential ratio for J large by integrability of y⁻ᵃ and a split at y=x+ε. The first need only be bounded, since ω has no linear connection source. Each quadratic error costs O(R⁻ᵃ) times the supremal weighted ratios in the base bootstrap. For example B² integrated in Mω or Mη̄ costs
\[
 G^{-1}\int_U^V V^{-2}u^{-2a}du≤C U^{-a}\sqrt{x}.
\]
In Mk use B², in Lh use G², in Lη use GB (integrate vGB and divide by U⁻ᵃ), and in Lℓ use G times VB for commutators. The cruder O(B) coefficient on M derivatives also covers changes of normalized measure. Smooth lapse products obey the same bounds by the chain rule. Choose J first and R next. Substituting the ω bound into h and absorbing gives
\[
 X_6≤C(R^{a-q}+ Z_6).
\]
This improves the assumed bounds for large R, hence proves them on every finite triangle by continuity.

## 4. All orders on the same leaves

**PROVED.** Fix the radius R of the order-six estimate. For any higher m the base bootstrap with constants depending on m first gives the estimates on U≥Rₘ for a possibly larger radius, since all initial norms have the required decay. This does **not** suffice by itself. Induct on m on the original region. Consider the strip R≤U≤Rₘ, x≤c, with c small. Its past edges are the outgoing leaf U=Rₘ in the already estimated region and a compact piece V=U/c. The latter is spacelike (the derivative of V−U/c is positive on both normals) with finite smooth data and finite flux. The same integral inequalities use the first intersection with either past edge. Initial contributions to all supremal ratios are finite: for outgoing h,η the initial homogeneous decays are r⁻²,r⁻¹, for ℓ constant, and for incoming k,η̄,ω the required bounds become weaker as U decreases at fixed V.

**PROVED.** Here are details to avoid an all-orders smallness assumption. Denote finite edge and lower-order costs by C₀, allowed to depend on c. Coefficients C₁ below depend only on m, R, Rₘ and the **already bounded** lower orders on the full region, independently of c. In each differentiated transport product either only lower derivatives occur, or one factor carries all m. The latter estimates of §3 yield
\[
 X_m≤ C_0+C_1 Z_m
\]
on this strip after c is small enough. Indeed linear kernels other than h from ω have integrals tending uniformly to zero on x≤y≤c, while the h kernel stays bounded. Quadratic transport errors gain a positive power of c there: B² in the good incoming equations gains √x, B² in Mk integrates against at most C y⁻ᵃ, G² in Lh gains √x times a possible logarithm, and GB in Lη and in Lℓ after scaling gains √c. Products differentiating λ on a curvature right side require care. The term with all m derivatives on λ is bounded by C VB Xₘ times the undifferentiated curvature. On the strip this coefficient need not be small, but
\[
 \|D^m ℓ\|_2≤C V\|(η,η̄)\|_{H^{m-1}}
\]
by the exact gradient identity. Thus those terms are lower-order costs, including in the transport estimates.

**PROVED.** In the differentiated curvature equations the terms with a top connection factor multiply lower curvature. Their integrated cost is bounded by the ratios of §3 times C₁XₘZₘ, using the known lower bulk. For the Gauss commutator the top coefficient costs C₁(1+Xₘ+Zₘ)+C₀ as follows. Apply the same P₂ transport with integrating factor r³ from the compact edge, with the lower connection bounds. Its initial contribution can depend on c but is independent of the truncation. In Gauss itself only m−1 derivatives of χ,χ̄ occur. Angular commutator ratios gain a power of c as well. Terms differentiating λ in the principal system involve at most m−1 derivatives of η,η̄ and at most m derivatives of curvature with the B coefficient. Consequently
\[
 Z_m^2≤C_0(1+Z_m)+C_1 c^{1/4}(X_m+Z_m) Z_m .
\]
In the self error on L, VG $x^{-1/4}$=U⁻ᵃx¹ᐟ⁴. This explains the smallest power used here. Substitute the transport bound and absorb. The remaining compact part of the strip is smooth. Induction proves all the bounds on the **same** exterior.

## 5. Differentiation in the radial parameter

**PROVED.** We record the extra radial estimates needed when changing cuts. Let N=VL. With arbitrarily many angular derivatives the following bounds hold, also after any fixed number of N derivatives:
\[
 (P_0,P_1,P_2)=O(G/V),\quad P_3=O(B/V),\quad P_4=O(B/U).
\]
The connection groups and ℓ retain their previous bounds under N. Constants may depend on both orders.

**PROVED.** First use the M equation for P₀. The coefficient O(1/V) integrates over length ≤V, and P₁,P₂ cost G after incoming integration by §3, with an extra 1/V here. The P₀ initial value is O($V^{-2-q}$). This gives G/V. Successive L equations for P₁,...,P₄ have integrating factors r⁴,r³,r²,r, with integrable perturbation G (including the commutator). They give the displayed weights: for P₁ and P₂ integrate v⁴ or v³ times G/v², for P₃ integrate v² times G/v², and for P₄ integrate v times B/v². The initial terms fit by q>a. In these estimates the angular order can be increased before applying an equation.

**PROVED.** For induction, use the projected derivatives in the indicated order. Acting with one additional N in the L equations immediately gives the next estimates for h,η,ℓ and P₁ through P₄, from the previous radial orders, since each right side times V fits the target. In particular V d P₂ in the last curvature equation is bounded by B/U. Commuting N across angular derivatives costs only Vh and its D derivatives as in §3. To recover k,η̄,ω and P₀ commute N repeatedly through their M equations. We give details of this commutator. On scalars [M,L] is tangential since M and L differentiate u,v as coordinate fields. Its physical norm is O(B) by the tangential parts of the frame Ricci formulas. On screen tensors there is also an algebraic rotation per slot of size O(|P₂|+B²): the projected curvature is the ambient mixed normal curvature on screen indices plus products of the normal parts of the two screen derivatives along the normals. Those parts contain only the torsions. Since MV=0, the commutator with N therefore costs
\[
 C B |DT|+ C V(G/V+B^2)|T|.
\]
The same coefficient bounds hold after fewer N derivatives by the induction hypothesis, using the frame formulas and the chain rule. They are O(1/V) on T and on its lower radial derivatives with one extra angular derivative. For instance V B²≤C/V. No top radial order is needed in the commutator.

**PROVED.** The resulting M equations for the new radial order close in the order k,η̄,ω,P₀. For k the top k coefficient is O(1/V) and the forcing is O(B/U+B/V), integrable to O(B). For η̄,ω the forcing is O(B/V+B²+G/V), integrating to O(G) since a<1 and 2a>1. For P₀ it is O(G/V²), integrating to O(G/V). In each case self terms O(1/V) are handled by Gronwall and derivatives of r carry their comparison scale. In the η̄ and ω equations the bound B/V integrates to O(V⁻¹⁻ᵃ)≤O(G). Initial values of any fixed derivative order follow by the scaled jet argument of §1. This proves the induction. The statements with angular derivatives use the same estimates after commuting D, as the coefficient bounds hold in all sphere norms.

## 6. Affine cuts and launch derivatives

**PROVED.** Fix U>R. In the angular labels transported from the initial sphere, r⁻²γ converges smoothly to a positive metric. In detail its V derivative is given by contracting the rescaled metric with h. The uniform bounds and integrability of h give two-sided comparison. The first angular derivatives of the Christoffel-free metric components can be estimated by first bounding the variation of the angular Christoffel symbols, which is the sum of contractions of ∇h with the rescaled metric and its inverse. This is O(G) in fixed coordinates since r∇h=O(G). Inductively coordinate derivatives of order j of the Christoffel variation are O(G) once the Christoffels through order j−1 and the metric through j are bounded. Integrate, then recover the next metric derivatives by metric compatibility. This works on a finite atlas. Thus all positive log-radial derivatives of r⁻²γ with all angular derivatives are O(VG) by §5. Similarly λ tends to a positive smooth angular limit, by L logλ=−ω, and its positive log-radial derivatives decay as O(VG).

**PROVED.** The affine parameter with tangent e₄/λ has ds/dV=λ/2 and s(U)=1, since ∇₄e₄=−2ωe₄. Hence s/V converges smoothly in angles to λ∞/2, with every positive log-radial derivative tending to zero by the derivative identity. Conversely the angular derivatives of log V at fixed s are bounded to all orders by implicit differentiation of log s, since ∂log s/∂log V→1. The cut metric gains no terms involving the radial derivative of the cut because the cone generator is null and orthogonal to its tangents. Therefore s⁻²γ tends smoothly to λ∞⁻² times the above limiting metric, and trχ/λ=2/s+o(1/s) uniformly. Embedding and outgoing orientation come from the exterior foliation.

**PROVED.** The limiting angular metric is close to the round one in a fixed finite norm, e.g. H⁴, for R large by the base estimates, the initial sphere bounds and the preceding integration. All these limit maps are continuous in the smooth topology on the chosen patch. For a convergent sequence the initial constants at each order are uniformly bounded, the choices Rₘ can be common, and the finite portions of the strip arguments have uniform constants by compact smooth dependence of the optical coordinates. Thus convergence to the limits is uniform at every fixed order along that sequence. If conformal coordinates are required, apply the local implicit function theorem at the round metric to (Y,f)↦exp(2f)(exp Y)*γround, with exp Y the pointwise round exponential and Y orthogonal to the conformal Killing fields. The linearization is Lie derivative plus 2fγround. Its trace-free part is elliptic on Y and has zero cokernel since a trace-free divergence-free symmetric two-tensor on the round sphere vanishes (integrate the curvature identity for div in Shen (2.15)). Hence it is invertible with the indicated kernel removed, in H⁵×H⁴ to H⁴ by elliptic regularity. The map is smooth here since the target metric being pulled back is fixed. Higher continuity and smoothness follow also from the conformal map equation: the diffeomorphism from the limiting metric to the round sphere is harmonic in two dimensions, so the scalar principal operator is the limiting Laplacian acting on each ambient component, with right side minus the squared differential times the map. Iterated elliptic estimates give convergence in every norm. Invert the diffeomorphism to relabel the original launch. This relabelling need not vary differentiably with the data.

**PROVED.** Take the future transverse null vector initially normal to the launching cut with pairing −1 and transport it parallel. Both the outgoing tangent and a parallel null frame stay bounded relative to the adapted frame. Indeed along e₄ the boost and null rotation coefficients are O(|ω|+|η̄|), integrable, while the screen rotation is skew. An angular variation of the generators at fixed s is a screen vector of size O(V) plus an outgoing component O(V) by the implicit derivative bound. Its screen norm is comparable to s times the angular norm for large s. This gives the tilt bound of 86. Commuting angular differentiation of the transported transverse vector with affine propagation costs R(Lout,Cξ)X₋. In a bounded parallel frame this is O(V) times the components P₀,P₁,P₂. Indeed the adapted-frame slots include one outgoing and one screen in the first pair; with the other pair incoming and screen the component is middle curvature, with incoming and outgoing it is β, and with two screen slots it is also β by the vacuum trace identities. With outgoing and screen it is α. Thus no P₃ occurs. The bound O(G) is integrable, giving the uniform angular derivative bound of 86 as well.

**PROVED.** Initial normal choices and finite experiments vary continuously by the finite stability in 77. Strict small initial inequalities on finitely many seminorms with integer outer cutoffs suffice for the base bootstrap and exterior theorem. Their open patches cover all data, using the same sufficiently large integer radii on finitely many ends, and launching strictly inside the exterior region. This establishes E and the additional launch bounds, subject to the inputs above.

## 7. Positive inward time and the first observation window

**PROVED under the same inputs.** For the selected cone U=U₀>R there is a number τ>0 such that all late launches have A>τ. On this initial inward interval the full curvature integral and w,p of [80.4](ROUND8_ACTION.md) are O(1/s), and the absolute longitudinal integral is O(1/s²) or smaller. In particular every truncated limiting cut of 99 at budget T is ≥min(τ,T). This excludes its zero branch for these choices.

**PROVED.** Use the strip (R+U₀)/2≤U≤U₀. There λ is bounded above and below, all nonrotational frame coefficients are O(1/V) by the Ricci formulas and §§3–4, and at launch V is uniformly comparable to s. For a future null geodesic the sum E of its two normal coefficients controls the screen norm by nullness. Differentiating its pairings with the normals gives |E'|≤CE²/V. Both optical coordinate speeds are bounded by CE, with U nonincreasing and V nondecreasing. The initial E is uniformly bounded by §6. Choose τ strictly small enough that on [0,2τ] the changes of U are below half the strip width and E stays bounded for late launches. Continuation follows since each individual ray stays in a compact regular coordinate region with bounded velocity for that launch. The same pairing argument and the screen transport equation, with skew screen rotation removed, bound the transported frame and show the transported outgoing vector differs in components by O(1/s) from a bounded multiple of the adapted outgoing vector.

**PROVED.** By §5 the full curvature is O(1/s), and components with at least one outgoing slot are O(1/s²), since only P₄ can be as large as order 1/s and it has no outgoing slot. Thus Q=R(Lout,X,X,Lout) is O(1/s²) even allowing the frame error. Integration proves the claims. For large R the initial E, lapse bounds and launch frame comparison can be taken uniform as U₀ increases by the integrability estimates in §6. One can therefore arrange any prescribed finite initial budget by choosing the sphere sufficiently far out and then taking late enough launches. This changes the cone and does not prove W for any one choice.
