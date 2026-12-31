# 43.0 Sharp matter regularity for the global charged-geometry problem

**PROVED under the inputs of 42.** Use the data, charts, hypotheses and cited inputs of [42](ROUND4_ORLICZ.md). Require a continuous extension of the scalar in addition to a continuous extension of the metric with locally integrable weak first derivatives. Impose no equations on the added set.

## 43.1 Theorem

Such extensions with scalar weak gradient locally in the Orlicz class of $\Phi$ exist exactly when
\[
           \int_0^{e^{-10}}\Phi(c B_4(t))\,dt<\infty
\]
for some $c>0$, with $B_j(t)=t^{-1}\log^{-j}(1/t)$ as in 42. In particular the power-log threshold for the gradient is $\alpha<3$. The optimal local scalar modulus among these metric extensions has order $\log^{-3}(1/\epsilon)$. One can achieve it, but no extension achieves little-oh of it locally everywhere. In particular no positive Hölder index is possible.

## 43.2 Proof

**CITED, opened.** Use [Li](https://hexagonmath.org/pdf/2612.01235v1), proof of Proposition 5.1 using Luk–Oh I (10.1), (10.4)–(10.7) and Lemma 10.4. These supply the integrable envelope for $\sup_u|\phi_V|$ on the compact strip and the tangential envelope (2.12). We use also the first part of the proof of Li's Lemma 2.11 including the rotation estimate in Lemma 2.2.

On the strip of 42.3, $r_u$ is uniformly bounded by integrating $(rr_u)_V=-a(1-e^2/r^2)/4$ from a fixed regular section. Then $(r\phi_u)_V=-r_u\phi_V$ gives a uniform bound on $\phi_u$. Start at the early ray with $|\phi_V|\asymp B_4(1-V)$ and a fixed sign at late times by Theorem 41 and the compactification. On a compact interval joining this ray to any selected substrip, $(r\phi_V)_u=-r_V\phi_u$ gives an additive error $O(B_8(1-V))$ in $r\phi_V$. This is lower order. Hence the sign and two-sided bounds hold throughout after shortening the collar.

For any candidate extension choose the positive-measure crossing family of 42.3. On almost every selected vertical, proper time and chart time are comparable and the unit tangent $T$ has integrable acceleration by metric compatibility and Fubini. For clarity, with $A=\nabla_T T$ the rotational Killing momenta $J_i$ satisfy $|TJ_i|\le (r^2+J_i^2)^{1/2}|A|$ by projecting the rotational fields to $T^\perp$. Hence $q=\sum_i J_i^2/r^2$ is bounded linewise by Gronwall. This is the squared length of the angular velocity. Set $b=-g(\partial_u,T)=a T(V)/2$. The proof of Li's Lemma 2.11 gives
\[
 |T\log b|\le 2H_0(u)T(u)+|A|,\qquad
 H_0(u)=\sup_V(|\partial_u\log a|+|\partial_u\log r|).
\]
The right hand side is integrable since $u$ is increasing and $H_0$ integrable. Thus $T(V)$ is bounded above and away from zero. Also $2b T(u)=1+q$ bounds $T(u)$. By countable exhaustion use a positive measure subfamily with uniform constants and common terminal chart thickness. If $\epsilon$ is chart time to the endpoint then $1-V\asymp\epsilon$. Since the tangential term stays bounded and the scalar is spherical,
\[
              |T\phi|\asymp B_4(\epsilon)
\]
with constant sign on a uniform tail. The chart gradient therefore has at least this order there. Integrating over these verticals proves necessity by Fubini. Integration to the endpoint with constant sign gives a scalar increment comparable to $\log^{-3}(1/\epsilon)$, proving the modulus obstruction.

In the affine chart of 42.4 use coordinates $(u,z)$ with $z=X_\infty-X$, for the estimate only. This is a locally bi-Lipschitz change with bounded first derivatives. Both scalar derivatives are bounded by $C(1+B_4(z))$ by substitution, and the limit exists uniformly by integration in $z$. Reflect the scalar as in 42.4. The same cancellation across the graph proves the weak derivative assertion and sufficiency. To estimate the modulus, join two points at distance $\epsilon$ on the same side by first moving each normally to at least depth $\epsilon$ if needed, then equalize the depths at the larger one and join tangentially. Each normal move costs at most $C\int_0^{2\epsilon}(1+B_4(t))dt$ by monotonicity near zero. The tangential move costs at most $C\epsilon(1+B_4(\epsilon))$. Reflection reduces the opposite-side case to this one, with distance no larger. This proves the upper modulus. The integral test is evaluated by the same substitution as in 42.4.
