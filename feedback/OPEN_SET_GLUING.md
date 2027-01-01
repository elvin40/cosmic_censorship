# Statement (P) by localized perturbation, finite speed, and the bounce map: what is proved, and why the route stops at the rational surfaces (2027-01-01)

> **Correction (2027-01-01).** The statement that the preprint has no estimate after the stop is not correct: its Theorems 20.1, 22.1, and 23.1 apply to ordinary blocks with large ratio. See `FLAT_KASNER.md`, Proposition 6.

One author (AI), one session, no second reader. [P] = hexagon:2612.10818v2 (1798 pages, declared as primarily AI-generated, not refereed), fetched again in this run. Read in full: Sections 74 to 84, 91.1, 93, 94, 105, 106, 111 to 114, 116, 118, 130, 408. Read in part: 24 (statement and 24.1 to 24.2), 31, 36, 115, 117, 404, 407. I did not check its long estimates.
Levels: **PROVED HERE** (argument here, not refereed; "from [P]" = conditional on the named statements of [P]); **CITED** (text opened); **OUTLINE**; **HEURISTIC**; **OPEN**. Definitions are those of OPEN_SET_BKL.md. The singularity is in the future.

**Link to WCC/SCC:** strong cosmic censorship for generic vacuum data without symmetry, 3+1 dimensions, continuous extensions, toward a spacelike singularity. A proof of (P) would give "no continuous extension through the singularity for generic data in an open set", conditional on one preprint and on local silence. **(P) is not proved.** Nothing here concerns weak censorship.

## 0. Result

1. **The three tools together do not prove (P) at the first type of removed region [PROVED HERE, Proposition 2].** A region that is removed near a rational surface has a fixed width at a fixed finite stage. A perturbation that tends to 0 moves it by an amount that tends to 0. So a ball whose closure is inside the region stays inside it. This holds for every perturbation, glued or not.
2. **The sensitivity of the bounce map is not needed and does not help [PROVED HERE, Proposition 3].** The angle is already nonconstant on O for the unperturbed datum. The late digits are free on O. The obstruction is a finite list of early digits, and these are the same for all labels of O and for all nearby data.
3. **Zeros of the twist are not an obstruction for labels with bounded digits [PROVED HERE from [P], Theorem 5].** For each A there is a nonempty open set U_A of data as in Theorem D such that, for **every** label ξ of the torus whose limiting angle has all digits ≤ A, the solution continues for all harmonic time along the normal of ξ. There is no condition on the twist, on grids, or on the initial set |cos ξᵢ| < 2σ. In every ball around ξ the unperturbed datum has an admissible block (Theorem 6). So **(P) holds, with d′ = d, for each O that contains such a label.**
4. **A correction to OPEN_SET_BKL.** An admissible block over O does not give a good label in O (Section 2.3). The digits that are already fixed at the entry of the block can contain one that is too large. So (P) and Proposition 6 there need one more condition, (2.1) below.
5. **What remains, (P1):** balls O on which the angle lies in a gap of the bounded-digit set, that is, balls near a rational surface, at an early stage. One needs a statement on the dynamics near the flat Kasner state on such a ball. Perturbation of the data cannot replace it.
6. The count "a shear reversal fails by a factor e^{a/12}" is not correct. A new count fails by a larger factor (Section 5, HEURISTIC).

**Implication:** the second and third type of removed region are no longer needed as separate cases when digits are bounded, and the open part of (P) is one dynamical question near the flat Kasner state. **Verdict: bad for (P) by this route (the first type is out of reach of small perturbations); good for the second type; neutral for the conjecture.**

## 1. Tool 1: localized perturbation of the constraints

### 1.1 The data space and the gauge
- In [P], "C^q" is the set of vacuum pairs (γ,K) in H^q × H^{q−1}, and not a space of q times differentiable functions. Section 1.2: "Give C^q the relative Sobolev topology. One may throughout take instead the subset of mean curvature −1 with its relative topology." Section 81.1: the entry conditions hold "on a relative H^q × H^{q−1} neighbourhood", and "We can also intersect with the constraint set of mean curvature −1." **So U is open among all vacuum data near its center.** Constant mean curvature is not required.
- The harmonic time starts with t = 0 and unit normal derivative on the given slice. This exists for every datum, so it is no condition.
- Conclusion: a vacuum perturbation that is small in H^q × H^{q−1} stays in U. If the slice class is used, a localized change of compact support does not keep mean curvature −1 in general; work in the full class.
- Smooth data are dense in U ([P], Section 94: smooth directions are dense in the kernel of the constraint differential, and the chart maps smooth data to smooth data). So it is sufficient to perturb smooth data.

### 1.2 The gluing theorems and what they permit

| source (opened) | statement | use here |
|---|---|---|
| Corvino–Schoen gr-qc/0301071, Theorem 2 | if the formal adjoint DΦ\* of the linearized constraints is injective on Ω, each small change of Φ that is supported in Ω and decays at ∂Ω is realized by (g,π) equal to (g₀,π₀) outside Ω; smooth version with exponential weight | exact correction with compact support |
| Chruściel–Delay gr-qc/0301073, Theorem 5.9, Corollary 5.11 | the same in weighted Sobolev spaces, up to the projection on the kernel; the correction extends smoothly by zero | the same |
| Beig–Chruściel–Schoen gr-qc/0403042, Theorem 8.4 and the proof of Theorem 8.7 | an approximate solution of the linearized constraints on a small ball is close to a solution with support in the ball; then an exact vacuum perturbation x + εδx̃ + O(ε²) | **the statement needed: prescribed leading part, support in a ball, exact constraints** |
| Carlotto–Schoen arXiv:1407.4766, Theorem 2.3 | asymptotically flat data localized in cones | not applicable to a small ball in a torus |
| Corvino 2000 | time-symmetric case | text not opened; known here only through gr-qc/0301071 |
| [P], Lemma 93.2 | P v = F solved by variations supported on a chain of balls, if one ball has no Killing initial data | the same tool inside [P], linear level |

The hypothesis holds: by Proposition 74.1 and Section 81.1 of [P], no point of the initial slice has a nonzero Killing germ, for every datum of U. So no ball has nonzero Killing initial data.

> **Lemma 1 [PROVED HERE from the cited theorems].** *Let d ∈ U be smooth, O a ball of the initial slice, p ∈ O.*
> *(a) Let x be a smooth solution of the linearized constraints with compact support in O. Then for small s there are smooth vacuum data d_s = d + s x + O(s²), equal to d outside O. d_s → d in each H^k.*
> *(b) The values δγ(p), δK(p) of such an x can be prescribed arbitrarily, up to an error that is as small as desired. In particular the Kasner ratio u of the ordered eigenvalues of K at p can be changed at first order.*

*Proof.* (a) Φ(d + s x) = O(s²), smooth, with support in supp x. Take a ball with smooth boundary, supp x ⊂ Ω ⊂ O. The adjoint is injective on Ω. Corollary 5.11 of gr-qc/0301073 gives the correction. It is O(s²) and extends by zero. (b) The linearized constraints at p contain second derivatives of δγ and first derivatives of δK with surjective symbols. So given values can be completed to polynomials with P δx(p) = 0. Then P δx = O(r) on the ball of radius r, and Theorem 8.4 of gr-qc/0403042 gives x with |x − δx| ≤ Cr near p. ∎

So the leading part is free at a point, the higher jets are free up to the constraints, and the space of these perturbations has infinite dimension. A perturbation at a **later** slice is equivalent: the vacuum evolution on a compact regular region is a homeomorphism on data, and finite speed preserves localization.

**A change that has no content.** For a diffeomorphism ψ with support in O, d′ = ψ\*d is an exact vacuum perturbation with support in O. The angle becomes Y∘ψ. It moves the rational surfaces inside O, and it is the same spacetime. So "moving the rational surfaces" alone is not progress. What matters is the set of values Y(O).

## 2. Tool 2: finite speed, and the stability of the removed regions

### 2.1 Quantitative form
- *Domain of dependence.* Proposition 75.1: existence on |x| ≤ 1.85L "with a strict causal margin inside the initial 2L ball". Section 82.5: a causal curve moves at most CHᵢ ≤ C′Qᵢ in step i, and each earlier displacement is multiplied by factors ≤ e^{−0.4Ξ}. So the block at stage n over ξ depends only on data within coordinate distance e^{−c tₙ} of ξ, up to a polynomial in Qₙ. Data outside O have no influence on the block when this distance is smaller than the distance of ξ to ∂O.
- *Growth of a perturbation.* Section 106.1 (from (99.4)): up to stretch depth j a change δ of the data changes the entry fields by at most e^{C₀j}δ.

### 2.2 Removed regions persist
Let O be a ball and suppose that a finite chain of blocks of d covers the closure of O, and that at the outgoing slice of the last step the ratio v satisfies **V(v) > r(Q₊)^ω at each point of the closure of O** (stop (81.4)), V(u) = 2 + u + 1/(u−1) + 1/|u−2|.

> **Proposition 2 [PROVED HERE].** *There is δ_O > 0 such that for every vacuum datum d′ with ‖d′ − d‖ < δ_O in H^q × H^{q−1}, the same chain exists for d′ over the closure of O and has the same stop. One can take δ_O ≥ c e^{−C₀j} m, with j the stretch depth at the stop and m the margin in the strict inequalities. If O is so small that its optical diameter is below e^{20Λ₁(Q₀)} on the whole region before the stop, no admissible block over O exists before the stop, for d and for all these d′.*

*Proof.* The chain and the stop are finitely many strict inequalities on fields on a compact regular region. They persist by finite-time Cauchy stability; the rate is 2.1. A block over O has optical radius at least e^{a} with a ≥ 20Λ₁(Q) ≥ 20Λ₁(Q₀) by (81.2), and Λ₁ is increasing. ∎

The same proof applies to a ball inside the region that is undecided near a zero of the twist at a given stage.

**Consequence.** For such O, (P) cannot be satisfied by ordinary evolution, whatever the perturbation is. An admissible block over O must occur **after** a passage through ratios V > r(Q)^ω, where [P] has no estimate. This decides the key question of the task for the first type: the selection cannot be restarted over O by a small change of the data.

### 2.3 Correction: a block over O is not sufficient
Condition (81.2) restricts only the present ratio u. Take a block with central ratio u = 4 − 1/N, N = Q. Then V(u) < 7, so (81.2) holds. In the chart, k varies by at most e^{−Λ₃(Q)} ≪ 1/N². So every label of the block has ratios near 3 − 1/N and 2 − 1/N at the next entries, and V ≥ N/2 > r(Q₊)^ω after at most two transitions. **All records in this block stop.** [PROVED HERE; arithmetic in `open_set_gluing/check.py`.] So Proposition 6 of OPEN_SET_BKL ("each datum in 𝒲_O has a good label in O") is not correct as stated. The reason in the outline there (a constant C₀ that depends on the earlier digits) concerns past digits. The problem is the digits that are already determined and not yet used.

The correct requirement is a block together with

> **(2.1)** *an irrational number y in the interior of the range of the limiting angle over the block, with V(Fⁱy) < ¼ r(Qᵢ)^ω at each later entry, Qᵢ the scale along its record.*

(2.1) is an open condition up to the rank that the block determines. After this rank the digits are free, and digits 1 satisfy it. With (2.1) the outline of Proposition 6 can be used. Below, (P) means: block with (2.1), or shear reversal.

## 3. Tool 3: the bounce map

> **Proposition 3 [PROVED HERE].** *Let O be a connected open set of labels, Y continuous on its closure, and 𝒜 a set of angles.*
> *(a) If Y(O) ∩ 𝒜 ≠ ∅, no perturbation is needed.*
> *(b) If the closures of Y(O) and 𝒜 are disjoint and Y′ → Y uniformly on O for d′ → d, then Y′(O) ∩ 𝒜 = ∅ for all d′ near d.*
> *(c) If Y is nonconstant on O, then Y(O) contains a continued fraction cylinder [b₁;…,b_m]. All digits after rank m are free on O. In particular O contains labels whose digits after rank m are all 1.*

*Proof.* (a), (b) are immediate. (c) Y(O) contains an interval, and cylinders of high rank have small length. ∎

- By [P] (Section 84 and Theorem 105.1) Y is a submersion on the initial balls, and it is stable under small changes of the data near the selected set.
- So perturbation can matter only when the closures touch and the sets do not meet. Then a smaller O is in case (b).
- **The Lyapunov exponent π²/(6 ln 2) does not enter.** It says that a change δ of the angle changes the digits after rank about (6 ln 2/π²) ln(1/δ), for almost every angle. These are late digits. The stop is caused by a digit of rank ≤ m, and m is fixed by O. When δ → 0 the changed digits have rank → ∞.
- The spectral gap of the transfer operator gives statistics of the late digits. No statistics are needed, since existence of one label is sufficient.

## 4. The billiard picture (coordinator's addition)

**Texts opened.** Grabiner–Lagarias math/9707215 (vertical geodesics {θ+it} on the modular surface; the cutting sequence is computed from the additive continued fraction of θ, through a related expansion, by a finite automaton; it cites Series for the coding). Damour–Henneaux–Nicolai hep-th/0212256 (abstract: billiard "at a generic spatial point"; Section 8: for pure gravity in four dimensions the walls are those of the Weyl group of AE₃, and without the symmetry walls the chamber is "the ideal equilateral triangle having its three vertices at infinity"). Kleinbock–Margulis math/9812088 (it quotes Sullivan's logarithm law: lim sup dist(y,γ_t(y,ξ))/log t = 1/k for almost all directions on a noncompact quotient of H^{k+1} of finite volume). **Not opened:** Series 1985, Sullivan 1982, Wirsing 1974. Nothing below uses them.

### 4.1 (a) The removed set of the first type
Let p/q = pₙ/qₙ be a convergent of y, θ = qₙ₋₁/qₙ, and Yₙ₊₁ the complete quotient (its integer part is the digit aₙ₊₁).

> **Lemma 4 [PROVED HERE, elementary; checked by exact arithmetic in `check.py`].** *(a) The vertical geodesic from ∞ to y, seen from the cusp p/q, has maximal height 1/(2q²|y − p/q|) = (Yₙ₊₁ + θ)/2. (b) In each cylinder of rank n the proportion of the length with aₙ₊₁ ≥ N is (1+θ)/(N+θ), which lies between 1/N and 2/(N+1).*

*Proof.* (a) A map of SL(2,ℤ) with p/q ↦ ∞ sends the geodesic to a half circle with end points at distance 1/(q²|y−p/q|). With y = (p + x p′)/(q + x q′), x = 1/Yₙ₊₁, one has q²|y−p/q| = x/(1+xθ). (b) The set is x ≤ 1/N; insert. ∎

So a hole at rank n is the set of labels with Y(ξ) in an interval |y − p/q| < 1/(2H q²): **the labels whose geodesic enters the horoball at p/q above height H.** H is about half the permitted digit, of order r(Q)^ω = min{Q^{γ₀}, e^{2Q₀^{5ζ}}(log Q)³} at the scale Q of the stage. By (84.4), (84.5) digits up to e^{Q₀^{5ζ}}(1+n)² are permitted.

*Distribution.* (i) Each cylinder of rank n contains one interval of the hole, next to pₙ/qₙ, with proportion about 1/N. The other side of pₙ/qₙ is in the neighboring cylinder. (ii) So each open set of angles contains complete holes at all sufficiently high ranks. The union of the holes is open and dense, and its proportion is at most Σ 2/Nₙ. With Nₙ ≥ C(1+n)² this is small. This agrees with Theorem 2 of OPEN_SET_BKL. (iii) The permitted excursion depth grows like 2 log n + const, and typical geodesics have lim sup depth/log t = 1. So the bound removes only a finite number of excursions of a typical geodesic. [HEURISTIC as a comparison of [P] with the logarithm law; Lemma 4 is exact.]

### 4.2 (b) Is there a cleaner proof?
Yes for the arithmetic, and it is Proposition 3 (c): O fixes the geodesic up to a finite time, and its continuation is free. It also shows in one sentence why the route fails: **if the fixed part of the geodesic already contains the cusp excursion that is too deep, a small change of the end point does not remove it.** A change that removes it must have size at least 1/(2Hq²), up to the distance of O to the edge of the hole.

A limit of the picture: it describes the diagonal metric components at one point. During an excursion with u ≥ a^C the third optical direction does not contract sufficiently, and the solution is not a billiard on horizon scale. The picture says where the hole is. It does not say what happens in it.

## 5. First type: the shear reversal as an alternative [HEURISTIC]

The count in OPEN_SET_BKL Section 5 lets the twist grow at rate 2 near the rational surface. Rate 2 holds in units of the positive velocity p. Near the flat state (0,0,−1) the rate is 2h|x| in units of the third velocity, so there is no growth of this size. A new count:

1. A rational label reaches u = 2, then u = 1, then u = ∞. Start with an entry at the state K(1,1) = diag(1,−2,−2). The rates of the frame rows (G = k − tr k) are (4,1,1). The transition occurs at T ≈ a/2 and gives diag(−1,0,0), with rates (0,1,1).
2. The new long direction is the **old first axis**. Its row has contracted by e^{−4T} = e^{−2a}. If the shear has optical gradient e^{−a} at entry, it has gradient e^{−3a} after the transition. In (24.1) this gradient is h³. So h = e^{−a}, and not e^{−a/3}.
3. *Conditions that can hold:* the old twist decays at rate 2 and the transverse rows at rate 1. A wait of length about 4.5a gives the sizes h³ and h^{9/2}. This wait is short against 1/h.
4. *Condition that fails:* (24.1) needs the new twist Q = 2h^{3/2}η + …, with η of size one. The entry e^{−a} of the new twist decays at rate 4 up to T. Commutator sources leave about e^{−5a/2} = h^{5/2}. The upper bound of [P], (79.9), is e^{−2a+7η} ≈ h². Both are much smaller than h^{3/2}. **So the twist is too small by a factor between about h^{1/2} and h.**
5. *Second failure:* u = 1 needs k₂₂ = k₃₃ and k₂₃ = 0. These are two conditions. With k₂₃ ≠ 0 on the surface {k₂₂ = k₃₃} the shear does not pass through 0. (24.1) needs k₂₃ = O(h^{3−ρ}) after a constant rotation. So the reversal is expected on curves in the rational surface and not at each of its points. A given ball O in the hole need not meet them.

So an ordinary block does not enter Theorem 24.1. If the gradient at entry is much smaller than e^{−a}, the numbers change; I did not examine this. The alternative "ordinary block at a slightly different angle" is excluded by Proposition 2.

## 6. Second type: zeros of the twist

**Perturbation.** At a fixed stage a small change moves the zero set by O(e^{C₀j}δ), so it cannot free a ball inside the undecided neighborhood (2.2). A zero set of codimension one need not meet every ball, but its neighborhood can contain O. So perturbation does not solve this case. **The dynamics does, for bounded digits.** [P] contains the needed estimate in a part that OPEN_SET_BKL did not use: Proposition 112.1 (all exits from a Kasner state with angle in a compact irrational set, with or without a zero of the twist) and Section 118 (one velocity field for all histories).

E_A = irrational numbers with all digits ≤ A; K_A = the compact set of ratios of (112.2).

> **Theorem 5 [PROVED HERE from [P]: (74.3), (74.4), Propositions 112.1, 116.1, Lemma 117.1, and the proof in Sections 118.1, 118.2].** *Fix A ≥ 2. For q ≥ q(A) and Q₀ ≥ Q₀(A), with the datum (74.2), there is an open neighborhood U_A of this datum in the vacuum data in H^q × H^{q−1}, which can be taken inside the open set of Theorem D, and for each d ∈ U_A a C¹ function Y\* on the whole torus,*
> Y\* = φ + λF + O(λ²) in C¹, F = Σ cᵢ sin ξᵢ, cᵢ ≠ 0,
> *such that for **every** label ξ ∈ T³ with Y\*(ξ) ∈ E_A the solution near the normal of ξ exists for all harmonic time, and either it tends to a nonflat Kasner state, or it has infinitely many exits, separated by waits of length → ∞ near Kasner states with ratio in K_A. The ratios are the images of Y\*(ξ) under the operations of Proposition 112.1.*

*Proof.* **Entry.** On the initial slice of (74.2), D ≈ R^{−1}∂_ξ in bounded units. By (74.3), (74.4) the connection components are O(λ/R), and an optical word of length i ≥ 1 on k is O(λR^{−i}), at every label. So on each fixed optical ball the fields are within Cλ/R of the constant state K(u(o)), with decay per derivative as in Lemma 111.3. Hence the hypothesis of Proposition 112.1 holds at **every** label with L ≥ c a₀, through any reserved order M. The ratio is φ + O(λ), near φ = [1;1,1,…] ∈ E_A. First fix A, then M, then q, then Q₀ so large that L ≥ L(A,M). These are finitely many strict inequalities on a compact slice, so they hold on a neighborhood U_A. No lower bound of the twist B₁₁ or of ∂Y is used.
**Continuation.** Section 118.1 treats histories that start from any slice with this entry estimate. Its inputs are Propositions 112.1 and 116.1, and Lemma 117.1. Section 118.2 joins the readings to one field V, and says: "The estimate uses no regularity of the set of eligible centres." If V₃/V₂ ∈ E_A, "Its finite choices therefore apply … by the rational margins in (112.2). The new exact angle belongs to K_A and reentry is eligible." This gives continuation at every step.
**Regularity.** The increments of V are at most e^{−Dd_j} in C^r of the entry coordinates, with D prescribed after the exponents of the low-order geometry. The change to ξ costs R^r ≤ e^{C a₀}. Take D large. The first reading differs from the initial velocity by corrections of positive spatial order, O(e^{o(a₀)}R^{−2}) in C¹_ξ (compare (83.5)). With (74.4) this gives Y\*. ∎

*Comparison with the use in [P].* Theorem 118.1 is stated for special boxes E_A × disk that are built near the second seed. The construction of the field in 118.1 and 118.2 uses only the entry estimate. I apply it with the initial torus as entry. This is an extension of the statement by reading its proof.

> **Theorem 6 [PROVED HERE from Theorem 5, (114.4), Section 80.2, up to the constants in the last step].** *Let d ∈ U_A, Y\*(ξ) ∈ E_A, and O a ball with ξ ∈ O. Then d has an admissible block over O ((75.2), (81.2), Q ≥ Q₀) with (2.1).*

*Proof.* Take a wait of length H (H arbitrarily large, also in the permanent case). On its middle part |D^I k| ≤ C_I e^{−γ|I|H} and |D^I(B,A)| ≤ C_I e^{−γ(|I|+1)H} for |I| ≤ M, on a fixed ball ((114.4)). From H/4 to 3H/4 the rows contract at rates ≥ c_A, so a fixed ball at H/4 contains an optical ball of radius e^{c′H} at the later slice. Put a = γ′H with γ′ < min(c′, γ)/4, and Q = K a, with a constant K = K(A) larger than the polynomials in V in (75.1), (81.2) at V ≤ V_A. For H large: 20Λ₁(Q) = 20Q^{1−ζ} ≤ a ≤ Q/(B\*V^k), V_A ≤ 2r(Q)^ω, Q ≥ Q₀.
*Conditions (75.2):* |B_ii| ≤ 2e^{−a−d} and |B_o| + |s| ≤ 10e^{−a} from the bound e^{−γH}. For the auxiliary fields smooth (W,D) at unit length as in Section 80.2, and diagonalize; the gaps are bounded on K_A. For j ≤ M the derivatives are ≤ e^{−jγH/2} ≤ e^{−ja}. For j > M they are ≤ e^{P(J)−MγH/2} ≤ e^{−Q} if Mγ/2 > 2Kγ′. The discrepancy in H^m is ≤ e^{−(M−m)γH/2} ≤ e^{−Q} if M is large. Here J = ⌈Q^{10ζ}⌉, and P(J) = o(a) for small ζ. So M, and with it q, depends on A only. The variation of k over the chart is ≤ e^{a−γH} ≤ e^{−Λ₃(Q)}.
*Over O:* backward maps of labels contract by Ce^{−c(t−s)} (Section 114.1), so the label image of the chart shrinks to ξ. *(2.1):* the digits of Y\*(ξ) are ≤ A, so V stays ≤ V_A < ¼ r(Q)^ω. ∎

> **Corollary 7.** *For d ∈ U_A, (P) holds with d′ = d for each ball O with Y\*(O) ∩ E_A ≠ ∅. This includes balls centered on zeros of the twist at any stage, on seams, on the set of exceptional centers, and in {|cos ξᵢ| < 2σ}.* The stops (81.3) do not occur at these labels for Q large, since |u − l/m| ≥ c_A m^{−2}.

- The new labels Y\*^{−1}(E_A) form a compact set of measure zero. Its dimension is 2 + dim E_A near points where Y\* is a submersion, and dim E_A → 1. The set is still **nowhere dense**.
- *No end points at these labels [OUTLINE].* The middle parts of long waits converge, on fixed boxes, to Kasner metrics with three distinct exponents (u irrational in K_A). Causal curves traced back stay in the moving boxes of Section 114.1. So the proof of Theorem 1 of OPEN_SET_BKL applies to curves that arrive at these labels. This also removes the item "Not checked" at the end of its Section 2.
- *Larger digits later [OUTLINE].* L grows at least geometrically ((116.1)). For smooth d ∈ U_A digits aⱼ ≤ ψ_d(j) are permitted, with some ψ_d → ∞ that is not explicit. The early digits stay bounded by A.

**Not covered.** Zeros of the twist at a stage where the ratio is larger than A and at most r(Q)^ω. Proposition 112.1 needs L ≥ L(u) with no explicit function L(u). A version with L(u) polynomial in u would close this case. [OPEN]

## 7. What remains

Write J = Y\*(O). If J ∩ E_A = ∅ and O is connected, J lies in one gap of E_A. So all labels of O have the same digits up to a rank j, and the digit of rank j is > A.

| O | (P) over O |
|---|---|
| J ∩ E_A ≠ ∅ | **true**, d′ = d (Corollary 7) |
| O meets the selected set 𝒢 of [P], with digits up to r(Q)^ω and twist not near 0 | **true**, d′ = d ([P], Sections 81 to 84) |
| digit in (A, r(Q)^ω] at rank j, and O near a zero of the twist, a seam, or an exceptional center at this stage | OPEN; needs Proposition 112.1 with explicit dependence on u |
| digit > r(Q)^ω at rank j (hole of the first type) | OPEN; **not** reachable by small perturbation and ordinary evolution (Proposition 2) |

> **(P1) [OPEN].** *For a dense set of d ∈ U_A and each ball O of the last two rows: there is a finite time at which some fixed-radius optical ball over O is within e^{−L} of a Kasner state with ratio near K_A, L ≥ L(A,M), and the range of the limiting angle over this ball meets E_A.*

(P1) for all such O gives (P), by the proof of Theorem 6 [OUTLINE: the field V is built from the later slice]. It is a statement on **exits from a nearly flat state**: the solution over a small ball that enters with ratio u ≥ a^C must later come near a Kasner state of bounded ratio. If over some open part of O the solution tends to nonflat Kasner states with a nonconstant irrational ratio, (P1) can be tried with larger a at later times. So the case to exclude for generic data is that the solution over O never comes near a nonflat Kasner state of bounded ratio on a horizon-size ball.

**Is (P) false for the first type?** Not decided. Proposition 2 shows that the proposed route fails. It does not show that no later block exists.

**What small perturbations can still do.** After a passage through the hole has been described for d, the later state is an unknown finite-time quantity. A localized perturbation (Lemma 1) can then remove nongeneric coincidences, for example a constant limiting angle on an open set. So gluing is a tool for the last step and not for the passage.

## 8. Local silence, (L)

- *At a label with Y\*(ξ) ∈ E_A:* confinement holds. A causal curve from a late event near ξ, followed back, stays in the moving boxes, and its label displacement tends to 0. So a curve that arrives at ξ is controlled.
- *On a neighborhood of ξ:* not given. Each neighborhood contains complete holes (Section 4.1 (ii)). There the light speeds are not known to be integrable.
- *For the perturbed datum near O:* not given. An admissible block controls a finite time only.
- So even a proof of (P) for all O gives, for residual data, a dense set of good labels, and it does **not** give (L). A tube of timelike curves above a boundary point could have labels that do not converge, or that all converge into holes. (L) remains a separate open statement.

## 9. Conclusion for the final target
"No continuous extension through the singularity for generic data in an open set" is **not** obtained. Two inputs are missing: (P1) and (L). The permitted wording of OPEN_SET_BKL Section 6 is unchanged.

## 10. Weak points and search record
1. **Theorem 5** rests on my reading that Sections 118.1 and 118.2 use only the entry estimate. The passage in 118.3 with two seeds is not used. A referee must check the choice of constants: D after the low-order exponents, M after D, q and Q₀ after M.
2. **Theorem 6:** the comparison of the polynomial P(J) from Section 80.2 with the constant C_J of (75.2) is by the same absorption as in [P] (slack e^{−cH}), and I did not compute it. The permitted small ζ depends on finitely many polynomials.
3. **Proposition 2** concerns a fixed chain of blocks. It does not exclude a different foliation. Any admissible block must be in the region after the stop if O is small, since the region before the stop is compact.
4. **Section 5** is a count of exponents and not an estimate.
5. All statements "from [P]" depend on an unrefereed text of 1798 pages.
6. Corvino 2000, Series 1985, Sullivan 1982, and Wirsing 1974 were not opened.

*Search (2027-01-01).* arXiv interface, 8 abstract queries: BKL and generic (83 records, the newest 12 titles read); BKL, vacuum, and symmetry (6); "spacelike singularity" and oscillatory (11); gluing, cosmological, and constraint (9); "initial data", gluing, and singularity (7); mixmaster and inhomogeneous (32, newest 12); spike, singularity, and vacuum (8); "cosmological billiard" (24, newest 12). Hexagon interface, 9 queries: BKL (7), Kasner (14, newest 12), "Bianchi II" (3), Mixmaster (1), "cosmic censorship" (9), and gluing or constraint terms (no relevant hit); "spacelike singularity" gave 0. Web: 2 searches. Inside [P]: "nowhere dense", "dense open", "every open set".
*Related results found:* hexagon:2612.06071v1 (special smooth vacuum data, population of volume fraction > 1 − ε; it says "The retained population K has empty interior, since the field extending U takes rational values on every open set"), which states for its own data the same obstruction as OPEN_SET_BKL; [P], Theorem 407.1 (residual smooth data: recurrence near **analytic** Kasner ends, in measure); [P], Section 408.4 (ordinary tail for every datum of a Sobolev open set, stated as open). arXiv:2408.12427, 2408.12434, and 1206.0932 concern symmetric classes (titles). I found no statement on density of good labels for generic data without symmetry, and no use of constraint gluing to perturb data toward an oscillatory singularity outside [P]. This is a search result and not a claim of priority.
