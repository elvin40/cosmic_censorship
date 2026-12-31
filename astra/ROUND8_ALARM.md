# 86.0 A vacuum alternative to persistent short rays

**PROVED under stated inputs.** In the full smooth vacuum space of 77 assume E, with the launch bounds below. If even the **uniform** version of W fails generically in the sense that its failures are nonmeagre, one of the following holds in some cone patch on some end.

1. On a nonempty open data set, at every sufficiently large $s$ at least one direction has $A(s,\omega)\le T$ for a common integer $T$.
2. On a nonempty open data set, the following finite regular observations are dense for **each** cutoff $N$, with the same integer $T$ and constant $\epsilon>0$. At some $s>N$ on some inward ray at a regular time $0<t<\min(A,T)$,
\[
  \max\left\{\int_0^t |W|,\quad
       H(s)^{-1/2}\left|\int_0^t P\right|,\quad
       H(s)^{-1}\left|\int_0^t Q\right|\right\}>\epsilon ,
           \qquad H(s)=\frac1{s\log^2 s}\quad(s>e^2).             \tag{86.1}
\]
Alternatively the observation can be
\[
                        \int_0^t |R|_{\rm frame}\,d\tau>s .        \tag{86.2}
\]
Use the union of (86.1) and (86.2) at each cutoff. Here $W,P,Q$ are the tidal blocks defined in 80.4. No derivative of curvature occurs. In particular a failure of pointwise W on a nonmeagre set implies this alternative. Neither alternative by itself implies failure.

The additional launch bounds, needed only on a comeagre set, are the following in the parallel null frame of 80.4 with constants allowed to depend on the datum. For each angular tangent $\xi$ write $C_\xi=-\zeta(\xi)L+Z_0$ with $Z_0$ in the screen. Require
\[
    c s|\xi|\le |Z_0|\le C s|\xi|,\quad
    |\zeta|\le C s,\qquad
    |\nabla_\xi X_-|_{\rm frame}\le C|\xi|
\]
at all large $s$, with $c>0$. The first pair is just uniform metric comparability of rescaled cuts. No condition on injectivity of the inward rays is used.

## 86.1 What an isolated dip must cost

Fix a single such datum and a time budget $T$. Suppose arbitrarily far launches $s$ have $\min_\omega A(s,\omega)>T$. Suppose also that arbitrarily far launches have $\min_\omega A(s,\omega)\le T-1$. We prove there is an $\epsilon>0$ such that (86.1) or (86.2) occurs arbitrarily far out.

Otherwise (86.2) is absent in the tail and the maximum in (86.1) tends to zero uniformly on the full indicated regular intervals. For a sufficiently large all-good launch $a$ choose a bad launch after $a$, then another all-good launch $b$ after that. Minimize on $[a,b]\times S^2$ the lower semicontinuous function
\[
                       A(s,\omega)+\int_a^s H(u)\,du .
\]
Its minimum $m$ is attained in the interior and is below $T-1/2$ since the integral on the entire tail tends to zero. At a minimizer there is a lower contact as in 84 with $\phi=m-\int_a^s H(u)\,du$, positive and below $T$ near contact. The three tidal blocks need not control all curvature components, which is why the additional test (86.2) enters. In fact any fixed positive increasing continuous function in place of $s$ in (86.2) works. Under absence of (86.2) in the tail the full curvature integral is locally uniformly bounded, as required by 84.1.

We now show strict spacelikeness at this contact if (86.1) is uniformly small. All constants below are uniform as $a$ increases. Write the variation with initial labels $(s',\xi)$ as $Y=\alpha L+\beta X_-+Z$ along the incoming geodesic, with $\alpha=s'-\zeta(\xi)$ constant by null variation. Initially $\beta=0$ and $|Z'(0)|+|\beta'(0)|\le C|\xi|$ by parallel transport of $X_-$ along $s$. Primes on Jacobi components denote inward affine derivatives. Write $w,p,q$ as in 80.4. Put $D=s|\xi|$. Gronwall after integration of $Z''=\pm(WZ+\alpha P)$ gives for $w\le1$
\[
 \sup(|Z|+|Z'|)\le C_T(D+p|\alpha|),\qquad
 |Z-Z_0|\le C_T[(w+1/s)D+p|\alpha|].
\]
For the second estimate integrate once more using the first and the primitive of $P$. Integration by parts as in 80.4 in $\beta''=\pm(\alpha Q+P\cdot Z)$ gives
\[
 |\beta|\le C_T[(1/s+p)D+(q+p^2)|\alpha|].
\]
Signs of the curvature terms do not matter. These bounds also hold at the limiting angle and time by 84.1. In the Lorentz norm of the graph tangent $Y-Hs' X_-$ we have therefore
\[
 |Z|^2-2\alpha\beta+2H\alpha s'
 \ \ge\ c_1 D^2+
 [2H-C_T(q+p^2)]\alpha^2
     -C_T(1/s+p+H)D|\alpha| .
\]
Here $c_1>0$ follows from the lower launch bound, small $w$ and $(u-v)^2\ge u^2/2-v^2$ applied to the vector norm estimate, and $|s'-\alpha|\le C D$. By the assumed uniform limit, $q+p^2=o(H)$ and $1/s+p+H=o(\sqrt H)$. Thus the form is positive definite for all sufficiently large $a$ since $D=\alpha=0$ forces zero variation. This contradicts 84.2. This proves the single-datum statement with both tests.

## 86.2 Quantifiers

Each event of some such observation with $s>N$ is open by strict inequality, continuity of regular finite experiments and continuous initial frame choices locally on the sphere. Use the full frame component norm in the indicated null frame, with Euclidean norm on the array, invariant under screen rotations. The all-good event for a fixed $s$ is open by compactness of the angles. If alternative 1 is absent, for every integer $T,N$ finding an all-good $s>N$ is dense as well as open. Intersect these events and the generic launch bounds. If uniform W fails on a nonmeagre set, within that intersection a nonmeagre subset still fails. By countable union choose a common integer $T$ so the bad launches of 86.1 occur arbitrarily far on a nonmeagre subset. The single-datum result and countable union give a common $\epsilon=1/j>0$ on a nonmeagre subset. Its closure contains a nonempty open set. On that open each finite observation event is dense, as asserted.

**HEURISTIC.** This attacks W1 by a dichotomy without the global action integrability in 80. It only needs a full curvature budget locally around possible first contacts. The remaining challenge is to exclude the two alternatives in unrestricted data, or to show that their occurrences are compatible with completeness for other reasons. Assuming global regularity through all inward times would erase the issue the test is meant to address.
