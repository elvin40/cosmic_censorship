# 79.0 The exact weak censorship obstruction

**PROVED.** Assume E of [77](ROUND8_SETUP.md). Work in any one open early cone patch and on one end.

## 79.1 A branching test

Fix a positive integer $T$ and let
\[
                Y=S^2\times\prod_{i\ge1}[i,\infty).
\]
Use the complete separable product metric formed by summing the factor distances capped at one times $2^{-i}$ starting at index zero for the sphere. A box of depth $n$ prescribes closed nonempty compact sets for the angle and times $1,\dots,n$ and leaves all later coordinates free. Use finite intersections of closed metric balls on the sphere and compact intervals in the other prescribed coordinates. A box passes at data $d$ if there exist labels in it with $A_d(s_i,\omega)\le T$ for $i=1,\dots,n$. The *same* angle is used. The pass set is closed. Indeed $\{A>T\}$ is open by 77 and the prescribed labels form a compact set. Failure of a box test is witnessed by finitely many regular segments longer than $T$ and their stability neighborhoods covering this compact label set.

**CONJECTURE W1.** For every integer $T>0$ there is no nonempty open data region supporting the following tree. Its root is the region with unrestricted box at depth zero. Each node at depth $n$ has at most countably many disjoint nonempty open children with dense union in that node, each equipped with a subbox of depth $n+1$ of diameter at most $2^{1-n}$. Every datum in each child passes its box.

**Implication and converse.** If there is such a tree, the intersection of the dense open levels is residual in the root. The nested boxes on any surviving path have a unique common element by completeness and shrinking diameters. For a datum on that path choose a passing label in each box. These converge to the common element, which satisfies every finite set of the closed inequalities. As $s_i\ge i$ this violates the weak target on a nonmeagre set. Moreover the common labels depend continuously on the datum relative to this residual set by the open levels and shrinking diameters.

Conversely if W fails on a nonmeagre set, for some integer $T$ the projection of
\[
       P=\{(d,\omega,(s_i)):\ \forall i,\ A_d(s_i,\omega)\le T\}
\]
is nonmeagre by countable subadditivity and the definition of divergence. For any nonmeagre set there is a nonempty open region where it is nonmeagre in every nonempty subopen. Indeed remove the union of basic opens where it is meagre. If that union were dense only a nowhere dense remainder would be left. Apply this to choose the root. Inductively keep the projection restricted to the current box nonmeagre in every subopen. Cover the box by countably many smaller boxes as required by subdivision of the finite coordinates and countable subdivision of the next time coordinate. The tail beyond depth $n+1$ has diameter at most $2^{-n-1}$. Every subopen has a nonmeagre projected piece for some child box and hence a smaller open with the inductive property. Choose a maximal disjoint family of such opens, countable by second countability, with dense union. Each selected open lies entirely in its finite pass set by closedness and density. This constructs the forbidden tree. No regularity of projections was assumed. Thus E and W1 suffice, and W1 is exact given E.

## 79.2 Why ordinary density alone cannot replace W1 by topology

**PROVED, abstract obstruction.** Even joint lower semicontinuity and dense data satisfying the full pointwise limit do not imply generic success. Take data in $(0,1)$, enumerate rationals $r_i$ and put $O_n=(0,1)\setminus\{r_1,\ldots,r_n\}$. Write $O_n$ as a countable union of relatively closed sets $F_{nk}$ with locally finite coverage inside $O_n$, for instance by dyadic closed bands of distance to the finite removed set, taking indices $k\ge0$. Assign distinct positive integers $b_{nk}\ge n$ to the pairs. Set $A=1$ at $s=b_{nk}$ for data in $F_{nk}$ and all angles, and $A=\infty$ otherwise. The exceptional graph is closed by local finiteness in $s$. A rational datum meets finitely many of these tests and an irrational datum infinitely many. Thus success is dense and meagre. This example concerns the abstract lifetime test only. It identifies what an argument using just finite stability would have to overcome.
