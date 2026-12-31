# 56.0 A four-dimensional vacuum development with true spikes and no global Killing field

**PROVED under cited inputs.** There is an infinite-dimensional family of smooth vacuum Cauchy data on $T^3$, $\Lambda=0$, whose maximal globally hyperbolic developments have no nonzero global Killing vector and are continuously past-inextendible, with the convention of 54. The collapse end contains a region with a nondegenerate true Gowdy spike and a separate region breaking every global continuous symmetry. Local symmetries on an open subset are intentional. This is an all-members assertion for constructed data. It gives no unrestricted open set or conclusion at the expanding end.

## 56.1 A spike with two isometric Kasner collars

**CITED, opened.** Use [Rendall, Fuchsian analysis of singularities in Gowdy spacetimes beyond analyticity](https://arxiv.org/pdf/gr-qc/0004044), Definition 1, Theorem 4.1, (5)–(12) and its proof using the first order variables (7). Use [Ringström](https://annals.math.princeton.edu/wp-content/uploads/annals-v170-n3-p04-p.pdf), equations (1)–(7), (15)–(16) and Definition 3 as in [54](ROUND5_GOWDY.md). In Rendall notation $A=-Z,B=X$ give the low-velocity Gowdy pair. Use $k=1/2$, $\varphi=0$, $X_0=q$, $\psi=-q$, with $q$ smooth periodic odd, positive on $(0,\pi)$, with simple zeros at $0,\pi$ and identically one on a closed interval about $\pi/2$ of positive width. Such functions follow by interpolating $\sin\theta$ and one on the positive interval with a cutoff supported in $(0,\pi)$ and reflecting. Only $|\theta|<3\pi/4$ will be used. With $\tau=-\log t$ this gives
\[
 A=\tau/2+O(t^\epsilon),\qquad B=q-tq+o(t).
\]
The estimates hold with any fixed number of angular derivatives on compact subintervals by regularity of the reduced variables. Time derivatives $\partial_\tau A=1/2+O(t^\epsilon)$ and $\partial_\tau B=O(t)$ follow from boundedness in (7). Local powers $\epsilon>0$ can be decreased over finite covers. Parity and periodicity follow from uniqueness. In particular $A$ is even and $B$ odd.

Invert by $P_1=A+\log(B^2+e^{-2A})$, $Q_1=B/(B^2+e^{-2A})$. On either constant plateau we claim $P_1=\tau/2,Q_1=\pm1$ exactly on smaller intervals at late $\tau$. Initially $P_1-\tau/2=O(t^\epsilon)$, $Q_1\mp1=o(t)$ with all spatial derivatives, by cancellation of the linear term in the quotient. The time derivative bounds for $P_1-\tau/2,Q_1$ are $O(t^\epsilon),O(t)$ respectively, reducing $\epsilon$ below one. Put $D=\partial_\tau$. The wave equation reads
\[
 D(e^{2P_1} D Q_1)=t^2\partial_\theta(e^{2P_1}\partial_\theta Q_1).
\]
If $Q_1\mp1=O(t^m)$ in every spatial order, the right side is $O(t^{1+m})$ in those orders. The flux has a smooth limit by integration. This limit vanishes since a nonzero value would imply a nonzero limit of $(Q_1\mp1)/t$ by integrating $DQ_1$, as $t e^{2P_1}\to1$. Hence $DQ_1,Q_1\mp1=O(t^{m+2})$. Iterating from $m=1$ gives all powers. Then
\[
 D^2 P_1=t^2\partial_\theta^2P_1+e^{2P_1}((DQ_1)^2-t^2(\partial_\theta Q_1)^2)
\]
improves the decay order of $P_1-\tau/2$ by two at each step by integrating twice with its vanishing asymptotic differences. To obtain equality, form the difference of the four variables of 54.2 from $(1/2,0,0,0)$. Their system has a symmetric principal matrix with speed $t$ and a bounded Lipschitz source on the ranges in question. Integrate the squared norm from large $\tau=S$ back to $\tau_0$ on intervals shrinking inward at speed $e^{-\tau}$ in this backward direction. Integration by parts gives nonpositive moving-side contributions since the extreme speeds are $\pm e^{-\tau}$, hence the final integral is bounded by $e^{C(S-\tau_0)}$ times the initial one. The latter is smaller than every exponential $e^{-NS}$ up to constants. Since total shrinkage per side is at most $e^{-\tau_0}$, sending $S\to\infty$ proves equality on fixed smaller plateaux for all late $\tau_0$. The constants of integration are fixed by the limits.

Apply the Gowdy-to-Ernst transformation to $(P_1,Q_1)$, giving $P=\tau-P_1$ and interchanging the weighted time and angular derivatives of $Q_1$ as in 54.2. The potential $Q$ exists on this angular interval by the divergence equation. It is even since its angular derivative is odd. Likewise $\lambda$ from the constraints is even. On both smaller plateaux $P=\tau/2$, $Q$ is the same constant, and $\lambda=\tau/4+$ the same constant. Choose the two additive constants to set these offsets to zero. At zero the calculation with $U=e^A B$ in 54.2 gives limiting velocity $3/2$, with $q'(0)\ne0$. At every other used label the velocity is $1/2$. Indeed $B$ stays away from zero locally there, $P_1-A$ has a smooth spatial limit and the weighted derivatives of $Q_1$ tend to zero. For the time derivative this follows from $DQ_1=O(t)$ by inversion, and for the angular derivative from $t e^{P_1}=O(\sqrt t)$. All estimates hold after scaled spatial differentiations and then by the system of 54.2 for higher time derivatives. On the spike scale $|\theta|\le Ct$, $U=O(\sqrt t)$ and the proof of 54.2 applies directly to these seed estimates. Thus the actual neighborhoods in 54.3 occur on both kinds of causal approaches.


## 56.2 Exact joining and the global endpoint argument

Use the spatial circle $\theta$ of period $2\pi$. Retain the spike on $|\theta|<\pi/2+\epsilon_0$, with $\epsilon_0$ small enough that the two cuts and adjacent strips of width $3\epsilon_0$ are in the plateau interiors. In these strips the metric is
\[
 t^{-3/8}(-dt^2+d\theta^2)+t^{1/2}dx^2+t^{3/2}dy^2 .
\]
Use the time label $T=(16/13)t^{13/16}$ throughout the retained piece. On the strips this is precisely Gaussian Kasner with
\[
  (p_1,p_2,p_3)=(-3,4,12)/13,\qquad d_i=(13/16)^{2p_i}.
\]
Apply [53](ROUND5_LOCAL.md) and [its locality and symmetry argument](ROUND5_LOCALITY.md) in spatial coordinates $(\theta,x,y)$ with these $d_i,p_i$. Choose the nonzero bump in the interior of the complementary arc, supported where $|\theta|>\pi/2+3\epsilon_0$. Take the FL region $|\theta|>\pi/2-\epsilon_0$. By 53.4 both collars agree exactly on the overlaps for $0<T<T_*$ after decreasing $T_*$. Thus on the ordinary product $(0,T_*)\times T^3$ these formulas give a smooth vacuum metric. They agree on open sets, so no distributional junction and no new constraint solve are involved. The bump is freely variable. On the FL slab the proof of 53.5 kills every global Killing field. A Killing field on a connected enlargement must therefore vanish too.

$T$ is temporal, with compact spatial levels and bounded coordinate speeds on each compact time strip. Every inextendible causal curve therefore crosses every slice once, since an internal limiting time gives a spatial limit and a continuation. Toward $T=0$ the absolute angular speed in the spike region is bounded by $dt/dT$ using the base metric. In the FL region it is at most $C T^{-p_1}$ since $h^{11}\le C T^{-2p_1}$ by the normalized inverse bound. Both bounds are integrable down to zero. Thus any past timelike exit has a limiting angular label. If it is in the spike piece, the curve eventually lies there and satisfies $|\theta-\theta_*|\le t$ on that tail. Use 54.3. If it is in the FL piece, it has a tail with a fixed angular margin there. Use 53.1, part 1. The neighborhoods used in both arguments fit the available patches since their angular sizes vanish. In either case [49](ROUND4_TIDAL.md) excludes the exit.

Take the induced smooth vacuum Cauchy data at $T=T_*/2$. By smooth Cauchy maximality the product embeds in their maximal globally hyperbolic development. It exhausts the chronological past of this slice there. Otherwise a past-directed timelike path from the slice to a missed point first exits the product, impossible by the preceding argument. A past exit from the maximal development would eventually be below this Cauchy slice and thus give the same contradiction. Indeed extend the exiting arc oppositely within the development to an inextendible timelike curve and use the Cauchy property. This proves the one-sided assertion for spacelike data.

**CITED, opened.** Smooth Cauchy maximality is used in the form of Ringström, *The Cauchy Problem in General Relativity*, Theorem 16.6, as in 45.4. Vacuum is obtained by setting scalar data and potential to zero and using uniqueness.

**HEURISTIC scope.** A single smooth asymptotic exponent field in the given coordinates would miss the spike. The junction needs an exactly homogeneous overlap. Neither generic persistence of the junction nor stability under arbitrary perturbations of the smooth Cauchy data has been established. No priority claim.
