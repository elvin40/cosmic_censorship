# 114.0 A four-dimensional vacuum jet controls the ten small adjoint directions

**PROVED under stated inputs.** Use any smooth vacuum spacetime of [77](ROUND8_SETUP.md). At a point $p$ of a smooth Cauchy slice assume $k(p)=0$. Use $k=\frac12\mathcal L_n g$ on tangent slots with $n$ the future unit normal. The slice can also be a local disk for this statement. Take spatial normal coordinates and scale the ball of radius $4\rho$ to radius four. On it write $d_\rho=(g(\rho X),\rho k(\rho X))$. Put $P_\rho=D\Phi_{d_\rho}$ in the conventions of 77. Use $E=H^2\times H^1$ (metric first) and $F=L^2$ for **supported** fields and four constraint components on $V=B_3$, extended by zero. Let $T_0=\ker(P_0:E\to F)$ at the flat data. Write
\[
 d_\rho=d_0+\rho^2 d_2+\rho^3 d_3+O(\rho^4),\qquad
 P_\rho=P_0+\rho^2 P_2+\rho^3 P_3+O(\rho^4).
\]
Use Taylor in smooth coefficients, hence also operator norm. Take the ten flat Killing initial data $Z=(N,2Y)$, with $N$ affine and $Y$ a spatial translation plus an infinitesimal rotation. Use constant basis elements $Z_a$ for the four translations and homogeneous linear ones $Z_b$ for the six Lorentz generators. Pair against coordinate measure.

1. The four functionals $\langle Z_a,P_2\cdot\rangle$ vanish on $T_0$.
2. The ten functionals on $T_0$
\[
    \langle Z_a,P_3\cdot\rangle,\qquad \langle Z_b,P_2\cdot\rangle        \tag{114.1}
\]
are independent provided the map
\[
 (v,B)\longmapsto\nabla_v W+B\cdot W
       \quad\text{from } T_pM\oplus\mathfrak{so}(1,3)
       \text{ to the Weyl tensors at }p                          \tag{114.2}
\]
is injective. Here $W$ is spacetime Weyl and $B$ acts on each covariant slot with a plus sign. Both spaces have real dimension ten. No assumption about symmetry on a neighborhood occurs.

## 114.1 What the adjoint differentiates

Use the momentum density $\pi^{ij}=\sqrt{\det g}(k^{ij}-\tau g^{ij})$, $\tau=\operatorname{tr}k$, as second variable, a smooth invertible algebraic change. Pair the constraints in these variables as
\[
 {\cal H}_{N,Y}=\int\left(N[\sqrt{\det g}\,R-
      (|\pi|_g^2-(\operatorname{tr}_g\pi)^2/2)/\sqrt{\det g}]
                        -\pi^{ij}(\mathcal L_Yg)_{ij}\right)dX .
\]
This is the densitized pairing up to a divergence by integrating momentum by parts. Only interior variational derivatives are used. Its first differential at flatness vanishes for the indicated $N,Y$ by integration by parts. The coefficients at orders two and three of its differential at $d_\rho$ on a flat kernel vector are exactly the pairings with $P_2,P_3$ in (114.1) or part 1. Indeed the background constraints vanish. Changes in density multiply $P_0$ on the test vector, hence give zero. Changes of input variables at the test slot add pairings of $Z$ with $P_0$ applied to a supported field, again zero. There are no terms of order one.

Turn the differential into the pair of fields $(-\delta_\pi{\cal H},\delta_g{\cal H})$ in metric and momentum variables. To first order in deviations from flat data these are the normal and tangential deformation of the induced data for displacement $Nn+Y$. For clarity the first field is exactly $2Nk+\mathcal L_Yg$. The shift term in the second is $\mathcal L_Y\pi$ by integration by parts for a tensor density. In the lapse term the part quadratic in $\pi$ contributes only quadratic errors. By differentiating scalar curvature as in [109.1](ROUND11_CHARGE.md), the remaining derivative is
\[
 \sqrt{\det g}\,[\nabla^i\nabla^jN-g^{ij}\Delta N
                       -N\operatorname{Ric}^{ij}+Ng^{ij}R/2].
\]

Returning to the $k$ variable gives
\[
 \mathcal L_Y k+\nabla^2N-N\operatorname{Ric}_g+O(\rho^4)
\]
in every fixed smooth order on the ball. Indeed the zero-order deformation at flatness vanishes, products of order-two terms are order four, $R=O(\rho^4)$ by the Hamiltonian constraint, and the inverse flat trace reversal cancels the Laplacian term. These are exactly the indicated geometric variations to this order. In Gaussian time $t$ the Christoffels $\Gamma^t_{ij}=k_{ij}$, $\Gamma^i_{tj}=k^i_j$ give $\partial_t k_{ij}=-\operatorname{Ric}_{g,ij}-\tau k_{ij}+2k_i{}^a k_{aj}$ from the spatial vacuum equations. On the graph $t=sN$ the normal changes by tangential gradient $s\nabla N$ relative to the Gaussian normal evaluated there. Thus differentiating the second form adds $\nabla^2N$ to $N\partial_t k$. Tangential displacement gives the Lie derivative. Here $t$ and displacements are in the scaled spacetime. All assertions are local near $t=0$.

## 114.2 Detecting the curvature jet

At flatness a pair of variational fields in metric and momentum components $(U,\Pi)$ represents the covector
\[
             (h,\delta\pi)\mapsto\int(\Pi:h-U:\delta\pi).
\]
If this annihilates the supported kernel it is in the transpose range of the flat linearization. Indeed the latter has closed range by the compatible inverse of [96.1](ROUND10_LOCAL.md) at $s=0$ as in [110.1](ROUND11_NONLOCAL.md). Factor the covector through that inverse on the range and extend orthogonally to $F$. In particular $U$ is a symmetrized gradient and the second-form variation $Q=\Pi-I\operatorname{tr}\Pi/2$ is a Hessian, both distributionally, by the flat formulas for divergence and scalar curvature. Such pairs have zero linearized spatial curvature and zero column curls of $Q$. Conversely for a symmetrized gradient and Hessian with smooth potentials these integrations by parts give annihilation.

For a translation the order-two variation has affine metric and constant second-form components by the degrees of $d_2$ (quadratic metric and linear second form). Any affine symmetric tensor is a symmetrized gradient by the polynomial formula of 109.4, and any constant one is a Hessian. This proves part 1.

Suppose there is a dependence in (114.1), and form the corresponding sum of translation order-three variations and Lorentz order-two variations. Its linearized spacetime curvature at zero vanishes. In fact the spatial slots are given by the spatial linearized curvature and the slots with one normal by column curls of $Q$, by differentiating Gauss and Codazzi at flat data. These identities follow directly from the Gaussian Christoffels above. The two-normal slots follow from $\operatorname{Ric}=0$ in the varying orthonormal frame. There are no other terms at those orders because the background curvature and deformation start at order two.

Now compute the same curvature change by moving the slice. At the center take the spatial triad by orthonormalizing the slice coordinate tangents. At the undisplaced center all connection coefficients of the scaled Gaussian coordinates vanish. The covariant variation of the tangents is $\partial_i Y+(\partial_i N)n$ and the normal varies by $\nabla N$. The tangent variation is skew on spatial pairs, so the orthonormalization adds no change. A translation thus gives no frame variation, and a homogeneous linear lapse and rotation give exactly the boost and rotation matrix $B$. The displacement for translations is the corresponding vector $v$ in the scaled frame. Consequently the translation order-three curvature coefficient is $\nabla_v W$ and the Lorentz order-two coefficient is $B\cdot W$, since orthonormal curvature scales by $\rho^2$ and its derivative by $\rho^3$. Their vanishing sum contradicts injectivity unless all coefficients vanish. This proves part 2.

**HEURISTIC limit.** This condition tests a jet of the actual evolution. No assertion of density of the test in the constrained topology is needed or made. Even nonzero determinants at every point need not be bounded away from zero on moving slices.
