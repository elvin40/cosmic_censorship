# 60.0 An obstruction in the unrestricted smooth vacuum space

**PROVED under cited inputs.** Work in $3+1$ vacuum, zero cosmological constant, with $k=\mathcal L_n h/2$ for future unit normal $n$. Use the relative smooth topology of all constrained data on $T^3$. Take periods $20,2\pi,2\pi$ for $\theta,x,y$. At the flat spatial metric take the eigenvalues of $k$ to be $(2,-1,2)$ respectively. These are nonflat Kasner data with exponents $(2,-1,2)/3$.

**Statement.** Arbitrarily close to these data there are smooth data with no global spacetime Killing field whose maximal globally hyperbolic developments (MGHDs) admit proper smooth Lorentzian extensions, even vacuum extensions, through the contracting end. The extension has a null hypersurface with closed generators. The examples themselves have scalar curvature invariant blow-up elsewhere at the same end. Time reversal makes the obstruction future-directed.

There are also backgrounds with no global Killing field with this obstruction to an all-members neighborhood. In fact the extendible perturbation works around **any** smooth vacuum datum equal to the stated constant pair for $|\theta|<6$. The perturbation is supported entirely in that slab. The assertion about absence of Killing fields and blow-up pertains to the explicit choices below.

**CITED, opened.** [Sbierski, On the Existence of a Maximal Cauchy Development](https://arxiv.org/pdf/1309.7591), Theorems 2.6 and 2.8, for local geometric existence and uniqueness and the embedding into the MGHD. Use local uniqueness on smaller open pieces of the Cauchy surface, by taking small domains of dependence with the open piece as Cauchy surface. [Ringström, Annals 2009](https://annals.math.princeton.edu/wp-content/uploads/annals-v170-n3-p04-p.pdf), (1)–(5), for the local vacuum equations. The patch will have symmetries. We impose no symmetry on the rest of the evolution.

## 60.1 Algebraic constraint surgery

In an arc use fibre coordinate $u$ and transverse coordinate $v$ given by $x,y$ or $y,x$ respectively. Take
\[
 h=d\theta^2+dv^2+(du+q(\theta,v)\,dv)^2,\qquad F=q_\theta .
\]
The dual orthonormal frame is $e_1=\partial_\theta,e_2=\partial_v-q\partial_u,e_3=\partial_u$. Take $k$ diagonal there with entries
\[
 (D-K,C-K,K),\qquad K=\pm\sqrt{CD-F^2/4}.
\]
For $u=x$ take $C=D=1$ and the negative sign. For $u=y$ take $C=1,D=4$ and the positive sign. At $q=0$ on an open set these give the original pair. Always take the twists small, supported strictly in the respective disjoint arcs.

Indeed $[e_1,e_2]=-F e_3$ is the only nonzero bracket up to sign. By Koszul $\nabla_i e_i=0$, $\nabla_1 e_2=-\nabla_2 e_1=-F e_3/2$, $\nabla_1 e_3=\nabla_3 e_1=F e_2/2$, $\nabla_2 e_3=\nabla_3 e_2=-F e_1/2$. Inserting these into $\langle R(e_i,e_j)e_j,e_i\rangle$ gives $-3F^2/4,F^2/4,F^2/4$ in planes $12,13,23$, since derivatives of $F$ fall on a perpendicular component. Thus $\mathrm{Scal}=-F^2/2$ and $(\mathrm{tr}k)^2-|k|^2=2(CD-K^2)=F^2/2$. The momentum components are derivatives along $e_i$ of the negative sum of the other two diagonal entries. Those sums are constant for $i=1,2$ and independent of $u$ for $i=3$.

Take $u=x$, $q=\epsilon\theta$ for $|\theta|<4$, cutting off smoothly before $|\theta|=5$. Here $b>0$ tends to zero, $\epsilon=4\sqrt b/(1+b)$, $b<1$. Thus these data converge smoothly to the original ones. Other twists used later have disjoint supports.

## 60.2 The full contracting patch

Set $B=(t^4+b)/(1+b)$ and $\omega=dx+\epsilon\theta\,dy$. On the local patch use
\[
 g=B(-dt^2+d\theta^2+dy^2)+\frac{t^2}{B}\omega^2 .
\]
For $\tau=-\log t$, $P=\log(t/B)$, $Q=\epsilon\theta$, $\lambda=3\tau+2P$, this is (1) of Ringström. Indeed $P_\tau=-1+4t^4/(t^4+b)$, $P_{\tau\tau}=-16bt^4/(t^4+b)^2=-\epsilon^2t^2 e^{2P}$. The $Q$ equation vanishes identically and $\lambda_\theta=0$, $\lambda_\tau=3+2P_\tau=P_\tau^2+\epsilon^2t^2 e^{2P}$. Thus the metric is vacuum. At $t=1$ the two base eigenvalues of $k$ are $2/(1+b)$, the fibre one is $(b-1)/(1+b)$, exactly as required. At $b=0$ this is the indicated Kasner metric in proper time $t^3/3$.

The MGHD contains at least the patch
\[
 0<t\le1,\qquad |\theta|<3-2(1-t)
\]
with both circles intact. To see this, identify a short common neighborhood of the compact strip $|\theta|\le 7/2$ in the two local solutions by Cauchy uniqueness. Take a thin full product slab about the initial surface in the original solution with a temporal coordinate agreeing with $t$ on $|\theta|\le 13/4$. For example interpolate between Gaussian proper time shifted by one and $t$ using a spatial cutoff. Their first jets agree on the initial surface since $B(1)=1$, so the gradient stays timelike on a short uniform slab. Continue the displayed patch below the slab by its explicit metric, identifying the common part. This defines a smooth metric on an open product subdomain with spatial labels unchanged in the patch (extend its threading by interpolating the time vector fields with temporal derivative one). Every future causal curve from the added region reaches the original slab. Indeed $|d\theta/dt|\le1$ and the sides expand with speed two, while all speeds are bounded on closed positive time intervals. Once in the full slab it must reach the initial surface if it started below it. The reverse conclusion above the surface follows by compactness and the same regular speed argument. Thus the union is a Cauchy development and embeds by Theorem 2.8.

## 60.3 Attaching a horizon to the maximal development

Set $\beta=b/(1+b)>0$, $s=t^2$, $X=x+\beta\log t$ modulo $2\pi$, $W=dX+\epsilon\theta\,dy$. Then
\[
 g=B(d\theta^2+dy^2)+\frac{s}{B}W^2-\frac{\beta}{B}W\,ds+
 \frac{\beta^2-B^2}{4sB}\,ds^2,\qquad B=\beta+s^2/(1+b).
\]
Products of forms denote symmetric products. The coefficients are analytic across zero and the determinant of the $W,ds$ block is $-1/4$. This gives a vacuum extension by analyticity with a null hypersurface ruled by the $X$ circles at zero.

One must check Hausdorffness after gluing to the **whole** MGHD. No sequence in the patch with $|\theta|<1/2$, $t_j\downarrow0$ can converge inside that MGHD. Suppose it converges to $p$. From each point run future timelike paths to $t=1/2$ with $y,\theta$ constant and either $dx/dt=0$ or $dx/dt=B/(2t)$. The endpoints stay in a fixed compact subset of the patch. Pass to a subsequence on which both sets of endpoints converge. Their $x$ displacements in the lifted coordinates differ by at least $\beta\log(1/(2t_j))/2$.

Yet the paths lie in a fixed union of two compact causal diamonds. Choose a common point strictly before $p$ and a point strictly after each endpoint limit. Global hyperbolicity gives compactness. Strong causality gives a uniform length bound there in any auxiliary Riemannian metric. Indeed cover the compact set by finitely many neighborhoods such that every causal segment with endpoints in one neighborhood stays in a larger precompact chart with temporal coordinate. In that chart the auxiliary speed per unit temporal coordinate is bounded by compactness and timelike gradient on the closure. Thus the total length spent in each smaller neighborhood is bounded by the larger chart's time range times that bound, by taking pairs approaching first and last visits.

Retract the MGHD smoothly onto its Cauchy slice along a complete timelike vector field. One obtains such a field by rescaling a timelike field to bounded norm for a complete auxiliary metric. Each integral curve meets the slice exactly once and transversely. Pull back the closed form $dx$ from the slice. Its integral along each of our paths is bounded by the preceding length bound. Join the two endpoints by a bounded circle arc at $t=1/2$. The resulting loop thus has bounded integral. Moving it up to $t=1$ in the expanding patch shows its integral is the lifted displacement difference up to the bounded arc correction, a contradiction.

Glue the cylinder $|s|<1/4$, $|\theta|<1/2$ with both circles along its positive part to the MGHD. Only a pair of limits of a common sequence in the overlap could fail Hausdorff separation, since both charts are second countable and the gluing is open. At positive $s$ the two limits coincide by the identification, negative $s$ cannot be reached and the zero case was excluded. The union is second countable by the two countable bases, connected, smooth and a proper Lorentzian extension.

## 60.4 Destroying all global Killing fields

Use two additional arcs $(6,7),(8,9)$ modulo $20$ with fibres $u=x,y$ respectively. In each take $q=\delta f(\theta)\cos v$ for a smooth nonzero real bump $f$ supported in that arc and $\delta\ne0$ small. Use constant data elsewhere, except for the horizon perturbation when present. The proof below works even when it is absent.

On a thin spacetime collar of the gap between these two arcs the data are exactly Kasner. Every global Killing field restricts there to a constant spatial translation. Indeed in proper time $r=t^3/3$ the Kretschmann scalar is
\[
 4r^{-4}\left(\sum_i p_i^2(1-p_i)^2+\sum_{i<j}p_i^2p_j^2\right)
\]
for exponents $p_i$ above. In the unit frame the only independent nonzero curvature entries are the time-space sectional entries up to sign $p_i(1-p_i)/r^2$ and spatial entries $p_i p_j/r^2$, from the diagonal scale factors $a_i$ using $a_i''/a_i$ and $a_i'a_j'/(a_i a_j)$. The invariant forces zero time component. The mixed Killing equations then force time independence. On each flat slice the spatial Killing equation makes all second derivatives zero by differentiating and adding two permutations and subtracting the third. Periodicity removes linear dependence on either circle and skew symmetry then removes linear dependence on $\theta$.

On a thin Gaussian collar of each bump extended into this gap the field $\partial_u$ is Killing by local geometric uniqueness. Indeed translating the initial labels preserves both tensors, and the Gaussian threading fixes the resulting identification. Work on a compactly contained subinterval containing the support and a piece of gap, so a common short time suffices by compactness. The bracket of the global Killing field with $\partial_u$ is Killing there and zero in the gap. Hence it vanishes on this connected collar. Here a Killing field is determined by its value and derivative at one point since its local flow acts on geodesics by geodesic variations, giving the Jacobi equation and propagation of zero in normal neighborhoods.

Write the global field on the slice as $Nn+Y$ with $Y$ tangent. Thus $Y$ is $u$ independent. In $\mathcal L_Y h+2Nk=0$ the $uu$ entry yields $N=0$ since $h_{uu}=1$ and $K\ne0$. The spatial Killing field $Y$ commutes with $\partial_u$, so it preserves its dual form $du+q\,dv$ and therefore the base metric $d\theta^2+dv^2$. Its projection is a translation $a\partial_\theta+c\partial_v$ by flatness and periodicity. Preservation of the exterior derivative $F\,d\theta\wedge dv$ implies
\[
 a f''(\theta)\cos v-c f'(\theta)\sin v=0 .
\]
Neither derivative is identically zero, hence $a=c=0$. Preservation of the dual form then forces the fibre component constant. Thus in the gap the field must be both a multiple of $\partial_x$ and a multiple of $\partial_y$. It vanishes there and consequently in the entire MGHD.

The unchanged interval $(9,14)$ gives a Kasner patch down to $t=0$ by the same argument as in 60.2 with initial width strictly between four and five and side speed two. There the displayed curvature invariant diverges. Take $\delta\to0$ with $b\to0$ for the obstruction near homogeneous data. Keep $\delta$ fixed and let $b\to0$ for backgrounds without a global Killing field. This proves the statement.

## 60.5 Scope

**HEURISTIC.** This rules out a theorem giving inextendibility for every member of an unrestricted neighborhood about the specified Kasner data, even if one tests only members without a global Killing field. The horizon requires exact local symmetry in this construction. Neither residual inextendibility nor open neighborhoods about other Kasner exponents are decided. The construction identifies the resonance where the Bianchi II transition ends in a flat Kasner direction. Smooth extendibility and unbounded curvature somewhere else coexist.

**CITED context, opened.** [Chruściel and Lake, Cauchy horizons in Gowdy space times](https://arxiv.org/pdf/gr-qc/0307088), §2 discusses local horizons. No result from that paper is used as a hypothesis. Eleven keyword searches including arXiv, GitHub, Zenodo, Hexagon, Physics Commons and alphaXiv, excluding opens and in-document finds. No priority claim.
