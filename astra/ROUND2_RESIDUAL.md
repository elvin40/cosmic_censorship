# 13.0 Generic sharp failure despite arbitrarily long quiet periods

**PROVED.**

## 13.1 Horizon data

Fix $s>1/2$, $q_0\ne0$, $m=0$, $r_+=2$, $e=1$. Use the characteristic model, gauges, crossing definition and notation of [the charged theorem](ROUND2_CHARGED.md). Fix $A>0$ and $v_0$ sufficiently large in terms of $A,s,q_0$. Let $Y$ consist of smooth complex functions on $[v_0,\infty)$ with
\[
 \|f\|_s=\sup v^s(|f|+|f'|)<\infty,\qquad v^s(|f|+|f'|)\to0.
\]
Use this norm and smooth convergence on compact sets. Restrict to the open ball $\|f\|_s<A$. This is a Baire space. Indeed countably many compact seminorms on an exhaustion suffice. A Cauchy sequence converges with all derivatives on compact sets by integration, and its weighted pair converges uniformly to the corresponding pair of that limit. The limit retains vanishing at infinity. The usual sum of truncated seminorm metrics with summable positive weights is therefore complete before taking the open subset. Apply the Baire category theorem. Compactly supported members are dense by multiplying by a smooth cutoff equal to one up to $T$ and zero after $2T$, with derivative $O(1/T)$.

**Theorem 13.** A dense countable intersection of open sets of outgoing profiles in this ball has the following simultaneous properties.

1. There are admissible smooth characteristic completions of each profile. For every completion satisfying the assumptions of the charged theorem with the fixed constants, each sufficiently early open Cauchy-horizon strip has a continuous metric crossing with connection in $L\log^a L$ precisely for $0\le a<2s-1$. No crossing of the specified type admits locally $L^p$ connection for any $p>1$.
2. Along a sequence $V_j\to\infty$ the entire remaining event-horizon derivative energy is smaller than $V_j^{-j}$. Thus no polynomial lower bound holds at every late time.

Genericity refers to free complex radiation on a prescribed null edge. It is not asserted in a Cauchy topology or in the larger weighted space without the vanishing condition.

## 13.2 Admissibility

Use the fixed point construction of Section 1.6 of the charged theorem with one change. Replace the constant charge on the outgoing edge by Maxwell's equation (2.21) in [Van de Moortel, arXiv:1704.05790](https://arxiv.org/pdf/1704.05790), opened, Theorem 3.2 setup. For a trial $\lambda$ put $r=2-\int_v^\infty\lambda$ and
\[
 Q(v)=1-\int_v^\infty {\cal J}(t,r(t))dt ,
\]
where $\mathcal J$ is the signed right hand side for $\partial_v Q$ in (2.21). It is a fixed sign times $q_0 r^2\Im(\bar f f')$. Use $k=(1-Q^2/r^2-\lambda)/r$ in the same integral map. On the ball $\sup v^{2s}|\lambda|\le M_0 A^2$, $r\in[3/2,5/2]$ for large $v_0$ and $|Q-1|\le C A^2 v_0^{1-2s}$. Two trials give
\[
 \|\Delta Q\|_\infty\le C A^2 v_0^{1-2s}\|\Delta r\|_\infty,\qquad
 \|\Delta k\|_\infty\le C v_0^{1-2s}\|\Delta\lambda\|_* .
\]
Here $\|\cdot\|_*$ is the weighted trial norm. Thus $k$ is bounded below by an absolute positive constant for fixed large $M_0$ and sufficiently large $v_0$. The kernel estimate in 1.6 again gives contraction with factor $C A^2v_0^{1-2s}$, and bounding the kernel by $e^{-c_0(t-v)}$ gives weighted norm at most $C A^2$ for a single integral. Thus the map preserves the ball by choosing $M_0$ first. Take constant charge $Q(v_0)$ and constant scalar $f(v_0)$ on the incoming edge in the stated gauge. The current there vanishes. The verification of the two radius constraints in 1.6 used only $rk+\lambda=1-Q^2/r^2$ and therefore applies without a derivative of $Q$. This proves admissibility.

## 13.3 Two Baire arguments

Set $d=2s-1$ and use the conservative tail $B$ from Section 1.2 of the charged theorem. For each positive integer $n$, require
\[
             \int_{v_0}^{L} v^{d-1}B(v)_+\,dv>n
                    \quad\text{for some finite }L .
\]
This is open by the tail difference bound in Section 1.6. To prove density first approximate by a compactly supported profile. Beyond its support and all finitely many compact intervals tested by a given neighborhood add a real wave $\delta v^{-s}\sin v$ with smooth cutoffs. Let it be exactly this wave on $[2T,L]$ and vanish off $[T,2L]$, with cutoff derivatives bounded by $C/T$ and $C/L$ respectively. Its weighted norm is at most $C_s\delta$ independently of $L$. Take $\delta>0$ small enough to remain in the neighborhood and the open ball. For $2T\le v\le L/2$, the remaining current is zero and the interval $[v,2v]$ gives $B(v)\ge c\delta^2 v^{-d}$ by the cosine estimate of 1.6. Thus the integral exceeds $n$ for sufficiently large $L$. Intersecting these dense open sets gives the divergent moment required in (2) of the charged theorem, including its endpoint since $0<2s-1<\min(2s,4s-2)$.

For each $j$ the condition $\int_V^\infty|f'|^2<V^{-j}$ for some $V>\max(j,v_0)$ is open by the same difference estimate and dense because it holds for compact profiles. Intersect also these sets and, if necessary, choose an increasing subsequence of the witnessing levels, relabeling by smaller exponents. This proves the theorem.
