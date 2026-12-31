# 81.0 A critical obstruction to the averaged argument

**PROVED.** The logarithmic power in [80](ROUND8_ACTION.md) is sharp for its underlying nonnegative path cost. On $[1,\infty)\times S^2$ there is a nonnegative smooth $v$ satisfying
\[
        \int (s v)^2\log^2(2+s v)\,ds\,d\omega<\infty
\]
and a sequence $S_j\to\infty$ such that every absolutely continuous path starting at $(S_j,\omega_0)$ with increasing parameter $s$ through $S_j+1$ has
\[
              \int_{S_j}^{S_j+1}(s^2|\omega'|^2+v)\,ds\ \ge 1.
\]
This includes zero tilt, where the normalized parameter in 80 is exactly $s$.

Take $S_j=4^j$, $j\ge1$, and $c_j=2^{-j}$. On the $j$th unit interval set $\tau=s-S_j$, $y=\log(1/\tau)$ and $a(y)=c_j/y$. Choose $Y>10+\log S_j$, $Z=Y\exp(10/c_j)$. Use a smooth time cutoff equal to one for $Y\le y\le Z$ and supported in $Y/2<y<2Z$. Multiply $a(y)/\tau$ by this cutoff and a smooth radial cutoff one for angular distance $D$ from $\omega_0$ below $\sqrt{a(y)\tau}/S_j$ and zero at twice that radius, using a smooth function of the squared radius ratio. Cutoffs are between zero and one. Extend by zero and sum. Each piece is supported strictly inside its interval, hence the sum is smooth. The area is bounded by $C a(y)\tau/S_j^2$ and the logarithm by $C y$. The integral on this piece is at most
\[
      C\int_{Y/2}^{2Z} a(y)^3 y^2\,dy
          = C c_j^3(\log4+10/c_j),
\]
summable.

If kinetic cost is below one, the scalar distance $D(\tau)$ vanishes at zero with $|D'|\le|\omega'|$ a.e. Integration by parts and Cauchy–Schwarz give $\int_0^1 D^2/\tau^2\le4\int_0^1 |D'|^2$. Indeed truncate at $\epsilon$ and the positive endpoint term $D(\epsilon)^2/\epsilon$ tends to zero by the integral bound on $|D'|^2$ near zero. Hence on the portion of $[Y,Z]$ outside the inner disk the integral of $a(y)\,dy$ is at most $S_j^2\int D^2/\tau^2\,d\tau\le4$. Its integral over all $[Y,Z]$ is ten. Potential cost on the inside is therefore at least six. This proves the assertion.

**HEURISTIC scope.** This rules out a small-cost-path lemma at exponent two using only the stated averaged assumption. The potentials need not be produced by a vacuum development. It gives no counterexample to censorship.
