# 15.0 Constrained weak censorship and the size of an exceptional fiber

**PROVED.**

## 15.1 Results

Use the model and cited inputs of [Theorem 20](ROUND2_AC.md). Let $Y$ be its real vector space $X$ with any of the optional critical norms, before imposing an endpoint constraint. Let $E$ be the incomplete data in $X$ and $Z$ their closure in $X$.

**Theorem 15.**

1. On every nonempty closed affine subspace of finite codimension in $Y$, the complete data contain a relatively open dense set.
2. The same holds on each nonempty level of the limiting initial Hawking mass, with or without fixing the scalar value at infinity. The vertex scalar value is fixed throughout. Here we impose no other constraints.
3. Fix a past through a first exceptional label $V$ realized by some $f\in E\cap Y$. In the space of continuations preserving the past and the scalar limit, $Z$ is shy. A single compactly supported probability on the vector space of allowed changes gives zero mass to every translate of the bad section. A centered Gaussian law there with full support does the same. These laws may depend on the fixed past.
4. Through each $f\in E\cap Y$ there is a closed complemented copy of $\ell^1$ translated to $f$, preserving both end values, whose intersection with $Z$ consists of $f$ alone. The planes can be chosen disjoint for distinct such $f$.

These statements use $f=r\phi_v$ as linear coordinate. The bad section in the vector space of allowed changes is $\{z:f+z\in Z\}$. The probability statement does not randomize the first exceptional label.

## 15.2 Finite constraints

Let the section $S$ have codimension $m$ and let $f\in E\cap S$. Choose $m+1$ smooth functions $\chi_i$ supported on mutually disjoint compact subintervals of $(0,1)$, with each derivative having unit $L^2$ norm. In (20.1) replace $\chi$ by a linear combination with coefficient vector of Euclidean norm one. For each width choose that vector in the kernel of the map from the coefficients of the bump to the quotient by the direction space of $S$. This is possible by dimension. The derivative of the combination has mean zero and unit standard deviation. The bounds of 20.7 are uniform on the compact coefficient sphere. Use 20.6 in the ambient space $X$ to exclude $Z$. The bumps lie also in the finer space $Y$ with the estimates of 20.7. For fixed $\tau\ne0$, exclusion from $Z$ is uniform for small $h$. Otherwise pass to a convergent subsequence of vectors and repeat 20.6 with the limiting derivative in (20.4). Convergence on the scaled rectangle uses only uniform convergence of the derivatives. The contradiction is unchanged.

Thus $E\cap S$ lies in the relative closure of $S\setminus Z$, since $\tau$ can be arbitrarily small. As $Z_S=\overline{E\cap S}^{\,S}\subset S\cap Z$, this implies $S\setminus Z_S$ is open dense in $S$. We use the relative exceptional closure here.

## 15.3 Fixed mass

Let $M(f)=\lim m(0,v)$, which exists by 20.3. It is continuous in $X$ by compact convergence and the bound for the mass tail by $\int_L^\infty f^2$. Also $M=0$ forces $f=0$ since $F>0$ and $m_v=Ff^2$ initially. The zero profile is flat. For $a>0$ put $T_a f(v)=f(v/a)$. The initial constraint gives $M(T_a f)=aM(f)$ by uniqueness. The whole neutral system is invariant under multiplying radius, mass and both null coordinates by $a$, leaving the scalar unchanged. This follows by substitution in (20.3) and the constraints. Completeness is unchanged by the constant rescaling of affine lengths and normalized asymptotic time. Thus $T_a E=E$ and $T_a Z=Z$ by the homeomorphism in $X$.

The action is jointly continuous on $Y$. On the derivative and weighted $L^1$ pieces and the ordinary $L^p$ pieces this is strong continuity of dilation, obtained first for continuous functions supported away from zero and infinity by dominated convergence, then by density and local boundedness of dilation norms. For the fractional term apply the same argument on the quadrant to $(f(v)-f(w))/|v-w|^{2/p}$ in $L^p(dv\,dw)$ with the dilation factor $a^{-2/p}$. The norms are locally uniformly bounded, so joint continuity follows by the triangle inequality. The scalar endpoint integral is unchanged.

Given an exceptional datum of positive mass on the chosen level, use 20.6–20.7 to approximate by $f_j\notin Z$ in $Y$, preserving scalar endpoints. Take $a_j=M(f)/M(f_j)\to1$. Then $T_{a_j}f_j$ are still outside $Z$, converge in $Y$ and belong to the given mass level. As in 15.2, the relative complement of the relative exceptional closure is open dense.

## 15.4 An infinite-dimensional subspace

For a fixed exceptional past, all members of $Z$ with this past admit the same untrapped inner geometry by [Section 14.2](ROUND2_HIGHER.md). We first show that for every $n$ sufficiently large one can choose a width $\ell_n$ depending only on the past such that
\[
       {\rm sd}_{(V,V+\ell_n)}g\le 2^{-3n}
\]
for every $g\in Z$ agreeing through $V$ with $\|g\|_X\le n$. Use uniform probability in the original coordinate. Choose $A_n<V$ with $K_n=\kappa(A_n,V)$ small enough that $11K_n<2^{-3n-1}$ by 20.5. On $[0,A_n]\times[V,V+\ell]$ use the limiting equations in 20.6, retaining the entire bounded profile $g(V+\ell t)$ as top data. The first four fields differ from the inner trace by $O_n(\ell)$ because their $t$ equations have that factor. The initial mass increment is $O_n(\ell)$ since $\|g\|_\infty\le n$. The $u$ equations for $\lambda,m$ give $O_n(\ell)$ differences by the integral majorant estimate, and
\[
 \theta(A_n,V+\ell t)=g(V+\ell t)+\theta(A_n,V)-f(V)+O_n(\ell).
\]
Constants can depend on the chosen past and $A_n$. The uniform bounded range follows from the cutoff argument in 20.6 applied with bounded top values. No uniform modulus of continuity of $g$ is used. The transformed probability density on $[0,1]$ differs from one by $O_n(\ell)$ and $\kappa$ differs from $K_n$ by $O_n(\ell)$. By Theorem 1 on the untrapped extension from $A_n$, the standard deviation of $\theta/\kappa$ is at most 10 for sufficiently small $\ell$. Multiplying back by $K_n$ and changing density yields $\operatorname{sd} g\le10K_n(1+O_n(\ell))+O_n(\ell)$. This follows by minimizing over constants in weighted $L^2$, using the density lower bound and the uniform sup bound for $\theta/\kappa$ at fixed $n$. The required lower slice exists since the inner radius tends to zero. Choose $\ell_n<\ell_{n-1}/8$ sufficiently small, with first width less than $V$. Make identical choices on identical pasts by fixing one sequence for each such past.

Use a map $j(n)$ onto the positive integers taking each value infinitely often. Set $d_n=1$ for the first occurrence of each value and $d_n=2^{-n}$ otherwise. For $x\in\ell^1$ put
\[
 (P x)(v)=\sum_n d_n x_{j(n)}(v/V)\eta((v-V)/\ell_n),
\]
where $\eta$ is nonzero, smooth, compactly supported in $(1/2,3/4)$ with integral zero. The individual rescaled functions are bounded for each seminorm by 20.7. The series converges absolutely in each norm and preserves the endpoint integral. On each first-occurrence interval recover $x_j$ by the difference of two evaluations, one at a fixed rescaled point where $\eta\ne0$, the other at the left endpoint, divided by the known value of the rescaled function at the first point. The sum of absolute differences is bounded by total variation since the intervals are disjoint. This gives a continuous linear left inverse on $Y$, hence a closed complemented range.

For $x\ne0$ choose $j$ with $x_j\ne0$. On the interval $V+\ell_n(1/2,3/4)$ with $j(n)=j$ only the indicated term contributes. Its standard deviation there is at least $c\,d_n|x_j|$ for large $n$ by convergence of the rescaled shape to $\eta$. Minimizing over constants on the larger interval $(V,V+\ell_n)$ gives at least half this bound there. Thus it cannot be a difference of two bad limits sharing this past, since those have difference standard deviation at most $2^{1-3n}$ for all sufficiently large $n$. This proves the exclusion.

For distinct exceptional pasts with the same terminal label the planes cannot intersect because their restrictions through that label differ. For two different labels, agreement through the earlier label would identify its terminal prefix with a regular triangle of the later datum, contradicting vanishing versus positivity of $\lambda$ at that center point as in 20.4. For identical pasts the planes are parallel and the difference argument excludes intersection unless the base data coincide.

## 15.5 Probability on a fixed fiber

In the vector space of allowed changes vanishing through $V$ and with zero scalar endpoint integral, every translate of the closed bad section meets the line spanned by $P e_1$ at most once. Uniform probability on the unit segment of this line therefore witnesses shyness. The space is separable since it embeds via its norms into a countable product of separable $L^p$ spaces (including the fractional difference quotients), and is closed in the complete space $Y$. For a dense sequence $z_i$ choose positive $c_i$ with $c_i$ times each of the first $i$ seminorms of $z_i$ at most $2^{-i}$. The sum of $c_i z_i$ times independent standard real Gaussians converges almost surely in every seminorm by finite expected absolute sums. Add an independent Gaussian multiple of $P e_1$. The law is centered Gaussian by applying any continuous linear functional and summing the scalar variances. It has full support since any finite initial coefficients can be prescribed within positive tolerances with positive probability and a sufficiently late independent tail is small in finitely many seminorms with positive probability by the expectation bound. The span of the dense sequence is dense. Conditioning on all coefficients but the added one proves the assertion by the one-point property and Fubini.
