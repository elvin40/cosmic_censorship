# 103.0 A cap mechanism that fails precisely at maximality

**PROVED under stated inputs.** This is a test of proposed proofs. Use any datum of [77](ROUND8_SETUP.md) with an achronal early cone strictly to the future of the slice and the hypotheses of [99](ROUND10_LIMIT.md) at a fixed integer budget $T>0$. There exists a proper smooth globally hyperbolic vacuum subdevelopment with exactly the same complete Cauchy data, the entire same early cone, all the same upper integral bounds through the remaining regular launches, and
\[
              A_{\rm sub}(s,\omega)\le T/2
              \quad (s\ge S',\ \omega\in U)
\]
on a nonempty cap. The subdevelopment has a smooth extension. With uniform hypotheses on an open family with cone choices continuous on compact experiments, one obtains common $S',U$ on a smaller open. This does **not** construct (95.1) in maximal developments. It tests any argument using only the indicated local equations, estimates and initial charges. The cone need not have spherical symmetry.

## 103.1 Construction

Fix a sufficiently large $S$ and an angle $z$. Choose a positive regular time $\tau<T/8$ on its inward ray. The point $q=F(S,z,\tau)$ is strictly timelike after an earlier point of the outgoing generator. Indeed the two consecutive null arcs have distinct tangents at their meeting, so their corner can be rounded timelike inside a convex chart, followed by chronological push-up. Choose $p$ strictly between that earlier point and $q$ in chronological order. By achronality no point of the cone lies in $J^+(p)$. Delete $J^+(p)$ in the original development. The remainder is open by global hyperbolicity and causally convex since the deleted set is a future set. Every future-side point remaining has all its past down to the slice inside. Below the slice nothing has changed. Thus the slice remains Cauchy (extend a causal curve until it meets the slice in the original development in the appropriate direction), and the remaining manifold is connected since each point is joined to the connected slice. Its diamonds agree with the original diamonds for remaining endpoints. The data and all their asymptotic charges, whenever defined, are identical. Every remaining incoming ray is an initial segment of the original one. The selected ray now has lifetime at most $\tau$.

Use only the **upper** inequality of 99.1. Its proof uses global hyperbolicity and the regular Jacobi estimates, valid in the remainder. At $2S$ all angles with $U_0 S d(z,x)^2<T/8$ have truncated lifetimes at most $\tau+T/8+e(S)$, with $U_0$ here the upper cost constant. Hold the angle fixed and double until the final ratio in $[2,4]$, allowing a direct ratio in this range for the first angular step if the desired radius lies below $4S$. The sum of errors is bounded by $C/\log S<T/4$ when $S$ was chosen large. This yields the claim for every radius at least $2S$. With uniform hypotheses take this same $S$ and cap. The short regular launch and the strict chronological relations persist on a smaller open by finite stability. Make the deletion in each member there.

## 103.2 Defect

The removed vertex $p$ admits a spacelike lower support for the future boundary. Use a convex causally convex neighborhood and a smooth local time with spacelike slices through it. Future causal successors lie above that slice. This violates [83](ROUND8_LIPSCHITZ.md) for a maximal vacuum development. The original spacetime itself supplies a larger globally hyperbolic development. In particular the construction cannot test an estimate which uses maximality elsewhere in the causal past of the short launches.

**HEURISTIC.** Initial charges, including after variations of the original data, cannot distinguish the two choices. A natural replacement for the cut would need an actual obstruction to continuing through the vertex, or a boundary with no such vertex anywhere. No such stable realization is obtained here.
