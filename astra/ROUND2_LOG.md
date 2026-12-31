# 24.0 Incompleteness with vanishing compactness and continuous scalar

**PROVED.** Use the real spherical AC theory of [Section 18](ROUND2_ESCAPE.md). The distinction between power and logarithmic continuity in Section 23 is genuine.

## 24.1 Result

For $a>0$ put $\omega_a(h)=(\log(e/h))^{-a}$ on $0<h\le1$. On compact intervals use the uniform norm plus the supremum of $|g(v)-g(w)|/\omega_a(|v-w|)$ over distances at most one. The little space requires that quotient to tend uniformly to zero at small distances. Completeness follows by uniform convergence and passage of difference bounds to the limit. The little space is closed.

**Theorem 24.** For every $c>1/2$ there are exceptional pasts as in Section 19 with
\[
 K(x)\asymp(1+|\log x|)^{-c}.
\]
The initial profile on the left of the foot has modulus $O(\omega_{c+1/2})$. In $X$ with the additional little norm of order $c$ near the foot, a relatively open ball of continuations with this past has the following properties.

1. Future null infinity is incomplete. The terminal Doppler exponent diverges.
2. The scalar has a continuous limit, taken to be zero, at the missing point and $\mu=2m/r\to0$ there from the whole determined side.
3. The squared Ricci contraction is essentially unbounded in past neighborhoods of that point, using the representative of the weak Ricci tensor on the regular positive-radius side.

For $0<a<c$ the ambient exceptional closure is shy and nowhere dense in the corresponding fixed-past section with little norm of order $a$. In particular replacing $h^\beta$ by $\omega_c(h)$ in the little-modulus implication of 23.1 fails.

## 24.2 The past and its absolute continuity

In Section 16 take $T_i=L i$, $L>10$, and replace the coefficients of $P(x/s_i)$ and of the associated majorant by
\[
       e_i=\sqrt{c/c_P}\,(m_0+i)^{-1/2},\quad
       c_P=\int_1^2 s P'(s)^2 ds,\qquad m_0\ \text{large}.
\]
Here $m_0$ is a fixed integer unrelated to the mass. Use the past triangles $-x\le y\le0$ of the finite approximations. The estimates in 16.2, the reversed part of 16.3 and (16.4) use only a uniformly small upper bound on $A_N$, derivative bounds by that majorant and its power comparison. These hold by linearity of the bounds. In particular
\[
     |\phi|+|p|\le C A_N(x),\quad \mu\le C A_N(x)^2,\quad
     |j_y(x,-z)|\le C A_N(z)/(z b(x,-z)).
\]
The scalar bound follows from $|h(x,0)|\le C A_N(x)$, its change of order $A_N(x)^3$ and (16.2).

Write $n=\lfloor\log(1/z)/L\rfloor$. With constants allowed to depend on $c,P,L,m_0$,
\[
 A_N(z)\le C(1+n)^{-1/2}\exp(-\eta L(n-N)_+/2),\qquad
 K_N(z)\asymp(1+\min(n,N))^{-c}.
\]
For the first estimate use $(m_0+n)/(m_0+i)\le1+|n-i|$ for $i\le n$ and retain half the geometric exponential when summing. For the second integrate $(\log K_N)'=p_0^2/x$ on the terminal cone, where $p_0=x f_N'(x)$ in 16.2 notation. Each full pulse contributes $c/(m_0+i)$ and there is at most one partial pulse. Compare the harmonic sum with its integral. Normalize as in 19.1.

The proof of the first comparison in 21.2 gives $b_N(1,-z)\asymp1/K_N(z)$ uniformly in the truncation. It used only the integrated estimate for $C_*$ on $x\ge2z$ from 17.2, which uses the same majorant comparisons. For $x\ge\rho>0$ and $0<z<\rho/2$ the factor $b_N(x,-z)$ is comparable to $b_N(1,-z)$ with constants depending on $\rho$, by integrating $C_*$ on $[\rho,1]$. Consequently
\[
       |j_y(x,-z)|\le C_\rho z^{-1}(1+n)^{-c-1/2}.
\]
For $n>N$ the exponential above absorbs the polynomial ratio. This majorant is integrable for $c>1/2$. It replaces (16.5) and its use for uniform absolute continuity. The bound on $\phi_y$ of 16.5 is unchanged with the uniform amplitude bound in place of $\epsilon$.

Thus the compactness arguments in 16.5–16.7 on the negative half through the seam apply. The common integrable bounds for $b_N,\phi_y,j_y$ give absolute continuity uniformly on each compact prefix with $x\ge\rho$. The lower bound for $b_N(1,-z)$ gives uniformly Lipschitz inverse labels. The other first-order fields have the bounds in 16.6 away from $y=0$ and in the normalized coordinates of 16.7 up to $y=0$. The estimates for $a_x,h_x$ on this side come directly from 16.3 and 16.6. Hence the same diagonal limit solves the AC problem on strict triangles and on compact terminal segments. The initial profile is AC through the foot from the left and is $O(v)$ at the regular initial vertex. It belongs to the restriction of $X$. We have $\phi,\mu\to0$ uniformly on the past as $x\to0$. Since $K(0+)=0$, positivity of the limiting $r_v$ at a regular center is impossible. Condition (19.1) holds with arbitrarily small $e$ by increasing $m_0$, using the seam damping argument in 21.2.


## 24.3 Logarithmic modulus and curvature

Let $h$ now be distance to the foot on the left in the original top label. Section 21.2 gives $h\asymp z/K(z)$ and $dh/dz\asymp 1/K(z)$. In the finite approximation compare $j(x,-z)$ and $j(x,0)$ from $x=2z$ to 1. The initial difference is $O((1+n)^{-1/2})$ by the past bounds and (16.2) at $2z$. For the seam value use $|j(x,0)|\le\sup_{w\le x}|\phi(w,0)|$ from the damped equation with flat corner. The subtraction in 17.2, now with the second label zero, has the same oscillation bounds on $\Delta C_*,\Delta\phi$. The factor $q(x,0)$ in the source is bounded uniformly by the seam estimate. Thus the integral of the source after multiplication by $b(x,-z)$ is bounded by
\[
 C A_N(z)^2\int_{2z}^1 z x^{-2}(x/z)^{2\delta+3\eta}dx
                  \le C' A_N(z)^2.
\]
This follows by the two oscillation estimates in 17.2 and $C_*(x,-z)\le C A_N(x)^2/x$. Divide by $b_N(1,-z)$ and take the limit, fixing $z$ first. The scalar change on the top is $O(z^{1-\delta}(1+|\log z|))$ by 16.5. Therefore the free profile $g$ as a function of $h$ satisfies, with $d=c+1/2$,
\[
     |g(h)-g(0)|\le C\omega_d(h),\qquad
     |g'(h)|\le C\omega_d(h)/h .
\]
The derivative bound follows as in 21.2 from the bound for $j_y$ of 24.2 and the same $\phi_y$ estimate, since $\log(1/h)\sim\log(1/z)$. For two distances $0\le h'<h$ use the first bound when $h'\le h/2$. Otherwise integrate the second to obtain $C\omega_d(h)(h-h')/h$. This is at most $C'\omega_d(h-h')$ since $\tau(1+\log(1/\tau))^d$ is bounded for $0<\tau\le1$. Away from the foot use the local Lipschitz bounds of 16.6.

On a fixed fractional subinterval of pulse $i$ where $P'$ is bounded away from zero, $|p_0|\ge c' e_i$ and the change of $\phi$ is at least $c'' e_i$. On this interval $C_*(x,0)\le C e_i^2/x$ and $|q(x,0)|\le C e_i$ by damping from smaller scales. Hence $j$ changes by at most $C e_i^3$ there. Since $q=j-\phi$, some point has $|p_0 q|\ge c''' e_i^2$. In the coordinates of 16.2,
\[
              4(g^{-1}(d\phi,d\phi))^2=4F^2 p^2 q^2/r^4
\]
where $g$ in this display is the metric. At the selected points this grows at least as a positive constant times $e_i^4/s_i^4$. Continuity of the first-order fields on compact positive-radius pieces gives the same lower bounds up to a factor on open past neighborhoods. There the fields of 16.6 are locally Lipschitz. The Ricci formulas of 1.2 hold weakly since the base curvature uses only the mixed derivative of $\log(4ab/F)$, obtained by differentiating $(\log a)_y,(\log b)_x$ and $F_x$ in the opposite directions using (8), and $r$ has locally Lipschitz first derivatives. Pure derivatives of the radial factors in the constraints cancel as in 1.2. Thus $2d\phi\otimes d\phi$ represents Ricci there. This proves essential unboundedness without claiming classical curvature on the seam.

## 24.4 The entire family of exteriors

Take the constant-then-cutoff continuation of Section 19. Use the little norm of order $a$ on a fixed compact interval about the foot in addition to $X$ and keep the past fixed. On the exterior take for instance $[0,2y_*]$. Zero extension of changes through the foot preserves this modulus by monotonicity. Since $K(z)\asymp\omega_c(y(z))$ near zero, for $a=c$ the change norm bounds $\mathcal N$ continuously. Thus there is a relative open ball as in 19.1. For $a<c$ the changes $\omega_a(h)\psi(v/h)$ with $\psi$ as in 21.1 have uniformly bounded norm. Indeed for distances $d<h$ the cost is bounded by $C(d/h)\omega_a(h)/\omega_a(d)$, uniformly bounded by the logarithmic calculation of 24.3. For $d\ge h$ use monotonicity. Each smooth change is little. Their $\mathcal N$ is unbounded as $h=y(z)\to0$, so 21.1 proves shyness and nowhere denseness.

For any change in the indicated small ball with $a=c$, $E(v)=o(K(z(v)))$ by the little modulus. Let
\[
 \xi(w)=\sup_{0<t\le w}
  (|E(y(t))|/K(t)+|p_0(t)|+|\theta_0(t)|/K(t)+|\phi_0(t)|+\mu_0(t)).
\]
This tends to zero by the seam bounds. In 19.3 fix $v=y(z)$ and $z\le x$. The damped equation gives
\[
 |p(w,s)-p_0(w)|\le C X(w)(H(w)+\xi(w)),\qquad s\le v,\ w\ge x .
\]
Indeed $|E(s)|\le K(w)\xi(w)$, and the effect of damping on the initial value is at most $C X(w)|p_0(w)|$. The coefficient error of 19.3 multiplies $p_0(w)$. Thus the same subtraction gives, with $\alpha=1-2e^2>0$,
\[
 H(x)\le\xi(x)+C\int_x^1(z/w)^\alpha(H(w)+\xi(w))\,dw/w .
\]
Iteration with fixed $z$ bounds the result by $\xi(x)+C'\int_x^1(x/w)^\alpha\xi(w)\,dw/w$, since the original kernel has integral at most $1/\alpha$ and the iterated ordered integrals sum to an exponential. This tends to zero uniformly for $z\le x\to0$, by splitting at any fixed small $w$. Thus $p,\mu,\phi$ tend uniformly to zero there by (19.2), $\phi_v=\theta/r$, $vK(x)\le x$ and the seam limits.

On $x\le z\le d$ repeat 19.4 with the now vanishing diagonal bounds and $\xi(d)$ in place of the fixed small upper values. The integral kernel is unchanged. It gives $|\theta|/K(z)=o(1)$ and $|p|\le o(1)(1+\log(z/x))$ uniformly as $d\downarrow0$. Integrating $m_v$ from $y(x)$ to $y(z)$ gives $\mu=o(1)$ since $r\ge z/4$. Finally integrate $\phi_x=ap/r$ at fixed $v$ from $x=z$ using $a\le(3z/x)^{1/4}$ and integrability of $t^{-1/4}(1+\log(1/t))$ on $(0,1)$. This gives $\phi=o(1)$ throughout. It proves the claimed limits without asserting extendibility as a solution.

