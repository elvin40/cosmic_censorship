# 124.0 A single pulse detectable at every relative boost

**PROVED under stated hypotheses.** Replace the profile of 110 and 115 by a fixed smooth compactly supported second-form array $q$ specified below. It obeys the flat linearized momentum equation. Consider the deformed slice in inner variables $X=x/r$ at fixed amplitude $A>0$. Suppose in a unit ball
\[
   g_r(0)\to I,\qquad \|\partial_X g_r\|_\infty=o(Ar),\qquad
                   k_r=Ar\,q(X)+o(Ar)\quad\text{uniformly}.      \tag{124.1}
\]
Use the scalings of 112. For **every** arriving orthonormal frame at the center, with no upper bound on its relative boost, there is a closed piecewise smooth spatial path from that center with parallel frame length at most $C r$ in the arriving frame and
\[
                  \|H_{\rm arr}-I\|_{\rm op}\ge c A r D,         \tag{124.2}
\]
where $D\ge1$ is the Euclidean operator norm of the initial Lorentz transformation from adapted orthonormal components to arriving components. The constants $c,C$ are independent of $A$ for sufficiently small $r$ depending on $A$ and (124.1). The path can depend on the frame. The Euclidean operator norm uses four component vectors. In particular the signal can be tested by some signed matrix entry of that network.

Consequently on the strict common test of 94, if $A$ is a sufficiently large fixed multiple of $K$, even an arbitrarily large boost cannot save a returned solution admitting **any** prefix to the center of frame length below half the original budget. This tests the final amplitude and requires no parameter differentiability of the prefix.

## 124.1 Designing the profile

Orient the Euclidean model and define the column curl by $B_{aj}=\epsilon_{ail}\partial_i q_{lj}$. Choose $q$ odd on the unit ball with
\[
 B(X)=B_0+B_2(X),\qquad B_0=\mathrm{diag}(1,2,-3),\qquad
 B_2(X)=
 \begin{pmatrix}
  0&X_3^2&X_2^2\\ X_3^2&0&X_1^2\\ X_2^2&X_1^2&0
 \end{pmatrix}.
\]
As in 110.2 take a compact scalar potential equal on a neighborhood of the unit ball to a function of $X_2$ with second derivative $2 f(X_2)$. Use its planar second derivatives to form $Q$, and $q=Q-I\operatorname{tr}Q/2$. This has divergence-free trace reversal, and on the ball gives $\mathrm{diag}(f,-f,-f)$. The only nonzero curl entries are the symmetric $13,31$ entries $-f'$. Use $f=-X_2^3/3$ and cyclic permutations for $B_2$. A linear $f$ gives the corresponding constant off-diagonal pair. Proper rotations give any multiple of the difference of two perpendicular unit projections by rotating its two eigenaxes. Linear combinations give $B_0$. Sum all these compact profiles. The curl is nonzero, so the strict flat charge of 115 persists.

For $u\in S^2$ let $P_u$ be the Euclidean projection onto $u^\perp$. A closed plane curve $C$ from zero to zero in that plane has two leading integrals
\[
 b(C)=\oint_C q(x)\,dx,\qquad
 d(C)=-\oint_C x\cdot q(x)\,dx.
\]
We need loops of uniformly bounded length inside $|x|<1/2$ having $|P_u b|$ bounded below while $d$ changes sign. For each $u$ there is a point $x\in u^\perp$ arbitrarily near zero with $x\cdot B(x)u\ne0$. If $u$ is not an eigenaxis of $B_0$, take $x$ a small positive multiple of $P_u B_0u$. On an eigenaxis take both remaining coordinates equal and positive. The linear term vanishes and the cubic is nonzero by the matrix above.

Use a segment out from zero to a small plane circle near this point, a circuit and the reversed segment. By Stokes, $b$ is the disk integral of $B^t u$ and $d$ is minus the disk integral of $x\cdot B^t u$, choosing the orientation for $u$. The derivative of the explicit $x$ factor contributes zero by symmetry of $q$. Choose the circle sufficiently small that $d$ and $P_u b$ are both nonzero. On dilating this loop by $\tau$, $d$ is a sum of terms of degrees three and five, and $b$ of degrees two and four. We can ensure also that the dilation derivative of $d$ at one is nonzero, by a small preliminary dilation since the polynomial is nonconstant. Use as combined projected path $C$ followed by $-\tau C$, where minus reflects through zero without reversing traversal. Oddness gives
\[
             b_{\rm tot}=b(C)+b(\tau C),\qquad
             d_{\rm tot}=d(C)-d(\tau C).
\]
For a small closed interval about one the transverse component of $b_{\rm tot}$ remains nonzero and $d_{\rm tot}$ has opposite strict signs at the two endpoints. These properties persist for nearby $u$ by rotating the plane and curves continuously. A finite cover of the sphere gives fixed positive lower bounds for the transverse norm throughout and the two absolute endpoint values, with bounded lengths and piecewise speeds.

## 124.2 Steering and exact closure

Put $\varepsilon=Ar$. Use the Gram–Schmidt spatial frame with time axis the normal, identifying spatial components at the center with $\mathbb R^3$. Let $S$ map these four components to the arriving components. There is a unit $u$ such that
\[
              |Sv|\le |v|\quad\text{if}\quad
                     \eta(v,(1,u))=0 .
\]
Indeed after orthogonal spatial changes and possible time reversal a Lorentz transformation is the standard boost
$(t,x_1)\mapsto(\cosh\alpha\,t+\sinh\alpha\,x_1,\sinh\alpha\,t+\cosh\alpha\,x_1)$ with $\alpha\ge0$. To see this, rotate its image of the time axis to the first spatial direction and undo that boost. What remains fixes the time axis and acts orthogonally in space. The expanding coefficient is $t+x_1$, and $D=e^\alpha$. Take the contracting null direction $(1,-e_1)$ pulled back by the initial orthogonal change and normalized to future. For $D=1$ any unit $u$ works.

Make a constant linear spatial coordinate change tending to identity so the center coordinate basis equals the chosen orthonormal spatial frame. In this chart the metric is $I+o(\varepsilon)$ across the paths by the derivative bound. The second form remains $\varepsilon q+o(\varepsilon)$ there by smoothness of the profile. In the moving Gram–Schmidt frame the connection on spatial paths is
\[
         \omega(\dot X)=\varepsilon\,{\cal B}(q(X)\dot X)
                                   +o(\varepsilon)|\dot X| ,
\qquad
          {\cal B}(b)=\begin{pmatrix}0& b^t\\ b&0\end{pmatrix}
\]
by the spatial Levi-Civita formula and the convention of 114.

For a projected path $x(s)$ as in 124.1 lift it to $X=x+y u$, starting at $y=0$. Transport the null vector $(1,u)$ in parallel, writing $l$ for its moving frame components. Impose exactly
\[
               \eta(l,(0,E(X)(\dot x+y'u)))=0 ,
\]
where $E$ is the spatial coframe, $I+o(\varepsilon)$. This determines $y'$ by division by $l_{\rm sp}\cdot E u$. Solve with $l'=-\omega(\dot X)l$. The denominator starts at one and stays above $1/2$. Indeed up to a first loss of that bound and while $|l|\le3$, the speed is at most a fixed multiple of the projected speed. Integration gives $l=(1,u)+O(\varepsilon)$ and then $|y'|\le C\varepsilon|\dot x|$. These strict improvements keep the path in the ball and give existence over its full finite parameter interval for small $r$. Piecewise ODE dependence gives continuity in $\tau$ for each fixed solution, without any uniform derivative estimates in that parameter.

Uniformly along the lift,
\[
 l_{\rm sp}=u-\varepsilon\int_0^s q(x)\,dx+o(\varepsilon),
 \qquad y'=\varepsilon\left(\int_0^s q(x)\,dx\right)\cdot\dot x
                         +o(\varepsilon)|\dot x|.
\]
This follows by substituting the preceding estimates in the transport and division formulas. On integration by parts, since the projected endpoints are zero, the final height is $\varepsilon d_{\rm tot}+o(\varepsilon)$. The opposite endpoint signs give an exactly closed lift at some intermediate $\tau$. No correction segment is needed. Every tangent in the parallel frame based on the initial adapted frame is orthogonal to the original null vector. Hence conversion to arriving parallel components never increases its norm by the inequality for $S$. The parallel transport matrix and its inverse in adapted frames are $I+O(\varepsilon)$ by the connection bound and bounded path length. Returning to physical units proves the length bound $Cr$.

## 124.3 Large boosts preserve the lower estimate

In the initial adapted frame the closed-loop holonomy is
$H=I-\varepsilon{\cal B}(b_{\rm tot})+o(\varepsilon)$
by the first transport iterate. This alone would give a poor error bound after conjugation. Use instead
$Z=(H-H^{-1})/2$, a Lorentz-skew matrix with the same leading expansion, since $H^{-1}=\eta H^t\eta$.
Conjugation by $S$ on Lorentz-skew matrices costs at most $C D$ in operator norm. Indeed lowering an index identifies them isometrically in array norm with two-forms. The singular values of $S$ are $D,1,1,D^{-1}$ by the boost decomposition. On two-forms the maximal product of two distinct slots is $D$, also for the inverse, by taking exterior squares of the orthogonal diagonalization of singular values. Array and operator norms are equivalent in fixed dimension.

Moreover $\|S{\cal B}(b)S^{-1}\|_{\rm op}\ge \cosh\alpha\,|P_u b|$ by applying the conjugate to the rotated transverse unit vector along $P_u b$ and reading its time component in the boost decomposition. Thus the uniform transverse lower bound survives with factor at least $D/2$. Finally
\[
  \|SZS^{-1}\|_{\rm op}\le\|SHS^{-1}-I\|_{\rm op}
\]
since the inverse of the Lorentz holonomy has precisely the same distance to identity in Euclidean operator norm. This proves (124.2) for unbounded as well as bounded boosts.

## 124.4 Application to the smooth observer test

Let the frame assignment for the prefix be $M$ in the test of [87](ROUND8_LINEAR.md). The prefix bound gives $\|M-I\|_{\rm op}\le4K L/2<1/2$. The meeting row forces the assignment after the appended loop to equal $M H_{\rm arr}$. The comparison with the shorter prefix then gives $\|M(H_{\rm arr}-I)\|_{\rm op}\le4KCr$. Thus $\|H_{\rm arr}-I\|_{\rm op}\le8KCr$, contradicting (124.2) for $A>8KC/c$. The combined path is inside the budget.

The construction of 115 works with this profile. The only profile inputs to its correction proof were smooth compact support, flat momentum and strictly negative integrated flat charge at positive amplitude. The estimates give (124.1) since the old scaled second form at a vanishing center is $O(r^2)$ in the inner ball with the uniform Taylor bounds, and the scaled corrections in 115.3 give $o(r)$ after multiplying by $\lambda$. The unit square signal of 115 is replaced by (124.2). The estimates of 112, 117 and 118 still hold since the curl is nonzero and compactly supported. The same applies to 110 for a zero second-form center. Thus the choice of the corrected data is independent of the unknown returning frame.
