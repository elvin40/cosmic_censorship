# 6.0 A criterion on characteristic data

**PROVED.** This label covers the theorem and its consequences.

## 6.1 Data and theorem

Use the uncharged real massless model of 1.1. No genericity condition is needed. Take $V>0$. Give smooth functions $r,m,\kappa,\theta$ on $R=R_0$, $0\le v\le V$, with $r(0)=R_0>R_b>0$, $\kappa>0$, $r_v=\kappa F>0$ and $m_v=\theta^2/(2\kappa)$. Here $F=1-2m/r$. Give a smooth function $b(R)$ on $[R_b,R_0]$ for $\zeta(R,0)$, with $r(R,0)=R$. Require the solution of
\[
 m_0'(R)=(1-2m_0/R)b(R)^2/2,\qquad m_0(R_0)=m(R_0,0)
\]
to be nonnegative on that interval. This is the inner mass. An additive constant for the scalar can be fixed freely.

**Theorem 6.** Set $d=r(R_0,V)-R_0$ and $D=m(R_0,V)-m(R_0,0)$. If (5) fails for some $\epsilon>0$ with $c=R_b/d$, then the characteristic evolution contains a strictly trapped sphere by $R=R_b$. The same holds if $R_b=16w$ where $w=\int_0^V\kappa(R_0,v)\,dv$ and the standard deviation of $\theta/\kappa$ on the initial edge with probability measure $\kappa\,dv/w$ exceeds 10.

## 6.2 Proof

Use the ordinary evolution of 2.2 with the present $b$ in place of its function of $\log R$, and integrate in decreasing $R$. It applies in either direction since the same local contraction uses absolute interval length. The constraints start at zero and propagate by the same homogeneous equations. The inner trace has $a=1$, hence $r=R$ and the prescribed mass by uniqueness. While the solution is smooth with $r,\kappa>0$, $a$ is positive by its exponential formula.

Suppose no strictly trapped sphere occurs. Then $\lambda\ge0$ throughout the existing solution, since $r_u=-a$. With $K=\max_v\kappa(R_0,v)$ the constraint and evolution give
\[
 \kappa\le K,\quad R_b\le R\le r\le R_0+KV,\quad
 0\le m\le r/2,\quad 1\le a\le \exp(KV/R_b).
\]
Indeed $m\ge m_0$ by the constraint, so $F\le1$ and $0\le\lambda\le K$. For each $R$,
$\int_0^V\theta^2\,dv\le2K[m(R,V)-m_0(R)]\le K(R_0+KV)$.
Thus integrating $\zeta_v=a\theta/r$ and applying Cauchy–Schwarz bounds $|\zeta|$ by $\sup|b|+\exp(KV/R_b)\sqrt{VK(R_0+KV)}/R_b$. The equations $(\log\kappa)_R=\zeta^2/(ra)$ and $\theta_R=\lambda\zeta/r$ now uniformly bound $|\log\kappa|$ and $|\theta|$ by their initial suprema plus finite constants. In particular $\kappa$ stays bounded away from zero. The uniform restart and derivative argument in 2.2 reaches the closed rectangle, including the lower edge. This argument did not divide by $\lambda$ and so includes marginal spheres.

Apply Theorem 5 to that rectangle. For the second criterion instead change parameter to $\int_0^v\kappa(R_0,y)\,dy$. The transformed $\theta$ on the top is $\theta/\kappa$, with normalized Lebesgue measure precisely the measure in the statement. Apply Theorem 1. Either violation is a contradiction.

## 6.3 Asymptotic consequence

Fix $c>0$ and $\alpha>1/4$. For sufficiently small $\delta=d/(R_0+d)$, if data are supplied down to $R_b=cd$ as above, then
\[
 \frac{D}{R_0+d}\ \ge\ \alpha\,\delta\log(1/\delta)
\]
suffices for a trapped sphere. Indeed (5) with $\epsilon=1/(1+S)$ gives an upper bound on $D/(d\log(1/\delta))$ tending to $1/4$ since $S=\log((1-\delta)/(c\delta))$. The examples of Theorem 5 give data with ratios tending to $1/4$ and no trapping by that inner radius. In particular no smaller leading coefficient works on this data class. Taking $c=3$ gives $r(R,v_2)\ge3d$ while $R\ge3d$ and the strip is untrapped, since $r\ge R$. Here $v_2=V$. This is a finite-domain assertion.
