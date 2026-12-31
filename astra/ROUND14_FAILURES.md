# 14.0 Failure record

## 14.1 The expansion argument and the counterexample search

**HEURISTIC.** The early cone controls almost radial motion. It does not directly bound derivatives of the terminal generator field. Replacing the terminal metric by its launch value and differentiating the comparison loses control of the error. Testing first and using (136.2) retains a sign at the scale of the returns.

**HEURISTIC.** An initial attempt required ordinary traces of all Jacobi columns, even at a jump. The ray chart can approach the same missing frontier from several labels. Passing to the weak limits of tangential columns and using the intrinsic adjugate formula bypasses this issue. Taking weak limits of their determinants directly would be unjustified.

**HEURISTIC.** Shrinking the angular tests in 136 does not recover 134. Their radial length still grows, and the normalized error deteriorates as the angular radius shrinks. The construction in 138 realizes the incompatibility on every late window of a regular exterior. It keeps the vacuum metric, cuts it by a rough source and produces dense negative corners. It fails the actual counterexample test because the removed points can be put back. It cannot realize the unbounded frame changes in 116 as a consequence of inextendibility.

**HEURISTIC.** Following just one past null direction of a coincident pair gives a generator. It gives no second form sign. Testing spacelike velocities bounded in both frames is what forces the sign in 141. At a point with just a second order expansion, the approaching points can be tangential, with depth much smaller than squared distance to the point. A pointwise quadratic support does not keep the spacelike partners regular for a uniform time. Simultaneous exits at times tending to zero remain possible.

**HEURISTIC.** Nonpositive second form on every smooth piece does not exhaust a general Lipschitz graph. Even semiconcavity permits an empty smooth locus. This is why 144 uses almost-everywhere derivatives and a one-sided bound on mollified divergences. A rough set of measure zero would have been insufficient for a positive ordinary expansion contribution.

**HEURISTIC.** Nonzero curvature need not be detected by contracting the tensor with itself. Even every scalar polynomial invariant vanishing leaves strictly negative weight components. At a positive-expansion point in a set of positive measure, differentiating the vanished component equations removes those remaining weights by the commutator argument. A Taylor series at such points still need not determine the smooth metric nearby.

**HEURISTIC.** A smooth extension of the metric in parameter coordinates does not by itself violate inextendibility. Failure of local injectivity can prevent a Hausdorff gluing. Conversely, the full curvature integral on each incoming generator used in 99 does not bound transverse derivatives of the corrected metric to order five or nine. Neither implication can be assumed to complete the proof.

**HEURISTIC.** Diagonal extraction in 145 takes place on the missing graph. A flat generator there supplies no regular interior event with a vanishing curvature jet. Local nonsymmetry in the development alone gives no contradiction. To construct a failure using that geometry one would need simultaneous collapsing identifications, compatible flat jets toward every angle and a genuine maximal development. Neither the artificial deletion nor the locally symmetric cylinder in 113 does this.

## 14.2 Returning the pulse

**HEURISTIC.** Propagation of scalar curvature invariants misses null radiation. The flux in 137 sees the repeated null slots directly. Flow lines of the unmodified energy current may stop at zeros. A divergence-free timelike regularization removes these stops with arbitrarily small initial mass.

**HEURISTIC.** Counting each intersection of the strip as a separate initial contribution overcounts the energy. The inverse multiplicity is essential. Choosing the hierarchy weight after tracing the flow is also invalid because the current itself changes. The estimate in 137.5 uses a weight chosen with the curvature integral budget in advance.

**HEURISTIC.** The short marked observer bounds neither all timelike current curves nor the width of the pulse in labels. In particular (137.7) may be met by growing amplification, large terminal boosts or many crossings. The energy identity provides a necessary price without solving the backward evolution.

**HEURISTIC.** Synchronization only within an affine error band as in 126 loses a single high-frequency phase. Estimating the full connecting vectors directly from their norms fails because of their longitudinal null components. The differentiated velocity comparison in 139 succeeds using a second characteristic constraint and scaled angular bounds. Those bounds may cease to hold on a moving strip at a scale fixed in advance.

## 14.3 Compactness and an optical diagnostic

**HEURISTIC.** An endpoint area bound controls the squared shear with a radial weight. Estimating integrated distortion from this alone costs the divergent integral of $ds/s$ at zero. Summing over dyadic scales of the same sky in 140 cures the problem. A second failure is to treat a signed negative norm of curvature as a positive flux norm. Oscillations can cancel, and exceptional angles in 140 need not be the directions selected in 137.

**NUMERICAL.** [JavaScript experiment](code/round14_optics.js) and [rows](code/round14_optics.csv). This tests the endpoint shortcut on the optical ODE only. In logarithmic affine time $x$, prescribe diagonal screen shape with exponents $\pm b$, $\dot b=\sin^2(\pi x/N)/N$ for $0\le x\le N$, zero outside. Integrate $\ddot w=-\dot w-\dot b^2 w$ for the normalized radius starting at $(w,\dot w)=(1,0)$. Record $1-w^2$ and $w e^{\pm b}$ at $N+1$ by fourth-order Runge–Kutta. From $N=4$ to $1024$ the loss dropped from 0.165711 to 0.000732 while the larger normalized axis grew from 1.50593 to 1.64812. The two meshes agreed in loss within $10^{-9}$ at all five sampled widths. This is a single-ray diagnostic with a piecewise smooth profile. It does not test an angular average in a vacuum development or construct a global spacetime.
