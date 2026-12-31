# 2.0 Sharpness of the logarithm on a characteristic rectangle

**PROVED.** This label covers Theorem 2 and its derivation.

## 2.1 Statement

**Theorem 2.** In the smooth, real, uncharged model and gauge of Theorem 1, among rectangles with $F>0$,
\[
 \limsup_{L\to\infty}\frac{D(R_0)}{wL}=\frac14 .
\]
Here the limsup is over all such rectangles with nonnegative inner mass. There is no genericity assumption. In the attaining sequence $2m/r$ tends uniformly to zero, and the physical initial width $\Delta r$ satisfies $\Delta r/w\to1$. The same examples can be continued, still untrapped, to $R=w$.

This rules out an upper bound $D(R_0)\le Cw$ from nontrapping on such a strip, even if it reaches $R=w$. The inner characteristic carries freely chosen data. There is no assertion that these data arise from a regular axis with a complete asymptotically flat end.

## 2.2 Construction before normalization

The upper bound follows by dividing Theorem 1 by $wL$. For the lower bound let $T\to\infty$, $B=\sqrt T\ge1$, $d=1/100$, $t=\log R\in[0,T]$, $v\in[0,d]$. Define
\[
 b(t)=[2(B+t)]^{-1/2},\qquad K(t)=\sqrt{(B+t)/B}.
\]
On $v=0$ prescribe $r=R$, $\zeta=b$. On $R=1$ prescribe $\theta=0$, $\kappa=1$, $m=1/(4B)$, and solve $r_v=1-2m/r$ with $r(1,0)=1$. The solution stays between 1 and $1+d$ by its derivative bounds. These edges meet at the small-radius end of the strip.

Here are details of existence. Solve in increasing $R$ for $(r,m,\kappa,\theta)$ by
\[
 r_R=a,\quad m_R=F\zeta^2/(2a),\quad
 \kappa_R=\kappa\zeta^2/(ra),\quad\theta_R=\kappa F\zeta/r,
\]
where at each $R$
\[
 a=\exp\int_0^v2\kappa m/r^2\,dv',\qquad
 \zeta=b+\int_0^v a\theta/r\,dv' .
\]
These are ordinary integral equations in the space of continuous functions on $[0,d]$ with the uniform norm. On bounded balls with $r,\kappa$ bounded below by positive constants the right sides are bounded and Lipschitz, by the product rule for differences, the integral norm bound $d$ and the mean value theorem. The exponential and its reciprocal have bounded arguments in this estimate. On a small closed ball about the starting data the integral map in $R$ preserves the ball for time length below radius divided by the bound. Its difference norm is bounded by length times the Lipschitz constant. Taking this product below $1/2$, the iterates have a summable geometric series of differences and converge uniformly to the unique solution. The same argument restarts with uniform length while these bounds persist on a finite interval.

For smoothness, in each $C^k_v$ norm the same local argument works by the ordinary differentiation rules. Inductively the $k$th derivatives enter the differentiated right sides at most linearly with bounded coefficients on finite intervals where the lower derivatives are bounded. The integrals defining $a,\zeta$ even gain a derivative. Thus the highest norm $N$ satisfies $N(R)\le C+C\int_1^R N(y)\,dy$, hence $N\le C e^{C(R-1)}$ by differentiating the right side. Uniqueness in the continuous norm identifies these solutions. Differentiating the evolution then supplies all $R$ derivatives.

For the constraints put $C_1=r_v-\kappa F$ and $C_2=m_v-\theta^2/(2\kappa)$. Differentiation gives
\[
 (C_1)_R=2a\kappa m/r^2-\kappa_R F+2\kappa m_R/r-2\kappa ma/r^2=0,
\quad (C_2)_R=-\frac{\zeta^2}{ar}C_2+\frac{m\zeta^2}{ar^2}C_1 .
\]
Indeed $F_v=-2m_v/r+2mr_v/r^2$, the terms $F\zeta\theta/r$ cancel in the second difference, and the $a_v$ term cancels the contribution of $\kappa F$ in $r_v$. Both defects start at zero, hence vanish. Section 1.2 now gives the full field equations.

## 2.3 Bounds independent of the length

Use a continuity argument with
\[
 F\ge1/2,\quad \tfrac12 K\le\kappa\le2K,\quad
 |\zeta|\le 2/\sqrt B .
\]
These hold strictly initially for large $B$. Since $m_R\ge0$ and $r(R,0)=R$, the constraints give
\[
 0<F\le1,\quad R\le r\le R+2dK,\quad
 1\le a\le \exp(2dK/R)<1.03 .
\]
We used $K\le\sqrt{1+t}\le e^t$. The evolution gives
$|\theta_t|\le4K/\sqrt B$, so $|\theta|\le4tK/\sqrt B$. Thus
\[
 |\zeta-b|\le 8d\,tK e^{-t}/\sqrt B .
\]
In particular $|\zeta|\le(1/\sqrt2+8d)/\sqrt B$ since $t\sqrt{1+t}e^{-t}\le1$ (use $e^t\ge1+t+t^2/2\ge t\sqrt{1+t}$ by squaring). By the inner mass equation $m(R,0)\le R/(4B)$. The constraint gives
\[
 0\le m/r\le1/(4B)+16d\,t^2 K e^{-t}/B=O(1/B).
\]
All implicit constants here and below are independent of $T,t,v$. Finally
\[
 |(\log(\kappa/K))_t|=|R\zeta^2/(ra)-b^2|
 \le C(1+t)^2 e^{-t}/B .
\]
Indeed $|R/(ra)-1|\le4dK e^{-t}$ by the bounds on $r,a$, and use $|\zeta-b|(|\zeta|+b)$ for the other difference. Integration from 0 gives $\kappa/K=1+O(1/B)$. These estimates strictly improve every bootstrap bound for sufficiently large $B$. For each finite $T$ all unknowns remain bounded with $r,\kappa$ bounded away from zero. The continuation argument therefore reaches $T$.

## 2.4 Reading the initial data

Since $Kb=1/\sqrt{2B}$,
\[
 |\theta_t-1/\sqrt{2B}|
 \le \frac C{\sqrt B}\left(B^{-1}+(1+t)^2e^{-t}\right).
\]
To see this, replace $\zeta$ by $b$ in $(R/r)\kappa F\zeta$ using the bound on $\zeta-b$, then use the estimates for $R/r,\kappa/K,F$. Consequently
$\theta(T,v)=T(1+o(1))/\sqrt{2B}$ uniformly. Change the outgoing parameter to
$V=\int_0^v\kappa(T,y)\,dy$. Then $\kappa$ and $\theta$ are both divided by $\kappa(T,v)$ and the mass is unchanged. The new length is $w=dK(T)(1+o(1))$. The initial profile in this gauge is
\[
 \theta_{\rm new}(T,V)=\frac{T}{\sqrt{2(B+T)}}(1+o(1)).
\]
Thus $D(e^T)=wT^2(1+o(1))/(4(B+T))$. We have $w\to\infty$, $\log w=o(T)$ and $L=T-\log w$. Restrict to $16w\le R\le e^T$, which lies in the constructed strip for large $T$, as does $R=w$. This gives the claimed limit. On the initial edge $dr/dV=F=1+O(1/B)$, proving the physical width assertion.
