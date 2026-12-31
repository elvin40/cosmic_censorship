# 5.0 The sharp leading coefficient for physical width

**PROVED.** This label covers Theorem 5 and its proof.

## 5.1 Statement

Use precisely the model, smoothness and inner-edge hypotheses of 1.1 with no genericity assumption. Replace the normalization and strip size there as follows. Let
\[
 d=r(R_0,v_2)-r(R_0,v_1)>0,\quad
 R_{\min}=c d,\quad c>0,\quad S=\log(R_0/(cd))\ge0.
\]
Take the full rectangle $cd\le R\le R_0$, $v_1\le v\le v_2$ with $r(R,v_1)=R$, $r_R=a>0$, $\kappa>0$. Assume $\lambda=r_v\ge0$ everywhere and strictly positive along $R=R_0$. No quantitative lower bound on that edge is required. Let $D$ be the outer minus inner mass on $R=R_0$.

**Theorem 5.** For every $\epsilon>0$,
\[
 \sqrt{\frac{2D}{d}}\le
 \sqrt{c+1}
 +\sqrt{\frac{(1+\epsilon)(S+1/c)}{2}}
 +\sqrt{\log(1+1/\epsilon)} .                                  \tag{5}
\]
In particular, for each fixed $c>0$, the limsup over these strips as $R_0/d\to\infty$ of $D/[d\log(R_0/d)]$ equals $1/4$. Violation of (5) forces a trapped sphere if a smooth strip of the given extent exists with positive initial expansion and the other geometric hypotheses. The conclusion does not rely on a uniform compactness gap.

## 5.2 Geometry along a single ray

Reparametrize $v$ by $r(R_0,v)-R_0$, giving $0\le v\le d$ and $\lambda(R_0,v)=1$. Both $\lambda$ and $\kappa$ transform by the same positive factor and equations (1) remain valid. Write $s=\log(R/(cd))$, $A=Ra/r$, and $z=\sqrt{R/(ra)}\,\zeta$. At fixed $v$,
\[
 \theta_s=\lambda\sqrt A\,z,\qquad
 \kappa_s=\kappa z^2,\qquad
 \lambda_s=A(\kappa-\lambda).
\]
The last identity is $R a_v=2Ra\kappa m/r^2$. The inner mass and $m_v\ge0$ imply $0\le\lambda\le\kappa$. Consequently $\lambda\le1$, $k:=\kappa(S,v)\ge1$, and $\int_0^S A(\kappa-\lambda)\,ds\le1$.

There is also a uniform bound
\[
 \int_0^S A\,ds\le S+1/c.
\]
Indeed $a\ge1$ follows by integrating $a_v\ge0$ from $v=0$. Since $r\ge R$, $A\le a$. Moreover
\[
 \int_0^S(a-1)\,ds
 \le (cd)^{-1}\int_{cd}^{R_0}(a-1)\,dR
 =\frac{v-[r(cd,v)-cd]}{cd}\le1/c .
\]
Thus a large radial derivative can be paid for by the decrease in the width towards the future.

## 5.3 Two parts of the scalar integral

On the part with $\kappa\le1+\epsilon$ use $\lambda\le\kappa$. The absolute contribution to $[\theta(S,v)-\theta(0,v)]/\sqrt k$ is bounded by
\[
 \sqrt{S+1/c}\left(k^{-1}\int_{\kappa\le1+\epsilon}\kappa^2z^2\,ds\right)^{1/2}
 \le\sqrt{(S+1/c)(1+\epsilon)/2}.
\]
Indeed $(\kappa^2)_s=2\kappa^2z^2$ and $\kappa$ is nondecreasing, so the integral before division by $k$ is at most $\min(k,1+\epsilon)^2/2$.

On the part $\kappa>1+\epsilon$, Cauchy–Schwarz instead bounds the absolute contribution by
\[
 \left(\int A(\kappa-\lambda)\,ds\right)^{1/2}
 \left(\frac1k\int_{\kappa>1+\epsilon}
              \frac{\lambda^2 z^2}{\kappa-\lambda}\,ds\right)^{1/2}
 \le \sqrt{\log(1+1/\epsilon)} .
\]
Here $\lambda\le1$ and $k\ge1$. The integral of $z^2/(\kappa-1)$ over this part is at most
$\int_{1+\epsilon}^{\infty} dt/[t(t-1)]=\log(1+1/\epsilon)$ by $\kappa_s=\kappa z^2$. This substitution follows by the chain rule for the primitive even on intervals of constant lapse.

## 5.4 Endpoints and sharpness

At $s=0$, since $k\ge\kappa(0,v)$,
\[
 \int_0^d\theta(0,v)^2/k(v)\,dv
 \le 2[m(cd,d)-m(cd,0)]\le r(cd,d)\le(c+1)d .
\]
The last inequality uses $\lambda\le1$. At $s=S$ the same integral with $\theta(S,v)$ is $2D$. The triangle inequality in $L^2(dv/d)$ gives (5). Take $\epsilon=1/(1+S)$, divide by $\sqrt S$ and let $S\to\infty$ to obtain the upper coefficient $1/4$.

For the converse use the full pre-restriction examples of 2.2–2.4. Their initial physical widths $d$ in the notation here satisfy $d/w\to1$ and $w\to\infty$. Hence $cd\ge1$ eventually for every fixed $c>0$. Restrict the examples to the new interval $cd\le R\le R_0$. The mass increment on the top edge is unchanged and $\log(R_0/d)=\log(R_0/w)+o(1)$. This gives the matching lower coefficient.
