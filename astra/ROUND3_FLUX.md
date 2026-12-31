# 31.0 An amplitude flux identity and the distinction between full rays and subsegments

**PROVED.** We work with smooth spherically symmetric real massless scalar fields, $\mathrm{Ric}=2d\phi\otimes d\phi$, zero cosmological constant, on regular untrapped characteristic regions from an outgoing cone with regular center. There is no genericity hypothesis.

## 31.1 Statements

Use the gauge $r(0,v)=v$, $u=v$ on the axis. Write $\lambda=r_v>0$, $a=-r_u>0$, $F=1-2m/r>0$, $\alpha=\partial_v(r\phi)/\lambda$, $q=\alpha-\phi$ and $K=-\log\lambda$. Prescribe $\alpha(0,v)=s h(v)$ with $s\ge0$ and $h$ smooth and constant near zero. In particular $r\phi_v(0,v)=s(h(v)-v^{-1}\int_0^v h(w)dw)$. Adding a constant to $\phi$ leaves $K$ unchanged. All amplitude comparisons hold in these initial coordinates.

**Theorem 31.** The following assertions hold.

1. For any $0<U\le V$ and any such solution on $0\le u\le U$, $u\le v\le V$, the flux identity (31.1) below holds. The entire nonlinear correction in that identity is nonnegative.
2. For every finite $S$ and fixed $V>0$, the sharp inequality
\[
               s\partial_s K(U,V)\ge2(\exp K(U,V)-1)
\]
holds for $0\le s\le S$ and all sufficiently small $U\ge0$, with the same length for all these amplitudes. It is strict for $sU>0$ unless $h$ is constant on $[0,V]$.
3. For each fixed $U>0$ and nonzero compactly supported $h$, the strict sharp inequality holds for all sufficiently large $V$ and all sufficiently small $s>0$. The two thresholds can be chosen independently.
4. There is nevertheless a smooth compactly supported profile and two positive amplitudes $s_1<s_2$ for which $K(U_2,V)-K(U_1,V)$ is strictly smaller at $s_2$, with $0<U_1<U_2<V$. The amplitudes can be taken in the regular small-data range of Theorem 7. This refutes ordering of the additional blueshift acquired between arbitrary cuts. It does not refute ordering of $K$ from the initial cone.

## 31.2 Exact identity

Put
\[
 D=a/F,\quad Y=2mD,\quad W=-\partial_u\lambda,\quad
 b=\min(v,U),\quad r_b=r(u,b),\qquad
 S(u,v)=\int_v^V\lambda\alpha^2(u,t)\,dt .
\]
Here $S(u,v)$ denotes an integral independent of the amplitude bound in part 2. In this file $W$ differs from the linearized quantity of Section 28. On the integration region $\mathcal T=\{0\le u\le U,\ u\le v\le V\}$ we have
\[
\begin{split}
 \int_0^U [Y+ar\phi^2](u,V)\,du
   &=s^2\int_0^V \min(t,U)h(t)^2dt\\
   &\quad+\iint_{\mathcal T} W\big[(r+r_b)q^2+(r-r_b)\phi^2
                   +\mathbf1_{v>U} S(u,v)\big]\,dv\,du . \tag{31.1}
\end{split}
\]
In particular for $U=V$ the correction becomes $2\iint_{\mathcal T}Wr q^2$. The left side includes a scalar boundary term.

The equations of [7.2 and 7.5](LEMMA_7_VERTEX.md) imply
\[
 D_v=\lambda D q^2/r,\quad Y_v=\lambda D q^2,\quad
 a_v=W=\lambda Y/r^2,\quad
 \alpha_u=W q/\lambda,\qquad
 (\lambda\alpha^2)_u=W(q^2-\phi^2).
\]
For the last identity use $2\alpha q-\alpha^2=q^2-\phi^2$. Positivity of $Y$ follows from its zero axis value and the second identity. Also
\[
 D=a+Y/r=\lambda(u,u)+\int_u^v W(u,w)dw+Y/r.
\]
Since $(r\phi^2)_v=\lambda(\alpha^2-q^2)$,
\[
 \int_v^V\lambda q^2(u,t)dt
      = S(u,v)+r\phi^2(u,v)-(r\phi^2)(u,V).
\]
With $E(u)=S(u,u)$ integrate $Y_v$ after substituting the formula for $D$. Reversing the two radial integrals and using the last display gives
\[
 (Y+ar\phi^2)(u,V)=\lambda(u,u) E(u)
               +\int_u^V W[r(q^2+\phi^2)+S(u,v)]\,dv .
\]
In particular the boundary coefficient is $\lambda(u,u)+\int_u^V W=a(u,V)$.

Integrate this equality in $u$. In the first term expand $\lambda(u,u)=1-\int_0^u W(w,u)dw$, which subtracts $\iint_{\mathcal T}W\mathbf1_{v\le U} E(v)dvdu$. Integrating $(\lambda\alpha^2)_u$ from zero and reversing the integrations gives
\[
 \int_0^U E(u)du=s^2\int_0^V \min(t,U)h(t)^2dt
          +\iint_{\mathcal T} W (b-u)(q^2-\phi^2)\,dvdu .
\]
For $v\le U$ there remains the difference
\[
 S(u,v)-E(v)
   =-\int_u^v dx\int_v^V W(x,t)(q^2-\phi^2)(x,t)\,dt.
\]
Inside the double integral against $W(u,v)$ this produces, for each $(x,t)\in\mathcal T$, a subtraction with coefficient
\[
 \int_x^{\min(t,U)}dv\int_0^x W(u,v)du
     =\int_x^{\min(t,U)}(1-\lambda(x,v))dv
     =\min(t,U)-x-r(x,\min(t,U)).
\]
Thus the coefficient $b-u$ above is replaced by $r_b$, proving (31.1). The changes of order use continuous integrands on compact domains, with $W=O(r)$ at the regular axis. Nonnegativity follows from $W\ge0$ and $r\ge r_b$.

## 31.3 Amplitude parameter and uniform short rays

Write $z=s^2$ and set $\alpha=sH$, $\phi=s\Phi$, $q=sQ$, with $\Phi$ the running $\lambda$-weighted mean of $H$ and $Q=H-\Phi$. The scaled equations extend to $z=0$:
\[
 D=\lambda(u,u)\exp\int_u^v z\lambda Q^2/r,\qquad
 Y=z\int_u^v\lambda D Q^2,\quad
 \lambda_u=-\lambda Y/r^2,\quad H_u=YQ/r^2 .
\]
Here $H(0,v)=h(v)$. On any fixed initial interval $[0,V]$ the solutions exist for a common short $u$ interval for $z$ in a compact interval $[0,S^2]$, and depend smoothly on $z$ in slice $C^1$. Indeed use the fixed-interval averaging construction in 7.3. Both $Q^2/r$ and the quotient $r^{-2}\int_u^v\lambda D Q^2$ are smooth operations in the two slice functions for $\lambda$ bounded away from zero. For the latter write it as
\[
 (\mathcal A\lambda)^{-2}
 \int_0^1 t\,(\lambda D Q^2/(w-u))\big|_{w=u+t(v-u)}dt,
\]
using the bounded bilinear product divided by $w-u$ proved in 7.3. Thus the right sides and all function and parameter derivatives are bounded uniformly on a small ball about the initial pair, for the indicated compact parameter range. Integration in $u$ on a sufficiently short interval maps the ball to itself and has Lipschitz constant less than $1/2$. Difference quotients in $z$ converge to the differentiated integral equation by the same contraction bound and uniform Taylor remainders. Repeating gives higher derivatives. The positive $F$ on the initial ray and its uniform lower bound follow from $F=a/D$ and $a(0,v)=1+\int_0^v W(0,w)dw\ge1$ with $D$ bounded. Shrink the interval for the other regular signs. On larger compact triangles in the small-data range the same argument applies in finitely many steps by 7.3–7.4.

The sharp inequality for $s>0$ is equivalent at each cut to
\[
                  \partial_z\big[(1-\lambda)/z\big]\ge0.
\]
In fact after multiplying the original inequality by $\lambda/2$ it reads $-z\partial_z\lambda\ge1-\lambda$. Put $Q_0(t)=h(t)-t^{-1}\int_0^t h$, $E_0(t)=\int_0^t Q_0(w)^2dw/w$. At $u=0$,
\[
 \partial_z(W(0,V)/z)
    = V^{-2}\int_0^V E_0(t)\exp(zE_0(t))Q_0(t)^2dt.
\]
If $h$ is nonconstant through $V$, $Q_0$ cannot vanish identically, since the derivative of its defining mean is $Q_0(t)/t$. Hence the integral is positive even at $z=0$ and bounded below uniformly on $[0,S^2]$. Continuity of $\partial_z(W/z)$ from the scaled equations gives strict positivity on a common short $u$ interval. Integrating from 0 to $U$ proves part 2. At $s=0$ the original inequality is equality. Constant data give the flat solution.


## 31.4 Sharp comparison at large terminal radius for bounded outgoing time

Fix $U>0$ and a nonzero compactly supported $h$. Choose $z_0>0$ small enough for Theorem 7 with margin for $0\le z\le z_0$ on every compact triangle. We give uniform bounds on the strip $0\le u\le U,\ v\ge T_0$, where $T_0>2U+1$ is beyond the support of $h$. Constants below may depend on $h,U,z_0$. Introduce
\[
   \Theta=r\Phi_v,\quad Z=r\Phi_u,\quad \mathcal M=m/z,\qquad F=1-2z\mathcal M/r.
\]
At $z=0$ use the smooth limits from 31.3. In particular $\mathcal M=Y/(2zD)$. The equations are
\[
\begin{aligned}
 r_v&=\lambda,\quad a_v=-\lambda_u=\frac{2z a\lambda\mathcal M}{r^2 F},\\
 Z_v&=a\Theta/r,\quad \Theta_u=-\lambda Z/r,\qquad
 \mathcal M_u=-F Z^2/(2a),\qquad
 \mathcal M_v= F\Theta^2/(2\lambda).
\end{aligned}
\]
At $u=0$, $\Theta=Q_0$, $Q_0(v)=O(1/v)$ on the tail and $\mathcal M(0,v)\le \frac12\int_0^\infty Q_0^2$. The last bound follows by integration from radius zero. By monotonicity this bounds $\mathcal M$ on the entire strip. From Theorem 7, $r\ge v/4$, $F,\lambda\ge1/2$. Integration of $(\log a)_v=O(v^{-2})$ gives upper and lower bounds on $a$. Consequently $\lambda=1+O(v^{-2})$ by integration in $u$ and $r=v+O(1)$ by $r_u=-a$.

For $P(v)=\sup_{u\le U}|Z(u,v)|$ the $\Theta_u$ equation gives $|\Theta|\le C(1+P(v))/v$. Thus
\[
 P(v)\le C+C\int_{T_0}^v(1+P(t))t^{-2}dt .
\]
The exponential integral bound gives $P=O(1)$ and $\Theta=O(1/v)$. Integrating $\Phi_u=Z/r$ from the initial mean gives $\Phi=O(1/v)$, hence $Q=\Theta/\lambda=O(1/v)$ and $H=\Phi+Q=O(1/v)$.

We need the same bounds for parameter derivatives, with the derivative of $r$ only $O(1)$ and that of $\lambda$ of order $O(v^{-2})$. All derivatives below exist on compact pieces by 31.3. On the initial ray $\partial_z\mathcal M$ is uniformly bounded by differentiating $\mathcal M_v=(1-2z\mathcal M/v)Q_0^2/2$ and integrating on the tail, using the integrability of $Q_0^2/v$. Write $R,L,N,B$ for the suprema in $u$ at fixed $v$ of $|\partial_z r|,|\partial_z\lambda|,|\partial_z\mathcal M|,|\partial_z a|+|\partial_z Z|$, respectively. The product rule gives $|\partial_z F|\le C(1+N+R/v)/v$. Differentiating the three $u$ equations above and integrating over the bounded interval yields
\[
 N\le C(1+B+N/v+R/v^2),\quad
 L\le C v^{-2}(1+B+N+L+R/v),\quad
 |\partial_z\Theta|\le C v^{-1}(B+L+R/v).
\]
The constants use only the undifferentiated bounds and the initial derivative bound. Increase the lower cutoff to a fixed $T_1\ge T_0$ to absorb $N/v$ and $L/v^2$. Substituting in the differentiated $v$ equations for $r,a,Z$ gives
\[
 R(v)+B(v)\le C_1+C\int_{T_1}^v(1+R(t)+B(t))t^{-2}dt .
\]
The finite $C_1$ comes from 31.3 on the new entry cut. This proves the required bounds, including those for $\partial_z\Phi,\partial_z Q,\partial_z H$ by their expressions above.

Let $\mathcal C(z,V)$ denote the correction integral in (31.1) divided by $z^2$, using the scaled fields also at zero. Thus its integrand is
\[
 \frac Wz\left[(r+r_b)Q^2+(r-r_b)\Phi^2+
            \mathbf1_{v>U}\int_v^V\lambda H^2dt\right].
\]
On the tail $W/z=2a\lambda\mathcal M/(r^2 F)$ and its $z$ derivative are $O(v^{-2})$. The bracket and its derivative are $O(v^{-1})$. On the remaining compact region the inner integral and its derivative are bounded uniformly even as $V$ increases by the integrability of the tail. All other factors are bounded there by 31.3. In particular the removable quotient $W/z$ is regular also at the axis. Hence $|\partial_z\mathcal C|\le C$ uniformly for $V\ge T_1$. At $z=0$, $W/z$ on the initial cone is $v^{-2}\int_0^v Q_0^2$. This and $Q_0(v)^2$ are simultaneously positive on an interval of positive radii because $h$ is nonconstant. By continuity a compact rectangle inside $0<u<U$, $v>u$ has a strictly positive lower bound on $(W/z)(r+r_b)Q^2$ at zero amplitude. Thus $\mathcal C(0,V)\ge c_0>0$ for all $V$ sufficiently large, since the other terms are nonnegative.

Finally $V^2(1-\lambda(U,V))/z$ equals
\[
 \int_0^V \min(t,U)h(t)^2dt+ z\mathcal C(z,V)
  +\int_0^U \left[\left(\frac{V^2\lambda}{r^2}-1\right)\frac{Y}{z}
                        -ar\Phi^2\right](u,V)\,du .
\]
The last integral and its $z$ derivative are $O(1/V)$ by the strip estimates, since $Y/z=2\mathcal M a/F$. Its derivative therefore cannot defeat $\mathcal C+z\partial_z\mathcal C\ge c_0-2Cz$ for large $V$ and sufficiently small $z$. This proves part 3, including positivity of the quartic coefficient of $1-\lambda$ at those endpoints.

## 31.5 Failure of ordering on subsegments

Take $0<a_0<b_0$ and a nonzero smooth nonnegative profile $h_0$ compactly supported in $(a_0,b_0)$. For $0\le w\le b_0$ write
\[
 n_w=\int_w^{b_0}h_0,\qquad L_w=\int_w^{b_0} h_0^2 .
\]
For the profile $h_0$ let $A(t)$ be the first $z$ derivative of $H(u,t)$ at zero, for $b_0\le u\le t$, $t>b_0$. It is independent of $u$ and equals
\[
       A(t)=-\int_0^{b_0}
        \left(\frac{L_w n_w}{(t-w)^3}-\frac{n_w^3}{(t-w)^4}\right)dw .
\]
Indeed at zero amplitude $r=t-w$, $\lambda=D=1$, $H=h_0$ and $Q(w,t)=-n_w/(t-w)$ for $t>b_0$, zero when $w>b_0$. The identity $(r\Phi^2)_v=\lambda(H^2-Q^2)$ gives $(Y/z)(w,t)=L_w-n_w^2/(t-w)$ there at zero for $w\le b_0$. Differentiate $H_u=YQ/r^2$ and integrate in $u$ to obtain the formula. For $t>2b_0$ we have $A'(t)>0$ since $n_w^2\le (b_0-w)L_w$ and $3(t-w)>4(b_0-w)$, with $n_wL_w>0$ on a set of positive length.

Choose a smooth cutoff $\chi$ supported compactly in $(b_0,\infty)$, equal to one on $[2b_0,4b_0]$. Set $h_\delta=h_0-4\delta^2\chi A$, understood to equal $h_0$ below the support of the cutoff. This is one fixed profile for each small fixed $\delta>0$. Set $U_1=2b_0$, $U_2=3b_0$, $V=4b_0$. On $U_1\le u\le U_2,\ u\le t\le V$ and for both $s=\delta,2\delta$, we have
\[
 H(u,t)=(s^2-4\delta^2)A(t)+O(\delta^4).
\]
This is the first Taylor expansion in $(z,\delta^2)$ from 31.3, whose smooth dependence argument applies also to the auxiliary coefficient of the cutoff in the data. At $z=0$, $H=h_\delta$ exactly. Similarly $\lambda=1+O(\delta^2)$, $D=1+O(\delta^2)$ and $r=(t-u)(1+O(\delta^2))$. Thus the scaled $Q$ has the expansion with $A(t)$ replaced by
\[
              A(t)-\frac{1}{t-u}\int_u^t A(w)dw ,
\]
including the continuous zero limit on the diagonal. The estimates are uniform, since replacing the normalized $\lambda$ weight by uniform measure changes the mean by at most $C\delta^2$ times the supremum of the integrand.

By $K_u=Y/r^2$ it follows that
\[
 K(U_2,V)-K(U_1,V)=s^2(s^2-4\delta^2)^2\,C_A+O(\delta^8),
\]
where
\[
 C_A=\int_{U_1}^{U_2}\frac{du}{(V-u)^2}
           \int_u^V\left(A(t)-\frac1{t-u}\int_u^t A(w)dw\right)^2dt>0 .
\]
Strict positivity follows from strict increase. The increment at $\delta$ is $9C_A\delta^6+O(\delta^8)$, whereas at $2\delta$ it is $O(\delta^{10})$ directly by squaring the $O(\delta^4)$ remainder for $Q$. This proves part 4. The supremum of $t|h_\delta'(t)|$ is bounded uniformly, so Theorem 7 applies on every finite triangle for $0\le s\le 2\delta$ with $\delta$ sufficiently small. Thus the reversal occurs in a regular regime. The construction compares increments, and the earlier part of the same ray has not been canceled.


