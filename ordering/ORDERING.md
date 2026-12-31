# Preserved orderings in the spherical Einstein-scalar field model (2026-12-28)

Status labels: [RV] read verbatim at the cited place; [D] derived here, one reader only, not refereed; [N] numerical; [U] unverified.

## 0. Summary

0.1 No ordering in the general data space was found. The orders by m, by μ, by (∂vφ)², and by |∂v(rφ)| are refuted (Section 3).

0.2 An ordering exists on a restricted class [D]. Let h = d(rφ)/dr on an outgoing cone. The class K2 = {h' ≥ 0, h'' ≥ 0} is invariant under the flow. On it, all quantities of the system are monotone in r and in time (Section 4).

0.3 Main consequence [D], Theorem A: if the data are in K2 on 0 ≤ r ≤ R, then the first singularity at the center is never naked if its past cone meets the data cone in r < R. Every ingoing cone just outside the past cone of the singularity becomes trapped. With h' > 0 and h'' > 0 at R, the case r = R is included. The interior of K2 is open in C²([0,R]).

0.4 This does not settle the smooth problem. K2 is a restricted set of data. The data of Choptuik type oscillate and are outside it.

0.5 The order preserved on K3 compares the times of singularity formation (Theorem B). It does not by itself separate naked singularities from trapped ones.

0.6 Monotonicity of the outcome in the amplitude (candidate d) is neither proved nor refuted. 64 random profiles and three two-shell families show one switch each [N].

## 1. Literature

### 1.1 Sharp thresholds for ordered flows

1.1.1 Zlatoš, https://arxiv.org/abs/math/0504333, Theorems 1 and 2 [RV]: for ignition and bistable reactions with T0 = χ[−L,L] there is L0 such that T → 0 for L < L0, and T → 1 for L > L0. Proof of Theorem 1 [RV]: "the comparison principle implies that the three sets are intervals with A lying to the left of B and B to the left of C", then "The proof will be finished if we show that B contains a single element." So the order gives only an interval of threshold parameters. A second argument (his Lemma 4, a strict gain) reduces the interval to one point.

1.1.2 Poláčik, https://www-users.cse.umn.edu/~polacik/Publications/threshold.pdf, Section 1 [RV]: the question is "whether there is just one threshold value or a continuum of them". On Zlatoš: "there is exactly one threshold value". On Du–Matano: "Using their new convergence result for equations on R, they were able to treat very general families of initial data." On method: "the proofs in these papers rely on one-dimensional techniques, notably the Sturmian intersection-comparison arguments". I did not open Du–Matano itself.

1.1.3 Enciso–Hirsch–Smith, https://arxiv.org/abs/math/0605202 [RV]: strongly order-preserving means monotone, and for x < y there are open U ∋ x, V ∋ y and t0 with Φ_t0(U) ≤ Φ_t0(V). Limit Set Dichotomy: for x < y, either ω(x) < ω(y), or ω(x) = ω(y) ⊂ E. Lemma 5: for e ∈ E \ E_s, "SB(e) is unordered and hence shy", because "any line parallel to v meets SB(e) at most once". These statements need compact orbits and equilibria. Our flow has finite-time singularities, so they do not apply directly. Takáč (codimension-one Lipschitz manifolds of order-unstable points) was seen only in a search summary [U].

### 1.2 Hyperbolic comparison principles

1.2.1 Protter (1958), Weinberger, and Sather (1966) have maximum principles for two-variable hyperbolic operators near the initial line. Seen only in search summaries [U].

1.2.2 In this model ψ = rφ solves ∂u∂vψ = −Vψ with V = μ(−∂u r)(∂v r)/((1−μ) r²) ≥ 0 [D]. This is the sign of a Klein–Gordon mass term. The Riemann function oscillates (Bessel J0 for constant V), so positivity of ψ is not preserved in general. The opposite sign would give positivity.

### 1.3 Monotonicity in Christodoulou's papers

1.3.1 CQG 1999 (local PDF) [RV]. p. A30: M(u) "is a non-increasing function". p. A32: "ν < 0 everywhere in Q, while λ > 0 in the past of A, λ = 0 along A, and λ < 0 in the future of A". p. A32, extension criterion: if μ → 0 at a point of the center from its past, and the past cone meets C0+ at a point of continuity of α0, the solution extends regularly.

1.3.2 Trapped spheres, p. A31 [RV]: if δ0 ≤ c0 and η0 > c1 δ0 log(1/δ0), "then S2 becomes trapped before S1 reduces to a point on 0". This is a sufficient condition, not a comparison of two data.

1.3.3 Codimension theorem, p. A33 [RV]: for each α0 ∈ E there is f such that the line {α0 + cf} is contained in G "except for α0 itself". So the outcome is collapse on both sides of α0. A theorem "one switch from dispersion to collapse at every exceptional datum" is therefore false.

1.3.4 Annals 1999, Theorem 2.1 [RV]: if γ is unbounded and the resonance condition fails, "Then A is nonempty, v^0 = v^* = 0, so that B0 = O and both A and B \ B0 issue from O." Theorem A below gives the part v^0 = 0 for K2 data without a genericity condition.

1.3.5 Conjecture, p. A34 [RV]: "If P is a terminal indecomposable past set in M whose trace on H has compact closure K, then for any open domain D in H containing K, the domain of dependence of D in M contains a closed trapped surface."

1.3.6 Entropy identity, p. A30 [RV]: the decay of g for r < 2M1 "was accomplished using an identity satisfied by the quantity −∫ g log g dr". Here g is normalized at infinity and takes values in [0,1]. The identity itself is in the 1987 paper, which I could not open. Assessment [D]: M = (1/2)∫(1−g)dr, and −g log g ≤ 1−g, so 0 ≤ S ≤ 2M. For dispersion g → 1. For collapse g → a step function with values 0 and 1 (p. A30). In both cases −g log g → 0 pointwise. So S does not separate the two outcomes. The identity was used after M1 > 0 was known. I found no use for an ordering. I did not test if S is monotone in u.

1.3.7 Cicortas, arXiv:2605.19143 [RV]: "The main idea is to use the monotonicity properties of the system (1.1) in circular symmetry and derive a differential inequality for the quantity η". Again no comparison of two solutions.

1.3.8 Luk–Oh, arXiv:1402.2984, Lemmas 4.1, 4.3, 4.6 [RV]: signs of ∂u r, ∂v r, ∂v m; ∂uλ = ∂vν ≤ 0; λ/(1−μ) is nonincreasing in u. Luk–Oh–Yang, arXiv:1605.03893, Theorem 1.1 [RV]: global solutions with "arbitrarily large (and in fact infinite)" BV norm and Bondi mass. So a large mass does not imply collapse.

1.3.9 Costa–Mena, arXiv:1309.6982, eqs. (10)–(15) [RV]: Dh = G(h − h̄), D∂rh − 2G∂rh = −J∂r h̄. Our equation (4.2) agrees with it for Λ = 0. They state no sign for J.

### 1.4 One-parameter families

1.4.1 Gundlach–Martín-García, https://arxiv.org/abs/0711.4620, Section 3.2 [RV]: "It is an empirical fact that typical one-parameter families cross the threshold only once, so that there is every indication that it is a smooth submanifold, as we assumed in the phase space picture." Also: "Generic one-parameter families behave in this way, but this is difficult to prove in generality."

1.4.2 I found no reported family of the massless spherical scalar field with more than one switch. For two coupled fields (massless and massive), Kelson-Packer–Belz (arXiv:2108.06355) report dispersal at larger amplitudes; seen in a search summary only [U].

### 1.5 Prior ordering arguments for this model

Five searches (arXiv, Zenodo, hexagonmath.org, general) found no comparison principle and no invariant convexity class for this model. This is not a proof of novelty. Christodoulou 1986, 1987, 1991, 1993 were not readable here (publisher block). A check of those four papers is required before any novelty claim.

## 2. Equations used

Bondi coordinates, u = proper time at the center, before trapping. h = ∂r(rφ), φ = h̄ = (1/r)∫0^r h, p = ∂rφ = (h − h̄)/r, g = exp ∫0^r s p² ds, ḡ = (1/r)∫0^r g, 1 − μ = ḡ/g, m_r = (r²/2)(1−μ)p² (same normalization as the task).

(2.1) ∂u h = (ḡ/2)∂r h + ((g − ḡ)/(2r))(h − h̄). Ingoing rays: dr/du = −ḡ/2.

[D]; it is equation (10) of arXiv:1309.6982 and the 1−μ and ray relations of Annals (1.11). h as a function of r on an outgoing cone is geometric. It does not depend on the choice of u or v.

## 3. Candidates that fail in the general data space

### 3.1 (a) order of m, (b) order of μ, and order of r²(∂rφ)²: REFUTED

3.1.1 Persistence, exact example [D]. Small data, leading order in the amplitude ε, where h(u,r) = h0(r + u/2) and m = (1/2)∫(h − h̄)² dr. Take h1 = 2r and h2 = 6r − r² on [0,3]. Then θ1 = r∂rφ1 = r and θ2 = 3r − (2/3)r² ≥ r on [0,3], so m1 < m2 for 0 < r ≤ 3. At u = 3, θ1 = r and θ2 = (3/2)r − (2/3)r². At r = 3/2: m1 = 0.5625 and m2 = 0.3375. The order is reversed. By continuous dependence the example holds for the nonlinear system for small ε. Numerical check at ε = 0.01 [N]: at u = 3, r = 1.49, μ1 = 7.40e−5 and μ2 = 4.49e−5.

3.1.2 Outcome [N], massorder.json. h1 comes from φ1 = r² exp(−((r−1)/0.3)²). h2 comes from θ2 = sqrt(θ1² + small smooth positive term), so φ2 is monotone and θ2² ≥ θ1² at every r. Threshold amplitudes: 0.20692 for h1; 0.2867 (N=64) and 0.2871 (N=96) for h2. Take 0.2276 h1 and 0.2584 h2. The second datum has larger θ², m, and μ at every r > 0. The first collapses. The second disperses. Both are at 10 percent distance from their thresholds.

3.1.3 Reason: m does not see the sign of ∂rφ. The profile with a sign change focuses more strongly.

### 3.2 (c) order of |∂v(rφ)|: REFUTED [D]

Use the field shift φ → φ + c, which leaves the geometry unchanged. In the gauge ∂v r = 1/2 it adds c/2 to α. Let α2 be any datum with collapse and |α2| ≤ C. Let α1 = C + 1 + (small datum). Then |α1| > |α2| everywhere, α1 gives a regular dispersing solution, and α2 collapses. Any useful order must be invariant under the field shift and compatible with φ → −φ. This excludes every pointwise order of φ or of α.

### 3.3 (d) amplitude along rays: OPEN

3.3.1 A reversed pattern would need a ray A(s1 + ρ s2) that meets the threshold more than once. For two separated ingoing shells, let A2 = F(A1) be the threshold for the outer shell in the presence of the inner one. A second crossing occurs iff d ln|F|/d ln A1 > 1 somewhere on (0, A1*).

3.3.2 Results [N], shells_N64.json, shells2_N64.json, shells2_N96.json: four geometries (one with overlapping shells), both signs of ρ, A1/A1* from 0.3 (0 for the overlapping case) to 0.99997. The slope is negative at every sampled point. The inner shell always helps the outer shell to collapse. For the three separated geometries, N = 64 and N = 96 agree in F to 0.4 percent for "far" and "thin", and to 2.3 percent for "mid" (largest difference at the points nearest the threshold). The overlapping geometry was run at N = 64 only.

3.3.3 Heuristic [D, not a proof]. The last echo of the inner shell has size ℓ ~ (A1* − A1)^γ with γ ≈ 0.37 < 1. So |dF/dA1| diverges at A1*. The sign of that term decides if re-entrance exists. In the tested families the sign is always the one that gives no re-entrance.

3.3.4 Random profiles [N], rays.json: 64 random sums of 1 to 4 Gaussian shells, 46 amplitudes each between 0.1 and 4 times the first threshold, N = 64. Every profile has exactly one switch. A window narrower than the grid would not be seen.

3.3.5 For data that are constant near the center and not constant, collapse for A → ∞ follows from the criterion 1.3.2 [D]: take r1 at the edge of the constant part; then m1 = 0, and 2m2/r2 → 1 as A → ∞ at fixed small δ0. Dispersion for small A is Christodoulou's small-data theorem. So at least one switch exists on such rays.

### 3.4 (e) monotone class only: h' ≥ 0 or ∂rφ ≥ 0 without convexity: REFUTED [N]

h = 3 tanh(4r) on [0,1]: min h'/max h' = −0.08 at u ≤ 0.6 (N = 64 and 96), k1.py. The reason is the term J of Section 4: its coefficient E = (y − Y)/2 becomes negative where g p² decreases.

## 4. The class that works

Notation: ω = h', χ = h'', ψ = h''', y = g p², Y = (3/r³)∫0^r s² y ds, q = (g − ḡ)/(2r) = rY/6, E = (y − Y)/2, D = ∂u − (ḡ/2)∂r (derivative along ingoing rays). Note g' = r y, ḡ' = 2q, p = ∫0^1 t ω(rt)dt.

K2: ω ≥ 0, χ ≥ 0. K3: ω, χ, ψ ≥ 0.

### 4.1 Identities [D]; checked symbolically on random polynomials to the available order (algebra.py)

(4.2) Dω = 2qω + E r p.
(4.3) Dχ = 3qχ + J, J = (y − 2Y/3)ω + (1/2)(y − Y)ω + (1/2) r p y' − 2(y − Y)p.
(4.4) Dψ = 4qψ + 3(y/2 − Y/3)χ + J', with, for Δ = (y − Y)/r,
J' = ω(2y' − 11Δ/2) + (3y/2 − 7Y/6)χ + (1/2) r p y'' + p(−5y'/2 + 10Δ).

### 4.2 Lemma 1 (invariance) [D]

K2 and K3 are preserved on the domain of dependence {0 ≤ r ≤ r_R(u)}, where r_R is the ingoing ray from r = R.

Proof. Let ω, χ ≥ 0.
1. p ≥ 0 and p' ≥ 0. So g and y are nondecreasing, and Y ≤ y, E ≥ 0. Then Dω ≥ 0.
2. ω is nondecreasing, so p ≤ ω/2. Hence (y − 2Y/3)ω ≥ 2p(y − 2Y/3) ≥ 2p(y − Y). So J ≥ 0 and Dχ ≥ 0.
3. In K3, p'' ≥ 0 and y'' ≥ 0. Then 0 ≤ Δ ≤ y'/4, because y − Y = r^{-3}∫0^r s³ y' ds. The coefficient of ω in J' is ≥ 0.625 y'. With ω ≥ 2p, the ω and p terms add to at least p(3y'/2 − Δ) ≥ 0. So Dψ ≥ 0.
4. For strictly positive data, consider the first time at which ω or χ (or ψ) vanishes. Along the ray to that point the function did not decrease. This is a contradiction. For data in the closed class, add ε(r + r² + r³) and use continuous dependence. Every point is reached by an ingoing ray from the data, so no boundary condition is needed at r = 0 or at r_R. ∎

### 4.3 Lemma 2 (monotone quantities) [D]

In K2, before trapping: ω, p, g, ḡ, and μ are nondecreasing in r at fixed u, and nondecreasing in u at fixed r.

Proof. In r: 1 − μ = ∫0^1 exp(−r²∫_t^1 σ p(rσ)² dσ) dt, and p is nondecreasing. In u: ∂uω at fixed r is (ḡ/2)χ + Dω ≥ 0, and p, g, ḡ, μ are monotone functionals of ω. ∎

### 4.4 Theorem A (no naked singularity in the class) [D]

Let h0 be C² on [0,∞), and in K2 on [0,R] (or −h0 in K2). Label ingoing rays by their initial radius v.

1. For every v ≤ R, exactly one holds: the ray v reaches the center and the solution is regular on its domain before that; or it meets a marginally trapped sphere at a positive radius.
2. There is v_c ∈ (0,R] such that all v < v_c reach the center, and, if v_c < R, all v ∈ (v_c,R] meet the apparent horizon A. In that case the ray v_c ends at the first singular point O of the center.
3. So if v_c < R, every neighborhood of the past of O contains rays that become trapped (v^0 = 0 in the notation of Annals (2.8)). For asymptotically flat data, A is non-empty and future null infinity is complete by Dafermos, gr-qc/0403032, Theorem 1 [RV: "If A is non-empty, then I+ is future complete"]. O is not a naked singularity.
4. If also h0'(R) > 0 and h0''(R) > 0, then K2 holds on [0,R+ε], so the conclusion includes v_c = R.

Proof.
Step 1. Let T be the maximal time for the domain of the ray v, and suppose r_v(u) → ρ > 0. Then ∫^T ḡ(u,r_v(u))du < ∞, because dr_v/du = −ḡ/2. ḡ is nondecreasing in r, so ∫^T ḡ(u,r)du < ∞ for r ≤ ρ. For r < r' ≤ ρ: g(u,r) ≤ ḡ(u,r') r'/(r' − r). Since g' = r y is nondecreasing, g'(u,r) ≤ g(u,r')/(r' − r). So ∫^T g'(u,r)du < ∞ for each r < ρ.
Step 2. From (4.2), 2q ≤ r y/3 = g'/3 and E r p ≤ (y/2)(rω/2) = g'ω/4. So Dω ≤ (7/12) g' ω. Take ρ' < ρ'' < ρ and u0 near T with ∫_{u0}^T (ḡ(u,ρ)/2) du < ρ'' − ρ'. Every point with r ≤ ρ' and u > u0 is on a ray that stays in r ≤ ρ'' after u0. So ω is bounded on [0,T) × [0,ρ'].
Step 3. Then p, g, and y are bounded there. By (4.3), χ satisfies a linear inequality with bounded coefficients (p' ≤ sup χ/3), so χ is bounded. The solution is regular up to u = T for every r < ρ, including the center, and μ < 1 there.
Step 4. So the rays just inside v are regular up to T and have positive radius there. The point (T, ray v) has r = ρ > 0, and its past down to an inner ray lies in the region μ < 1. By the extension principle for non-central points (Dafermos, assumption Σ_T' [RV]; for Higgs fields gr-qc/0403033, Theorem 3.1 [RV]) it is a point of the regular region or of A. The first contradicts the maximality of T. So it is on A.
Step 5. If v meets A at time T, take v'' > v. If v'' were regular beyond T, then μ < 1 at (T, ray v), a contradiction. So its lifetime is at most T, its end radius is at least r_v > 0, and by step 4 it meets A. So the set of rays that arrive is an interval. It contains all small v by the small-data theorem.
Step 6. The ray v_c < R arrives. If it met A at p, then ∂v r = 0 at p, and ∂u∂v r = −Ω²/(4r) < 0 there. So ∂v r < 0 just after p, and by continuity also on nearby rays v < v_c. These rays would be trapped, a contradiction.
Step 7. The end point of the ray v_c is singular. If it were regular, nearby rays v > v_c would arrive. ∎

4.4.1 Corollary (necessary condition for naked singularities) [D]. Let O be a naked singularity. Let C_u be any earlier cone with vertex on the center, and let r_c(u) be the radius where the past cone of O meets C_u. If h is C² on C_u, then for no sign and no ε > 0 is ±h in K2 on [0, r_c(u) + ε]. The convexity fails on every earlier cone.

4.4.2 The invariance is in the evolution, so the hypothesis can be tested on any one cone.

### 4.5 Theorem B (preserved order) [D]

Order: h1 ≼ h2 iff (h2 − h1)' ≥ 0 and (h2 − h1)'' ≥ 0. It is invariant under the field shift.

Let h1 ∈ K3 and h1 ≼ h2 on [0,R]. Then h1(u) ≼ h2(u) on the common domain at the same u. Also p, g, ḡ, μ, and m are ordered at each (u,r).

Proof. Let w and z be the differences of ω and χ. Let δ denote a difference. While w, z ≥ 0: δp ≥ 0 and (δp)' ≥ 0, so δg, δy, (δy)', δq, δE ≥ 0. With D2 = ∂u − (ḡ2/2)∂r:
D2 w = (1/2)δḡ χ1 + [2q2 w + 2δq ω1] + [E2 r δp + δE r p1] ≥ 0,
D2 z = (1/2)δḡ ψ1 + 3q2 z + 3δq χ1 + J[y2; w, δp] + J[δy; ω1, p1] ≥ 0.
J is linear in y and linear in (ω,p). Step 2 of Lemma 1 gives J ≥ 0 for each term. The hypothesis h1''' ≥ 0 is used only in (1/2)δḡ ψ1. Conclude as in Lemma 1. ∎

4.5.1 Corollary (one switch in time). Let h_A be a family with h_A ∈ K3 on [0,R] and h_A ≼ h_B for A < B. If the center of solution A becomes singular at proper time T_A, and the ray R of solution B has not arrived before T_A, then the center of solution B becomes singular at T_B ≤ T_A. So for fixed U, "the center is singular by time U" switches at most once along the family, as long as the domains of the data [0,R] reach time U.

4.5.2 Along a ray A h0 with h0 ∈ K3 the condition holds, so amplitude monotonicity (candidate d) holds in this class in the sense of 4.5.1.

4.5.3 In K3 the solution is monotone in time: ∂u h ∈ K2 [D]. So K3 contains no discretely self-similar and no dispersing behavior inside its domain.

4.5.4 For K3 data on [0,∞), let a = h'(u,0). Then a_u = χ(u,0)/2, χ_u(u,0) ≥ a³/12, so a'' ≥ a³/24. The lifetime of the center is at most about 9.1/h0'(0). Check for h0 = r [N]: 4.82.

4.5.5 A stronger order is also visible formally: the coefficients of the power series of the right side of (2.1) in the Taylor coefficients of h (index ≥ 1) are nonnegative. So nonnegative Taylor coefficients and the coefficientwise order are preserved for analytic data. This class has empty interior, and Theorems A and B do not use it.

### 4.6 (f) Invariant cone for the linearized flow

4.6.1 At a K3 background, the linearized flow maps the cone K2 of perturbations (modulo field shift) into itself [D, linearization of Theorem B].

4.6.2 Time translation gives the perturbation ∂u h ∈ K2, a vector in the cone. In self-similar variables its growth rate is 1 (σ = 0 in SMALL_K.md). By the Perron–Frobenius principle, a positive eigenvector belongs to the leading rate. So the leading positive mode is the change of the singular time, not the mode of SMALL_K.md. That mode has the smaller rate 1 + σ* = 2k² + O(k⁴). The Krein–Rutman hypotheses (compactness, irreducibility) were not checked [U].

4.6.3 To leading order in small k, the profile of SMALL_K.md 3.1 with y = 1 − t is h = −1 − log t/(1−t) = Σ_{n≥1} y^n/(n+1). All coefficients are positive, so the formal small-k interior profile is in K3 for y < 1 [D from a formal expansion]. Its derivative is infinite at the past cone. It fails the C² condition exactly there. So Theorem A does not contradict Christodoulou's examples, nor the claimed stability in the threshold Hölder class.

4.6.4 The leading part of the growing mode is a field shift, which is zero in this order. The sign of its order-k part relative to K2 was not determined.

## 5. Numerics

Code: evo.py is a copy of ../feedback/evo.py (collocation in r/R, no boundary condition). New scripts are in this folder. Collapse means max μ > 0.95 (0.9 for rc.py). Arrival means that the outer ray shrank by a factor of 250 (100 for rc.py) without collapse.

5.1 convex_conv.json: 8 random K3 pairs with a K2 difference, evolved to max μ = 0.8. Worst relative violation of the invariance: 4e−3, 2e−4, 3e−5, 3e−6, 0 for N = 24, 32, 48, 64, 96. Worst violation of the order: 2e−2, 6e−3, 5e−4, 6e−5, 9e−7. The violations go to zero with resolution.

5.2 Same file: with a K2 background that is not in K3, (h2 − h1)'' becomes negative (relative size about −1) at every N. So the hypothesis h1 ∈ K3 in Theorem B cannot be dropped.

5.3 convex.json is a first run at N = 32 up to μ = 0.95. Its violations (up to 5e−2; larger for μ differences) are resolution errors for strong data. Use 5.1.

5.4 ray_table.json, h0 = r: v_c = 2.98414 (N = 48) and 2.98418 (N = 64). Rays with v/v_c − 1 = 1e−2, 0.1, 0.5 become trapped at radius 0.0117 v, 0.187 v, 0.727 v, at times 4.771, 3.807, 0.816. Rays below v_c arrive. This agrees with Theorem A. Points with |v/v_c − 1| ≤ 1e−4 are at the cutoff radius and give no information.

5.5 rc.json: 14 ordered K3 pairs, one of them with zero difference. In all, v_c(h2) ≤ v_c(h1). I have no proof of this monotonicity of v_c.

5.6 Limits: no adaptive refinement. Near-threshold runs resolve scales down to about 1e−3 of the domain. No statement here is about data closer than a relative 3e−5 to a threshold.

## 6. Result

6.1 Type (ii), partial structure with a proof: Theorems A and B.

6.2 Meaning for the smooth naked set. In C² (and in every finer topology), the set of data with h' > 0 and h'' > 0 on [0,R] is open. Inside it, the subset of data with a naked singularity whose past cone meets the data in r ≤ R is empty. This is stronger than thin, but only on this open set. Nothing follows outside it.

6.3 Strongest remaining conjecture: along every ray A ↦ A h0 the outcome switches at most once. Evidence is 3.3 only. Even if true, it would not give empty interior by itself (7.3).

6.4 Possible extension [U]: Step 1 and Step 2 use only a bound of the inner gradient by the outer gradient, sup over s ≤ r of p² ≤ C (average of p² near r'). A singularity needs concentration without outer gradient. A version with constants instead of signs could cover an open set near every profile without fast radial decay.

## 7. Self-attack

7.1 Gauge. K2 and K3 are conditions on h(r) = d(rφ)/dr on one outgoing cone, so they are geometric. Theorem A is a geometric statement. Theorem B compares two solutions at equal central proper time and equal r. That identification is a choice. With equal ray label v, I have only the numerical statement 5.5.

7.2 Increasing families. Families that increase strictly in ≼ exist for smooth data on [0,R], for example h_A = A h0. An asymptotically flat datum cannot be in K2 on [0,∞) unless h is constant, because h convex and nondecreasing grows. So the class is always a condition on a finite inner part, and data beyond R are free. Singularities with past cone beyond R are not controlled.

7.3 One switch versus empty interior. If the outcome were monotone along a family, the naked parameters would lie between the dispersing and the collapsing parameters, and would form an interval, possibly with interior. Zlatoš needs an extra strict argument at this place. If the interval is one point for every member of a family of parallel lines in one fixed direction, then the naked set has empty interior, because an open set contains a segment of each such line. It does not give a manifold.

7.4 Consistency with Christodoulou's line. On {α0 + cf}, collapse occurs on both sides. f vanishes inside the past cone of O, so the time T of the singularity is the same for all c. Theorem B gives only T_B ≤ T_A, so there is no conflict. The line also shows that no order can make "naked" the boundary between "dispersing" and "collapsing" for all exceptional data.

7.5 Consistency with stable naked singularities in the threshold Hölder class (Zheng, arXiv:2605.16235, as recorded in LIT.md). These data are not C² at the past cone. Theorem A needs K2 on a neighborhood of r_c. No conflict.

7.6 Dust. Theorem A uses the wave equation for φ through (2.1). It says nothing on dust.

7.7 Is Theorem A empty of content? K2 data with v_c < R exist (5.4). The theorem states that they always form trapped spheres that issue from the first singular point, with no exceptional subset. The mechanism is simple: in K2 the gradient at the center is at most the gradient outside, so the outer spheres are trapped first.

7.8 Weak points for a referee. Step 4 uses the extension principle at a non-central point with data on a cone, not on a spacelike slice. Step 3 uses the regularity theory at the center for C² data. Both are standard, but I did not read Christodoulou's originals.

## 8. Not verified

1. Christodoulou 1986, 1987, 1991, 1993: not opened. Possible prior use of convex data is unknown.
2. Du–Matano 2010, Hirsch–Smith's monograph, Takáč 1991, Protter 1958, Sather 1966, Choptuik 1993, Kelson-Packer–Belz: not opened. An–Zhang and An–Lim, Li–Liu, Kommemi: not read for this task beyond search results.
3. Theorems A and B: one derivation, no second reader, no Lean check.
4. Krein–Rutman hypotheses in 4.6.2; K3 membership of the exact k-self-similar profiles; the sign in 4.6.4.
5. Amplitude monotonicity 3.3 and monotonicity of v_c 5.5.
6. Monotonicity in u of the entropy functional 1.3.6.
7. Outcome reversal in 3.1.2 is numerical. The persistence failure in 3.1.1 is derived.
