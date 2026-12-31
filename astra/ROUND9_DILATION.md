# 94.0 An exact vacuum perturbation and the uniform gap it forces

**PROVED under stated inputs.** Fix any test anchor of [78](ROUND8_CERTIFICATE.md) and [87](ROUND8_LINEAR.md) on either full space of 77. Write $\tau_d$ for its observer lifetime and
\[
         C_d(R)=\sup_{\mathcal G:\ \max h_\gamma<R} k_d(\mathcal G)
\]
for the least uniform tolerance, allowing infinity. Use total lengths of whole paths in the budget and the simultaneous tolerance of [89](ROUND9_GAIN.md). The supremum includes all finite networks with all comparisons intended in 87, augmented as in 89. Augmentation cannot hide infeasibility and any finite rows can be included.

For each datum and for $c>0$ sufficiently close to one there is a smooth **actual vacuum constraint perturbation** $d_c$ preserving the specified anchor under the natural homothety, including for anchors reached after arbitrarily many prescribed links. Every network with its original endpoints has
\[
 \tau_{d_c}=c\tau_d,\qquad
 k_{d_c}(\mathcal G)=k_d(\mathcal G)/c,\qquad
 C_{d_c}(R)=c^{-1} C_d(R/c).                                  \tag{94.1}
\]
In particular a network at exact tolerance $K>0$, or even a nonattained supremum $C_d(L)=K$, can be driven to a strict violation by an arbitrarily small constraint perturbation. For $c=1-t$ the gain is $t k_d$ plus the **nonnegative** remainder $t^2 k_d/(1-t)$. There is no loss of the regular domain and the budget improves. If $C_d(L)<K$, the exact obstruction to crossing by this family is the bound $C_d(L/c)\le cK$ for all allowed contractions.

## 94.1 Construction

Work first in the original spacetime with metric multiplied by $c^2$. This preserves the vacuum equations, causal relations and maximality by inverse scaling. The connection is unchanged. To retain the anchor at the same point $p$ with frame $P/c$, undo the fixed final Lorentz change and run the chain of geodesic links backwards from this prescribed final framed point. Each reversed link uses the negative of the original component vector in the continuing frame, since the velocity of a geodesic is parallel. Undo any fixed intermediate changes in reverse order. Finite regular ODE persistence gives a smooth initial framed point near the original one, equal to it at $c=1$. Its initial time vector before any frame changes is to be the future normal of the new slice and the three spatial vectors are close to the original corresponding orthonormal basis.

Change the marked embedding of the original Cauchy slice on a compact patch so the distinguished starting label maps to this point and the coordinate tangents there are exactly the new spatial vectors times the same upper triangular Gram–Schmidt coefficients as at $c=1$. The chosen initial frame thus agrees after Gram–Schmidt. In a small smooth spacetime chart add the required position and first derivative changes by an affine function times a cutoff equal to one near the label. For $c$ near one this is a spacelike embedding by compact support and $C^1$ closeness. It is Cauchy. In a thin product neighborhood on the compact patch the deformed slice is a small graph over the old one along timelike lines by the inverse function theorem. Choose a slightly larger compact patch with the graph zero on its outer collar. A future causal curve crosses this graph locally only from below to above by spacelikeness. The graph separates the two sides globally, as follows by moving the old slice to the graph along the product lines by a diffeomorphism supported in the compact tube (shift time by the graph function times a cutoff). An inextendible curve starts and ends on opposite sides since it crosses the old Cauchy slice and leaves every compact tube in both directions by strong causality. Thus it crosses exactly once. The MGHD is unchanged after this change of Cauchy surface by 82.3.

For asymptotically flat ends precompose the parametrization away from this compact patch with a smooth radial diffeomorphism equal to $x\mapsto x/c$ sufficiently far out. Interpolate with identity by a fixed radial cutoff, retaining positive radial derivative for $c$ near one. The far metric and second form in the original labels are then $h(x/c)$ and $c^{-1}k(x/c)$ because the unparametrized forms scale by $c^2,c$. This is a smooth curve in the topology of 77. Each parameter derivative uses combinations of spatial derivatives paired with the compensating powers of $x$. The little-oh estimates hold uniformly in a compact interval of scales near one, and on compacta ordinary smooth dependence applies. Thus all finite seminorms converge. Closed slices need no end correction.

The initial data induced this way are $d_c$. The chain reconstructs exactly the prescribed final anchor, with no need for a uniform existence time at infinity. On any original path its new transported frame is $P_\gamma/c$. All lengths and integrated velocity components multiply by $c$. Relative frame matrices do not change. A feasible assignment transforms by $z\mapsto c z$, $w\mapsto w$, $k\mapsto k/c$. The transformation is reversible, proving (94.1). In particular for $C_d(L)=K$, choose a finite old network with $k>cK$. Its total lengths after contraction remain strictly in budget, and (87.2) follows from 87.6. This uses the exact nonlinear gain rather than a growing infinitesimal derivative.

## 94.2 A quantitative consequence for any proposed open counterexample

Suppose a fixed test $K,L$ fails throughout a nonempty open set $O$ in the anchor domain. Thus $\tau_d\le L/100$ and $C_d(L)\le K$ there. At **each** $d\in O$ there exists $\eta>0$ with
\[
     \tau_d\le(1-\eta)L/100,\qquad
     C_d((1+\eta)L)\le (1-\eta)K .                              \tag{94.2}
\]
Indeed small contractions $c<1$ and expansions $c'>1$ remain in $O$. Use (94.1) with the contraction on costs and the expansion on lifetimes, taking $\eta$ below $1-c,c^{-1}-1,1-1/c'$. A common positive $\eta$ works on a smaller nonempty open set. For each $\eta=1/j$, $j\ge2$, the inequalities define a relatively closed test by persistence of survival and the finite violation proof in 87.6. That proof also works for real constants here by the same compact bounds, or by using bounds $1+2K(1+\eta)L$ on primal variables. These closed sets cover $O$. Apply Baire in $O$.

Conversely (94.2) throughout a nonempty open implies failure of this S2 test there by monotonicity. Thus for the fixed observer the obstruction is exactly a **uniform interior margin** in both the time and the enlarged length budget on some open set. Endpoint equality, vanishing slack and a network just outside the original length budget cannot alone support failure. On such an open the second-order barrier in 89.4 is tested at genuinely positive slack, since $f\le(1-\eta)K\|D_t(y)\|_1$ in the notation of 89.2.

**HEURISTIC failed route.** Homothety is effective at saturation, including nonattainment. It does not give instability in the interior of (94.2). Iterating a contraction does not keep the data in a prescribed small open. The perturbation also preserves the existence of some extension whenever one was present. Destroying one observer test at a boundary datum must be distinguished from proving inextendibility.
