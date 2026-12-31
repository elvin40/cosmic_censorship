# 54.0 Continuous strong censorship for generic vacuum Gowdy data, including true spikes

**PROVED under cited inputs.** Consider the standard areal form on $(0,\infty)\times T^3$ with $t=e^{-\tau}$ increasing to the future,
\[
 g=e^{(\tau-\lambda)/2}(-dt^2+d\theta^2)
       +t\{e^P(dx+Q\,dy)^2+e^{-P}dy^2\}.
\]
All three spatial coordinates have period $2\pi$. At $\tau=0$ prescribe smooth real periodic $(P,Q,P_\tau,Q_\tau)$ with
\[
  \int_{S^1}(P_\theta P_\tau+e^{2P}Q_\theta Q_\tau)\,d\theta=0
\]
and any real additive constant for $\lambda$. Use the relative smooth topology in these variables. No polarization is imposed.

**Theorem 54.** On an open dense subset of this space the maximal globally hyperbolic development for the $3+1$ vacuum Einstein equation with $\Lambda=0$ has no continuous Lorentzian extension. The embedding is smooth and isometric onto a proper open subset of a connected smooth manifold of the same dimension. No symmetry, field equations, or causality condition is imposed on the extension. The subset used is precisely Ringström's $\mathcal G_c$ times the additive-constant line, with data identified with solutions. It includes the permitted nondegenerate true and false spikes. This is a statement for a symmetry class and its specified data gauge.

## 54.1 External and internal inputs

**CITED, opened.** H. Ringström, [Strong cosmic censorship in $T^3$-Gowdy spacetimes](https://annals.math.princeton.edu/wp-content/uploads/annals-v170-n3-p04-p.pdf), *Annals of Mathematics* 170 (2009), 1181–1240. Use equations (1)–(7), (15)–(16), Proposition 2 (9)–(12), Definitions 1–4, Proposition 3, Theorem 2, Corollary 1 and its following remark. In this parametrization the smooth solutions are global in $\tau$, with Cauchy slices and future causal geodesic completeness. Indeed the solution space in Definitions 1 and 4 is on the entire cylinder, and Theorem 2 and Proposition 3 give density and openness of the corresponding data within the constrained data. Corollary 1's proof puts this set inside the class there. The Cauchy property also follows from compact spatial sections and uniformly bounded coordinate speeds on each compact time interval. A causal curve ending at a finite time would converge and admit continuation. The additive constant is arbitrary. We will infer maximality from inextendibility, without assuming uniqueness of the singular boundary.

**CITED, opened.** Galloway, Ling and Sbierski, [Timelike completeness as an obstruction to $C^0$-extensions](https://arxiv.org/pdf/1704.00353), Theorem 3.6. Future timelike geodesic completeness and global hyperbolicity exclude the future boundary. Use their local first-exit argument also if the putative extension has no global time orientation. Equivalently for the latter case pass to its time-orientation double cover, lifting the embedding by the original time orientation. The lifted image is open and still proper in the connected component reached by any lifted exiting arc.

**PROVED internal input.** [Section 49](ROUND4_TIDAL.md), based on [Section 48](ROUND4_RIGIDITY.md), excludes a past exit along a smooth timelike arc in the extension if a sequence on the arc has uniformly controlled rescaled normal neighborhoods with a distinct-exponent vacuum Kasner limit. In particular, it suffices to have convergence in every finite derivative order to that limit in fixed coordinate boxes about the points, for a constant metric rescaling on each box. Indeed one chooses center orthonormal frames by Gram–Schmidt tending to a limit and uses the exponential maps in these frames. The geodesic equations have uniformly bounded coefficients with all derivatives on smaller boxes. On a small fixed velocity ball the endpoint differential is the initial frame matrix plus $O(|v|)$ by integration of the variational equation. This gives injectivity by integration along lines, and differentiation of the ODE to each finite order gives smooth convergence on that ball. Hence the normal metrics converge smoothly there as required.

## 54.2 Rescaled wave maps

We prove the key local estimate uniformly in the sequence approaching a given label $\theta_*$. Pass to a lift near this label. Let $t_j\downarrow0$ and $|\theta_j-\theta_*|\le C t_j$. Set
\[
 L_j=-\log t_j,\quad w=\tau-L_j,\quad z=(\theta-\theta_j)/t_j,
 \quad D=\partial_w,\quad F=e^{-w}\partial_z=t\partial_\theta .
\]
Use fixed bounded closed rectangles in $(w,z)$ centered at zero. All smooth convergence below is on each such rectangle. Write
\[
 X=DP,\qquad Y=e^P DQ,\qquad Z=FP,\qquad W=e^P FQ .
\]
After a possible interchange of the two torus coordinates at a false spike, we claim that for some $v\in(0,1)\cup(1,2)$,
\[
                (X,Y,Z,W)\longrightarrow (v,0,0,0)                 \tag{54.1}
\]
smoothly. We also need $P(L_j,\theta_j)=v L_j+O(1)$.

First take a pair $(A,B)$ in place of $(P,Q)$ having the low-velocity expansions of Proposition 2 of Ringström. Write $p=a(\theta)\tau+\varphi(\theta)$, $0<a<1$, and $a_*=a(\theta_*)$. Then $A-p$ and $DA-a$ tend exponentially to zero up to polynomial losses in all spatial $C^k$ norms. Both $e^{2p}(B-q)$ and $e^{2p}DB$ are bounded with all spatial derivatives by the cited expansions, with smooth $q$. On the indicated rectangles $p=a_*L_j+O(1)$ by smoothness. Thus all $z$ derivatives of $X-a_*, Y,Z,W$ for this pair, including order zero, tend to zero. In detail, the smooth background terms in $X-a_*$ are $O(t_j)$, those in $Z$ are $O(t_j(1+L_j))$, $Y$ is $O(e^{-a_*L_j})$, and $W$ costs at most a polynomial in $L_j$ times $e^{-(1-a_*)L_j}$. Each spatial differentiation of exponentials costs at most polynomial growth, absorbed in these exponential estimates.

For all higher time derivatives use the autonomous first-order system following directly from (2)–(3) and $[D,F]=-F$,
\[
 \begin{split}
 DX&=FZ+Y^2-W^2,&\qquad DY&=FW-XY+ZW,\\
 DZ&=FX-Z,& DW&=FY+(X-1)W-ZY .
 \end{split}
\]
Every right side vanishes on the constant limit. Commuting $\partial_z$ through and differentiating in $w$ proves (54.1) for the low-velocity pair with $v=a_*$ by induction, since derivatives of $e^{-w}$ are bounded. This also proves $A(L_j,\theta_j)=a_* L_j+O(1)$ by the expansion itself.

At an ordinary point this proves the claim. At a false spike use the inverted pair of Definition 2, which has these expansions. The inversion of (7) interchanges the two torus coordinates because $e^{P'}=e^P(Q^2+e^{-2P})$, $Q'=Q/(Q^2+e^{-2P})$. The transformed mixed coefficient is then unchanged, while the two diagonal entries swap. The base metric is unchanged and the constraints for $\lambda$ are invariant under this hyperbolic-plane isometry.

At a true spike take $(A,B)$ to be the image of the original pair by the Gowdy-to-Ernst transformation followed by inversion, exactly as in Definition 3. It has the low-velocity expansions and $q(\theta_*)=0$. Indeed if $q$ were nonzero there then inversion would give positive limiting time derivative for $P_1$, contradicting $DP_1=1-DP$ at the spike. On our shrinking rectangles
\[
 U=e^A B=O(e^{-(1-a_*)L_j}+e^{-a_*L_j})
\]
since $q=O(t_j)$. In fact $U\to0$ smoothly. Its derivatives by $D,F$ are $UX+Y, UZ+W$ with the variables for $(A,B)$, and iteration proves convergence for every derivative since $D,F$ span with bounded smooth coefficients.

Let $(P_1,Q_1)$ denote the intermediate pair before inversion. Inverting again gives
\[
 P_1=-A+\log(1+U^2),\qquad Q_1=e^A U/(1+U^2).
\]
For either $d=D$ or $F$,
\[
 e^{P_1}dQ_1=\frac{2U}{1+U^2}dA+
          \frac{1-U^2}{1+U^2}e^A dB .
\]
Thus the four variables for the intermediate pair tend smoothly to $(-a_*,0,0,0)$. Equation (15) gives $P=\tau-P_1$ and interchanges the two weighted derivatives of $Q$ with those of $Q_1$ up to signs. Indeed $D Q_1=\pm t^2 e^{2P}\partial_\theta Q$ and $\partial_\theta Q_1=\pm e^{2P} DQ$. Consequently (54.1) holds for the original pair with $v=1+a_*$, and $P(L_j,\theta_j)=vL_j+O(1)$. This handles the true spike without a smooth expansion of the original pair on a fixed open angular interval.

## 54.3 Geometric neighborhoods and global conclusion

Use $P_j,Q_j,\lambda_j$ for values at $(L_j,\theta_j)$ in the selected representation. The constraints (4) and (5) give
\[
 D\lambda=X^2+Y^2+Z^2+W^2,\qquad F\lambda=2(XZ+YW).
\]
Hence $\lambda-\lambda_j\to v^2 w$ smoothly by (54.1) and integration, and likewise $P-P_j\to vw$. Also
$e^{P_j}(Q-Q_j)\to0$ smoothly, since both scaled derivatives are $e^{P_j-P}$ times $Y,W$ and the difference vanishes at the center. We have $\lambda_j=v^2L_j+o(L_j)$. Indeed along fixed $\theta_*$ the first constraint tends to $v^2$ by (54.1), so integrate in $\tau$ and use convergence of the averages. At $\tau=L_j$ the change in $\lambda$ from $\theta_*$ to $\theta_j$ tends to zero by integrating the second constraint over a bounded interval in $z$.

Let $(x_j,y_j)$ be the orbit coordinates of the points. Introduce
\[
 s_j=t_j e^{(L_j-\lambda_j)/4},\quad
 b_j=s_j t_j^{-1/2}e^{P_j/2},\qquad
 c_j=s_j t_j^{-1/2}e^{-P_j/2}.
\]
Set $\sigma=t/t_j=e^{-w}$, $y-y_j=b_j\eta$, $x-x_j=c_j\xi-Q_j b_j\eta$. This is an actual embedding of a fixed-size box around $(1,0,0,0)$ in $(\sigma,z,\xi,\eta)$ for large $j$. Indeed the logarithms of $b_j,c_j$ are respectively $-(v-1)^2 L_j/4+o(L_j)$ and $-(v+1)^2 L_j/4+o(L_j)$, so both shrink to zero. Equality modulo periods first forces equality of $z,\eta$ and then of $\xi$, regardless of the shear $Q_j$. The positive $s_j$ are constant on each box.

The metric divided by $s_j^2$ is exactly
\[
 e^{(w-\lambda+\lambda_j)/2}(-d\sigma^2+dz^2)
   +\sigma\{ e^{P-P_j}(d\xi+e^{P_j}(Q-Q_j)d\eta)^2+
                      e^{-P+P_j}d\eta^2\}.
\]
It therefore tends smoothly to
\[
   \sigma^{(v^2-1)/2}(-d\sigma^2+dz^2)
      +\sigma^{1-v}d\xi^2+\sigma^{1+v}d\eta^2 .
\]
With proper time $T=4\sigma^{(v^2+3)/4}/(v^2+3)$ and constant spatial rescalings the Kasner exponents are
\[
 (p_1,p_2,p_3)=\frac{1}{v^2+3}(v^2-1,\,2(1-v),\,2(1+v)).
\]
The numerators sum to $v^2+3$ and their squares sum to $(v^2+3)^2$. A coincidence would require $v=0,1,3$ or a negative value. All are excluded.

Now along any smooth timelike arc to a past exit, $t$ decreases to zero by compactness of each closed finite positive time slab. The base metric and positive orbit term imply $|d\theta/dt|\le1$. A lift near the end therefore has a limit $\theta_*$ and $|\theta-\theta_*|\le t$. Apply the box construction to any sequence tending down the arc. The internal theorem in 54.1 excludes this exit. The cited completeness theorem excludes future exits. In a connected continuous Lorentzian manifold any two points can be joined by finitely many smooth timelike segments of either orientation, since the resulting equivalence classes are open by using common nearby local timelike future points. A chain from inside to outside would give an exit in one direction at its first hit. This proves continuous inextendibility and in particular shows the globally hyperbolic development used here must already be maximal.

## 54.4 Scope and priority

**CITED.** The [machine manuscript on inhomogeneous Kasner collars](https://hexagonmath.org/pdf/2612.08052v1), Theorem 1.6, opened, addresses local collars with continuous exponent functions and gives a polarized Gowdy example. At a nondegenerate true spike the velocity in the present coordinates has a discontinuity, as explained after Definition 3 of Ringström. The argument above uses only boxes tracking one causal curve, including the spike itself. It does not require that the entire surrounding angular interval admit one continuous leading expansion.

**HEURISTIC.** No priority claim. Twenty-one keyword searches in this investigation included arXiv, GitHub, Zenodo, Hexagon, Physics Commons and alphaXiv. I did not locate a general continuous inextendibility result for the full generic set including the spike case. This argument alone gives no open subset of the unrestricted constraint space. The shrinking-box argument up to 54.3 also applies on a vacuum patch isometric to the indicated collar when a limiting label has a fixed open angular interval of that collar available.
