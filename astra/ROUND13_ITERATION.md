# 134.0 Expansion forces locally bounded time separation

**PROVED under the inputs of [128](ROUND13_FLUX.md).** Work in any first Lipschitz exit box as there, including the orientation and initial slice assumptions. On an open subset $U$ of the spatial graph base suppose in distributions that
\[
                 \operatorname{div}_x J\ge c>0 .                 \tag{134.1}
\]
Then $\lambda$ is locally bounded on $U$. This includes smooth generator patches with expansion uniformly positive, by 128.3. It requires no generator coordinates and no differentiability of the graph beyond Lipschitz. In particular even a single infinite vertical value on that open is impossible. By 111 the remote branch therefore forbids every patch satisfying (134.1) at every first exit on the residual set there.

## 134.1 Multiplication at the missing graph

Take a smooth nondecreasing $b$ on the real line, zero up to $k$, one from $k+d$ onwards, with $k>1$, $0<d\le1$, and first and second derivatives bounded by $C/d$ and $C/d^2$ respectively, obtained by rescaling a fixed smooth step. Set $b(\infty)=1$. For every nonnegative smooth base test $\psi$ in $U$,
\[
            \int b(\lambda)J^i\partial_i\psi\,dx
                      \le -c\int b(\lambda)\psi\,dx .           \tag{134.2}
\]
Indeed at depth $v>0$ take $u_v(x)=\tau(f(x)-v,x)$. On a fixed compact support and for small positive $v$ this is locally Lipschitz. Denote the graph vector with spatial density components $J$ and time component $df(J)$ by $Z$. At almost every base point it is future null by 128.2 and uniformly bounded. At depth $v$, using the same chart components, $Z+C v\partial_t$ is future causal for some uniform $C$. The metric changes by $O(v)$ and $g(Z,\partial_t)=-\sqrt{|\det g|}$ at the graph. Hence for almost every $(x,v)$,
\[
                  J^i\partial_i b(u_v)\ \ge\
                    -C v\,\partial_t b(\tau)(f(x)-v,x).
\]
Here the derivative of $\tau$ on future causal vectors is nonnegative. The chain rule is applicable almost everywhere since flattening the graph preserves null sets by vertical translation and Fubini. Use $\psi b(u_v)$ in (134.1), allowed by nonnegative convolution approximation with convergence of first derivatives in $L^1$ and boundedness of $J$. The error is bounded by $C v\int_{\mathrm{supp}\,\psi}\partial_t b(\tau)(f-v,x)\,dx$ with the test norm absorbed in $C$. The integral without $v$ is integrable in depth by vertical monotonicity and boundedness of $b$. Choose good depths tending to zero along which the error tends to zero, possible since $1/v$ is not integrable. Bounded convergence proves (134.2).

Taking $k\to\infty$ with $d=1$ yields the same inequality for $\mathbf1_E$. By (128.1) the left side is then nonnegative. Thus $E$ has zero base measure on $U$.

## 134.2 A superlinear estimate

Work on concentric base balls in a fixed compact subbox of $U$, with radii $0<r<R\le1$. Set $Y(k,R)=|\{x\in B_R:\lambda(x)>k\}|$ with Euclidean volume. Smoothly cut off in time by a single function equal to one throughout the graph range with margins above and below, possible locally. Take $k$ above a fixed bound for $\tau$ in the regular lower transition and on the intervening compact bottom slab. In (128.3)–(128.4) use $b$ above with no truncation, and the time cutoff times a nonnegative spatial cutoff equal to one on $B_r$, at most one, supported in $B_{(r+R)/2}$ with derivatives up to order two bounded by $C(R-r)^{-2}$. Such cutoffs follow by mollifying the indicator of an intermediate ball. The normal integration proof applies verbatim since $b'\ge0$ and the differentiated weight has compact support. Use (134.2) for the boundary term. The bulk terms vanish below level $k$, and $\Box_g$ on the test is bounded by $C(R-r)^{-2}$ since the metric is Lipschitz. Thus
\[
 cY(k+d,r)\le C\big((R-r)^{-2}+d^{-2}\big)
        \int_{B_{(r+R)/2}}(f-F_k)\,dx.                          \tag{134.3}
\]
Here $F_k$ is the capped front in [108](ROUND11_FRONTS.md). Its gap is nonnegative, positive exactly on $\{\lambda>k\}$ by strict vertical increase. The gaps have uniformly bounded Lipschitz constants for high $k$ by (108.2) in both orders and the bounded normalized slopes, on shrinking the fixed box. Their heights are uniformly bounded by chart size.

If a gap has value $m>0$ at a point in the integration ball, it is positive throughout the ball there of radius $\min((R-r)/2,m/(2C_0))$ with $C_0\ge1$ a uniform Lipschitz bound. Thus $m\le C(R-r)^{-1}Y(k,R)^{1/3}$, using the uniform height bound if the first radius wins. Consequently
\[
       Y(k+d,r)\le C\big((R-r)^{-2}+d^{-2}\big)
                          (R-r)^{-1}Y(k,R)^{4/3}.              \tag{134.4}
\]

## 134.3 Finite termination in level

Fix the initial radius $R_0$ and take $R_j=R_0(1+2^{-j})/2$, $k_j=k_0+1-2^{-j}$. Write $Y_j=Y(k_j,R_j)$. Then $Y_{j+1}\le A8^j Y_j^{4/3}$ with $A\ge1$ independent of $k_0$ sufficiently large. Since $E$ is null, take finite $k_0$ so $Y_0\le A^{-3}8^{-9}$. Induction gives $Y_j\le A^{-3}8^{-9-3j}$. Hence $Y(k_0+1,R_0/2)=0$. The strict superlevel set is open since the vertical trace is the increasing limit of continuous functions on smaller compact boxes. It is empty. This proves the local bound and hence the assertion by 111.

**HEURISTIC limit.** This uses strict expansion on an open patch. A flat area current or a patch with negative divergence supplies no coercive term in (134.3). Even bounded separation on one patch only forces the compact-shadow alternative on a subopen under the failure assumption of 111. It does not restore the full development.
