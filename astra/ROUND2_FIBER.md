# 21.0 Exact genericity alternatives for one fixed past

**PROVED.** Use the model and small singular past of [Theorem 19](ROUND2_BALL.md). The topology on changes can be much stronger than the topology on the past. We distinguish explicitly when the past itself has that regularity.

## 21.1 The alternative

Use the constant-then-cutoff continuation of 19.1 as base point $f_*$. As in that section changes are in the physical exterior trace $\theta$, with zero extension through the past, converted by the fixed factor and translation to the space $X$ of 20.1. Let $Y$ be any real Banach space of such changes continuously included in $X$. Let $Z$ be the closure in $X$ of all incomplete data. Exactly one of the following holds.

1. $\mathcal N$ is finite on $Y$. Then some open ball in $f_*+Y$ consists of incomplete data.
2. Some $d\in Y$ has $\mathcal N(d)=\infty$. Then $Z\cap(f_*+Y)$ is relatively closed, nowhere dense and shy. Every affine line there parallel to $d$ meets $Z$ at most once.

Indeed $\mathcal N$ is the supremum of continuous seminorms, one for each fixed width, since the $X$ norm dominates the uniform norm. If finite, the closed sets $\{\mathcal N\le n\}$ cover $Y$. By Baire one contains a ball. Subtraction gives a bound $2n$ on a ball around zero, hence continuity by scaling. Apply 19.1 and continuity of the mass from 15.3. In case 2 two intersections on the same line would give a nonzero multiple of $d$ with finite seminorm by Theorem 19. A closed set meeting each such line at most once has empty interior. Uniform measure on a unit parameter segment of the line in direction $d$ assigns zero measure to every translate, proving shyness.

For $0<\beta<1$, take $Y$ to consist of changes in $X$ with $C^\beta$ norm on $[0,2y_*]$ in the exterior coordinate. Alternatively take $W^{1,q}$ there with $1<q<\infty$, $\beta=1-1/q$. Use the sum norm. Completeness follows by uniform identification of limits. The first alternative holds precisely when
\[
                 \sup_{0<z\le1} y(z)^\beta/K(z)<\infty.          \tag{21.1}
\]
In fact pointwise change is at most $C v^\beta$ times the norm by anchoring and, for the Sobolev case, Hölder's inequality. Conversely take $h=y(z)$ and use $h^\beta\psi(v/h)$ with a nonzero smooth function supported compactly in $(0,1)$. These changes have uniformly bounded norms by substitution, since the derivative $L^q$ scaling factor is $h^{\beta-1+1/q}=1$ in the Sobolev case. The $X$ cost is $O(h^\beta)$ as the foot has positive radius. The rms at width $h$ is a fixed positive multiple of $h^\beta$. Thus continuity requires (21.1). The proof works also for little Hölder changes, where the Hölder quotient tends to zero uniformly at short distances.

## 21.2 Realizing the transition

Use the past in 16.2–16.8 with any $T_1>10$, $T_{i+1}-T_i>10$. The condition $T_i/i\to\infty$ was used only for the final rate and roughness conclusions of 16.9. The remaining proof is unchanged. In particular $K(0+)=0$ by the infinite number of pulses and (19.1) holds for $e=C_P\epsilon$. To check the last bound there, in each finite approximation $j_x+C_*j=C_*\phi$ on the seam, with $C_*\ge0$, $j=0$ in the flat corner and $|\phi|\le C\epsilon$. The integrating factor gives $|j|\le C\epsilon$ and $|q|\le C'\epsilon$ in the notation of Section 16. Thus $|\theta_0|=K F_0|q|\le C'\epsilon K$ also in the limit.

Let $s_i=\exp(-T_i)$ and $y_i=s_i/K(s_i)$. The original free profile through the foot belongs locally there on the left to
\[
\begin{array}{ll}
 C^\beta &\Longleftrightarrow\quad \sup_i K(s_i)/y_i^\beta<\infty,\\
 W^{1,q},\ \beta=1-1/q &\Longleftrightarrow\quad
                   \sum_i (K(s_i)/y_i^\beta)^q<\infty .
\end{array}                                                     \tag{21.2}
\]
Here are the details. Write $z=-y>0$ in Section 16's coordinates, and $h(z)=2-V(-z)$ for physical distance to the foot in the original label. Then
\[
             b(1,-z)\asymp 1/K(z),\qquad h(z)\asymp y(z).
\]
Indeed at $2z$ the factor $b(2z,-z)$ is comparable to one by (16.1). From $2z$ to 1 the integrals of $C_*$ at $-z$ and zero differ by at most $C\epsilon^2$ by the first oscillation estimate of 17.2. On the seam $C_*=\partial_x\log(K F_0)$ and $K(2z)\asymp K(z)$. These computations pass on compact intervals away from $z=0$, since the normalized $\lambda$ and the negative-side $b$ converge there, and on the seam $K$ follows by integration from 1. Finally $h'=2b(1,-z)$ and $y'=(1-p_0^2)/K$. Both distances vanish at zero.

By (16.4) and the $\phi_y$ estimate of 16.5,
\[
       |\partial_z q(1,-z)|\le C K(z)/z.
\]
For the scalar term use $K(z)\ge c z^{e^2}$ with $\delta+e^2<1$. The derivative bounds are interpreted almost everywhere by integrating on compact subintervals before passing to the limit. There $b(1,-z)$ converges uniformly by 16.6 and $j,\phi$ converge uniformly. In physical distance the derivative of the free profile is therefore bounded by $C K(z)^2/z$.

Between $s_{i+1}$ and $s_i$, $K$ varies by a bounded factor since the interval contains only one pulse. Thus the Hölder condition on the right of (21.2) gives $K(z)\le C y(z)^\beta$ everywhere near zero. The physical derivative is bounded by $C h^{\beta-1}$. Integration gives the Hölder bound since $b^\beta-a^\beta\le(b-a)^\beta$ for $0\le a\le b$. For the Sobolev test the $q$th power integral on this interval is at most
\[
 C\int_{s_{i+1}}^{s_i}K(z)^{2q-1}z^{-q}dz
          \le C_q (K(s_{i+1})/y_{i+1}^{\beta})^q.
\]
Here $q$ in exponents is the Sobolev index. The profile is already absolutely continuous.

For the reverse implications work in the finite approximations with $N\ge i$. On the axis $x=z$ one has $j_y=-h_x$ in the field notation of 16.4. By the estimate on $h_{xy}$ in 16.3 and $\int_{-z}^0 b(z,y)dy=z$,
\[
 h_x(z,-z)=(z f_N(z))''+O(\epsilon^3/z).
\]
This derivative thus has fixed sign and magnitude at least $c\epsilon/s_i$ on a fixed nonempty fractional subinterval of $(s_i,2s_i)$, using the nonzero second derivative of $sP(s)$ somewhere. Multiplication by $b(z,-z)\ge1/2$ preserves the sign and order. Equation (16.3) adds only $O(\epsilon^3/z)$ to $b j_y$ in transport to $x=1$. For fixed $i$ take $N$ sufficiently large for the preceding comparison of $b(1,-z)$ to $1/K(s_i)$ on that interval. Hence $j$ has an increment of magnitude at least $c\epsilon K(s_i)$ across it. The scalar increment is $O(\epsilon s_i^{1-\delta}(1+T_i))=o(\epsilon K(s_i))$. Passing to the limit gives an increment of the free profile of at least $c'\epsilon K(s_i)$ on disjoint intervals of physical length comparable to $y_i$ for all sufficiently large $i$. The Hölder test is necessary. In the Sobolev case integration of the derivative and Hölder's inequality demand a cost of at least $c_q(\epsilon K(s_i)/y_i^\beta)^q$ on each such interval. This proves (21.2).

## 21.3 Consequences

If the past has the indicated Sobolev regularity, (21.2) forces failure of (21.1). The exceptional closure is shy in that Sobolev section. For a Hölder past, relative open incompleteness holds exactly when $K(z)\asymp y(z)^\beta$ near zero, since (21.2) controls one ratio and (21.1) the other.

In particular take $T_i=L i$ for $L>10$. The pulse integral of 16.9 gives $K(z)\asymp z^p$ with $p=c_P\epsilon^2/L$. The exact transition is $\beta_*=p/(1-p)$. Below it the Hölder section has open dense complete data. At equality there is a relative open ball of incomplete data, and the whole past really is $C^{\beta_*}$, by (21.2) and the uniform Lipschitz bounds away from the foot. Above it the past itself lacks that regularity. This is an obstruction to any proof of full Hölder genericity relying solely on perturbations after the terminal label.

