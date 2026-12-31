# 110.0 A pulse on one scale and a correction on a larger region

**PROVED under stated inputs.** Take any smooth vacuum slice of [77](ROUND8_SETUP.md) and a fixed relatively compact coordinate ball $V$ with no local Killing initial data. Fix any interior point $p$ and use spatial normal coordinates there, with center zero. For every fixed amplitude $A>0$ there are smooth exact vacuum deformations supported in $\overline V$ through the original data, indexed by $0\le a\le A$ for every sufficiently small $r>0$. They obey, uniformly in $a$,
\[
 \|\Delta g\|_{H^2}+\|\Delta k\|_{H^1}\le C_A\sqrt r .
\]
For a fixed shaped spatial rectangle of size $r$ based at $p$, the holonomy in the normal and spatial orthonormal frame is
\[
                 H_a=I+a r B+o_A(r),                           \tag{110.1}
\]
where $B$ is a unit boost generator in the 01 plane, up to orientation. The appended frame length in that frame is at most $C r$ with $C$ independent of $A$ for sufficiently small $r$ depending on $A$. Thus one can beat every fixed tolerance $K$ at a slice anchor in this weaker topology. All corrections are in the original vacuum model. The deformation is small in $H^2\times H^1$, **not** in the topology of 77.

## 110.1 Correction at low order

Use [96.1–3](ROUND10_LOCAL.md) with $s=0$ and zero KIDs. Here are the needed checks. [Isett–Mao–Oh–Tao, Corollary 5.20 and Proposition 5.19](https://arxiv.org/pdf/2509.04617), opened, give the same linear estimates for $s=0$, so the construction, averaging and translation bounds of 96.2 apply from $F=L^2$ to $E=H^2\times H^1$. The nonlinear map is smooth $E\to F$ locally at the extended smooth datum $d$. Indeed $H^2$ is an algebra embedded in $L^\infty$, $H^1$ embeds into $L^4$, and the terms are smooth metric coefficients times second metric derivatives, first second-form derivatives or products of at most two $H^1$ factors. Inversion uses the local inverse series. Use the whole-space equation (96.1) with correction operator denoted $\mathcal A$ and cutoff $\chi$. The implicit inverse and translation proof of 96 carry over.

For a smooth supported seed $v$ small in $E$ put $f=\Phi(d+v)-\Phi(d)$. Denote the correction by $w=\mathcal A u$, so $d+v+w$ is exact. Then
\[
 \|w\|_E\le C\|f\|_2,\qquad
 \|\partial w\|_E\le C\big(\|f\|_{H^1}+(1+\|\partial v\|_E)\|f\|_2\big). \tag{110.2}
\]
To see both bounds use $f$ as a separate argument, solving
\[
 (I-\chi)u+\Phi(d+v+\mathcal A u)-\Phi(d+v)+f=0.
\]
Translate the entire equation as in 96.3. The map from translation parameter, translated seed and translated error to the translated correction is smooth in the low norms and identically zero for zero error. On a common small neighborhood its first derivatives and mixed second derivatives are bounded by continuity at the base. Its derivatives in the translation parameter and seed with error held fixed are thus bounded by $C\|f\|_2$ by integration in the error. Differentiating once along the translated inputs proves (110.2). Repeated translation differentiation gives smoothness for each $r$ and joint smoothness in amplitude. The fixed coordinate chart used to construct the operator need not be normal at $p$. Estimates on the fixed compact support of the pulse in two smooth charts are equivalent by the chain and product rules.


## 110.2 The prescribed loop

In variables $X=x/r$ let $\psi$ be smooth compactly supported and equal to $(X^2)^3/3$ near the closed unit square in the 12 plane based at zero. Use the symmetric array
\[
 Q_{11}=\partial_{22}\psi,\quad Q_{22}=\partial_{11}\psi,\quad
 Q_{12}=-\partial_{12}\psi,\quad Q_{i3}=0,\qquad
 q=Q-(\mathrm{tr}\,Q)I/2 .
\]
Here $X^2$ denotes coordinate two. Then $\mathrm{div}\,Q=0$ and $Q$ is the flat trace reversal of $q$. On the square $q=\mathrm{diag}(X^2,-X^2,-X^2)$. Going around its perimeter, the integral of $q_{ij}dX^i$ is a unit vector up to sign along axis 1. Take $v=(0,a q(x/r))$. The $E$ norm is $O_A(\sqrt r)$ and $\|\partial v\|_E=O_A(r^{-1/2})$ by change of variables.

In the Hamiltonian error only algebraic terms in the second form change. In momentum the flat derivatives cancel. The derivative terms left are $O(r^2)O_A(r^{-1})$ and the connection terms $O(r)O_A(1)$ by normal coordinates. Hence on a set of volume $O(r^3)$ the whole source has size $O_A(1)$ and first derivatives $O_A(r^{-1})$. Thus $\|f\|_2=O_A(r^{3/2})$ and $\|f\|_{H^1}=O_A(\sqrt r)$. By (110.2) the correction satisfies $\|w\|_E=O_A(r^{3/2})$, $\|\partial w\|_E=O_A(\sqrt r)$. In particular the metric correction in $C^1$ and second-form correction in $C^0$ tend to zero by $H^2$ embedding.

In the adapted frame the connection on the square is therefore its base value at the center plus the boosts from $a q(x/r)$ up to uniform $o_A(1)$, by the spatial connection formulas of 105.2. The constant term integrates to zero. Iterating transport once gives a remainder $O_A(r^2)$ since the integrated norm is $O_A(r)$. This proves (110.1), taking the sign by orientation. The parallel frame stays within $O_A(r)$ of its initial components in the adapted frame. Spatial lengths in these coordinates are uniformly comparable with Euclidean ones with limit factor one. This proves the length bound and the stated norm estimate.

## 110.3 What would transferring the pulse imply?

At a slice anchor with the adapted frame, take $A>2CK$. For small $r$ the final 01 entry alone violates the frame comparison starting from the empty path. The path and comparison exist for the whole interval. More generally suppose that after transfer to the original slice the same anchor can reach $p$ with prefix length below $L/2$ and relative frame and inverse of norm at most $D$, independent of $A$ and $r$, at the final amplitude. In that frame the loop has length at most $CD r$ and the difference from identity has operator norm at least $Ar/(2D^2)$. Feasibility of 87.1 would give norm at most $8KCD r$ by the direct prefix and meeting rows as in 105.3. Taking $A>16KCD^3$ contradicts this. Thus on an open failure, for any such $D$ and that choice of $A$, either transfer fails to return to the data open or this access to the loop is lost. No smallness of this transfer in the original smooth topology has been used.

Already on the prescribing slice, the total second form change near the square has a nonvanishing $C^0$ norm at any fixed positive amplitude by the explicit $q$ and the correction bound. The construction evades 109 by its much larger correction support, but cannot disprove an open smooth obstruction just by taking $r\downarrow0$. On a fixed regular slab a transfer in a fixed smooth comparison gauge converging smoothly back to the original marked data would force convergence of the induced data there by finite stability. No such inference holds uniformly over moving slabs.
