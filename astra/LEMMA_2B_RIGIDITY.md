# 2.5 Rigidity of the leading profile

**PROVED.** Under the hypotheses of Theorem 1, on a sequence with $L\to\infty$ define $S=L-\log16$ and use $s,\kappa_0,b,F_0$ as in 1.3–1.4. The following conditions are equivalent.

1. $D(R_0)/(wL)\to1/4$.
2. There are signs $\epsilon=\pm1$, possibly depending on the rectangle, for which
\[
 f(x)=\epsilon\sqrt{2S}\,\kappa_0(Sx)b(Sx)\ \longrightarrow\ 1
       \quad\hbox{in }L^2(0,1).
\]
Either implies $\kappa_0(Sx)^2\to x$ uniformly and $F_0(Sx)\to1$ in $L^2(0,1)$.

**Proof.** Put $h(x)=F_0(Sx)$. By 1.5 the absolute difference between $\sqrt{2D(R_0)/w}$ and $|A|$ is at most 10. Thus condition 1 is equivalent to $|A|/\sqrt{S/2}\to1$. Now $\int_0^1 fh=\epsilon A/\sqrt{S/2}$, $0\le h\le1$, and $\int_0^1 f^2=1-\kappa_0(0)^2\le1$ by the lapse equation. With condition 1 choose the sign of $A$. Then $\int fh\to1$, so both norms tend to 1 by Cauchy–Schwarz. Expanding the square gives $\|f-h\|_2\to0$ and $(1-h)^2\le1-h^2$ gives $\|1-h\|_2\to0$.

Conversely assume condition 2. Then $\|f^2-1\|_1\le\|f-1\|_2\|f+1\|_2\to0$. Since
$\kappa_0(Sx)^2=1-\int_x^1 f^2$, the claimed uniform convergence follows. Fix $0<\delta<1$. Eventually $\kappa_0^2\ge\delta/2$ on $[\delta S,S]$ in $s$, whence $\int_{\delta S}^S b^2\,ds\le1/\delta$ by the same lapse equation. For $y=1-F_0=2m_0/R$, the inner mass equation gives $y_s=F_0 b^2-y$. Thus $\int_{\delta S}^S y\,ds\le1+1/\delta$. Since $0\le y\le1$,
$\|1-h\|_2^2\le\delta+(1+1/\delta)/S$. Send $S$ to infinity and then $\delta$ to zero. This gives $\int fh\to1$ and hence condition 1.
