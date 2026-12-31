# 96.0 Supported smooth vacuum perturbations and the local obstruction

**PROVED under cited inputs.** Work at any datum $d$ in the full spaces of [77](ROUND8_SETUP.md). Take a relatively compact round coordinate ball $V$ with its closure inside a chart. Let $\Phi$ be the Hamiltonian and momentum constraints, $P=D\Phi_d$. Use coordinate components and dual densities with Lebesgue measure. Let $Z_1,\ldots,Z_N$ be a basis of the local Killing initial data (KIDs), meaning solutions of $P^* Z=0$ on $V$, with no boundary condition. Fix any integer $s\ge3$. Use
\[
 E=H^{s+2}(\mathbb R^3;\mathrm{Sym}^2)\times H^{s+1}(\mathbb R^3;\mathrm{Sym}^2),
 \qquad F=H^s(\mathbb R^3;\mathbb R^4),
\]
in metric and second form order. A subscript $V$ means support in $\overline V$. Write $T=\ker(P:E_V\to F_V)$.

There are smooth maps $w:T\to E_V$ and $r:T\to\mathbb R^N$ near zero, both vanishing there, with $Dw(0)=I$ on $T$, $Dr(0)=0$. They parametrize all sufficiently small constrained changes supported in $\overline V$ uniquely by
\[
                    d+w(v),\quad r(v)=0.
\]
Both the parametrization and its inverse on this set preserve smoothness, including joint smoothness for smooth families in any finite number of parameters. The residual satisfies
\[
 D^2r_j(0)[v,v]=-\langle Z_j,D^2\Phi_d[v,v]\rangle.
\]
Every smooth velocity of a supported constrained curve must therefore kill all these quadratic forms. Higher order conditions are retained by $r$.

If $N=0$, every smooth direction in $T$ integrates and arbitrary finite lists of such directions give a single packet of genuine perturbations. Smooth members of $T$ are dense in its displayed norm even for $N>0$. Smooth packets remain in any prescribed open neighborhood of $d$ in 77 for sufficiently small parameters. This uses their fixed compact support. The theorem assumes no uniform size of that parameter neighborhood for different packets.

## 96.1 Linear inversion with support

**CITED, opened.** Use Isett, Mao, Oh and Tao, [Integral formulas for under/overdetermined differential operators I](https://arxiv.org/pdf/2509.04617), Theorems 1.11(1), 1.14(6), 1.2(1), Remark 5.4, Proposition 6.6, Theorem 5.11 case 2, Proposition 5.19 and Corollary 5.20. We specify the use of the support estimates since changing the ball can change its KID space.

Raise the momentum output index with the fixed metric. In each input tensor use the pointwise invertible linear change $h_{ij}\mapsto h^{ij}-g^{ij}\operatorname{tr}_g h$, using the metric of $d$. The principal part in the new variables is double divergence of the first and symmetric divergence of the second. Indeed the order two metric terms in the Hamiltonian are $\nabla^i\nabla^j h_{ij}-\Delta\operatorname{tr}_g h$. The momentum has first order derivatives of the trace-reversed second form. Its derivatives of metric variations have order at most one. The other second form terms in the Hamiltonian have order zero. Thus the column orders are $2,1$ and the principal symbol is that of Theorem 1.14(6). Inverting these changes preserves support and all the local Sobolev orders. Dual variables transform by the transpose output change. Below we state the resulting operators in the original components.

Theorem 1.11(1) gives the recovery condition. The coordinate balls and straight segments satisfy the hypotheses by Remark 5.4 and Proposition 6.6, using the smooth coefficients on slightly larger balls, with averaging in the second endpoint against any smooth compactly supported interior bump of integral one. In particular the straight segments lie in the ball by convexity. Theorem 1.2(1) and Proposition 5.19 give a finite-dimensional adjoint kernel independent of Sobolev order with injective restriction to smaller balls. Its elements lie in every positive Sobolev order on $V$. Equivalently one can start with smooth local KIDs. On each smaller concentric ball the formal kernel consists of smooth solutions, and the adjoint equations express the second derivatives of the lapse and shift linearly through their first jets as in [92.1](ROUND9_CONSTRAINTS.md). Integration on radial segments with bounded smooth coefficients then bounds all jets up to the outer boundary, by differentiating these identities. Pairing against $Z_j$ kills $P E_V$ by density of interior test tensors. For this density shrink the support slightly by a concentric dilation tending to the identity, then mollify within the gap. Both operations converge in the stated Sobolev orders by their uniform bounds and ordinary smooth approximation.

Take a concentric ball $B\Subset V$ for which the KIDs are precisely the restrictions of those of $V$. Indeed on an increasing concentric exhaustion their images in the KID space of the first ball decrease and stabilize. A member of the stabilized image has unique compatible extensions to every exhaustion ball by restriction injectivity. These give a solution on $V$.

Work in a slightly larger concentric ball $U$ containing $\overline V$. Theorem 5.11 case 2 with averaging bump supported compactly in $B$ gives
\[
 S:F_U\longrightarrow E_U,\qquad PS f=f-b f .
\]
The Sobolev mapping bound is the one in the proof of Proposition 5.19 with exponent two. Theorem 5.11 puts the support of $S f$ inside the closed convex hull of the input support and the bump support by its straight segment kernel. It puts $b f$ inside the bump support. In particular $b=I-PS$ maps boundedly into $F_B$. These support conclusions extend from smooth compact inputs by approximation, taking shrinking neighborhoods of their supports.

Choose $w_j\in C^\infty_c(B;\mathbb R^4)$ dual to $Z_j|_B$. They exist since otherwise a nonzero linear combination of the restricted KIDs would vanish on all test functions. Write $W c=\sum_j w_j c_j$ and $\lambda f=(\langle Z_j,f\rangle)_j$ on $F_V$. By Corollary 5.20 on $B$, sources in $F_B$ with $\lambda f=0$ have solutions in $E_B$ with norm at most a fixed multiple of the source norm. Choose the solution orthogonal to the closed kernel to obtain a linear operator $R_B$ with this bound. All equations between supported Sobolev functions valid in the open ball also hold on the whole space since the boundary has measure zero. Set
\[
 R=S+R_B(I-W\lambda)b,\qquad C_0=\lambda b,\qquad
 PR+W C_0=I\quad\text{on }F_U .
\]
Thus $R$ preserves support in each closed ball contained in $U$ and containing $\overline B$. Crucially we solve the error on a ball with exactly the required KIDs. No assertion about a right inverse supported around an arbitrary smaller center is needed.

## 96.2 Averaging the correction operators

Extend the data in coordinates smoothly over $\mathbb R^3$ equal to a Euclidean pair outside a compact set and unchanged around $\overline U$. A cutoff interpolation preserves positivity. We only solve for the change of constraints, so no condition on the extension outside $U$ is needed. Write $H(w)=\Phi(d+w)-\Phi(d)$ for the resulting map on $E$ near zero. It is smooth to $F$. Indeed $H^s$ is an algebra, all factors involving derivatives have at least this order and the inverse metric is smooth in these spaces by the local inverse series. Let $P=DH(0)$ also denote the extended operator.

Choose a smooth cutoff $\chi$ supported compactly in $U$, equal to one around $\overline V$. Write $T_a f(x)=f(x-a)$, and take a smooth nonnegative unit mass mollifier $\rho_\epsilon$ supported in $|a|<\epsilon$. Define bounded operators on $F$ by
\[
 A=\int \rho_\epsilon(a)T_a R T_{-a}\chi\, da,\qquad
 C=\int \rho_\epsilon(a)C_0 T_{-a}\chi\, da .
\]
Here $\chi$ multiplies the input first. Use strong integrals on each input, well defined by continuity of translations and uniform operator bounds. For tiny $\epsilon$, each translated cutoff support stays inside $U$, and $\overline V-a$ contains $\overline B$ and lies inside $U$. Thus $A:F_V\to E_V$ by 96.1. On all $F$,
\[
 \|PA+W C-\chi\|\le c\epsilon .
\]
Indeed for each $a$ use $PR+W C_0=I$ on $T_{-a}\chi f$. The errors are $(P-T_a P T_{-a})T_a R T_{-a}\chi f$ and $(W-T_a W)C_0 T_{-a}\chi f$. The coefficient differences with derivatives through order $s$ and the translates of the smooth $w_j$ in $H^s$ cost $O(|a|)$. Fix $\epsilon$ so the norm above is less than $1/2$. Then
\[
                    D=I-\chi+PA+W C
\]
is invertible by a Neumann series on $F$, also on $F_V$ since this subspace is invariant under $I-D$.

For small $b$ the conjugates $T_b A T_{-b}$ and the functionals $C T_{-b}$ are smooth in operator norm. In the integrals change variable to $c=a+b$. The first becomes the integral of
$\rho_\epsilon(c-b)T_c R T_{-c}\chi(\cdot-b)$, and the second uses $C_0 T_{-c}$ instead of $T_c R T_{-c}$. All dependence on $b$ is in the scalar mollifier and cutoff. Their Taylor formulas and uniform operator bounds give operator norm Taylor remainders of every order. This step avoids differentiating translations in operator norm on the data.

## 96.3 Nonlinear correction and smoothness

For all $v\in E$ sufficiently small solve near $u=0$ in $F$
\[
             (I-\chi)u+H(v+A u)+W C u=0 .                         \tag{96.1}
\]
The $u$-derivative at zero is $D$, so the Banach implicit function theorem gives a unique small smooth solution $u(v)$. For $v\in E_V$ it belongs to $F_V$ by the restricted implicit function theorem and uniqueness, since $H$ preserves support. In this case the first term vanishes and
\[
                   w(v)=v+A u(v),\qquad r(v)=C u(v)
\]
satisfy $H(w(v))=-W r(v)$. As $\lambda W=I$, this is zero precisely when $r(v)=0$.

To verify spatial smoothness, take any smooth finite-parameter family of smooth seeds supported in $\overline V$ with sufficiently small $E$ norms. Translate (96.1) by $b$ on the whole space. In the equation for the unknown translated $u$, the cutoff, extended background, seed and $W$ are translated. The operator $A$ becomes $T_b A T_{-b}$ and $C$ becomes $C T_{-b}$. These objects depend smoothly on $b$ and the seed parameters by 96.2 and smoothness of the compactly supported functions or differences from constants involved. The implicit derivative stays invertible near zero. The translated solution $T_b u(v)$ is continuous in $F$ by strong continuity, hence equals the local smooth implicit solution by uniqueness. Weak differentiation of translations against test functions now gives every spatial derivative of $u$ in $F$, including mixed derivatives with the seed parameters. Likewise $T_b A u=(T_b A T_{-b})T_b u$ gives every such derivative in $E$. Sobolev embedding proves joint smoothness. The identical argument for the linear equation $D u=f$ gives smoothness of the inverse on smooth supported families. The smallness condition here concerns a single Sobolev order. There is no intersection of shrinking implicit function neighborhoods.

## 96.4 Kernel coordinates and the residual

On $F_V$ the identity $\lambda P=0$ gives $\lambda D=C$. For any small $h\in E_V$ set $a=D^{-1}P h$, so $C a=0$, $P A a=P h$ and $v=h-A a\in T$. This decomposition $h=v+A a$ with $v\in T$, $a\in F_V$, $C a=0$ is unique since applying $P$ gives $P h=D a$. If $H(h)=0$, then $(v,a)$ solves (96.1), so $a=u(v)$ and $r(v)=0$. Conversely any zero of $r$ on $T$ gives such a decomposition and an exact solution. The displayed inverse preserves smoothness by 96.3. The bounded projection $h\mapsto h-A D^{-1}P h$ onto $T$ also preserves smoothness, so projecting smooth approximants proves density of smooth members of $T$.

Differentiate (96.1) along $t v$ for $v\in T$. The first derivative of $u$ vanishes by $P v=0$. The second is $-D^{-1}D^2\Phi_d[v,v]$. Applying $C$ and using $\lambda D=C$ proves the residual formula. In particular along any twice differentiable supported constrained arc through $d$ the second derivative of $r$ in its initial direction must vanish, since the first derivative on $T$ is zero. For $N=0$ take the seed $\sum_i t_i v_i$ for any finite list of smooth members of $T$. This gives the asserted packet with
\[
 D^2w(0)[v,v]=-A D^{-1}D^2\Phi_d[v,v].
\]
All smooth supported changes extend by zero in the fixed chart and leave the asymptotic ends unchanged.

**HEURISTIC limit.** The construction supplies actual variations for [97](ROUND10_ASCENT.md). It does not ensure that any fixed signed measurement sees them. The local inverse constants need not stay bounded as the ball moves, shrinks or approaches data with extra local KIDs.
