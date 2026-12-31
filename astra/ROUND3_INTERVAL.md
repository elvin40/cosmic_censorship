# 34.0 From componentwise ordering to an interval and a null set

**PROVED.** Use the smooth spherical problem of Section 29. Take physical labels, so the initial $\lambda$ equals one. Scale the free profile on its ray of positive amplitudes, with scalar vertex fixed. Write $U_s=U(sf)$ for the end of the escaping portion. We call $U_s=\infty$ unlimited escape. By Section 18 this implies complete future null infinity. We impose no extra scattering norm. A black hole with complete null infinity need not have unlimited escape.

## 34.1 A local assumption with a global consequence

**Theorem 34.** Fix a profile $f$. Suppose for every $u\ge0$ and finite $v\ge u$, $\lambda_s(u,v)$ is nonincreasing as a function of $s$ on each connected component of $\{s>0: U_s>u\}$. No order between different components is required. Then $U_s$ is nonincreasing on the entire positive line. In particular the set of amplitudes with unlimited escape is an initial interval, possibly empty. For smooth initial $j=\partial_v(r\phi)(0,v)$ constant near zero with bounded $v j'(v)$ it contains a positive interval by [Theorem 7](LEMMA_7_VERTEX.md), since $\lambda\ge1/2$ then gives escape on all outgoing rays.

**Proof.** Fix $b>0$. The set $U_s>b$ is open by Section 29. Suppose one component has positive left endpoint $s_*$ and contains $s_0>s_*$.  For $s_*<s\le s_0$ and $u\le b$,
\[
               \lambda_s(u,v)\ge\lambda_{s_0}(u,v).
\]
Indeed the path of amplitudes remains in one component for each such $u$. Write $B=U_{s_*}\le b$. For every $u<B$ the reference lower bound passes to the solution at $s_*$ by convergence on compact escaping prefixes as in 29.1. Hence on $0\le u<B$, $u\le v\le D$ the field $\lambda_{s_*}$ has a uniform positive lower bound depending on $D$ for every fixed $D>b$. On $v=B$ we have $r(u,B)\le B-u$. The finite terminal Doppler extension theorem used in [18.4](ROUND2_ESCAPE.md) applies to the strict triangles before $B$ and this regular terminal ray, giving a regular triangle through some $d>B$.

To extend the escaping strip beyond $B$ itself, take $D>d$ large. Along all $u<B$, integration from the center gives $r_{s_*}(u,D)\ge r_{s_0}(u,D)\ge r_{s_0}(b,D)$. Choose $D$ so the last quantity exceeds by one the large-radius threshold of 18.2 for the datum at $s_*$. On $[0,B)\times[d,D]$ there is a uniform positive radius lower bound by the regular triangle on the left. Also $F\ge\lambda/\sup\kappa(0,\cdot)>0$ there by 18.2, with the supremum over this fixed initial interval. The equation for $\log a$ in 18.2 and the left edge bound give upper and lower bounds for $a$. The scalar equations have bounded coefficients there. As in 18.2 their integral equations with weight $\exp(-N(u+v-d))$ give the weighted supremum bounded by the edge supremum plus $C/N$ times that supremum. Choose $N>2C$. Integrating the scalar derivative then bounds the scalar. The cutoff construction of 20.3 extends the rectangle beyond $B$ using the left edge through $d$. The radius at $D$ stays above the threshold. By 18.2 escape persists through a larger prefix, contradicting $B=U_{s_*}$. Thus no component has a positive left endpoint. This proves the result by testing every $b$.

**CITED.** [An, Chen and He, arXiv:2612.33501](https://arxiv.org/pdf/2612.33501), opened, Theorem 1.1, in the normalizations and regularity of 20.2. The change to physical labels is just constant rescaling.

## 34.2 A measure consequence

Under the order hypothesis the amplitudes with $0<U_s<\infty$ and
\[
             \limsup_{h\downarrow0}\frac{U_s-U_{s+h}}h=\infty       \tag{34.1}
\]
form a Lebesgue null set. To see this replace $U$ by $J=\min(U,n)$ and restrict to points $U_s<n$. For each $K>0$ each point of the indicated set has arbitrarily short intervals $[s,s+h]$ with drop of $J$ exceeding $Kh$. On a bounded parameter interval, use only lengths below one. Select disjoint intervals successively of length at least half the supremum still available, discarding intersecting intervals. If infinitely many are selected their lengths tend to zero by disjointness in a bounded set, so every original interval is eventually selected or discarded. Each discarded interval lies in the fivefold concentric enlargement of the selected one it met. The sum of the drops over any finite disjoint subcollection is at most $n$ by monotonicity. Thus the outer measure is at most $5n/K$. Let $K$ increase and take countable unions in $n$ and the bounded parameter intervals.

If $(1-\lambda_s)/s^2$ is nondecreasing on every regular component as in the sharp inequality, the null set above includes all incomplete amplitudes satisfying
\[
       \liminf_{u\uparrow U_s}
              \frac{\inf_{v\ge u}\lambda_s(u,v)}{U_s-u}=0 .        \tag{34.2}
\]
Indeed choose $u_i\uparrow U_s$, finite $v_i\ge u_i$ such that $\ell_i=\lambda_s(u_i,v_i)=o(U_s-u_i)$. For each $i$, if $U_{s+h}>u_i$ the whole intervening interval is regular there by 34.1's order theorem. Monotonicity of $(1-\lambda)/s^2$ would imply
\[
           \lambda_{s+h}(u_i,v_i)\le1-(1+h/s)^2(1-\ell_i).
\]
Taking $h=s\ell_i$ makes the right side negative for all sufficiently small positive $\ell_i$. Hence $U_{s+h}\le u_i$, proving (34.1). Likewise (29.3) suffices under ordinary ordering by the interval length estimate in 29.2, using relative amplitude increments of size $2/R_f$ along the chosen sequence.

Consequently if sharp ordering holds for all profiles in the full smooth space and (34.2) holds at every incomplete datum, then smooth completeness is both residual and true at almost every amplitude on every line through zero. For residuality use (29.1), incompatible with (34.1). Equivalently apply the line null conclusion to exclude any open subset of any of the closed sets $A\le n$. This is not a Gaussian null statement.

**PROVED exponent check.** A vanishing terminal lapse does not give (34.2) on its own. In fact under (32.1), $U_s-u$ is comparable to $x^{1-\alpha}$ by integrating $dv=dr/b$ across the past cut. Thus $\alpha>1/2$ suffices for (34.2) by using $v=U_s$. For $\alpha\le1/2$ no point on that past cut gives the required little-oh bound under (32.1). Faster parameter sensitivity or a different argument would be needed there.


## 34.3 A weaker sufficient comparison

**PROVED.** For just the interval conclusion, for each candidate component with left endpoint $s_*>0$ it suffices to have some interior $s_0$ and positive $c_D$ with $\limsup_{D\to\infty} D c_D=\infty$ such that
\[
       \lambda_s(u,v)\ge c_D\lambda_{s_0}(u,v)
   \quad(s_*<s\le s_0,\ 0\le u\le b,\ u\le v\le D).
\]
Indeed the compact lower bounds in 34.1 survive. The lower bound for the reference radius at $(b,D)$ is at least a positive multiple of $D$ for all sufficiently large $D$, by 18.2 on the escaping ray. The radius comparison now picks up the factor $c_D$, so we can still choose the required single large $D$. The same continuation gives a contradiction.

