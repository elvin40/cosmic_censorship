# 149.0 A tree is exact for nonmeagreness

**PROVED.** For any closed $R\subset X\times\mathcal N$ the following are equivalent.

1. The projection is nonmeagre.
2. The tree of B3 in 15.2 exists.
3. On a dense $G_\delta$ relative to a nonempty open of $X$ there is a continuous choice of an infinite witness.

For each finite string $s$ let $A_s$ be the projection using witnesses starting with $s$. If $A_s$ is nonmeagre in an open $V$, there is a smaller nonempty open on which $A_s$ is nonmeagre in every nonempty subopen. Indeed remove the union of basic opens inside $V$ where it is meagre. Its portion in that union is meagre by countability, and if the union were dense its remainder would be nowhere dense in $V$. A nonempty open disjoint from the union therefore works.

Apply this observation with the empty string to select a root. At a node with the resulting local nonmeagreness property, any nonempty subopen has some child index $j$ such that $A_{s^\frown j}$ is nonmeagre there, since $A_s$ is the union of these sets. Shrink to give the child its local property, closure inside the parent and the required diameter bound. To obtain countably many disjoint children with dense union process the basic opens in the parent in order. If the current one already intersects a child skip it. Otherwise perform the construction inside it. Every node with its string cylinder intersects $R$ by construction.

For any tree from B3 the level unions are open dense in the root. Their intersection is dense there by Baire. Each of its points has a unique branch. Its infinite string varies continuously on the intersection since node opens fix prefixes. At depth $n$ take any pair in $R$ in the node times its cylinder. The diameter and prefix bounds imply convergence to the given point and string. Closedness gives the desired membership. Finally a residual set in a nonempty open of $X$ cannot be meagre by Baire. This proves the equivalences. In particular the difficult C obstruction admits continuously varying actual cube witnesses on a relative residual set if generic C inextendibility fails.

**HEURISTIC limitation.** A stable open of extendible data is sufficient to produce this tree. The tree need not cover its exceptional meagre complement. Uniform control at each fixed finite precision after shrinking an open need not furnish a single nonmeagre set with uniform control at all precisions. Thus the result cannot replace the remaining B3 assertion by a single uniform chart estimate.

## 149.1 A failure of uniformization by a common modulus

**PROVED, logical model only.** There is a closed relation with full projection and continuously decoded metrics on the cube, all uniformly close to Minkowski and uniformly bounded in $W^{1,2}$, for which **no nonmeagre subset** of the base admits one modulus of continuity of those metrics. This tests what one can infer from the closed relation, Baire argument and Sobolev bounds alone. It is not a model of vacuum developments.

Take base $\mathcal N$ and witnesses the diagonal relation. Choose a smooth bump $0\le\varphi\le1$ supported in the Euclidean unit ball, one at zero. For $a\in\mathcal N$ and $n\ge1$ center the $n$th bump at $p_n=2^{-n}e_1$ in the four-cube, give it radius $r_n=2^{-n-4-a_n}$ and height $b_n=2^{-n-5}$. Set
\[
           G_a=\eta+dx^1\otimes dx^1
                 \sum_{n\ge1} b_n\varphi((x-p_n)/r_n).
\]
Supports are disjoint and the series converges uniformly, with uniform closeness below $1/10$. The squared gradient integral for term $n$ is $b_n^2 r_n^2\int|\nabla\varphi|^2$, so the series converges in $W^{1,2}$ as well, uniformly in the index sequence. Since finite sums are locally constant in $a$ both decodings are continuous. A common modulus on a set of indices bounds each $a_n$ there. Indeed values at $p_n$ and $p_n+r_n e_2$ differ by $b_n>0$, which gives a positive lower bound for $r_n$ at fixed $n$. The product of these finite index ranges is closed with empty interior since a cylinder fixes only finitely many digits. This proves the assertion.

**HEURISTIC search record.** 18 submitted query strings in three six-site groups on low regularity extendibility, descriptive uniformization, and common moduli in Sobolev families. The sites were arXiv, GitHub, Zenodo, Hexagon, Physics Commons and alphaXiv. The proofs use only the numbered earlier inputs, elementary functional analysis and category. No priority claim.

