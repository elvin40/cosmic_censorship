# 159.0 Two inequalities and the exact metrics

**PROVED tests of the candidates.** Work with the tests of 15.1 and 158. Let $r_d$ be 1 if (114.2) is dense in the development, 0 otherwise. Two tests for the stronger strategy are
\[
           r_d\,\liminf M_j\ \le\ C\limsup E_j/h ,             \tag{159.1}
\]
with some positive finite $C$ allowed even to depend on the measure, and the finite strict test of 158 required for every index whenever $r_d=1$. The first is deliberately weaker on its right than asking for a definite lower bound at each late scale. A packet has $E_j/h\to0$ even in C. The second permits a source of incompatibility spread over many scales. Both candidate assertions are false by 157, for which $r_d=1$, and $D_n\le b_n$ at every horizon for the surviving index. The two-sided inequality (158.1) itself always holds.

## 159.1 A universal bound for comparison

For the full eligible launches of 158 define at event $x$ the set $W$ of unit velocities coming from those launches in the specified window. Define $w_j(x)$ to be the infimum over spacelike unit vectors $e$ of the essential supremum of $|g(e,v)|$ on $W$ with velocity volume. Use zero on null sets of velocities. It suffices to use this definition on bounded velocity sets. To avoid measurability issues for unbounded sets first take the definition on the intersections with increasing compact velocity balls in a measurable reference frame and then take the increasing limit. On bounded sets a countable dense family of directions suffices by continuity. The limit is independent of the exhaustion by mutual inclusion at each event.

For any admissible measure,
\[
 M_j\le {1\over h}\int_{\text{full window}}
          \min\{V,\, C_* w_j(x)\}
                    \,d\mu(p)\,dt,                            \tag{159.2}
\]
where $C_*=\max(V,2\sqrt2\operatorname{area}_{\mathbb H^2}(B_2))$, $t$ is elapsed proper time and $x=\gamma_p(t)$. To prove it bound the partner velocity volume inside a ball of rapidity two. For fixed $e$ write $v=\sinh u\, e+\cosh u\,z$ with $z$ in the future unit hyperboloid in $e^\perp$. The induced metric is $du^2+\cosh^2u\,g_{\mathbb H^2}$. Projection to $z$ contracts distance and $|\sinh u|\le w$ for a slab of width parameter $w$. When $w\le1$, integrating $\cosh^2u\,du=\sqrt{1+s^2}\,ds$ with $s=\sinh u$ gives at most $2\sqrt2 w$. For larger $w$ use the trivial volume bound $V$. Taking the infimum then the exhaustion and integrating via 146 proves the bound with that coefficient. It excludes packets if the right side has zero liminf.

## 159.2 Kasner and the round six data

For Kasner use the compact torus or 101 quotient when defined. The argument of 101.1 works for every Kasner triple. The sum and sum of squares equal one. The largest absolute negative exponent is at most $1/3$ by minimizing the sum of squares of the other two at equal values. All timelike geodesics have infinite expanding duration by the momentum formula of 101.1. Except at permutations of $(1,0,0)$ at least one exponent $p_i$ is negative, since otherwise the pair products must vanish. At the collapsing end the positive sum of squares in the curvature contraction of 101.1 diverges, so no smooth development continues there. In the unit spatial direction $t^{-p_i}\partial_i$, now with $t$ Kasner time, the observed velocity component is $P_i t^{-p_i}$ with conserved $P_i$ bounded on the original box. Thus $w_j\le C t^{-p_i}$ at every such event and $t\to0$ for each incomplete launch. Averaging on remaining-time windows and using domination by $V$ gives $M_j\to0$. In fact for $p_*=\max p_i$, $ds/dt\ge c t^{p_*}$ at small $t$ uniformly on the box. Hence $M_j\le C h^{|p_i|/(1+p_*)}$. The mass floor fails eventually for every index, hence (158.1) gives a strict certificate. The special triple $(2,-1,2)/3$ gives exponent $1/5$. At the flat triple the quotient has the smooth exit of 101 and 157.1, hence a surviving index. For a permuted flat triple take a transverse disk away from nontrivial deck images and use the period of the collapsing coordinate in the shifted chart. A nonzero local Killing field on a chart forces failure of dense rank by 119.4, so (159.1) holds in both cases.

For the *perturbed* round six example use [60.2–3](ROUND6_VACUUM.md). There $B(0)=b/(1+b)>0$ and the shifted circle coordinate gives a smooth extension. The exact open patch retains a Killing field. Therefore $r_d=0$ even though there is no global Killing field in the indicated examples. By 146 some index has $M_j\ge c$ and $E_j=O(h^2)$, ruling out both strict finite exclusion for that index and vanishing right side of (159.2).

## 159.3 Taub and Kerr

Test the standard globally hyperbolic blocks ending at their regular Cauchy horizons. Only the indicated blocks and their exit charts are used here. We do not need a classification or uniqueness of analytic continuations. For Taub use the model of [Rauch and Rendall, equations (3)–(4)](https://arxiv.org/pdf/gr-qc/9306027#page=4), **CITED, opened**. Write $\omega=d\psi+\cos\theta\,d\phi$. In the metric
\[
 -dt^2/U+4l^2U\omega^2+(t^2+l^2)d\Omega^2
\]
take $l>0$, $U>0$ between its two simple zeros. Replacing $\psi$ by $\psi'=\psi+\int dt/(2lU)$ cancels the singular pure time term and leaves $-4l\,dt\,\omega'+4l^2U(\omega')^2$ in the first two terms. This is smooth nondegenerate on a horizon patch. The circle translation supplies a Killing field.

For rotating subextremal Kerr take the conventional two-ended Cauchy block, $0<|a|<m$, with inner radius $r_-=m-\sqrt{m^2-a^2}$. On the interior side use $\rho^2=r^2+a^2\cos^2\theta$, $\Delta=r^2-2mr+a^2$, and the metric
\[
 -\Delta(dt-a\sin^2\theta\,d\phi)^2/\rho^2+
 \rho^2(dr^2/\Delta+d\theta^2)+
 \sin^2\theta\,((r^2+a^2)d\phi-a\,dt)^2/\rho^2 .
\]
Set $dv=dt+(r^2+a^2)dr/\Delta$, $d\varphi=d\phi+a\,dr/\Delta$. The singular $dr^2$ terms cancel and the cross term becomes $2(dv-a\sin^2\theta\,d\varphi)dr$. The other terms are the displayed squares with $dv,d\varphi$ and the angular metric. Determinant $-\rho^4\sin^2\theta$ stays nonzero away from the axis through the inner horizon. The branch with finite new coordinates thus admits a smooth exit. In either calculation the local box attaches on the interior side since approach to the indicated terminal level escapes compact subsets of the block. The Kerr stationary field already excludes dense rank. Consequently in both models (159.1) holds vacuously, 146 gives the same packet estimates as for 60, and neither the strict finite test for every index nor the width decay can hold. The Kerr test concerns a rotating subextremal horizon, with no extrapolation to extremality.
