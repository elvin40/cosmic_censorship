# 148.0 Exact closed witnesses for both extension classes

**PROVED under the inputs of [77](ROUND8_SETUP.md).** Use either class L or C of [15.0](REPORT_15.md), for the full spaces $X$ there, and write $M_d$ for the MGHD of $d\in X$. There exists a single closed relation
\[
 R\subset X\times\mathcal N,\qquad \mathcal N=\mathbb N^{\mathbb N}
\]
with precisely the extendible data as projection. An infinite witness continuously specifies a metric on a fixed cube and a countable atlas of the identification, in the topologies below. The construction also works for smooth embeddings and smooth atlas transitions in C, by demanding smooth overlap maps. Shapes of exit graphs and continuation of the vacuum equation outside $M_d$ play no role.

## 148.1 A countable atlas varying with the data

Use [78.1](ROUND8_CERTIFICATE.md). At each of its countably many framed anchors take the exponential map evaluated on the transported basis, on a closed Euclidean ball of positive rational radius about zero. Retain this coordinate system at exactly those data where the anchor exists and the exponential map exists as an injective immersion on a neighborhood of the ball. Use the open ball as chart domain $B_i$. Denote the chart into $M_d$ by $e_i$ and the retained data domain by $V_i$.

Each $V_i$ is open. Indeed at one successful datum the whole compact ball, slightly enlarged, needs only a compact set of geodesic experiments including the anchor path. By the finite stability input of 77 and smooth ODE dependence these persist with smooth convergence in common interior identifications. On a slightly smaller enlargement immersion and injectivity persist. Locally this follows from a positive derivative lower bound and small derivative oscillation on finitely many small neighborhoods. Potential collisions on pairs separated by a fixed positive parameter distance are excluded by compactness and injectivity in the limit. This proves openness. At fixed data these charts cover the development. Near any framed point, small exponential charts of a fixed positive radius cover a common neighborhood by smooth dependence and local inversion. Choose a dense anchor in this set and a sufficiently small rational radius, choosing the anchor sufficiently close to keep the desired point in the chart.

The pulled back metric and its derivatives vary continuously on compact parameter sets in retained charts. On $V_i\cap V_j$, the predicate of equality $e_i(x)=e_j(y)$ is relatively closed even for varying arguments in the closed balls, by the same common identifications of the two compact experiments. Membership $e_i(x)\in e_j(B_j)$ is relatively open and the inverse coordinate varies continuously there by local inversion. Membership in $e_j(K)$ for a fixed compact $K\subset B_j$ is relatively closed by taking subsequences in $K$. All these statements use convergence at a datum where both charts are retained. No identification of entire spacetimes for different data is needed.

## 148.2 A Borel test of a proposed gluing

Write $Q=(-1,1)^4$. A proposed witness consists of the following data.

* A positive rational scale $r\le1$ with discrete topology and a continuous symmetric matrix $G$ on $\bar Q$ with $\sup\|G-\eta\|\le1/10$ in operator norm, for the Minkowski matrix $\eta$.
* For every chart $i$ and closed rational box $K\Subset B_i$ of positive side lengths, a selection bit. For each such pair $a=(i,K)$ include a function $F_a\in C^1(K,\mathbb R^4)$, with no condition on unused entries. Here use functions with first derivatives continuous up to the boundary. Selected pairs will be required to have $d\in V_i$.

These are coordinates in a separable complete metric space $Y$, before the comparison tests. Use uniform metric for the continuous functions, uniform first derivative and value metric on boxes, discrete bits and the countable product topology. Completeness follows by uniform limits, integrating derivatives on segments for the $C^1$ spaces. Separability follows from continuous functions on boxes being approximated by multilinear interpolation on rational grids with rational values, and embedding the $C^1$ spaces in finite products of these by adjoining derivatives. Countable products have complete metrics by summing bounded complete metrics with weights $2^{-n}$ and are separable by finite approximations.

Impose the L or C metric condition. In L require a finite integer Lipschitz bound. In C require for each component $g$ and coordinate derivative an integer $N$ with
\[
                  \left|\int_Q g\,\partial_i\varphi\right|
                         \le N\|\varphi\|_{L^2(Q)}
                   \qquad(\varphi\in C_c^\infty(Q)).
\]
Each fixed bound is closed even with all tests. The condition gives exactly a weak $L^2$ derivative by extending the functional by continuity to the closure of the test space and applying Hilbert space representation there. For the latter fact, a nonzero bounded functional has a closed kernel and a unit perpendicular vector obtained by subtracting the nearest kernel point from any nonkernel point and normalizing. The parallelogram identity makes a minimizing sequence Cauchy. The unit vector times its functional value represents the functional. The reverse implication is Cauchy–Schwarz. Controlling the whole cube is legitimate since an extension chart may first be shrunk with compact closure.

For each selected $a=(i,K)$ impose
\[
 d\in V_i,\quad F_a(K)\subset Q\setminus\{0\},\qquad
                 DF_a^t r^2G(F_a)DF_a=e_i^*g_d\quad\text{on }K
\]
where $g_d$ is the physical metric. Require a finite integer Lipschitz bound for $DF_a$. All are Borel by the compact and continuous tests of 148.1. If using smooth overlaps take smooth functions up to the boundary with all derivative seminorms instead. Completeness and separability follow as before, adjoining all derivatives.

Write $U_a=e_i(\operatorname{int}K)$ and $U=\bigcup_{\text{selected }a}U_a$. Require at least one selection. For every pair of selections $a=(i,K)$, $b=(j,H)$ require on both closed boxes
\[
                      F_a(x)=F_b(y)\iff e_i(x)=e_j(y).
\]
For one direction existence of equal original points with unequal targets can be tested by target separation at least $1/n$ for some integer $n$. At fixed $n$ this is relatively closed by compactness of the arguments. For the other direction the unequal-original predicate is open relatively on the retained domains times the boxes, hence a countable union of relatively closed sets by distance to the complement. Intersect each with the equality of targets and project out the two compact arguments, obtaining relatively closed sets. Negation gives the Borel test. In particular the induced function $F:U\to Q$ is injective. It is a local diffeomorphism of the declared class by nondegeneracy, the inverse function theorem and the derivative formula for the inverse.

One more test is essential. For every retained $i$, every open rational box $D\Subset B_i$ and every open rational box $B\Subset Q$, require a finite list of selected pairs $a$ and closed rational boxes strictly inside their parameter interiors whose physical images contain **all** the following points. Take all selected $b=(j,H)$, all rational $x\in\operatorname{int} H$ such that
\[
                      e_j(x)\in e_i(D),\qquad F_b(x)\in B,
\]
and use the points $e_j(x)$. An empty list is allowed. This is Borel by the compact membership tests of 148.1 and countable quantifiers.

The last test is equivalent to closedness of the identification graph in $M_d\times Q$. If the graph is closed its intersection with $e_i(\bar D)\times\bar B$ is compact, and its first projection has the required finite cover by interiors of smaller boxes. Conversely for a convergent sequence of graph pairs choose $i,D,B$ containing the limits. The sequence tail in $e_i(D)\times B$ can be approximated point by point by the tested rational samples inside these same opens. Their physical points belong to a fixed finite union of compact subsets of $U$, hence so do the tail points and their limit. Continuity of $F$ gives the required target equality.

## 148.3 Exactness and closed codes

If an extension exists take a boundary point of the proper open image, translate to zero, normalize the metric at zero by a linear change of variables and restrict to a small cube. Use a rational scale $0<r\le1$ and let $G(x)$ be the normalized chart metric evaluated at $r x$. The actual extension metric on $Q$ is $r^2G$ by pullback, so the physical metric is unchanged. The overlap map into $Q$ is the normalized chart coordinate divided by $r$. Select all compact parameter boxes lying inside its open domain and use these restrictions. This gives nonempty overlap and a closed graph by Hausdorffness of the extension and continuity of both identifications.

Conversely glue the cube with metric $r^2 G$ along $F$. The quotient maps from both spaces into the gluing are open embeddings, because the overlap map is a diffeomorphism on opens. Distinct points lying in a common chart side have disjoint open neighborhoods there. For points on opposite sides closedness of the graph gives a product of open neighborhoods disjoint from the graph, so their quotient images are disjoint. The gluing is therefore Hausdorff. It is second countable by the open images of the countable bases, connected by nonempty overlap, and proper since zero is missed. The charts and embedding have the required differentiability and the metric has the required local regularity in each defining chart. Under changes of chart the Sobolev assertion follows by local bi-Lipschitz bounds and the product rule with locally Lipschitz first derivatives. Indeed smooth mollifications of the metric converge locally uniformly and in $W^{1,2}$, and composition preserves convergence in the latter norm by change of variables and the derivative bound. Thus the Borel relation just constructed gives exactly the desired extensions.

For completeness convert the Borel relation to a closed one without a selection theorem. On any metric base $Z$ a countable intersection of projections of closed subsets of $Z\times\mathcal N$ is such a projection, by keeping one simultaneous witness per factor using a pairing of integers. A countable union works by the first digit naming the index and the remaining digits giving the witness. The resulting set is closed since the first digit is locally constant. Closed subsets of the base need no witness, and opens are countable unions of closed sets. Hence the sets whose two sides are such projections form a sigma algebra containing all opens. Apply this to $Z=X\times Y$. Finally a closed subset of $\mathcal N$ maps continuously onto $Y$. In a complete metric take a dense sequence and allow sequences of indices whose successive selected points have distances at most $2^{-n}$ at step $n$. This is closed and the limit is continuous by summable tails. Every point occurs by sufficiently close approximations. Pull back the closed witness relation to this domain and combine the two integer sequences by interleaving. The result is the required closed $R$. In particular a witness continuously decodes the selected charts, maps, scale and metric.


See [149](ROUND15_TREE.md) for the category argument.
