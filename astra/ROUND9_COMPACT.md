# 93.0 No stable smooth compact nondegenerate vacuum horizon

**PROVED under cited inputs.** In each full smooth vacuum constraint space of [77](ROUND8_SETUP.md) the following mechanism of failure of strong censorship occurs only on a nowhere dense set. Take a smooth Ricci-flat extension in which the original Cauchy surface remains a closed acausal partial Cauchy hypersurface, with the original development its open domain of dependence. Suppose the entire future Cauchy horizon is nonempty, connected, smooth, compact without boundary and totally geodesic, with an incomplete future generator. Require the one-sided inner collar to lie in the development. Time reversal gives the past version. There is **no** such end for noncompact initial hypersurfaces. The original slice need not be of constant mean curvature (CMC) or close to one.

The proof also gives an unrestricted generic exclusion of **any** spacetime Killing field together with a smooth compact CMC Cauchy surface. It says nothing prohibiting a local noncompact horizon, a lower regularity horizon or a proper extension failing the domain hypotheses.

## 93.1 The compact end supplies barriers

**CITED, opened.** [Gurriaran–Minguzzi, Theorem 7](https://arxiv.org/pdf/2108.04056) permits a smooth future generator $V$ with $\nabla_V V=-V$ on this horizon in vacuum. [Petersen–Rácz, Theorem 1.2](https://arxiv.org/pdf/1809.02580) gives a nontrivial smooth Killing field on its domain side for nonzero constant surface gravity. Use [Galloway–Ling, Proposition 5](https://arxiv.org/pdf/2410.16619) for the existence of a smooth CMC Cauchy hypersurface between ordered Cauchy barriers with strictly separated mean curvatures, in the compact globally hyperbolic setting with timelike convergence. Our convention is expansion with respect to future unit normal.

Choose a smooth future transverse timelike field $T$ with $g(T,V)=-1$ on the horizon. Use its flow for a collar coordinate $t$ increasing toward the future, with horizon $t=0$. Extend $V$ by commuting with $T=\partial_t$. At zero $\nabla t=-V$, so $g^{tt}=0$. Differentiating the inverse matrix at zero gives
\[
      \partial_t g^{tt}=-\partial_t g(V,V)=-2g(\nabla_V T,V)=2 .
\]
Indeed $g(T,V)=-1$ and $\nabla_V V=-V$. Thus for small $t<0$ the leaves are compact spacelike and $D=-g^{tt}=-2t+O(t^2)$ with smooth Taylor coefficients and uniform spatial derivatives. The future unit normal is $n=-\nabla t/\sqrt D$, with $n^t=\sqrt D$ and tangential coordinate components $n^i=(V^i+O(t))/\sqrt D$.

The coordinate density $\mu=\sqrt{|\det g|}$ at zero is invariant along $V$. In a basis $(V,E_1,E_2)$ of the horizon tangent space its value is the area density of the screen pair $E_1,E_2$, by expansion of the spacetime determinant using the transverse pairing. This area is preserved along the flow of $V$ since $\mathcal L_V g$ vanishes on tangential pairs by total geodesicity and null normality. Hence $\partial_i(\mu(0)V^i)=0$ in collar labels. Taking divergence gives
\[
 \operatorname{div} n=\mu^{-1}\partial_t(\mu\sqrt D)
       +\mu^{-1}\partial_i(\mu n^i)
       =-1/\sqrt{-2t}+O(\sqrt{-t}).
\]
For the second term use $\partial_i D=O(t^2)$. Thus the future leaves have expansion tending uniformly to minus infinity.

Every connected compact embedded spacelike hypersurface without boundary in a connected globally hyperbolic spacetime is Cauchy. For detail, project along a timelike product splitting to a connected Cauchy surface. Use [Bernal–Sánchez, Theorem 1.1](https://arxiv.org/pdf/gr-qc/0401112), opened in round seven, with Cauchy time ranging over the real line. The projection is a local diffeomorphism by transversality. Its compact image is open and closed, hence onto, forcing compactness of the Cauchy surface. The resulting finite covering splits by ordering the time values in each fibre, continuous locally by the covering charts. Connectedness gives a single graph. Every inextendible causal curve crosses the graph since its time extends to both infinities and the graph time is bounded. Each crossing is in the same direction by spacelikeness and the future vertical, so there is exactly one.

Two collar leaves sufficiently far apart in their expansion ranges now supply the ordered barriers. They are chronologically ordered by the collar flow. The cited proposition supplies a smooth compact CMC Cauchy hypersurface with nonzero expansion. We also have a global Killing field by the cited rigidity theorem. This proves the reduction to the following category argument.

## 93.2 No open set of simultaneous CMC and Killing data

**CITED, opened.** Use [Beig–Chruściel–Schoen, Theorem 1.3(5)](https://arxiv.org/pdf/gr-qc/0403042) in dimension three, compact vacuum data with constant trace and zero cosmological constant. For arbitrarily high finite $C^{k,\alpha}$ order ($k\ge6$) data without global KIDs are dense in this CMC class. Use [92](ROUND9_CONSTRAINTS.md) for smoothing. We need only that a spacetime Killing field induces an adjoint-kernel pair, as in Chruściel–Delay (2.3) and the paragraph following it, opened. This direction follows also by restricting the Killing equation to a slice and setting the changes of its metric and second form under normal and tangential displacement to zero. The pair cannot vanish identically for a nonzero field. If it does then all tangential derivatives vanish, and the Killing equation gives the normal derivative too. Position and first derivative determine a Killing field by the linear identity $\nabla\nabla Z=\mathrm{Rm}*Z$ obtained by commuting derivatives in the Killing equation.

In the full smooth topology on a closed slice, the set $\mathcal K$ with a nonzero global spacetime Killing field is closed. Indeed, normalize the value and covariant derivative at a fixed marked point to combined auxiliary norm one. For a convergent sequence of data, pass to a subsequence of these initial jets. On each compact regular experiment use the embeddings of 77. Transport the jet by the preceding linear system along finitely many fixed joining paths and then radial paths in finitely many charts covering the experiment. The coefficients converge smoothly, hence the jets converge on these charts by the linear ODE and its differentiated equations. The limits agree on overlaps since the original fields agree there. An exhaustion gives a nonzero global Killing field with the limiting jet.

Suppose a datum in $\mathcal K$ admits a smooth compact CMC Cauchy surface $S$. Regard $S$ as the new data surface. The spacetime is still its MGHD by the change of slice argument in 82.3. Approximate these induced data by smooth vacuum data with no KIDs. In detail, first apply Theorem 1.3(5) in orders tending to infinity and errors tending to zero. At each finite stage take a smooth approximation by 92.2 at a few orders lower, still tending to infinity. This may lose CMC, which is harmless. It yields actual smooth solutions to the constraints converging in all orders, and no development has a nonzero global Killing field.

Transfer back using compact regular stability from $S$ through a neighborhood of the entire original slice. Its image remains a smooth compact connected embedded spacelike hypersurface, hence Cauchy by 93.1. Pull back its data to the original marked manifold. The developments are maximal also for the transferred data. These data thus converge smoothly to the original datum while lying outside $\mathcal K$. In particular each datum with both properties lies in $\mathcal K\setminus\operatorname{int}\mathcal K$, a closed nowhere dense set. This proves both assertions without a generic CMC hypothesis on the original space.

## 93.3 A recent external claim

**CITED with qualification.** [D’Ambrosio, Theorem 1.1, 22 December 2026](https://hexagonmath.org/pdf/2612.06009v1#page=1), opened, claims future incompleteness of the generators of any nonempty compactly generated future horizon of a connected partial Cauchy surface under timelike convergence. I did not independently certify this preprint. If used, the incomplete-generator assumption of 93.0 can be dropped since compactness implies compact generation and vacuum implies timelike convergence. The main proof above does not use this claim.

**HEURISTIC scope.** Smooth compact horizons in Ricci-flat extensions are a candidate stable mechanism one can attack by rigidity. A Lipschitz extension of the kind allowed in S2 need not have a globally defined compact horizon, and its exterior side need not be vacuum.
