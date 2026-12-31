# 33.0 Terminal scalar moments and a finite interval test

**PROVED.** Use the real spherical smooth model and (32.1) in [Section 32](ROUND3_MODES.md). Set $x_0=1$ by a choice of units. Take $0<\alpha<1$, $\delta=1-\alpha$, $\kappa_i=1-2\alpha+i\delta$, and first suppose no $\kappa_i$ vanishes. Let $m$ be the first nonnegative index with $\kappa_m>0$. Thus $m=0$ is allowed. At physical incoming label $v$ write $d=V-v$, $b_0(v)=b(0,v)$ in time notation. Define
\[
 R_t(v)=b(t,v)^2 J(t,v)/b_0(v)^2,\qquad
 T_t(\xi)=\left(\frac{b}{x_t^\alpha b_0}\right)^2
           \frac{a(H-3\mu)Q}{y^2 F}\bigg|_{v=V-x_t^\delta \xi},
 \qquad y=r/x_t.
\]
Here arguments $v$ in these formulas are original labels. The other occurrences of $y,z$ as radial fractions follow Section 30. Assume on a fixed small interval $0\le\xi\le\rho$ the functions $T_t$ have a uniform $C^m$ bound. Only this outer band of each cut needs derivative bounds. Choose $\rho$ so that this interval stays at $y\ge1/2$, possible by (32.1). Write $c_i(t)=\partial_\xi^i T_t(0)/i!$ for $i<m$.

## 33.1 Statement

**Theorem 33.** Every such incomplete solution satisfies the $m$ cancellation conditions
\[
 \frac{(-1)^i}{i!}\partial_v^i R_0(V)
       +\int_0^\infty x_s^{-\kappa_i}c_i(s)\,ds=0,\qquad 0\le i<m .
                                                                    \tag{33.1}
\]
Define a radial integration on a cut acting on functions of label by
\[
 (\mathcal B_t f)(y)=\frac{x_t\sqrt{F(t,y)}}y\int_0^y z
        \left(\frac{b_0(v_t(z))}{b(t,z)}\right)^2 f(v_t(z))\,dz .
\]
In particular $\mathcal B_t(d^i)=B_i$. For $t\ge L$ put
\[
 Z_L(t)=\int_{t-L}^t A(t,s)q(s)\,ds
       -\sum_{i<m}B_i(t)\int_{t-L}^{t+L} x_s^{-\kappa_i}c_i(s)\,ds .    \tag{33.2}
\]
The quantities in this formula use only the indicated cuts, the chosen label system and the scaling constants. For all sufficiently large $L$ and all $t\ge L$,
\[
        \|q(t)- Z_L(t)\|_{L^\infty_y}
                        \le C e^{-\eta L},\qquad
        \eta=\min_{0\le i\le m}|\kappa_i|.                          \tag{33.3}
\]
This permits an arbitrary number of high compactness intervals subject to the fixed positive $F_*$ gap of (32.1). In particular a sufficient exclusion test for this class is the single strict inequality
\[
    \limsup_{L\to\infty}\ \liminf_{D\to\infty}
            \frac{1}{D}\int_L^D\|Z_L(t)\|_{L^2_y}^2dt < F_*\alpha . \tag{33.4}
\]
Unlike (30.2) this is a test on the actual scalar field. It has no supremum over artificial concentrating inputs. It still requires knowledge of arbitrarily late regular cuts.

## 33.2 Cancellation at the terminal label

The integrating factor of 30.2 gives exactly
\[
 R_t(v)=R_0(v)+\int_0^t x_s^{-\kappa_0} T_s(d/x_s^\delta)\,ds,\qquad
                     q(t)=\mathcal B_t R_t .                     \tag{33.5}
\]
In (33.5) the same algebraic formula for $T_s$ is used on the entire cut where needed. We only apply Taylor estimates in the outer band. Each coefficient in (33.1) exists by absolute convergence, since $\kappa_i<0$ there.

For $0\le d\le\rho x_t^\delta$ subtract the polynomial $\sum_{i<m} C_i d^i$ whose coefficients are the left sides of (33.1). The error in $R_t$ is bounded by
\[
 C\left(d^m\left[1+\int_0^t x_s^{-\kappa_m}ds\right]
        +\sum_{i<m} d^i \int_t^\infty x_s^{-\kappa_i}ds\right)
 \le C' x_t^{-\kappa_0}.
\]
This follows by Taylor on all earlier cuts and smoothness of $R_0$ near $V$. If necessary decrease $\rho$ for the initial expansion. For $m=0$ use boundedness as the zeroth order error.

Suppose the first nonzero coefficient is $C_i$. On a fixed interval $y_0\le y\le y_1<1$ sufficiently close to one, $d$ is comparable to $x_t^\delta$ and at most $\rho x_t^\delta$ by $-d_y=x_t/b$. Thus $R_t$ there has constant sign for large $t$ and magnitude at least $c x_t^{i\delta}$ since $\kappa_i<0$. On this interval
\[
           (y Q)_y=x_t y J=x_t y(b_0/b)^2 R_t
\]
has the same sign and absolute value at least $c' x_t^{\kappa_i}$, which diverges. But $yQ$ has bounded $L^2$ norm by $M\le1$ and $F\ge F_*$. Indeed integrating the derivative between a point in the first quarter and one in the last quarter forces a difference tending uniformly to infinity. In each quarter a point with bounded absolute value exists by that norm bound. This contradiction proves (33.1).


## 33.3 A finite interval and resonance

On the whole $t$ cut, $d\le C x_t^\delta$ by (32.1). Take $L$ so large that $C e^{-\delta L}\le\rho$. Then the Taylor calculation is valid for $s\le t-L$ even for labels close to the current center. By (33.1) the polynomial coefficients of $R_{t-L}$ there are $-\int_{t-L}^\infty x_s^{-\kappa_i}c_i(s)ds$. For $t$ large enough the remainder relative to that polynomial is at most
\[
          C x_t^{m\delta} x_{t-L}^{-\kappa_m}.
\]
Indeed the initial Taylor remainder and integrated errors obey the preceding estimate with the integral stopped at $t-L$. Truncate each coefficient integral at $t+L$. The additional error is bounded by $C\sum_{i<m} x_t^{i\delta} x_{t+L}^{-\kappa_i}$. The operator $\mathcal B_t$ has sup norm at most $C x_t^{\kappa_0}$ by (32.1). Apply it to both errors. The first becomes $O(e^{-\kappa_m L})$ and the others $O(e^{\kappa_i L})$. The omitted recent integral in (33.5) gives precisely the first term of (33.2) by (30.1). This proves (33.3). Since $-\partial_t\log b(t,1)=\mu(t,1)/F(t,1)$, (32.1) implies
\[
             \int_0^D M^2dt\ge F_*(\alpha D-O(1)).
\]
The difference between $\|Z_L(t)\|_2^2$ and $M(t)^2$ is at most $C'e^{-\eta L}$ by (33.3) and $M\le1$. This proves the exclusion test.

**PROVED.** If instead $\kappa_j=0$, assume the same regularity with $m=j+1$. Conditions (33.1) still hold for $i<j$, and the primitive $\int_0^t c_j(s)ds$ must be bounded. For this proof keep the coefficient
\[
 D_j(t)=(-1)^j\partial_v^j R_0(V)/j!+\int_0^t c_j(s)ds
\]
in the polynomial on the outer band, without extending it to infinity. The remaining error after the lower coefficients and this term is again $O(x_t^{-\kappa_0})$. The estimate $|D_j(t)|\le C(1+t)$ makes this term negligible compared to any nonzero lower term, by exponential decay of $x_t^\delta$. The earlier contradiction removes all lower terms. If $|D_j(t)|$ were unbounded, along an unbounded subsequence the same derivative on the same fixed interval would have constant sign and magnitude tending to infinity, since $x_t^{\kappa_j}=1$. This proves the stated boundedness. The finite interval approximation without an additional coefficient is not asserted at resonance.

**PROVED sign obstruction.** For $\alpha>1/2$ the first moment includes the integral of a signed cubic source. For example initial $J(V)>0$ and $Q(H-3\mu)\ge0$ everywhere on the terminal ray are incompatible with (33.1). This sign obstruction follows immediately because the other factors are positive. 

**HEURISTIC limitation.** Proving generic failure of a moment requires varying the whole earlier development and the terminal label. Equation (33.4) is also only a necessary lower bound in its reversed form. For actual asymptotically self-similar dynamics the signed recent integral may indeed supply this much mass.


