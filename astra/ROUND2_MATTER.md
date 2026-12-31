# 1.0 Matter regularity in a crossing chart

**PROVED.** The metric can have integrable weak first derivatives even though there is no crossing in which the scalar has that regularity and the electromagnetic potential is integrable.

## 1.1 Statement

Use Section 1.1 of [the charged result](ROUND2_CHARGED.md), with $s>1/2$. We also allow $q_0=0$ and $e\ne0$ here. Equations and estimates of Sections 1.3–1.4 there apply unchanged by Van de Moortel, [arXiv:1704.05790](https://arxiv.org/pdf/1704.05790), opened, Theorem 3.2 and Proposition 4.11, which allow the uncharged scalar. A choice of gauge for an extension must be smoothly gauge equivalent to the given one locally on the original smooth side. Take any compactly contained nonempty interval of ray labels in the early horizon region.

**PROVED.** The following statements are equivalent.

1. On one fixed ray there, $\int^\infty |D_v\phi|\,dv<\infty$.
2. There exists a crossing of the kind in the charged result with continuous nondegenerate metric in which, in some gauge, $\phi\in W^{1,1}_{\rm loc}$ and $A\in L^1_{\rm loc}$.

In the positive case one can take the metric, scalar and potential all continuous and $W^{1,1}_{\rm loc}$ near each interior ray. No field equations are imposed on the extension. In the negative case even $D\phi\in L^1_{\rm loc}$ on the original side of any such crossing is impossible. Here local integrability up to the crossing is tested on chart compacts intersected with the original side, using any fixed Euclidean norm of chart components. Thus it has gauge-independent meaning for $D\phi$. When $q_0=0$, integrability of $A$ can be omitted from statement 2.

## 1.2 Proof

**PROVED.** Use the interior gauge $A_v=0$, $A=A_u du$ and the notation of the charged result. Put $\Psi=r\phi$. Write
\[
 b(v)=
 \begin{cases}
 1+v^{1-s}, &s<1,\\
 1+\log v,&s=1,\\
 1,&s>1 .
 \end{cases}
\]
By (3) in that result, $|\phi|\lesssim b(v)$ and $|\lambda|\lesssim v^{-2s}$. We first improve this bound when one ray or one timelike curve has finite covariant variation. The product identities give
\[
 \begin{split}
 D_vD_u\Psi&=r_{uv}\phi-H\left(\frac{iq_0 Q}{4r}+\frac{m^2 r}{4}\right)\phi,\\
 D_uD_v\Psi&=r_{uv}\phi+H\left(\frac{iq_0 Q}{4r}-\frac{m^2 r}{4}\right)\phi .
 \end{split}
\]
Indeed differentiate $D_u\Psi=\nu\phi+rD_u\phi$ using (2.28) in the cited paper. The opposite order follows by the commutator with $(A_u)_v=-QH/(2r^2)$. From (4) of the charged result,
$r_{uv}=-\nu\lambda/r+H(-1+Q^2/r^2+m^2r^2|\phi|^2)/(4r)$. On a compact label interval $J$ both right hand sides are therefore bounded by $C_J v^{-2s}M(v)+C_J e^{-c_J v}$, where $M(v)=\sup_J|\phi|$. Indeed $H$ decays exponentially and $Q,\phi$ grow at most polynomially.

Suppose either one fixed ray has finite covariant variation or one timelike vertical as used below does. Along that curve the scalar is bounded by integration after unitary parallel transport. Thus each late $v$ has one point in $J$ with bounded scalar. Integration of the first identity at fixed $u$ gives
\[
 \sup_J|D_u\Psi|(v)\le C+C\int_{v_1}^v t^{-2s}M(t)\,dt.
\]
Transport in $u$ from the selected point gives $M(v)\le C+C\sup_J|D_u\Psi|(v)$ since $r$ is bounded above and below. Substitution bounds $M$ by a constant times $\exp(C\int_{v_1}^v t^{-2s}dt)$, by differentiating the integral majorant. This is bounded for $2s>1$. Hence $D_u\Psi$ is uniformly bounded too. Now $\sup_J|\lambda\phi|$ is integrable and the right hand sides above have integrable envelope $P_J(v)=C_J v^{-2s}+C_J e^{-c_J v}$. Parallel transport in the second equation preserves complex modulus, giving
\[
 \big|\,|D_v\Psi(u,v)|-|D_v\Psi(u_*,v)|\,\big|\le |J|P_J(v),
                 \qquad u,u_*\in J .                                  \tag{1}
\]
In particular the integrability test is independent of the ray since $D_v\Psi=rD_v\phi+\lambda\phi$, $r$ is bounded above and away from zero and $\lambda\phi$ has the integrable envelope.

Let $\gamma$ be any smooth future timelike chart vertical of a crossing staying in the chosen strip up to $v=\infty$. Enlarge $J$ to include its $u$ range and the test ray. Suppose $\int_\gamma |D_{\dot\gamma}\phi|\,dt$ is finite near its endpoint, with $t$ the chart time. Parallel transport along $\gamma$ implies $\sup_\gamma |\phi|<\infty$ by integration. Since $\nu,\lambda<0$ and the curve has increasing null coordinates, $r$ has bounded variation there. By $D\Psi=rD\phi+\phi\,dr$ the integral of $|D_{\dot\gamma}\Psi|$ is then finite too. Now
\[
 |D_v\Psi|\dot v\le |D_{\dot\gamma}\Psi|+|D_u\Psi|\dot u .
\]
The boundedness of $D_u\Psi$ and finite $u$ interval show the left side is integrable. Change variable to $v$ and use (1) to obtain statement 1. This argument used the spherically symmetric gauge inside the strip. All curve integrals of the magnitudes of covariant derivatives are invariant under other gauge choices.

If a crossing has $D\phi$ integrable up to the endpoint on chart compacts, Fubini gives the preceding finite curve integral for almost every selected vertical. The same conclusion follows under statement 2. Indeed almost every such vertical has finite integrals of $|\partial_t\phi|$ and $|A_t|$ in the proposed gauge by Fubini. On the smooth side the scalar is bounded along this line by integrating its ordinary derivative, so $|D_t\phi|\le|\partial_t\phi|+|q_0| |A_t||\phi|$ is integrable there. One can take the terminal segments in a single trivialization by restricting the positive-measure family to a smaller compact chart and shortening the segments, using a countable chart cover. This proves necessity.

For sufficiency, (1) and the integrable $\lambda\phi$ envelope show $\int^\infty\sup_J|\phi_v|\,dv<\infty$. Hence $\phi$ converges uniformly on $J$ and is bounded. The formula for $D_u\Psi$ now gives bounded $D_u\phi$. Maxwell's equations give bounded $Q$ by integrating $|Q_v|\le C|\phi||\phi_v|$, bounded $Q_u$ from $|Q_u|\le C|\phi||D_u\phi|$, and a continuous limit of $A_u$ from $(A_u)_v=-QH/(2r^2)$. Differentiating this identity in $u$ gives a uniform integrable bound in $v$ for $(A_u)_{uv}$ because $H_u$ is exponentially small times a polynomial. Thus $(A_u)_u$ is bounded, as is $\phi_u$. For each component $Z=\phi,A_u$ the affine coordinates of Section 1.4 in the charged result give $Z_X=Z_v/H$ and $Z_u|_X=Z_u-X_u Z_v/H$. These derivatives are integrable since $dX=H\,dv$ at fixed $u$ and $X_u$ is bounded. The only potential component remains $A_u$ because the one-form is $A_u du$. Reflect the coefficients and scalar across the graph as for the metric to obtain the stated extensions.

## 1.3 Horizon-data consequences

**CITED.** [Kehle and Van de Moortel, Strong cosmic censorship in the presence of matter](https://arxiv.org/pdf/2105.04604), opened, Section 3, Theorem A, Theorem III Part 1 in Section 4.5 and Proposition 6.6. The boundedness of $D_u\Psi$ is also their (6.53) in their exponent range. For their admissible characteristic data with $3/4<s\le1$, the theorem asserts divergence of the ray integral on all early rays for horizon profiles in their slowly decaying class $SL$ outside the exceptional set described there. The latter is described using an infinite-codimension linear subspace of the ambient profile space. This sense of genericity concerns free horizon data. The theorem also supplies explicit sufficient conditions, including $f\notin L^1$ and $0<|q_0 e|$ sufficiently small for fixed asymptotic parameters and mass. Their parameter in (3.6) gives $r_U/\Omega_H^2=-1/2$, while the charged file uses $-1/4$. In the convention $g=-\Omega_H^2dU\,dv+r^2\sigma$ replacing their parameter by half of it gives the latter ratio. Constants in decay estimates adjust, and the integral in statement 1 is invariant under increasing reparametrizations.

**PROVED.** In that theorem's divergence class, restricted to smooth data and the hypotheses of Section 1.1 here, the metric has a continuous $W^{1,1}$ crossing but no crossing has even an integrable scalar covariant derivative. This follows by applying the cited ray conclusion and Sections 1.1–1.2. For example take fixed $3/4<s\le1$, $m=0$, $r_+=2$, $e=1$, $q_0\ne0$ sufficiently small and $f(v)=\varepsilon v^{-s}\sin v$. Take the ingoing scalar constant as in Section 1.6 of the charged result, and $v_0$ sufficiently large for both data constructions. The amplitude is nonintegrable in absolute value by summing over fixed-length subintervals of each period on which $|\sin v|\ge1/2$. This example satisfies the explicit small-charge condition, as well as the sharp metric threshold in the charged result. The broader exceptional-set description has not been upgraded here to a generic assertion about spacelike data.
