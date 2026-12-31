# 3.8 Flux measured before compactification

**PROVED.** This label covers the conditional corollary and its consequences.

Use its hypotheses including the late sign of $r_u$. On the test ray use a smooth increasing parameter $t$ with $v(t)\to0$. Suppose
\[
 c e^{-k t}\le v'(t)\le C e^{-k t},\qquad k>0,
\]
at late times. Define $E_n=\int_n^{n+1}|\partial_t\phi|^2dt$ and $n_0$ sufficiently large. For any $1\le p<\infty$ a metric crossing in $C^0\cap W^{1,p}_{\rm loc}$ exists if and only if
\[
                \sum_{n\ge n_0}e^{k(p-1)n}E_n^p<\infty.        \tag{11}
\]
This is a test on one interior ray. Transferring a bound from an event horizon to that ray would require a separate argument.

**Proof.** On each unit interval the increment of $P$ is $\int |\partial_t\phi|^2/v'(t)\,dt$, comparable to $e^{kn}E_n$ with positive constants independent of $n$. Its length in $v$ is comparable to $e^{-kn}$. Since $P$ is nondecreasing, the integral of $P^p$ over the next interval is at least a fixed positive multiple of the corresponding term of (11). This gives necessity. For sufficiency the initial value $P(v(n_0))$ contributes a finite amount on the finite coordinate range. For the remaining part, the sequence of right endpoint sums after multiplying by $e^{-kn/p}$ is bounded by a fixed constant times
\[
 \sum_{j=n_0}^{n} e^{-k(n-j)/p} A_j,\qquad
                 A_j=e^{k(1-1/p)j} E_j .
\]
The $\ell^p$ norm of each shifted sequence is at most $\|A\|_p$ after extending by zero. The triangle inequality for finite sums and the convergence of $\sum_{l\ge0} e^{-kl/p}$ give a uniform bound on every finite truncation of the output. Thus $P^p$ is integrable by the upper endpoint bound on each interval. Apply Theorem 3.

**Consequences.** If $E_n$ is bounded above and below by positive constant multiples of $e^{-2sn}n^{-q}$, the metric test passes for $2s>k(1-1/p)$ and fails for $2s<k(1-1/p)$. At equality it passes exactly for $pq>1$, by the power series test. For $p=2$ the critical quotient $s/k$ is $1/4$. The unweighted scalar derivative in $v$ is square integrable on this ray exactly when $\sum e^{kn}E_n<\infty$, by the same change of variables. This gives the distinct threshold $1/2$, with $q>1$ needed at equality. A polynomial lower bound on $E_n$ even on an infinite subsequence precludes every $p>1$ crossing of the specified type because the summands then fail to tend to zero. These tests use energy, so cancellations in the sign of the scalar derivative do not enter.
