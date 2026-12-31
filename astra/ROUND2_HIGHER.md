# 14.0 Which focusing histories can survive generic higher regularity?

**PROVED.**

## 14.1 Data and statement

Use the real uncharged AC model, external inputs and space $X$ of [Section 20](ROUND2_AC.md). Let $E$ denote incomplete data in $X$ and $Z=\overline E$ in $X$. Use the terminal geometry of that section. For the top coordinate in [Section 12](ROUND2_DIFFERENCE.md) take $v=(v_{\rm old}-V)/2$, where $V$ is the first central label of the exceptional datum. Thus $R_0=V/2$ and the profile of Section 12 is $2 f(V+2v)$. Use $G,B,N$ of Section 12. All size estimates below allow fixed multiplicative constants from this normalization.

Use either of the following complete data topologies, optionally fixing both scalar end values.

* For $1<q<\infty$, use $X$ with local $W^{1,q}$ on every compact subinterval of $(0,\infty)$, defining $\beta=1-1/q$.
* Use $X$ with $C^k$ on compact intervals for a fixed integer $k\ge1$, defining $\beta=k$. One may instead require smoothness on the whole closed half-line with smooth convergence on compact intervals. Then some finite positive integer $\beta$ must work simultaneously in (14.1) and on every applicable sequence in (14.2). Exclusion requires defeating every finite order.

In the smooth case the class consists of smooth free profiles, with the AC solution convention. For a flat regular vertex one may require the profiles to vanish up to a fixed positive label $V_b$ and allow perturbations beyond it. A first singular label then lies strictly beyond $V_b$ by flatness and local continuation. These are Baire spaces by the same completeness argument as in 20.1, using the indicated extra seminorms. Denote any of them by $Y$.

**Theorem 14.** There is a single closed nowhere dense subset of $Y$ outside of which every incomplete datum must satisfy
\[
        \sup_{t\ge1} \{G(t)-\beta B(t)-(5\beta+1/2)\log N(t)\}<\infty .  \tag{14.1}
\]
For smooth data, failure for even one finite integer in the preceding sentence would be insufficient. The exact statement for smooth data is that **some** finite integer $\beta$ must satisfy (14.1). In particular, if every exceptional datum in the chosen space violates its requisite bound, then complete data contain an open dense subset. More precisely the nowhere dense set in the theorem is the relative boundary of $Z\cap Y$.

Under the additional one-sided record bound (13) of Theorem 12 with fixed $p<1,C_0$, the sharper necessary condition along those times is
\[
                 \sup [(1+\beta)G(t)-\beta t]<\infty .            \tag{14.2}
\]
Here again one sufficiently large finite order suffices for the smooth necessary condition. Equivalently if along such a sequence the expression tends to infinity, data exhibiting that behavior are excluded from the interior of $Z\cap Y$ at that order. For $G(t)=p t+O(1)$, $0<p<1$, the transition in (14.2) is $\beta=p/(1-p)$. No self-similarity, differentiability of the focusing rate or bound on higher derivatives of the interior enters the proof.

## 14.2 Stability of the comparison under limits of exceptional data

Fix $f\in E$. Any $g\in Z$ agreeing through $V$ has a positive-radius untrapped exterior on every compact strip of Section 12 down to $R>0$, in the sense of the first-order system. To prove this choose $g_j\in E$ converging in $X$. Sections 20.3–20.4 give convergence on every compact prefix of the inner ray $v_{\rm old}=V$ and guarantee the perturbed terminal labels eventually exceed the $u$ endpoint of that prefix. Thus the full finite rectangles to its right are untrapped for those $j$. Reparametrize each by its own inner radius. For a desired lower radius $R_1$ choose the reference prefix reaching below $R_1/2$. The inverses converge in $C^1$ on $[R_1/2,R_0]$ because $\nu$ converges uniformly and stays strictly negative there. Thus the normalized inner scalar traces $b_j$ converge uniformly. The top $r,m,\theta,\kappa$ converge uniformly by the initial constraints on every fixed finite $v$ interval. In particular $\kappa=1/F$ stays bounded there at the top, since $F$ is strictly positive even for $g$ there.

The uniform estimates of [Section 6.2](LEMMA_6_FORMATION.md) on $[R_1/2,R_0]$ apply, using the common bounds of the preceding paragraph. The system in [Section 2.2](LEMMA_2_SHARPNESS.md) is uniformly Lipschitz on these ranges as an ordinary integral equation in $R$ for continuous functions of $v$. It involves $b$ without derivatives. Subtracting two integral equations and applying the exponential integral bound gives uniform convergence. The limit satisfies the same equations, including $v$ constraints by integration and uniform convergence. It has $a,\kappa>0$, $m\ge0$, $\lambda\ge0$. An interior zero of $\lambda$ would have $\lambda_R=2a\kappa m/r^2=a\kappa/r>0$ there. This would give negative $\lambda$ at smaller $R$. The buffer below $R_1$ excludes such zeros on the required strip. Uniqueness makes all limits compatible. Theorem 12 therefore compares $f$ with every such $g$ even when $g$ itself is only in the closure. The same reasoning compares two such limits.

## 14.3 Proof of the rate obstruction

Suppose $f\in E\cap Y$ is interior to $Z\cap Y$. Fix a nonzero smooth function $\eta$ compactly supported in $(0,1)$ with zero integral. For all small widths $h$ the profiles
\[
             g_h(z)=f(z)+c h^\beta (z/V)\eta((z-V)/(2h))
\]
are in $Z\cap Y$ for one sufficiently small constant $c>0$. In fact they preserve the weighted scalar integral. The $X$ cost is $O(c h^\beta)$ and the local derivative norms through order $k=\beta$ cost $O(c)$ in the integer case by the product rule. For $W^{1,q}$ the first derivative cost is $O(c h^{\beta-1+1/q})=O(c)$. In the smooth topology the neighborhood uses only finitely many seminorms, so use the largest derivative order tested, increased to at least one. Constants in Section 12 are uniform since all top profiles and inverse $F$ stay bounded by the constraint formula on a common neighborhood.

The rms difference in the physical gauge is at least $c' h^\beta$ with $c'>0$ independent of $h$. Substitute first the width of (12) into this lower bound and use its upper bound. Taking logarithms gives (14.1). On the sequence of (13) substitute instead $h=c_1 R/K(R)$ and the sharper upper bound. Taking logarithms yields (14.2). Outside the relative boundary of $Z\cap Y$, any exceptional datum is interior. The boundary is nowhere dense since $Z\cap Y$ is closed. This proves the result.

## 14.4 Attacking the rate hypothesis

**Corollary 14.** For $W^{1,q}$ or fixed $C^k$ write $p_*=\beta/(1+\beta)$. If an exceptional datum has $\liminf G(t)/t>p_*$, then it lies on the nowhere dense boundary described above. The same conclusion holds for smooth data if $\liminf G(t)/t\ge1$.

Indeed choose $p_*<p<1$ below the liminf for the order tested by an alleged interior neighborhood. For large $t$, $B(t)\le (1-p)t+C$. Then $G-\beta B$ grows at least linearly. If $G$ grows faster than linearly, the logarithm of $1+t+G$ is still negligible compared with $G$, since $G\ge pt$. This contradicts (14.1).

**PROVED.** There is also a test using only average compactness. Put $\mu=2m_0/R$ on the distinguished ray and $a=\liminf_{T\to\infty}T^{-1}\int_0^T\mu\,dt$. Then
\[
                   \liminf_{T\to\infty} G(T)/T\ge a/(1-a),
\]
with infinite right hand side at one. Indeed $2(m_0)_R=(1-\mu)b^2$, so $\mu_t=\mu-(1-\mu)b^2$ and $G'=b^2$. Put $w(z)=\min(L,1/(1-z))$ for $L>1$. Then
\[
 G(T)\ge\int_0^T w(\mu)(\mu-\mu_t)\,dt
       \ge\int_0^T w(\mu)\mu\,dt-L
\]
by using a primitive on $[0,1]$. For $0\le a'<1$ take $L\ge(1-a')^{-2}$. Then $w(z)z$ dominates the tangent line $(z-a'^2)/(1-a')^2$ since both $Lz$ and the convex function $z/(1-z)$ do. Divide by $T$ and take the lower limit. Choose $a'=a$ if $a<1$, and let $a'\uparrow1$ otherwise. This proves the estimate without any uniform compactness gap.

Consequently off the same nowhere dense set any exceptional datum has $a\le\beta/(1+2\beta)$, hence $a<1/2$ even in the smooth case. The proof supplies no positive lower bound for $a$.
